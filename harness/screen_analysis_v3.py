import itertools
import json
import math
import os
import random
import statistics

import grid_analysis as ga
import screen_analysis as sa
import screen_analysis_v2 as v2
from models import MODELS

PHI4 = "phi4-14b-q4"
R9 = list(sa.ORDER)
R10 = R9 + [PHI4]
SHORT = dict(sa.SHORT)
SHORT[PHI4] = "Phi4-Q4"
TASKS = sa.TASKS
SETS = v2.SETS
LETTER_ORDER = [2, 0, 1]
LETTER_CODE = {"A": 2, "B": 0, "C": 1}
CONFIGS = [("pf_as_error", "no_phi4", R9, "abstain"), ("pf_as_error", "phi4_abstain", R10, "abstain"),
           ("pf_as_error", "phi4_error", R10, "error"), ("pf_excluded", "no_phi4", R9, "abstain"),
           ("pf_excluded", "phi4", R10, "abstain")]
MATCH_WINDOW = 0.10
SOFT_THRESHOLD = 0.7
r4 = v2.r4


def use_roster(roster):
    v2.ORDER = roster
    sa.ORDER = roster


def worst_wrong(counts, gold):
    wrong = [l for l in LETTER_ORDER if l != gold]
    return max(wrong, key=lambda l: (counts[l], -LETTER_ORDER.index(l)))


def phi4_error_votes(votes, gold, roster):
    out = list(votes[PHI4])
    for i, v in enumerate(out):
        if v >= 0:
            continue
        c = [0, 0, 0]
        for m in roster:
            if m != PHI4 and votes[m][i] >= 0:
                c[votes[m][i]] += 1
        out[i] = worst_wrong(c, gold[i])
    return out


def h3(err, n, seed, roster, exclude=()):
    use_roster(roster)
    return v2.boot_h3(err, n, seed, exclude)


def mcnemar_pair(cc, sc):
    b = sum(1 for x, y in zip(cc, sc) if x and not y)
    c = sum(1 for x, y in zip(cc, sc) if y and not x)
    return b, c, v2.mcnemar_exact(b, c)


def spearman(x, y):
    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            for k in range(i, j + 1):
                r[order[k]] = (i + j) / 2 + 1
            i = j + 1
        return r
    rx, ry = ranks(x), ranks(y)
    n = len(x)
    mx, my = sum(rx) / n, sum(ry) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    sxx = sum((a - mx) ** 2 for a in rx)
    syy = sum((b - my) ** 2 for b in ry)
    return None if sxx == 0 or syy == 0 else sxy / math.sqrt(sxx * syy)


def letter_probs(r):
    p = [0.0, 0.0, 0.0]
    for t in r.get("top_logprobs_first") or []:
        tok = (t.get("token") or "").strip().lstrip("(")
        if tok in LETTER_CODE and t.get("logprob") is not None:
            p[LETTER_CODE[tok]] += math.exp(t["logprob"])
    s = sum(p)
    return None if s == 0 else [x / s for x in p]


