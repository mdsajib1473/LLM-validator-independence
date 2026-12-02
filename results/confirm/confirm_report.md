# Confirmation study

Pre-registration: config/preregistration_confirm.md (sha256 41fbfc7bed4076f92742013afbd9fcc793841a86f657729dea3732b81fee2554), frozen with harness/exploratory_sizing.py and results/run_meta/r4_fit_mnli.json; hashes and UTC time in results/run_meta/preregistration_confirm.sha256. Rules R1 to R4 run from the frozen code; correlations, tetrachoric correlations and wrong-label distributions are read from the frozen fit file (original MNLI eval items).

## Fresh items and runs

Fresh items: data/confirm, seed 2028, same source split as data/eval (MNLI validation matched, SNLI test, XNLI Bangla test), disjoint from every eval and dev item by sha256 of the normalized premise and hypothesis.

| Task | Source rows | Removed as used | Items | Labels | Overlap with eval or dev |
|---|---|---|---|---|---|
| mnli_en | 9815 | 1000 | 1000 | contradiction 333, entailment 334, neutral 333 | 0 |
| snli_en | 9824 | 1000 | 1000 | contradiction 333, entailment 334, neutral 333 | 0 |
| xnli_bn | 4895 | 1001 | 1000 | contradiction 333, entailment 334, neutral 333 | 0 |

| Build | Variant | Items | Complete | Error rows | Parse failures | Spill | Accuracy |
|---|---|---|---|---|---|---|---|
| qwen2.5-7b-q4 | ref | 3000 | yes | 0 | 0 | no | 0.696 |
| qwen2.5-7b-q8 | ref | 3000 | yes | 0 | 0 | no | 0.725 |
| qwen2.5-14b-q4 | ref | 3000 | yes | 0 | 0 | no | 0.753 |
| qwen2.5-14b-q4 | ollama | 3000 | yes | 0 | 0 | no | 0.752 |
| qwen2.5-14b-q4 | fa_off | 3000 | yes | 0 | 0 | no | 0.756 |
| qwen2.5-14b-q4 | ubatch512 | 3000 | yes | 0 | 0 | no | 0.753 |
| qwen2.5-14b-q4 | c4x3072 | 3000 | yes | 0 | 0 | no | 0.754 |
| llama3.1-8b-q4 | ref | 3000 | yes | 0 | 34 | no | 0.585 |
| llama3.1-8b-q4 | ollama | 3000 | yes | 0 | 88 | no | 0.576 |
| llama3.1-8b-q4 | fa_off | 3000 | yes | 0 | 37 | no | 0.584 |
| llama3.1-8b-q4 | ubatch512 | 3000 | yes | 0 | 34 | no | 0.585 |
| llama3.1-8b-q4 | c4x3072 | 3000 | yes | 0 | 44 | no | 0.581 |
| llama3.1-8b-q8 | ref | 3000 | yes | 0 | 4 | no | 0.544 |
| gemma4-e4b-q4 | ref | 3000 | yes | 0 | 0 | no | 0.585 |
| gemma4-e4b-q8 | ref | 3000 | yes | 0 | 0 | no | 0.610 |
| mistral-7b-q4 | ref | 3000 | yes | 0 | 0 | no | 0.517 |
| mistral-7b-q8 | ref | 3000 | yes | 0 | 0 | no | 0.465 |
| phi4-14b-q4 | ref | 3000 | yes | 0 | 251 | no | 0.727 |

Composition types on the fresh items: replicas are qwen2.5-14b-q4 and llama3.1-8b-q4 under reference, Ollama, flash attention off, ubatch 512 and 4-parallel (at most 5 runs, so n - f at most 5); same-family, cross-family and mixed use the reference runs of the builds. Member-set rules as in the sizing study (126 cap, seed 2027).

## Success of each rule

Success: MAE of P(wrong accept) and P(no quorum) at most 0.05 on each fresh task, for variant A (fresh accuracies, frozen correlations and wrong-label distributions) and variant B (original eval accuracies, correlations and wrong-label distributions), and below R1 in the same variant. R1 cannot be below itself.

| Task | Rule | MAE A (95% CI) | MAE B (95% CI) | At most 0.05 in A and B | Below R1 in A and B | Success |
|---|---|---|---|---|---|---|
| mnli_en | R1 | 0.1707 (0.1628 to 0.1787) | 0.1715 (0.1636 to 0.1795) | no | n/a (baseline) | no |
| mnli_en | R2 | 0.2124 (0.2080 to 0.2170) | 0.2125 (0.2082 to 0.2172) | no | no | no |
| mnli_en | R3 | 0.0555 (0.0492 to 0.0644) | 0.0555 (0.0488 to 0.0643) | no | yes | no |
| mnli_en | R4 | 0.0132 (0.0094 to 0.0223) | 0.0129 (0.0094 to 0.0221) | yes | yes | yes |
| snli_en | R1 | 0.1984 (0.1888 to 0.2085) | 0.2025 (0.1932 to 0.2124) | no | n/a (baseline) | no |
| snli_en | R2 | 0.2204 (0.2171 to 0.2247) | 0.2212 (0.2173 to 0.2258) | no | no | no |
| snli_en | R3 | 0.0819 (0.0729 to 0.0928) | 0.0837 (0.0756 to 0.0934) | no | yes | no |
| snli_en | R4 | 0.0453 (0.0373 to 0.0561) | 0.0478 (0.0407 to 0.0570) | yes | yes | yes |
| xnli_bn | R1 | 0.2890 (0.2785 to 0.2999) | 0.2892 (0.2785 to 0.3001) | no | n/a (baseline) | no |
| xnli_bn | R2 | 0.2038 (0.1979 to 0.2099) | 0.2030 (0.1974 to 0.2091) | no | yes | no |
| xnli_bn | R3 | 0.1515 (0.1422 to 0.1624) | 0.1510 (0.1411 to 0.1640) | no | yes | no |
| xnli_bn | R4 | 0.0683 (0.0602 to 0.0777) | 0.0698 (0.0616 to 0.0819) | no | yes | no |
| xnli_bn (no phi4) | R1 | 0.3120 (0.3013 to 0.3230) | 0.3123 (0.3014 to 0.3235) | no | n/a (baseline) | no |
| xnli_bn (no phi4) | R2 | 0.2127 (0.2072 to 0.2186) | 0.2121 (0.2070 to 0.2182) | no | yes | no |
| xnli_bn (no phi4) | R3 | 0.1710 (0.1616 to 0.1821) | 0.1707 (0.1605 to 0.1836) | no | yes | no |
| xnli_bn (no phi4) | R4 | 0.0896 (0.0812 to 0.0993) | 0.0922 (0.0833 to 0.1046) | no | yes | no |

Over all fresh tasks (Bangla with phi4 as the primary roster, without phi4 reported beside it):

| Rule | Success on every task, Bangla with phi4 | Success on every task, Bangla without phi4 |
|---|---|---|
| R1 | no | no |
| R2 | no | no |
| R3 | no | no |
| R4 | no | no |

## MAE per task, variant and rule (fresh items)

| Task | Variant | Rule | Cells | MAE (95% CI) | MAE wrong accept | MAE no quorum |
|---|---|---|---|---|---|---|
| mnli_en | A | R1 | 94 | 0.1707 (0.1628 to 0.1787) | 0.1276 | 0.2138 |
| mnli_en | A | R2 | 94 | 0.2124 (0.2080 to 0.2170) | 0.2655 | 0.1592 |
| mnli_en | A | R3 | 94 | 0.0555 (0.0492 to 0.0644) | 0.0600 | 0.0511 |
| mnli_en | A | R4 | 94 | 0.0132 (0.0094 to 0.0223) | 0.0143 | 0.0120 |
| mnli_en | B | R1 | 94 | 0.1715 (0.1636 to 0.1795) | 0.1260 | 0.2169 |
| mnli_en | B | R2 | 94 | 0.2125 (0.2082 to 0.2172) | 0.2660 | 0.1590 |
| mnli_en | B | R3 | 94 | 0.0555 (0.0488 to 0.0643) | 0.0582 | 0.0528 |
| mnli_en | B | R4 | 94 | 0.0129 (0.0094 to 0.0221) | 0.0123 | 0.0134 |
| snli_en | A | R1 | 94 | 0.1984 (0.1888 to 0.2085) | 0.1490 | 0.2478 |
| snli_en | A | R2 | 94 | 0.2204 (0.2171 to 0.2247) | 0.2735 | 0.1673 |
| snli_en | A | R3 | 94 | 0.0819 (0.0729 to 0.0928) | 0.0812 | 0.0827 |
| snli_en | A | R4 | 94 | 0.0453 (0.0373 to 0.0561) | 0.0388 | 0.0518 |
| snli_en | B | R1 | 94 | 0.2025 (0.1932 to 0.2124) | 0.1460 | 0.2590 |
| snli_en | B | R2 | 94 | 0.2212 (0.2173 to 0.2258) | 0.2753 | 0.1672 |
| snli_en | B | R3 | 94 | 0.0837 (0.0756 to 0.0934) | 0.0773 | 0.0902 |
| snli_en | B | R4 | 94 | 0.0478 (0.0407 to 0.0570) | 0.0373 | 0.0583 |
| xnli_bn | A | R1 | 94 | 0.2890 (0.2785 to 0.2999) | 0.2201 | 0.3579 |
| xnli_bn | A | R2 | 94 | 0.2038 (0.1979 to 0.2099) | 0.2381 | 0.1696 |
| xnli_bn | A | R3 | 94 | 0.1515 (0.1422 to 0.1624) | 0.1346 | 0.1685 |
| xnli_bn | A | R4 | 94 | 0.0683 (0.0602 to 0.0777) | 0.0536 | 0.0829 |
| xnli_bn | B | R1 | 94 | 0.2892 (0.2785 to 0.3001) | 0.2245 | 0.3539 |
| xnli_bn | B | R2 | 94 | 0.2030 (0.1974 to 0.2091) | 0.2373 | 0.1687 |
| xnli_bn | B | R3 | 94 | 0.1510 (0.1411 to 0.1640) | 0.1385 | 0.1635 |
| xnli_bn | B | R4 | 94 | 0.0698 (0.0616 to 0.0819) | 0.0570 | 0.0825 |
| xnli_bn (no phi4) | A | R1 | 86 | 0.3120 (0.3013 to 0.3230) | 0.2414 | 0.3825 |
| xnli_bn (no phi4) | A | R2 | 86 | 0.2127 (0.2072 to 0.2186) | 0.2458 | 0.1796 |
| xnli_bn (no phi4) | A | R3 | 86 | 0.1710 (0.1616 to 0.1821) | 0.1544 | 0.1876 |
| xnli_bn (no phi4) | A | R4 | 86 | 0.0896 (0.0812 to 0.0993) | 0.0740 | 0.1052 |
| xnli_bn (no phi4) | B | R1 | 86 | 0.3123 (0.3014 to 0.3235) | 0.2467 | 0.3779 |
| xnli_bn (no phi4) | B | R2 | 86 | 0.2121 (0.2070 to 0.2182) | 0.2455 | 0.1787 |
| xnli_bn (no phi4) | B | R3 | 86 | 0.1707 (0.1605 to 0.1836) | 0.1595 | 0.1820 |
| xnli_bn (no phi4) | B | R4 | 86 | 0.0922 (0.0833 to 0.1046) | 0.0794 | 0.1050 |

## MAE per composition type, variant A (fresh items)

