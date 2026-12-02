import itertools
import json
import math
import os
import random
import statistics

from models import MODELS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS = os.path.join(ROOT, "results", "runs")
META = os.path.join(ROOT, "results", "run_meta")
DEV_RUNS = os.path.join(ROOT, "results", "dev_runs")
OUT = os.path.join(ROOT, "results", "grid")
TASKS = ["mnli_en", "snli_en", "xnli_bn"]
FULL = ["qwen2.5-7b-q4", "qwen2.5-7b-q8", "qwen2.5-14b-q4", "llama3.1-8b-q4", "llama3.1-8b-q8",
        "gemma4-e4b-q4", "gemma4-e4b-q8", "mistral-7b-q4", "mistral-7b-q8"]
CORE = ["qwen2.5-7b-q4", "qwen2.5-14b-q4", "llama3.1-8b-q4", "gemma4-e4b-q8", "mistral-7b-q4"]
PV = "v4__nli-itemfirst-v1-p2"
VARIANTS = {
    "screen": "llamacpp__gpu__c1x8192__r0__cache-prefix__%s__screen" % PV,
    "ref": "llamacpp__gpu__c1x8192__r1__cache-prefix__%s__grid" % PV,
    "ollama": "ollama__gpu__c1x8192__r0__cache-prefix__%s__grid" % PV,
    "restart2": "llamacpp__gpu__c1x8192__r2__cache-prefix__%s__grid" % PV,
    "restart3": "llamacpp__gpu__c1x8192__r3__cache-prefix__%s__grid" % PV,
    "restart4": "llamacpp__gpu__c1x8192__r4__cache-prefix__%s__grid" % PV,
    "fa_off": "llamacpp__gpu__c1x8192__r0__cache-prefix__%s__grid-faoff" % PV,
    "ubatch512": "llamacpp__gpu__c1x8192__r0__cache-prefix__%s__grid-ub512" % PV,
    "c1x3072": "llamacpp__gpu__c1x3072__r0__cache-prefix__%s__grid" % PV,
    "c4x3072": "llamacpp__gpu__c4x3072__r0__cache-prefix__%s__grid" % PV,
    "cpu": "llamacpp__cpu__c1x8192__r0__cache-prefix__%s__grid-cpu300" % PV,
    "cache_off": "llamacpp__gpu__c1x8192__r0__cache-off__%s__grid" % PV,
}
BLOCK = {"screen": "screen", "ref": "A", "ollama": "B", "restart2": "C", "restart3": "C", "restart4": "C", "fa_off": "D",
         "ubatch512": "E", "c1x3072": "F1", "c4x3072": "F2", "cpu": "G", "cache_off": "H"}
G1_VARIANTS = ["ollama", "fa_off", "ubatch512", "c4x3072", "cpu"]
REPLICAS = ["ref", "ollama", "fa_off", "ubatch512", "c4x3072"]
INFRA_POOL = ["screen", "restart2", "restart3", "restart4", "c1x3072", "cache_off"]
RESTARTS = ["screen", "ref", "restart2", "restart3", "restart4"]
CODE = {"entailment": 0, "neutral": 1, "contradiction": 2}
PF = 3
BOOT = 2000
SEED = 2027
LETTER_TO_LABEL = {"A": "contradiction", "B": "entailment", "C": "neutral"}


def r4(x):
    return None if x is None else round(x, 4) + 0.0


def load_run(model, variant):
    cid = model + "__" + VARIANTS[variant]
    p = os.path.join(RUNS, cid + ".jsonl")
    if not os.path.exists(p):
        return None
    rows = {}
    n_err = 0
    with open(p, encoding="utf8") as f:
        for l in f:
            if not l.strip():
                continue
            r = json.loads(l)
            if r.get("error") is not None:
                n_err += 1
                continue
            rows[r["item_id"]] = r
    meta_p = os.path.join(META, cid + ".json")
    meta = json.load(open(meta_p, encoding="utf8")) if os.path.exists(meta_p) else {}
    segs = meta.get("previous_segments", []) + [meta] if meta else []
    spill = any((s.get("load_fit") or {}).get("spill_suspected") for s in segs)
    complete = os.path.exists(os.path.join(META, cid + ".done")) or (variant == "screen" and bool(meta))
    return {"cid": cid, "rows": rows, "error_rows": n_err, "meta": meta, "spill": spill, "complete": complete,
            "planned": meta.get("n_planned", meta.get("n_items")), "segments": len(segs)}