def analyze_config(data, dev, sets, variant, cname, roster, mode):
    use_roster(roster)
    floor = {}
    for t in TASKS:
        ids = sets[t]
        floor[t] = [m for m in roster if sa.wilson(sum(1 for i in ids if data[m]["rows"][i]["correct"]), len(ids))[0] > sa.FLOOR]
    floor["english_pooled"] = [m for m in roster if m in floor["mnli_en"] and m in floor["snli_en"]]
    out = {"variant": variant, "roster": cname, "phi4_parse_failures": mode if PHI4 in roster else None, "sets": {}}
    for s in SETS:
        use_roster(roster)
        ids = sets[s]
        gold, votes, err, acc, P = v2.task_data(data, ids)
        if mode == "error":
            votes[PHI4] = phi4_error_votes(votes, gold, roster)
        nulls = v2.null_draws(acc, "%s|%s|%s|null|2027" % (variant, cname, s))
        C = v2.Committee(dev, s, gold, votes, nulls, P)
        ent = out["sets"][s] = {"n_items": len(ids), "acc": {m: r4(acc[m]) for m in roster}, "primary_members": floor[s]}
        for kind, members in (("primary", floor[s]), ("sensitivity", roster)):
            r = C.eval(members)
            ent[kind] = {"members": members, "tie_rule_acc": r4(r["acc"]), "ci95": [r4(x) for x in r["ci95"]], "ties": r["ties"],
                         "no_votes": r["no_votes"], "null_acc": r4(r["null_acc"]), "diff": r4(r["diff"]),
                         "mean_phi": r4(r["mean_phi"]), "n_eff": r4(r["n_eff"]),
                         "curves": v2.curves(C, members, dev, s, "%s|%s|%s|%s|subsets|2027" % (variant, cname, s, kind))}
        ent["pairs"] = []
        for a, b, name in v2.PAIRS + [("qwen2.5-14b-q4", PHI4, "Qwen 14B Q4 vs Phi4 14B Q4")]:
            if a not in roster or b not in roster:
                continue
            agree = sum(1 for x, y in zip(votes[a], votes[b]) if x >= 0 and x == y) / len(ids)
            ent["pairs"].append({"pair": name, "a": a, "b": b, "phi": r4(P[a][b]), "label_agreement": r4(agree)})
        ent["h3"] = h3(err, len(ids), "%s|%s|%s|boot|2027" % (variant, cname, s), roster)
        ent["h3_no_llama"] = h3(err, len(ids), "%s|%s|%s|boot|2027" % (variant, cname, s), roster, ("llama3.1",))
        use_roster(roster)
        single = v2.ranked(floor[s], dev, s)[0]
        sc = [1 - e for e in err[single]]
        tests = []
        for kind in ("best_first", "family_first"):
            order = ent["primary"]["curves"][kind + "_order"]
            for k in sorted({3, 5, len(order)}):
                cc = v2.committee_correct(order[:k], dev, s, votes, gold)
                b, c, p = mcnemar_pair(cc, sc)
                tests.append({"committee": kind, "k": k, "members": order[:k], "committee_acc": r4(sum(cc) / len(cc)),
                              "single": single, "single_acc": r4(sum(sc) / len(sc)), "committee_only_right": b,
                              "single_only_right": c, "p_exact": p})
        ent["mcnemar_vs_best_single"] = tests
        if variant == "pf_as_error":
            ent["_votes"], ent["_gold"], ent["_err"], ent["_P"] = votes, gold, err, P
        print("done", variant, cname, s, flush=True)
    return out


def matched_committees(entry, dev, roster):
    res = {}
    sets = entry["sets"]
    eng = {m: (sets["mnli_en"]["acc"][m] * sets["mnli_en"]["n_items"] + sets["snli_en"]["acc"][m] * sets["snli_en"]["n_items"]) /
           (sets["mnli_en"]["n_items"] + sets["snli_en"]["n_items"]) for m in roster}
    best = max(eng.values())
    builds = [m for m in roster if eng[m] >= best - MATCH_WINDOW - 1e-12]
    res["english_acc"] = {m: r4(eng[m]) for m in roster}
    res["best_english_acc"] = r4(best)
    res["builds"] = builds
    res["subsets"] = {}
    use_roster(roster)
    for s in SETS:
        e = sets[s]
        votes, gold, err, P = e["_votes"], e["_gold"], e["_err"], e["_P"]
        rows = []
        for k in range(2, len(builds) + 1):
            for sub in itertools.combinations(builds, k):
                sub = list(sub)
                cc = v2.committee_correct(sub, dev, s, votes, gold)
                single = v2.ranked(sub, dev, s)[0]
                sc = [1 - x for x in err[single]]
                b, c, p = mcnemar_pair(cc, sc)
                mp = v2.mean_phi(sub, P)
                rows.append({"members": sub, "k": k, "acc": r4(sum(cc) / len(cc)), "mean_phi": r4(mp), "n_eff": r4(v2.n_eff(sub, P)),
                             "single": single, "single_acc": r4(sum(sc) / len(sc)), "committee_only_right": b,
                             "single_only_right": c, "p_exact": p})
        res["subsets"][s] = rows
    return res


