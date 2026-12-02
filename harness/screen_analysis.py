import collections
import glob
import json
import math
import os

from models import MODELS
from prompts import LABELS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS = os.path.join(ROOT, "results", "runs")
META = os.path.join(ROOT, "results", "run_meta")
OUT = os.path.join(ROOT, "results", "screen")
TASKS = ["mnli_en", "snli_en", "xnli_bn"]
ORDER = ["qwen2.5-7b-q4", "qwen2.5-7b-q8", "qwen2.5-14b-q4", "llama3.1-8b-q4", "llama3.1-8b-q8",
         "gemma4-e4b-q4", "gemma4-e4b-q8", "mistral-7b-q4", "mistral-7b-q8"]
SHORT = {"qwen2.5-7b-q4": "Qw7-Q4", "qwen2.5-7b-q8": "Qw7-Q8", "qwen2.5-14b-q4": "Qw14-Q4", "llama3.1-8b-q4": "Ll8-Q4",
         "llama3.1-8b-q8": "Ll8-Q8", "gemma4-e4b-q4": "GmA-Q4", "gemma4-e4b-q8": "GmB-Q8", "mistral-7b-q4": "Mi7-Q4",
         "mistral-7b-q8": "Mi7-Q8"}
FLOOR = 0.334
SUFFIX = "__llamacpp__gpu__c1x8192__r0__cache-prefix__v4__nli-itemfirst-v1-p2__screen"


def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    r = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (c - r) / d, (c + r) / d


