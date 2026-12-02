import datetime
import json
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable
FULL = ["qwen2.5-7b-q4", "qwen2.5-7b-q8", "qwen2.5-14b-q4", "llama3.1-8b-q4", "llama3.1-8b-q8",
        "gemma4-e4b-q4", "gemma4-e4b-q8", "mistral-7b-q4", "mistral-7b-q8"]
CORE = ["qwen2.5-7b-q4", "qwen2.5-14b-q4", "llama3.1-8b-q4", "gemma4-e4b-q8", "mistral-7b-q4"]
CPU_MODEL = "qwen2.5-7b-q4"
CACHE_OFF = ["qwen2.5-7b-q4", "llama3.1-8b-q4"]
LOG = os.path.join(ROOT, "results", "grid", "grid_progress.jsonl")
CPU_ITEMS = os.path.join(ROOT, "config", "cpu_subset_ids.json")


def base(model, runtime="llamacpp", conc=1, ctx=8192, restart=0, cache="prefix", tag="grid", hardware="gpu"):
    return ["--model", model, "--runtime", runtime, "--hardware", hardware, "--concurrency", str(conc),
            "--ctx-per-slot", str(ctx), "--restart", str(restart), "--cache", cache, "--tag", tag]


def plan(models):
    out = []
    for m in models:
        out.append(("A", m, base(m, restart=1)))
        out.append(("B", m, base(m, runtime="ollama")))
        if m in CORE:
            for r in (2, 3, 4):
                out.append(("C", m, base(m, restart=r)))
            out.append(("D", m, base(m, tag="grid-faoff") + ["--override", "flash_attn=off"]))
            out.append(("E", m, base(m, tag="grid-ub512") + ["--override", "batch=512", "--override", "ubatch=512"]))
            out.append(("F1", m, base(m, ctx=3072)))
            out.append(("F2", m, base(m, conc=4, ctx=3072)))
        if m == CPU_MODEL:
            out.append(("G", m, base(m, hardware="cpu", tag="grid-cpu300") + ["--items", CPU_ITEMS]))
        if m in CACHE_OFF:
            out.append(("H", m, base(m, cache="off")))
    return out


def main():
    models = sys.argv[1:] or FULL
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    for block, model, args in plan(models):
        t0 = time.time()
        start = datetime.datetime.now().isoformat(timespec="seconds")
        p = subprocess.run([PY, "-X", "utf8", os.path.join(ROOT, "harness", "replay.py")] + args,
                           capture_output=True, text=True, encoding="utf8", errors="replace")
        tail = (p.stdout + p.stderr).strip().splitlines()[-3:]
        rec = {"block": block, "model": model, "args": args, "start": start, "elapsed_s": round(time.time() - t0, 1),
               "returncode": p.returncode, "spill_warning": any("WARNING: CUDA0" in l for l in (p.stdout + p.stderr).splitlines()),
               "tail": tail}
        with open(LOG, "a", encoding="utf8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(block, model, rec["elapsed_s"], p.returncode, tail[-1] if tail else "", flush=True)
    print("grid done", flush=True)


if __name__ == "__main__":
    main()
