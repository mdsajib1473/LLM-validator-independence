import itertools
import json
import math
import os
import random
from collections import Counter

from models import MODELS
from screen_analysis import FLOOR, ORDER, OUT, ROOT, SHORT, TASKS, load, phi, wilson

DEV_RUNS = os.path.join(ROOT, "results", "dev_runs")
DEV_SUFFIX = "__llamacpp__gpu__c1x8192__r0__cache-prefix__v4__nli-itemfirst-v1-p2"
CODE = {"entailment": 0, "neutral": 1, "contradiction": 2}
NULL_DRAWS = 10000
MAX_SUBSETS = 200
BOOT = 1000
SETS = TASKS + ["english_pooled"]
VARIANTS = ["pf_as_error", "pf_excluded"]
PAIRS = [("qwen2.5-7b-q4", "qwen2.5-7b-q8", "Qwen 7B Q4 vs Q8"),
         ("llama3.1-8b-q4", "llama3.1-8b-q8", "Llama 8B Q4 vs Q8"),
         ("mistral-7b-q4", "mistral-7b-q8", "Mistral 7B Q4 vs Q8"),
         ("gemma4-e4b-q4", "gemma4-e4b-q8", "Gemma E4B Q4 vs Q8 (different builds)"),
         ("qwen2.5-7b-q4", "qwen2.5-14b-q4", "Qwen 7B Q4 vs 14B Q4"),
         ("qwen2.5-7b-q8", "qwen2.5-14b-q4", "Qwen 7B Q8 vs 14B Q4")]


def family(m):
    return MODELS[m]["family"]


def load_dev():
    dev = {}
    for m in ORDER:
        p = os.path.join(DEV_RUNS, m + DEV_SUFFIX + ".jsonl")
        rows = [json.loads(l) for l in open(p, encoding="utf8")]
        dev[m] = {}
        for t in TASKS:
            rs = [r for r in rows if r["task"] == t]
            dev[m][t] = {"n": len(rs), "acc": sum(1 for r in rs if r["correct"]) / len(rs),
                         "parse_failures": sum(1 for r in rs if r["parse_failure"])}
        dev[m]["mean"] = sum(dev[m][t]["acc"] for t in TASKS) / len(TASKS)
        dev[m]["english_pooled"] = {"acc": (dev[m]["mnli_en"]["acc"] + dev[m]["snli_en"]["acc"]) / 2}
    return dev


def ranked(members, dev, s):
    return sorted(members, key=lambda m: (-dev[m][s]["acc"], -dev[m]["mean"], ORDER.index(m)))


def family_first(members, dev, s):
    order = ranked(members, dev, s)
    firsts, seen = [], set()
    for m in order:
        if family(m) not in seen:
            seen.add(family(m))
            firsts.append(m)
    return firsts + [m for m in order if m not in firsts]


def plurality(cols, gold, per_item=None):
    ok = ties = none = 0
    for row, g in zip(zip(*cols), gold):
        c = [0, 0, 0]
        for v in row:
            if v >= 0:
                c[v] += 1
        mx = max(c)
        if mx == 0:
            none += 1
            if per_item is not None:
                per_item.append(0)
            continue
        if c.count(mx) > 1:
            ties += 1
            for v in row:
                if v >= 0 and c[v] == mx:
                    w = v
                    break
        else:
            w = c.index(mx)
        ok += w == g
        if per_item is not None:
            per_item.append(1 if w == g else 0)
    return ok, ties, none


def mcnemar_exact(b, c):
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    p = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * p)


def committee_correct(members, dev, s, votes, gold):
    out = []
    plurality([votes[m] for m in ranked(members, dev, s)], gold, out)
    return out


def phi_counts(n, sa, sb, sab):
    d = sa * (n - sa) * sb * (n - sb)
    return None if d == 0 else (n * sab - sa * sb) / math.sqrt(d)


def mean_phi(members, P):
    vals = [P[a][b] for a, b in itertools.combinations(members, 2) if P[a][b] is not None]
    return sum(vals) / len(vals) if vals else None


