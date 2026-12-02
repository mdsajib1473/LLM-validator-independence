const { expect } = require("chai");
const { ethers, network } = require("hardhat");

const CW = 20;
const RW = 20;
const ABSTAIN = 255;
const Status = { None: 0n, Open: 1n, Accepted: 2n, NoQuorum: 3n };
const coder = ethers.AbiCoder.defaultAbiCoder();

function hashOf(itemId, label, salt) {
  return ethers.keccak256(coder.encode(["uint256", "uint8", "bytes32"], [itemId, label, salt]));
}

function saltOf(itemId, i) {
  return ethers.id("salt|" + itemId + "|" + i);
}

async function mine(n) {
  await network.provider.send("hardhat_mine", ["0x" + n.toString(16)]);
}

async function toRevealPhase(reg, itemId) {
  const it = await reg.items(itemId);
  const target = Number(it.openBlock) + CW + 1;
  const now = await ethers.provider.getBlockNumber();
  if (target - now - 1 > 0) await mine(target - now - 1);
}

async function toFinalizePhase(reg, itemId) {
  const it = await reg.items(itemId);
  const target = Number(it.openBlock) + CW + RW + 1;
  const now = await ethers.provider.getBlockNumber();
  if (target - now - 1 > 0) await mine(target - now - 1);
}

async function deploy(n, q) {
  const signers = await ethers.getSigners();
  const vals = signers.slice(1, n + 1);
  const F = await ethers.getContractFactory("QuorumRegistry");
  const reg = await F.deploy(vals.map((v) => v.address), q, CW, RW);
  await reg.waitForDeployment();
  return { reg, vals, outsider: signers[n + 1] };
}

async function runItem(reg, vals, itemId, labels) {
  await reg.submitItem(itemId);
  for (let i = 0; i < vals.length; i++) {
    if (labels[i] === null) continue;
    await reg.connect(vals[i]).commit(itemId, hashOf(itemId, labels[i], saltOf(itemId, i)));
  }
  await toRevealPhase(reg, itemId);
  for (let i = 0; i < vals.length; i++) {
    if (labels[i] === null) continue;
    await reg.connect(vals[i]).reveal(itemId, labels[i], saltOf(itemId, i));
  }
  await toFinalizePhase(reg, itemId);
  await reg.finalize(itemId);
  return reg.result(itemId);
}