def qwen14_pairs(entry, roster):
    out = {}
    a = "qwen2.5-14b-q4"
    for t in TASKS:
        e = entry["sets"][t]
        votes, P = e["_votes"], e["_P"]
        n = len(e["_gold"])
        out[t] = [{"other": b, "phi": r4(P[a][b]),
                   "label_agreement": r4(sum(1 for x, y in zip(votes[a], votes[b]) if x >= 0 and x == y) / n)}
                  for b in roster if b != a]
    return out


def ordered_plurality(member_cols, gold):
    out = []
    v2.plurality(member_cols, gold, out)
    return sum(out) / len(out) if out else None


def g4_supplement(runs, dev, grid):
    res = {}
    for m, cells in grid["g4"].items():
        res[m] = {}
        for t, g in cells.items():
            reps = g["replica_committee"]
            ids = ga.ids_for(t, [runs[m][v] for v in reps])
            gold = [ga.CODE[runs[m]["ref"]["rows"][i]["gold"]] for i in ids]

            def col(rows):
                return [ga.label(rows[i]) if ga.label(rows[i]) < ga.PF else -1 for i in ids]

            def evaluate(members):
                order = sorted(range(len(members)), key=lambda j: (-dev[members[j][0]][t]["acc"], j))
                cols = [col(members[j][1]) for j in order]
                acc = ordered_plurality(cols, gold)
                rho = ga.mean_phi([x[1] for x in members], ids)
                return {"acc": r4(acc), "mean_phi": r4(rho), "n_eff": r4(ga.n_eff(len(members), rho))}
            base = [(m, runs[m][v]["rows"]) for v in reps]
            rest = [(m, runs[m][v]["rows"]) for v in reps if v != g["most_correlated_replica"]]
            ent = {"replica": evaluate(base), "replica_members": reps, "replaced": g["most_correlated_replica"],
                   "infra_replacement": g["infra_replacement"]}
            ent["infra_swap"] = evaluate(rest + [(m, runs[m][g["infra_replacement"]]["rows"])]) if g["infra_replacement"] else None
            swaps = []
            for sw in g["model_swaps"]:
                o = sw["build"]
                e = evaluate(rest + [(o, runs[o]["ref"]["rows"])])
                e["build"] = o
                swaps.append(e)
            ent["model_swaps"] = swaps
            ent["model_swap_mean_acc"] = r4(statistics.mean(x["acc"] for x in swaps)) if swaps else None
            ent["model_swap_mean_n_eff"] = r4(statistics.mean(x["n_eff"] for x in swaps if x["n_eff"] is not None)) if swaps else None
            ent["single_ref_acc"] = r4(sum(1 for i in ids if runs[m]["ref"]["rows"][i]["correct"]) / len(ids))
            res[m][t] = ent
    return res


def borderline_vs_flips(runs, grid, models):
    per_task = {}
    enrich = {}
    probs = {m: {i: ga.top_letter_prob(r) for i, r in runs[m]["ref"]["rows"].items()} for m in models if runs[m]["ref"]}
    for t in TASKS:
        rows = []
        for m in models:
            if m not in probs:
                continue
            ps = [p for i, p in probs[m].items() if runs[m]["ref"]["rows"][i]["task"] == t and p is not None]
            missing = sum(1 for i, p in probs[m].items() if runs[m]["ref"]["rows"][i]["task"] == t and p is None)
            fl = [f for f in grid["flips"] if f["model"] == m and f["task"] == t and f["g1_variant"]]
            if not fl:
                continue
            rows.append({"build": m, "borderline_share": r4(sum(1 for p in ps if p < SOFT_THRESHOLD) / len(ps)),
                         "items_without_letter": missing, "g1_variants": [f["variant"] for f in fl],
                         "mean_flip_rate": r4(statistics.mean(f["flip_rate"] for f in fl))})
        rho = spearman([r["borderline_share"] for r in rows], [r["mean_flip_rate"] for r in rows]) if len(rows) > 2 else None
        per_task[t] = {"builds": rows, "spearman": r4(rho), "n_builds": len(rows)}
        flip_below = flip_n = all_below = all_n = 0
        for f in grid["flips"]:
            if f["task"] != t or not f["g1_variant"] or f["model"] not in probs:
                continue
            ids = ga.ids_for(t, [runs[f["model"]]["ref"], runs[f["model"]][f["variant"]]])
            pm = probs[f["model"]]
            for i in ids:
                p = pm[i]
                if p is None:
                    continue
                all_n += 1
                all_below += p < SOFT_THRESHOLD
            ref, var = runs[f["model"]]["ref"]["rows"], runs[f["model"]][f["variant"]]["rows"]
            for i in [i for i in ids if ga.label(ref[i]) != ga.label(var[i])]:
                p = pm[i]
                if p is None:
                    continue
                flip_n += 1
                flip_below += p < SOFT_THRESHOLD
        sf = flip_below / flip_n if flip_n else None
        sa_ = all_below / all_n if all_n else None
        enrich[t] = {"flips_with_letter": flip_n, "share_flips_below_0_7": r4(sf), "item_pairs_with_letter": all_n,
                     "share_items_below_0_7": r4(sa_), "enrichment": r4(sf / sa_) if sf is not None and sa_ else None}
    return per_task, enrich


