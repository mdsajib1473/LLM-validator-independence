pragma solidity 0.8.24;

contract QuorumRegistry {
    enum Status { None, Open, Accepted, NoQuorum }

    struct Item {
        uint64 openBlock;
        Status status;
        uint8 label;
        uint16 c0;
        uint16 c1;
        uint16 c2;
        uint16 abstains;
        uint16 commitCount;
        uint16 revealCount;
    }

    uint8 public constant ABSTAIN = 255;

    uint256 public immutable quorum;
    uint256 public immutable commitWindow;
    uint256 public immutable revealWindow;
    address[] public validators;
    mapping(address => bool) public isValidator;
    mapping(uint256 => Item) public items;
    mapping(uint256 => mapping(address => bytes32)) public commitments;

    event ItemSubmitted(uint256 indexed itemId, uint256 openBlock);
    event Committed(uint256 indexed itemId, address indexed validator, bytes32 hash);
    event Revealed(uint256 indexed itemId, address indexed validator, uint8 label);
    event Finalized(uint256 indexed itemId, Status status, uint8 label, uint256 topCount);

    error InvalidConfig();
    error DuplicateValidator(address validator);
    error NotValidator(address caller);
    error ItemExists(uint256 itemId);
    error ItemNotOpen(uint256 itemId);
    error CommitClosed(uint256 itemId);
    error AlreadyCommitted(uint256 itemId, address validator);
    error RevealNotOpen(uint256 itemId);
    error RevealClosed(uint256 itemId);
    error NoCommitment(uint256 itemId, address validator);
    error HashMismatch(uint256 itemId, address validator);
    error BadLabel(uint8 label);
    error TooEarly(uint256 itemId);

    modifier onlyValidator() {
        if (!isValidator[msg.sender]) revert NotValidator(msg.sender);
        _;
    }

    constructor(address[] memory validators_, uint256 quorum_, uint256 commitWindow_, uint256 revealWindow_) {
        uint256 n = validators_.length;
        if (n == 0 || n > type(uint16).max || quorum_ == 0 || quorum_ > n || 2 * quorum_ <= n || commitWindow_ == 0 || revealWindow_ == 0) {
            revert InvalidConfig();
        }
        for (uint256 i = 0; i < n; i++) {
            address v = validators_[i];
            if (v == address(0) || isValidator[v]) revert DuplicateValidator(v);
            isValidator[v] = true;
            validators.push(v);
        }
        quorum = quorum_;
        commitWindow = commitWindow_;
        revealWindow = revealWindow_;
    }

    function validatorCount() external view returns (uint256) {
        return validators.length;
    }

    function commitHash(uint256 itemId, uint8 label, bytes32 salt) public pure returns (bytes32) {
        return keccak256(abi.encode(itemId, label, salt));
    }

    function submitItem(uint256 itemId) external {
        Item storage it = items[itemId];
        if (it.status != Status.None) revert ItemExists(itemId);
        it.status = Status.Open;
        it.openBlock = uint64(block.number);
        emit ItemSubmitted(itemId, block.number);
    }

    function commit(uint256 itemId, bytes32 hash) external onlyValidator {
        Item storage it = items[itemId];
        if (it.status != Status.Open) revert ItemNotOpen(itemId);
        if (block.number > it.openBlock + commitWindow) revert CommitClosed(itemId);
        if (commitments[itemId][msg.sender] != bytes32(0)) revert AlreadyCommitted(itemId, msg.sender);
        commitments[itemId][msg.sender] = hash;
        it.commitCount += 1;
        emit Committed(itemId, msg.sender, hash);
    }

    function reveal(uint256 itemId, uint8 label, bytes32 salt) external onlyValidator {
        Item storage it = items[itemId];
        if (it.status != Status.Open) revert ItemNotOpen(itemId);
        uint256 commitEnd = it.openBlock + commitWindow;
        if (block.number <= commitEnd) revert RevealNotOpen(itemId);
        if (block.number > commitEnd + revealWindow) revert RevealClosed(itemId);
        if (label > 2 && label != ABSTAIN) revert BadLabel(label);
        bytes32 stored = commitments[itemId][msg.sender];
        if (stored == bytes32(0)) revert NoCommitment(itemId, msg.sender);
        if (stored != keccak256(abi.encode(itemId, label, salt))) revert HashMismatch(itemId, msg.sender);
        delete commitments[itemId][msg.sender];
        if (label == 0) it.c0 += 1;
        else if (label == 1) it.c1 += 1;
        else if (label == 2) it.c2 += 1;
        else it.abstains += 1;
        it.revealCount += 1;
        emit Revealed(itemId, msg.sender, label);
    }

    function finalize(uint256 itemId) external returns (Status) {
        Item storage it = items[itemId];
        if (it.status != Status.Open) revert ItemNotOpen(itemId);
        if (block.number <= it.openBlock + commitWindow + revealWindow) revert TooEarly(itemId);
        uint256 top = it.c0;
        uint8 lab = 0;
        if (it.c1 > top) {
            top = it.c1;
            lab = 1;
        }
        if (it.c2 > top) {
            top = it.c2;
            lab = 2;
        }
        if (top >= quorum) {
            it.status = Status.Accepted;
            it.label = lab;
        } else {
            it.status = Status.NoQuorum;
            it.label = ABSTAIN;
        }
        emit Finalized(itemId, it.status, it.label, top);
        return it.status;
    }

    function result(uint256 itemId) external view returns (Status status, uint8 label, uint16 c0, uint16 c1, uint16 c2, uint16 abstains) {
        Item storage it = items[itemId];
        return (it.status, it.label, it.c0, it.c1, it.c2, it.abstains);
    }
}
