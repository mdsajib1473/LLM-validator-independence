import itertools
import json
import os

import confirm_analysis as ca
import grid_analysis as ga
import r4_bangla as rb
import sizing_study as ss

OUT = os.path.join(ga.ROOT, "config", "r4_bangla_fit.json")


def key(mv):
    return "%s:%s" % mv


def main():
    orig_runs = {m: {v: ga.load_run(m, v) for v in ss.RUN_VARIANTS} for m in rb.ALL_BUILDS}
    O = ca.build_data(orig_runs, "qwen2.5-14b-q4")
    ids = O["ids"][rb.BN]
    errs = {mv: [0 if orig_runs[mv[0]][mv[1]]["rows"][i]["correct"] else 1 for i in ids] for mv in O["all_runs"]}
    fit = rb.Fit(errs)
    pairs = {}
    for a, b in itertools.combinations(sorted(O["all_runs"]), 2):
        pairs["%s|%s" % (key(a), key(b))] = {"phi": fit.pphi(a, b), "tetrachoric": fit.rho(a, b)}
    wrong = {m: rb.wrong_from(O["gold"][rb.BN], rb.labs_of(O, (m, "ref"), rb.BN)) for m in rb.ALL_BUILDS}
    O_err, moved, others = rb.recode_phi4(O, rb.BN)
    wrong_err = rb.wrong_from(O["gold"][rb.BN], rb.labs_of(O_err, (rb.PHI4, "ref"), rb.BN))
    out = {"source": "original xnli_bn eval items only; correlations over all original runs, wrong-label distributions from reference runs",
           "code": "harness/r4_bangla.py (Fit.pphi, Fit.rho, wrong_from, recode_phi4)", "rho_cap": rb.RHO_CAP, "items": len(ids),
           "runs": [key(mv) for mv in sorted(O["all_runs"])], "pairs": pairs,
           "wrong_label_distribution": {m: {str(g): wrong[m][g] for g in range(3)} for m in sorted(wrong)},
           "wrong_label_distribution_phi4_parse_failure_as_error": {str(g): wrong_err[g] for g in range(3)},
           "phi4_parse_failures_recoded": moved,
           "wrong_label_order": "per gold label: [first wrong label in letter order A, B, C; second wrong label; parse failure]",
           "eval_accuracy": {key(mv): O["acc"][(mv, rb.BN)] for mv in sorted(O["all_runs"])},
           "eval_gold_frequency": O["gfreq"][rb.BN]}
    with open(OUT, "w", encoding="utf8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("pairs", len(pairs), "runs", len(O["all_runs"]), "recoded", moved)


if __name__ == "__main__":
    main()