def label(r):
    return CODE[r["parsed_label"]] if r["parsed_label"] else PF


def err(r):
    return 0 if r["correct"] else 1


def phi_lists(x, y):
    n = len(x)
    if n == 0:
        return None
    sa, sb = sum(x), sum(y)
    sab = sum(a * b for a, b in zip(x, y))
    d = sa * (n - sa) * sb * (n - sb)
    return None if d == 0 else (n * sab - sa * sb) / math.sqrt(d)


def pair_phi(ra, rb, ids):
    common = [i for i in ids if i in ra and i in rb]
    return phi_lists([err(ra[i]) for i in common], [err(rb[i]) for i in common])


def mean_phi(runs, ids):
    vals = [pair_phi(a, b, ids) for a, b in itertools.combinations(runs, 2)]
    vals = [v for v in vals if v is not None]
    return sum(vals) / len(vals) if vals else None


def n_eff(n, rho):
    if n == 1:
        return 1.0
    return None if rho is None else n / (1 + (n - 1) * rho)


def boot_prop(flags, seed):
    rng = random.Random(seed)
    n = len(flags)
    ms = sorted(sum(rng.choices(flags, k=n)) / n for _ in range(BOOT))
    return [ms[int(0.025 * BOOT)], ms[int(0.975 * BOOT) - 1]]


def top_letter_prob(r):
    top = r.get("top_logprobs_first") or []
    p = {"A": 0.0, "B": 0.0, "C": 0.0}
    for t in top:
        tok = (t.get("token") or "").strip().lstrip("(")
        if tok in p and t.get("logprob") is not None:
            p[tok] += math.exp(t["logprob"])
    s = sum(p.values())
    return None if s == 0 else max(p.values()) / s


def plurality(cols):
    out = []
    for row in zip(*cols):
        c = [0, 0, 0]
        for v in row:
            if v < PF:
                c[v] += 1
        mx = max(c)
        if mx == 0:
            out.append(None)
            continue
        if c.count(mx) > 1:
            out.append(next(v for v in row if v < PF and c[v] == mx))
        else:
            out.append(c.index(mx))
    return out


def ids_for(task, runs):
    sets = [set(i for i in r["rows"] if r["rows"][i]["task"] == task) for r in runs]
    return sorted(set.intersection(*sets)) if sets else []


