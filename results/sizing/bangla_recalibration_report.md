# Exploratory Bangla recalibration

Exploratory. Designed after the confirmation study showed the frozen R4 failing on fresh Bangla (MAE 0.068 and 0.070 with phi4, 0.090 and 0.092 without, variants A and B). The fresh Bangla items had already been seen once by the frozen rule, so no number below is a clean out-of-sample test. Notes: config/exploratory_notes_bangla.md. Code: harness/r4_bangla.py (a copy of the R4 code; the frozen harness/exploratory_sizing.py and results/run_meta/r4_fit_mnli.json are read, not changed).

Same grid, composition types, member sets (126 cap, seed 2027), Monte Carlo seeds (confirmation study seeds), M = 2000 draws, metric (MAE of P(wrong accept) and P(no quorum) pooled over the pre-registered grid cells) and bootstrap (1000 item resamples, seed 2027, empirical side only) as the confirmation study.

R4-bn: the R4 Gaussian copula with the tetrachoric error-correlation matrix and each build's wrong-label distribution fitted on the original Bangla eval items only (1000 items, all 67 original runs for correlations, reference runs for wrong labels). Variant A uses per-build accuracies from the fresh Bangla items, variant B the original Bangla eval accuracies. Gold label frequencies follow the accuracy source.

## Sanity checks (exploratory)

| Check | Expected | Got | Match |
|---|---|---|---|
| frozen R4 variant A on fresh mnli_en vs confirmation report | 0.0132 | 0.0132 | yes |
| frozen R1 variant A on fresh mnli_en vs confirmation report | 0.1707 | 0.1707 | yes |
| frozen R2 variant A on fresh mnli_en vs confirmation report | 0.2124 | 0.2124 | yes |
| frozen R3 variant A on fresh mnli_en vs confirmation report | 0.0555 | 0.0555 | yes |
| frozen R4 variant A on fresh xnli_bn vs confirmation report | 0.0683 | 0.0683 | yes |
| frozen R1 variant A on fresh xnli_bn vs confirmation report | 0.289 | 0.289 | yes |
| frozen R2 variant A on fresh xnli_bn vs confirmation report | 0.2038 | 0.2038 | yes |
| frozen R3 variant A on fresh xnli_bn vs confirmation report | 0.1515 | 0.1515 | yes |
| frozen R4 variant A on fresh xnli_bn (no phi4) vs confirmation report | 0.0896 | 0.0896 | yes |
| frozen R1 variant A on fresh xnli_bn (no phi4) vs confirmation report | 0.312 | 0.312 | yes |
| frozen R2 variant A on fresh xnli_bn (no phi4) vs confirmation report | 0.2127 | 0.2127 | yes |
| frozen R3 variant A on fresh xnli_bn (no phi4) vs confirmation report | 0.171 | 0.171 | yes |
| frozen R4 variant B on fresh mnli_en vs confirmation report | 0.0129 | 0.0129 | yes |
| frozen R1 variant B on fresh mnli_en vs confirmation report | 0.1715 | 0.1715 | yes |
| frozen R2 variant B on fresh mnli_en vs confirmation report | 0.2125 | 0.2125 | yes |
| frozen R3 variant B on fresh mnli_en vs confirmation report | 0.0555 | 0.0555 | yes |
| frozen R4 variant B on fresh xnli_bn vs confirmation report | 0.0698 | 0.0698 | yes |
| frozen R1 variant B on fresh xnli_bn vs confirmation report | 0.2892 | 0.2892 | yes |
| frozen R2 variant B on fresh xnli_bn vs confirmation report | 0.203 | 0.203 | yes |
| frozen R3 variant B on fresh xnli_bn vs confirmation report | 0.151 | 0.151 | yes |
| frozen R4 variant B on fresh xnli_bn (no phi4) vs confirmation report | 0.0922 | 0.0922 | yes |
| frozen R1 variant B on fresh xnli_bn (no phi4) vs confirmation report | 0.3123 | 0.3123 | yes |
| frozen R2 variant B on fresh xnli_bn (no phi4) vs confirmation report | 0.2121 | 0.2121 | yes |
| frozen R3 variant B on fresh xnli_bn (no phi4) vs confirmation report | 0.1707 | 0.1707 | yes |
| frozen R1 in-sample on original xnli_bn, with_phi4, vs exploratory report | 0.3511 | 0.3511 | yes |
| frozen R2 in-sample on original xnli_bn, with_phi4, vs exploratory report | 0.1896 | 0.1896 | yes |
| frozen R3 in-sample on original xnli_bn, with_phi4, vs exploratory report | 0.164 | 0.164 | yes |
| frozen R4 in-sample on original xnli_bn, with_phi4, vs exploratory report | 0.048 | 0.048 | yes |
| R4-bn in-sample on original xnli_bn, with_phi4 (no earlier number exists; must be below frozen R4 in-sample) | 0.048 | 0.0304 | yes |
| frozen R1 in-sample on original xnli_bn, no_phi4, vs exploratory report | 0.3739 | 0.3739 | yes |
| frozen R2 in-sample on original xnli_bn, no_phi4, vs exploratory report | 0.196 | 0.196 | yes |
| frozen R3 in-sample on original xnli_bn, no_phi4, vs exploratory report | 0.1809 | 0.1809 | yes |
| frozen R4 in-sample on original xnli_bn, no_phi4, vs exploratory report | 0.0643 | 0.0643 | yes |
| R4-bn in-sample on original xnli_bn, no_phi4 (no earlier number exists; must be below frozen R4 in-sample) | 0.0643 | 0.0323 | yes |
| MNLI wrong-label distributions recomputed from the original runs vs frozen fit file (max abs diff) | 0.0 | 0.0 | yes |

