import argparse
import datetime
import hashlib
import json
import os
import subprocess
import threading
from concurrent.futures import ThreadPoolExecutor

from models import MODELS, blob_path
from prompts import DEFAULT_FORMAT, FORMATS, Renderer, parse_answer, prompt_version, user_message
from runtimes import RUNTIMES, fit_report, load_settings

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPLIT_DIRS = {"eval": ("runs", "run_meta"), "dev": ("dev_runs", "dev_run_meta"), "confirm": ("confirm_runs", "confirm_run_meta"),
              "confirm2": ("confirm2_runs", "confirm2_run_meta")}
DATA_FILES = {"confirm2": ("confirm", "_2")}
TASKS = ["mnli_en", "snli_en", "xnli_bn"]
THINK_MARKERS = ("<|channel", "<|think", "<think", "thought\n")


def config_id(a, s):
    cid = "%s__%s__%s__c%dx%d__r%d__cache-%s__%s__%s" % (
        a.model, a.runtime, a.hardware, a.concurrency, a.ctx_per_slot, a.restart, a.cache, s["settings_version"],
        prompt_version(a.format))
    return cid + ("__" + a.tag if a.tag else "")


def load_items(split, task, limit):
    folder, suffix = DATA_FILES.get(split, (split, ""))
    with open(os.path.join(ROOT, "data", folder, task + suffix + ".jsonl"), encoding="utf8") as f:
        rows = [json.loads(l) for l in f]
    return rows[:limit] if limit else rows


def done_ids(path):
    if not os.path.exists(path):
        return set()
    out = set()
    with open(path, encoding="utf8") as f:
        for l in f:
            if not l.strip():
                continue
            try:
                r = json.loads(l)
            except ValueError:
                continue
            if r.get("error") is None:
                out.add(r["item_id"])
    return out


def parse_override(text):
    k, v = text.split("=", 1)
    if v.lstrip("-").isdigit():
        v = int(v)
    return k, v


def marker_path(meta_dir, cid):
    return os.path.join(meta_dir, cid + ".done")