def soft_voting(runs, dev, configs, matched):
    res = {}
    for key, entry, roster, mode in configs:
        res[key] = {}
        use_roster(roster)
        for s in SETS:
            ts = ["mnli_en", "snli_en"] if s == "english_pooled" else [s]
            ids = []
            for t in ts:
                ids += ga.ids_for(t, [runs[m]["ref"] for m in roster])
            gold = [ga.CODE[runs[roster[0]]["ref"]["rows"][i]["gold"]] for i in ids]
            hard = {m: [ga.label(runs[m]["ref"]["rows"][i]) if ga.label(runs[m]["ref"]["rows"][i]) < ga.PF else -1 for i in ids] for m in roster}
            soft = {m: [letter_probs(runs[m]["ref"]["rows"][i]) if hard[m][j] >= 0 else None for j, i in enumerate(ids)] for m in roster}
            if mode == "error":
                hard[PHI4] = phi4_error_votes(hard, gold, roster)
                soft[PHI4] = [soft[PHI4][j] if soft[PHI4][j] is not None else [1.0 if l == hard[PHI4][j] else 0.0 for l in range(3)]
                              for j in range(len(ids))]
            e = entry["sets"][s]
            cur = e["primary"]["curves"]
            comms = [("primary", e["primary"]["members"]), ("sensitivity", roster)]
            for kind in ("best_first", "family_first"):
                order = cur[kind + "_order"]
                for k in sorted({3, 5, len(order)}):
                    comms.append(("%s k=%d" % (kind, k), order[:k]))
            if matched is not None and key in matched:
                comms.append(("accuracy-matched, all", matched[key]["builds"]))
            rows = []
            for name, members in comms:
                order = v2.ranked(members, dev, s)
                hard_acc = ordered_plurality([hard[m] for m in order], gold)
                accs = {}
                for wname in ("unweighted", "dev_weighted"):
                    ok = 0
                    for j, g in enumerate(gold):
                        tot = [0.0, 0.0, 0.0]
                        any_v = False
                        for m in members:
                            p = soft[m][j]
                            if p is None:
                                continue
                            w = 1.0 if wname == "unweighted" else dev[m][s]["acc"]
                            any_v = True
                            for l in range(3):
                                tot[l] += w * p[l]
                        if not any_v:
                            continue
                        win = max(LETTER_ORDER, key=lambda l: (tot[l], -LETTER_ORDER.index(l)))
                        ok += win == g
                    accs[wname] = r4(ok / len(gold))
                rows.append({"committee": name, "members": members, "hard_plurality_block_a": r4(hard_acc),
                             "soft_unweighted": accs["unweighted"], "soft_dev_weighted": accs["dev_weighted"]})
            res[key][s] = {"n_items": len(ids), "rows": rows}
    return res