## R4-bn on fresh Bangla beside R1 to R4 (exploratory)

Parse failures as abstentions (as in the confirmation study). R1 to R4 are recomputed here and agree with the confirmation report (see sanity checks).

| Roster | Model | MAE A (95% CI) | MAE B (95% CI) | Wrong accept A / B | No quorum A / B | At most 0.05 in A and B | Below R1 in A and B |
|---|---|---|---|---|---|---|---|
| with_phi4 | R1 | 0.2890 (0.2785 to 0.2999) | 0.2892 (0.2785 to 0.3001) | 0.2201 / 0.2245 | 0.3579 / 0.3539 | no | n/a |
| with_phi4 | R2 | 0.2038 (0.1979 to 0.2099) | 0.2030 (0.1974 to 0.2091) | 0.2381 / 0.2373 | 0.1696 / 0.1687 | no | yes |
| with_phi4 | R3 | 0.1515 (0.1422 to 0.1624) | 0.1510 (0.1411 to 0.1640) | 0.1346 / 0.1385 | 0.1685 / 0.1635 | no | yes |
| with_phi4 | R4 | 0.0683 (0.0602 to 0.0777) | 0.0698 (0.0616 to 0.0819) | 0.0536 / 0.0570 | 0.0829 / 0.0825 | no | yes |
| with_phi4 | R4-bn | 0.0370 (0.0285 to 0.0508) | 0.0452 (0.0335 to 0.0592) | 0.0353 / 0.0499 | 0.0388 / 0.0405 | yes | yes |
| no_phi4 | R1 | 0.3120 (0.3013 to 0.3230) | 0.3123 (0.3014 to 0.3235) | 0.2414 / 0.2467 | 0.3825 / 0.3779 | no | n/a |
| no_phi4 | R2 | 0.2127 (0.2072 to 0.2186) | 0.2121 (0.2070 to 0.2182) | 0.2458 / 0.2455 | 0.1796 / 0.1787 | no | yes |
| no_phi4 | R3 | 0.1710 (0.1616 to 0.1821) | 0.1707 (0.1605 to 0.1836) | 0.1544 / 0.1595 | 0.1876 / 0.1820 | no | yes |
| no_phi4 | R4 | 0.0896 (0.0812 to 0.0993) | 0.0922 (0.0833 to 0.1046) | 0.0740 / 0.0794 | 0.1052 / 0.1050 | no | yes |
| no_phi4 | R4-bn | 0.0374 (0.0282 to 0.0511) | 0.0462 (0.0339 to 0.0600) | 0.0372 / 0.0531 | 0.0376 / 0.0393 | yes | yes |

### Per composition type (exploratory, fresh Bangla, parse failures as abstentions)

Variant A:

