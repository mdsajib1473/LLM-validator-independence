import csv
import itertools
import json
import math
import os
import random
from collections import Counter
from operator import mul

import exploratory_sizing as ex
import grid_analysis as ga
import sizing_study as ss

ROOT = ga.ROOT
OUT = os.path.join(ROOT, "results", "confirm")
RUNS = os.path.join(ROOT, "results", "confirm_runs")
META = os.path.join(ROOT, "results", "confirm_run_meta")
FIT_FILE = os.path.join(ROOT, "results", "run_meta", "r4_fit_mnli.json")
PHI4 = "phi4-14b-q4"
ALL_BUILDS = list(ss.BUILDS)
REPLICA_BUILDS = ["qwen2.5-14b-q4", "llama3.1-8b-q4"]
FRESH_VARIANTS = ["ref", "ollama", "fa_off", "ubatch512", "c4x3072"]
ROSTERS = [("with_phi4", ALL_BUILDS, ga.TASKS), ("no_phi4", [b for b in ALL_BUILDS if b != PHI4], ["xnli_bn"])]
TYPES = ss.TYPES
RULES = ["R1", "R2", "R3", "R4"]
VARS = ["A", "B"]
RC_N = [3, 5, 7, 9]
RC_F = [0, 1]
COVS = [0.5, 0.7, 0.9]
PRICE_TYPES = ["cross_family", "same_family", "replicas"]
PRICE_CELLS = [(5, q, f) for q in (4, 5) for f in (0, 1, 2)]
SEED = ss.SEED
BOOT = ss.BOOT
LIMIT = 0.05
r4 = ss.r4
quant = ss.quant


class FrozenFit:
    def __init__(self, data):
        self.pairs = data["pairs"]

    def key(self, a, b):
        x, y = sorted([a, b])
        return "%s:%s|%s:%s" % (x[0], x[1], y[0], y[1])

    def pphi(self, a, b):
        return self.pairs[self.key(a, b)]["phi"]

    def rho(self, a, b):
        return self.pairs[self.key(a, b)]["tetrachoric"]

    def phibar(self, sub):
        vals = [self.pphi(a, b) for a, b in itertools.combinations(sub, 2)]
        vals = [v for v in vals if v is not None]
        return sum(vals) / len(vals) if vals else 0.0


def fresh_cid(m, v):
    rt = "ollama" if v == "ollama" else "llamacpp"
    cc = "c4x3072" if v == "c4x3072" else "c1x8192"
    tag = {"fa_off": "confirm-faoff", "ubatch512": "confirm-ub512"}.get(v, "confirm")
    return "%s__%s__gpu__%s__r1__cache-prefix__v4__nli-itemfirst-v1-p2__%s" % (m, rt, cc, tag)


def load_fresh():
    runs = {m: {v: None for v in ss.RUN_VARIANTS} for m in ALL_BUILDS}
    inventory = []
    for m in ALL_BUILDS:
        for v in FRESH_VARIANTS:
            if v != "ref" and m not in REPLICA_BUILDS:
                continue
            cid = fresh_cid(m, v)
            p = os.path.join(RUNS, cid + ".jsonl")
            if not os.path.exists(p):
                inventory.append({"build": m, "variant": v, "config_id": cid, "present": False})
                continue
            rows, errs = {}, 0
            for l in open(p, encoding="utf8"):
                if not l.strip():
                    continue
                r = json.loads(l)
                if r.get("error") is not None:
                    errs += 1
                    continue
                rows[r["item_id"]] = r
            meta_p = os.path.join(META, cid + ".json")
            meta = json.load(open(meta_p, encoding="utf8")) if os.path.exists(meta_p) else {}
            spill = (meta.get("load_fit") or {}).get("spill_suspected")
            runs[m][v] = {"rows": rows}
            inventory.append({"build": m, "variant": v, "config_id": cid, "present": True, "items": len(rows),
                              "complete": os.path.exists(os.path.join(META, cid + ".done")), "error_rows": errs,
                              "parse_failures": sum(1 for r in rows.values() if r["parse_failure"]), "spill_suspected": bool(spill),
                              "accuracy": round(sum(1 for r in rows.values() if r["correct"]) / len(rows), 4) if rows else None})
    return runs, inventory


