import csv
import hashlib
import itertools
import json
import os
import sys
import time

import confirm_analysis as ca
import grid_analysis as ga
import r4_bangla as rb
import sizing_study as ss

ROOT = ga.ROOT
OUT = os.path.join(ROOT, "results", "confirm")
PREFIX = "bangla_confirm_"
RUNS2 = os.path.join(ROOT, "results", "confirm2_runs")
META2 = os.path.join(ROOT, "results", "confirm2_run_meta")
BN_FIT = os.path.join(ROOT, "config", "r4_bangla_fit.json")
SHA_FILE = os.path.join(ROOT, "results", "run_meta", "preregistration_bangla_confirm.sha256")
BN = rb.BN
PHI4 = rb.PHI4
ALL_BUILDS = rb.ALL_BUILDS
NO_PHI4 = rb.NO_PHI4
TYPES = ss.TYPES
LIMIT = 0.05
NAMES = ["R1", "R2", "R3", "R4", "R4-bn"]
r4 = ss.r4


def cid2(m, v):
    rt = "ollama" if v == "ollama" else "llamacpp"
    cc = "c4x3072" if v == "c4x3072" else "c1x8192"
    tag = {"fa_off": "confirm2-faoff", "ubatch512": "confirm2-ub512"}.get(v, "confirm2")
    return "%s__%s__gpu__%s__r1__cache-prefix__v4__nli-itemfirst-v1-p2__%s" % (m, rt, cc, tag)


def build_bn(runs, best):
    all_runs = [(m, v) for m in ALL_BUILDS for v in ss.RUN_VARIANTS if runs[m][v] is not None]
    ids = {BN: ga.ids_for(BN, [runs[m][v] for m, v in all_runs])}
    f0 = runs[all_runs[0][0]][all_runs[0][1]]["rows"]
    gold = {BN: [ga.CODE[f0[i]["gold"]] for i in ids[BN]]}
    votes, acc = {}, {}
    for mv in all_runs:
        rows = runs[mv[0]][mv[1]]["rows"]
        votes[(mv, BN)] = [ga.label(rows[i]) if ga.label(rows[i]) < ga.PF else -1 for i in ids[BN]]
        acc[(mv, BN)] = sum(1 for i in ids[BN] if rows[i]["correct"]) / len(ids[BN])
    gfreq = {BN: [gold[BN].count(g) / len(gold[BN]) for g in range(3)]}
    rows = runs[best]["ref"]["rows"]
    base = {BN: [(ga.top_letter_prob(rows[i]), 1 if rows[i]["correct"] else 0) for i in ids[BN]]}
    return {"runs": runs, "all_runs": all_runs, "ids": ids, "gold": gold, "votes": votes, "acc": acc, "gfreq": gfreq, "base": base}


def verify_fit(bfit):
    orig_runs = {m: {v: ga.load_run(m, v) for v in ss.RUN_VARIANTS} for m in ALL_BUILDS}
    O = ca.build_data(orig_runs, "qwen2.5-14b-q4")
    ids = O["ids"][BN]
    errs = {mv: [0 if orig_runs[mv[0]][mv[1]]["rows"][i]["correct"] else 1 for i in ids] for mv in O["all_runs"]}
    fit = rb.Fit(errs)
    d_pair = 0.0
    for a, b in itertools.combinations(sorted(O["all_runs"]), 2):
        p = bfit["pairs"]["%s:%s|%s:%s" % (a + b)]
        ph = fit.pphi(a, b)
        d_pair = max(d_pair, abs(fit.rho(a, b) - p["tetrachoric"]), 0.0 if ph is None or p["phi"] is None else abs(ph - p["phi"]))
    d_wrong = 0.0
    for m in ALL_BUILDS:
        w = rb.wrong_from(O["gold"][BN], rb.labs_of(O, (m, "ref"), BN))
        for g in range(3):
            d_wrong = max(d_wrong, max(abs(x - y) for x, y in zip(w[g], bfit["wrong_label_distribution"][m][str(g)])))
    d_acc = max(abs(O["acc"][(mv, BN)] - bfit["eval_accuracy"]["%s:%s" % mv]) for mv in O["all_runs"])
    return {"max_abs_diff_pairs": d_pair, "max_abs_diff_wrong_labels": d_wrong, "max_abs_diff_accuracy": d_acc}