| Roster | Type | Cells | R1 | R2 | R3 | R4 | R4-bn |
|---|---|---|---|---|---|---|---|
| with_phi4 | replicas | 19 | 0.3590 (0.353 to 0.366) | 0.2055 (0.192 to 0.219) | 0.1032 (0.101 to 0.109) | 0.0202 (0.011 to 0.034) | 0.0058 (0.004 to 0.020) |
| with_phi4 | same_family | 5 | 0.2291 (0.220 to 0.238) | 0.1987 (0.191 to 0.212) | 0.0802 (0.071 to 0.089) | 0.0176 (0.012 to 0.028) | 0.0141 (0.010 to 0.026) |
| with_phi4 | cross_family | 19 | 0.1972 (0.186 to 0.208) | 0.1971 (0.191 to 0.204) | 0.1207 (0.109 to 0.132) | 0.0633 (0.053 to 0.074) | 0.0360 (0.025 to 0.051) |
| with_phi4 | mixed | 51 | 0.3030 (0.288 to 0.317) | 0.2062 (0.199 to 0.213) | 0.1880 (0.174 to 0.203) | 0.0930 (0.080 to 0.107) | 0.0513 (0.038 to 0.067) |
| no_phi4 | replicas | 19 | 0.3590 (0.353 to 0.366) | 0.2055 (0.192 to 0.219) | 0.1032 (0.101 to 0.109) | 0.0199 (0.011 to 0.034) | 0.0053 (0.003 to 0.019) |
| no_phi4 | same_family | 5 | 0.2291 (0.220 to 0.238) | 0.1987 (0.191 to 0.212) | 0.0802 (0.071 to 0.089) | 0.0194 (0.012 to 0.030) | 0.0165 (0.010 to 0.029) |
| no_phi4 | cross_family | 11 | 0.1998 (0.190 to 0.211) | 0.2204 (0.213 to 0.229) | 0.1378 (0.128 to 0.149) | 0.0949 (0.085 to 0.106) | 0.0323 (0.022 to 0.046) |
| no_phi4 | mixed | 51 | 0.3268 (0.313 to 0.341) | 0.2151 (0.208 to 0.223) | 0.2123 (0.198 to 0.228) | 0.1213 (0.107 to 0.136) | 0.0525 (0.038 to 0.069) |

Variant B:

| Roster | Type | Cells | R1 | R2 | R3 | R4 | R4-bn |
|---|---|---|---|---|---|---|---|
| with_phi4 | replicas | 19 | 0.3587 (0.351 to 0.366) | 0.2022 (0.192 to 0.216) | 0.0993 (0.096 to 0.112) | 0.0120 (0.009 to 0.025) | 0.0150 (0.005 to 0.029) |
| with_phi4 | same_family | 5 | 0.2269 (0.218 to 0.235) | 0.1983 (0.191 to 0.209) | 0.0787 (0.070 to 0.089) | 0.0171 (0.012 to 0.030) | 0.0179 (0.011 to 0.031) |
| with_phi4 | cross_family | 19 | 0.1988 (0.187 to 0.210) | 0.1984 (0.191 to 0.206) | 0.1211 (0.111 to 0.134) | 0.0654 (0.055 to 0.077) | 0.0444 (0.032 to 0.059) |
| with_phi4 | mixed | 51 | 0.3031 (0.289 to 0.317) | 0.2055 (0.199 to 0.213) | 0.1885 (0.174 to 0.203) | 0.0981 (0.084 to 0.112) | 0.0595 (0.045 to 0.075) |
| no_phi4 | replicas | 19 | 0.3587 (0.351 to 0.366) | 0.2022 (0.192 to 0.216) | 0.0993 (0.096 to 0.112) | 0.0125 (0.010 to 0.025) | 0.0135 (0.004 to 0.027) |
| no_phi4 | same_family | 5 | 0.2269 (0.218 to 0.235) | 0.1983 (0.191 to 0.209) | 0.0787 (0.070 to 0.089) | 0.0220 (0.013 to 0.035) | 0.0219 (0.012 to 0.035) |
| no_phi4 | cross_family | 11 | 0.2031 (0.193 to 0.214) | 0.2232 (0.215 to 0.231) | 0.1390 (0.129 to 0.150) | 0.0991 (0.089 to 0.110) | 0.0415 (0.029 to 0.056) |
| no_phi4 | mixed | 51 | 0.3270 (0.313 to 0.341) | 0.2147 (0.208 to 0.223) | 0.2132 (0.198 to 0.229) | 0.1273 (0.113 to 0.142) | 0.0617 (0.047 to 0.078) |

## Ablation from the frozen R4 (exploratory, fresh Bangla)