describe("QuorumRegistry", function () {
  it("rejects invalid configuration", async function () {
    const signers = await ethers.getSigners();
    const F = await ethers.getContractFactory("QuorumRegistry");
    const a = signers.slice(1, 4).map((s) => s.address);
    await expect(F.deploy(a, 1, CW, RW)).to.be.revertedWithCustomError(F, "InvalidConfig");
    await expect(F.deploy(a, 4, CW, RW)).to.be.revertedWithCustomError(F, "InvalidConfig");
    await expect(F.deploy([a[0], a[0], a[1]], 2, CW, RW)).to.be.revertedWithCustomError(F, "DuplicateValidator");
  });

  it("accepts an honest quorum and emits events", async function () {
    const { reg, vals } = await deploy(5, 3);
    const labels = [1, 1, 1, 0, ABSTAIN];
    await expect(reg.submitItem(7)).to.emit(reg, "ItemSubmitted");
    for (let i = 0; i < 5; i++) {
      await expect(reg.connect(vals[i]).commit(7, hashOf(7, labels[i], saltOf(7, i)))).to.emit(reg, "Committed");
    }
    await toRevealPhase(reg, 7);
    for (let i = 0; i < 5; i++) {
      await expect(reg.connect(vals[i]).reveal(7, labels[i], saltOf(7, i))).to.emit(reg, "Revealed").withArgs(7, vals[i].address, labels[i]);
    }
    await toFinalizePhase(reg, 7);
    await expect(reg.finalize(7)).to.emit(reg, "Finalized").withArgs(7, Status.Accepted, 1, 3);
    const r = await reg.result(7);
    expect(r.status).to.equal(Status.Accepted);
    expect(r.label).to.equal(1n);
    expect(r.abstains).to.equal(1n);
  });

  it("reports NoQuorum when no label reaches q", async function () {
    const { reg, vals } = await deploy(5, 4);
    const r = await runItem(reg, vals, 8, [0, 0, 0, 1, 2]);
    expect(r.status).to.equal(Status.NoQuorum);
    expect(r.label).to.equal(BigInt(ABSTAIN));
  });

  it("colluders at the quorum edge: q - 1 fail, q succeed", async function () {
    const n = 7;
    const q = 4;
    const { reg, vals } = await deploy(n, q);
    const bad = 2;
    const fail = Array(n).fill(0);
    for (let i = 0; i < q - 1; i++) fail[i] = bad;
    fail[q - 1] = 1;
    fail[q] = 1;
    const r1 = await runItem(reg, vals, 100, fail);
    expect(r1.status).to.equal(Status.NoQuorum);
    const win = Array(n).fill(0);
    for (let i = 0; i < q; i++) win[i] = bad;
    const r2 = await runItem(reg, vals, 101, win);
    expect(r2.status).to.equal(Status.Accepted);
    expect(r2.label).to.equal(BigInt(bad));
  });

  it("a validator that never reveals counts as missing", async function () {
    const { reg, vals } = await deploy(3, 3);
    await reg.submitItem(9);
    for (let i = 0; i < 3; i++) await reg.connect(vals[i]).commit(9, hashOf(9, 0, saltOf(9, i)));
    await toRevealPhase(reg, 9);
    await reg.connect(vals[0]).reveal(9, 0, saltOf(9, 0));
    await reg.connect(vals[1]).reveal(9, 0, saltOf(9, 1));
    await toFinalizePhase(reg, 9);
    await expect(reg.connect(vals[2]).reveal(9, 0, saltOf(9, 2))).to.be.revertedWithCustomError(reg, "RevealClosed");
    await reg.finalize(9);
    const r = await reg.result(9);
    expect(r.status).to.equal(Status.NoQuorum);
    expect(r.c0).to.equal(2n);
  });

  it("rejects a wrong salt and a changed label", async function () {
    const { reg, vals } = await deploy(3, 2);
    await reg.submitItem(10);
    await reg.connect(vals[0]).commit(10, hashOf(10, 1, saltOf(10, 0)));
    await toRevealPhase(reg, 10);
    await expect(reg.connect(vals[0]).reveal(10, 1, ethers.id("other"))).to.be.revertedWithCustomError(reg, "HashMismatch");
    await expect(reg.connect(vals[0]).reveal(10, 2, saltOf(10, 0))).to.be.revertedWithCustomError(reg, "HashMismatch");
    await reg.connect(vals[0]).reveal(10, 1, saltOf(10, 0));
  });

  it("rejects replay of a reveal on another item id", async function () {
    const { reg, vals } = await deploy(3, 2);
    await reg.submitItem(11);
    await reg.submitItem(12);
    const salt = saltOf(11, 0);
    await reg.connect(vals[0]).commit(11, hashOf(11, 1, salt));
    await reg.connect(vals[0]).commit(12, hashOf(11, 1, salt));
    await toRevealPhase(reg, 12);
    await reg.connect(vals[0]).reveal(11, 1, salt);
    await expect(reg.connect(vals[0]).reveal(12, 1, salt)).to.be.revertedWithCustomError(reg, "HashMismatch");
    await expect(reg.connect(vals[0]).reveal(11, 1, salt)).to.be.revertedWithCustomError(reg, "NoCommitment");
  });

  it("rejects double commits, late commits, early and late reveals, early finalize, bad labels and non-validators", async function () {
    const { reg, vals, outsider } = await deploy(3, 2);
    await expect(reg.connect(vals[0]).commit(13, ethers.ZeroHash)).to.be.revertedWithCustomError(reg, "ItemNotOpen");
    await reg.submitItem(13);
    await expect(reg.submitItem(13)).to.be.revertedWithCustomError(reg, "ItemExists");
    await reg.connect(vals[0]).commit(13, hashOf(13, 0, saltOf(13, 0)));
    await expect(reg.connect(vals[0]).commit(13, hashOf(13, 1, saltOf(13, 0)))).to.be.revertedWithCustomError(reg, "AlreadyCommitted");
    await expect(reg.connect(outsider).commit(13, hashOf(13, 0, saltOf(13, 9)))).to.be.revertedWithCustomError(reg, "NotValidator");
    await reg.connect(vals[1]).commit(13, hashOf(13, 7, saltOf(13, 1)));
    await expect(reg.connect(vals[0]).reveal(13, 0, saltOf(13, 0))).to.be.revertedWithCustomError(reg, "RevealNotOpen");
    await toRevealPhase(reg, 13);
    await expect(reg.connect(vals[2]).commit(13, hashOf(13, 0, saltOf(13, 2)))).to.be.revertedWithCustomError(reg, "CommitClosed");
    await expect(reg.connect(outsider).reveal(13, 0, saltOf(13, 0))).to.be.revertedWithCustomError(reg, "NotValidator");
    await expect(reg.connect(vals[1]).reveal(13, 7, saltOf(13, 1))).to.be.revertedWithCustomError(reg, "BadLabel");
    await expect(reg.finalize(13)).to.be.revertedWithCustomError(reg, "TooEarly");
    await reg.connect(vals[0]).reveal(13, 0, saltOf(13, 0));
    await toFinalizePhase(reg, 13);
    await expect(reg.connect(vals[0]).reveal(13, 0, saltOf(13, 0))).to.be.revertedWithCustomError(reg, "RevealClosed");
    await reg.finalize(13);
    await expect(reg.finalize(13)).to.be.revertedWithCustomError(reg, "ItemNotOpen");
  });
});