| Task | Type | Cells | R1 | R2 | R3 | R4 |
|---|---|---|---|---|---|---|
| mnli_en | replicas | 19 | 0.2852 (0.280 to 0.291) | 0.2337 (0.227 to 0.244) | 0.0673 (0.065 to 0.078) | 0.0026 (0.002 to 0.014) |
| mnli_en | same_family | 5 | 0.1483 (0.141 to 0.156) | 0.2500 (0.243 to 0.261) | 0.0340 (0.028 to 0.045) | 0.0130 (0.006 to 0.026) |
| mnli_en | cross_family | 19 | 0.1065 (0.097 to 0.116) | 0.2067 (0.204 to 0.210) | 0.0387 (0.031 to 0.048) | 0.0153 (0.011 to 0.025) |
| mnli_en | mixed | 51 | 0.1542 (0.144 to 0.165) | 0.2028 (0.198 to 0.207) | 0.0595 (0.051 to 0.069) | 0.0164 (0.010 to 0.027) |
| snli_en | replicas | 19 | 0.2617 (0.255 to 0.269) | 0.2463 (0.239 to 0.256) | 0.0575 (0.054 to 0.068) | 0.0033 (0.002 to 0.014) |
| snli_en | same_family | 5 | 0.1467 (0.141 to 0.152) | 0.2456 (0.240 to 0.254) | 0.0449 (0.040 to 0.052) | 0.0191 (0.015 to 0.029) |
| snli_en | cross_family | 19 | 0.1507 (0.140 to 0.162) | 0.2124 (0.209 to 0.218) | 0.0726 (0.062 to 0.085) | 0.0526 (0.042 to 0.064) |
| snli_en | mixed | 51 | 0.1977 (0.186 to 0.211) | 0.2113 (0.207 to 0.216) | 0.0982 (0.086 to 0.111) | 0.0608 (0.049 to 0.074) |
| xnli_bn | replicas | 19 | 0.3590 (0.353 to 0.366) | 0.2055 (0.192 to 0.219) | 0.1032 (0.101 to 0.109) | 0.0202 (0.011 to 0.034) |
| xnli_bn | same_family | 5 | 0.2291 (0.220 to 0.238) | 0.1987 (0.191 to 0.212) | 0.0802 (0.071 to 0.089) | 0.0176 (0.012 to 0.028) |
| xnli_bn | cross_family | 19 | 0.1972 (0.186 to 0.208) | 0.1971 (0.191 to 0.204) | 0.1207 (0.109 to 0.132) | 0.0633 (0.053 to 0.074) |
| xnli_bn | mixed | 51 | 0.3030 (0.288 to 0.317) | 0.2062 (0.199 to 0.213) | 0.1880 (0.174 to 0.203) | 0.0930 (0.080 to 0.107) |
| xnli_bn (no phi4) | replicas | 19 | 0.3590 (0.353 to 0.366) | 0.2055 (0.192 to 0.219) | 0.1032 (0.101 to 0.109) | 0.0199 (0.011 to 0.034) |
| xnli_bn (no phi4) | same_family | 5 | 0.2291 (0.220 to 0.238) | 0.1987 (0.191 to 0.212) | 0.0802 (0.071 to 0.089) | 0.0194 (0.012 to 0.030) |
| xnli_bn (no phi4) | cross_family | 11 | 0.1998 (0.190 to 0.211) | 0.2204 (0.213 to 0.229) | 0.1378 (0.128 to 0.149) | 0.0949 (0.085 to 0.106) |
| xnli_bn (no phi4) | mixed | 51 | 0.3268 (0.313 to 0.341) | 0.2151 (0.208 to 0.223) | 0.2123 (0.198 to 0.228) | 0.1213 (0.107 to 0.136) |

## MAE per composition type, variant B (fresh items)

| Task | Type | Cells | R1 | R2 | R3 | R4 |
|---|---|---|---|---|---|---|
| mnli_en | replicas | 19 | 0.2826 (0.278 to 0.289) | 0.2333 (0.227 to 0.243) | 0.0679 (0.064 to 0.078) | 0.0034 (0.002 to 0.014) |
| mnli_en | same_family | 5 | 0.1456 (0.138 to 0.153) | 0.2492 (0.243 to 0.259) | 0.0349 (0.028 to 0.046) | 0.0165 (0.008 to 0.030) |
| mnli_en | cross_family | 19 | 0.1077 (0.098 to 0.117) | 0.2066 (0.203 to 0.210) | 0.0370 (0.030 to 0.046) | 0.0131 (0.010 to 0.022) |
| mnli_en | mixed | 51 | 0.1563 (0.146 to 0.167) | 0.2033 (0.199 to 0.208) | 0.0598 (0.051 to 0.070) | 0.0160 (0.010 to 0.026) |
| snli_en | replicas | 19 | 0.2660 (0.261 to 0.272) | 0.2494 (0.239 to 0.259) | 0.0603 (0.058 to 0.065) | 0.0081 (0.002 to 0.018) |
| snli_en | same_family | 5 | 0.1490 (0.143 to 0.155) | 0.2456 (0.240 to 0.255) | 0.0462 (0.041 to 0.052) | 0.0208 (0.016 to 0.028) |
| snli_en | cross_family | 19 | 0.1528 (0.142 to 0.164) | 0.2119 (0.208 to 0.217) | 0.0728 (0.063 to 0.085) | 0.0536 (0.044 to 0.065) |
| snli_en | mixed | 51 | 0.2026 (0.191 to 0.215) | 0.2118 (0.208 to 0.217) | 0.1002 (0.088 to 0.113) | 0.0631 (0.052 to 0.076) |
| xnli_bn | replicas | 19 | 0.3587 (0.351 to 0.366) | 0.2022 (0.192 to 0.216) | 0.0993 (0.096 to 0.112) | 0.0120 (0.009 to 0.025) |
| xnli_bn | same_family | 5 | 0.2269 (0.218 to 0.235) | 0.1983 (0.191 to 0.209) | 0.0787 (0.070 to 0.089) | 0.0171 (0.012 to 0.030) |
| xnli_bn | cross_family | 19 | 0.1988 (0.187 to 0.210) | 0.1984 (0.191 to 0.206) | 0.1211 (0.111 to 0.134) | 0.0654 (0.055 to 0.077) |
| xnli_bn | mixed | 51 | 0.3031 (0.289 to 0.317) | 0.2055 (0.199 to 0.213) | 0.1885 (0.174 to 0.203) | 0.0981 (0.084 to 0.112) |
| xnli_bn (no phi4) | replicas | 19 | 0.3587 (0.351 to 0.366) | 0.2022 (0.192 to 0.216) | 0.0993 (0.096 to 0.112) | 0.0125 (0.010 to 0.025) |
| xnli_bn (no phi4) | same_family | 5 | 0.2269 (0.218 to 0.235) | 0.1983 (0.191 to 0.209) | 0.0787 (0.070 to 0.089) | 0.0220 (0.013 to 0.035) |
| xnli_bn (no phi4) | cross_family | 11 | 0.2031 (0.193 to 0.214) | 0.2232 (0.215 to 0.231) | 0.1390 (0.129 to 0.150) | 0.0991 (0.089 to 0.110) |
| xnli_bn (no phi4) | mixed | 51 | 0.3270 (0.313 to 0.341) | 0.2147 (0.208 to 0.223) | 0.2132 (0.198 to 0.229) | 0.1273 (0.113 to 0.142) |

## Safe-quorum statements (fresh items, empirical)

Smallest (n, q) with P(wrong accept) at most 0.05 and P(no quorum) at most 0.25.

| Task | Type | f | n with data | Statement | Lowest WA with NQ at most 0.25 |
|---|---|---|---|---|---|
| mnli_en | replicas | 0 | 3 to 5 | none up to n = 9 | (5, 5): WA 0.2635, NQ 0.0440 |
| mnli_en | replicas | 1 | 3 to 6 | none up to n = 9 | (6, 5): WA 0.2770, NQ 0.0305 |
| mnli_en | replicas | 2 | 5 to 7 | none up to n = 9 | (7, 5): WA 0.2860, NQ 0.0215 |
| mnli_en | replicas | 3 | 7 to 8 | none up to n = 9 | (8, 5): WA 0.2935, NQ 0.0140 |
| mnli_en | same_family | 0 | 3 to 3 | none up to n = 9 | (3, 3): WA 0.1160, NQ 0.2040 |
| mnli_en | same_family | 1 | 3 to 4 | none up to n = 9 | (4, 3): WA 0.2160, NQ 0.1040 |
| mnli_en | same_family | 2 | 5 to 5 | none up to n = 9 | (5, 3): WA 0.3200, NQ 0.0000 |
| mnli_en | same_family | 3 | none | no committee of this type exists | none |
| mnli_en | cross_family | 0 | 3 to 5 | none up to n = 9 | (4, 3): WA 0.1346, NQ 0.2251 |
| mnli_en | cross_family | 1 | 3 to 6 | none up to n = 9 | (6, 4): WA 0.1933, NQ 0.2406 |
| mnli_en | cross_family | 2 | 5 to 7 | none up to n = 9 | (7, 4): WA 0.3875, NQ 0.0464 |
| mnli_en | cross_family | 3 | 7 to 8 | none up to n = 9 | (7, 4): WA 0.6900, NQ 0.0004 |
| mnli_en | mixed | 0 | 3 to 9 | none up to n = 9 | (9, 6): WA 0.1352, NQ 0.2038 |
| mnli_en | mixed | 1 | 4 to 9 | none up to n = 9 | (8, 5): WA 0.2093, NQ 0.1674 |
| mnli_en | mixed | 2 | 5 to 9 | none up to n = 9 | (8, 5): WA 0.2822, NQ 0.2294 |
| mnli_en | mixed | 3 | 7 to 9 | none up to n = 9 | (9, 5): WA 0.4692, NQ 0.0424 |
| snli_en | replicas | 0 | 3 to 5 | none up to n = 9 | (5, 5): WA 0.2235, NQ 0.0515 |
| snli_en | replicas | 1 | 3 to 6 | none up to n = 9 | (6, 5): WA 0.2395, NQ 0.0355 |
| snli_en | replicas | 2 | 5 to 7 | none up to n = 9 | (7, 5): WA 0.2475, NQ 0.0275 |
| snli_en | replicas | 3 | 7 to 8 | none up to n = 9 | (8, 5): WA 0.2585, NQ 0.0165 |
| snli_en | same_family | 0 | 3 to 3 | none up to n = 9 | (3, 3): WA 0.1150, NQ 0.1210 |
| snli_en | same_family | 1 | 3 to 4 | none up to n = 9 | (4, 3): WA 0.1880, NQ 0.0480 |
| snli_en | same_family | 2 | 5 to 5 | none up to n = 9 | (5, 3): WA 0.2360, NQ 0.0000 |
| snli_en | same_family | 3 | none | no committee of this type exists | none |
| snli_en | cross_family | 0 | 3 to 5 | none up to n = 9 | (4, 3): WA 0.1899, NQ 0.1746 |
| snli_en | cross_family | 1 | 3 to 6 | none up to n = 9 | (6, 4): WA 0.2425, NQ 0.1898 |
| snli_en | cross_family | 2 | 5 to 7 | none up to n = 9 | (7, 4): WA 0.4169, NQ 0.0153 |
| snli_en | cross_family | 3 | 7 to 8 | none up to n = 9 | (7, 4): WA 0.6761, NQ 0.0000 |
| snli_en | mixed | 0 | 3 to 9 | none up to n = 9 | (7, 5): WA 0.1739, NQ 0.1920 |
| snli_en | mixed | 1 | 4 to 9 | none up to n = 9 | (9, 6): WA 0.2068, NQ 0.2067 |
| snli_en | mixed | 2 | 5 to 9 | none up to n = 9 | (8, 5): WA 0.3076, NQ 0.1903 |
| snli_en | mixed | 3 | 7 to 9 | none up to n = 9 | (9, 5): WA 0.4822, NQ 0.0157 |
| xnli_bn | replicas | 0 | 3 to 5 | none up to n = 9 | (5, 5): WA 0.3860, NQ 0.1035 |
| xnli_bn | replicas | 1 | 3 to 6 | none up to n = 9 | (6, 5): WA 0.4215, NQ 0.0680 |
| xnli_bn | replicas | 2 | 5 to 7 | none up to n = 9 | (7, 5): WA 0.4370, NQ 0.0525 |
| xnli_bn | replicas | 3 | 7 to 8 | none up to n = 9 | (8, 5): WA 0.4505, NQ 0.0390 |
| xnli_bn | same_family | 0 | 3 to 3 | none up to n = 9 | (3, 3): WA 0.2950, NQ 0.2390 |
| xnli_bn | same_family | 1 | 3 to 4 | none up to n = 9 | (4, 3): WA 0.4230, NQ 0.1110 |
| xnli_bn | same_family | 2 | 5 to 5 | none up to n = 9 | (5, 3): WA 0.5340, NQ 0.0000 |
| xnli_bn | same_family | 3 | none | no committee of this type exists | none |
| xnli_bn | cross_family | 0 | 3 to 5 | none up to n = 9 | (4, 3): WA 0.3292, NQ 0.2489 |
| xnli_bn | cross_family | 1 | 3 to 6 | none up to n = 9 | (6, 4): WA 0.4069, NQ 0.2248 |
| xnli_bn | cross_family | 2 | 5 to 7 | none up to n = 9 | (6, 4): WA 0.5200, NQ 0.2355 |
| xnli_bn | cross_family | 3 | 7 to 8 | none up to n = 9 | (8, 5): WA 0.5763, NQ 0.2104 |
| xnli_bn | mixed | 0 | 3 to 9 | none up to n = 9 | (7, 5): WA 0.3353, NQ 0.2482 |
| xnli_bn | mixed | 1 | 4 to 9 | none up to n = 9 | (9, 6): WA 0.3908, NQ 0.2240 |
| xnli_bn | mixed | 2 | 5 to 9 | none up to n = 9 | (9, 6): WA 0.4382, NQ 0.2462 |
| xnli_bn | mixed | 3 | 7 to 9 | none up to n = 9 | (8, 5): WA 0.5835, NQ 0.1712 |
| xnli_bn (no phi4) | replicas | 0 | 3 to 5 | none up to n = 9 | (5, 5): WA 0.3860, NQ 0.1035 |
| xnli_bn (no phi4) | replicas | 1 | 3 to 6 | none up to n = 9 | (6, 5): WA 0.4215, NQ 0.0680 |
| xnli_bn (no phi4) | replicas | 2 | 5 to 7 | none up to n = 9 | (7, 5): WA 0.4370, NQ 0.0525 |
| xnli_bn (no phi4) | replicas | 3 | 7 to 8 | none up to n = 9 | (8, 5): WA 0.4505, NQ 0.0390 |
| xnli_bn (no phi4) | same_family | 0 | 3 to 3 | none up to n = 9 | (3, 3): WA 0.2950, NQ 0.2390 |
| xnli_bn (no phi4) | same_family | 1 | 3 to 4 | none up to n = 9 | (4, 3): WA 0.4230, NQ 0.1110 |
| xnli_bn (no phi4) | same_family | 2 | 5 to 5 | none up to n = 9 | (5, 3): WA 0.5340, NQ 0.0000 |
| xnli_bn (no phi4) | same_family | 3 | none | no committee of this type exists | none |
| xnli_bn (no phi4) | cross_family | 0 | 3 to 4 | none up to n = 9 | (4, 3): WA 0.3855, NQ 0.2047 |
| xnli_bn (no phi4) | cross_family | 1 | 3 to 5 | none up to n = 9 | (4, 3): WA 0.4781, NQ 0.2388 |
| xnli_bn (no phi4) | cross_family | 2 | 5 to 6 | none up to n = 9 | (6, 4): WA 0.5694, NQ 0.1940 |
| xnli_bn (no phi4) | cross_family | 3 | 7 to 7 | none up to n = 9 | (7, 4): WA 0.7552, NQ 0.0083 |
| xnli_bn (no phi4) | mixed | 0 | 3 to 9 | none up to n = 9 | (7, 5): WA 0.3687, NQ 0.2152 |
| xnli_bn (no phi4) | mixed | 1 | 4 to 9 | none up to n = 9 | (7, 5): WA 0.4118, NQ 0.2475 |
| xnli_bn (no phi4) | mixed | 2 | 5 to 9 | none up to n = 9 | (9, 6): WA 0.4692, NQ 0.2202 |
| xnli_bn (no phi4) | mixed | 3 | 7 to 9 | none up to n = 9 | (8, 5): WA 0.6034, NQ 0.1529 |