def build_data(runs, best):
    all_runs = [(m, v) for m in ALL_BUILDS for v in ss.RUN_VARIANTS if runs[m][v] is not None]
    ids = {t: ga.ids_for(t, [runs[m][v] for m, v in all_runs]) for t in ga.TASKS}
    gold = {t: [ga.CODE[runs[all_runs[0][0]][all_runs[0][1]]["rows"][i]["gold"]] for i in ids[t]] for t in ga.TASKS}
    votes, acc = {}, {}
    for mv in all_runs:
        rows = runs[mv[0]][mv[1]]["rows"]
        for t in ga.TASKS:
            votes[(mv, t)] = [ga.label(rows[i]) if ga.label(rows[i]) < ga.PF else -1 for i in ids[t]]
            acc[(mv, t)] = sum(1 for i in ids[t] if rows[i]["correct"]) / len(ids[t])
    gfreq = {t: [gold[t].count(g) / len(gold[t]) for g in range(3)] for t in ga.TASKS}
    rows = runs[best]["ref"]["rows"]
    base = {t: [(ga.top_letter_prob(rows[i]), 1 if rows[i]["correct"] else 0) for i in ids[t]] for t in ga.TASKS}
    return {"runs": runs, "all_runs": all_runs, "ids": ids, "gold": gold, "votes": votes, "acc": acc, "gfreq": gfreq, "base": base}


def evaluate(name, builds, tasks, D, extra_cells, variants, fit, wrong, tag):
    ss.BUILDS = builds
    P = ss.pools(D["runs"])
    grid = set(ss.cells())
    cells = sorted(grid | set(extra_cells)) if variants else sorted(set(extra_cells))
    vec, emp, pred = {}, {}, {}
    for ty in TYPES:
        for h in range(2, 10):
            subs = P[(ty, h)]["subsets"]
            need = [c for c in cells if c[0] - c[2] == h]
            if not subs or not need:
                continue
            sims = {var: [] for var in variants}
            for k, s in enumerate(subs):
                for var, (accd, gf) in variants.items():
                    sim, _ = ex.simulate(list(s), tasks, accd, wrong, gf, fit, "%s|%s|%s|%d|%d|%d" % (tag, name, ty, h, k, SEED))
                    sims[var].append(sim)
            for t in tasks:
                N = len(D["ids"][t])
                tv = {mv: D["votes"][(mv, t)] for mv in D["all_runs"]}
                per_item = [Counter() for _ in range(N)]
                for s in subs:
                    for i in range(N):
                        per_item[i][ss.rel_counts(s, tv, D["gold"][t], i)] += 1
                S = len(subs)
                info = {}
                for var, (accd, gf) in variants.items():
                    info[var] = []
                    for s in subs:
                        ps = [accd[(mv, t)] for mv in s]
                        pb = sum(ps) / len(ps)
                        ph = fit.phibar(s)
                        info[var].append((ss.dist_hetero(ps), pb, ph, ss.dist_bb(h, pb, max(0.0, ph))))
                for n, q, f in need:
                    ca, wa, nq = [0.0] * N, [0.0] * N, [0.0] * N
                    for i in range(N):
                        for (x, y, z), c in per_item[i].items():
                            (ca, wa, nq)[ss.outcome(x, y, z, f, q)][i] += c / S
                    key = (ty, t, n, q, f)
                    vec[key] = (ca, wa, nq)
                    emp[key] = (sum(ca) / N, sum(wa) / N, sum(nq) / N, (n, q, f) in grid, S)
                    for var in variants:
                        r = {rule: [0.0, 0.0, 0.0] for rule in RULES}
                        for (d1, pb, ph, d3), sim in zip(info[var], sims[var]):
                            ne = max(1, int(math.floor(n / (1 + (n - 1) * ph) + 0.5)))
                            q2 = math.ceil(q * ne / n)
                            h2 = max(ne - f, 0)
                            for rule, o in (("R1", ss.eval_dist(d1, f, q)), ("R2", ss.eval_dist(ss.dist_hetero([pb] * h2), f, q2)),
                                            ("R3", ss.eval_dist(d3, f, q)), ("R4", ss.eval_dist(sim[t], f, q))):
                                for j in range(3):
                                    r[rule][j] += o[j] / S
                        pred[(var,) + key] = {k: (v[1], v[2]) for k, v in r.items()}
            print(tag, name, ty, h, flush=True)
    return {"vec": vec, "emp": emp, "pred": pred, "pools": P}