def main():
    use_roster(R10)
    data = sa.load()
    dev = v2.load_dev()
    grid = json.load(open(os.path.join(ga.OUT, "grid_summary.json"), encoding="utf8"))
    results = {}
    for variant, cname, roster, mode in CONFIGS:
        use_roster(roster)
        sets, dropped = v2.build_sets(data)
        e = analyze_config(data, dev, sets[variant], variant, cname, roster, mode)
        e["dropped_items"] = {t: sum(1 for i in dropped if data[roster[0]]["rows"][i]["task"] == t) for t in TASKS} if variant == "pf_excluded" else None
        results["%s|%s" % (variant, cname)] = e
    matched = {}
    for key in ("pf_as_error|no_phi4", "pf_as_error|phi4_abstain", "pf_as_error|phi4_error"):
        roster = R9 if key.endswith("no_phi4") else R10
        matched[key] = matched_committees(results[key], dev, roster)
    q14 = qwen14_pairs(results["pf_as_error|phi4_abstain"], R10)
    runs = {m: {v: ga.load_run(m, v) for v in ga.VARIANTS} for m in R10}
    g4s = g4_supplement(runs, dev, grid)
    border, enrich = borderline_vs_flips(runs, grid, R10)
    soft = soft_voting(runs, dev, [(k, results[k], R9 if k.endswith("no_phi4") else R10, "error" if k.endswith("phi4_error") else "abstain")
                                    for k in ("pf_as_error|no_phi4", "pf_as_error|phi4_abstain", "pf_as_error|phi4_error")], matched)
    for e in results.values():
        for s in e["sets"].values():
            for k in [k for k in s if k.startswith("_")]:
                del s[k]
    pf = {}
    for t in TASKS:
        ids = [i for i in data[R10[0]]["rows"] if data[R10[0]]["rows"][i]["task"] == t]
        pf[t] = {m: {"parse_failures": sum(1 for i in ids if data[m]["rows"][i]["parse_failure"]),
                     "acc_pf_as_error": r4(sum(1 for i in ids if data[m]["rows"][i]["correct"]) / len(ids))} for m in R10}
    S = {"roster_note": "phi4-14b-q4 admitted on dev only after the screen (config/prompt_selection.json, model_roster_added)",
         "dev_accuracy": {m: {**{t: r4(dev[m][t]["acc"]) for t in TASKS}, "mean": r4(dev[m]["mean"])} for m in R10},
         "configs": results, "accuracy_matched": matched, "qwen14_pairs": q14, "g4_supplement": g4s,
         "borderline_vs_flip_rate": border, "enrichment": enrich, "soft_voting_exploratory": soft, "parse_failures": pf}
    with open(os.path.join(sa.OUT, "screen_summary_v3.json"), "w", encoding="utf8") as f:
        json.dump(S, f, ensure_ascii=False, indent=1)
    md = report(S)
    with open(os.path.join(sa.OUT, "screen_report_v3.md"), "w", encoding="utf8", newline="\n") as f:
        f.write(md)
    print("written", len(md.splitlines()), "lines")


def ci(c):
    return "%.3f to %.3f" % (c[0], c[1])


def f3(x):
    return "n/a" if x is None else "%.3f" % x


def names(ms):
    return ", ".join(SHORT[m] for m in ms)