## Risk-coverage (fresh items)

| Task | Type | f | n | q | Coverage (95% CI) | Selective accuracy (95% CI) | Wrong accept (95% CI) |
|---|---|---|---|---|---|---|---|
| mnli_en | replicas | 0 | 3 | 2 | 0.999 (0.998 to 1.000) | 0.714 (0.693 to 0.734) | 0.286 (0.266 to 0.307) |
| mnli_en | replicas | 0 | 3 | 3 | 0.968 (0.962 to 0.974) | 0.721 (0.701 to 0.742) | 0.270 (0.250 to 0.290) |
| mnli_en | replicas | 0 | 5 | 3 | 1.000 (0.999 to 1.000) | 0.714 (0.693 to 0.734) | 0.286 (0.267 to 0.307) |
| mnli_en | replicas | 0 | 5 | 4 | 0.982 (0.976 to 0.988) | 0.718 (0.697 to 0.738) | 0.277 (0.258 to 0.298) |
| mnli_en | replicas | 0 | 5 | 5 | 0.956 (0.948 to 0.964) | 0.724 (0.704 to 0.745) | 0.264 (0.243 to 0.283) |
| mnli_en | replicas | 1 | 3 | 2 | 1.000 (0.999 to 1.000) | 0.704 (0.683 to 0.724) | 0.296 (0.277 to 0.317) |
| mnli_en | replicas | 1 | 5 | 3 | 0.999 (0.998 to 1.000) | 0.709 (0.688 to 0.729) | 0.290 (0.270 to 0.311) |
| mnli_en | replicas | 1 | 5 | 4 | 0.976 (0.970 to 0.981) | 0.712 (0.691 to 0.733) | 0.281 (0.261 to 0.301) |
| mnli_en | same_family | 0 | 3 | 2 | 0.999 (0.997 to 1.000) | 0.784 (0.755 to 0.809) | 0.216 (0.191 to 0.245) |
| mnli_en | same_family | 0 | 3 | 3 | 0.796 (0.770 to 0.820) | 0.854 (0.830 to 0.879) | 0.116 (0.096 to 0.137) |
| mnli_en | same_family | 1 | 3 | 2 | 1.000 (1.000 to 1.000) | 0.619 (0.598 to 0.638) | 0.381 (0.362 to 0.402) |
| mnli_en | cross_family | 0 | 3 | 2 | 0.967 (0.962 to 0.972) | 0.760 (0.739 to 0.780) | 0.232 (0.213 to 0.252) |
| mnli_en | cross_family | 0 | 3 | 3 | 0.455 (0.434 to 0.475) | 0.858 (0.833 to 0.880) | 0.065 (0.054 to 0.076) |
| mnli_en | cross_family | 0 | 5 | 3 | 0.965 (0.957 to 0.974) | 0.800 (0.777 to 0.821) | 0.193 (0.172 to 0.215) |
| mnli_en | cross_family | 0 | 5 | 4 | 0.652 (0.625 to 0.677) | 0.869 (0.843 to 0.893) | 0.086 (0.070 to 0.102) |
| mnli_en | cross_family | 0 | 5 | 5 | 0.280 (0.255 to 0.303) | 0.907 (0.876 to 0.937) | 0.026 (0.017 to 0.035) |
| mnli_en | cross_family | 1 | 3 | 2 | 1.000 (0.999 to 1.000) | 0.505 (0.485 to 0.525) | 0.494 (0.475 to 0.515) |
| mnli_en | cross_family | 1 | 5 | 3 | 0.960 (0.953 to 0.966) | 0.667 (0.642 to 0.692) | 0.320 (0.296 to 0.343) |
| mnli_en | cross_family | 1 | 5 | 4 | 0.444 (0.422 to 0.467) | 0.697 (0.660 to 0.734) | 0.135 (0.118 to 0.153) |
| mnli_en | mixed | 0 | 3 | 2 | 0.971 (0.967 to 0.975) | 0.721 (0.702 to 0.740) | 0.271 (0.253 to 0.290) |
| mnli_en | mixed | 0 | 3 | 3 | 0.561 (0.545 to 0.577) | 0.825 (0.801 to 0.847) | 0.098 (0.086 to 0.112) |
| mnli_en | mixed | 0 | 5 | 3 | 0.966 (0.960 to 0.972) | 0.768 (0.747 to 0.789) | 0.224 (0.204 to 0.245) |
| mnli_en | mixed | 0 | 5 | 4 | 0.662 (0.643 to 0.681) | 0.832 (0.808 to 0.856) | 0.111 (0.096 to 0.127) |
| mnli_en | mixed | 0 | 5 | 5 | 0.348 (0.328 to 0.370) | 0.882 (0.855 to 0.906) | 0.041 (0.033 to 0.051) |
| mnli_en | mixed | 0 | 7 | 4 | 0.965 (0.957 to 0.972) | 0.783 (0.761 to 0.805) | 0.209 (0.189 to 0.231) |
| mnli_en | mixed | 0 | 7 | 5 | 0.748 (0.728 to 0.768) | 0.833 (0.808 to 0.857) | 0.125 (0.107 to 0.143) |
| mnli_en | mixed | 0 | 7 | 6 | 0.498 (0.473 to 0.522) | 0.872 (0.846 to 0.897) | 0.064 (0.051 to 0.076) |
| mnli_en | mixed | 0 | 7 | 7 | 0.257 (0.235 to 0.279) | 0.905 (0.874 to 0.932) | 0.025 (0.017 to 0.033) |
| mnli_en | mixed | 0 | 9 | 5 | 0.967 (0.957 to 0.976) | 0.793 (0.768 to 0.816) | 0.201 (0.178 to 0.224) |
| mnli_en | mixed | 0 | 9 | 6 | 0.796 (0.775 to 0.819) | 0.830 (0.805 to 0.855) | 0.135 (0.115 to 0.156) |
| mnli_en | mixed | 0 | 9 | 7 | 0.612 (0.585 to 0.639) | 0.863 (0.836 to 0.888) | 0.084 (0.068 to 0.100) |
| mnli_en | mixed | 0 | 9 | 8 | 0.391 (0.364 to 0.418) | 0.892 (0.864 to 0.919) | 0.042 (0.031 to 0.054) |
| mnli_en | mixed | 0 | 9 | 9 | 0.211 (0.189 to 0.234) | 0.915 (0.879 to 0.948) | 0.018 (0.011 to 0.026) |
| mnli_en | mixed | 1 | 5 | 3 | 0.966 (0.961 to 0.970) | 0.643 (0.621 to 0.666) | 0.344 (0.323 to 0.367) |
| mnli_en | mixed | 1 | 5 | 4 | 0.532 (0.514 to 0.550) | 0.693 (0.662 to 0.723) | 0.163 (0.146 to 0.181) |
| mnli_en | mixed | 1 | 7 | 4 | 0.961 (0.953 to 0.967) | 0.706 (0.681 to 0.730) | 0.282 (0.260 to 0.306) |
| mnli_en | mixed | 1 | 7 | 5 | 0.651 (0.631 to 0.671) | 0.750 (0.721 to 0.779) | 0.163 (0.143 to 0.182) |
| mnli_en | mixed | 1 | 7 | 6 | 0.349 (0.326 to 0.372) | 0.761 (0.722 to 0.799) | 0.083 (0.070 to 0.097) |
| mnli_en | mixed | 1 | 9 | 5 | 0.962 (0.954 to 0.970) | 0.736 (0.711 to 0.760) | 0.254 (0.232 to 0.278) |
| mnli_en | mixed | 1 | 9 | 6 | 0.737 (0.715 to 0.759) | 0.777 (0.749 to 0.805) | 0.164 (0.143 to 0.185) |
| mnli_en | mixed | 1 | 9 | 7 | 0.490 (0.464 to 0.517) | 0.794 (0.759 to 0.827) | 0.101 (0.085 to 0.119) |
| mnli_en | mixed | 1 | 9 | 8 | 0.262 (0.238 to 0.286) | 0.804 (0.760 to 0.845) | 0.051 (0.040 to 0.064) |
| snli_en | replicas | 0 | 3 | 2 | 1.000 (0.999 to 1.000) | 0.751 (0.731 to 0.771) | 0.249 (0.229 to 0.269) |
| snli_en | replicas | 0 | 3 | 3 | 0.963 (0.956 to 0.970) | 0.760 (0.740 to 0.780) | 0.231 (0.211 to 0.251) |
| snli_en | replicas | 0 | 5 | 3 | 1.000 (0.999 to 1.000) | 0.752 (0.732 to 0.771) | 0.247 (0.229 to 0.268) |
| snli_en | replicas | 0 | 5 | 4 | 0.981 (0.975 to 0.987) | 0.756 (0.735 to 0.776) | 0.239 (0.220 to 0.260) |
| snli_en | replicas | 0 | 5 | 5 | 0.949 (0.939 to 0.958) | 0.764 (0.743 to 0.784) | 0.224 (0.204 to 0.244) |
| snli_en | replicas | 1 | 3 | 2 | 1.000 (1.000 to 1.000) | 0.739 (0.718 to 0.758) | 0.261 (0.241 to 0.282) |
| snli_en | replicas | 1 | 5 | 3 | 1.000 (0.999 to 1.000) | 0.746 (0.725 to 0.766) | 0.254 (0.234 to 0.275) |
| snli_en | replicas | 1 | 5 | 4 | 0.971 (0.964 to 0.978) | 0.750 (0.729 to 0.770) | 0.243 (0.223 to 0.263) |
| snli_en | same_family | 0 | 3 | 2 | 0.998 (0.995 to 1.000) | 0.812 (0.788 to 0.836) | 0.188 (0.164 to 0.212) |
| snli_en | same_family | 0 | 3 | 3 | 0.879 (0.858 to 0.900) | 0.869 (0.846 to 0.890) | 0.115 (0.096 to 0.137) |
| snli_en | same_family | 1 | 3 | 2 | 1.000 (1.000 to 1.000) | 0.636 (0.617 to 0.656) | 0.363 (0.344 to 0.383) |
| snli_en | cross_family | 0 | 3 | 2 | 0.991 (0.989 to 0.994) | 0.726 (0.703 to 0.748) | 0.272 (0.250 to 0.294) |
| snli_en | cross_family | 0 | 3 | 3 | 0.509 (0.489 to 0.532) | 0.786 (0.757 to 0.815) | 0.109 (0.093 to 0.124) |
| snli_en | cross_family | 0 | 5 | 3 | 0.995 (0.992 to 0.997) | 0.756 (0.731 to 0.780) | 0.242 (0.219 to 0.268) |
| snli_en | cross_family | 0 | 5 | 4 | 0.719 (0.697 to 0.744) | 0.789 (0.760 to 0.819) | 0.151 (0.131 to 0.173) |
| snli_en | cross_family | 0 | 5 | 5 | 0.339 (0.313 to 0.366) | 0.799 (0.760 to 0.839) | 0.068 (0.053 to 0.083) |
| snli_en | cross_family | 1 | 3 | 2 | 1.000 (1.000 to 1.000) | 0.509 (0.487 to 0.531) | 0.491 (0.469 to 0.513) |
| snli_en | cross_family | 1 | 5 | 3 | 0.988 (0.985 to 0.992) | 0.643 (0.618 to 0.669) | 0.353 (0.327 to 0.378) |
| snli_en | cross_family | 1 | 5 | 4 | 0.514 (0.492 to 0.540) | 0.630 (0.592 to 0.668) | 0.190 (0.169 to 0.211) |
| snli_en | mixed | 0 | 3 | 2 | 0.990 (0.987 to 0.992) | 0.713 (0.693 to 0.734) | 0.284 (0.264 to 0.304) |
| snli_en | mixed | 0 | 3 | 3 | 0.607 (0.592 to 0.625) | 0.781 (0.755 to 0.807) | 0.133 (0.117 to 0.148) |
| snli_en | mixed | 0 | 5 | 3 | 0.992 (0.990 to 0.995) | 0.743 (0.721 to 0.766) | 0.255 (0.232 to 0.277) |
| snli_en | mixed | 0 | 5 | 4 | 0.721 (0.703 to 0.741) | 0.782 (0.756 to 0.808) | 0.157 (0.139 to 0.177) |
| snli_en | mixed | 0 | 5 | 5 | 0.399 (0.376 to 0.424) | 0.804 (0.771 to 0.836) | 0.078 (0.064 to 0.092) |
| snli_en | mixed | 0 | 7 | 4 | 0.994 (0.991 to 0.996) | 0.756 (0.731 to 0.779) | 0.243 (0.220 to 0.267) |
| snli_en | mixed | 0 | 7 | 5 | 0.808 (0.791 to 0.827) | 0.785 (0.759 to 0.811) | 0.174 (0.153 to 0.195) |
| snli_en | mixed | 0 | 7 | 6 | 0.568 (0.544 to 0.595) | 0.796 (0.765 to 0.826) | 0.116 (0.098 to 0.135) |
| snli_en | mixed | 0 | 7 | 7 | 0.302 (0.277 to 0.328) | 0.814 (0.773 to 0.854) | 0.056 (0.043 to 0.070) |
| snli_en | mixed | 0 | 9 | 5 | 0.994 (0.991 to 0.997) | 0.762 (0.736 to 0.786) | 0.237 (0.213 to 0.263) |
| snli_en | mixed | 0 | 9 | 6 | 0.861 (0.844 to 0.881) | 0.788 (0.762 to 0.814) | 0.183 (0.160 to 0.205) |
| snli_en | mixed | 0 | 9 | 7 | 0.680 (0.656 to 0.708) | 0.794 (0.764 to 0.823) | 0.140 (0.120 to 0.162) |
| snli_en | mixed | 0 | 9 | 8 | 0.461 (0.433 to 0.492) | 0.800 (0.764 to 0.834) | 0.092 (0.075 to 0.111) |
| snli_en | mixed | 0 | 9 | 9 | 0.249 (0.223 to 0.276) | 0.822 (0.778 to 0.869) | 0.044 (0.032 to 0.056) |
| snli_en | mixed | 1 | 5 | 3 | 0.989 (0.986 to 0.991) | 0.638 (0.615 to 0.661) | 0.358 (0.335 to 0.381) |
| snli_en | mixed | 1 | 5 | 4 | 0.582 (0.564 to 0.602) | 0.657 (0.625 to 0.689) | 0.199 (0.179 to 0.219) |
| snli_en | mixed | 1 | 7 | 4 | 0.991 (0.988 to 0.994) | 0.690 (0.665 to 0.715) | 0.308 (0.282 to 0.332) |
| snli_en | mixed | 1 | 7 | 5 | 0.707 (0.689 to 0.727) | 0.711 (0.681 to 0.741) | 0.205 (0.183 to 0.226) |
| snli_en | mixed | 1 | 7 | 6 | 0.413 (0.388 to 0.441) | 0.675 (0.635 to 0.716) | 0.134 (0.116 to 0.154) |
| snli_en | mixed | 1 | 9 | 5 | 0.992 (0.989 to 0.996) | 0.719 (0.693 to 0.744) | 0.279 (0.254 to 0.304) |
| snli_en | mixed | 1 | 9 | 6 | 0.793 (0.775 to 0.815) | 0.739 (0.711 to 0.768) | 0.207 (0.184 to 0.230) |
| snli_en | mixed | 1 | 9 | 7 | 0.561 (0.537 to 0.590) | 0.725 (0.691 to 0.759) | 0.154 (0.134 to 0.176) |
| snli_en | mixed | 1 | 9 | 8 | 0.326 (0.300 to 0.354) | 0.684 (0.637 to 0.731) | 0.103 (0.086 to 0.122) |
| xnli_bn | replicas | 0 | 3 | 2 | 0.981 (0.975 to 0.986) | 0.553 (0.528 to 0.579) | 0.438 (0.412 to 0.464) |
| xnli_bn | replicas | 0 | 3 | 3 | 0.922 (0.912 to 0.932) | 0.564 (0.538 to 0.591) | 0.402 (0.378 to 0.427) |
| xnli_bn | replicas | 0 | 5 | 3 | 0.981 (0.975 to 0.987) | 0.554 (0.530 to 0.580) | 0.437 (0.411 to 0.463) |
| xnli_bn | replicas | 0 | 5 | 4 | 0.954 (0.944 to 0.962) | 0.558 (0.532 to 0.584) | 0.421 (0.396 to 0.447) |
| xnli_bn | replicas | 0 | 5 | 5 | 0.896 (0.883 to 0.909) | 0.569 (0.542 to 0.596) | 0.386 (0.361 to 0.411) |
| xnli_bn | replicas | 1 | 3 | 2 | 0.979 (0.973 to 0.984) | 0.539 (0.514 to 0.565) | 0.451 (0.426 to 0.477) |
| xnli_bn | replicas | 1 | 5 | 3 | 0.982 (0.977 to 0.987) | 0.547 (0.522 to 0.573) | 0.445 (0.419 to 0.470) |
| xnli_bn | replicas | 1 | 5 | 4 | 0.943 (0.933 to 0.951) | 0.546 (0.519 to 0.573) | 0.428 (0.402 to 0.454) |
| xnli_bn | same_family | 0 | 3 | 2 | 0.997 (0.993 to 1.000) | 0.576 (0.546 to 0.603) | 0.423 (0.396 to 0.452) |
| xnli_bn | same_family | 0 | 3 | 3 | 0.761 (0.732 to 0.786) | 0.612 (0.578 to 0.644) | 0.295 (0.268 to 0.323) |
| xnli_bn | same_family | 1 | 3 | 2 | 0.998 (0.996 to 0.999) | 0.460 (0.436 to 0.481) | 0.539 (0.518 to 0.563) |
| xnli_bn | cross_family | 0 | 3 | 2 | 0.938 (0.931 to 0.945) | 0.538 (0.509 to 0.562) | 0.434 (0.411 to 0.460) |
| xnli_bn | cross_family | 0 | 3 | 3 | 0.494 (0.473 to 0.516) | 0.587 (0.549 to 0.622) | 0.204 (0.184 to 0.224) |
| xnli_bn | cross_family | 0 | 5 | 3 | 0.910 (0.896 to 0.923) | 0.553 (0.522 to 0.581) | 0.407 (0.380 to 0.435) |
| xnli_bn | cross_family | 0 | 5 | 4 | 0.624 (0.600 to 0.650) | 0.591 (0.553 to 0.626) | 0.255 (0.231 to 0.281) |
| xnli_bn | cross_family | 0 | 5 | 5 | 0.328 (0.302 to 0.353) | 0.651 (0.602 to 0.699) | 0.114 (0.096 to 0.133) |
| xnli_bn | cross_family | 1 | 3 | 2 | 0.974 (0.970 to 0.977) | 0.373 (0.349 to 0.395) | 0.610 (0.589 to 0.634) |
| xnli_bn | cross_family | 1 | 5 | 3 | 0.942 (0.934 to 0.951) | 0.448 (0.419 to 0.475) | 0.520 (0.495 to 0.547) |
| xnli_bn | cross_family | 1 | 5 | 4 | 0.574 (0.549 to 0.597) | 0.426 (0.389 to 0.460) | 0.329 (0.306 to 0.355) |
| xnli_bn | mixed | 0 | 3 | 2 | 0.976 (0.972 to 0.979) | 0.526 (0.500 to 0.548) | 0.463 (0.441 to 0.487) |
| xnli_bn | mixed | 0 | 3 | 3 | 0.604 (0.586 to 0.622) | 0.564 (0.530 to 0.596) | 0.263 (0.244 to 0.284) |
| xnli_bn | mixed | 0 | 5 | 3 | 0.953 (0.946 to 0.959) | 0.536 (0.508 to 0.562) | 0.443 (0.417 to 0.469) |
| xnli_bn | mixed | 0 | 5 | 4 | 0.689 (0.669 to 0.710) | 0.555 (0.521 to 0.588) | 0.306 (0.283 to 0.332) |
| xnli_bn | mixed | 0 | 5 | 5 | 0.406 (0.383 to 0.429) | 0.605 (0.562 to 0.644) | 0.160 (0.142 to 0.179) |
| xnli_bn | mixed | 0 | 7 | 4 | 0.948 (0.939 to 0.956) | 0.538 (0.508 to 0.565) | 0.438 (0.412 to 0.466) |
| xnli_bn | mixed | 0 | 7 | 5 | 0.752 (0.731 to 0.774) | 0.554 (0.520 to 0.586) | 0.335 (0.310 to 0.363) |
| xnli_bn | mixed | 0 | 7 | 6 | 0.548 (0.524 to 0.575) | 0.576 (0.537 to 0.613) | 0.232 (0.209 to 0.256) |
| xnli_bn | mixed | 0 | 7 | 7 | 0.322 (0.297 to 0.346) | 0.639 (0.590 to 0.684) | 0.116 (0.100 to 0.135) |
| xnli_bn | mixed | 0 | 9 | 5 | 0.949 (0.938 to 0.959) | 0.540 (0.510 to 0.568) | 0.436 (0.408 to 0.465) |
| xnli_bn | mixed | 0 | 9 | 6 | 0.788 (0.765 to 0.810) | 0.550 (0.516 to 0.583) | 0.354 (0.327 to 0.383) |
| xnli_bn | mixed | 0 | 9 | 7 | 0.637 (0.611 to 0.665) | 0.567 (0.530 to 0.603) | 0.276 (0.251 to 0.303) |
| xnli_bn | mixed | 0 | 9 | 8 | 0.463 (0.435 to 0.492) | 0.590 (0.547 to 0.632) | 0.190 (0.167 to 0.215) |
| xnli_bn | mixed | 0 | 9 | 9 | 0.275 (0.250 to 0.301) | 0.665 (0.610 to 0.719) | 0.092 (0.076 to 0.111) |
| xnli_bn | mixed | 1 | 5 | 3 | 0.968 (0.964 to 0.972) | 0.450 (0.424 to 0.474) | 0.532 (0.509 to 0.558) |
| xnli_bn | mixed | 1 | 5 | 4 | 0.652 (0.633 to 0.671) | 0.432 (0.398 to 0.463) | 0.371 (0.347 to 0.397) |
| xnli_bn | mixed | 1 | 7 | 4 | 0.957 (0.950 to 0.964) | 0.476 (0.448 to 0.503) | 0.501 (0.476 to 0.528) |
| xnli_bn | mixed | 1 | 7 | 5 | 0.726 (0.705 to 0.747) | 0.474 (0.440 to 0.505) | 0.382 (0.357 to 0.409) |
| xnli_bn | mixed | 1 | 7 | 6 | 0.488 (0.463 to 0.514) | 0.457 (0.416 to 0.495) | 0.265 (0.241 to 0.289) |
| xnli_bn | mixed | 1 | 9 | 5 | 0.953 (0.944 to 0.962) | 0.492 (0.462 to 0.519) | 0.485 (0.458 to 0.513) |
| xnli_bn | mixed | 1 | 9 | 6 | 0.776 (0.754 to 0.797) | 0.496 (0.463 to 0.529) | 0.391 (0.363 to 0.419) |
| xnli_bn | mixed | 1 | 9 | 7 | 0.594 (0.568 to 0.622) | 0.492 (0.453 to 0.527) | 0.302 (0.277 to 0.329) |
| xnli_bn | mixed | 1 | 9 | 8 | 0.402 (0.374 to 0.430) | 0.480 (0.432 to 0.525) | 0.209 (0.185 to 0.233) |
| xnli_bn (no phi4) | replicas | 0 | 3 | 2 | 0.981 (0.975 to 0.986) | 0.553 (0.528 to 0.579) | 0.438 (0.412 to 0.464) |
| xnli_bn (no phi4) | replicas | 0 | 3 | 3 | 0.922 (0.912 to 0.932) | 0.564 (0.538 to 0.591) | 0.402 (0.378 to 0.427) |
| xnli_bn (no phi4) | replicas | 0 | 5 | 3 | 0.981 (0.975 to 0.987) | 0.554 (0.530 to 0.580) | 0.437 (0.411 to 0.463) |
| xnli_bn (no phi4) | replicas | 0 | 5 | 4 | 0.954 (0.944 to 0.962) | 0.558 (0.532 to 0.584) | 0.421 (0.396 to 0.447) |
| xnli_bn (no phi4) | replicas | 0 | 5 | 5 | 0.896 (0.883 to 0.909) | 0.569 (0.542 to 0.596) | 0.386 (0.361 to 0.411) |
| xnli_bn (no phi4) | replicas | 1 | 3 | 2 | 0.979 (0.973 to 0.984) | 0.539 (0.514 to 0.565) | 0.451 (0.426 to 0.477) |
| xnli_bn (no phi4) | replicas | 1 | 5 | 3 | 0.982 (0.977 to 0.987) | 0.547 (0.522 to 0.573) | 0.445 (0.419 to 0.470) |
| xnli_bn (no phi4) | replicas | 1 | 5 | 4 | 0.943 (0.933 to 0.951) | 0.546 (0.519 to 0.573) | 0.428 (0.402 to 0.454) |
| xnli_bn (no phi4) | same_family | 0 | 3 | 2 | 0.997 (0.993 to 1.000) | 0.576 (0.546 to 0.603) | 0.423 (0.396 to 0.452) |
| xnli_bn (no phi4) | same_family | 0 | 3 | 3 | 0.761 (0.732 to 0.786) | 0.612 (0.578 to 0.644) | 0.295 (0.268 to 0.323) |
| xnli_bn (no phi4) | same_family | 1 | 3 | 2 | 0.998 (0.996 to 0.999) | 0.460 (0.436 to 0.481) | 0.539 (0.518 to 0.563) |
| xnli_bn (no phi4) | cross_family | 0 | 3 | 2 | 0.974 (0.969 to 0.979) | 0.509 (0.481 to 0.534) | 0.478 (0.454 to 0.505) |
| xnli_bn (no phi4) | cross_family | 0 | 3 | 3 | 0.523 (0.501 to 0.546) | 0.542 (0.503 to 0.576) | 0.240 (0.219 to 0.261) |
| xnli_bn (no phi4) | cross_family | 1 | 3 | 2 | 0.995 (0.993 to 0.997) | 0.360 (0.336 to 0.382) | 0.637 (0.615 to 0.661) |
| xnli_bn (no phi4) | cross_family | 1 | 5 | 3 | 0.979 (0.972 to 0.985) | 0.418 (0.391 to 0.446) | 0.569 (0.542 to 0.597) |
| xnli_bn (no phi4) | cross_family | 1 | 5 | 4 | 0.622 (0.596 to 0.647) | 0.380 (0.344 to 0.415) | 0.386 (0.359 to 0.414) |
| xnli_bn (no phi4) | mixed | 0 | 3 | 2 | 0.982 (0.978 to 0.985) | 0.521 (0.496 to 0.543) | 0.470 (0.448 to 0.495) |
| xnli_bn (no phi4) | mixed | 0 | 3 | 3 | 0.615 (0.597 to 0.634) | 0.548 (0.513 to 0.579) | 0.278 (0.258 to 0.301) |
| xnli_bn (no phi4) | mixed | 0 | 5 | 3 | 0.975 (0.969 to 0.980) | 0.518 (0.490 to 0.544) | 0.470 (0.444 to 0.498) |
| xnli_bn (no phi4) | mixed | 0 | 5 | 4 | 0.713 (0.693 to 0.733) | 0.531 (0.497 to 0.564) | 0.334 (0.310 to 0.360) |
| xnli_bn (no phi4) | mixed | 0 | 5 | 5 | 0.429 (0.404 to 0.454) | 0.568 (0.526 to 0.608) | 0.185 (0.166 to 0.206) |
| xnli_bn (no phi4) | mixed | 0 | 7 | 4 | 0.974 (0.967 to 0.981) | 0.518 (0.489 to 0.545) | 0.469 (0.442 to 0.498) |
| xnli_bn (no phi4) | mixed | 0 | 7 | 5 | 0.785 (0.764 to 0.806) | 0.530 (0.497 to 0.561) | 0.369 (0.342 to 0.398) |
| xnli_bn (no phi4) | mixed | 0 | 7 | 6 | 0.576 (0.550 to 0.603) | 0.539 (0.501 to 0.575) | 0.266 (0.241 to 0.292) |
| xnli_bn (no phi4) | mixed | 0 | 7 | 7 | 0.356 (0.329 to 0.384) | 0.590 (0.541 to 0.634) | 0.146 (0.128 to 0.168) |
| xnli_bn (no phi4) | mixed | 0 | 9 | 5 | 0.979 (0.970 to 0.987) | 0.518 (0.487 to 0.548) | 0.472 (0.442 to 0.503) |
| xnli_bn (no phi4) | mixed | 0 | 9 | 6 | 0.819 (0.796 to 0.842) | 0.531 (0.497 to 0.563) | 0.384 (0.355 to 0.414) |
| xnli_bn (no phi4) | mixed | 0 | 9 | 7 | 0.673 (0.644 to 0.704) | 0.536 (0.498 to 0.573) | 0.312 (0.285 to 0.342) |
| xnli_bn (no phi4) | mixed | 0 | 9 | 8 | 0.486 (0.455 to 0.517) | 0.543 (0.499 to 0.584) | 0.222 (0.197 to 0.249) |
| xnli_bn (no phi4) | mixed | 0 | 9 | 9 | 0.312 (0.283 to 0.341) | 0.612 (0.557 to 0.661) | 0.121 (0.102 to 0.143) |
| xnli_bn (no phi4) | mixed | 1 | 5 | 3 | 0.982 (0.978 to 0.985) | 0.442 (0.416 to 0.465) | 0.548 (0.524 to 0.574) |
| xnli_bn (no phi4) | mixed | 1 | 5 | 4 | 0.668 (0.648 to 0.687) | 0.417 (0.384 to 0.448) | 0.389 (0.365 to 0.415) |
| xnli_bn (no phi4) | mixed | 1 | 7 | 4 | 0.979 (0.973 to 0.984) | 0.464 (0.436 to 0.491) | 0.525 (0.498 to 0.552) |
| xnli_bn (no phi4) | mixed | 1 | 7 | 5 | 0.752 (0.733 to 0.773) | 0.453 (0.419 to 0.484) | 0.412 (0.385 to 0.440) |
| xnli_bn (no phi4) | mixed | 1 | 7 | 6 | 0.519 (0.493 to 0.545) | 0.432 (0.392 to 0.468) | 0.295 (0.271 to 0.321) |
| xnli_bn (no phi4) | mixed | 1 | 9 | 5 | 0.980 (0.973 to 0.987) | 0.476 (0.447 to 0.504) | 0.513 (0.486 to 0.542) |
| xnli_bn (no phi4) | mixed | 1 | 9 | 6 | 0.809 (0.788 to 0.830) | 0.477 (0.443 to 0.509) | 0.423 (0.395 to 0.451) |
| xnli_bn (no phi4) | mixed | 1 | 9 | 7 | 0.622 (0.593 to 0.650) | 0.459 (0.420 to 0.495) | 0.336 (0.309 to 0.366) |
| xnli_bn (no phi4) | mixed | 1 | 9 | 8 | 0.441 (0.412 to 0.469) | 0.451 (0.406 to 0.492) | 0.242 (0.217 to 0.269) |

