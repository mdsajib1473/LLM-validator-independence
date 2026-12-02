import itertools
import json
import os

import exploratory_sizing as ex
import grid_analysis as ga

OUT = os.path.join(ga.ROOT, "results", "run_meta", "r4_fit_mnli.json")


def key(mv):
    return "%s:%s" % mv


def main():
    runs, all_runs, ids, gold, votes, acc, errs, dev, wrong, base, gfreq = ex.load()
    fit = ex.Fit(errs)
    pairs = {}
    for a, b in itertools.combinations(sorted(all_runs), 2):
        pairs["%s|%s" % (key(a), key(b))] = {"phi": fit.pphi(a, b), "tetrachoric": fit.rho(a, b)}
    out = {"source": "original eval items; correlations and wrong-label distributions from mnli_en only",
           "code": "harness/exploratory_sizing.py (Fit.pphi, Fit.rho, load)", "rho_cap": ex.RHO_CAP,
           "mnli_items": len(ids["mnli_en"]), "runs": [key(mv) for mv in sorted(all_runs)],
           "pairs": pairs,
           "wrong_label_distribution": {m: {str(g): wrong[m][g] for g in range(3)} for m in sorted(wrong)},
           "wrong_label_order": "per gold label: [first wrong label in letter order A, B, C; second wrong label; parse failure]",
           "eval_accuracy": {key(mv): {t: acc[(mv, t)] for t in ga.TASKS} for mv in sorted(all_runs)},
           "eval_gold_frequency": gfreq,
           "dev_accuracy": dev}
    with open(OUT, "w", encoding="utf8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("pairs", len(pairs), "runs", len(all_runs))


if __name__ == "__main__":
    main()