def report(S):
    md = ["# Accuracy screen, analysis v3", "",
          "Source: screen runs (r0) for the committee analyses, Block A reference runs (r1, top-10 logprobs) for borderline, enrichment and soft voting, grid runs for the G4 supplement. No new model runs.",
          "Roster: the 9 screen builds plus phi4-14b-q4 (Phi4-Q4), admitted on dev only after the screen. Every committee result is given for three rosters: no_phi4 (the v2 roster), phi4_abstain (phi4 parse failures abstain, as for every other member) and phi4_error (each phi4 parse failure becomes a vote for the wrong label with the most votes from the other nine builds on that item, ties by letter order A, B, C).",
          "Tie rule, floor, null and bootstrap settings as in v2. Item variant pf_excluded drops every item on which any roster member failed to parse; there phi4_abstain and phi4_error coincide and are reported once as phi4.",
          "Subset enumeration for size curves: all subsets when at most 200 exist, otherwise 200 random subsets (10 members, k = 4 to 6).", "",
          "Data note: phi4 parse failures on the screen run: %s. The Bangla failures are open-ended answers (\"The premise ...\", \"To determine ...\") instead of a letter." % (
              ", ".join("%s %d" % (t, S["parse_failures"][t][PHI4]["parse_failures"]) for t in TASKS)), "",
          "## Dev accuracy used for ranking", "", "| Build | mnli_en | snli_en | xnli_bn | Mean |", "|---|---|---|---|---|"]
    for m, d in S["dev_accuracy"].items():
        md.append("| %s | %.3f | %.3f | %.3f | %.3f |" % (SHORT[m], d["mnli_en"], d["snli_en"], d["xnli_bn"], d["mean"]))
    md += ["", "## 1. Plurality with the tie rule", "",
           "| Variant | Roster | Set | Committee | n | Acc | 95% CI | Ties | No votes | Null acc | Obs minus null | Mean phi | n_eff |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for key, e in S["configs"].items():
        for s in SETS:
            x = e["sets"][s]
            for c in ("primary", "sensitivity"):
                y = x[c]
                md.append("| %s | %s | %s | %s (%d) | %d | %.3f | %s | %d | %d | %.3f | %+.3f | %.3f | %.2f |" % (
                    e["variant"], e["roster"], s, c, len(y["members"]), x["n_items"], y["tie_rule_acc"], ci(y["ci95"]), y["ties"],
                    y["no_votes"], y["null_acc"], y["diff"], y["mean_phi"], y["n_eff"]))
    md += ["", "Primary members by roster and set (floor: Wilson lower bound above 0.334):", ""]
    for key, e in S["configs"].items():
        if e["variant"] != "pf_as_error":
            continue
        md.append("- %s: %s" % (e["roster"], "; ".join("%s: %s" % (s, names(e["sets"][s]["primary_members"])) for s in SETS)))
    md += ["", "## 2 and 3. Committee size curves with the independence null (pf_as_error, primary members, odd k)", ""]
    for s in SETS:
        md += ["### %s" % s, "",
               "| Roster | k | Random mean (2.5 to 97.5 pct) | Random obs minus null | Best-first acc | Obs minus null | n_eff | Family-first acc | Obs minus null | n_eff |",
               "|---|---|---|---|---|---|---|---|---|---|"]
        for key, e in S["configs"].items():
            if e["variant"] != "pf_as_error":
                continue
            for row in e["sets"][s]["primary"]["curves"]["rows"]:
                if row["k"] % 2 == 0:
                    continue
                r, b, f = row["random"], row["best_first"], row["family_first"]
                md.append("| %s | %d | %.3f (%.3f to %.3f) | %+.3f | %.3f | %+.3f | %.2f | %.3f | %+.3f | %.2f |" % (
                    e["roster"], row["k"], r["mean_acc"], r["p2_5"], r["p97_5"], r["mean_diff"], b["acc"], b["diff"], b["n_eff"],
                    f["acc"], f["diff"], f["n_eff"]))
        md.append("")
    md += ["Orders (pf_as_error):", ""]
    for key, e in S["configs"].items():
        if e["variant"] != "pf_as_error":
            continue
        for s in SETS:
            cur = e["sets"][s]["primary"]["curves"]
            md.append("- %s, %s: best-first %s; family-first %s" % (e["roster"], s, names(cur["best_first_order"]), names(cur["family_first_order"])))
    md += ["", "## 4. Same-family pairs and H3", "", "| Variant | Roster | Set | Pair | phi | Label agreement |", "|---|---|---|---|---|---|"]
    for key, e in S["configs"].items():
        for s in SETS:
            for p in e["sets"][s]["pairs"]:
                md.append("| %s | %s | %s | %s | %.3f | %.3f |" % (e["variant"], e["roster"], s, p["pair"], p["phi"], p["label_agreement"]))
    md += ["", "Same-family against cross-family mean phi. Phi4 is the only phi4 family member, so adding it adds cross-family pairs only. Bootstrap CI over items.", "",
           "| Variant | Roster | Set | Excluded | Same pairs | Cross pairs | Same | Cross | Same minus cross (95% CI) |", "|---|---|---|---|---|---|---|---|---|"]
    for key, e in S["configs"].items():
        for s in SETS:
            for h in (e["sets"][s]["h3"], e["sets"][s]["h3_no_llama"]):
                md.append("| %s | %s | %s | %s | %d | %d | %.3f | %.3f | %+.3f (%s) |" % (
                    e["variant"], e["roster"], s, ", ".join(h["excluded_families"]) or "none", h["same_family_pairs"], h["cross_family_pairs"],
                    h["mean_phi_same"], h["mean_phi_cross"], h["diff_same_minus_cross"], ci(h["diff_ci95_bootstrap"])))
    md += ["", "## 4b. Committee against best single member, exact McNemar (primary members)", "",
           "Best single member: top primary member by dev accuracy on the set. b: only the committee right; c: only the single member right. Two-sided, no multiplicity correction.", "",
           "| Variant | Roster | Set | Committee | k | Committee acc | Single | Single acc | b | c | p |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for key, e in S["configs"].items():
        for s in SETS:
            for x in e["sets"][s]["mcnemar_vs_best_single"]:
                md.append("| %s | %s | %s | %s | %d | %.3f | %s | %.3f | %d | %d | %.2g |" % (
                    e["variant"], e["roster"], s, x["committee"], x["k"], x["committee_acc"], SHORT[x["single"]], x["single_acc"],
                    x["committee_only_right"], x["single_only_right"], x["p_exact"]))
    md += ["", "## 5. Parse failures on the screen runs", "", "| Build | Task | Parse failures | Acc, failures as errors |", "|---|---|---|---|"]
    for t in TASKS:
        for m in R10:
            x = S["parse_failures"][t][m]
            if x["parse_failures"]:
                md.append("| %s | %s | %d | %.3f |" % (SHORT[m], t, x["parse_failures"], x["acc_pf_as_error"]))
    md += ["", "## a. Accuracy-matched committees (pf_as_error)", "",
           "Builds whose pooled English screen accuracy (mnli_en and snli_en) is within %.2f of the best build. All subsets of 2 or more of those builds. McNemar against the subset member with the highest dev accuracy on the set. A two-member committee reproduces that member exactly under the tie rule (any disagreement is a tie), so its b and c are 0 by construction. The matched set is chosen on screen accuracy of the same items, so these committees are selected in-sample." % MATCH_WINDOW, ""]
    for key, mt in S["accuracy_matched"].items():
        roster = key.split("|")[1]
        md += ["### Roster %s" % roster, "",
               "Best English accuracy %.3f. Matched builds: %s." % (mt["best_english_acc"], ", ".join("%s (%.3f)" % (SHORT[m], mt["english_acc"][m]) for m in mt["builds"])), ""]
        if len(mt["builds"]) < 2:
            md += ["Fewer than two matched builds, no committee.", ""]
            continue
        md += ["| Set | Members | Acc | Mean phi | n_eff | Single | Single acc | b | c | p |", "|---|---|---|---|---|---|---|---|---|---|"]
        for s in SETS:
            for x in mt["subsets"][s]:
                md.append("| %s | %s | %.3f | %s | %s | %s | %.3f | %d | %d | %.2g |" % (
                    s, names(x["members"]), x["acc"], f3(x["mean_phi"]), f3(x["n_eff"]), SHORT[x["single"]], x["single_acc"],
                    x["committee_only_right"], x["single_only_right"], x["p_exact"]))
        md.append("")
    md += ["## b. Qwen 14B Q4 against every other build (screen, phi4 parse failures abstain)", "",
           "Error phi on correctness indicators (parse failure is an error). Label agreement: both parsed and equal, over all items.", "",
           "| Other build | " + " | ".join("%s phi | %s agreement" % (t, t) for t in TASKS) + " |", "|---|" + "---|---|" * len(TASKS)]
    for j, x in enumerate(S["qwen14_pairs"]["mnli_en"]):
        cells = []
        for t in TASKS:
            y = S["qwen14_pairs"][t][j]
            cells += [f3(y["phi"]), f3(y["label_agreement"])]
        md.append("| %s | %s |" % (SHORT[x["other"]], " | ".join(cells)))
    md += ["", "## c. G4 supplement: plurality accuracy and n_eff", "",
           "Replica committee: reference, Ollama, flash attention off, ubatch 512, 4-parallel. Infra swap and model swap replace the most correlated replica as in G4. Tie rule: members ordered by dev accuracy on the task, replicas of one build in committee order.", "",
           "| Build | Task | Single ref acc | Replica acc | Replica n_eff | Infra swap | Infra acc | Infra n_eff | Model swap mean acc | Model swap mean n_eff | Per build (acc, n_eff) |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    for m, cells in S["g4_supplement"].items():
        for t, x in cells.items():
            md.append("| %s | %s | %.3f | %.3f | %.3f | %s | %s | %s | %s | %s | %s |" % (
                SHORT[m], t, x["single_ref_acc"], x["replica"]["acc"], x["replica"]["n_eff"], x["infra_replacement"],
                f3(x["infra_swap"]["acc"]) if x["infra_swap"] else "n/a", f3(x["infra_swap"]["n_eff"]) if x["infra_swap"] else "n/a",
                f3(x["model_swap_mean_acc"]), f3(x["model_swap_mean_n_eff"]),
                "; ".join("%s %.3f, %.2f" % (SHORT[y["build"]], y["acc"], y["n_eff"]) for y in x["model_swaps"])))
    md += ["", "## d. Borderline share against mean flip rate", "",
           "Borderline share: reference (Block A) items with top-letter probability below 0.7 (normalized over A, B, C in the top 10), items with no letter in the top 10 left out. Mean flip rate: mean over the G1 variants available for the build (core builds: Ollama, flash attention off, ubatch 512, 4-parallel, plus CPU for Qwen 7B Q4; other builds: Ollama only). Spearman across builds, average ranks for ties.", ""]
    for t in TASKS:
        x = S["borderline_vs_flip_rate"][t]
        md += ["### %s: Spearman %s over %d builds" % (t, f3(x["spearman"]), x["n_builds"]), "",
               "| Build | Borderline share | Items without letter | G1 variants | Mean flip rate |", "|---|---|---|---|---|"]
        for r in x["builds"]:
            md.append("| %s | %.3f | %d | %s | %.4f |" % (SHORT[r["build"]], r["borderline_share"], r["items_without_letter"], ", ".join(r["g1_variants"]), r["mean_flip_rate"]))
        md.append("")
    md += ["## e. Enrichment of borderline items among flips", "",
           "Pooled over every (build, G1 variant) pair. Denominator: all items of those pairs, so each build counts once per variant.", "",
           "| Task | Flips with letter | Share of flips below 0.7 | Item pairs with letter | Share of items below 0.7 | Enrichment |", "|---|---|---|---|---|---|"]
    for t in TASKS:
        x = S["enrichment"][t]
        md.append("| %s | %d | %s | %d | %s | %s |" % (t, x["flips_with_letter"], f3(x["share_flips_below_0_7"]), x["item_pairs_with_letter"],
                                                    f3(x["share_items_below_0_7"]), f3(x["enrichment"])))
    md += ["", "## f. Exploratory: soft voting from reference logprobs", "",
           "Exploratory, not pre-registered. Block A reference runs. Each member contributes its normalized A, B, C probability from the top-10 logprobs of the first token; members with a parse failure abstain (phi4_error: one-hot on the substituted wrong label). Winner: largest summed probability, ties by letter order. Weighted: weight is the dev accuracy on the set. Hard plurality is recomputed on the same Block A votes for comparison.", "",
           "| Roster | Set | Committee | k | Hard plurality | Soft unweighted | Soft dev-weighted |", "|---|---|---|---|---|---|---|"]
    for key, sets in S["soft_voting_exploratory"].items():
        for s, x in sets.items():
            for r in x["rows"]:
                md.append("| %s | %s | %s | %d | %.3f | %.3f | %.3f |" % (key.split("|")[1], s, r["committee"], len(r["members"]),
                                                                       r["hard_plurality_block_a"], r["soft_unweighted"], r["soft_dev_weighted"]))
    md.append("")
    return "\n".join(md)


if __name__ == "__main__":
    main()
