# Exploratory Bangla recalibration

Status: exploratory. Not pre-registered. Date 2026-12-02.

This analysis was designed after seeing the confirmation study result: the frozen R4 (correlations and wrong-label distributions fitted on the original MNLI eval items) failed on the fresh Bangla items, with mean absolute error 0.068 (variant A) and 0.070 (variant B) with phi4, and 0.090 (variant A) and 0.092 (variant B) without phi4, against the 0.05 success threshold.

The fresh Bangla items (data/confirm/xnli_bn.jsonl) were already seen once by the frozen rule in the confirmation study. Any error reported here on those items is therefore not a clean out-of-sample test: the choice to refit on Bangla, and the components examined, were made with knowledge of that failure. A clean test of a Bangla-fitted R4 needs a further set of Bangla items not used so far.

Nothing here changes the confirmation study outcome, the locked pre-registration files, harness/exploratory_sizing.py or results/run_meta/r4_fit_mnli.json. New code is in harness/r4_bangla.py. Outputs are in results/sizing/bangla_recalibration_report.md and results/sizing/bangla_recalibration_*.csv.

Planned content:
1. R4-bn: R4 with each build's wrong-label distribution and the error-correlation matrix fitted on the original Bangla eval items only, predicting the fresh Bangla items with variant A (fresh accuracies) and variant B (original Bangla eval accuracies), same grid, composition types, metric and seed as the confirmation study, with and without phi4, per composition type, beside R1 to R4 from the confirmation report.
2. Ablation from the frozen R4: swap in Bangla-fitted (a) accuracies only, (b) correlation matrix only, (c) wrong-label distributions only, (d) all three.
3. Diagnostics: MNLI and Bangla correlation matrices (mean phi, range), per-build wrong-label distributions on both tasks, and per-build parse-failure share on Bangla.
4. phi4 parse failures treated as abstentions and as errors.
5. Sanity checks: R4-bn in-sample on the original Bangla eval items, and frozen R4 on the fresh MNLI items reproducing the confirmation report.