Matched coverage: selective accuracy read from the upper concave hull of (coverage, P(correct accept)) over the (n, q) cells, n in 3, 5, 7, 9. Baseline: qwen2.5-14b-q4 reference run accepting items in decreasing top-letter probability.

| Task | Type | f | Max coverage | At 0.5 | At 0.7 | At 0.9 |
|---|---|---|---|---|---|---|
| mnli_en | replicas | 0 | 1.000 | 0.724 (0.704 to 0.745) | 0.724 (0.704 to 0.745) | 0.724 (0.704 to 0.745) |
| mnli_en | replicas | 1 | 1.000 | 0.712 (0.691 to 0.733) | 0.712 (0.691 to 0.733) | 0.712 (0.691 to 0.733) |
| mnli_en | same_family | 0 | 0.999 | 0.854 (0.830 to 0.879) | 0.854 (0.830 to 0.879) | 0.814 (0.788 to 0.839) |
| mnli_en | same_family | 1 | 1.000 | 0.619 (0.598 to 0.638) | 0.619 (0.598 to 0.638) | 0.619 (0.598 to 0.638) |
| mnli_en | cross_family | 0 | 0.967 | 0.877 (0.853 to 0.901) | 0.854 (0.829 to 0.879) | 0.810 (0.787 to 0.832) |
| mnli_en | cross_family | 1 | 1.000 | 0.691 (0.658 to 0.724) | 0.677 (0.649 to 0.705) | 0.669 (0.644 to 0.694) |
| mnli_en | mixed | 0 | 0.971 | 0.875 (0.848 to 0.901) | 0.845 (0.820 to 0.870) | 0.806 (0.782 to 0.829) |
| mnli_en | mixed | 1 | 0.966 | 0.793 (0.759 to 0.826) | 0.779 (0.751 to 0.807) | 0.745 (0.720 to 0.770) |
| mnli_en | baseline qwen2.5-14b-q4 | 0 | 1.000 | 0.956 (0.938 to 0.974) | 0.920 (0.897 to 0.939) | 0.856 (0.831 to 0.879) |
| snli_en | replicas | 0 | 1.000 | 0.764 (0.743 to 0.784) | 0.764 (0.743 to 0.784) | 0.764 (0.743 to 0.784) |
| snli_en | replicas | 1 | 1.000 | 0.750 (0.729 to 0.770) | 0.750 (0.729 to 0.770) | 0.750 (0.729 to 0.770) |
| snli_en | same_family | 0 | 0.998 | 0.869 (0.846 to 0.890) | 0.869 (0.846 to 0.890) | 0.858 (0.834 to 0.882) |
| snli_en | same_family | 1 | 1.000 | 0.636 (0.617 to 0.656) | 0.636 (0.617 to 0.656) | 0.636 (0.617 to 0.656) |
| snli_en | cross_family | 0 | 0.995 | 0.793 (0.763 to 0.824) | 0.790 (0.761 to 0.819) | 0.765 (0.739 to 0.791) |
| snli_en | cross_family | 1 | 1.000 | 0.643 (0.618 to 0.669) | 0.643 (0.618 to 0.669) | 0.643 (0.618 to 0.669) |
| snli_en | mixed | 0 | 0.994 | 0.800 (0.772 to 0.832) | 0.793 (0.767 to 0.822) | 0.779 (0.753 to 0.805) |
| snli_en | mixed | 1 | 0.992 | 0.739 (0.711 to 0.768) | 0.739 (0.711 to 0.768) | 0.727 (0.701 to 0.753) |
| snli_en | baseline qwen2.5-14b-q4 | 0 | 1.000 | 0.962 (0.942 to 0.978) | 0.929 (0.909 to 0.949) | 0.878 (0.856 to 0.902) |
| xnli_bn | replicas | 0 | 0.981 | 0.569 (0.542 to 0.596) | 0.569 (0.542 to 0.596) | 0.569 (0.541 to 0.595) |
| xnli_bn | replicas | 1 | 0.982 | 0.547 (0.522 to 0.573) | 0.547 (0.522 to 0.573) | 0.547 (0.522 to 0.573) |
| xnli_bn | same_family | 0 | 0.997 | 0.612 (0.578 to 0.644) | 0.612 (0.578 to 0.644) | 0.589 (0.558 to 0.616) |
| xnli_bn | same_family | 1 | 0.998 | 0.460 (0.436 to 0.481) | 0.460 (0.436 to 0.481) | 0.460 (0.436 to 0.481) |
| xnli_bn | cross_family | 0 | 0.938 | 0.607 (0.568 to 0.644) | 0.578 (0.543 to 0.609) | 0.554 (0.523 to 0.582) |
| xnli_bn | cross_family | 1 | 0.974 | 0.448 (0.419 to 0.475) | 0.448 (0.419 to 0.475) | 0.448 (0.419 to 0.475) |
| xnli_bn | mixed | 0 | 0.976 | 0.587 (0.552 to 0.625) | 0.559 (0.529 to 0.594) | 0.543 (0.513 to 0.573) |
| xnli_bn | mixed | 1 | 0.968 | 0.496 (0.465 to 0.529) | 0.496 (0.465 to 0.529) | 0.493 (0.463 to 0.521) |
| xnli_bn | baseline qwen2.5-14b-q4 | 0 | 1.000 | 0.718 (0.676 to 0.758) | 0.676 (0.640 to 0.707) | 0.610 (0.579 to 0.641) |
| xnli_bn (no phi4) | replicas | 0 | 0.981 | 0.569 (0.542 to 0.596) | 0.569 (0.542 to 0.596) | 0.569 (0.541 to 0.595) |
| xnli_bn (no phi4) | replicas | 1 | 0.982 | 0.547 (0.522 to 0.573) | 0.547 (0.522 to 0.573) | 0.547 (0.522 to 0.573) |
| xnli_bn (no phi4) | same_family | 0 | 0.997 | 0.612 (0.578 to 0.644) | 0.612 (0.578 to 0.644) | 0.589 (0.558 to 0.616) |
| xnli_bn (no phi4) | same_family | 1 | 0.998 | 0.460 (0.436 to 0.481) | 0.460 (0.436 to 0.481) | 0.460 (0.436 to 0.481) |
| xnli_bn (no phi4) | cross_family | 0 | 0.974 | 0.542 (0.503 to 0.576) | 0.524 (0.492 to 0.552) | 0.512 (0.483 to 0.538) |
| xnli_bn (no phi4) | cross_family | 1 | 0.995 | 0.418 (0.391 to 0.446) | 0.418 (0.391 to 0.446) | 0.418 (0.391 to 0.446) |
| xnli_bn (no phi4) | mixed | 0 | 0.982 | 0.563 (0.527 to 0.600) | 0.540 (0.510 to 0.573) | 0.526 (0.499 to 0.554) |
| xnli_bn (no phi4) | mixed | 1 | 0.982 | 0.477 (0.449 to 0.510) | 0.477 (0.449 to 0.510) | 0.476 (0.448 to 0.506) |
| xnli_bn (no phi4) | baseline qwen2.5-14b-q4 | 0 | 1.000 | 0.718 (0.676 to 0.758) | 0.676 (0.640 to 0.707) | 0.610 (0.579 to 0.641) |