def frozen_hashes():
    lines = open(SHA_FILE, encoding="utf8").read().split("\n")
    out, seen = [], set()
    for l in lines:
        parts = l.split()
        if len(parts) == 2 and len(parts[0]) == 64 and parts[1].lstrip("*") not in seen:
            seen.add(parts[1].lstrip("*"))
            path = os.path.join(ROOT, parts[1].lstrip("*"))
            now = hashlib.sha256(open(path, "rb").read()).hexdigest()
            out.append({"file": parts[1].lstrip("*"), "saved": parts[0], "now": now, "match": now == parts[0]})
    stamp = next((l.strip() for l in lines if l.strip().endswith("Z")), "")
    return out, stamp


def fci(c, p=4):
    return "n/a" if not c or c[0] is None else ("%." + str(p) + "f to %." + str(p) + "f") % (c[0], c[1])


def fmt(x, p=3):
    return "n/a" if x is None else ("%." + str(p) + "f") % x


def write_csv(name, rows):
    rows = ca.flat(rows)
    fields = []
    for r in rows:
        for x in r:
            if x not in fields:
                fields.append(x)
    with open(os.path.join(OUT, PREFIX + name + ".csv"), "w", encoding="utf8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def main():
    t0 = time.time()
    hashes, stamp = frozen_hashes()
    fitm = json.load(open(ca.FIT_FILE, encoding="utf8"))
    fitb = json.load(open(BN_FIT, encoding="utf8"))
    frozen_m = ca.FrozenFit(fitm)
    frozen_b = ca.FrozenFit(fitb)
    check = verify_fit(fitb)
    print("fit check", check, flush=True)
    wrong_m = {m: {int(g): v for g, v in d.items()} for m, d in fitm["wrong_label_distribution"].items()}
    wrong_b = {m: {int(g): v for g, v in d.items()} for m, d in fitb["wrong_label_distribution"].items()}
    wrong_b_err = dict(wrong_b)
    wrong_b_err[PHI4] = {int(g): v for g, v in fitb["wrong_label_distribution_phi4_parse_failure_as_error"].items()}
    orig_acc = {(tuple(k.split(":")), BN): a for k, a in fitb["eval_accuracy"].items()}
    orig_gf = fitb["eval_gold_frequency"]

    ca.RUNS, ca.META, ca.fresh_cid = RUNS2, META2, cid2
    runs, inventory = ca.load_fresh()
    missing = [r for r in inventory if not r["present"]]
    if missing:
        print("missing runs", [r["config_id"] for r in missing], flush=True)
        sys.exit(1)
    D = build_bn(runs, "qwen2.5-14b-q4")
    manifest = json.load(open(os.path.join(ROOT, "data", "confirm", "confirm2_manifest.json"), encoding="utf8"))

    A = {"fresh": (D["acc"], D["gfreq"][BN]), "orig": (orig_acc, orig_gf)}
    corrs = {"mnli": frozen_m, "bn": frozen_b}

    def models(wb):
        out = {}
        for v, an in (("A", "fresh"), ("B", "orig")):
            for rl in ("R1", "R2", "R3"):
                out["%s %s" % (rl, v)] = {"rule": rl, "acc": A[an][0]}
            out["R4 %s" % v] = {"rule": "R4", "acc": A[an][0], "gfreq": A[an][1], "corr": "mnli", "wrong": wrong_m}
            out["R4-bn %s" % v] = {"rule": "R4", "acc": A[an][0], "gfreq": A[an][1], "corr": "bn", "wrong": wb}
        return out

    T = {k: [] for k in ("mae", "mae_type", "safe", "rc", "matched", "price")}
    success, P = [], {}
    D_err, moved, others = rb.recode_phi4(D, BN)
    for name, builds, mode, DD, wb in (("with_phi4", ALL_BUILDS, "abstain", D, wrong_b), ("no_phi4", NO_PHI4, "abstain", D, wrong_b),
                                       ("with_phi4", ALL_BUILDS, "error", D_err, wrong_b_err)):
        ms = models(wb)
        res = rb.evaluate(name, builds, BN, DD, ms, corrs, frozen_m, "confirm2")
        pt = rb.point(res, ms)
        B = rb.boot(res, ms, len(DD["ids"][BN]))
        P[(name, mode)] = (pt, B)
        for mk in ms:
            T["mae"].append({"roster": name, "phi4_parse_failures": mode, "model": mk, "cells": pt[mk]["cells"], "mae": r4(pt[mk]["mae"]), "ci": B["mae"][mk],
                             "mae_wrong_accept": r4(pt[mk]["mae_wrong_accept"]), "mae_no_quorum": r4(pt[mk]["mae_no_quorum"])})
            for ty in TYPES:
                if ty in pt[mk]:
                    T["mae_type"].append({"roster": name, "phi4_parse_failures": mode, "model": mk, "type": ty, "cells": pt[mk][ty][1],
                                          "mae": r4(pt[mk][ty][0]), "ci": B["type"].get((mk, ty))})
        for v in ("A", "B"):
            row = {"roster": name, "phi4_parse_failures": mode, "variant": v, "primary": mode == "abstain"}
            for nm in NAMES:
                row[nm] = r4(pt["%s %s" % (nm, v)]["mae"])
            row["R4-bn ci"] = B["mae"]["R4-bn %s" % v]
            row["le_0_05"] = row["R4-bn"] <= LIMIT
            row["below_all_others"] = all(row["R4-bn"] < row[nm] for nm in ("R1", "R2", "R3", "R4"))
            row["success"] = row["le_0_05"] and row["below_all_others"]
            row["mixed_R4-bn"] = r4(pt["R4-bn %s" % v]["mixed"][0]) if "mixed" in pt["R4-bn %s" % v] else None
            row["mixed_R4"] = r4(pt["R4 %s" % v]["mixed"][0]) if "mixed" in pt["R4 %s" % v] else None
            success.append(row)
        if mode == "abstain":
            res_e = ca.evaluate(name, builds, [BN], DD, sorted(set(ss.cells()) | set(ca.PRICE_CELLS)), {}, frozen_m, wrong_m, "confirm2-emp")
            Be = ca.boot(name, [BN], DD, res_e, {})
            tb = ca.tables(name, [BN], DD, res_e, Be, {}, "fresh2")
            for k in ("safe", "rc", "matched", "price"):
                T[k] += tb[k]
        print("done", name, mode, round(time.time() - t0), "s", flush=True)

    overall = all(r["success"] for r in success if r["primary"])
    os.makedirs(OUT, exist_ok=True)
    for k, rows in list(T.items()) + [("success", success)]:
        write_csv(k, rows)
    summary = {"label": "confirmatory test of R4-bn (pre-registered in config/preregistration_bangla_confirm.md)", "hashes": hashes, "timestamp": stamp,
               "fit_check": check, "inventory": inventory, "manifest": manifest, "phi4_recoded": moved, "success": success, "overall": overall, **T}
    with open(os.path.join(OUT, PREFIX + "summary.json"), "w", encoding="utf8") as fh:
        json.dump(summary, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(OUT, PREFIX + "report.md"), "w", encoding="utf8", newline="\n") as fh:
        fh.write(report(summary, T, success, inventory, manifest, hashes, stamp, check, moved, others))
    for r in success:
        print("%s %s variant %s: R4-bn %.4f (R1 %.4f R2 %.4f R3 %.4f R4 %.4f) %s" % (
            r["roster"], "parse failures as " + ("abstentions" if r["phi4_parse_failures"] == "abstain" else "errors (secondary)"), r["variant"],
            r["R4-bn"], r["R1"], r["R2"], r["R3"], r["R4"], "success" if r["success"] else "failure"), flush=True)
    print("overall pre-registered criterion:", "success" if overall else "failure", flush=True)
    print("elapsed %.0f s" % (time.time() - t0), flush=True)


def report(S, T, success, inventory, manifest, hashes, stamp, check, moved, others):
    md = ["# Bangla confirmation of R4-bn", "",
          "Confirmatory test pre-registered in config/preregistration_bangla_confirm.md before any run on these items. Frozen files and sha256 (saved %s):" % stamp, "",
          "| File | Saved sha256 | Matches now |", "|---|---|---|"]
    for h in hashes:
        md.append("| %s | %s | %s |" % (h["file"], h["saved"], "yes" if h["match"] else "NO"))
    md += ["", "R4-bn reads its correlations, wrong-label distributions and original Bangla accuracies from config/r4_bangla_fit.json; a recompute from the original runs agrees (max abs difference: pairs %.2g, wrong labels %.2g, accuracies %.2g). Frozen R1 to R4 read results/run_meta/r4_fit_mnli.json." % (
        check["max_abs_diff_pairs"], check["max_abs_diff_wrong_labels"], check["max_abs_diff_accuracy"]), "",
           "Same grid, composition types, member sets (126 cap, seed 2027), Monte Carlo draws (M = 2000), metric and bootstrap (1000 item resamples, seed 2027) as the confirmation study. Variant A uses accuracies and gold frequencies from these items; variant B uses the original Bangla eval items.", "",
           "## Items and runs", "",
           "data/confirm/xnli_bn_2.jsonl: %d items from %d XNLI Bangla test rows after removing %d whose text hash matches an item in data/eval, data/dev or data/confirm (all tasks); seed %d; labels %s; overlap %d; duplicates within %d." % (
               manifest["n"], manifest["source_rows"], manifest["removed_as_used"], manifest["seed"],
               ", ".join("%s %d" % kv for kv in sorted(manifest["label_counts"].items())), manifest["overlap_with_used"], manifest["duplicate_hashes_within"]), "",
           "| Build | Variant | Items | Complete | Error rows | Parse failures | Spill | Accuracy |", "|---|---|---|---|---|---|---|---|"]
    for r in inventory:
        md.append("| %s | %s | %d | %s | %d | %d | %s | %.3f |" % (r["build"], r["variant"], r["items"], "yes" if r["complete"] else "no", r["error_rows"],
                                                             r["parse_failures"], "yes" if r["spill_suspected"] else "no", r["accuracy"]))
    md += ["", "## Success", "",
           "Criterion: R4-bn MAE of P(wrong accept) and P(no quorum) at most 0.05 in both variants, with and without phi4, and below frozen R4 and R1 to R3 in the same variant. Parse failures are abstentions, as in every earlier analysis; parse failures as errors are reported as a secondary row.", "",
           "| Roster | Parse failures | Variant | R4-bn (95% CI) | R1 | R2 | R3 | R4 | At most 0.05 | Below R1 to R4 | Success | Mixed: R4-bn / R4 |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in success:
        md.append("| %s | %s | %s | %.4f (%s) | %.4f | %.4f | %.4f | %.4f | %s | %s | %s | %s / %s |" % (
            r["roster"], "abstentions" if r["phi4_parse_failures"] == "abstain" else "errors (secondary)", r["variant"], r["R4-bn"], fci(r["R4-bn ci"]),
            r["R1"], r["R2"], r["R3"], r["R4"], "yes" if r["le_0_05"] else "no", "yes" if r["below_all_others"] else "no", "yes" if r["success"] else "no",
            fmt(r["mixed_R4-bn"], 4), fmt(r["mixed_R4"], 4)))
    md += ["", "Pre-registered criterion over both variants and both rosters (abstentions): %s." % ("success" if S["overall"] else "failure"), "",
           "## MAE per rule (with 95% CI)", "", "| Roster | Parse failures | Model | Cells | MAE (95% CI) | MAE wrong accept | MAE no quorum |", "|---|---|---|---|---|---|---|"]
    for r in T["mae"]:
        md.append("| %s | %s | %s | %d | %.4f (%s) | %.4f | %.4f |" % (r["roster"], r["phi4_parse_failures"], r["model"], r["cells"], r["mae"], fci(r["ci"]),
                                                                  r["mae_wrong_accept"], r["mae_no_quorum"]))
    for v in ("A", "B"):
        md += ["", "## MAE per composition type, variant %s (95%% CI)" % v, "", "| Roster | Parse failures | Type | Cells | %s |" % " | ".join(NAMES), "|---|---|---|---|" + "---|" * len(NAMES)]
        by = {(r["roster"], r["phi4_parse_failures"], r["model"], r["type"]): r for r in T["mae_type"]}
        for roster, mode in (("with_phi4", "abstain"), ("no_phi4", "abstain"), ("with_phi4", "error")):
            for ty in TYPES:
                k = (roster, mode, "R1 %s" % v, ty)
                if k not in by:
                    continue
                md.append("| %s | %s | %s | %d | %s |" % (roster, mode, ty, by[k]["cells"], " | ".join(
                    "%.4f (%s)" % (by[(roster, mode, "%s %s" % (nm, v), ty)]["mae"], fci(by[(roster, mode, "%s %s" % (nm, v), ty)]["ci"], 3)) for nm in NAMES)))
    md += ["", "## Safe-quorum statements (empirical)", "", "Smallest (n, q) with P(wrong accept) at most 0.05 and P(no quorum) at most 0.25.", "",
           "| Roster | Type | f | n with data | Statement | Lowest WA with NQ at most 0.25 |", "|---|---|---|---|---|---|"]
    for r in T["safe"]:
        md.append("| %s | %s | %d | %s | %s | %s |" % (r["task"], r["type"], r["f"], r["n_with_data"], r["statement"], r["lowest_wa_with_nq_ok"]))
    md += ["", "## Risk-coverage", "", "| Roster | Type | f | n | q | Coverage (95% CI) | Selective accuracy (95% CI) | Wrong accept (95% CI) |", "|---|---|---|---|---|---|---|---|"]
    for r in T["rc"]:
        md.append("| %s | %s | %d | %d | %d | %s (%s) | %s (%s) | %s (%s) |" % (r["task"], r["type"], r["f"], r["n"], r["q"], fmt(r["coverage"]), fci(r["coverage_ci"], 3),
                                                                        fmt(r["selective_accuracy"]), fci(r["selective_accuracy_ci"], 3), fmt(r["wrong_accept"]), fci(r["wrong_accept_ci"], 3)))
    md += ["", "Matched coverage: selective accuracy on the upper concave hull of (coverage, P(correct accept)) over n in 3, 5, 7, 9; baseline qwen2.5-14b-q4 reference run with a top-letter probability threshold.", "",
           "| Roster | Type | f | Max coverage | At 0.5 | At 0.7 | At 0.9 |", "|---|---|---|---|---|---|---|"]
    groups = {}
    for r in T["matched"]:
        groups.setdefault((r["task"], r["type"], r["f"]), {})[r["coverage"]] = r
    for (t, ty, f), rs in groups.items():
        md.append("| %s | %s | %d | %s | %s |" % (t, ty, f, fmt(rs[0.5]["max_coverage"]), " | ".join("%s (%s)" % (fmt(rs[c]["selective_accuracy"]), fci(rs[c]["ci"], 3)) for c in ca.COVS)))
    md += ["", "## Price of decentralization, n = 5", "",
           "Committees of 5 with f adversaries; cells with f greater than n - q are outside the pre-registered grid and marked. Single best build: qwen2.5-14b-q4 thresholded to the committee's coverage; with one adversary controlling it every accepted item is wrong.", "",
           "| Roster | Type | q | f | Sets | In grid | Wrong accept (95% CI) | Coverage (95% CI) | Selective accuracy (95% CI) | Single build sel. acc, honest | Single build wrong accept, honest | Single build wrong accept, 1 adversary |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in T["price"]:
        if not r["member_sets"]:
            md.append("| %s | %s | %d | %d | 0 | | no committee | | | | | |" % (r["task"], r["type"], r["q"], r["f"]))
            continue
        md.append("| %s | %s | %d | %d | %d | %s | %s (%s) | %s (%s) | %s (%s) | %s | %s | %s |" % (
            r["task"], r["type"], r["q"], r["f"], r["member_sets"], "yes" if r["in_preregistered_grid"] else "no", fmt(r["wrong_accept"]), fci(r["wrong_accept_ci"], 3),
            fmt(r["coverage"]), fci(r["coverage_ci"], 3), fmt(r["selective_accuracy"]), fci(r["selective_accuracy_ci"], 3),
            fmt(r["single_sel_acc_honest"]), fmt(r["single_wrong_accept_honest"]), fmt(r["single_wrong_accept_one_adversary"])))
    md += ["", "Secondary: %d phi4 parse failures recoded as votes for the wrong label with the most votes among the other %d reference builds (ties C, A, B); R4-bn then uses the frozen recoded phi4 wrong-label distribution from the fit file." % (moved, others), "",
           "All results are reported, including failures.", ""]
    return "\n".join(md)


if __name__ == "__main__":
    main()
