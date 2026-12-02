import json
import os
import sys

from models import MODELS, Q4_SMOKE
from prompts import Renderer, user_message
from runtimes import LlamaServer, OllamaServer, http, load_settings

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "results", "preflight")


def first_items(n=3):
    with open(os.path.join(ROOT, "data", "eval", "mnli_en.jsonl"), encoding="utf8") as f:
        return [json.loads(next(f)) for _ in range(n)]


def lp_map(top):
    return {t["token"]: round(t["logprob"], 3) for t in (top or [])}


def raw_completion(srv, prompt, s):
    body = {"prompt": prompt, "n_predict": 1, "temperature": 0.0, "top_k": 1, "seed": s["seed"],
            "cache_prompt": False, "n_probs": 5, "stream": False}
    r = http(srv.base + "/completion", body)
    probs = r.get("completion_probabilities") or []
    top = probs[0].get("top_logprobs", []) if probs else []
    return {"prompt_n": r["timings"]["prompt_n"], "top": lp_map(top), "out": r.get("content")}


def main(keys):
    s = load_settings()
    report = {}
    for key in keys:
        r = Renderer(key)
        rep = {"model": key, "gguf_add_bos_token": r.add_bos_flag, "bos_text": r.bos_text, "bos_id": r.bos_id, "items": []}
        prompts = [r.raw_prompt(user_message("mnli_en", it), strip_bos=True) for it in first_items()]
        ls = LlamaServer(key, s, 1, "off", "boscheck").start()
        try:
            for p in prompts:
                with_sp = ls.tokenize(p, True)
                no_sp = ls.tokenize(p, False)
                ids = [t["id"] for t in no_sp]
                as_string = raw_completion(ls, p, s)
                tok_with_bos = raw_completion(ls, [r.bos_id] + ids, s)
                tok_no_bos = raw_completion(ls, ids, s)
                rep["items"].append({
                    "tokenize_add_special_first": [with_sp[0]["id"], with_sp[0]["piece"]],
                    "tokenize_plain_first": [no_sp[0]["id"], no_sp[0]["piece"]],
                    "n_add_special": len(with_sp), "n_plain": len(no_sp),
                    "llamacpp_string_prompt_n": as_string["prompt_n"],
                    "llamacpp_string_top": as_string["top"],
                    "llamacpp_tokens_with_bos_top": tok_with_bos["top"],
                    "llamacpp_tokens_without_bos_top": tok_no_bos["top"],
                    "string_equals_with_bos": as_string["top"] == tok_with_bos["top"],
                    "string_equals_without_bos": as_string["top"] == tok_no_bos["top"],
                })
        finally:
            ls.stop()
        ol = OllamaServer(key, s, 1, "prefix", "boscheck").start()
        try:
            for i, p in enumerate(prompts):
                out = ol.complete(p, 1)
                it = rep["items"][i]
                it["ollama_prompt_eval_count"] = out["prompt_tokens"]
                it["ollama_top"] = lp_map(out["top_logprobs_first"])
                lw = it["llamacpp_tokens_with_bos_top"]
                lo = it["llamacpp_tokens_without_bos_top"]
                common_w = [t for t in it["ollama_top"] if t in lw]
                common_o = [t for t in it["ollama_top"] if t in lo]
                it["ollama_max_abs_diff_vs_with_bos"] = max([abs(it["ollama_top"][t] - lw[t]) for t in common_w] or [None]) if common_w else None
                it["ollama_max_abs_diff_vs_without_bos"] = max([abs(it["ollama_top"][t] - lo[t]) for t in common_o]) if common_o else None
        finally:
            ol.stop()
        it0 = rep["items"]
        rep["bos_present_llamacpp"] = all(x["llamacpp_string_prompt_n"] == x["n_plain"] + 1 and x["string_equals_with_bos"] for x in it0)
        rep["bos_present_ollama"] = all(x["ollama_prompt_eval_count"] == x["n_plain"] + 1 for x in it0)
        report[key] = rep
        print(json.dumps({k: rep[k] for k in ("model", "gguf_add_bos_token", "bos_present_llamacpp", "bos_present_ollama")}))
        for x in it0:
            print("   n_plain", x["n_plain"], "n_special", x["n_add_special"], "lc_prompt_n", x["llamacpp_string_prompt_n"],
                  "ol_count", x["ollama_prompt_eval_count"], "first", x["tokenize_add_special_first"],
                  "str==withBOS", x["string_equals_with_bos"], "str==noBOS", x["string_equals_without_bos"],
                  "ol_diff_withBOS", x["ollama_max_abs_diff_vs_with_bos"], "ol_diff_noBOS", x["ollama_max_abs_diff_vs_without_bos"])
            print("     withBOS", x["llamacpp_tokens_with_bos_top"], "noBOS", x["llamacpp_tokens_without_bos_top"], "ollama", x["ollama_top"])
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "bos_check.json"), "w", encoding="utf8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1:] or Q4_SMOKE)