def n_eff(members, P):
    if len(members) == 1:
        return 1.0
    r = mean_phi(members, P)
    return None if r is None else len(members) / (1 + (len(members) - 1) * r)


def quantile(xs, q):
    xs = sorted(xs)
    pos = q * (len(xs) - 1)
    lo = int(math.floor(pos))
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (pos - lo)


def r4(x):
    return None if x is None else round(x, 4)


def build_sets(data):
    common = sorted(set.intersection(*[set(data[m]["rows"]) for m in ORDER]))
    dropped = {i for i in common if any(data[m]["rows"][i]["parse_failure"] for m in ORDER)}
    out = {}
    for v in VARIANTS:
        out[v] = {}
        for t in TASKS:
            ids = [i for i in common if data[ORDER[0]]["rows"][i]["task"] == t and (v == "pf_as_error" or i not in dropped)]
            out[v][t] = ids
        out[v]["english_pooled"] = out[v]["mnli_en"] + out[v]["snli_en"]
    return out, dropped


def task_data(data, ids):
    gold = [CODE[data[ORDER[0]]["rows"][i]["gold"]] for i in ids]
    votes, err, acc = {}, {}, {}
    for m in ORDER:
        rs = [data[m]["rows"][i] for i in ids]
        votes[m] = [CODE[r["parsed_label"]] if r["parsed_label"] else -1 for r in rs]
        err[m] = [0 if r["correct"] else 1 for r in rs]
        acc[m] = 1 - sum(err[m]) / len(ids)
    P = {a: {b: (1.0 if a == b else phi(err[a], err[b])) for b in ORDER} for a in ORDER}
    return gold, votes, err, acc, P


def null_draws(acc, seed):
    rng = random.Random(seed)
    out = {}
    for m in ORDER:
        p = acc[m]
        out[m] = [0 if rng.random() < p else (1 if rng.random() < 0.5 else 2) for _ in range(NULL_DRAWS)]
    return out


class Committee:
    def __init__(self, dev, s, gold, votes, nulls, P):
        self.dev, self.s, self.gold, self.votes, self.nulls, self.P = dev, s, gold, votes, nulls, P
        self.cache = {}
        self.null_gold = [0] * NULL_DRAWS

    def eval(self, members):
        key = frozenset(members)
        if key not in self.cache:
            order = ranked(members, self.dev, self.s)
            ok, ties, none = plurality([self.votes[m] for m in order], self.gold)
            nok, nties, _ = plurality([self.nulls[m] for m in order], self.null_gold)
            n = len(self.gold)
            lo, hi = wilson(ok, n)
            self.cache[key] = {"acc": ok / n, "ci95": [lo, hi], "ties": ties, "no_votes": none,
                               "null_acc": nok / NULL_DRAWS, "null_ties": nties,
                               "diff": ok / n - nok / NULL_DRAWS, "mean_phi": mean_phi(members, self.P) if len(members) > 1 else None,
                               "n_eff": n_eff(members, self.P)}
        return self.cache[key]


