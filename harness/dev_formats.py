import collections
import json
import os
import subprocess
import sys

from models import Q4_SMOKE
from prompts import FORMATS, LABELS, prompt_version
from runtimes import load_settings

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable
TASKS = ["mnli_en", "snli_en", "xnli_bn"]
RUNTIME = "llamacpp"
FMTS = ["letters-p0", "letters-p1", "letters-p2", "words"]


def path_for(model, fmt, s):
    cid = "%s__%s__gpu__c1x%d__r0__cache-%s__%s__%s" % (model, RUNTIME, s["ctx_per_slot"]["1"], s["default_cache_mode"],
                                                          s["settings_version"], prompt_version(fmt))
    return os.path.join(ROOT, "results", "dev_runs", cid + ".jsonl")


def summarize(s):
    table = []
    for m in Q4_SMOKE:
        for fmt in FMTS:
            p = path_for(m, fmt, s)
            rows = [json.loads(l) for l in open(p, encoding="utf8")]
            for t in TASKS + ["all"]:
                rs = [r for r in rows if t == "all" or r["task"] == t]
                n = len(rs)
                dist = collections.Counter(r["parsed_label"] or "PARSE_FAIL" for r in rs)
                letters = collections.Counter((r["raw_output"] or "").strip()[:1] for r in rs if r["parsed_label"])
                recall = {lab: round(sum(1 for r in rs if r["gold"] == lab and r["parsed_label"] == lab) /
                                     max(1, sum(1 for r in rs if r["gold"] == lab)), 3) for lab in LABELS}
                table.append({
                    "model": m, "format": fmt, "task": t, "n": n,
                    "acc": round(sum(1 for r in rs if r["correct"]) / n, 3),
                    "macro_recall_min": min(recall.values()), "recall": recall,
                    "parse_fail_rate": round(dist.get("PARSE_FAIL", 0) / n, 3),
                    "answer_dist": {k: dist.get(k, 0) for k in LABELS + ["PARSE_FAIL"]},
                    "max_label_share": round(max(dist.get(k, 0) for k in LABELS) / n, 3),
                    "first_char_dist": dict(letters),
                    "parse_fail_examples": [r["raw_output"] for r in rs if r["parse_failure"]][:3],
                })
    return table


def main():
    s = load_settings()
    if "--analyze-only" not in sys.argv:
        for m in Q4_SMOKE:
            for fmt in FMTS:
                subprocess.run([PY, "-X", "utf8", os.path.join(ROOT, "harness", "replay.py"), "--model", m, "--runtime", RUNTIME,
                                "--split", "dev", "--format", fmt, "--tasks"] + TASKS, check=True)
    table = summarize(s)
    os.makedirs(os.path.join(ROOT, "results", "dev"), exist_ok=True)
    with open(os.path.join(ROOT, "results", "dev", "format_selection.json"), "w", encoding="utf8") as f:
        json.dump(table, f, ensure_ascii=False, indent=1)
    for r in table:
        if r["task"] == "all":
            print("%-16s %-11s acc %.3f minrecall %.2f pf %.3f maxshare %.2f dist %s" % (
                r["model"], r["format"], r["acc"], r["macro_recall_min"], r["parse_fail_rate"], r["max_label_share"], r["answer_dist"]))


if __name__ == "__main__":
    main()