def main():
    models = FULL + [m for m in MODELS if m not in FULL and os.path.exists(os.path.join(RUNS, m + "__" + VARIANTS["screen"] + ".jsonl"))]
    runs = {m: {v: load_run(m, v) for v in VARIANTS} for m in models}
    S = {"models": models, "core": CORE, "inventory": [], "flips": [], "borderline": {}, "jaccard": {}, "replica_committees": {},
         "g4": {}, "g3": {}, "g1": {}, "g2": {}, "block_a_vs_screen": []}
    for m in models:
        for v in VARIANTS:
            r = runs[m][v]
            if r is None:
                continue
            pfs = sum(1 for x in r["rows"].values() if x["parse_failure"])
            S["inventory"].append({"model": m, "variant": v, "block": BLOCK[v], "config_id": r["cid"], "items": len(r["rows"]),
                                   "planned": r["planned"], "complete": r["complete"], "request_error_rows": r["error_rows"],
                                   "parse_failures": pfs, "spill_suspected": r["spill"], "segments": r["segments"],
                                   "sec_per_item": r4(statistics.mean(x["latency_s"] for x in r["rows"].values())) if r["rows"] else None})
    for m in models:
        ref = runs[m]["ref"]
        if ref is None:
            continue
        for v in VARIANTS:
            if v == "ref" or runs[m][v] is None:
                continue
            for t in TASKS:
                ids = ids_for(t, [ref, runs[m][v]])
                if not ids:
                    continue
                flags = [1 if label(ref["rows"][i]) != label(runs[m][v]["rows"][i]) else 0 for i in ids]
                ci = boot_prop(flags, "%s|%s|%s|%d" % (m, v, t, SEED))
                S["flips"].append({"model": m, "variant": v, "block": BLOCK[v], "task": t, "n": len(ids), "flips": sum(flags),
                                   "flip_rate": r4(sum(flags) / len(ids)), "ci95": [r4(x) for x in ci],
                                   "g1_variant": v in G1_VARIANTS,
                                   "flip_items": [i for i, f in zip(ids, flags) if f]})
        if runs[m]["c4x3072"] is not None and runs[m]["c1x3072"] is not None:
            for t in TASKS:
                a, b = runs[m]["c1x3072"], runs[m]["c4x3072"]
                ids = ids_for(t, [a, b])
                flags = [1 if label(a["rows"][i]) != label(b["rows"][i]) else 0 for i in ids]
                S["flips"].append({"model": m, "variant": "c4x3072_vs_c1x3072", "block": "F2 vs F1", "task": t, "n": len(ids),
                                   "flips": sum(flags), "flip_rate": r4(sum(flags) / len(ids)),
                                   "ci95": [r4(x) for x in boot_prop(flags, "%s|f2f1|%s|%d" % (m, t, SEED))], "g1_variant": False,
                                   "flip_items": [i for i, f in zip(ids, flags) if f]})
    for f in S["flips"]:
        if f["variant"] == "screen":
            S["block_a_vs_screen"].append({k: f[k] for k in ("model", "task", "n", "flips", "flip_rate", "ci95")})
    g1 = {}
    for t in TASKS:
        rates = [f["flip_rate"] for f in S["flips"] if f["task"] == t and f["g1_variant"]]
        med = statistics.median(rates) if rates else None
        per_build = {}
        for m in models:
            members = [runs[m][v] for v in ["ref"] + G1_VARIANTS if runs[m][v] is not None]
            if len(members) < 2:
                continue
            ids = sorted(i for i in members[0]["rows"] if members[0]["rows"][i]["task"] == t)
            per_build[m] = r4(mean_phi([x["rows"] for x in members], ids))
        vals = [v for v in per_build.values() if v is not None]
        g1[t] = {"pairs": len(rates), "median_flip_rate": r4(med), "cond1_median_le_0_03": med is not None and med <= 0.03,
                 "mean_phi_per_build": per_build, "builds_below_0_90": [m for m, v in per_build.items() if v is not None and v < 0.90],
                 "mean_of_build_means": r4(sum(vals) / len(vals)) if vals else None,
                 "cond2_every_build_ge_0_90": bool(vals) and all(v >= 0.90 for v in vals)}
    c1_fail = sum(1 for t in TASKS if not g1[t]["cond1_median_le_0_03"])
    c2_fail = sum(1 for t in TASKS if not g1[t]["cond2_every_build_ge_0_90"])
    S["g1"] = {"per_task": g1, "cond1_failed_tasks": c1_fail, "cond2_failed_tasks": c2_fail,
               "verdict": "refuted" if c1_fail >= 2 or c2_fail >= 2 else "not refuted",
               "operationalization": "condition 1: median flip rate over all (model, G1 variant) pairs on the task; condition 2: within each build, mean pairwise error phi over the reference and its G1 variants, each pair on its common items, required for every build; G1 variants: Ollama, flash attention off, ubatch 512, 4-parallel at 3072, CPU"}
    groups = {"english": ["mnli_en", "snli_en"], "bangla": ["xnli_bn"], "all": TASKS}
    for gname, ts in groups.items():
        probs = []
        none = 0
        for f in S["flips"]:
            if f["task"] not in ts or not f["g1_variant"]:
                continue
            ref = runs[f["model"]]["ref"]["rows"]
            for i in f["flip_items"]:
                p = top_letter_prob(ref[i])
                if p is None:
                    none += 1
                else:
                    probs.append(p)
        n = len(probs) + none
        shares = {str(th): r4(sum(1 for p in probs if p < th) / n) if n else None for th in (0.5, 0.7, 0.9)}
        allp = []
        for m in models:
            ref = runs[m]["ref"]
            if ref is None:
                continue
            allp += [top_letter_prob(x) for x in ref["rows"].values() if x["task"] in ts]
        allp = [p for p in allp if p is not None]
        base = {str(th): r4(sum(1 for p in allp if p < th) / len(allp)) if allp else None for th in (0.5, 0.7, 0.9)}
        S["borderline"][gname] = {"flips": n, "no_letter_in_top10": none, "share_below": shares,
                                  "share_of_all_reference_items_below": base}
        S["g2"][gname] = {"share_below_0_7": shares["0.7"], "verdict": None if shares["0.7"] is None else (
            "supported" if shares["0.7"] >= 0.70 else "not supported")}
    for m in CORE:
        if m not in runs:
            continue
        flipsets = {}
        for f in S["flips"]:
            if f["model"] == m and f["variant"] not in ("screen", "c4x3072_vs_c1x3072"):
                for gname, ts in (("english", ["mnli_en", "snli_en"]), ("bangla", ["xnli_bn"])):
                    if f["task"] in ts:
                        flipsets.setdefault(gname, {}).setdefault(f["variant"], set()).update(f["flip_items"])
        out = {}
        for gname, d in flipsets.items():
            rows = []
            for a, b in itertools.combinations(sorted(d), 2):
                u = d[a] | d[b]
                rows.append({"a": a, "b": b, "size_a": len(d[a]), "size_b": len(d[b]), "intersection": len(d[a] & d[b]),
                             "jaccard": r4(len(d[a] & d[b]) / len(u)) if u else None})
            out[gname] = rows
        S["jaccard"][m] = out
    for m in CORE:
        if m not in runs or any(runs[m][v] is None for v in REPLICAS):
            continue
        S["replica_committees"][m] = {}
        S["g4"][m] = {}
        for t in TASKS:
            ids = ids_for(t, [runs[m][v] for v in REPLICAS])
            gold = [CODE[runs[m]["ref"]["rows"][i]["gold"]] for i in ids]
            labs = {v: [label(runs[m][v]["rows"][i]) for i in ids] for v in REPLICAS}
            table = []
            for k in range(2, len(REPLICAS) + 1):
                accs, phis = [], []
                for sub in itertools.combinations(REPLICAS, k):
                    pred = plurality([labs[v] for v in sub])
                    accs.append(sum(1 for p, g in zip(pred, gold) if p == g) / len(ids))
                    phis.append(mean_phi([runs[m][v]["rows"] for v in sub], ids))
                ph = [p for p in phis if p is not None]
                mp = sum(ph) / len(ph) if ph else None
                table.append({"k": k, "subsets": len(accs), "mean_plurality_acc": r4(sum(accs) / len(accs)), "mean_phi": r4(mp),
                              "n_eff": r4(n_eff(k, mp))})
            S["replica_committees"][m][t] = {"n_items": len(ids), "single_ref_acc": r4(sum(1 for i in ids if runs[m]["ref"]["rows"][i]["correct"]) / len(ids)),
                                             "rows": table}
            rows_of = {v: runs[m][v]["rows"] for v in REPLICAS}
            base_rho = mean_phi(list(rows_of.values()), ids)
            base_ne = n_eff(len(REPLICAS), base_rho)
            avg = {v: statistics.mean([x for x in (pair_phi(rows_of[v], rows_of[w], ids) for w in REPLICAS if w != v) if x is not None] or [1.0])
                   for v in REPLICAS}
            worst = max(REPLICAS, key=lambda v: (avg[v], -REPLICAS.index(v)))
            rest = [rows_of[v] for v in REPLICAS if v != worst]
            infra = []
            for c in INFRA_POOL:
                if runs[m][c] is None:
                    continue
                rho_c = statistics.mean([x for x in (pair_phi(runs[m][c]["rows"], r, ids) for r in rest) if x is not None] or [1.0])
                infra.append((rho_c, c))
            infra_choice = min(infra)[1] if infra else None
            infra_ne = n_eff(len(REPLICAS), mean_phi(rest + [runs[m][infra_choice]["rows"]], ids)) if infra_choice else None
            swaps = []
            for o in CORE:
                if MODELS[o]["family"] == MODELS[m]["family"] or o not in runs or runs[o]["ref"] is None:
                    continue
                ne = n_eff(len(REPLICAS), mean_phi(rest + [runs[o]["ref"]["rows"]], ids))
                swaps.append({"build": o, "n_eff": r4(ne), "gain": r4(ne - base_ne) if ne is not None and base_ne is not None else None})
            gains = [s["gain"] for s in swaps if s["gain"] is not None]
            mg = statistics.mean(gains) if gains else None
            ig = infra_ne - base_ne if infra_ne is not None and base_ne is not None else None
            S["g4"][m][t] = {"replica_committee": REPLICAS, "replica_n_eff": r4(base_ne), "replica_mean_phi": r4(base_rho),
                             "most_correlated_replica": worst, "infra_replacement": infra_choice, "infra_n_eff": r4(infra_ne),
                             "infra_gain": r4(ig), "model_swaps": swaps, "mean_model_swap_gain": r4(mg),
                             "min_model_swap_gain": r4(min(gains)) if gains else None,
                             "verdict": None if mg is None or ig is None else ("supported" if mg > ig else "not supported")}
    for m in models:
        inst = [v for v in RESTARTS if runs[m][v] is not None]
        if len(inst) < 2:
            continue
        S["g3"][m] = {"instances": inst}
        for t in TASKS:
            ids = ids_for(t, [runs[m][v] for v in inst])
            same = sum(1 for i in ids if len({label(runs[m][v]["rows"][i]) for v in inst}) == 1)
            S["g3"][m][t] = {"n": len(ids), "all_identical": same, "share_identical": r4(same / len(ids)) if ids else None,
                             "meets_0_995": bool(ids) and same / len(ids) >= 0.995}
    cells = [(m, t) for m in S["g3"] for t in TASKS if len(S["g3"][m]["instances"]) == 5]
    S["g3_verdict"] = {"cells_with_5_instances": len(cells), "cells_meeting": sum(1 for m, t in cells if S["g3"][m][t]["meets_0_995"]),
                       "verdict": "supported" if cells and all(S["g3"][m][t]["meets_0_995"] for m, t in cells) else "not supported",
                       "ollama_restarts": "not run; no block in the grid restarts Ollama"}
    cpu = runs.get("qwen2.5-7b-q4", {}).get("cpu")
    if cpu:
        segs = cpu["meta"].get("previous_segments", []) + [cpu["meta"]]
        S["cpu_time"] = {"items": len(cpu["rows"]), "mean_latency_s": r4(statistics.mean(x["latency_s"] for x in cpu["rows"].values())),
                         "wall_s_per_item": r4(sum(
                             (__import__("datetime").datetime.fromisoformat(s["finished"]) - __import__("datetime").datetime.fromisoformat(s["started"])).total_seconds()
                             for s in segs if s.get("finished")) / len(cpu["rows"]))}
    prog = os.path.join(OUT, "grid_progress.jsonl")
    if os.path.exists(prog):
        recs = [json.loads(l) for l in open(prog, encoding="utf8") if l.strip()]
        blocks = {}
        for r in recs:
            blocks[r["block"]] = blocks.get(r["block"], 0) + r["elapsed_s"]
        S["block_elapsed_h"] = {k: round(v / 3600, 2) for k, v in blocks.items()}
        S["failed_launches"] = [r for r in recs if r["returncode"] != 0]
    for f in S["flips"]:
        f["n_flip_items"] = len(f.pop("flip_items"))
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "grid_summary.json"), "w", encoding="utf8") as f:
        json.dump(S, f, ensure_ascii=False, indent=1)
    md = report(S)
    with open(os.path.join(OUT, "grid_report.md"), "w", encoding="utf8", newline="\n") as f:
        f.write(md)
    print(md)