def curves(C, members, dev, s, seed):
    rng = random.Random(seed)
    best = ranked(members, dev, s)
    fam = family_first(members, dev, s)
    out = []
    for k in range(1, len(members) + 1):
        total = math.comb(len(members), k)
        if total <= MAX_SUBSETS:
            subs = [list(c) for c in itertools.combinations(members, k)]
        else:
            seen = set()
            subs = []
            while len(subs) < MAX_SUBSETS:
                c = frozenset(rng.sample(members, k))
                if c not in seen:
                    seen.add(c)
                    subs.append(sorted(c))
        res = [C.eval(c) for c in subs]
        accs = [r["acc"] for r in res]
        neffs = [r["n_eff"] for r in res if r["n_eff"] is not None]
        rand = {"subsets": len(subs), "of_possible": total, "mean_acc": r4(sum(accs) / len(accs)),
                "p2_5": r4(quantile(accs, 0.025)), "p97_5": r4(quantile(accs, 0.975)),
                "min": r4(min(accs)), "max": r4(max(accs)),
                "mean_null_acc": r4(sum(r["null_acc"] for r in res) / len(res)),
                "mean_diff": r4(sum(r["diff"] for r in res) / len(res)),
                "mean_ties": round(sum(r["ties"] for r in res) / len(res), 1),
                "mean_n_eff": r4(sum(neffs) / len(neffs)) if neffs else None}
        row = {"k": k, "random": rand}
        for name, order in (("best_first", best), ("family_first", fam)):
            r = C.eval(order[:k])
            row[name] = {"members": order[:k], "acc": r4(r["acc"]), "ci95": [r4(x) for x in r["ci95"]], "ties": r["ties"],
                         "null_acc": r4(r["null_acc"]), "diff": r4(r["diff"]), "mean_phi": r4(r["mean_phi"]), "n_eff": r4(r["n_eff"])}
        out.append(row)
    return {"best_first_order": best, "family_first_order": fam, "rows": out}


def boot_h3(err, ids_n, seed, exclude=()):
    models = [m for m in ORDER if family(m) not in exclude]
    same = [(a, b) for a, b in itertools.combinations(models, 2) if family(a) == family(b)]
    same_ng = [p for p in same if family(p[0]) != "gemma4"]
    cross = [(a, b) for a, b in itertools.combinations(models, 2) if family(a) != family(b)]
    idx = {m: j for j, m in enumerate(models)}
    pats = [sum(err[m][i] << idx[m] for m in models) for i in range(ids_n)]

    def stats(counter, n):
        s = [0] * len(models)
        joint = {}
        for p, c in counter.items():
            for j in range(len(models)):
                if p >> j & 1:
                    s[j] += c
        for a, b in same + cross:
            ja, jb = idx[a], idx[b]
            mask = (1 << ja) | (1 << jb)
            joint[(a, b)] = sum(c for p, c in counter.items() if p & mask == mask)
        ph = {pr: phi_counts(n, s[idx[pr[0]]], s[idx[pr[1]]], joint[pr]) for pr in same + cross}

        def mean(lst):
            v = [ph[p] for p in lst if ph[p] is not None]
            return sum(v) / len(v)
        return mean(same), mean(same_ng), mean(cross)

    base = stats(Counter(pats), ids_n)
    rng = random.Random(seed)
    d_all, d_ng = [], []
    for _ in range(BOOT):
        sample = Counter(rng.choices(pats, k=ids_n))
        sm, sng, cr = stats(sample, ids_n)
        d_all.append(sm - cr)
        d_ng.append(sng - cr)
    return {"excluded_families": list(exclude), "same_family_pairs": len(same), "cross_family_pairs": len(cross),
            "mean_phi_same": r4(base[0]), "mean_phi_same_no_gemma": r4(base[1]), "mean_phi_cross": r4(base[2]),
            "diff_same_minus_cross": r4(base[0] - base[2]),
            "diff_ci95_bootstrap": [r4(quantile(d_all, 0.025)), r4(quantile(d_all, 0.975))],
            "diff_no_gemma": r4(base[1] - base[2]),
            "diff_no_gemma_ci95_bootstrap": [r4(quantile(d_ng, 0.025)), r4(quantile(d_ng, 0.975))],
            "bootstrap": "%d item resamples, seed %s" % (BOOT, seed)}


def fmt_ci(ci):
    return "%.3f to %.3f" % (ci[0], ci[1])


