const fs = require("fs");
const path = require("path");
const { ethers, network } = require("hardhat");

const CW = 10;
const RW = 10;
const OUT = path.join(__dirname, "..", "..", "results", "chain");
const STATUS = ["None", "Open", "Accepted", "NoQuorum"];
const coder = ethers.AbiCoder.defaultAbiCoder();

function hashOf(itemId, label, salt) {
  return ethers.keccak256(coder.encode(["uint256", "uint8", "bytes32"], [itemId, label, salt]));
}

async function mineTo(target) {
  const now = await ethers.provider.getBlockNumber();
  if (target - now - 1 > 0) await network.provider.send("hardhat_mine", ["0x" + (target - now - 1).toString(16)]);
}

async function gasOf(txp) {
  const r = await (await txp).wait();
  return Number(r.gasUsed);
}

async function main() {
  const input = JSON.parse(fs.readFileSync(path.join(OUT, "replay_input.json"), "utf8"));
  const signers = await ethers.getSigners();
  const vals = signers.slice(1, 6);
  const F = await ethers.getContractFactory("QuorumRegistry");
  const results = [];
  const runs = [];
  for (const name of Object.keys(input.meta.committees)) {
    for (const q of input.meta.qs) {
      const reg = await F.deploy(vals.map((v) => v.address), q, CW, RW);
      const deployGas = Number((await reg.deploymentTransaction().wait()).gasUsed);
      const addr = await reg.getAddress();
      let total = 0;
      for (const it of input.items) {
        const id = BigInt(it.chain_id);
        const votes = it.committees[name].votes;
        let g = await gasOf(reg.submitItem(id));
        const open = Number((await reg.items(id)).openBlock);
        for (let i = 0; i < vals.length; i++) {
          const salt = ethers.id("replay|" + name + "|" + q + "|" + it.chain_id + "|" + i);
          g += await gasOf(reg.connect(vals[i]).commit(id, hashOf(id, votes[i], salt)));
        }
        await mineTo(open + CW + 1);
        for (let i = 0; i < vals.length; i++) {
          const salt = ethers.id("replay|" + name + "|" + q + "|" + it.chain_id + "|" + i);
          g += await gasOf(reg.connect(vals[i]).reveal(id, votes[i], salt));
        }
        await mineTo(open + CW + RW + 1);
        g += await gasOf(reg.finalize(id));
        const r = await reg.result(id);
        total += g;
        results.push({ committee: name, q, task: it.task, item_id: it.item_id, chain_id: it.chain_id, status: STATUS[Number(r.status)],
          label: Number(r.label), counts: [Number(r.c0), Number(r.c1), Number(r.c2), Number(r.abstains)], gas: g });
      }
      runs.push({ committee: name, q, contract: addr, deploy_gas: deployGas, items: input.items.length, total_item_gas: total });
      console.log(name, q, addr, total);
    }
  }
  fs.writeFileSync(path.join(OUT, "replay_output.json"), JSON.stringify({ runs, results }, null, 1));
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
