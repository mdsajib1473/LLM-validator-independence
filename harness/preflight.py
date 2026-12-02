import json
import os
import subprocess
import sys

from models import MODELS, Q4_SMOKE, blob_path
from prompts import Renderer, user_message
from runtimes import LLAMA_SERVER, LlamaServer, OllamaServer, http, load_settings, wait_ready

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "results", "preflight")
TASKS = ["mnli_en", "snli_en", "xnli_bn"]


def items(task, n):
    with open(os.path.join(ROOT, "data", "eval", task + ".jsonl"), encoding="utf8") as f:
        return [json.loads(next(f)) for _ in range(n)]


def jinja_reference(key, contents):
    port = 8092
    log = open(os.path.join(OUT, "jinja_%s.log" % key), "w", encoding="utf8")
    p = subprocess.Popen([LLAMA_SERVER, "-m", blob_path(key), "-c", "2048", "-ngl", "0", "--jinja",
                          "--host", "127.0.0.1", "--port", str(port), "--no-webui", "--fit", "off"],
                         stdout=log, stderr=subprocess.STDOUT)
    base = "http://127.0.0.1:%d" % port
    try:
        wait_ready(lambda: http(base + "/health", timeout=5).get("status") == "ok", p, 300)
        outs = []
        for c in contents:
            body = {"messages": [{"role": "user", "content": c}], "add_generation_prompt": True}
            if MODELS[key]["family"] == "gemma4":
                body["chat_template_kwargs"] = {"enable_thinking": False}
            outs.append(http(base + "/apply-template", body)["prompt"])
        return outs
    finally:
        p.terminate()
        p.wait(30)
        log.close()


MODE = os.environ.get("CACHE_MODE", "prefix")


def run_items(server, r, contents, s):
    counts, cached, outs, think = [], [], [], []
    for c in contents:
        out = server.complete(r.raw_prompt(c, strip_bos=True), s["max_tokens"])
        counts.append(out["prompt_tokens"])
        cached.append(out["cached_tokens"])
        outs.append(out["raw_output"])
        think.append(out.get("thinking"))
    return counts, cached, outs, think


def probe(server, r, contents, s):
    p0 = r.raw_prompt(contents[0], strip_bos=True)
    a = server.complete(p0, s["max_tokens"])
    b = server.complete(p0, s["max_tokens"])
    c1 = server.complete(r.raw_prompt(contents[1], strip_bos=True), s["max_tokens"])
    fresh = items("mnli_en", 30)[29]
    c2 = server.complete(r.raw_prompt(user_message("mnli_en", fresh), strip_bos=True), s["max_tokens"])
    return {
        "same_prompt_twice": [(a["prompt_tokens"], a["cached_tokens"]), (b["prompt_tokens"], b["cached_tokens"])],
        "earlier_item_again": (c1["prompt_tokens"], c1["cached_tokens"]),
        "unseen_item": (c2["prompt_tokens"], c2["cached_tokens"]),
    }


def main(keys):
    os.makedirs(OUT, exist_ok=True)
    s = load_settings()
    report = {}
    sample = [(t, it) for t in TASKS for it in items(t, 7)][:20]
    for key in keys:
        rep = {"model": key}
        r = Renderer(key)
        contents = [user_message(t, it) for t, it in sample]
        mine = [r.render(c) for c in contents]
        mine_stripped = [r.raw_prompt(c, strip_bos=True) for c in contents]
        ref = jinja_reference(key, contents[:5])
        rep["template_match_llamacpp_jinja_bos_stripped"] = [a == b for a, b in zip(mine_stripped[:5], ref)]
        if not all(rep["template_match_llamacpp_jinja_bos_stripped"]):
            i = next(j for j, (x, y) in enumerate(zip(mine_stripped[0], ref[0] + "\0" * len(mine_stripped[0]))) if x != y)
            rep["template_diff_example"] = {"at": i, "mine": mine_stripped[0][max(0, i - 60):i + 120],
                                            "llamacpp": ref[0][max(0, i - 60):i + 120]}

        ls = LlamaServer(key, s, 1, cache=MODE, tag="preflight").start()
        try:
            full = mine[0]
            stripped = r.raw_prompt(contents[0], strip_bos=True)
            t_full_special = ls.tokenize(full, True)
            t_full_plain = ls.tokenize(full, False)
            t_strip_special = ls.tokenize(stripped, True)
            rep["bos_text"] = r.bos_text
            rep["tok_first3"] = {
                "rendered_add_special": [(t["id"], t["piece"]) for t in t_full_special[:3]],
                "rendered_no_special": [(t["id"], t["piece"]) for t in t_full_plain[:3]],
                "bos_stripped_add_special": [(t["id"], t["piece"]) for t in t_strip_special[:3]],
            }
            rep["answer_tokens_after_prompt"] = {
                L: [(t["id"], t["piece"]) for t in ls.tokenize(stripped + L, True)[len(t_strip_special):]] for L in "ABC"}
            rep["double_bos_if_not_stripped"] = (len(t_full_special) > 1 and t_full_special[0]["id"] == t_full_special[1]["id"])
            lc_counts, lc_cached, lc_out, _ = run_items(ls, r, contents, s)
            rep["llamacpp_cache_probe"] = probe(ls, r, contents, s)
            rep["llamacpp_cmdline"] = ls.runner_cmdline()
        finally:
            ls.stop()

        ol = OllamaServer(key, s, 1, cache=MODE, tag="preflight").start()
        try:
            rep["ollama_runner_cmdline"] = ol.runner_cmdline()
            ol_counts, ol_cached, ol_out, ol_think = run_items(ol, r, contents, s)
            rep["ollama_cache_probe"] = probe(ol, r, contents, s)
        finally:
            ol.stop()
        rep["cached_tokens_llamacpp"] = lc_cached
        rep["cached_tokens_ollama"] = ol_cached
        rep["cached_match"] = sum(1 for x, y in zip(lc_cached, ol_cached) if x == y)
        rep["prompt_tokens_llamacpp"] = lc_counts
        rep["prompt_tokens_ollama"] = ol_counts
        rep["token_count_match"] = sum(1 for x, y in zip(lc_counts, ol_counts) if x == y)
        rep["outputs_llamacpp"] = lc_out
        rep["outputs_ollama"] = ol_out
        rep["ollama_thinking_fields"] = [t for t in ol_think if t]
        rep["outputs_match"] = sum(1 for x, y in zip(lc_out, ol_out) if x == y)
        rep["thinking_marker_in_output"] = any(m in o for o in lc_out + ol_out for m in ("<|channel", "thought", "<think", "<|think"))
        report[key] = rep
        print(json.dumps({k: rep.get(k) for k in ("model", "template_match_llamacpp_jinja_bos_stripped", "template_diff_example", "tok_first3", "double_bos_if_not_stripped",
                                              "answer_tokens_after_prompt", "token_count_match", "cached_match", "outputs_match", "llamacpp_cache_probe", "ollama_cache_probe",
                                              "thinking_marker_in_output")}, ensure_ascii=False), flush=True)
        print("  llamacpp counts", lc_counts, flush=True)
        print("  ollama   counts", ol_counts, flush=True)
        print("  cached lc", lc_cached, flush=True)
        print("  cached ol", ol_cached, flush=True)
        print("  runner", rep["ollama_runner_cmdline"], flush=True)
        print("  out lc", lc_out[:8], "ol", ol_out[:8], flush=True)
    with open(os.path.join(OUT, "preflight_%s.json" % "_".join(keys) if len(keys) == 1 else os.path.join(OUT, "preflight.json")), "w", encoding="utf8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1:] or Q4_SMOKE)
