const fs = require("fs");
const path = require("path");
const { ethers, network } = require("hardhat");

const CW = 30;
const RW = 30;
const ITEMS = 5;
const coder = ethers.AbiCoder.defaultAbiCoder();

function hashOf(itemId, label, salt) {
  return ethers.keccak256(coder.encode(["uint256", "uint8", "bytes32"], [itemId, label, salt]));
}

async function mineTo(target) {
  const now = await ethers.provider.getBlockNumber();
  if (target - now - 1 > 0) await network.provider.send("hardhat_mine", ["0x" + (target - now - 1).toString(16)]);
}

async function gasOf(txp) {
  const tx = await txp;
  const r = await tx.wait();
  return Number(r.gasUsed);
}

function mean(xs) {
  return xs.reduce((a, b) => a + b, 0) / xs.length;
}

async function main() {
  const signers = await ethers.getSigners();
  const F = await ethers.getContractFactory("QuorumRegistry");
  const rows = [];
  for (const n of [3, 5, 7, 9]) {
    for (const q of [Math.floor(n / 2) + 1, n]) {
      const vals = signers.slice(1, n + 1);
      const reg = await F.deploy(vals.map((v) => v.address), q, CW, RW);
      const dr = await reg.deploymentTransaction().wait();
      const sub = [], com = [], rev = [], fin = [], tot = [];
      for (let k = 0; k < ITEMS; k++) {
        const id = 1000 + k;
        const g0 = await gasOf(reg.submitItem(id));
        const open = Number((await reg.items(id)).openBlock);
        const cs = [], rs = [];
        for (let i = 0; i < n; i++) cs.push(await gasOf(reg.connect(vals[i]).commit(id, hashOf(id, 1, ethers.id("s|" + id + "|" + i)))));
        await mineTo(open + CW + 1);
        for (let i = 0; i < n; i++) rs.push(await gasOf(reg.connect(vals[i]).reveal(id, 1, ethers.id("s|" + id + "|" + i))));
        await mineTo(open + CW + RW + 1);
        const gf = await gasOf(reg.finalize(id));
        sub.push(g0);
        com.push(...cs);
        rev.push(...rs);
        fin.push(gf);
        tot.push(g0 + cs.reduce((a, b) => a + b, 0) + rs.reduce((a, b) => a + b, 0) + gf);
      }
      const row = {
        n, q, quorum_kind: q === n ? "unanimous" : "smallest majority", items: ITEMS, deploy_gas: Number(dr.gasUsed),
        submit_gas: mean(sub), commit_gas_mean: mean(com), commit_gas_min: Math.min(...com), commit_gas_max: Math.max(...com),
        reveal_gas_mean: mean(rev), reveal_gas_min: Math.min(...rev), reveal_gas_max: Math.max(...rev), finalize_gas: mean(fin),
        gas_per_item: mean(tot), gas_per_validator: mean(tot) / n, validator_gas_commit_plus_reveal: mean(com) + mean(rev)
      };
      rows.push(row);
      console.log(JSON.stringify(row));
    }
  }
  const out = path.join(__dirname, "..", "..", "results", "chain");
  fs.mkdirSync(out, { recursive: true });
  fs.writeFileSync(path.join(out, "gas.json"), JSON.stringify(rows, null, 1));
  const keys = Object.keys(rows[0]);
  fs.writeFileSync(path.join(out, "gas.csv"), [keys.join(",")].concat(rows.map((r) => keys.map((k) => r[k]).join(","))).join("\n") + "\n");
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