def main():
    data = load()
    dev = load_dev()
    sets, dropped = build_sets(data)
    floor = {}
    for t in TASKS:
        ids = sets["pf_as_error"][t]
        floor[t] = [m for m in ORDER if wilson(sum(1 for i in ids if data[m]["rows"][i]["correct"]), len(ids))[0] > FLOOR]
    floor["english_pooled"] = [m for m in ORDER if m in floor["mnli_en"] and m in floor["snli_en"]]
    summary = {"dev_accuracy": {m: {**{t: r4(dev[m][t]["acc"]) for t in TASKS}, "mean": r4(dev[m]["mean"])} for m in ORDER},
               "primary_members": floor, "dropped_items_pf_excluded": {t: sum(1 for i in dropped if i.startswith(t)) for t in TASKS},
               "variants": {}}
    for v in VARIANTS:
        sv = summary["variants"][v] = {}
        for s in SETS:
            ids = sets[v][s]
            gold, votes, err, acc, P = task_data(data, ids)
            nulls = null_draws(acc, "%s|%s|null|2027" % (v, s))
            C = Committee(dev, s, gold, votes, nulls, P)
            ent = sv[s] = {"n_items": len(ids), "acc": {m: r4(acc[m]) for m in ORDER}}
            for cname, members in (("primary", floor[s]), ("sensitivity", ORDER)):
                r = C.eval(members)
                ent[cname] = {"members": members, "tie_rule_acc": r4(r["acc"]), "ci95": [r4(x) for x in r["ci95"]],
                              "ties": r["ties"], "no_votes": r["no_votes"], "null_acc": r4(r["null_acc"]),
                              "diff": r4(r["diff"]), "mean_phi": r4(r["mean_phi"]), "n_eff": r4(r["n_eff"]),
                              "curves": curves(C, members, dev, s, "%s|%s|%s|subsets|2027" % (v, s, cname))}
            ent["pairs"] = []
            for a, b, name in PAIRS:
                agree = sum(1 for x, y in zip(votes[a], votes[b]) if x >= 0 and x == y) / len(ids)
                ent["pairs"].append({"pair": name, "a": a, "b": b, "phi": r4(P[a][b]), "label_agreement": r4(agree)})
            ent["h3"] = boot_h3(err, len(ids), "%s|%s|boot|2027" % (v, s))
            ent["h3_no_llama"] = boot_h3(err, len(ids), "%s|%s|boot|2027" % (v, s), exclude=("llama3.1",))
            single = ranked(floor[s], dev, s)[0]
            sc = [1 - e for e in err[single]]
            tests = []
            for cname, order in (("best_first", ent["primary"]["curves"]["best_first_order"]),
                                 ("family_first", ent["primary"]["curves"]["family_first_order"])):
                for k in sorted({3, 5, len(order)}):
                    cc = committee_correct(order[:k], dev, s, votes, gold)
                    b = sum(1 for x, y in zip(cc, sc) if x and not y)
                    c = sum(1 for x, y in zip(cc, sc) if y and not x)
                    tests.append({"committee": cname, "k": k, "members": order[:k], "committee_acc": r4(sum(cc) / len(cc)),
                                  "single": single, "single_acc": r4(sum(sc) / len(sc)), "committee_only_right": b,
                                  "single_only_right": c, "p_exact": mcnemar_exact(b, c)})
            ent["mcnemar_vs_best_single"] = tests
            pf = {}
            for m in ORDER:
                rs = [data[m]["rows"][i] for i in ids]
                k = sum(1 for r in rs if r["correct"])
                f = sum(1 for r in rs if r["parse_failure"])
                pf[m] = {"parse_failures": f, "acc_pf_as_error": r4(k / len(rs)),
                         "acc_own_pf_excluded": r4(k / (len(rs) - f)) if len(rs) > f else None}
            ent["parse_failures"] = pf
            print("done", v, s)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "screen_summary_v2.json"), "w", encoding="utf8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)
    md = report(summary)
    with open(os.path.join(OUT, "screen_report_v2.md"), "w", encoding="utf8", newline="\n") as f:
        f.write(md)
    print(md)


