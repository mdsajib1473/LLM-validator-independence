import csv
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "results", "chain")
TASKS = ["mnli_en", "snli_en", "xnli_bn"]


def main():
    inp = json.load(open(os.path.join(OUT, "replay_input.json"), encoding="utf8"))
    rep = json.load(open(os.path.join(OUT, "replay_output.json"), encoding="utf8"))
    gas = json.load(open(os.path.join(OUT, "gas.json"), encoding="utf8"))
    log = open(os.path.join(OUT, "test_log.txt"), encoding="utf8", errors="replace").read()
    log = re.sub(r"\x1b\[[0-9;]*m", "", log).replace("✔", "passed:").strip()
    by = {(it["chain_id"]): it for it in inp["items"]}
    mism = []
    summary = []
    for run in rep["runs"]:
        name, q = run["committee"], run["q"]
        rs = [r for r in rep["results"] if r["committee"] == name and r["q"] == q]
        for t in TASKS + ["all"]:
            sub = [r for r in rs if t == "all" or r["task"] == t]
            ca = wa = nq = 0
            for r in sub:
                it = by[r["chain_id"]]
                off = it["committees"][name]["offline"][str(q)]
                on_label = r["label"] if r["status"] == "Accepted" else None
                on_outcome = "no_quorum" if r["status"] == "NoQuorum" else ("correct_accept" if on_label == it["gold"] else "wrong_accept")
                if t == "all" and (on_outcome != off["outcome"] or on_label != off["label"] or r["status"] not in ("Accepted", "NoQuorum")):
                    mism.append({"committee": name, "q": q, "item_id": r["item_id"], "on_chain": [r["status"], on_label], "offline": off})
                ca += on_outcome == "correct_accept"
                wa += on_outcome == "wrong_accept"
                nq += on_outcome == "no_quorum"
            n = len(sub)
            cov = (ca + wa) / n
            summary.append({"committee": name, "q": q, "task": t, "items": n, "correct_accept": ca, "wrong_accept": wa, "no_quorum": nq,
                            "coverage": round(cov, 4), "selective_accuracy": round(ca / (ca + wa), 4) if ca + wa else None,
                            "wrong_accept_rate": round(wa / n, 4),
                            "total_gas": sum(r["gas"] for r in sub), "gas_per_item": round(sum(r["gas"] for r in sub) / n, 1)})
    with open(os.path.join(OUT, "replay_summary.csv"), "w", encoding="utf8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(summary[0].keys()))
        w.writeheader()
        w.writerows(summary)
    with open(os.path.join(OUT, "replay_mismatches.json"), "w", encoding="utf8") as f:
        json.dump(mism, f, indent=1)
    md = ["# On-chain quorum demo", "",
          "Contract: contracts/contracts/QuorumRegistry.sol (Solidity 0.8.24, optimizer on, 200 runs, no external libraries). Tests: contracts/test/QuorumRegistry.test.js. Scripts: contracts/scripts/gas.js and contracts/scripts/replay.js on the local Hardhat network (Hardhat 2.30.0, ethers 6.17.0). Vote export and verification: harness/chain_export.py and harness/chain_report.py.", "",
          "Design: validators commit keccak256(abi.encode(itemId, uint8 label, bytes32 salt)) during the commit window, reveal after it and before the end of the reveal window, and anyone can finalize after the reveal window. Labels 0 entailment, 1 neutral, 2 contradiction, 255 abstain. Accepted when one label has at least q reveals, otherwise NoQuorum. The constructor requires 2q greater than n, so at most one label can reach q. A reveal deletes the stored commitment, so a second reveal fails with NoCommitment. The compiler warns that no SPDX license line is present; it is left out because the brief allows no comments in code.", "",
          "## Tests", "", "```", log, "```", "",
          "## Gas per item and per validator", "",
          "Mean over 5 items per configuration, every validator commits and reveals the same label. Reveal gas is net of the refund for deleting the commitment. Gas per validator is gas per item divided by n; it includes the shared submit and finalize. q does not change gas here: finalize does the same work whether the item is accepted or not.", "",
          "| n | q | Deploy | Submit | Commit (mean) | Reveal (mean) | Finalize | Gas per item | Gas per validator | Commit plus reveal per validator |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for g in gas:
        md.append("| %d | %d (%s) | %d | %d | %.0f | %.0f | %d | %.0f | %.0f | %.0f |" % (
            g["n"], g["q"], g["quorum_kind"], g["deploy_gas"], g["submit_gas"], g["commit_gas_mean"], g["reveal_gas_mean"], g["finalize_gas"],
            g["gas_per_item"], g["gas_per_validator"], g["validator_gas_commit_plus_reveal"]))
    md += ["", "## Replay with real votes", "",
           "Sample: 200 items per task drawn with random.Random(2027).sample from the sorted item ids of data/eval/<task>.jsonl, 600 items in total. Each item is submitted, committed by all 5 validators, revealed, and finalized on its own; the on-chain status and label are read back and compared with the offline quorum from the sizing study code (sizing_study.rel_counts and sizing_study.outcome, f = 0). Parse failures are revealed as 255 (abstain).", "",
           "Committees:", "",
           "- cross_family: one build per family, the build with the highest mean dev accuracy in its family, Block A reference runs: %s. This is one of the 24 cross-family 5-member sets of the sizing study." % ", ".join(m.split(":")[0] for m in inp["meta"]["committees"]["cross_family"]),
           "- replicas_qwen14: qwen2.5-14b-q4 under reference (Block A), Ollama, flash attention off, ubatch 512 and 4-parallel.", "",
           "Mismatches between on-chain and offline results: %d of %d item replays." % (len(mism), len(rep["results"])), "",
           "| Committee | q | Contract (local) | Deploy gas | Items | Total item gas | Gas per item |", "|---|---|---|---|---|---|---|"]
    for r in rep["runs"]:
        md.append("| %s | %d | %s | %d | %d | %d | %.0f |" % (r["committee"], r["q"], r["contract"], r["deploy_gas"], r["items"], r["total_item_gas"], r["total_item_gas"] / r["items"]))
    md += ["", "| Committee | q | Task | Items | Correct accept | Wrong accept | No quorum | Coverage | Selective accuracy | Wrong-accept rate |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for s in summary:
        md.append("| %s | %d | %s | %d | %d | %d | %d | %.3f | %s | %.3f |" % (
            s["committee"], s["q"], s["task"], s["items"], s["correct_accept"], s["wrong_accept"], s["no_quorum"], s["coverage"],
            "n/a" if s["selective_accuracy"] is None else "%.3f" % s["selective_accuracy"], s["wrong_accept_rate"]))
    md += ["", "Coverage and selective accuracy are on the 200-item samples only, with no CIs; the full-item estimates are in results/sizing/exploratory_report.md.", ""]
    with open(os.path.join(OUT, "chain_report.md"), "w", encoding="utf8", newline="\n") as f:
        f.write("\n".join(md))
    print("mismatches", len(mism))


if __name__ == "__main__":
    main()