## Price of decentralization, n = 5

Committees of 5 with f adversaries (n - f honest members drawn as in the sizing study; same-family has at most 3 honest members, fresh replicas at most 5). Cells with f greater than n - q lie outside the pre-registered grid and are marked. Single best build: qwen2.5-14b-q4 with a top-letter probability threshold set to the committee's coverage. With one adversary controlling the single validator every accepted item is wrong, so its selective accuracy is 0 and its wrong-accept rate equals its coverage.

### Original items

| Task | Type | q | f | Sets | In grid | Wrong accept (95% CI) | Coverage (95% CI) | Selective accuracy (95% CI) | Single build sel. acc, honest | Single build wrong accept, honest | Single build wrong accept, 1 adversary |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mnli_en | cross_family | 4 | 0 | 24 | yes | 0.101 (0.084 to 0.119) | 0.662 (0.638 to 0.688) | 0.847 (0.822 to 0.873) | 0.925 | 0.050 | 0.662 |
| mnli_en | cross_family | 4 | 1 | 68 | yes | 0.143 (0.125 to 0.161) | 0.451 (0.428 to 0.474) | 0.683 (0.648 to 0.720) | 0.953 | 0.021 | 0.451 |
| mnli_en | cross_family | 4 | 2 | 74 | no | 0.240 (0.218 to 0.259) | 0.240 (0.218 to 0.259) | 0.000 (0.000 to 0.000) | 0.975 | 0.006 | 0.240 |
| mnli_en | cross_family | 5 | 0 | 24 | yes | 0.034 (0.025 to 0.045) | 0.285 (0.259 to 0.308) | 0.880 (0.845 to 0.909) | 0.979 | 0.006 | 0.285 |
| mnli_en | cross_family | 5 | 1 | 68 | no | 0.048 (0.038 to 0.059) | 0.048 (0.038 to 0.059) | 0.000 (0.000 to 0.000) | 0.958 | 0.002 | 0.048 |
| mnli_en | cross_family | 5 | 2 | 74 | no | 0.073 (0.061 to 0.085) | 0.073 (0.061 to 0.085) | 0.000 (0.000 to 0.000) | 0.973 | 0.002 | 0.073 |
| mnli_en | same_family | 4 | 0 | 0 | | no committee | | | | | |
| mnli_en | same_family | 4 | 1 | 0 | | no committee | | | | | |
| mnli_en | same_family | 4 | 2 | 1 | no | 0.220 (0.194 to 0.246) | 0.220 (0.194 to 0.246) | 0.000 (0.000 to 0.000) | 0.973 | 0.006 | 0.220 |
| mnli_en | same_family | 5 | 0 | 0 | | no committee | | | | | |
| mnli_en | same_family | 5 | 1 | 0 | | no committee | | | | | |
| mnli_en | same_family | 5 | 2 | 1 | no | 0.110 (0.091 to 0.130) | 0.110 (0.091 to 0.130) | 0.000 (0.000 to 0.000) | 0.964 | 0.004 | 0.110 |
| mnli_en | replicas | 4 | 0 | 126 | yes | 0.311 (0.294 to 0.327) | 0.994 (0.993 to 0.996) | 0.687 (0.671 to 0.704) | 0.834 | 0.165 | 0.994 |
| mnli_en | replicas | 4 | 1 | 126 | yes | 0.319 (0.302 to 0.335) | 0.988 (0.986 to 0.991) | 0.678 (0.661 to 0.695) | 0.836 | 0.162 | 0.988 |
| mnli_en | replicas | 4 | 2 | 126 | no | 0.313 (0.296 to 0.329) | 0.313 (0.296 to 0.329) | 0.000 (0.000 to 0.000) | 0.968 | 0.010 | 0.313 |
| mnli_en | replicas | 5 | 0 | 126 | yes | 0.301 (0.285 to 0.318) | 0.976 (0.972 to 0.979) | 0.691 (0.674 to 0.708) | 0.838 | 0.158 | 0.976 |
| mnli_en | replicas | 5 | 1 | 126 | no | 0.309 (0.292 to 0.325) | 0.309 (0.293 to 0.325) | 0.000 (0.000 to 0.000) | 0.971 | 0.009 | 0.309 |
| mnli_en | replicas | 5 | 2 | 126 | no | 0.304 (0.288 to 0.321) | 0.304 (0.288 to 0.321) | 0.000 (0.000 to 0.000) | 0.970 | 0.009 | 0.304 |
| snli_en | cross_family | 4 | 0 | 24 | yes | 0.153 (0.131 to 0.172) | 0.695 (0.672 to 0.718) | 0.780 (0.751 to 0.811) | 0.924 | 0.053 | 0.695 |
| snli_en | cross_family | 4 | 1 | 68 | yes | 0.197 (0.175 to 0.218) | 0.502 (0.480 to 0.526) | 0.608 (0.571 to 0.648) | 0.962 | 0.019 | 0.502 |
| snli_en | cross_family | 4 | 2 | 74 | no | 0.286 (0.263 to 0.308) | 0.286 (0.263 to 0.308) | 0.000 (0.000 to 0.000) | 0.986 | 0.004 | 0.286 |
| snli_en | cross_family | 5 | 0 | 24 | yes | 0.065 (0.051 to 0.077) | 0.318 (0.295 to 0.342) | 0.797 (0.758 to 0.837) | 0.977 | 0.007 | 0.318 |
| snli_en | cross_family | 5 | 1 | 68 | no | 0.080 (0.066 to 0.093) | 0.080 (0.066 to 0.093) | 0.000 (0.000 to 0.000) | 0.975 | 0.002 | 0.080 |
| snli_en | cross_family | 5 | 2 | 74 | no | 0.108 (0.092 to 0.122) | 0.108 (0.092 to 0.122) | 0.000 (0.000 to 0.000) | 0.981 | 0.002 | 0.108 |
| snli_en | same_family | 4 | 0 | 0 | | no committee | | | | | |
| snli_en | same_family | 4 | 1 | 0 | | no committee | | | | | |
| snli_en | same_family | 4 | 2 | 1 | no | 0.189 (0.163 to 0.212) | 0.189 (0.163 to 0.212) | 0.000 (0.000 to 0.000) | 0.984 | 0.003 | 0.189 |
| snli_en | same_family | 5 | 0 | 0 | | no committee | | | | | |
| snli_en | same_family | 5 | 1 | 0 | | no committee | | | | | |
| snli_en | same_family | 5 | 2 | 1 | no | 0.110 (0.091 to 0.129) | 0.110 (0.091 to 0.129) | 0.000 (0.000 to 0.000) | 0.982 | 0.002 | 0.110 |
| snli_en | replicas | 4 | 0 | 126 | yes | 0.299 (0.280 to 0.316) | 0.995 (0.993 to 0.996) | 0.700 (0.682 to 0.719) | 0.838 | 0.162 | 0.995 |
| snli_en | replicas | 4 | 1 | 126 | yes | 0.308 (0.290 to 0.326) | 0.988 (0.986 to 0.991) | 0.688 (0.670 to 0.707) | 0.840 | 0.158 | 0.988 |
| snli_en | replicas | 4 | 2 | 126 | no | 0.304 (0.285 to 0.322) | 0.304 (0.285 to 0.322) | 0.000 (0.000 to 0.000) | 0.987 | 0.004 | 0.304 |
| snli_en | replicas | 5 | 0 | 126 | yes | 0.289 (0.270 to 0.307) | 0.976 (0.972 to 0.979) | 0.704 (0.686 to 0.723) | 0.845 | 0.152 | 0.976 |
| snli_en | replicas | 5 | 1 | 126 | no | 0.299 (0.281 to 0.317) | 0.299 (0.281 to 0.317) | 0.000 (0.000 to 0.000) | 0.987 | 0.004 | 0.299 |
| snli_en | replicas | 5 | 2 | 126 | no | 0.296 (0.278 to 0.314) | 0.296 (0.278 to 0.314) | 0.000 (0.000 to 0.000) | 0.987 | 0.004 | 0.296 |
| xnli_bn | cross_family | 4 | 0 | 24 | yes | 0.236 (0.213 to 0.261) | 0.608 (0.580 to 0.633) | 0.611 (0.573 to 0.647) | 0.717 | 0.172 | 0.608 |
| xnli_bn | cross_family | 4 | 1 | 68 | yes | 0.312 (0.288 to 0.338) | 0.567 (0.543 to 0.591) | 0.450 (0.413 to 0.486) | 0.728 | 0.154 | 0.567 |
| xnli_bn | cross_family | 4 | 2 | 74 | no | 0.416 (0.393 to 0.443) | 0.416 (0.393 to 0.443) | 0.000 (0.000 to 0.000) | 0.789 | 0.088 | 0.416 |
| xnli_bn | cross_family | 5 | 0 | 24 | yes | 0.103 (0.086 to 0.120) | 0.328 (0.301 to 0.353) | 0.685 (0.639 to 0.730) | 0.811 | 0.062 | 0.328 |
| xnli_bn | cross_family | 5 | 1 | 68 | no | 0.140 (0.122 to 0.157) | 0.140 (0.122 to 0.157) | 0.000 (0.000 to 0.000) | 0.822 | 0.025 | 0.140 |
| xnli_bn | cross_family | 5 | 2 | 74 | no | 0.191 (0.172 to 0.210) | 0.191 (0.172 to 0.210) | 0.000 (0.000 to 0.000) | 0.848 | 0.029 | 0.191 |
| xnli_bn | same_family | 4 | 0 | 0 | | no committee | | | | | |
| xnli_bn | same_family | 4 | 1 | 0 | | no committee | | | | | |
| xnli_bn | same_family | 4 | 2 | 1 | no | 0.417 (0.387 to 0.448) | 0.417 (0.387 to 0.448) | 0.000 (0.000 to 0.000) | 0.789 | 0.088 | 0.417 |
| xnli_bn | same_family | 5 | 0 | 0 | | no committee | | | | | |
| xnli_bn | same_family | 5 | 1 | 0 | | no committee | | | | | |
| xnli_bn | same_family | 5 | 2 | 1 | no | 0.277 (0.250 to 0.304) | 0.277 (0.250 to 0.304) | 0.000 (0.000 to 0.000) | 0.838 | 0.045 | 0.277 |
| xnli_bn | replicas | 4 | 0 | 126 | yes | 0.446 (0.425 to 0.469) | 0.983 (0.980 to 0.987) | 0.546 (0.523 to 0.569) | 0.617 | 0.376 | 0.983 |
| xnli_bn | replicas | 4 | 1 | 126 | yes | 0.450 (0.429 to 0.473) | 0.976 (0.972 to 0.980) | 0.539 (0.515 to 0.561) | 0.619 | 0.372 | 0.976 |
| xnli_bn | replicas | 4 | 2 | 126 | no | 0.450 (0.428 to 0.473) | 0.450 (0.428 to 0.473) | 0.000 (0.000 to 0.000) | 0.775 | 0.101 | 0.450 |
| xnli_bn | replicas | 5 | 0 | 126 | yes | 0.434 (0.412 to 0.456) | 0.960 (0.955 to 0.965) | 0.548 (0.524 to 0.571) | 0.620 | 0.365 | 0.960 |
| xnli_bn | replicas | 5 | 1 | 126 | no | 0.439 (0.417 to 0.461) | 0.439 (0.417 to 0.461) | 0.000 (0.000 to 0.000) | 0.781 | 0.096 | 0.439 |
| xnli_bn | replicas | 5 | 2 | 126 | no | 0.440 (0.418 to 0.463) | 0.440 (0.418 to 0.463) | 0.000 (0.000 to 0.000) | 0.781 | 0.096 | 0.440 |
| xnli_bn (no phi4) | cross_family | 4 | 0 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | cross_family | 4 | 1 | 24 | yes | 0.371 (0.345 to 0.401) | 0.622 (0.597 to 0.649) | 0.403 (0.367 to 0.437) | 0.712 | 0.179 | 0.622 |
| xnli_bn (no phi4) | cross_family | 4 | 2 | 44 | no | 0.461 (0.436 to 0.488) | 0.461 (0.436 to 0.488) | 0.000 (0.000 to 0.000) | 0.768 | 0.107 | 0.461 |
| xnli_bn (no phi4) | cross_family | 5 | 0 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | cross_family | 5 | 1 | 24 | no | 0.182 (0.161 to 0.203) | 0.182 (0.161 to 0.203) | 0.000 (0.000 to 0.000) | 0.857 | 0.026 | 0.182 |
| xnli_bn (no phi4) | cross_family | 5 | 2 | 44 | no | 0.230 (0.209 to 0.252) | 0.230 (0.209 to 0.252) | 0.000 (0.000 to 0.000) | 0.848 | 0.035 | 0.230 |
| xnli_bn (no phi4) | same_family | 4 | 0 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | same_family | 4 | 1 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | same_family | 4 | 2 | 1 | no | 0.417 (0.387 to 0.448) | 0.417 (0.387 to 0.448) | 0.000 (0.000 to 0.000) | 0.789 | 0.088 | 0.417 |
| xnli_bn (no phi4) | same_family | 5 | 0 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | same_family | 5 | 1 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | same_family | 5 | 2 | 1 | no | 0.277 (0.250 to 0.304) | 0.277 (0.250 to 0.304) | 0.000 (0.000 to 0.000) | 0.838 | 0.045 | 0.277 |
| xnli_bn (no phi4) | replicas | 4 | 0 | 126 | yes | 0.446 (0.425 to 0.469) | 0.983 (0.980 to 0.987) | 0.546 (0.523 to 0.569) | 0.617 | 0.376 | 0.983 |
| xnli_bn (no phi4) | replicas | 4 | 1 | 126 | yes | 0.450 (0.429 to 0.473) | 0.976 (0.972 to 0.980) | 0.539 (0.515 to 0.561) | 0.619 | 0.372 | 0.976 |
| xnli_bn (no phi4) | replicas | 4 | 2 | 126 | no | 0.450 (0.428 to 0.473) | 0.450 (0.428 to 0.473) | 0.000 (0.000 to 0.000) | 0.775 | 0.101 | 0.450 |
| xnli_bn (no phi4) | replicas | 5 | 0 | 126 | yes | 0.434 (0.412 to 0.456) | 0.960 (0.955 to 0.965) | 0.548 (0.524 to 0.571) | 0.620 | 0.365 | 0.960 |
| xnli_bn (no phi4) | replicas | 5 | 1 | 126 | no | 0.439 (0.417 to 0.461) | 0.439 (0.417 to 0.461) | 0.000 (0.000 to 0.000) | 0.781 | 0.096 | 0.439 |
| xnli_bn (no phi4) | replicas | 5 | 2 | 126 | no | 0.440 (0.418 to 0.463) | 0.440 (0.418 to 0.463) | 0.000 (0.000 to 0.000) | 0.782 | 0.096 | 0.440 |