def gpu_mem():
    out = subprocess.run(["nvidia-smi", "--query-gpu=memory.used,memory.total", "--format=csv,noheader,nounits"],
                         capture_output=True, text=True).stdout.strip()
    used, total = [int(x) for x in out.split(",")]
    return {"used_mib": used, "total_mib": total}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True, choices=sorted(MODELS))
    ap.add_argument("--runtime", required=True, choices=sorted(RUNTIMES))
    ap.add_argument("--hardware", default="gpu", choices=["gpu", "cpu"])
    ap.add_argument("--concurrency", type=int, default=1)
    ap.add_argument("--restart", type=int, default=0)
    ap.add_argument("--cache", default=None)
    ap.add_argument("--tasks", nargs="+", default=TASKS)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--format", default=None, choices=sorted(FORMATS))
    ap.add_argument("--split", default="eval", choices=sorted(SPLIT_DIRS))
    ap.add_argument("--ctx-per-slot", type=int, default=0)
    ap.add_argument("--tag", default="")
    ap.add_argument("--override", action="append", default=[])
    ap.add_argument("--items", default="")
    a = ap.parse_args()
    s = load_settings()
    overrides = dict(parse_override(o) for o in a.override)
    for k, v in overrides.items():
        if k not in s:
            raise SystemExit("unknown setting " + k)
        s[k] = v
    subset = None
    if a.items:
        with open(a.items, encoding="utf8") as f:
            subset = json.load(f)
    a.cache = a.cache or s["default_cache_mode"]
    a.format = a.format or s.get("prompt_format", DEFAULT_FORMAT)
    a.ctx_per_slot = a.ctx_per_slot or s["ctx_per_slot"][str(a.concurrency)]
    cid = config_id(a, s)
    RUNS = os.path.join(ROOT, "results", SPLIT_DIRS[a.split][0])
    META = os.path.join(ROOT, "results", SPLIT_DIRS[a.split][1])
    max_tokens = FORMATS[a.format]["max_tokens"]
    os.makedirs(RUNS, exist_ok=True)
    os.makedirs(META, exist_ok=True)
    out_path = os.path.join(RUNS, cid + ".jsonl")
    if os.path.exists(marker_path(META, cid)):
        print(cid, "complete, skipped")
        return
    renderer = Renderer(a.model)
    template_sha = hashlib.sha256(renderer.template_src.encode("utf8")).hexdigest()
    chash = hashlib.sha256(json.dumps({
        "model": a.model, "digest": MODELS[a.model].get("digest"), "runtime": a.runtime, "hardware": a.hardware,
        "concurrency": a.concurrency, "ctx_per_slot": a.ctx_per_slot, "restart": a.restart, "cache": a.cache,
        "settings": s, "format": a.format, "template_sha256": template_sha, "split": a.split, "tag": a.tag,
        "items": subset}, sort_keys=True).encode()).hexdigest()[:16]
    planned = []
    for t in a.tasks:
        for it in load_items(a.split, t, a.limit):
            if subset is None or it["id"] in subset:
                planned.append((t, it))
    seen = done_ids(out_path)
    work = [(t, it) for t, it in planned if it["id"] not in seen]
    if not work:
        with open(marker_path(META, cid), "w", encoding="utf8") as f:
            json.dump({"config_id": cid, "config_hash": chash, "n_items": len(planned),
                       "completed": datetime.datetime.now().isoformat(timespec="seconds")}, f)
        print(cid, "nothing to do, marker written")
        return
    gpu_before = gpu_mem()
    srv = RUNTIMES[a.runtime](a.model, s, a.concurrency, a.cache, cid, hardware=a.hardware, ctx_per_slot=a.ctx_per_slot).start()
    meta = {
        "config_id": cid, "model": a.model, "model_info": MODELS[a.model], "gguf_path": blob_path(a.model),
        "runtime": a.runtime, "runtime_build": srv.build, "hardware": a.hardware, "concurrency": a.concurrency,
        "restart": a.restart, "cache_mode": a.cache, "cache_setting": s["cache_modes"][a.cache][a.runtime],
        "settings": s, "prompt_format": a.format, "prompt_version": prompt_version(a.format), "max_tokens": max_tokens,
        "split": a.split, "ctx_per_slot": a.ctx_per_slot, "tag": a.tag, "overrides": overrides,
        "items_file": a.items or None, "n_planned": len(planned), "n_resumed_from": len(planned) - len(work),
        "config_hash": chash, "template_sha256": template_sha,
        "bos_stripped_from_render": True, "server_cmdline": srv.runner_cmdline(),
        "server_log": srv.log_path, "ready_s": srv.ready_s, "gpu_before": gpu_before, "gpu_loaded": gpu_mem(),
        "started": datetime.datetime.now().isoformat(timespec="seconds"),
    }
    lock = threading.Lock()
    fout = open(out_path, "a", encoding="utf8", newline="\n")

    def one(job):
        task, item = job
        prompt = renderer.raw_prompt(user_message(task, item, a.format), strip_bos=True)
        try:
            r = srv.complete(prompt, max_tokens)
            err = None
        except Exception as e:
            r, err = {}, repr(e)
        raw = r.get("raw_output")
        parsed = parse_answer(raw, a.format) if err is None else None
        row = {
            "item_id": item["id"], "task": task, "config_id": cid, "model": a.model, "runtime": a.runtime,
            "hardware": a.hardware, "concurrency": a.concurrency, "ctx_per_slot": a.ctx_per_slot, "restart": a.restart,
            "cache_mode": a.cache, "prompt_format": a.format, "split": a.split,
            "gold": item["label"], "raw_output": raw, "parsed_label": parsed, "parse_failure": parsed is None,
            "correct": parsed == item["label"] if parsed is not None else None,
            "latency_s": round(r.get("latency_s", 0.0), 4), "prompt_tokens": r.get("prompt_tokens"),
            "prompt_tokens_evaluated": r.get("prompt_tokens_evaluated"), "cached_tokens": r.get("cached_tokens"),
            "completion_tokens": r.get("completion_tokens"), "top_logprobs_first": r.get("top_logprobs_first"),
            "stop_type": r.get("stop_type"), "slot_id": r.get("slot_id"), "config_hash": chash,
            "thinking_present": bool(r.get("thinking")) or any(m in (raw or "") for m in THINK_MARKERS),
            "error": err,
        }
        with lock:
            fout.write(json.dumps(row, ensure_ascii=False) + "\n")
            fout.flush()
        return row

    runner_mem = srv.runner_memory()
    try:
        with ThreadPoolExecutor(max_workers=a.concurrency) as ex:
            rows = list(ex.map(one, work))
        meta["gpu_after"] = gpu_mem()
    finally:
        fout.close()
        srv.stop()
    meta["load_fit"] = fit_report(srv.log_path, runner_mem)
    if meta["load_fit"]["spill_suspected"]:
        print("WARNING: CUDA0 buffers exceed dedicated VRAM, spill to shared memory suspected", meta["load_fit"])
    meta["finished"] = datetime.datetime.now().isoformat(timespec="seconds")
    meta["n_items"] = len(rows)
    meta_path = os.path.join(META, cid + ".json")
    if os.path.exists(meta_path):
        with open(meta_path, encoding="utf8") as f:
            old = json.load(f)
        meta["previous_segments"] = old.pop("previous_segments", []) + [old]
    with open(meta_path, "w", encoding="utf8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    if all(it["id"] in done_ids(out_path) for _, it in planned):
        with open(marker_path(META, cid), "w", encoding="utf8") as f:
            json.dump({"config_id": cid, "config_hash": chash, "n_items": len(planned), "completed": meta["finished"]}, f)
    else:
        print("WARNING: run incomplete, no marker written", cid)
    fails = sum(r["parse_failure"] for r in rows)
    acc = [r["correct"] for r in rows if r["correct"] is not None]
    print("%s items=%d parse_fail=%d acc=%.3f" % (cid, len(rows), fails, sum(acc) / len(rows)))


if __name__ == "__main__":
    main()