Each row swaps fitted components from MNLI to the original Bangla eval items. As pre-registered, the frozen R4 already took per-build accuracies from the task being predicted (variant B: original Bangla eval accuracies; variant A: fresh accuracies), so the base row with MNLI accuracies is a reference point not used in the confirmation study, and step (a) equals frozen R4 variant B. All rows use common random numbers.

| Roster | Step | Accuracies | Correlations | Wrong labels | MAE (95% CI) | Wrong accept | No quorum | Replicas | Same family | Cross family | Mixed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| with_phi4 | base: all MNLI (MNLI accuracies, MNLI correlations, MNLI wrong labels) | MNLI original | MNLI | MNLI | 0.1219 (0.1095 to 0.1357) | 0.1856 | 0.0582 | 0.0897 | 0.1160 | 0.1168 | 0.1364 |
| with_phi4 | (a) Bangla accuracies only (= frozen R4 variant B) | Bangla original | MNLI | MNLI | 0.0698 (0.0616 to 0.0819) | 0.0570 | 0.0825 | 0.0120 | 0.0171 | 0.0654 | 0.0981 |
| with_phi4 | (b) Bangla correlation matrix only | MNLI original | Bangla | MNLI | 0.0980 (0.0865 to 0.1107) | 0.1733 | 0.0227 | 0.0876 | 0.1176 | 0.0948 | 0.1011 |
| with_phi4 | (c) Bangla wrong-label distributions only | MNLI original | MNLI | Bangla | 0.1229 (0.1105 to 0.1368) | 0.1910 | 0.0549 | 0.0898 | 0.1167 | 0.1215 | 0.1364 |
| with_phi4 | (d) all three (= R4-bn variant B) | Bangla original | Bangla | Bangla | 0.0452 (0.0335 to 0.0592) | 0.0499 | 0.0405 | 0.0150 | 0.0179 | 0.0444 | 0.0595 |
| with_phi4 | (a) and (b) | Bangla original | Bangla | MNLI | 0.0347 (0.0271 to 0.0476) | 0.0362 | 0.0332 | 0.0086 | 0.0171 | 0.0219 | 0.0509 |
| with_phi4 | (a) and (c) | Bangla original | MNLI | Bangla | 0.0793 (0.0683 to 0.0925) | 0.0684 | 0.0902 | 0.0137 | 0.0180 | 0.0872 | 0.1068 |
| with_phi4 | (b) and (c) | MNLI original | Bangla | Bangla | 0.0976 (0.0863 to 0.1104) | 0.1773 | 0.0180 | 0.0878 | 0.1182 | 0.0960 | 0.0999 |
| with_phi4 | fresh accuracies, MNLI correlations and wrong labels (= frozen R4 variant A) | Bangla fresh | MNLI | MNLI | 0.0683 (0.0602 to 0.0777) | 0.0536 | 0.0829 | 0.0202 | 0.0176 | 0.0633 | 0.0930 |
| with_phi4 | fresh accuracies, Bangla correlation matrix | Bangla fresh | Bangla | MNLI | 0.0320 (0.0255 to 0.0416) | 0.0311 | 0.0329 | 0.0169 | 0.0142 | 0.0193 | 0.0441 |
| with_phi4 | fresh accuracies, Bangla wrong-label distributions | Bangla fresh | MNLI | Bangla | 0.0735 (0.0647 to 0.0858) | 0.0573 | 0.0897 | 0.0057 | 0.0174 | 0.0829 | 0.1008 |
| with_phi4 | fresh accuracies, Bangla correlations and wrong labels (= R4-bn variant A) | Bangla fresh | Bangla | Bangla | 0.0370 (0.0285 to 0.0508) | 0.0353 | 0.0388 | 0.0058 | 0.0141 | 0.0360 | 0.0513 |
| no_phi4 | base: all MNLI (MNLI accuracies, MNLI correlations, MNLI wrong labels) | MNLI original | MNLI | MNLI | 0.1393 (0.1262 to 0.1529) | 0.1978 | 0.0808 | 0.0905 | 0.1117 | 0.1342 | 0.1613 |
| no_phi4 | (a) Bangla accuracies only (= frozen R4 variant B) | Bangla original | MNLI | MNLI | 0.0922 (0.0833 to 0.1046) | 0.0794 | 0.1050 | 0.0125 | 0.0220 | 0.0991 | 0.1273 |
| no_phi4 | (b) Bangla correlation matrix only | MNLI original | Bangla | MNLI | 0.1088 (0.0966 to 0.1223) | 0.1855 | 0.0320 | 0.0884 | 0.1129 | 0.1035 | 0.1171 |
| no_phi4 | (c) Bangla wrong-label distributions only | MNLI original | MNLI | Bangla | 0.1326 (0.1196 to 0.1464) | 0.1950 | 0.0703 | 0.0907 | 0.1121 | 0.1255 | 0.1518 |
| no_phi4 | (d) all three (= R4-bn variant B) | Bangla original | Bangla | Bangla | 0.0462 (0.0339 to 0.0600) | 0.0531 | 0.0393 | 0.0135 | 0.0219 | 0.0415 | 0.0617 |
| no_phi4 | (a) and (b) | Bangla original | Bangla | MNLI | 0.0564 (0.0470 to 0.0699) | 0.0599 | 0.0530 | 0.0091 | 0.0213 | 0.0539 | 0.0781 |
| no_phi4 | (a) and (c) | Bangla original | MNLI | Bangla | 0.0807 (0.0696 to 0.0937) | 0.0711 | 0.0903 | 0.0128 | 0.0213 | 0.0827 | 0.1114 |
| no_phi4 | (b) and (c) | MNLI original | Bangla | Bangla | 0.1023 (0.0901 to 0.1156) | 0.1815 | 0.0230 | 0.0888 | 0.1134 | 0.0965 | 0.1074 |
| no_phi4 | fresh accuracies, MNLI correlations and wrong labels (= frozen R4 variant A) | Bangla fresh | MNLI | MNLI | 0.0896 (0.0812 to 0.0993) | 0.0740 | 0.1052 | 0.0199 | 0.0194 | 0.0949 | 0.1213 |
| no_phi4 | fresh accuracies, Bangla correlation matrix | Bangla fresh | Bangla | MNLI | 0.0521 (0.0437 to 0.0627) | 0.0519 | 0.0524 | 0.0164 | 0.0166 | 0.0462 | 0.0702 |
| no_phi4 | fresh accuracies, Bangla wrong-label distributions | Bangla fresh | MNLI | Bangla | 0.0743 (0.0657 to 0.0865) | 0.0588 | 0.0898 | 0.0063 | 0.0184 | 0.0778 | 0.1044 |
| no_phi4 | fresh accuracies, Bangla correlations and wrong labels (= R4-bn variant A) | Bangla fresh | Bangla | Bangla | 0.0374 (0.0282 to 0.0511) | 0.0372 | 0.0376 | 0.0053 | 0.0165 | 0.0323 | 0.0525 |

