import datetime
import json
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable
CANDIDATES = ["phi4-14b-q4", "gemma3-12b-q4"]
THRESHOLD = 0.75
OUT = os.path.join(ROOT, "results", "grid", "block_i.json")
LOG = os.path.join(ROOT, "results", "grid", "grid_progress.jsonl")
DEV = "__llamacpp__gpu__c1x8192__r0__cache-prefix__v4__nli-itemfirst-v1-p2"


def run(block, model, args, script="replay.py"):
    t0 = time.time()
    start = datetime.datetime.now().isoformat(timespec="seconds")
    p = subprocess.run([PY, "-X", "utf8", os.path.join(ROOT, "harness", script)] + args,
                       capture_output=True, text=True, encoding="utf8", errors="replace")
    text = p.stdout + p.stderr
    rec = {"block": block, "model": model, "args": args, "start": start, "elapsed_s": round(time.time() - t0, 1),
           "returncode": p.returncode, "spill_warning": "WARNING: CUDA0" in text, "tail": text.strip().splitlines()[-3:]}
    with open(LOG, "a", encoding="utf8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(block, model, rec["elapsed_s"], p.returncode, rec["tail"][-1] if rec["tail"] else "", flush=True)
    return p.returncode, text


def base(model, runtime="llamacpp", restart=0, tag="grid"):
    return ["--model", model, "--runtime", runtime, "--hardware", "gpu", "--concurrency", "1", "--ctx-per-slot", "8192",
            "--restart", str(restart), "--cache", "prefix", "--tag", tag]


def dev_acc(model):
    rows = [json.loads(l) for l in open(os.path.join(ROOT, "results", "dev_runs", model + DEV + ".jsonl"), encoding="utf8")]
    out = {}
    for t in ("mnli_en", "snli_en", "xnli_bn"):
        rs = [r for r in rows if r["task"] == t]
        out[t] = round(sum(1 for r in rs if r["correct"]) / len(rs), 4)
    out["mean_english"] = round((out["mnli_en"] + out["snli_en"]) / 2, 4)
    out["parse_failures"] = sum(1 for r in rows if r["parse_failure"])
    return out


def main():
    res = {"threshold_mean_english_dev": THRESHOLD, "candidates": {}}
    for m in CANDIDATES:
        rc, text = run("I-preflight", m, [m], script="preflight.py")
        info = {"preflight_rc": rc, "preflight_head": text.strip().splitlines()[:1]}
        rc, _ = run("I-dev", m, ["--model", m, "--runtime", "llamacpp", "--concurrency", "1", "--ctx-per-slot", "8192",
                                 "--cache", "prefix", "--restart", "0", "--split", "dev"])
        info["dev"] = dev_acc(m) if rc == 0 else None
        info["admitted"] = bool(info["dev"]) and info["dev"]["mean_english"] >= THRESHOLD
        res["candidates"][m] = info
        with open(OUT, "w", encoding="utf8") as f:
            json.dump(res, f, ensure_ascii=False, indent=1)
    for m in CANDIDATES:
        if not res["candidates"][m]["admitted"]:
            continue
        run("I-screen", m, base(m, tag="screen"))
        run("I-A", m, base(m, restart=1))
        run("I-B", m, base(m, runtime="ollama"))
    res["finished"] = datetime.datetime.now().isoformat(timespec="seconds")
    with open(OUT, "w", encoding="utf8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("block I done", flush=True)


if __name__ == "__main__":
    main()