def phi(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    vx = sum((a - mx) ** 2 for a in x)
    vy = sum((b - my) ** 2 for b in y)
    if vx == 0 or vy == 0:
        return None
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / math.sqrt(vx * vy)


def kish(members, err):
    n = len(members)
    vals = [phi(err[a], err[b]) for i, a in enumerate(members) for b in members[i + 1:]]
    vals = [v for v in vals if v is not None]
    if n < 2 or not vals:
        return {"n": n, "rho_bar": None, "n_eff": None}
    rho = sum(vals) / len(vals)
    return {"n": n, "rho_bar": round(rho, 4), "n_eff": round(n / (1 + (n - 1) * rho), 3), "pairs": len(vals)}


def majority_acc(members, votes, gold):
    ok = 0
    ties = 0
    for i, g in enumerate(gold):
        c = collections.Counter(votes[m][i] for m in members if votes[m][i] is not None)
        top = c.most_common()
        if not top or (len(top) > 1 and top[0][1] == top[1][1]):
            ties += 1
            continue
        ok += top[0][0] == g
    return {"acc": round(ok / len(gold), 4), "ties_or_no_votes": ties}


def load():
    data = {}
    for m in ORDER:
        p = os.path.join(RUNS, m + SUFFIX + ".jsonl")
        if not os.path.exists(p):
            continue
        rows = [json.loads(l) for l in open(p, encoding="utf8")]
        meta = json.load(open(os.path.join(META, m + SUFFIX + ".json"), encoding="utf8"))
        data[m] = {"rows": {r["item_id"]: r for r in rows}, "meta": meta}
    return data


def matrix_md(members, err, flagged):
    head = "| |" + "|".join(SHORT[m] + ("*" if m in flagged else "") for m in members) + "|"
    sep = "|---|" + "|".join("---" for _ in members) + "|"
    lines = [head, sep]
    for a in members:
        cells = []
        for b in members:
            v = 1.0 if a == b else phi(err[a], err[b])
            cells.append("n/a" if v is None else "%.2f" % v)
        lines.append("| " + SHORT[a] + ("*" if a in flagged else "") + " |" + "|".join(cells) + "|")
    return "\n".join(lines)


def main():
    os.makedirs(OUT, exist_ok=True)
    data = load()
    models = [m for m in ORDER if m in data]
    summary = {"models": models, "per_model_task": [], "per_task": {}, "runs": {}}
    md = ["# Accuracy screen", "",
          "llama.cpp b12835, RTX 3060, one request at a time, 8192 context, cache prefix, settings v4, letters-p2, 1,000 items per task.",
          "Floor: lower bound of the 95 percent Wilson interval above 0.334. `*` marks a model below the floor on that task.",
          "GmA-Q4 and GmB-Q8 are two different Gemma 4 E4B builds, not a quantization pair.", ""]
    for m in models:
        meta = data[m]["meta"]
        fit = meta["load_fit"]
        summary["runs"][m] = {"config_id": meta["config_id"], "n_items": meta["n_items"], "layers": fit["layers_offloaded"],
                              "cuda0_required_mib": fit["cuda0_required_mib"], "dedicated_mib": fit["dedicated_mib"],
                              "shared_mib": fit["shared_mib"], "host_model_buffer_mib": fit["host_model_buffer_mib"],
                              "spill_suspected": fit["spill_suspected"], "build": meta["runtime_build"],
                              "errors": sum(1 for r in data[m]["rows"].values() if r["error"])}
    md += ["## Runs and VRAM check", "", "| Model | Items | Layers on GPU | CUDA0 needed MiB | Dedicated MiB | Host model buffer MiB | Spill | Request errors |",
           "|---|---|---|---|---|---|---|---|"]
    for m in models:
        r = summary["runs"][m]
        md.append("| %s | %d | %s | %.0f | %s | %.0f | %s | %d |" % (m, r["n_items"], r["layers"], r["cuda0_required_mib"],
                                                                   r["dedicated_mib"], r["host_model_buffer_mib"],
                                                                   "yes" if r["spill_suspected"] else "no", r["errors"]))
    md += ["", "## Accuracy per model and task", "",
           "| Model | Task | Accuracy | 95% CI | Clears floor | Entailment | Neutral | Contradiction | Parse failures |",
           "|---|---|---|---|---|---|---|---|---|"]
    errs_all = {}
    for t in TASKS:
        ids = sorted(i for i in data[models[0]]["rows"] if data[models[0]]["rows"][i]["task"] == t)
        for m in models:
            ids = [i for i in ids if i in data[m]["rows"]]
        gold = [data[models[0]]["rows"][i]["gold"] for i in ids]
        err, votes, clears, flagged = {}, {}, [], []
        for m in models:
            rs = [data[m]["rows"][i] for i in ids]
            k = sum(1 for r in rs if r["correct"])
            n = len(rs)
            lo, hi = wilson(k, n)
            dist = collections.Counter(r["parsed_label"] or "parse_fail" for r in rs)
            ok = lo > FLOOR
            (clears if ok else flagged).append(m)
            err[m] = [0 if r["correct"] else 1 for r in rs]
            votes[m] = [r["parsed_label"] for r in rs]
            rec = {"model": m, "task": t, "n": n, "acc": round(k / n, 4), "ci95": [round(lo, 4), round(hi, 4)],
                   "clears_floor": ok, "answer_dist": {x: dist.get(x, 0) for x in LABELS},
                   "parse_failures": dist.get("parse_fail", 0),
                   "parse_failure_examples": [r["raw_output"] for r in rs if r["parse_failure"]][:3]}
            summary["per_model_task"].append(rec)
            md.append("| %s | %s | %.3f | %.3f to %.3f | %s | %d | %d | %d | %d |" % (
                m, t, rec["acc"], lo, hi, "yes" if ok else "**no**", rec["answer_dist"]["entailment"],
                rec["answer_dist"]["neutral"], rec["answer_dist"]["contradiction"], rec["parse_failures"]))
        errs_all[t] = (ids, err, votes, gold, clears, flagged)
        summary["per_task"][t] = {
            "n_items": len(ids), "clear_floor": clears, "flagged": flagged,
            "phi_primary": {a: {b: phi(err[a], err[b]) for b in clears} for a in clears},
            "phi_all": {a: {b: phi(err[a], err[b]) for b in models} for a in models},
            "kish_primary": kish(clears, err), "kish_all": kish(models, err),
            "majority_primary": majority_acc(clears, votes, gold) if clears else None,
            "majority_all": majority_acc(models, votes, gold),
        }
    for t in TASKS:
        ids, err, votes, gold, clears, flagged = errs_all[t]
        pt = summary["per_task"][t]
        md += ["", "## %s" % t, "",
               "Clear the floor: %s. Below the floor: %s." % (", ".join(clears) or "none", ", ".join(flagged) or "none"), "",
               "Primary phi matrix (models that clear the floor):", "", matrix_md(clears, err, set()), "",
               "Sensitivity phi matrix (all models, `*` below the floor):", "", matrix_md(models, err, set(flagged)), "",
               "Kish effective votes: primary n=%d, mean phi %s, n_eff %s; sensitivity n=%d, mean phi %s, n_eff %s." % (
                   pt["kish_primary"]["n"], pt["kish_primary"]["rho_bar"], pt["kish_primary"]["n_eff"],
                   pt["kish_all"]["n"], pt["kish_all"]["rho_bar"], pt["kish_all"]["n_eff"]),
               "Plurality vote accuracy: primary %s, sensitivity %s (ties count as errors)." % (
                   pt["majority_primary"], pt["majority_all"])]
    en_ids, en_err, en_votes, en_gold = [], {m: [] for m in models}, {m: [] for m in models}, []
    for t in ["mnli_en", "snli_en"]:
        ids, err, votes, gold, _, _ = errs_all[t]
        en_ids += ids
        en_gold += gold
        for m in models:
            en_err[m] += err[m]
            en_votes[m] += votes[m]
    en_primary = [m for m in models if m in summary["per_task"]["mnli_en"]["clear_floor"] and m in summary["per_task"]["snli_en"]["clear_floor"]]
    en_flagged = [m for m in models if m not in en_primary]
    summary["english_pooled"] = {
        "n_items": len(en_ids), "primary_members": en_primary, "flagged": en_flagged,
        "kish_primary": kish(en_primary, en_err), "kish_all": kish(models, en_err),
        "majority_primary": majority_acc(en_primary, en_votes, en_gold) if en_primary else None,
        "majority_all": majority_acc(models, en_votes, en_gold),
        "phi_primary": {a: {b: phi(en_err[a], en_err[b]) for b in en_primary} for a in en_primary},
    }
    ep = summary["english_pooled"]
    md += ["", "## English committee, pooled mnli_en and snli_en (2,000 items)", "",
           "Primary members (clear the floor on both English tasks): %s. Flagged: %s." % (", ".join(en_primary), ", ".join(en_flagged) or "none"), "",
           matrix_md(models, en_err, set(en_flagged)), "",
           "Kish effective votes: primary n=%d, mean phi %s, n_eff %s; sensitivity n=%d, mean phi %s, n_eff %s." % (
               ep["kish_primary"]["n"], ep["kish_primary"]["rho_bar"], ep["kish_primary"]["n_eff"],
               ep["kish_all"]["n"], ep["kish_all"]["rho_bar"], ep["kish_all"]["n_eff"]),
           "Plurality vote accuracy: primary %s, sensitivity %s." % (ep["majority_primary"], ep["majority_all"])]
    with open(os.path.join(OUT, "screen_summary.json"), "w", encoding="utf8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)
    with open(os.path.join(OUT, "screen_report.md"), "w", encoding="utf8", newline="\n") as f:
        f.write("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