## Diagnostics (exploratory)

### Error-correlation matrices

Pairwise phi and tetrachoric correlation of the error indicators (MNLI from the frozen fit file; Bangla from the original Bangla eval items, same code). Tetrachoric values are capped at 0.999.

| Task | Pairs | Count | Mean phi | Phi range | Mean tetrachoric | Tetrachoric range | Share at cap |
|---|---|---|---|---|---|---|---|
| mnli_en (frozen) | all runs | 2211 | 0.3678 | -0.0604 to 1.0000 | 0.5030 | -0.0974 to 0.9990 | 0.0814 |
| mnli_en (frozen) | reference runs, 10 builds | 45 | 0.3133 | -0.0312 to 0.8950 | 0.4758 | -0.0504 to 0.9892 | 0.0000 |
| mnli_en (frozen) | replica pairs (same build) | 260 | 0.9797 | 0.9193 to 1.0000 | 0.9985 | 0.9926 to 0.9990 | 0.6923 |
| mnli_en (frozen) | same family, different build (reference) | 6 | 0.6549 | 0.3880 to 0.8950 | 0.8399 | 0.5768 to 0.9892 | 0.0000 |
| mnli_en (frozen) | cross family (reference) | 39 | 0.2607 | -0.0312 to 0.5530 | 0.4198 | -0.0504 to 0.8077 | 0.0000 |
| xnli_bn (original eval) | all runs | 2211 | 0.5161 | 0.2126 to 1.0000 | 0.6912 | 0.3371 to 0.9990 | 0.0968 |
| xnli_bn (original eval) | reference runs, 10 builds | 45 | 0.4788 | 0.2370 to 0.9237 | 0.6804 | 0.3750 to 0.9934 | 0.0000 |
| xnli_bn (original eval) | replica pairs (same build) | 260 | 0.9801 | 0.8684 to 1.0000 | 0.9978 | 0.9792 to 0.9990 | 0.8231 |
| xnli_bn (original eval) | same family, different build (reference) | 6 | 0.7135 | 0.5044 to 0.9237 | 0.8731 | 0.7122 to 0.9934 | 0.0000 |
| xnli_bn (original eval) | cross family (reference) | 39 | 0.4427 | 0.2370 to 0.6564 | 0.6507 | 0.3750 to 0.8622 | 0.0000 |