def boot(name, tasks, D, res, variants):
    out = {}
    for t in tasks:
        N = len(D["ids"][t])
        keys = [k for k in res["vec"] if k[1] == t]
        gkeys = [k for k in keys if res["emp"][k][3]]
        rng = random.Random(SEED)
        smp = {k: [] for k in keys}
        mae = {(v, rl): [] for v in variants for rl in RULES}
        mae_t = {(v, rl, ty): [] for v in variants for rl in RULES for ty in TYPES}
        hull = {(ty, f, c): [] for ty in TYPES for f in RC_F for c in COVS}
        bsel = {c: [] for c in COVS}
        for _ in range(BOOT):
            w = ex.weights(rng, N)
            cur = {}
            pts = {}
            for k in keys:
                ca, wa, nq = (sum(map(mul, w, v)) / N for v in res["vec"][k])
                cur[k] = (ca, wa, nq)
                cov = 1 - nq
                smp[k].append((cov, ca / cov if cov > 0 else None, wa))
                if res["emp"][k][3] and k[2] in RC_N and k[4] in RC_F:
                    pts.setdefault((k[0], k[4]), []).append((cov, ca))
            for v in variants:
                for rl in RULES:
                    es = {}
                    for k in gkeys:
                        pw, pn = res["pred"][(v,) + k][rl]
                        es.setdefault(k[0], []).append(abs(pw - cur[k][1]) + abs(pn - cur[k][2]))
                    allv = [e for lst in es.values() for e in lst]
                    mae[(v, rl)].append(sum(allv) / (2 * len(allv)))
                    for ty, lst in es.items():
                        mae_t[(v, rl, ty)].append(sum(lst) / (2 * len(lst)))
            for (ty, f), p in pts.items():
                for c in COVS:
                    hull[(ty, f, c)].append(ex.hull_value(p, c))
            for c in COVS:
                bsel[c].append(ex.baseline_sel(D["base"][t], w, c))

        def ci(xs):
            xs = [x for x in xs if x is not None]
            return [r4(quant(xs, 0.025)), r4(quant(xs, 0.975))] if xs else [None, None]
        out[t] = {"cells": {k: {"coverage": ci([x[0] for x in smp[k]]), "selective_accuracy": ci([x[1] for x in smp[k]]),
                                "wrong_accept": ci([x[2] for x in smp[k]])} for k in keys},
                  "mae": {k: ci(v) for k, v in mae.items()}, "mae_type": {k: ci(v) for k, v in mae_t.items() if v},
                  "hull": {k: ci(v) for k, v in hull.items()}, "baseline": {c: ci(v) for c, v in bsel.items()}}
        print("boot", name, t, flush=True)
    return out