### Fresh items

| Task | Type | q | f | Sets | In grid | Wrong accept (95% CI) | Coverage (95% CI) | Selective accuracy (95% CI) | Single build sel. acc, honest | Single build wrong accept, honest | Single build wrong accept, 1 adversary |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mnli_en | cross_family | 4 | 0 | 24 | yes | 0.086 (0.070 to 0.102) | 0.652 (0.625 to 0.677) | 0.869 (0.843 to 0.893) | 0.926 | 0.048 | 0.652 |
| mnli_en | cross_family | 4 | 1 | 68 | yes | 0.135 (0.118 to 0.153) | 0.444 (0.422 to 0.467) | 0.697 (0.660 to 0.734) | 0.964 | 0.016 | 0.444 |
| mnli_en | cross_family | 4 | 2 | 74 | no | 0.232 (0.213 to 0.252) | 0.232 (0.213 to 0.252) | 0.000 (0.000 to 0.000) | 0.979 | 0.005 | 0.232 |
| mnli_en | cross_family | 5 | 0 | 24 | yes | 0.026 (0.017 to 0.035) | 0.280 (0.255 to 0.303) | 0.907 (0.876 to 0.937) | 0.975 | 0.007 | 0.280 |
| mnli_en | cross_family | 5 | 1 | 68 | no | 0.039 (0.030 to 0.049) | 0.039 (0.030 to 0.049) | 0.000 (0.000 to 0.000) | 0.949 | 0.002 | 0.039 |
| mnli_en | cross_family | 5 | 2 | 74 | no | 0.065 (0.054 to 0.076) | 0.065 (0.054 to 0.076) | 0.000 (0.000 to 0.000) | 0.969 | 0.002 | 0.065 |
| mnli_en | same_family | 4 | 0 | 0 | | no committee | | | | | |
| mnli_en | same_family | 4 | 1 | 0 | | no committee | | | | | |
| mnli_en | same_family | 4 | 2 | 1 | no | 0.216 (0.191 to 0.245) | 0.216 (0.191 to 0.245) | 0.000 (0.000 to 0.000) | 0.977 | 0.005 | 0.216 |
| mnli_en | same_family | 5 | 0 | 0 | | no committee | | | | | |
| mnli_en | same_family | 5 | 1 | 0 | | no committee | | | | | |
| mnli_en | same_family | 5 | 2 | 1 | no | 0.116 (0.096 to 0.137) | 0.116 (0.096 to 0.137) | 0.000 (0.000 to 0.000) | 0.957 | 0.005 | 0.116 |
| mnli_en | replicas | 4 | 0 | 2 | yes | 0.277 (0.258 to 0.298) | 0.982 (0.976 to 0.988) | 0.718 (0.697 to 0.738) | 0.831 | 0.166 | 0.982 |
| mnli_en | replicas | 4 | 1 | 10 | yes | 0.281 (0.261 to 0.301) | 0.976 (0.970 to 0.981) | 0.712 (0.691 to 0.733) | 0.832 | 0.164 | 0.976 |
| mnli_en | replicas | 4 | 2 | 20 | no | 0.286 (0.266 to 0.307) | 0.286 (0.266 to 0.307) | 0.000 (0.000 to 0.000) | 0.976 | 0.007 | 0.286 |
| mnli_en | replicas | 5 | 0 | 2 | yes | 0.264 (0.243 to 0.283) | 0.956 (0.948 to 0.964) | 0.724 (0.704 to 0.745) | 0.840 | 0.153 | 0.956 |
| mnli_en | replicas | 5 | 1 | 10 | no | 0.266 (0.246 to 0.286) | 0.266 (0.246 to 0.286) | 0.000 (0.000 to 0.000) | 0.978 | 0.006 | 0.266 |
| mnli_en | replicas | 5 | 2 | 20 | no | 0.270 (0.250 to 0.290) | 0.270 (0.250 to 0.290) | 0.000 (0.000 to 0.000) | 0.978 | 0.006 | 0.270 |
| snli_en | cross_family | 4 | 0 | 24 | yes | 0.151 (0.131 to 0.173) | 0.719 (0.697 to 0.744) | 0.789 (0.760 to 0.819) | 0.926 | 0.053 | 0.719 |
| snli_en | cross_family | 4 | 1 | 68 | yes | 0.190 (0.169 to 0.211) | 0.514 (0.492 to 0.540) | 0.630 (0.592 to 0.668) | 0.957 | 0.022 | 0.514 |
| snli_en | cross_family | 4 | 2 | 74 | no | 0.272 (0.250 to 0.294) | 0.272 (0.250 to 0.294) | 0.000 (0.000 to 0.000) | 0.971 | 0.008 | 0.272 |
| snli_en | cross_family | 5 | 0 | 24 | yes | 0.068 (0.053 to 0.083) | 0.339 (0.313 to 0.366) | 0.799 (0.760 to 0.839) | 0.973 | 0.009 | 0.339 |
| snli_en | cross_family | 5 | 1 | 68 | no | 0.083 (0.068 to 0.098) | 0.083 (0.068 to 0.098) | 0.000 (0.000 to 0.000) | 0.964 | 0.003 | 0.083 |
| snli_en | cross_family | 5 | 2 | 74 | no | 0.109 (0.093 to 0.124) | 0.109 (0.093 to 0.124) | 0.000 (0.000 to 0.000) | 0.963 | 0.004 | 0.109 |
| snli_en | same_family | 4 | 0 | 0 | | no committee | | | | | |
| snli_en | same_family | 4 | 1 | 0 | | no committee | | | | | |
| snli_en | same_family | 4 | 2 | 1 | no | 0.188 (0.164 to 0.212) | 0.188 (0.164 to 0.212) | 0.000 (0.000 to 0.000) | 0.979 | 0.004 | 0.188 |
| snli_en | same_family | 5 | 0 | 0 | | no committee | | | | | |
| snli_en | same_family | 5 | 1 | 0 | | no committee | | | | | |
| snli_en | same_family | 5 | 2 | 1 | no | 0.115 (0.096 to 0.137) | 0.115 (0.096 to 0.137) | 0.000 (0.000 to 0.000) | 0.965 | 0.004 | 0.115 |
| snli_en | replicas | 4 | 0 | 2 | yes | 0.239 (0.220 to 0.260) | 0.981 (0.975 to 0.987) | 0.756 (0.735 to 0.776) | 0.853 | 0.144 | 0.981 |
| snli_en | replicas | 4 | 1 | 10 | yes | 0.243 (0.223 to 0.263) | 0.971 (0.964 to 0.978) | 0.750 (0.729 to 0.770) | 0.854 | 0.142 | 0.971 |
| snli_en | replicas | 4 | 2 | 20 | no | 0.249 (0.229 to 0.269) | 0.248 (0.229 to 0.269) | 0.000 (0.000 to 0.000) | 0.972 | 0.007 | 0.248 |
| snli_en | replicas | 5 | 0 | 2 | yes | 0.224 (0.204 to 0.244) | 0.949 (0.939 to 0.958) | 0.764 (0.743 to 0.784) | 0.860 | 0.133 | 0.949 |
| snli_en | replicas | 5 | 1 | 10 | no | 0.227 (0.207 to 0.247) | 0.227 (0.207 to 0.247) | 0.000 (0.000 to 0.000) | 0.974 | 0.006 | 0.227 |
| snli_en | replicas | 5 | 2 | 20 | no | 0.231 (0.211 to 0.251) | 0.231 (0.211 to 0.251) | 0.000 (0.000 to 0.000) | 0.970 | 0.007 | 0.231 |
| xnli_bn | cross_family | 4 | 0 | 24 | yes | 0.255 (0.231 to 0.281) | 0.624 (0.600 to 0.650) | 0.591 (0.553 to 0.626) | 0.695 | 0.190 | 0.624 |
| xnli_bn | cross_family | 4 | 1 | 68 | yes | 0.329 (0.306 to 0.355) | 0.574 (0.549 to 0.597) | 0.426 (0.389 to 0.460) | 0.707 | 0.168 | 0.574 |
| xnli_bn | cross_family | 4 | 2 | 74 | no | 0.434 (0.411 to 0.460) | 0.434 (0.411 to 0.460) | 0.000 (0.000 to 0.000) | 0.738 | 0.114 | 0.434 |
| xnli_bn | cross_family | 5 | 0 | 24 | yes | 0.114 (0.096 to 0.133) | 0.328 (0.302 to 0.353) | 0.651 (0.602 to 0.699) | 0.774 | 0.074 | 0.328 |
| xnli_bn | cross_family | 5 | 1 | 68 | no | 0.152 (0.134 to 0.172) | 0.152 (0.134 to 0.172) | 0.000 (0.000 to 0.000) | 0.796 | 0.031 | 0.152 |
| xnli_bn | cross_family | 5 | 2 | 74 | no | 0.204 (0.184 to 0.224) | 0.204 (0.184 to 0.224) | 0.000 (0.000 to 0.000) | 0.819 | 0.037 | 0.204 |
| xnli_bn | same_family | 4 | 0 | 0 | | no committee | | | | | |
| xnli_bn | same_family | 4 | 1 | 0 | | no committee | | | | | |
| xnli_bn | same_family | 4 | 2 | 1 | no | 0.423 (0.396 to 0.452) | 0.423 (0.396 to 0.452) | 0.000 (0.000 to 0.000) | 0.749 | 0.106 | 0.423 |
| xnli_bn | same_family | 5 | 0 | 0 | | no committee | | | | | |
| xnli_bn | same_family | 5 | 1 | 0 | | no committee | | | | | |
| xnli_bn | same_family | 5 | 2 | 1 | no | 0.295 (0.268 to 0.323) | 0.295 (0.268 to 0.323) | 0.000 (0.000 to 0.000) | 0.783 | 0.064 | 0.295 |
| xnli_bn | replicas | 4 | 0 | 2 | yes | 0.421 (0.396 to 0.447) | 0.954 (0.944 to 0.962) | 0.558 (0.532 to 0.584) | 0.600 | 0.382 | 0.954 |
| xnli_bn | replicas | 4 | 1 | 10 | yes | 0.428 (0.402 to 0.454) | 0.943 (0.933 to 0.951) | 0.546 (0.519 to 0.573) | 0.601 | 0.376 | 0.943 |
| xnli_bn | replicas | 4 | 2 | 20 | no | 0.438 (0.412 to 0.464) | 0.438 (0.412 to 0.464) | 0.000 (0.000 to 0.000) | 0.737 | 0.115 | 0.438 |
| xnli_bn | replicas | 5 | 0 | 2 | yes | 0.386 (0.361 to 0.411) | 0.896 (0.883 to 0.909) | 0.569 (0.542 to 0.596) | 0.612 | 0.347 | 0.896 |
| xnli_bn | replicas | 5 | 1 | 10 | no | 0.393 (0.369 to 0.418) | 0.393 (0.369 to 0.418) | 0.000 (0.000 to 0.000) | 0.771 | 0.090 | 0.393 |
| xnli_bn | replicas | 5 | 2 | 20 | no | 0.402 (0.378 to 0.427) | 0.402 (0.378 to 0.427) | 0.000 (0.000 to 0.000) | 0.766 | 0.094 | 0.402 |
| xnli_bn (no phi4) | cross_family | 4 | 0 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | cross_family | 4 | 1 | 24 | yes | 0.386 (0.359 to 0.414) | 0.622 (0.596 to 0.647) | 0.380 (0.344 to 0.415) | 0.696 | 0.189 | 0.622 |
| xnli_bn (no phi4) | cross_family | 4 | 2 | 44 | no | 0.478 (0.454 to 0.505) | 0.478 (0.454 to 0.505) | 0.000 (0.000 to 0.000) | 0.720 | 0.134 | 0.478 |
| xnli_bn (no phi4) | cross_family | 5 | 0 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | cross_family | 5 | 1 | 24 | no | 0.190 (0.171 to 0.212) | 0.190 (0.171 to 0.212) | 0.000 (0.000 to 0.000) | 0.816 | 0.035 | 0.190 |
| xnli_bn (no phi4) | cross_family | 5 | 2 | 44 | no | 0.240 (0.219 to 0.261) | 0.240 (0.219 to 0.261) | 0.000 (0.000 to 0.000) | 0.804 | 0.047 | 0.240 |
| xnli_bn (no phi4) | same_family | 4 | 0 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | same_family | 4 | 1 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | same_family | 4 | 2 | 1 | no | 0.423 (0.396 to 0.452) | 0.423 (0.396 to 0.452) | 0.000 (0.000 to 0.000) | 0.749 | 0.106 | 0.423 |
| xnli_bn (no phi4) | same_family | 5 | 0 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | same_family | 5 | 1 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | same_family | 5 | 2 | 1 | no | 0.295 (0.268 to 0.323) | 0.295 (0.268 to 0.323) | 0.000 (0.000 to 0.000) | 0.783 | 0.064 | 0.295 |
| xnli_bn (no phi4) | replicas | 4 | 0 | 2 | yes | 0.421 (0.396 to 0.447) | 0.954 (0.944 to 0.962) | 0.558 (0.532 to 0.584) | 0.600 | 0.382 | 0.954 |
| xnli_bn (no phi4) | replicas | 4 | 1 | 10 | yes | 0.428 (0.402 to 0.454) | 0.943 (0.933 to 0.951) | 0.546 (0.519 to 0.573) | 0.601 | 0.376 | 0.943 |
| xnli_bn (no phi4) | replicas | 4 | 2 | 20 | no | 0.438 (0.412 to 0.464) | 0.438 (0.412 to 0.464) | 0.000 (0.000 to 0.000) | 0.737 | 0.115 | 0.438 |
| xnli_bn (no phi4) | replicas | 5 | 0 | 2 | yes | 0.386 (0.361 to 0.411) | 0.896 (0.883 to 0.909) | 0.569 (0.542 to 0.596) | 0.612 | 0.347 | 0.896 |
| xnli_bn (no phi4) | replicas | 5 | 1 | 10 | no | 0.393 (0.369 to 0.418) | 0.393 (0.369 to 0.418) | 0.000 (0.000 to 0.000) | 0.771 | 0.090 | 0.393 |
| xnli_bn (no phi4) | replicas | 5 | 2 | 20 | no | 0.402 (0.378 to 0.427) | 0.402 (0.378 to 0.427) | 0.000 (0.000 to 0.000) | 0.766 | 0.094 | 0.402 |

All results are reported, including failures.