Reference pairs (45): mean phi difference Bangla minus MNLI 0.1655 (mean absolute 0.1655); mean tetrachoric difference 0.2046 (mean absolute 0.2058). Per-pair values in bangla_recalibration_corr_pairs_reference.csv.

### Wrong-label distributions (reference runs)

Share of each build's errors, per gold label, that go to the first wrong label in letter order (A, B, C), the second, or a parse failure. Smoothed with 0.5 per cell as in the frozen fit.

| Build | Gold | MNLI first / second / parse failure | Bangla first / second / parse failure |
|---|---|---|---|
| qwen2.5-7b-q4 | entailment | 0.047 / 0.948 / 0.005 | 0.037 / 0.960 / 0.003 |
| qwen2.5-7b-q4 | neutral | 0.273 / 0.697 / 0.030 | 0.360 / 0.600 / 0.040 |
| qwen2.5-7b-q4 | contradiction | 0.004 / 0.993 / 0.004 | 0.021 / 0.977 / 0.002 |
| qwen2.5-7b-q8 | entailment | 0.075 / 0.920 / 0.005 | 0.062 / 0.935 / 0.003 |
| qwen2.5-7b-q8 | neutral | 0.429 / 0.543 / 0.029 | 0.455 / 0.515 / 0.030 |
| qwen2.5-7b-q8 | contradiction | 0.005 / 0.991 / 0.005 | 0.025 / 0.973 / 0.002 |
| qwen2.5-14b-q4 | entailment | 0.030 / 0.964 / 0.006 | 0.035 / 0.962 / 0.002 |
| qwen2.5-14b-q4 | neutral | 0.366 / 0.610 / 0.024 | 0.360 / 0.600 / 0.040 |
| qwen2.5-14b-q4 | contradiction | 0.052 / 0.941 / 0.007 | 0.003 / 0.994 / 0.003 |
| llama3.1-8b-q4 | entailment | 0.416 / 0.578 / 0.005 | 0.069 / 0.883 / 0.048 |
| llama3.1-8b-q4 | neutral | 0.273 / 0.725 / 0.002 | 0.211 / 0.668 / 0.121 |
| llama3.1-8b-q4 | contradiction | 0.673 / 0.320 / 0.006 | 0.321 / 0.580 / 0.100 |
| llama3.1-8b-q8 | entailment | 0.441 / 0.557 / 0.002 | 0.065 / 0.933 / 0.002 |
| llama3.1-8b-q8 | neutral | 0.801 / 0.196 / 0.003 | 0.791 / 0.134 / 0.075 |
| llama3.1-8b-q8 | contradiction | 0.070 / 0.915 / 0.014 | 0.015 / 0.981 / 0.003 |
| gemma4-e4b-q4 | entailment | 0.004 / 0.993 / 0.004 | 0.029 / 0.967 / 0.003 |
| gemma4-e4b-q4 | neutral | 0.064 / 0.915 / 0.021 | 0.073 / 0.902 / 0.024 |
| gemma4-e4b-q4 | contradiction | 0.002 / 0.996 / 0.002 | 0.006 / 0.992 / 0.002 |
| gemma4-e4b-q8 | entailment | 0.005 / 0.982 / 0.014 | 0.026 / 0.970 / 0.004 |
| gemma4-e4b-q8 | neutral | 0.082 / 0.902 / 0.016 | 0.054 / 0.927 / 0.018 |
| gemma4-e4b-q8 | contradiction | 0.007 / 0.991 / 0.002 | 0.014 / 0.984 / 0.002 |
| mistral-7b-q4 | entailment | 0.391 / 0.607 / 0.002 | 0.121 / 0.877 / 0.002 |
| mistral-7b-q4 | neutral | 0.853 / 0.141 / 0.006 | 0.907 / 0.070 / 0.023 |
| mistral-7b-q4 | contradiction | 0.006 / 0.988 / 0.006 | 0.002 / 0.996 / 0.002 |
| mistral-7b-q8 | entailment | 0.171 / 0.827 / 0.002 | 0.011 / 0.988 / 0.002 |
| mistral-7b-q8 | neutral | 0.739 / 0.246 / 0.015 | 0.200 / 0.600 / 0.200 |
| mistral-7b-q8 | contradiction | 0.004 / 0.993 / 0.004 | 0.002 / 0.997 / 0.002 |
| phi4-14b-q4 | entailment | 0.048 / 0.905 / 0.048 | 0.038 / 0.310 / 0.651 |
| phi4-14b-q4 | neutral | 0.252 / 0.741 / 0.008 | 0.174 / 0.107 / 0.719 |
| phi4-14b-q4 | contradiction | 0.028 / 0.963 / 0.009 | 0.009 / 0.583 / 0.408 |

