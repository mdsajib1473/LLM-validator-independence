import datetime
import json
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable
BUILDS = ["qwen2.5-7b-q4", "qwen2.5-7b-q8", "qwen2.5-14b-q4", "llama3.1-8b-q4", "llama3.1-8b-q8",
          "gemma4-e4b-q4", "gemma4-e4b-q8", "mistral-7b-q4", "mistral-7b-q8", "phi4-14b-q4"]
REPLICA_BUILDS = ["qwen2.5-14b-q4", "llama3.1-8b-q4"]
LOG = os.path.join(ROOT, "results", "confirm", "confirm_progress.jsonl")
GRID_LOG = os.path.join(ROOT, "results", "grid", "grid_progress.jsonl")
GRID_BLOCK = {"ref": ("A", "I-A"), "ollama": ("B", "I-B"), "fa_off": ("D",), "ubatch512": ("E",), "c4x3072": ("F2",)}


def base(model, runtime="llamacpp", conc=1, ctx=8192, tag="confirm"):
    return ["--model", model, "--runtime", runtime, "--hardware", "gpu", "--concurrency", str(conc), "--ctx-per-slot", str(ctx),
            "--restart", "1", "--cache", "prefix", "--tag", tag, "--split", "confirm"]


def plan():
    out = []
    for m in BUILDS:
        out.append(("ref", m, base(m)))
        if m in REPLICA_BUILDS:
            out.append(("ollama", m, base(m, runtime="ollama")))
            out.append(("fa_off", m, base(m, tag="confirm-faoff") + ["--override", "flash_attn=off"]))
            out.append(("ubatch512", m, base(m, tag="confirm-ub512") + ["--override", "batch=512", "--override", "ubatch=512"]))
            out.append(("c4x3072", m, base(m, conc=4, ctx=3072)))
    return out


def estimate(p):
    recs = [json.loads(l) for l in open(GRID_LOG, encoding="utf8")]
    total = 0.0
    rows = []
    for variant, m, _ in p:
        el = [r["elapsed_s"] for r in recs if r["model"] == m and r["block"] in GRID_BLOCK[variant] and r["returncode"] == 0]
        s = el[0] if el else None
        rows.append((variant, m, s))
        total += s or 0
    return rows, total


def main():
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    p = plan()
    rows, total = estimate(p)
    for v, m, s in rows:
        print("estimate", v, m, "%.0f s" % s if s else "no grid timing", flush=True)
    print("estimated total %.2f h for %d runs of 3000 items" % (total / 3600, len(p)), flush=True)
    for variant, model, args in p:
        t0 = time.time()
        start = datetime.datetime.now().isoformat(timespec="seconds")
        r = subprocess.run([PY, "-X", "utf8", os.path.join(ROOT, "harness", "replay.py")] + args,
                           capture_output=True, text=True, encoding="utf8", errors="replace")
        text = r.stdout + r.stderr
        tail = text.strip().splitlines()[-3:]
        rec = {"variant": variant, "model": model, "args": args, "start": start, "elapsed_s": round(time.time() - t0, 1),
               "returncode": r.returncode, "spill_warning": "WARNING: CUDA0" in text, "incomplete": "WARNING: run incomplete" in text,
               "tail": tail}
        with open(LOG, "a", encoding="utf8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(variant, model, rec["elapsed_s"], r.returncode, tail[-1] if tail else "", flush=True)
    print("confirm runs done", flush=True)


if __name__ == "__main__":
    main()