def curve_table(cur, parity):
    lines = ["| k | Random mean (2.5 to 97.5 pct) | Random null | Random obs minus null | Random n_eff | Best-first acc (95% CI) | Null | Obs minus null | n_eff | Family-first acc (95% CI) | Null | Obs minus null | n_eff |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for row in cur["rows"]:
        if row["k"] % 2 != parity:
            continue
        r, b, f = row["random"], row["best_first"], row["family_first"]
        lines.append("| %d | %.3f (%.3f to %.3f) | %.3f | %+.3f | %.2f | %.3f (%s) | %.3f | %+.3f | %.2f | %.3f (%s) | %.3f | %+.3f | %.2f |" % (
            row["k"], r["mean_acc"], r["p2_5"], r["p97_5"], r["mean_null_acc"], r["mean_diff"], r["mean_n_eff"],
            b["acc"], fmt_ci(b["ci95"]), b["null_acc"], b["diff"], b["n_eff"],
            f["acc"], fmt_ci(f["ci95"]), f["null_acc"], f["diff"], f["n_eff"]))
    return lines


def report(S):
    md = ["# Accuracy screen, analysis v2", "",
          "Source: the screen runs (llama.cpp b12835, RTX 3060, c1x8192, cache prefix, settings v4, letters-p2). No new eval runs. Rules: config/prompt_selection.json, committee_rule.tie_rule and committee_size_curves.",
          "Tie rule: among tied labels, the label of the highest dev-accuracy member voting for a tied label. Parse failures abstain.",
          "Variant pf_as_error keeps all items, a parse failure is an error for the model. Variant pf_excluded drops every item on which any of the 9 models failed to parse (%s)." % (
              ", ".join("%s %d" % (t, n) for t, n in S["dropped_items_pf_excluded"].items())),
          "Primary membership is the floor result from the screen and is the same in both variants. GmA-Q4 and GmB-Q8 are different Gemma builds.", "",
          "## Dev accuracy used for ranking (150 items per task, letters-p2)", "",
          "| Model | mnli_en | snli_en | xnli_bn | Mean |", "|---|---|---|---|---|"]
    for m, d in S["dev_accuracy"].items():
        md.append("| %s | %.3f | %.3f | %.3f | %.3f |" % (m, d["mnli_en"], d["snli_en"], d["xnli_bn"], d["mean"]))
    md += ["", "English pooled uses the mean of mnli_en and snli_en dev accuracy.", "",
           "## 1. Plurality with the tie rule", "",
           "| Variant | Set | Committee | n | Acc | 95% CI | Ties | No votes | Null acc | Obs minus null | Mean phi | n_eff |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for v in VARIANTS:
        for s in SETS:
            e = S["variants"][v][s]
            for c in ("primary", "sensitivity"):
                x = e[c]
                md.append("| %s | %s | %s (%d) | %d | %.3f | %s | %d | %d | %.3f | %+.3f | %.3f | %.2f |" % (
                    v, s, c, len(x["members"]), e["n_items"], x["tie_rule_acc"], fmt_ci(x["ci95"]), x["ties"], x["no_votes"],
                    x["null_acc"], x["diff"], x["mean_phi"], x["n_eff"]))
    md += ["", "## 2 and 3. Committee size curves with the independence null (pf_as_error)", "",
           "Random: every subset of size k (at most 126 exist, so no sampling was needed). Its range is the 2.5 to 97.5 percentile of subset accuracy, not a sampling CI. Null: 10,000 independent draws per committee, same tie rule. n_eff: Kish from mean phi of the committee.", ""]
    for s in SETS:
        e = S["variants"]["pf_as_error"][s]
        groups = [("primary", e["primary"])]
        if e["sensitivity"]["members"] != e["primary"]["members"]:
            groups.append(("sensitivity", e["sensitivity"]))
        for cname, x in groups:
            cur = x["curves"]
            md += ["### %s, %s (%d members)" % (s, cname, len(x["members"])), "",
                   "Best-first order: %s." % ", ".join(SHORT[m] for m in cur["best_first_order"]),
                   "Family-first order: %s." % ", ".join(SHORT[m] for m in cur["family_first_order"]), "",
                   "Odd k (headline):", ""] + curve_table(cur, 1) + ["", "Even k:", ""] + curve_table(cur, 0) + [""]
    md += ["## 4. Same-family pairs and H3", "",
           "| Variant | Set | Pair | phi | Label agreement |", "|---|---|---|---|---|"]
    for v in VARIANTS:
        for s in SETS:
            for p in S["variants"][v][s]["pairs"]:
                md.append("| %s | %s | %s | %.3f | %.3f |" % (v, s, p["pair"], p["phi"], p["label_agreement"]))
    md += ["", "Mean phi of all 6 same-family pairs (Qwen 3 pairs, Llama, Gemma, Mistral) against the 30 cross-family pairs, all 9 models. Bootstrap CI over items.", "",
           "| Variant | Set | Same | Same without Gemma | Cross | Same minus cross (95% CI) | Without Gemma minus cross (95% CI) |",
           "|---|---|---|---|---|---|---|"]
    for v in VARIANTS:
        for s in SETS:
            h = S["variants"][v][s]["h3"]
            md.append("| %s | %s | %.3f | %.3f | %.3f | %+.3f (%s) | %+.3f (%s) |" % (
                v, s, h["mean_phi_same"], h["mean_phi_same_no_gemma"], h["mean_phi_cross"],
                h["diff_same_minus_cross"], fmt_ci(h["diff_ci95_bootstrap"]), h["diff_no_gemma"], fmt_ci(h["diff_no_gemma_ci95_bootstrap"])))
    md += ["", "Same comparison without the Llama family (7 models: same-family pairs are the 3 Qwen pairs, Gemma and Mistral).", "",
           "| Variant | Set | Same pairs | Cross pairs | Same | Same without Gemma | Cross | Same minus cross (95% CI) | Without Gemma minus cross (95% CI) |",
           "|---|---|---|---|---|---|---|---|---|"]
    for v in VARIANTS:
        for s in SETS:
            h = S["variants"][v][s]["h3_no_llama"]
            md.append("| %s | %s | %d | %d | %.3f | %.3f | %.3f | %+.3f (%s) | %+.3f (%s) |" % (
                v, s, h["same_family_pairs"], h["cross_family_pairs"], h["mean_phi_same"], h["mean_phi_same_no_gemma"],
                h["mean_phi_cross"], h["diff_same_minus_cross"], fmt_ci(h["diff_ci95_bootstrap"]), h["diff_no_gemma"],
                fmt_ci(h["diff_no_gemma_ci95_bootstrap"])))
    md += ["", "## 4b. Committee against best single member, exact McNemar (primary members)", "",
           "Best single member is the top member by dev accuracy on the set. b: items only the committee gets right; c: items only the single member gets right. Two-sided exact binomial test on b and c, no multiplicity correction.", "",
           "| Variant | Set | Committee | k | Committee acc | Single | Single acc | b | c | p |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for v in VARIANTS:
        for s in SETS:
            for x in S["variants"][v][s]["mcnemar_vs_best_single"]:
                md.append("| %s | %s | %s | %d | %.3f | %s | %.3f | %d | %d | %.2g |" % (
                    v, s, x["committee"], x["k"], x["committee_acc"], SHORT[x["single"]], x["single_acc"],
                    x["committee_only_right"], x["single_only_right"], x["p_exact"]))
    md += ["", "## 5. Parse failures", "",
           "| Model | Task | Parse failures | Acc, failures as errors | Acc, own failures excluded | Acc, pf_excluded item set |",
           "|---|---|---|---|---|---|"]
    for t in TASKS:
        a = S["variants"]["pf_as_error"][t]["parse_failures"]
        b = S["variants"]["pf_excluded"][t]["acc"]
        for m in ORDER:
            if a[m]["parse_failures"]:
                md.append("| %s | %s | %d | %.3f | %.3f | %.3f |" % (m, t, a[m]["parse_failures"], a[m]["acc_pf_as_error"],
                                                                 a[m]["acc_own_pf_excluded"], b[m]))
    md.append("")
    return "\n".join(md)


if __name__ == "__main__":
    main()
