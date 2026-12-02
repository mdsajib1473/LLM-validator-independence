# On-chain quorum demo

Contract: contracts/contracts/QuorumRegistry.sol (Solidity 0.8.24, optimizer on, 200 runs, no external libraries). Tests: contracts/test/QuorumRegistry.test.js. Scripts: contracts/scripts/gas.js and contracts/scripts/replay.js on the local Hardhat network (Hardhat 2.30.0, ethers 6.17.0). Vote export and verification: harness/chain_export.py and harness/chain_report.py.

Design: validators commit keccak256(abi.encode(itemId, uint8 label, bytes32 salt)) during the commit window, reveal after it and before the end of the reveal window, and anyone can finalize after the reveal window. Labels 0 entailment, 1 neutral, 2 contradiction, 255 abstain. Accepted when one label has at least q reveals, otherwise NoQuorum. The constructor requires 2q greater than n, so at most one label can reach q. A reveal deletes the stored commitment, so a second reveal fails with NoCommitment. The compiler warns that no SPDX license line is present; it is left out because the brief allows no comments in code.

## Tests

```
QuorumRegistry
    passed: rejects invalid configuration (247ms)
    passed: accepts an honest quorum and emits events (38ms)
    passed: reports NoQuorum when no label reaches q
    passed: colluders at the quorum edge: q - 1 fail, q succeed
    passed: a validator that never reveals counts as missing
    passed: rejects a wrong salt and a changed label
    passed: rejects replay of a reveal on another item id
    passed: rejects double commits, late commits, early and late reveals, early finalize, bad labels and non-validators


  8 passing (377ms)
```

## Gas per item and per validator

Mean over 5 items per configuration, every validator commits and reveals the same label. Reveal gas is net of the refund for deleting the commitment. Gas per validator is gas per item divided by n; it includes the shared submit and finalize. q does not change gas here: finalize does the same work whether the item is accepted or not.

| n | q | Deploy | Submit | Commit (mean) | Reveal (mean) | Finalize | Gas per item | Gas per validator | Commit plus reveal per validator |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 2 (smallest majority) | 1020064 | 45367 | 54264 | 33565 | 30061 | 338914 | 112971 | 87829 |
| 3 | 3 (unanimous) | 1020064 | 45367 | 54264 | 33565 | 30061 | 338914 | 112971 | 87829 |
| 5 | 3 (smallest majority) | 1111040 | 45367 | 54264 | 33565 | 30061 | 514571 | 102914 | 87829 |
| 5 | 5 (unanimous) | 1111040 | 45367 | 54264 | 33565 | 30061 | 514571 | 102914 | 87829 |
| 7 | 4 (smallest majority) | 1202016 | 45367 | 54263 | 33565 | 30061 | 690223 | 98603 | 87828 |
| 7 | 7 (unanimous) | 1202016 | 45367 | 54263 | 33565 | 30061 | 690223 | 98603 | 87828 |
| 9 | 5 (smallest majority) | 1292992 | 45367 | 54263 | 33565 | 30061 | 865880 | 96209 | 87828 |
| 9 | 9 (unanimous) | 1292992 | 45367 | 54263 | 33565 | 30061 | 865880 | 96209 | 87828 |

## Replay with real votes

Sample: 200 items per task drawn with random.Random(2027).sample from the sorted item ids of data/eval/<task>.jsonl, 600 items in total. Each item is submitted, committed by all 5 validators, revealed, and finalized on its own; the on-chain status and label are read back and compared with the offline quorum from the sizing study code (sizing_study.rel_counts and sizing_study.outcome, f = 0). Parse failures are revealed as 255 (abstain).

Committees:

- cross_family: one build per family, the build with the highest mean dev accuracy in its family, Block A reference runs: qwen2.5-14b-q4, llama3.1-8b-q4, gemma4-e4b-q8, mistral-7b-q4, phi4-14b-q4. This is one of the 24 cross-family 5-member sets of the sizing study.
- replicas_qwen14: qwen2.5-14b-q4 under reference (Block A), Ollama, flash attention off, ubatch 512 and 4-parallel.

Mismatches between on-chain and offline results: 0 of 2400 item replays.

| Committee | q | Contract (local) | Deploy gas | Items | Total item gas | Gas per item |
|---|---|---|---|---|---|---|
| cross_family | 4 | 0x5FbDB2315678afecb367f032d93F642f64180aa3 | 1111040 | 600 | 308792991 | 514655 |
| cross_family | 5 | 0x0B36Ef2cb78859C20c8C1380CeAdB75043aA92b3 | 1111040 | 600 | 308783307 | 514639 |
| replicas_qwen14 | 4 | 0x16932B0c1eA503E4a40C7a75AC7200b4304C8De2 | 1111040 | 600 | 308795084 | 514658 |
| replicas_qwen14 | 5 | 0xd4e39B631652e429acb921de14a60e01bFA4C87D | 1111040 | 600 | 308795132 | 514659 |

| Committee | q | Task | Items | Correct accept | Wrong accept | No quorum | Coverage | Selective accuracy | Wrong-accept rate |
|---|---|---|---|---|---|---|---|---|---|
| cross_family | 4 | mnli_en | 200 | 121 | 13 | 66 | 0.670 | 0.903 | 0.065 |
| cross_family | 4 | snli_en | 200 | 130 | 23 | 47 | 0.765 | 0.850 | 0.115 |
| cross_family | 4 | xnli_bn | 200 | 79 | 33 | 88 | 0.560 | 0.705 | 0.165 |
| cross_family | 4 | all | 600 | 330 | 69 | 201 | 0.665 | 0.827 | 0.115 |
| cross_family | 5 | mnli_en | 200 | 51 | 4 | 145 | 0.275 | 0.927 | 0.020 |
| cross_family | 5 | snli_en | 200 | 51 | 7 | 142 | 0.290 | 0.879 | 0.035 |
| cross_family | 5 | xnli_bn | 200 | 40 | 14 | 146 | 0.270 | 0.741 | 0.070 |
| cross_family | 5 | all | 600 | 142 | 25 | 433 | 0.278 | 0.850 | 0.042 |
| replicas_qwen14 | 4 | mnli_en | 200 | 168 | 30 | 2 | 0.990 | 0.849 | 0.150 |
| replicas_qwen14 | 4 | snli_en | 200 | 173 | 27 | 0 | 1.000 | 0.865 | 0.135 |
| replicas_qwen14 | 4 | xnli_bn | 200 | 119 | 81 | 0 | 1.000 | 0.595 | 0.405 |
| replicas_qwen14 | 4 | all | 600 | 460 | 138 | 2 | 0.997 | 0.769 | 0.230 |
| replicas_qwen14 | 5 | mnli_en | 200 | 167 | 30 | 3 | 0.985 | 0.848 | 0.150 |
| replicas_qwen14 | 5 | snli_en | 200 | 171 | 26 | 3 | 0.985 | 0.868 | 0.130 |
| replicas_qwen14 | 5 | xnli_bn | 200 | 116 | 80 | 4 | 0.980 | 0.592 | 0.400 |
| replicas_qwen14 | 5 | all | 600 | 454 | 136 | 10 | 0.983 | 0.769 | 0.227 |

Coverage and selective accuracy are on the 200-item samples only, with no CIs; the full-item estimates are in results/sizing/exploratory_report.md.