def ci(c):
    return "%.3f to %.3f" % (c[0], c[1])


def report(S):
    md = ["# Grid report", "",
          "Pre-registration: config/preregistration.md (sha256 in results/run_meta/preregistration.sha256). Reference run: Block A (llama.cpp b12835, c1x8192, cache prefix, settings v4, letters-p2, restart instance 2). A parse failure is its own label in flip rates and an error in phi. Intervals: percentile bootstrap over items, 2000 resamples, seed 2027.",
          "", "## Run inventory and data quality", "",
          "| Model | Variant | Block | Items | Planned | Complete | Request error rows | Parse failures | Spill | Mean latency s |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for r in S["inventory"]:
        md.append("| %s | %s | %s | %d | %s | %s | %d | %d | %s | %s |" % (r["model"], r["variant"], r["block"], r["items"], r["planned"],
                                                                   "yes" if r["complete"] else "**no**", r["request_error_rows"],
                                                                   r["parse_failures"], "**yes**" if r["spill_suspected"] else "no", r["sec_per_item"]))
    if S.get("block_elapsed_h"):
        md += ["", "Block wall time (hours): " + ", ".join("%s %.2f" % kv for kv in S["block_elapsed_h"].items()) + "."]
    if S.get("cpu_time"):
        md += ["", "CPU arm (Block G): %d items, mean request latency %.2f s, wall time per item %.2f s." % (
            S["cpu_time"]["items"], S["cpu_time"]["mean_latency_s"], S["cpu_time"]["wall_s_per_item"])]
    md += ["", "## Block A against the screen run (same flags, restart instances 1 and 2)", "",
           "| Model | Task | n | Flips | Rate | 95% CI |", "|---|---|---|---|---|---|"]
    for r in S["block_a_vs_screen"]:
        md.append("| %s | %s | %d | %d | %.4f | %s |" % (r["model"], r["task"], r["n"], r["flips"], r["flip_rate"], ci(r["ci95"])))
    for gname, ts in (("English", ["mnli_en", "snli_en"]), ("Bangla", ["xnli_bn"])):
        md += ["", "## Flip rates against the reference, %s" % gname, "",
               "| Model | Variant | Block | Task | n | Flips | Rate | 95% CI | G1 variant |", "|---|---|---|---|---|---|---|---|---|"]
        for f in S["flips"]:
            if f["task"] in ts and f["variant"] != "screen":
                md.append("| %s | %s | %s | %s | %d | %d | %.4f | %s | %s |" % (f["model"], f["variant"], f["block"], f["task"], f["n"],
                                                                        f["flips"], f["flip_rate"], ci(f["ci95"]), "yes" if f["g1_variant"] else "no"))
    md += ["", "## Borderline items", "",
           "Normalized top-letter probability: probability mass of A, B and C among the reference run's top 10 first-token logprobs, normalized over the three letters.", "",
           "| Set | G1 flips | No letter in top 10 | Share below 0.5 | Below 0.7 | Below 0.9 | All reference items below 0.5 / 0.7 / 0.9 |",
           "|---|---|---|---|---|---|---|"]
    for g, b in S["borderline"].items():
        a = b["share_of_all_reference_items_below"]
        md.append("| %s | %d | %d | %s | %s | %s | %s / %s / %s |" % (g, b["flips"], b["no_letter_in_top10"], b["share_below"]["0.5"],
                                                                 b["share_below"]["0.7"], b["share_below"]["0.9"], a["0.5"], a["0.7"], a["0.9"]))
    md += ["", "## Jaccard overlap of flip sets across variants (core builds)", ""]
    for m, d in S["jaccard"].items():
        for g, rows in d.items():
            md += ["%s, %s:" % (m, g), "", "| Variant A | Variant B | Flips A | Flips B | Both | Jaccard |", "|---|---|---|---|---|---|"]
            for r in rows:
                md.append("| %s | %s | %d | %d | %d | %s |" % (r["a"], r["b"], r["size_a"], r["size_b"], r["intersection"], r["jaccard"]))
            md.append("")
    md += ["## Replica committees per build (reference, Ollama, flash attention off, ubatch 512, 4-parallel)", "",
           "Mean over all subsets of size k. Tie rule from config/prompt_selection.json; replicas share one dev accuracy, so ties go to the first replica in the order listed.", "",
           "| Build | Task | Single ref acc | k | Subsets | Mean plurality acc | Mean phi | n_eff |", "|---|---|---|---|---|---|---|---|"]
    for m, d in S["replica_committees"].items():
        for t in TASKS:
            if t not in d:
                continue
            for r in d[t]["rows"]:
                md.append("| %s | %s | %.3f | %d | %d | %.3f | %s | %s |" % (m, t, d[t]["single_ref_acc"], r["k"], r["subsets"],
                                                                      r["mean_plurality_acc"], r["mean_phi"], r["n_eff"]))
    md += ["", "## G1", "", "Operationalization: " + S["g1"]["operationalization"] + ".", "",
           "| Task | Pairs | Median flip rate | Median at most 0.03 | Mean of build mean phi | Builds below 0.90 | Every build at least 0.90 |",
           "|---|---|---|---|---|---|---|"]
    for t, g in S["g1"]["per_task"].items():
        md.append("| %s | %d | %s | %s | %s | %s | %s |" % (t, g["pairs"], g["median_flip_rate"], g["cond1_median_le_0_03"],
                                                          g["mean_of_build_means"], ", ".join(g["builds_below_0_90"]) or "none",
                                                          g["cond2_every_build_ge_0_90"]))
    md += ["", "Condition 1 failed on %d tasks, condition 2 failed on %d tasks. G1 verdict: **%s**." % (
        S["g1"]["cond1_failed_tasks"], S["g1"]["cond2_failed_tasks"], S["g1"]["verdict"]), "",
           "Per build mean phi: " + "; ".join("%s: %s" % (t, ", ".join("%s %s" % kv for kv in g["mean_phi_per_build"].items()))
                                              for t, g in S["g1"]["per_task"].items()) + ".",
           "", "## G2", "", "| Set | Share of G1 flips below 0.7 | Verdict (at least 0.70) |", "|---|---|---|"]
    for g, v in S["g2"].items():
        md.append("| %s | %s | %s |" % (g, v["share_below_0_7"], v["verdict"]))
    md += ["", "## G3", "", "Instances: screen (r0), Block A (r1), Block C (r2 to r4). Share of items where every instance gives the same label.", "",
           "| Build | Instances | Task | n | All identical | Share | At least 0.995 |", "|---|---|---|---|---|---|---|"]
    for m, d in S["g3"].items():
        for t in TASKS:
            if t in d:
                md.append("| %s | %d | %s | %d | %d | %s | %s |" % (m, len(d["instances"]), t, d[t]["n"], d[t]["all_identical"],
                                                                 d[t]["share_identical"], d[t]["meets_0_995"]))
    g3 = S["g3_verdict"]
    md += ["", "Cells with 5 instances: %d, meeting the threshold: %d. G3 verdict: **%s**. Ollama restarts: %s." % (
        g3["cells_with_5_instances"], g3["cells_meeting"], g3["verdict"], g3["ollama_restarts"]),
           "", "## G4", "",
           "Replica committee: reference, Ollama, flash attention off, ubatch 512, 4-parallel. The most correlated replica (highest mean phi to the other four) is replaced either by the least correlated infrastructure run not in the committee (screen, restarts, c1x3072, cache off) or by the reference run of each different-family core build; model swap gain is the mean over those builds.", "",
           "| Build | Task | Replica n_eff | Replaced | Infra replacement | Infra gain | Mean model swap gain | Min model swap gain | Verdict |",
           "|---|---|---|---|---|---|---|---|---|"]
    for m, d in S["g4"].items():
        for t in TASKS:
            if t in d:
                x = d[t]
                md.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (m, t, x["replica_n_eff"], x["most_correlated_replica"],
                                                                       x["infra_replacement"], x["infra_gain"], x["mean_model_swap_gain"],
                                                                       x["min_model_swap_gain"], x["verdict"]))
    md.append("")
    return "\n".join(md)


if __name__ == "__main__":
    main()