def tables(name, tasks, D, res, B, variants, label):
    T = {"mae": [], "mae_type": [], "safe": [], "rc": [], "matched": [], "price": []}
    for t in tasks:
        lab = t if name == "with_phi4" else t + " (no phi4)"
        N = len(D["ids"][t])
        gkeys = [k for k in res["emp"] if k[1] == t and res["emp"][k][3]]
        for v in variants:
            for rl in RULES:
                ew = [abs(res["pred"][(v,) + k][rl][0] - res["emp"][k][1]) for k in gkeys]
                en = [abs(res["pred"][(v,) + k][rl][1] - res["emp"][k][2]) for k in gkeys]
                T["mae"].append({"set": label, "task": lab, "variant": v, "rule": rl, "cells": len(gkeys), "mae": r4(sum(ew + en) / (2 * len(ew))),
                                 "ci": B[t]["mae"][(v, rl)], "mae_wrong_accept": r4(sum(ew) / len(ew)), "mae_no_quorum": r4(sum(en) / len(en))})
                for ty in TYPES:
                    kt = [k for k in gkeys if k[0] == ty]
                    if not kt:
                        continue
                    e = [abs(res["pred"][(v,) + k][rl][0] - res["emp"][k][1]) + abs(res["pred"][(v,) + k][rl][1] - res["emp"][k][2]) for k in kt]
                    T["mae_type"].append({"set": label, "task": lab, "variant": v, "rule": rl, "type": ty, "cells": len(kt),
                                          "mae": r4(sum(e) / (2 * len(e))), "ci": B[t]["mae_type"].get((v, rl, ty))})
        for ty in TYPES:
            for f in range(4):
                cand = sorted((k for k in gkeys if k[0] == ty and k[4] == f), key=lambda k: (k[2], k[3]))
                hit = next((k for k in cand if res["emp"][k][1] <= ss.WA_MAX and res["emp"][k][2] <= ss.NQ_MAX), None)
                okn = [k for k in cand if res["emp"][k][2] <= ss.NQ_MAX]
                bw = min(okn, key=lambda k: (res["emp"][k][1], k[2], k[3])) if okn else None
                T["safe"].append({"set": label, "task": lab, "type": ty, "f": f,
                                  "n_with_data": "%d to %d" % (cand[0][2], cand[-1][2]) if cand else "none",
                                  "statement": ("smallest (n, q) = (%d, %d)" % (hit[2], hit[3])) if hit else ("none up to n = 9" if cand else "no committee of this type exists"),
                                  "lowest_wa_with_nq_ok": "(%d, %d): WA %.4f, NQ %.4f" % (bw[2], bw[3], res["emp"][bw][1], res["emp"][bw][2]) if bw else "none"})
        for k in sorted((k for k in gkeys if k[2] in RC_N and k[4] in RC_F), key=lambda k: (TYPES.index(k[0]), k[4], k[2], k[3])):
            ca, wa, nq = res["emp"][k][:3]
            cov = 1 - nq
            c = B[t]["cells"][k]
            T["rc"].append({"set": label, "task": lab, "type": k[0], "n": k[2], "q": k[3], "f": k[4], "coverage": r4(cov), "coverage_ci": c["coverage"],
                            "selective_accuracy": r4(ca / cov) if cov > 0 else None, "selective_accuracy_ci": c["selective_accuracy"],
                            "wrong_accept": r4(wa), "wrong_accept_ci": c["wrong_accept"]})
        for ty in TYPES:
            for f in RC_F:
                p = [(1 - res["emp"][k][2], res["emp"][k][0]) for k in gkeys if k[0] == ty and k[4] == f and k[2] in RC_N]
                if not p:
                    continue
                for cv in COVS:
                    T["matched"].append({"set": label, "task": lab, "type": ty, "f": f, "coverage": cv, "selective_accuracy": r4(ex.hull_value(p, cv)),
                                         "ci": B[t]["hull"][(ty, f, cv)], "max_coverage": r4(max(x[0] for x in p))})
        ones = [1] * N
        for cv in COVS:
            T["matched"].append({"set": label, "task": lab, "type": "baseline qwen2.5-14b-q4", "f": 0, "coverage": cv,
                                 "selective_accuracy": r4(ex.baseline_sel(D["base"][t], ones, cv)), "ci": B[t]["baseline"][cv], "max_coverage": 1.0})
        for ty in PRICE_TYPES:
            for n, q, f in PRICE_CELLS:
                k = (ty, t, n, q, f)
                if k not in res["emp"]:
                    T["price"].append({"set": label, "task": lab, "type": ty, "n": n, "q": q, "f": f, "honest": n - f, "member_sets": 0})
                    continue
                ca, wa, nq, ingrid, S = res["emp"][k]
                cov = 1 - nq
                sel = ca / cov if cov > 0 else None
                bs = ex.baseline_sel(D["base"][t], ones, cov) if cov > 0 else None
                c = B[t]["cells"][k]
                T["price"].append({"set": label, "task": lab, "type": ty, "n": n, "q": q, "f": f, "honest": n - f, "member_sets": S,
                                   "in_preregistered_grid": ingrid, "wrong_accept": r4(wa), "wrong_accept_ci": c["wrong_accept"],
                                   "coverage": r4(cov), "coverage_ci": c["coverage"], "selective_accuracy": r4(sel),
                                   "selective_accuracy_ci": c["selective_accuracy"],
                                   "single_sel_acc_honest": r4(bs), "single_wrong_accept_honest": r4(cov * (1 - bs)) if bs is not None else None,
                                   "single_sel_acc_one_adversary": 0.0 if cov > 0 else None, "single_wrong_accept_one_adversary": r4(cov)})
    return T


