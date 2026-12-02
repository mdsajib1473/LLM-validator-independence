import csv
import itertools
import json
import math
import os
import random
from collections import Counter
from operator import mul

import grid_analysis as ga
from models import MODELS

ROOT = ga.ROOT
OUT = os.path.join(ROOT, "results", "sizing")
BUILDS = ga.FULL + ["phi4-14b-q4"]
RUN_VARIANTS = [v for v in ga.VARIANTS if v != "cpu"]
TYPES = ["replicas", "same_family", "cross_family", "mixed"]
TASKS = ga.TASKS
FIT = "mnli_en"
TEST = ["snli_en", "xnli_bn"]
MAX_SUB = 126
BOOT = 1000
SEED = 2027
LETTER_ORDER = [2, 0, 1]
WA_MAX = 0.05
NQ_MAX = 0.25
USABLE_MAE = 0.05
RULES = ["R1", "R2", "R3"]


def fam(m):
    return MODELS[m]["family"]


def cells():
    out = []
    for n in range(3, 10):
        for q in range(n // 2 + 1, n + 1):
            for f in range(0, 4):
                if f <= n - q:
                    out.append((n, q, f))
    return out


def outcome(cg, c1, c2, f, q):
    if c1 >= c2:
        c1 += f
    else:
        c2 += f
    if cg >= q:
        return 0
    if c1 >= q or c2 >= q:
        return 1
    return 2


def pools(runs):
    rep = {m: [(m, v) for v in RUN_VARIANTS if runs[m][v] is not None] for m in BUILDS}
    fams = {}
    for m in BUILDS:
        fams.setdefault(fam(m), []).append(m)
    out = {}
    for t in TYPES:
        for h in range(2, 10):
            if t == "replicas":
                c = [s for m in BUILDS for s in itertools.combinations(rep[m], h)]
            elif t == "same_family":
                c = [tuple((m, "ref") for m in s) for bs in fams.values() for s in itertools.combinations(bs, h)]
            elif t == "cross_family":
                c = [tuple((m, "ref") for m in combo) for fs in itertools.combinations(sorted(fams), h)
                     for combo in itertools.product(*[fams[x] for x in fs])]
            else:
                c = [tuple((m, "ref") for m in s) for s in itertools.combinations(BUILDS, h)
                     if 2 <= len({fam(m) for m in s}) < h]
            total = len(c)
            if total > MAX_SUB:
                c = random.Random(SEED).sample(c, MAX_SUB)
            out[(t, h)] = {"subsets": c, "possible": total}
    return out


def rel_counts(sub, votes, gold, i):
    c = [0, 0, 0]
    for mv in sub:
        v = votes[mv][i]
        if v >= 0:
            c[v] += 1
    g = gold[i]
    w = [l for l in LETTER_ORDER if l != g]
    return c[g], c[w[0]], c[w[1]]


def dist_hetero(ps):
    d = {(0, 0, 0): 1.0}
    for p in ps:
        nd = {}
        a, b = p, (1 - p) / 2
        for (x, y, z), pr in d.items():
            for key, w in (((x + 1, y, z), a), ((x, y + 1, z), b), ((x, y, z + 1), b)):
                nd[key] = nd.get(key, 0.0) + pr * w
        d = nd
    return d


def bb_pmf(h, p, rho):
    if rho <= 1e-9:
        return [math.comb(h, k) * p ** k * (1 - p) ** (h - k) for k in range(h + 1)]
    rho = min(rho, 0.9999)
    p = min(max(p, 1e-9), 1 - 1e-9)
    a = p * (1 - rho) / rho
    b = (1 - p) * (1 - rho) / rho

    def lbeta(x, y):
        return math.lgamma(x) + math.lgamma(y) - math.lgamma(x + y)
    return [math.comb(h, k) * math.exp(lbeta(k + a, h - k + b) - lbeta(a, b)) for k in range(h + 1)]


def dist_bb(h, p, rho):
    d = {}
    for k, pk in enumerate(bb_pmf(h, p, rho)):
        w = h - k
        for j in range(w + 1):
            d[(k, j, w - j)] = d.get((k, j, w - j), 0.0) + pk * math.comb(w, j) / 2 ** w
    return d


def eval_dist(d, f, q):
    o = [0.0, 0.0, 0.0]
    for (x, y, z), pr in d.items():
        o[outcome(x, y, z, f, q)] += pr
    return o


def r4(x):
    return None if x is None else round(x, 4) + 0.0


def quant(xs, q):
    xs = sorted(xs)
    pos = q * (len(xs) - 1)
    lo = int(pos)
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (pos - lo)


def main():
    runs = {m: {v: ga.load_run(m, v) for v in RUN_VARIANTS} for m in BUILDS}
    all_runs = [(m, v) for m in BUILDS for v in RUN_VARIANTS if runs[m][v] is not None]
    ids = {t: ga.ids_for(t, [runs[m][v] for m, v in all_runs]) for t in TASKS}
    gold = {t: [ga.CODE[runs[BUILDS[0]]["ref"]["rows"][i]["gold"]] for i in ids[t]] for t in TASKS}
    votes, acc, errs = {}, {}, {}
    for mv in all_runs:
        rows = runs[mv[0]][mv[1]]["rows"]
        for t in TASKS:
            lab = [ga.label(rows[i]) for i in ids[t]]
            votes[(mv, t)] = [x if x < ga.PF else -1 for x in lab]
            acc[(mv, t)] = sum(1 for i in ids[t] if rows[i]["correct"]) / len(ids[t])
        errs[mv] = [ga.err(rows[i]) for i in ids[FIT]]
    phi_cache = {}

    def pphi(a, b):
        k = (a, b) if a <= b else (b, a)
        if k not in phi_cache:
            phi_cache[k] = ga.phi_lists(errs[a], errs[b])
        return phi_cache[k]

    def phibar(sub):
        vals = [pphi(a, b) for a, b in itertools.combinations(sub, 2)]
        vals = [v for v in vals if v is not None]
        return sum(vals) / len(vals) if vals else 0.0

    P = pools(runs)
    grid = cells()
    emp_vec = {}
    emp = {}
    pred = {}
    comp = []
    for t in TASKS:
        tv = {mv: votes[(mv, t)] for mv in all_runs}
        N = len(ids[t])
        for ty in TYPES:
            for h in range(2, 10):
                subs = P[(ty, h)]["subsets"]
                if t == TASKS[0]:
                    comp.append({"type": ty, "honest_members": h, "possible_subsets": P[(ty, h)]["possible"], "used_subsets": len(subs),
                                 "mean_phi_bar_mnli": r4(sum(phibar(s) for s in subs) / len(subs)) if subs else None})
                need = [(n, q, f) for n, q, f in grid if n - f == h]
                if not subs or not need:
                    continue
                per_item = [Counter() for _ in range(N)]
                for s in subs:
                    for i in range(N):
                        per_item[i][rel_counts(s, tv, gold[t], i)] += 1
                S = len(subs)
                info = []
                for s in subs:
                    ps = [acc[(mv, t)] for mv in s]
                    pb = sum(ps) / len(ps)
                    info.append((dist_hetero(ps), pb, phibar(s), dist_bb(h, pb, max(0.0, phibar(s)))))
                for n, q, f in need:
                    wa = [0.0] * N
                    nq = [0.0] * N
                    for i in range(N):
                        for (x, y, z), c in per_item[i].items():
                            o = outcome(x, y, z, f, q)
                            if o == 1:
                                wa[i] += c / S
                            elif o == 2:
                                nq[i] += c / S
                    key = (ty, t, n, q, f)
                    emp_vec[key] = (wa, nq)
                    emp[key] = (sum(wa) / N, sum(nq) / N)
                    r = {"R1": [0.0, 0.0, 0.0], "R2": [0.0, 0.0, 0.0], "R3": [0.0, 0.0, 0.0]}
                    for d1, pb, ph, d3 in info:
                        o1 = eval_dist(d1, f, q)
                        ne = max(1, int(math.floor(n / (1 + (n - 1) * ph) + 0.5)))
                        q2 = math.ceil(q * ne / n)
                        h2 = max(ne - f, 0)
                        o2 = eval_dist(dist_hetero([pb] * h2), f, q2)
                        o3 = eval_dist(d3, f, q)
                        for rule, o in (("R1", o1), ("R2", o2), ("R3", o3)):
                            for j in range(3):
                                r[rule][j] += o[j] / S
                    pred[key] = {k: (v[1], v[2]) for k, v in r.items()}
                print("sized", t, ty, h, flush=True)
    boot = {}
    for t in TASKS:
        N = len(ids[t])
        rng = random.Random(SEED)
        keys = [k for k in emp_vec if k[1] == t]
        samples = {k: ([], []) for k in keys}
        mae_s = {rule: [] for rule in RULES}
        mae_type_s = {(rule, ty): [] for rule in RULES for ty in TYPES}
        for _ in range(BOOT):
            w = [0] * N
            for j in rng.choices(range(N), k=N):
                w[j] += 1
            errs_rule = {rule: [] for rule in RULES}
            errs_type = {(rule, ty): [] for rule in RULES for ty in TYPES}
            for k in keys:
                wa = sum(map(mul, w, emp_vec[k][0])) / N
                nq = sum(map(mul, w, emp_vec[k][1])) / N
                samples[k][0].append(wa)
                samples[k][1].append(nq)
                for rule in RULES:
                    pw, pn = pred[k][rule]
                    e = [abs(pw - wa), abs(pn - nq)]
                    errs_rule[rule] += e
                    errs_type[(rule, k[0])] += e
            for rule in RULES:
                mae_s[rule].append(sum(errs_rule[rule]) / len(errs_rule[rule]))
                for ty in TYPES:
                    v = errs_type[(rule, ty)]
                    if v:
                        mae_type_s[(rule, ty)].append(sum(v) / len(v))
        boot[t] = {"cells": {k: ([quant(samples[k][0], 0.025), quant(samples[k][0], 0.975)],
                                 [quant(samples[k][1], 0.025), quant(samples[k][1], 0.975)]) for k in keys},
                   "mae": {rule: [quant(v, 0.025), quant(v, 0.975)] for rule, v in mae_s.items()},
                   "mae_type": {k: [quant(v, 0.025), quant(v, 0.975)] for k, v in mae_type_s.items() if v}}
        print("boot", t, flush=True)
    cell_rows = []
    for k in sorted(emp, key=lambda k: (TYPES.index(k[0]), TASKS.index(k[1]), k[2], k[3], k[4])):
        ty, t, n, q, f = k
        ci = boot[t]["cells"][k]
        row = {"type": ty, "task": t, "role": "fit" if t == FIT else "test", "n": n, "q": q, "f": f, "honest": n - f,
               "subsets": len(P[(ty, n - f)]["subsets"]), "emp_wrong_accept": r4(emp[k][0]), "emp_wrong_accept_lo": r4(ci[0][0]),
               "emp_wrong_accept_hi": r4(ci[0][1]), "emp_no_quorum": r4(emp[k][1]), "emp_no_quorum_lo": r4(ci[1][0]),
               "emp_no_quorum_hi": r4(ci[1][1])}
        for rule in RULES:
            row[rule + "_wrong_accept"] = r4(pred[k][rule][0])
            row[rule + "_no_quorum"] = r4(pred[k][rule][1])
        cell_rows.append(row)
    mae_rows = []
    mae_type_rows = []
    for t in TASKS:
        keys = [k for k in emp if k[1] == t]
        for rule in RULES:
            ew = [abs(pred[k][rule][0] - emp[k][0]) for k in keys]
            en = [abs(pred[k][rule][1] - emp[k][1]) for k in keys]
            mae_rows.append({"task": t, "role": "fit" if t == FIT else "test", "rule": rule, "cells": len(keys),
                             "mae": r4(sum(ew + en) / (len(ew) + len(en))), "mae_lo": r4(boot[t]["mae"][rule][0]),
                             "mae_hi": r4(boot[t]["mae"][rule][1]), "mae_wrong_accept": r4(sum(ew) / len(ew)),
                             "mae_no_quorum": r4(sum(en) / len(en))})
            for ty in TYPES:
                kt = [k for k in keys if k[0] == ty]
                if not kt:
                    continue
                e = [abs(pred[k][rule][0] - emp[k][0]) for k in kt] + [abs(pred[k][rule][1] - emp[k][1]) for k in kt]
                ci = boot[t]["mae_type"][(rule, ty)]
                mae_type_rows.append({"task": t, "rule": rule, "type": ty, "cells": len(kt), "mae": r4(sum(e) / len(e)),
                                      "mae_lo": r4(ci[0]), "mae_hi": r4(ci[1])})
    mae_of = {(r["task"], r["rule"]): r["mae"] for r in mae_rows}
    usable = []
    for rule in RULES:
        ok_abs = all(mae_of[(t, rule)] <= USABLE_MAE for t in TEST)
        below = None if rule == "R1" else all(mae_of[(t, rule)] < mae_of[(t, "R1")] for t in TEST)
        usable.append({"rule": rule, **{"mae_" + t: mae_of[(t, rule)] for t in TEST}, "mae_le_0_05_both_tests": ok_abs,
                       "below_r1_both_tests": below if below is not None else "n/a (baseline)",
                       "usable": False if rule == "R1" else bool(ok_abs and below)})
    safe_rows = []
    for ty in TYPES:
        for f in range(4):
            for t in TASKS:
                cand = sorted((k for k in emp if k[0] == ty and k[1] == t and k[4] == f), key=lambda k: (k[2], k[3]))
                feasible_n = sorted({k[2] for k in cand})
                hit = next((k for k in cand if emp[k][0] <= WA_MAX and emp[k][1] <= NQ_MAX), None)
                row = {"type": ty, "f": f, "task": t, "n_range_with_data": "%d to %d" % (feasible_n[0], feasible_n[-1]) if feasible_n else "none"}
                if hit:
                    ci = boot[t]["cells"][hit]
                    row.update({"safe_n": hit[2], "safe_q": hit[3], "emp_wrong_accept": r4(emp[hit][0]),
                                "wrong_accept_ci": "%.4f to %.4f" % tuple(ci[0]), "emp_no_quorum": r4(emp[hit][1]),
                                "no_quorum_ci": "%.4f to %.4f" % tuple(ci[1]),
                                "statement": "smallest (n, q) = (%d, %d)" % (hit[2], hit[3])})
                else:
                    row.update({"safe_n": None, "safe_q": None, "emp_wrong_accept": None, "wrong_accept_ci": None,
                                "emp_no_quorum": None, "no_quorum_ci": None,
                                "statement": "none up to n = 9" if feasible_n else "no committee of this type exists"})
                okn = [k for k in cand if emp[k][1] <= NQ_MAX]
                okw = [k for k in cand if emp[k][0] <= WA_MAX]
                bw = min(okn, key=lambda k: (emp[k][0], k[2], k[3])) if okn else None
                bn = min(okw, key=lambda k: (emp[k][1], k[2], k[3])) if okw else None
                row["lowest_wa_with_nq_ok"] = "(%d, %d): WA %.4f, NQ %.4f" % (bw[2], bw[3], emp[bw][0], emp[bw][1]) if bw else "none"
                row["lowest_nq_with_wa_ok"] = "(%d, %d): WA %.4f, NQ %.4f" % (bn[2], bn[3], emp[bn][0], emp[bn][1]) if bn else "none"
                safe_rows.append(row)
    os.makedirs(OUT, exist_ok=True)
    tables = {"compositions": comp, "cells": cell_rows, "mae": mae_rows, "mae_by_type": mae_type_rows, "usable": usable, "safe_quorum": safe_rows}
    for name, rows in tables.items():
        with open(os.path.join(OUT, name + ".csv"), "w", encoding="utf8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    meta = {"preregistration": "config/preregistration_sizing.md", "preregistration_sha256": open(os.path.join(ROOT, "results", "run_meta", "preregistration_sizing.sha256"), encoding="utf8").read().split()[0],
            "builds": BUILDS, "run_variants": RUN_VARIANTS, "items_per_task": {t: len(ids[t]) for t in TASKS},
            "operationalization": OPS}
    with open(os.path.join(OUT, "sizing_summary.json"), "w", encoding="utf8") as fh:
        json.dump({"meta": meta, **tables}, fh, ensure_ascii=False, indent=1)
    md = report(meta, tables)
    with open(os.path.join(OUT, "sizing_report.md"), "w", encoding="utf8", newline="\n") as fh:
        fh.write(md)
    print("written", flush=True)


OPS = [
    "Members are runs. Replicas: runs of one build across the screen run, Block A, Ollama, restarts 2 to 4, flash attention off, ubatch 512, c1x3072, c4x3072 and cache off where they exist (core builds 10 or 11 runs, other builds 3). The CPU run is left out because it covers 300 of 1000 items per task.",
    "Same-family, cross-family and mixed members are distinct builds, each represented by its Block A reference run. Same-family: all members from one family (only Qwen has 3 builds). Cross-family: one build per family, at most 5 families. Mixed: at least two families and at least one same-family pair.",
    "Adversaries need no run: a committee of n has n - f honest members drawn as above and f adversarial slots. The 126-subset cap and seed 2027 apply to the honest draw per type and honest size; the same subsets are used for all three tasks.",
    "Label order for ties: letter order A (contradiction), B (entailment), C (neutral).",
    "Measured accuracy: each run's accuracy on the task being predicted, parse failures counted as not correct. The fitted quantity is phi_bar, computed from MNLI error indicators for every task, so SNLI and Bangla predictions use no SNLI or Bangla correlation.",
    "R2 follows the pre-registered text literally: n_eff from the full committee size n and the honest members' phi_bar, q scaled to ceil(q * n_eff / n), the f adversaries kept, n_eff - f honest effective members (zero when f is at least n_eff) with the honest mean accuracy.",
    "R3: n - f honest members, honest mean accuracy, beta-binomial number of correct votes with intraclass correlation max(phi_bar, 0) (capped at 0.9999), wrong votes split binomially with probability 1/2.",
    "MAE pools wrong accept and no quorum over every grid cell with data across the four composition types. Bootstrap CIs resample items for the empirical side only; predictions are held fixed.",
    "R1 is the baseline and cannot be below itself, so it is never called usable.",
]


def fmt(x):
    return "n/a" if x is None else "%.4f" % x


def report(meta, T):
    md = ["# Sizing study", "",
          "Pre-registration: %s (sha256 %s). No new model runs." % (meta["preregistration"], meta["preregistration_sha256"]),
          "Items per task: %s. Builds: %s." % (", ".join("%s %d" % kv for kv in meta["items_per_task"].items()), ", ".join(meta["builds"])), "",
          "## Operationalization", ""] + ["- " + x for x in meta["operationalization"]] + [
          "", "## Compositions available", "", "| Type | Honest members | Possible subsets | Used | Mean phi_bar (MNLI) |", "|---|---|---|---|---|"]
    for r in T["compositions"]:
        if r["possible_subsets"]:
            md.append("| %s | %d | %d | %d | %s |" % (r["type"], r["honest_members"], r["possible_subsets"], r["used_subsets"], fmt(r["mean_phi_bar_mnli"])))
    md += ["", "Rows with no possible subset are omitted. Grid cells need n - f honest members of the type.", "",
           "## Sizing rules against the empirical results", "",
           "MAE over the grid (wrong accept and no quorum pooled), 95% bootstrap CI. mnli_en is the fit set, snli_en and xnli_bn are the test sets.", "",
           "| Task | Role | Rule | Cells | MAE | 95% CI | MAE wrong accept | MAE no quorum |", "|---|---|---|---|---|---|---|---|"]
    for r in T["mae"]:
        md.append("| %s | %s | %s | %d | %.4f | %.4f to %.4f | %.4f | %.4f |" % (r["task"], r["role"], r["rule"], r["cells"], r["mae"], r["mae_lo"], r["mae_hi"],
                                                                         r["mae_wrong_accept"], r["mae_no_quorum"]))
    md += ["", "| Rule | MAE snli_en | MAE xnli_bn | At most 0.05 on both | Below R1 on both | Usable |", "|---|---|---|---|---|---|"]
    for r in T["usable"]:
        md.append("| %s | %.4f | %.4f | %s | %s | %s |" % (r["rule"], r["mae_snli_en"], r["mae_xnli_bn"], r["mae_le_0_05_both_tests"],
                                                     r["below_r1_both_tests"], "yes" if r["usable"] else "no"))
    md += ["", "MAE by composition type:", "", "| Task | Type | Cells | R1 | R2 | R3 |", "|---|---|---|---|---|---|"]
    by = {(r["task"], r["type"], r["rule"]): r for r in T["mae_by_type"]}
    for t in TASKS:
        for ty in TYPES:
            if (t, ty, "R1") not in by:
                continue
            md.append("| %s | %s | %d | %s |" % (t, ty, by[(t, ty, "R1")]["cells"], " | ".join(
                "%.4f (%.4f to %.4f)" % (by[(t, ty, rl)]["mae"], by[(t, ty, rl)]["mae_lo"], by[(t, ty, rl)]["mae_hi"]) for rl in RULES)))
    md += ["", "## Safe-quorum statements", "",
           "Smallest (n, q), n first, with empirical P(wrong accept) at most 0.05 and P(no quorum) at most 0.25.", "",
           "| Type | f | Task | n with data | Statement | P(wrong accept) (95% CI) | P(no quorum) (95% CI) |", "|---|---|---|---|---|---|---|"]
    for r in T["safe_quorum"]:
        md.append("| %s | %d | %s | %s | %s | %s | %s |" % (
            r["type"], r["f"], r["task"], r["n_range_with_data"], r["statement"],
            "%s (%s)" % (fmt(r["emp_wrong_accept"]), r["wrong_accept_ci"]) if r["emp_wrong_accept"] is not None else "n/a",
            "%s (%s)" % (fmt(r["emp_no_quorum"]), r["no_quorum_ci"]) if r["emp_no_quorum"] is not None else "n/a"))
    md += ["", "Supplementary, not pre-registered: the nearest cells. Lowest P(wrong accept) among cells with P(no quorum) at most 0.25, and lowest P(no quorum) among cells with P(wrong accept) at most 0.05, as (n, q).", "",
           "| Type | f | Task | Lowest WA with NQ at most 0.25 | Lowest NQ with WA at most 0.05 |", "|---|---|---|---|---|"]
    for r in T["safe_quorum"]:
        if r["n_range_with_data"] != "none":
            md.append("| %s | %d | %s | %s | %s |" % (r["type"], r["f"], r["task"], r["lowest_wa_with_nq_ok"], r["lowest_nq_with_wa_ok"]))
    md += ["", "## Grid, test sets", "", "Empirical with 95% CI against R1, R2 and R3. WA: P(wrong accept). NQ: P(no quorum). Full grid for all tasks in cells.csv.", ""]
    for t in TEST:
        md += ["### %s" % t, "", "| Type | n | q | f | Emp WA (95% CI) | R1 WA | R2 WA | R3 WA | Emp NQ (95% CI) | R1 NQ | R2 NQ | R3 NQ |",
               "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in T["cells"]:
            if r["task"] != t:
                continue
            md.append("| %s | %d | %d | %d | %.4f (%.4f to %.4f) | %.4f | %.4f | %.4f | %.4f (%.4f to %.4f) | %.4f | %.4f | %.4f |" % (
                r["type"], r["n"], r["q"], r["f"], r["emp_wrong_accept"], r["emp_wrong_accept_lo"], r["emp_wrong_accept_hi"],
                r["R1_wrong_accept"], r["R2_wrong_accept"], r["R3_wrong_accept"], r["emp_no_quorum"], r["emp_no_quorum_lo"],
                r["emp_no_quorum_hi"], r["R1_no_quorum"], r["R2_no_quorum"], r["R3_no_quorum"]))
        md.append("")
    md += ["All results are reported, including failures of R2 and R3.", ""]
    return "\n".join(md)


if __name__ == "__main__":
    main()
