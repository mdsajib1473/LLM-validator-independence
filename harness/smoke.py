import json
import math
import os
import subprocess
import sys
from collections import defaultdict

from models import Q4_SMOKE
from prompts import prompt_version
from runtimes import load_settings

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable
TASKS = ["mnli_en", "snli_en", "xnli_bn"]
N = 50
RUNTIMES = ["llamacpp", "ollama"]
CACHE = "prefix"
CTX = int(os.environ.get("SMOKE_CTX", "8192"))


def run_path(model, runtime, s):
    cid = "%s__%s__gpu__c1x%d__r0__cache-%s__%s__%s" % (model, runtime, CTX, CACHE, s["settings_version"],
                                                       prompt_version(s["prompt_format"]))
    return cid, os.path.join(ROOT, "results", "runs", cid + ".jsonl")


def wilson_low(k, n, z=1.96):
    if n == 0:
        return 0.0
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    r = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (c - r) / d


def analyze(s):
    manifest = json.load(open(os.path.join(ROOT, "data", "eval", "subsets_manifest.json"), encoding="utf8"))
    out = []
    for m in Q4_SMOKE:
        rows = {}
        for rt in RUNTIMES:
            _, p = run_path(m, rt, s)
            rows[rt] = [json.loads(l) for l in open(p, encoding="utf8")] if os.path.exists(p) else []
        for t in TASKS:
            base = manifest["tasks"][t]["majority_baseline"]
            per = {}
            for rt in RUNTIMES:
                rs = [r for r in rows[rt] if r["task"] == t]
                n = len(rs)
                k = sum(1 for r in rs if r["correct"])
                per[rt] = {
                    "n": n, "acc": round(k / n, 3) if n else None, "acc_wilson_low": round(wilson_low(k, n), 3),
                    "parse_fail_rate": round(sum(r["parse_failure"] for r in rs) / n, 3) if n else None,
                    "sec_per_item": round(sum(r["latency_s"] for r in rs) / n, 4) if n else None,
                    "thinking_rows": sum(1 for r in rs if r["thinking_present"]),
                    "errors": sum(1 for r in rs if r["error"]),
                    "below_or_near_baseline": wilson_low(k, n) <= base,
                }
            a = {r["item_id"]: r for r in rows["llamacpp"] if r["task"] == t}
            b = {r["item_id"]: r for r in rows["ollama"] if r["task"] == t}
            common = sorted(set(a) & set(b))
            flips = [i for i in common if a[i]["parsed_label"] != b[i]["parsed_label"]]
            raw_diff = [i for i in common if a[i]["raw_output"] != b[i]["raw_output"]]
            tok_diff = [i for i in common if a[i]["prompt_tokens"] != b[i]["prompt_tokens"]]
            cache_diff = [i for i in common if a[i]["cached_tokens"] != b[i]["cached_tokens"]]
            out.append({"model": m, "task": t, "majority_baseline": base, "llamacpp": per["llamacpp"], "ollama": per["ollama"],
                        "n_paired": len(common), "label_flip_rate": round(len(flips) / len(common), 3) if common else None,
                        "flipped_items": flips, "raw_output_diff": len(raw_diff),
                        "prompt_token_mismatch": len(tok_diff), "cached_token_mismatch": len(cache_diff)})
    return out


def main():
    s = load_settings()
    if "--analyze-only" not in sys.argv:
        for m in Q4_SMOKE:
            for rt in RUNTIMES:
                subprocess.run([PY, "-X", "utf8", os.path.join(ROOT, "harness", "replay.py"), "--model", m, "--runtime", rt,
                                "--cache", CACHE, "--limit", str(N), "--ctx-per-slot", str(CTX), "--tasks"] + TASKS, check=True)
    res = analyze(s)
    os.makedirs(os.path.join(ROOT, "results", "smoke"), exist_ok=True)
    name = "smoke_q4_%s_%s_c1x%d.json" % (s["settings_version"], s["prompt_format"], CTX)
    with open(os.path.join(ROOT, "results", "smoke", name), "w", encoding="utf8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    for r in res:
        L, O = r["llamacpp"], r["ollama"]
        flag = " FLAG" if L["below_or_near_baseline"] or O["below_or_near_baseline"] else ""
        print("%-16s %-8s acc lc %.2f ol %.2f | pf lc %.2f ol %.2f | s/item lc %.3f ol %.3f | flip %.2f | tokmis %d cachemis %d%s" % (
            r["model"], r["task"], L["acc"], O["acc"], L["parse_fail_rate"], O["parse_fail_rate"], L["sec_per_item"],
            O["sec_per_item"], r["label_flip_rate"], r["prompt_token_mismatch"], r["cached_token_mismatch"], flag))


if __name__ == "__main__":
    main()