def flat(rows):
    out = []
    for r in rows:
        d = {}
        for k, v in r.items():
            if isinstance(v, list) and len(v) == 2:
                d[k + "_lo"], d[k + "_hi"] = v
            else:
                d[k] = v
        out.append(d)
    return out


def fmt(x, p=3):
    return "n/a" if x is None else ("%." + str(p) + "f") % x


def fci(c, p=3):
    return "n/a" if not c or c[0] is None else ("%." + str(p) + "f to %." + str(p) + "f") % (c[0], c[1])


def report(T, success, inventory, manifest, meta):
    md = ["# Confirmation study", "",
          "Pre-registration: config/preregistration_confirm.md (sha256 %s), frozen with harness/exploratory_sizing.py and results/run_meta/r4_fit_mnli.json; hashes and UTC time in results/run_meta/preregistration_confirm.sha256. Rules R1 to R4 run from the frozen code; correlations, tetrachoric correlations and wrong-label distributions are read from the frozen fit file (original MNLI eval items)." % meta["prereg_sha"], "",
          "## Fresh items and runs", "",
          "Fresh items: data/confirm, seed 2028, same source split as data/eval (MNLI validation matched, SNLI test, XNLI Bangla test), disjoint from every eval and dev item by sha256 of the normalized premise and hypothesis.", "",
          "| Task | Source rows | Removed as used | Items | Labels | Overlap with eval or dev |", "|---|---|---|---|---|---|"]
    for t, x in manifest["tasks"].items():
        md.append("| %s | %d | %d | %d | %s | %d |" % (t, x["source_rows"], x["removed_as_used"], sum(x["label_counts"].values()),
                                                   ", ".join("%s %d" % kv for kv in sorted(x["label_counts"].items())), x["overlap_with_eval_or_dev"]))
    md += ["", "| Build | Variant | Items | Complete | Error rows | Parse failures | Spill | Accuracy |", "|---|---|---|---|---|---|---|---|"]
    for r in inventory:
        if not r["present"]:
            md.append("| %s | %s | missing | no | | | | |" % (r["build"], r["variant"]))
        else:
            md.append("| %s | %s | %d | %s | %d | %d | %s | %.3f |" % (r["build"], r["variant"], r["items"], "yes" if r["complete"] else "no", r["error_rows"],
                                                                 r["parse_failures"], "yes" if r["spill_suspected"] else "no", r["accuracy"]))
    md += ["", "Composition types on the fresh items: replicas are qwen2.5-14b-q4 and llama3.1-8b-q4 under reference, Ollama, flash attention off, ubatch 512 and 4-parallel (at most 5 runs, so n - f at most 5); same-family, cross-family and mixed use the reference runs of the builds. Member-set rules as in the sizing study (126 cap, seed 2027).", "",
           "## Success of each rule", "",
           "Success: MAE of P(wrong accept) and P(no quorum) at most 0.05 on each fresh task, for variant A (fresh accuracies, frozen correlations and wrong-label distributions) and variant B (original eval accuracies, correlations and wrong-label distributions), and below R1 in the same variant. R1 cannot be below itself.", "",
           "| Task | Rule | MAE A (95% CI) | MAE B (95% CI) | At most 0.05 in A and B | Below R1 in A and B | Success |", "|---|---|---|---|---|---|---|"]
    for s in success["per_task"]:
        md.append("| %s | %s | %.4f (%s) | %.4f (%s) | %s | %s | %s |" % (s["task"], s["rule"], s["mae_A"], fci(s["ci_A"], 4), s["mae_B"], fci(s["ci_B"], 4),
                                                                   "yes" if s["le_0_05"] else "no", s["below_r1"], "yes" if s["success"] else "no"))
    md += ["", "Over all fresh tasks (Bangla with phi4 as the primary roster, without phi4 reported beside it):", "",
           "| Rule | Success on every task, Bangla with phi4 | Success on every task, Bangla without phi4 |", "|---|---|---|"]
    for rl in RULES:
        md.append("| %s | %s | %s |" % (rl, "yes" if success["overall"][rl]["with_phi4"] else "no", "yes" if success["overall"][rl]["no_phi4"] else "no"))
    md += ["", "## MAE per task, variant and rule (fresh items)", "", "| Task | Variant | Rule | Cells | MAE (95% CI) | MAE wrong accept | MAE no quorum |", "|---|---|---|---|---|---|---|"]
    for r in T["mae"]:
        md.append("| %s | %s | %s | %d | %.4f (%s) | %.4f | %.4f |" % (r["task"], r["variant"], r["rule"], r["cells"], r["mae"], fci(r["ci"], 4), r["mae_wrong_accept"], r["mae_no_quorum"]))
    for v in VARS:
        md += ["", "## MAE per composition type, variant %s (fresh items)" % v, "", "| Task | Type | Cells | R1 | R2 | R3 | R4 |", "|---|---|---|---|---|---|---|"]
        by = {(r["task"], r["type"], r["rule"]): r for r in T["mae_type"] if r["variant"] == v}
        for t in sorted({r["task"] for r in T["mae_type"]}, key=lambda x: (x.endswith("phi4)"), x)):
            for ty in TYPES:
                if (t, ty, "R1") not in by:
                    continue
                md.append("| %s | %s | %d | %s |" % (t, ty, by[(t, ty, "R1")]["cells"], " | ".join("%.4f (%s)" % (by[(t, ty, rl)]["mae"], fci(by[(t, ty, rl)]["ci"], 3)) for rl in RULES)))
    md += ["", "## Safe-quorum statements (fresh items, empirical)", "",
           "Smallest (n, q) with P(wrong accept) at most 0.05 and P(no quorum) at most 0.25.", "",
           "| Task | Type | f | n with data | Statement | Lowest WA with NQ at most 0.25 |", "|---|---|---|---|---|---|"]
    for r in T["safe"]:
        md.append("| %s | %s | %d | %s | %s | %s |" % (r["task"], r["type"], r["f"], r["n_with_data"], r["statement"], r["lowest_wa_with_nq_ok"]))
    md += ["", "## Risk-coverage (fresh items)", "", "| Task | Type | f | n | q | Coverage (95% CI) | Selective accuracy (95% CI) | Wrong accept (95% CI) |", "|---|---|---|---|---|---|---|---|"]
    for r in T["rc"]:
        md.append("| %s | %s | %d | %d | %d | %s (%s) | %s (%s) | %s (%s) |" % (r["task"], r["type"], r["f"], r["n"], r["q"], fmt(r["coverage"]), fci(r["coverage_ci"]),
                                                                        fmt(r["selective_accuracy"]), fci(r["selective_accuracy_ci"]), fmt(r["wrong_accept"]), fci(r["wrong_accept_ci"])))
    md += ["", "Matched coverage: selective accuracy read from the upper concave hull of (coverage, P(correct accept)) over the (n, q) cells, n in 3, 5, 7, 9. Baseline: qwen2.5-14b-q4 reference run accepting items in decreasing top-letter probability.", "",
           "| Task | Type | f | Max coverage | At 0.5 | At 0.7 | At 0.9 |", "|---|---|---|---|---|---|---|"]
    groups = {}
    for r in T["matched"]:
        groups.setdefault((r["task"], r["type"], r["f"]), {})[r["coverage"]] = r
    for (t, ty, f), rs in groups.items():
        md.append("| %s | %s | %d | %s | %s |" % (t, ty, f, fmt(rs[0.5]["max_coverage"]), " | ".join("%s (%s)" % (fmt(rs[c]["selective_accuracy"]), fci(rs[c]["ci"])) for c in COVS)))
    md += ["", "## Price of decentralization, n = 5", "",
           "Committees of 5 with f adversaries (n - f honest members drawn as in the sizing study; same-family has at most 3 honest members, fresh replicas at most 5). Cells with f greater than n - q lie outside the pre-registered grid and are marked. Single best build: qwen2.5-14b-q4 with a top-letter probability threshold set to the committee's coverage. With one adversary controlling the single validator every accepted item is wrong, so its selective accuracy is 0 and its wrong-accept rate equals its coverage.", ""]
    for setname in ("original", "fresh"):
        md += ["### %s items" % setname.capitalize(), "",
               "| Task | Type | q | f | Sets | In grid | Wrong accept (95% CI) | Coverage (95% CI) | Selective accuracy (95% CI) | Single build sel. acc, honest | Single build wrong accept, honest | Single build wrong accept, 1 adversary |",
               "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in T["price"]:
            if r["set"] != setname:
                continue
            if not r["member_sets"]:
                md.append("| %s | %s | %d | %d | 0 | | no committee | | | | | |" % (r["task"], r["type"], r["q"], r["f"]))
                continue
            md.append("| %s | %s | %d | %d | %d | %s | %s (%s) | %s (%s) | %s (%s) | %s | %s | %s |" % (
                r["task"], r["type"], r["q"], r["f"], r["member_sets"], "yes" if r["in_preregistered_grid"] else "no", fmt(r["wrong_accept"]), fci(r["wrong_accept_ci"]),
                fmt(r["coverage"]), fci(r["coverage_ci"]), fmt(r["selective_accuracy"]), fci(r["selective_accuracy_ci"]),
                fmt(r["single_sel_acc_honest"]), fmt(r["single_wrong_accept_honest"]), fmt(r["single_wrong_accept_one_adversary"])))
        md.append("")
    md += ["All results are reported, including failures.", ""]
    return "\n".join(md)


def main():
    fitd = json.load(open(FIT_FILE, encoding="utf8"))
    fit = FrozenFit(fitd)
    wrong = {m: {int(g): v for g, v in d.items()} for m, d in fitd["wrong_label_distribution"].items()}
    orig_acc = {}
    for k, d in fitd["eval_accuracy"].items():
        m, v = k.split(":")
        for t, a in d.items():
            orig_acc[((m, v), t)] = a
    orig_gfreq = fitd["eval_gold_frequency"]
    best = "qwen2.5-14b-q4"
    fresh_runs, inventory = load_fresh()
    F = build_data(fresh_runs, best)
    orig_runs = {m: {v: ga.load_run(m, v) for v in ss.RUN_VARIANTS} for m in ALL_BUILDS}
    O = build_data(orig_runs, best)
    manifest = json.load(open(os.path.join(ROOT, "data", "confirm", "confirm_manifest.json"), encoding="utf8"))
    T = {k: [] for k in ("mae", "mae_type", "safe", "rc", "matched", "price")}
    for name, builds, tasks in ROSTERS:
        variants = {"A": (F["acc"], F["gfreq"]), "B": (orig_acc, orig_gfreq)}
        res = evaluate(name, builds, tasks, F, PRICE_CELLS, variants, fit, wrong, "confirm")
        B = boot(name, tasks, F, res, variants)
        tb = tables(name, tasks, F, res, B, variants, "fresh")
        for k in T:
            T[k] += tb[k]
        res_o = evaluate(name, builds, tasks, O, PRICE_CELLS, {}, fit, wrong, "orig")
        Bo = boot(name, tasks, O, res_o, {})
        to = tables(name, tasks, O, res_o, Bo, {}, "original")
        T["price"] += to["price"]
    per_task, overall = [], {rl: {"with_phi4": True, "no_phi4": True} for rl in RULES}
    mae = {(r["task"], r["variant"], r["rule"]): r for r in T["mae"]}
    for t in sorted({r["task"] for r in T["mae"]}, key=lambda x: (x.endswith("phi4)"), x)):
        for rl in RULES:
            a, b = mae[(t, "A", rl)], mae[(t, "B", rl)]
            le = a["mae"] <= LIMIT and b["mae"] <= LIMIT
            below = None if rl == "R1" else (a["mae"] < mae[(t, "A", "R1")]["mae"] and b["mae"] < mae[(t, "B", "R1")]["mae"])
            ok = bool(le and below)
            per_task.append({"task": t, "rule": rl, "mae_A": a["mae"], "ci_A": a["ci"], "mae_B": b["mae"], "ci_B": b["ci"], "le_0_05": le,
                             "below_r1": "n/a (baseline)" if below is None else ("yes" if below else "no"), "success": ok})
            if t.endswith("(no phi4)"):
                overall[rl]["no_phi4"] = overall[rl]["no_phi4"] and ok
            elif t == "xnli_bn":
                overall[rl]["with_phi4"] = overall[rl]["with_phi4"] and ok
            else:
                overall[rl]["with_phi4"] = overall[rl]["with_phi4"] and ok
                overall[rl]["no_phi4"] = overall[rl]["no_phi4"] and ok
    success = {"per_task": per_task, "overall": overall}
    meta = {"prereg_sha": open(os.path.join(ROOT, "results", "run_meta", "preregistration_confirm.sha256"), encoding="utf8").read().split()[0]}
    os.makedirs(OUT, exist_ok=True)
    for k, rows in list(T.items()) + [("success", per_task)]:
        rows = flat(rows)
        fields = []
        for r in rows:
            for x in r:
                if x not in fields:
                    fields.append(x)
        with open(os.path.join(OUT, "confirm_" + k + ".csv"), "w", encoding="utf8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)
    with open(os.path.join(OUT, "confirm_summary.json"), "w", encoding="utf8") as fh:
        json.dump({"success": success, "inventory": inventory, "manifest": manifest, **T}, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(OUT, "confirm_report.md"), "w", encoding="utf8", newline="\n") as fh:
        fh.write(report(T, success, inventory, manifest, meta))
    for s in per_task:
        print(s["task"], s["rule"], "A %.4f B %.4f" % (s["mae_A"], s["mae_B"]), "success" if s["success"] else "failure", flush=True)
    print("overall", overall, flush=True)


if __name__ == "__main__":
    main()
