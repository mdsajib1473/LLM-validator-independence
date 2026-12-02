# Exploratory notes

Status: exploratory. Nothing in this file or in results/sizing/exploratory_report.md is pre-registered. The locked files config/preregistration.md and config/preregistration_sizing.md are unchanged.

## Why the safe-quorum bar was not met

The safe-quorum statement in config/preregistration_sizing.md asks for P(wrong accept) at most 0.05 with P(no quorum) at most 0.25. No composition type, f or task met it up to n = 9 (results/sizing/sizing_report.md).

Single-build error already exceeds 0.05 by a wide margin. On the screen runs the lowest single-build error is 0.167 on MNLI, 0.163 on SNLI and 0.386 on Bangla (all qwen2.5-14b-q4), and the highest is 0.444, 0.556 and 0.647. Replicas of one build almost always agree with each other, so their wrong-accept rate stays near the build's own error rate. Committees of different builds did lower the wrong-accept rate, to about 0.13 to 0.20 on English at P(no quorum) at most 0.25, but not to 0.05.

## Analyses designed after seeing the results

The analyses below were designed after seeing the sizing results and the failure of the safe-quorum bar. They are labelled exploratory everywhere.

1. Risk-coverage of quorum: coverage, selective accuracy and wrong accept per composition type, n in 3, 5, 7, 9, every q from the smallest majority to n, f in 0 and 1, with item bootstrap CIs. Composition types compared at matched coverage 0.5, 0.7 and 0.9, against a baseline of the best single build accepting only items above a top-letter probability threshold.
2. Whether agreement is informative: accuracy when all members agree against when they do not, and the share of items with full agreement, for n = 3 and 5.
3. R4, an exploratory sizing rule: each member's own accuracy, the full pairwise error correlation matrix through a Gaussian copula, and measured per-build wrong-label distributions. Correlations and wrong-label distributions are fitted on MNLI only; SNLI and Bangla are predicted. Compared with R1, R2 and R3 on the pre-registered grid and metric. R4 was designed after the results.
4. Coverage and selective accuracy at n = 5 with q = 4 and q = 5 per composition type.

All Bangla results are given with and without phi4-14b-q4.