### Parse failures (reference runs)

| Build | MNLI original | Bangla original | Bangla original, share of errors | MNLI fresh | Bangla fresh | Bangla fresh, share of errors |
|---|---|---|---|---|---|---|
| qwen2.5-7b-q4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| qwen2.5-7b-q8 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| qwen2.5-14b-q4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| llama3.1-8b-q4 | 0.000 | 0.040 | 0.082 | 0.001 | 0.033 | 0.065 |
| llama3.1-8b-q8 | 0.000 | 0.002 | 0.004 | 0.001 | 0.003 | 0.006 |
| gemma4-e4b-q4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| gemma4-e4b-q8 | 0.001 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| mistral-7b-q4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| mistral-7b-q8 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| phi4-14b-q4 | 0.002 | 0.270 | 0.577 | 0.001 | 0.250 | 0.536 |

## phi4 parse failures as abstentions and as errors (exploratory, fresh Bangla, with phi4)

As errors: each phi4 parse failure becomes a vote for the wrong label with the most votes among the other 9 reference builds on that item (ties by letter order C, A, B), the worst case used in analysis v3. 250 fresh and 270 original Bangla phi4 answers were recoded. Accuracies and correlations are unchanged (a parse failure already counted as an error); the R4-bn phi4 wrong-label distribution is refitted from the recoded original answers; the frozen R4 keeps its frozen MNLI distribution.

| Model | Abstentions A | Abstentions B | Errors A (95% CI) | Errors B (95% CI) |
|---|---|---|---|---|
| R1 | 0.2890 | 0.2892 | 0.3086 (0.2980 to 0.3197) | 0.3088 (0.2980 to 0.3201) |
| R2 | 0.2038 | 0.2030 | 0.2115 (0.2063 to 0.2175) | 0.2109 (0.2058 to 0.2169) |
| R3 | 0.1515 | 0.1510 | 0.1721 (0.1624 to 0.1835) | 0.1721 (0.1617 to 0.1852) |
| R4 | 0.0683 | 0.0698 | 0.0877 (0.0795 to 0.0976) | 0.0900 (0.0811 to 0.1025) |
| R4-bn | 0.0370 | 0.0452 | 0.0376 (0.0288 to 0.0511) | 0.0457 (0.0334 to 0.0594) |

## In-sample fit on the original Bangla eval items (exploratory)

| Roster | R1 | R2 | R3 | R4 frozen | R4-bn |
|---|---|---|---|---|---|
| with_phi4 | 0.3511 | 0.1896 | 0.1640 | 0.0480 | 0.0304 |
| no_phi4 | 0.3739 | 0.1960 | 0.1809 | 0.0643 | 0.0323 |

## Summary (exploratory)

- with_phi4: from frozen R4 variant B (0.0698), Bangla correlations alone give 0.0347, Bangla wrong labels alone give 0.0793, both give 0.0452 (R4-bn B). Variant A: frozen 0.0683, R4-bn 0.0370. R4-bn reaches 0.05 in both variants.
- no_phi4: from frozen R4 variant B (0.0922), Bangla correlations alone give 0.0564, Bangla wrong labels alone give 0.0807, both give 0.0462 (R4-bn B). Variant A: frozen 0.0896, R4-bn 0.0374. R4-bn reaches 0.05 in both variants.

All results are reported, including failures. Every section is exploratory.
