# Bangla confirmation of R4-bn

Confirmatory test pre-registered in config/preregistration_bangla_confirm.md before any run on these items. Frozen files and sha256 (saved 2026-12-02T13:33:22Z):

| File | Saved sha256 | Matches now |
|---|---|---|
| config/preregistration_bangla_confirm.md | ec444cb15e91d8ed2922fc4f5b60f4d6aa803644c5c5fd0a874b353987a04511 | yes |
| harness/r4_bangla.py | f61d87bacec068ccb008c9e0a318e858a80f6064efd8d06c4ea1d65d08085883 | yes |
| config/r4_bangla_fit.json | 9e8f0f75f447b5b7856896475cee1490322c0dcc72cf93e914f7cb3a8d778e59 | yes |

R4-bn reads its correlations, wrong-label distributions and original Bangla accuracies from config/r4_bangla_fit.json; a recompute from the original runs agrees (max abs difference: pairs 0, wrong labels 0, accuracies 0). Frozen R1 to R4 read results/run_meta/r4_fit_mnli.json.

Same grid, composition types, member sets (126 cap, seed 2027), Monte Carlo draws (M = 2000), metric and bootstrap (1000 item resamples, seed 2027) as the confirmation study. Variant A uses accuracies and gold frequencies from these items; variant B uses the original Bangla eval items.

## Items and runs

data/confirm/xnli_bn_2.jsonl: 1000 items from 4895 XNLI Bangla test rows after removing 2001 whose text hash matches an item in data/eval, data/dev or data/confirm (all tasks); seed 2029; labels contradiction 333, entailment 334, neutral 333; overlap 0; duplicates within 0.

| Build | Variant | Items | Complete | Error rows | Parse failures | Spill | Accuracy |
|---|---|---|---|---|---|---|---|
| qwen2.5-7b-q4 | ref | 1000 | yes | 0 | 0 | no | 0.556 |
| qwen2.5-7b-q8 | ref | 1000 | yes | 0 | 0 | no | 0.600 |
| qwen2.5-14b-q4 | ref | 1000 | yes | 0 | 0 | no | 0.609 |
| qwen2.5-14b-q4 | ollama | 1000 | yes | 0 | 0 | no | 0.612 |
| qwen2.5-14b-q4 | fa_off | 1000 | yes | 0 | 0 | no | 0.612 |
| qwen2.5-14b-q4 | ubatch512 | 1000 | yes | 0 | 0 | no | 0.609 |
| qwen2.5-14b-q4 | c4x3072 | 1000 | yes | 0 | 0 | no | 0.611 |
| llama3.1-8b-q4 | ref | 1000 | yes | 0 | 27 | no | 0.530 |
| llama3.1-8b-q4 | ollama | 1000 | yes | 0 | 27 | no | 0.523 |
| llama3.1-8b-q4 | fa_off | 1000 | yes | 0 | 19 | no | 0.537 |
| llama3.1-8b-q4 | ubatch512 | 1000 | yes | 0 | 27 | no | 0.530 |
| llama3.1-8b-q4 | c4x3072 | 1000 | yes | 0 | 23 | no | 0.526 |
| llama3.1-8b-q8 | ref | 1000 | yes | 0 | 4 | no | 0.504 |
| gemma4-e4b-q4 | ref | 1000 | yes | 0 | 0 | no | 0.562 |
| gemma4-e4b-q8 | ref | 1000 | yes | 0 | 0 | no | 0.580 |
| mistral-7b-q4 | ref | 1000 | yes | 0 | 0 | no | 0.395 |
| mistral-7b-q8 | ref | 1000 | yes | 0 | 0 | no | 0.348 |
| phi4-14b-q4 | ref | 1000 | yes | 0 | 251 | no | 0.538 |

## Success

Criterion: R4-bn MAE of P(wrong accept) and P(no quorum) at most 0.05 in both variants, with and without phi4, and below frozen R4 and R1 to R3 in the same variant. Parse failures are abstentions, as in every earlier analysis; parse failures as errors are reported as a secondary row.

| Roster | Parse failures | Variant | R4-bn (95% CI) | R1 | R2 | R3 | R4 | At most 0.05 | Below R1 to R4 | Success | Mixed: R4-bn / R4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| with_phi4 | abstentions | A | 0.0393 (0.0290 to 0.0523) | 0.2875 | 0.2054 | 0.1481 | 0.0663 | yes | yes | yes | 0.0523 / 0.0930 |
| with_phi4 | abstentions | B | 0.0402 (0.0308 to 0.0529) | 0.2874 | 0.2059 | 0.1489 | 0.0683 | yes | yes | yes | 0.0542 / 0.0945 |
| no_phi4 | abstentions | A | 0.0401 (0.0298 to 0.0528) | 0.3103 | 0.2139 | 0.1672 | 0.0870 | yes | yes | yes | 0.0533 / 0.1213 |
| no_phi4 | abstentions | B | 0.0412 (0.0318 to 0.0537) | 0.3102 | 0.2145 | 0.1681 | 0.0892 | yes | yes | yes | 0.0557 / 0.1231 |
| with_phi4 | errors (secondary) | A | 0.0408 (0.0299 to 0.0538) | 0.3077 | 0.2129 | 0.1692 | 0.0861 | yes | yes | yes | 0.0536 / 0.1166 |
| with_phi4 | errors (secondary) | B | 0.0414 (0.0317 to 0.0540) | 0.3076 | 0.2134 | 0.1701 | 0.0882 | yes | yes | yes | 0.0552 / 0.1182 |

Pre-registered criterion over both variants and both rosters (abstentions): success.

## MAE per rule (with 95% CI)

| Roster | Parse failures | Model | Cells | MAE (95% CI) | MAE wrong accept | MAE no quorum |
|---|---|---|---|---|---|---|
| with_phi4 | abstain | R1 A | 94 | 0.2875 (0.2762 to 0.2985) | 0.2167 | 0.3583 |
| with_phi4 | abstain | R2 A | 94 | 0.2054 (0.1995 to 0.2121) | 0.2422 | 0.1686 |
| with_phi4 | abstain | R3 A | 94 | 0.1481 (0.1381 to 0.1596) | 0.1301 | 0.1661 |
| with_phi4 | abstain | R4 A | 94 | 0.0663 (0.0581 to 0.0769) | 0.0509 | 0.0816 |
| with_phi4 | abstain | R4-bn A | 94 | 0.0393 (0.0290 to 0.0523) | 0.0358 | 0.0428 |
| with_phi4 | abstain | R1 B | 94 | 0.2874 (0.2764 to 0.2984) | 0.2164 | 0.3584 |
| with_phi4 | abstain | R2 B | 94 | 0.2059 (0.2000 to 0.2125) | 0.2431 | 0.1687 |
| with_phi4 | abstain | R3 B | 94 | 0.1489 (0.1389 to 0.1595) | 0.1314 | 0.1664 |
| with_phi4 | abstain | R4 B | 94 | 0.0683 (0.0599 to 0.0780) | 0.0542 | 0.0824 |
| with_phi4 | abstain | R4-bn B | 94 | 0.0402 (0.0308 to 0.0529) | 0.0358 | 0.0445 |
| no_phi4 | abstain | R1 A | 86 | 0.3103 (0.2985 to 0.3206) | 0.2377 | 0.3828 |
| no_phi4 | abstain | R2 A | 86 | 0.2139 (0.2081 to 0.2199) | 0.2495 | 0.1783 |
| no_phi4 | abstain | R3 A | 86 | 0.1672 (0.1569 to 0.1785) | 0.1494 | 0.1850 |
| no_phi4 | abstain | R4 A | 86 | 0.0870 (0.0789 to 0.0977) | 0.0694 | 0.1046 |
| no_phi4 | abstain | R4-bn A | 86 | 0.0401 (0.0298 to 0.0528) | 0.0366 | 0.0435 |
| no_phi4 | abstain | R1 B | 86 | 0.3102 (0.2986 to 0.3205) | 0.2376 | 0.3828 |
| no_phi4 | abstain | R2 B | 86 | 0.2145 (0.2087 to 0.2205) | 0.2506 | 0.1783 |
| no_phi4 | abstain | R3 B | 86 | 0.1681 (0.1578 to 0.1783) | 0.1511 | 0.1852 |
| no_phi4 | abstain | R4 B | 86 | 0.0892 (0.0810 to 0.0986) | 0.0731 | 0.1053 |
| no_phi4 | abstain | R4-bn B | 86 | 0.0412 (0.0318 to 0.0537) | 0.0369 | 0.0455 |
| with_phi4 | error | R1 A | 94 | 0.3077 (0.2964 to 0.3183) | 0.2354 | 0.3800 |
| with_phi4 | error | R2 A | 94 | 0.2129 (0.2072 to 0.2189) | 0.2452 | 0.1805 |
| with_phi4 | error | R3 A | 94 | 0.1692 (0.1591 to 0.1807) | 0.1506 | 0.1879 |
| with_phi4 | error | R4 A | 94 | 0.0861 (0.0776 to 0.0968) | 0.0689 | 0.1034 |
| with_phi4 | error | R4-bn A | 94 | 0.0408 (0.0299 to 0.0538) | 0.0372 | 0.0444 |
| with_phi4 | error | R1 B | 94 | 0.3076 (0.2965 to 0.3182) | 0.2351 | 0.3801 |
| with_phi4 | error | R2 B | 94 | 0.2134 (0.2077 to 0.2194) | 0.2462 | 0.1805 |
| with_phi4 | error | R3 B | 94 | 0.1701 (0.1599 to 0.1805) | 0.1520 | 0.1882 |
| with_phi4 | error | R4 B | 94 | 0.0882 (0.0795 to 0.0980) | 0.0722 | 0.1042 |
| with_phi4 | error | R4-bn B | 94 | 0.0414 (0.0317 to 0.0540) | 0.0370 | 0.0458 |

## MAE per composition type, variant A (95% CI)

| Roster | Parse failures | Type | Cells | R1 | R2 | R3 | R4 | R4-bn |
|---|---|---|---|---|---|---|---|---|
| with_phi4 | abstain | replicas | 19 | 0.3614 (0.355 to 0.368) | 0.2031 (0.191 to 0.216) | 0.0981 (0.096 to 0.106) | 0.0086 (0.004 to 0.022) | 0.0138 (0.008 to 0.027) |
| with_phi4 | abstain | same_family | 5 | 0.2227 (0.214 to 0.232) | 0.2057 (0.195 to 0.219) | 0.0744 (0.066 to 0.084) | 0.0165 (0.013 to 0.028) | 0.0128 (0.010 to 0.027) |
| with_phi4 | abstain | cross_family | 19 | 0.1975 (0.186 to 0.209) | 0.2000 (0.193 to 0.208) | 0.1200 (0.108 to 0.132) | 0.0652 (0.055 to 0.076) | 0.0369 (0.026 to 0.051) |
| with_phi4 | abstain | mixed | 51 | 0.2998 (0.285 to 0.315) | 0.2083 (0.201 to 0.216) | 0.1844 (0.170 to 0.199) | 0.0930 (0.079 to 0.108) | 0.0523 (0.038 to 0.068) |
| no_phi4 | abstain | replicas | 19 | 0.3614 (0.355 to 0.368) | 0.2031 (0.191 to 0.216) | 0.0981 (0.096 to 0.106) | 0.0083 (0.004 to 0.022) | 0.0154 (0.008 to 0.029) |
| no_phi4 | abstain | same_family | 5 | 0.2227 (0.214 to 0.232) | 0.2057 (0.195 to 0.219) | 0.0744 (0.066 to 0.084) | 0.0157 (0.011 to 0.028) | 0.0138 (0.010 to 0.026) |
| no_phi4 | abstain | cross_family | 11 | 0.2012 (0.191 to 0.212) | 0.2236 (0.216 to 0.232) | 0.1375 (0.127 to 0.148) | 0.0963 (0.086 to 0.107) | 0.0335 (0.024 to 0.046) |
| no_phi4 | abstain | mixed | 51 | 0.3233 (0.308 to 0.337) | 0.2166 (0.210 to 0.225) | 0.2085 (0.193 to 0.223) | 0.1213 (0.107 to 0.135) | 0.0533 (0.038 to 0.068) |
| with_phi4 | error | replicas | 19 | 0.3614 (0.355 to 0.368) | 0.2031 (0.191 to 0.216) | 0.0981 (0.096 to 0.106) | 0.0086 (0.004 to 0.022) | 0.0138 (0.008 to 0.027) |
| with_phi4 | error | same_family | 5 | 0.2227 (0.214 to 0.232) | 0.2057 (0.195 to 0.219) | 0.0744 (0.066 to 0.084) | 0.0165 (0.013 to 0.028) | 0.0128 (0.010 to 0.027) |
| with_phi4 | error | cross_family | 19 | 0.2344 (0.223 to 0.245) | 0.2175 (0.210 to 0.226) | 0.1593 (0.147 to 0.172) | 0.1001 (0.089 to 0.112) | 0.0407 (0.029 to 0.054) |
| with_phi4 | error | mixed | 51 | 0.3234 (0.309 to 0.337) | 0.2155 (0.209 to 0.223) | 0.2087 (0.194 to 0.223) | 0.1166 (0.102 to 0.131) | 0.0536 (0.039 to 0.068) |

## MAE per composition type, variant B (95% CI)

| Roster | Parse failures | Type | Cells | R1 | R2 | R3 | R4 | R4-bn |
|---|---|---|---|---|---|---|---|---|
| with_phi4 | abstain | replicas | 19 | 0.3606 (0.355 to 0.368) | 0.2051 (0.192 to 0.218) | 0.1023 (0.099 to 0.107) | 0.0137 (0.005 to 0.027) | 0.0114 (0.009 to 0.024) |
| with_phi4 | abstain | same_family | 5 | 0.2225 (0.214 to 0.232) | 0.2057 (0.195 to 0.219) | 0.0743 (0.066 to 0.084) | 0.0160 (0.013 to 0.028) | 0.0124 (0.010 to 0.027) |
| with_phi4 | abstain | cross_family | 19 | 0.1977 (0.186 to 0.210) | 0.2001 (0.193 to 0.208) | 0.1200 (0.108 to 0.132) | 0.0663 (0.056 to 0.077) | 0.0387 (0.027 to 0.053) |
| with_phi4 | abstain | mixed | 51 | 0.2998 (0.285 to 0.315) | 0.2084 (0.201 to 0.216) | 0.1844 (0.170 to 0.199) | 0.0945 (0.081 to 0.109) | 0.0542 (0.040 to 0.069) |
| no_phi4 | abstain | replicas | 19 | 0.3606 (0.355 to 0.368) | 0.2051 (0.192 to 0.218) | 0.1023 (0.099 to 0.107) | 0.0125 (0.005 to 0.025) | 0.0127 (0.009 to 0.025) |
| no_phi4 | abstain | same_family | 5 | 0.2225 (0.214 to 0.232) | 0.2057 (0.195 to 0.219) | 0.0743 (0.066 to 0.084) | 0.0162 (0.012 to 0.028) | 0.0142 (0.011 to 0.026) |
| no_phi4 | abstain | cross_family | 11 | 0.2017 (0.191 to 0.212) | 0.2240 (0.216 to 0.232) | 0.1376 (0.127 to 0.148) | 0.0979 (0.088 to 0.108) | 0.0357 (0.025 to 0.048) |
| no_phi4 | abstain | mixed | 51 | 0.3234 (0.308 to 0.337) | 0.2167 (0.210 to 0.225) | 0.2084 (0.193 to 0.223) | 0.1231 (0.108 to 0.137) | 0.0557 (0.040 to 0.071) |
| with_phi4 | error | replicas | 19 | 0.3606 (0.355 to 0.368) | 0.2051 (0.192 to 0.218) | 0.1023 (0.099 to 0.107) | 0.0137 (0.005 to 0.027) | 0.0114 (0.009 to 0.024) |
| with_phi4 | error | same_family | 5 | 0.2225 (0.214 to 0.232) | 0.2057 (0.195 to 0.219) | 0.0743 (0.066 to 0.084) | 0.0160 (0.013 to 0.028) | 0.0124 (0.010 to 0.027) |
| with_phi4 | error | cross_family | 19 | 0.2346 (0.223 to 0.246) | 0.2177 (0.210 to 0.226) | 0.1593 (0.147 to 0.172) | 0.1014 (0.090 to 0.113) | 0.0418 (0.030 to 0.055) |
| with_phi4 | error | mixed | 51 | 0.3234 (0.309 to 0.337) | 0.2156 (0.209 to 0.223) | 0.2087 (0.194 to 0.223) | 0.1182 (0.104 to 0.132) | 0.0552 (0.040 to 0.070) |

## Safe-quorum statements (empirical)

Smallest (n, q) with P(wrong accept) at most 0.05 and P(no quorum) at most 0.25.

| Roster | Type | f | n with data | Statement | Lowest WA with NQ at most 0.25 |
|---|---|---|---|---|---|
| xnli_bn | replicas | 0 | 3 to 5 | none up to n = 9 | (5, 5): WA 0.3840, NQ 0.0725 |
| xnli_bn | replicas | 1 | 3 to 6 | none up to n = 9 | (6, 5): WA 0.4055, NQ 0.0510 |
| xnli_bn | replicas | 2 | 5 to 7 | none up to n = 9 | (7, 5): WA 0.4180, NQ 0.0385 |
| xnli_bn | replicas | 3 | 7 to 8 | none up to n = 9 | (8, 5): WA 0.4255, NQ 0.0310 |
| xnli_bn | same_family | 0 | 3 to 3 | none up to n = 9 | (3, 3): WA 0.2870, NQ 0.2360 |
| xnli_bn | same_family | 1 | 3 to 4 | none up to n = 9 | (4, 3): WA 0.3990, NQ 0.1240 |
| xnli_bn | same_family | 2 | 5 to 5 | none up to n = 9 | (5, 3): WA 0.5230, NQ 0.0000 |
| xnli_bn | same_family | 3 | none | no committee of this type exists | none |
| xnli_bn | cross_family | 0 | 3 to 5 | none up to n = 9 | (4, 3): WA 0.3147, NQ 0.2492 |
| xnli_bn | cross_family | 1 | 3 to 6 | none up to n = 9 | (6, 4): WA 0.3906, NQ 0.2225 |
| xnli_bn | cross_family | 2 | 5 to 7 | none up to n = 9 | (6, 4): WA 0.5006, NQ 0.2341 |
| xnli_bn | cross_family | 3 | 7 to 8 | none up to n = 9 | (8, 5): WA 0.5549, NQ 0.2107 |
| xnli_bn | mixed | 0 | 3 to 9 | none up to n = 9 | (7, 5): WA 0.3210, NQ 0.2470 |
| xnli_bn | mixed | 1 | 4 to 9 | none up to n = 9 | (9, 6): WA 0.3757, NQ 0.2213 |
| xnli_bn | mixed | 2 | 5 to 9 | none up to n = 9 | (9, 6): WA 0.4202, NQ 0.2407 |
| xnli_bn | mixed | 3 | 7 to 9 | none up to n = 9 | (8, 5): WA 0.5634, NQ 0.1717 |
| xnli_bn (no phi4) | replicas | 0 | 3 to 5 | none up to n = 9 | (5, 5): WA 0.3840, NQ 0.0725 |
| xnli_bn (no phi4) | replicas | 1 | 3 to 6 | none up to n = 9 | (6, 5): WA 0.4055, NQ 0.0510 |
| xnli_bn (no phi4) | replicas | 2 | 5 to 7 | none up to n = 9 | (7, 5): WA 0.4180, NQ 0.0385 |
| xnli_bn (no phi4) | replicas | 3 | 7 to 8 | none up to n = 9 | (8, 5): WA 0.4255, NQ 0.0310 |
| xnli_bn (no phi4) | same_family | 0 | 3 to 3 | none up to n = 9 | (3, 3): WA 0.2870, NQ 0.2360 |
| xnli_bn (no phi4) | same_family | 1 | 3 to 4 | none up to n = 9 | (4, 3): WA 0.3990, NQ 0.1240 |
| xnli_bn (no phi4) | same_family | 2 | 5 to 5 | none up to n = 9 | (5, 3): WA 0.5230, NQ 0.0000 |
| xnli_bn (no phi4) | same_family | 3 | none | no committee of this type exists | none |
| xnli_bn (no phi4) | cross_family | 0 | 3 to 4 | none up to n = 9 | (4, 3): WA 0.3723, NQ 0.1999 |
| xnli_bn (no phi4) | cross_family | 1 | 3 to 5 | none up to n = 9 | (4, 3): WA 0.4602, NQ 0.2354 |
| xnli_bn (no phi4) | cross_family | 2 | 5 to 6 | none up to n = 9 | (6, 4): WA 0.5480, NQ 0.1928 |
| xnli_bn (no phi4) | cross_family | 3 | 7 to 7 | none up to n = 9 | (7, 4): WA 0.7341, NQ 0.0067 |
| xnli_bn (no phi4) | mixed | 0 | 3 to 9 | none up to n = 9 | (7, 5): WA 0.3552, NQ 0.2129 |
| xnli_bn (no phi4) | mixed | 1 | 4 to 9 | none up to n = 9 | (7, 5): WA 0.3964, NQ 0.2409 |
| xnli_bn (no phi4) | mixed | 2 | 5 to 9 | none up to n = 9 | (9, 6): WA 0.4513, NQ 0.2136 |
| xnli_bn (no phi4) | mixed | 3 | 7 to 9 | none up to n = 9 | (9, 6): WA 0.5053, NQ 0.2490 |

## Risk-coverage

| Roster | Type | f | n | q | Coverage (95% CI) | Selective accuracy (95% CI) | Wrong accept (95% CI) |
|---|---|---|---|---|---|---|---|
| xnli_bn | replicas | 0 | 3 | 2 | 0.988 (0.983 to 0.992) | 0.578 (0.554 to 0.603) | 0.417 (0.392 to 0.441) |
| xnli_bn | replicas | 0 | 3 | 3 | 0.945 (0.936 to 0.953) | 0.583 (0.559 to 0.609) | 0.394 (0.369 to 0.417) |
| xnli_bn | replicas | 0 | 5 | 3 | 0.988 (0.983 to 0.993) | 0.577 (0.553 to 0.603) | 0.418 (0.393 to 0.442) |
| xnli_bn | replicas | 0 | 5 | 4 | 0.966 (0.958 to 0.973) | 0.580 (0.556 to 0.606) | 0.406 (0.381 to 0.429) |
| xnli_bn | replicas | 0 | 5 | 5 | 0.927 (0.915 to 0.939) | 0.586 (0.561 to 0.612) | 0.384 (0.359 to 0.408) |
| xnli_bn | replicas | 1 | 3 | 2 | 0.987 (0.982 to 0.992) | 0.565 (0.541 to 0.591) | 0.429 (0.403 to 0.453) |
| xnli_bn | replicas | 1 | 5 | 3 | 0.987 (0.982 to 0.991) | 0.572 (0.548 to 0.597) | 0.422 (0.397 to 0.447) |
| xnli_bn | replicas | 1 | 5 | 4 | 0.957 (0.949 to 0.965) | 0.571 (0.548 to 0.597) | 0.410 (0.386 to 0.434) |
| xnli_bn | same_family | 0 | 3 | 2 | 0.992 (0.986 to 0.997) | 0.598 (0.568 to 0.628) | 0.399 (0.368 to 0.430) |
| xnli_bn | same_family | 0 | 3 | 3 | 0.764 (0.737 to 0.791) | 0.624 (0.589 to 0.658) | 0.287 (0.260 to 0.316) |
| xnli_bn | same_family | 1 | 3 | 2 | 0.997 (0.996 to 0.998) | 0.475 (0.450 to 0.500) | 0.524 (0.499 to 0.549) |
| xnli_bn | cross_family | 0 | 3 | 2 | 0.933 (0.925 to 0.941) | 0.554 (0.526 to 0.581) | 0.416 (0.391 to 0.441) |
| xnli_bn | cross_family | 0 | 3 | 3 | 0.506 (0.484 to 0.528) | 0.611 (0.574 to 0.647) | 0.197 (0.177 to 0.216) |
| xnli_bn | cross_family | 0 | 5 | 3 | 0.899 (0.884 to 0.915) | 0.566 (0.537 to 0.595) | 0.391 (0.363 to 0.418) |
| xnli_bn | cross_family | 0 | 5 | 4 | 0.628 (0.601 to 0.654) | 0.616 (0.580 to 0.652) | 0.241 (0.217 to 0.266) |
| xnli_bn | cross_family | 0 | 5 | 5 | 0.349 (0.323 to 0.376) | 0.672 (0.622 to 0.717) | 0.115 (0.096 to 0.134) |
| xnli_bn | cross_family | 1 | 3 | 2 | 0.973 (0.970 to 0.977) | 0.391 (0.367 to 0.415) | 0.592 (0.569 to 0.616) |
| xnli_bn | cross_family | 1 | 5 | 3 | 0.937 (0.927 to 0.946) | 0.466 (0.436 to 0.495) | 0.501 (0.473 to 0.528) |
| xnli_bn | cross_family | 1 | 5 | 4 | 0.580 (0.556 to 0.604) | 0.457 (0.419 to 0.492) | 0.315 (0.290 to 0.339) |
| xnli_bn | mixed | 0 | 3 | 2 | 0.974 (0.971 to 0.978) | 0.541 (0.516 to 0.568) | 0.447 (0.422 to 0.471) |
| xnli_bn | mixed | 0 | 3 | 3 | 0.611 (0.593 to 0.629) | 0.587 (0.555 to 0.620) | 0.252 (0.231 to 0.274) |
| xnli_bn | mixed | 0 | 5 | 3 | 0.947 (0.940 to 0.955) | 0.551 (0.523 to 0.579) | 0.425 (0.399 to 0.451) |
| xnli_bn | mixed | 0 | 5 | 4 | 0.694 (0.674 to 0.715) | 0.578 (0.546 to 0.611) | 0.293 (0.268 to 0.317) |
| xnli_bn | mixed | 0 | 5 | 5 | 0.420 (0.397 to 0.444) | 0.630 (0.588 to 0.670) | 0.155 (0.137 to 0.175) |
| xnli_bn | mixed | 0 | 7 | 4 | 0.939 (0.929 to 0.949) | 0.552 (0.524 to 0.583) | 0.420 (0.392 to 0.447) |
| xnli_bn | mixed | 0 | 7 | 5 | 0.753 (0.733 to 0.775) | 0.574 (0.541 to 0.606) | 0.321 (0.294 to 0.347) |
| xnli_bn | mixed | 0 | 7 | 6 | 0.559 (0.533 to 0.585) | 0.607 (0.567 to 0.644) | 0.220 (0.197 to 0.244) |
| xnli_bn | mixed | 0 | 7 | 7 | 0.340 (0.314 to 0.365) | 0.661 (0.612 to 0.708) | 0.115 (0.098 to 0.134) |
| xnli_bn | mixed | 0 | 9 | 5 | 0.934 (0.921 to 0.947) | 0.555 (0.526 to 0.587) | 0.415 (0.387 to 0.443) |
| xnli_bn | mixed | 0 | 9 | 6 | 0.794 (0.771 to 0.817) | 0.567 (0.535 to 0.600) | 0.344 (0.316 to 0.372) |
| xnli_bn | mixed | 0 | 9 | 7 | 0.640 (0.613 to 0.667) | 0.593 (0.556 to 0.630) | 0.260 (0.234 to 0.286) |
| xnli_bn | mixed | 0 | 9 | 8 | 0.479 (0.450 to 0.508) | 0.626 (0.582 to 0.668) | 0.179 (0.156 to 0.203) |
| xnli_bn | mixed | 0 | 9 | 9 | 0.294 (0.268 to 0.320) | 0.681 (0.626 to 0.734) | 0.094 (0.077 to 0.113) |
| xnli_bn | mixed | 1 | 5 | 3 | 0.966 (0.961 to 0.970) | 0.468 (0.441 to 0.496) | 0.514 (0.486 to 0.540) |
| xnli_bn | mixed | 1 | 5 | 4 | 0.656 (0.636 to 0.675) | 0.458 (0.425 to 0.492) | 0.355 (0.330 to 0.378) |
| xnli_bn | mixed | 1 | 7 | 4 | 0.951 (0.943 to 0.959) | 0.493 (0.464 to 0.523) | 0.482 (0.454 to 0.509) |
| xnli_bn | mixed | 1 | 7 | 5 | 0.732 (0.710 to 0.753) | 0.498 (0.465 to 0.531) | 0.367 (0.340 to 0.393) |
| xnli_bn | mixed | 1 | 7 | 6 | 0.495 (0.470 to 0.521) | 0.490 (0.448 to 0.529) | 0.253 (0.228 to 0.276) |
| xnli_bn | mixed | 1 | 9 | 5 | 0.944 (0.933 to 0.954) | 0.509 (0.479 to 0.540) | 0.463 (0.434 to 0.492) |
| xnli_bn | mixed | 1 | 9 | 6 | 0.779 (0.757 to 0.800) | 0.518 (0.484 to 0.550) | 0.376 (0.348 to 0.404) |
| xnli_bn | mixed | 1 | 9 | 7 | 0.606 (0.579 to 0.633) | 0.524 (0.486 to 0.562) | 0.288 (0.262 to 0.314) |
| xnli_bn | mixed | 1 | 9 | 8 | 0.409 (0.382 to 0.437) | 0.517 (0.468 to 0.564) | 0.197 (0.174 to 0.222) |
| xnli_bn (no phi4) | replicas | 0 | 3 | 2 | 0.988 (0.983 to 0.992) | 0.578 (0.554 to 0.603) | 0.417 (0.392 to 0.441) |
| xnli_bn (no phi4) | replicas | 0 | 3 | 3 | 0.945 (0.936 to 0.953) | 0.583 (0.559 to 0.609) | 0.394 (0.369 to 0.417) |
| xnli_bn (no phi4) | replicas | 0 | 5 | 3 | 0.988 (0.983 to 0.993) | 0.577 (0.553 to 0.603) | 0.418 (0.393 to 0.442) |
| xnli_bn (no phi4) | replicas | 0 | 5 | 4 | 0.966 (0.958 to 0.973) | 0.580 (0.556 to 0.606) | 0.406 (0.381 to 0.429) |
| xnli_bn (no phi4) | replicas | 0 | 5 | 5 | 0.927 (0.915 to 0.939) | 0.586 (0.561 to 0.612) | 0.384 (0.359 to 0.408) |
| xnli_bn (no phi4) | replicas | 1 | 3 | 2 | 0.987 (0.982 to 0.992) | 0.565 (0.541 to 0.591) | 0.429 (0.403 to 0.453) |
| xnli_bn (no phi4) | replicas | 1 | 5 | 3 | 0.987 (0.982 to 0.991) | 0.572 (0.548 to 0.597) | 0.422 (0.397 to 0.447) |
| xnli_bn (no phi4) | replicas | 1 | 5 | 4 | 0.957 (0.949 to 0.965) | 0.571 (0.548 to 0.597) | 0.410 (0.386 to 0.434) |
| xnli_bn (no phi4) | same_family | 0 | 3 | 2 | 0.992 (0.986 to 0.997) | 0.598 (0.568 to 0.628) | 0.399 (0.368 to 0.430) |
| xnli_bn (no phi4) | same_family | 0 | 3 | 3 | 0.764 (0.737 to 0.791) | 0.624 (0.589 to 0.658) | 0.287 (0.260 to 0.316) |
| xnli_bn (no phi4) | same_family | 1 | 3 | 2 | 0.997 (0.996 to 0.998) | 0.475 (0.450 to 0.500) | 0.524 (0.499 to 0.549) |
| xnli_bn (no phi4) | cross_family | 0 | 3 | 2 | 0.973 (0.967 to 0.978) | 0.527 (0.499 to 0.555) | 0.460 (0.433 to 0.486) |
| xnli_bn (no phi4) | cross_family | 0 | 3 | 3 | 0.533 (0.511 to 0.556) | 0.571 (0.532 to 0.607) | 0.229 (0.207 to 0.251) |
| xnli_bn (no phi4) | cross_family | 1 | 3 | 2 | 0.996 (0.994 to 0.998) | 0.379 (0.355 to 0.404) | 0.618 (0.594 to 0.642) |
| xnli_bn (no phi4) | cross_family | 1 | 5 | 3 | 0.976 (0.970 to 0.982) | 0.438 (0.409 to 0.470) | 0.548 (0.518 to 0.576) |
| xnli_bn (no phi4) | cross_family | 1 | 5 | 4 | 0.631 (0.606 to 0.656) | 0.410 (0.374 to 0.445) | 0.372 (0.345 to 0.398) |
| xnli_bn (no phi4) | mixed | 0 | 3 | 2 | 0.981 (0.977 to 0.984) | 0.537 (0.512 to 0.563) | 0.454 (0.429 to 0.479) |
| xnli_bn (no phi4) | mixed | 0 | 3 | 3 | 0.623 (0.604 to 0.641) | 0.572 (0.539 to 0.606) | 0.266 (0.244 to 0.288) |
| xnli_bn (no phi4) | mixed | 0 | 5 | 3 | 0.972 (0.966 to 0.978) | 0.534 (0.506 to 0.563) | 0.453 (0.424 to 0.480) |
| xnli_bn (no phi4) | mixed | 0 | 5 | 4 | 0.717 (0.697 to 0.739) | 0.555 (0.522 to 0.589) | 0.319 (0.294 to 0.344) |
| xnli_bn (no phi4) | mixed | 0 | 5 | 5 | 0.442 (0.417 to 0.468) | 0.600 (0.555 to 0.640) | 0.177 (0.157 to 0.198) |
| xnli_bn (no phi4) | mixed | 0 | 7 | 4 | 0.971 (0.963 to 0.978) | 0.535 (0.507 to 0.565) | 0.451 (0.421 to 0.479) |
| xnli_bn (no phi4) | mixed | 0 | 7 | 5 | 0.787 (0.767 to 0.808) | 0.549 (0.516 to 0.581) | 0.355 (0.328 to 0.382) |
| xnli_bn (no phi4) | mixed | 0 | 7 | 6 | 0.585 (0.557 to 0.612) | 0.573 (0.532 to 0.612) | 0.250 (0.225 to 0.274) |
| xnli_bn (no phi4) | mixed | 0 | 7 | 7 | 0.371 (0.344 to 0.398) | 0.622 (0.572 to 0.668) | 0.141 (0.121 to 0.162) |
| xnli_bn (no phi4) | mixed | 0 | 9 | 5 | 0.970 (0.959 to 0.980) | 0.540 (0.511 to 0.572) | 0.446 (0.414 to 0.474) |
| xnli_bn (no phi4) | mixed | 0 | 9 | 6 | 0.821 (0.798 to 0.845) | 0.543 (0.510 to 0.577) | 0.375 (0.346 to 0.403) |
| xnli_bn (no phi4) | mixed | 0 | 9 | 7 | 0.680 (0.652 to 0.708) | 0.560 (0.523 to 0.599) | 0.299 (0.271 to 0.326) |
| xnli_bn (no phi4) | mixed | 0 | 9 | 8 | 0.497 (0.466 to 0.527) | 0.590 (0.543 to 0.634) | 0.204 (0.179 to 0.229) |
| xnli_bn (no phi4) | mixed | 0 | 9 | 9 | 0.329 (0.300 to 0.357) | 0.638 (0.582 to 0.690) | 0.119 (0.100 to 0.140) |
| xnli_bn (no phi4) | mixed | 1 | 5 | 3 | 0.981 (0.977 to 0.984) | 0.460 (0.434 to 0.488) | 0.529 (0.502 to 0.555) |
| xnli_bn (no phi4) | mixed | 1 | 5 | 4 | 0.672 (0.652 to 0.691) | 0.446 (0.412 to 0.480) | 0.372 (0.346 to 0.396) |
| xnli_bn (no phi4) | mixed | 1 | 7 | 4 | 0.975 (0.969 to 0.980) | 0.482 (0.453 to 0.511) | 0.505 (0.476 to 0.533) |
| xnli_bn (no phi4) | mixed | 1 | 7 | 5 | 0.759 (0.739 to 0.779) | 0.478 (0.445 to 0.512) | 0.396 (0.368 to 0.423) |
| xnli_bn (no phi4) | mixed | 1 | 7 | 6 | 0.526 (0.500 to 0.551) | 0.468 (0.426 to 0.508) | 0.280 (0.255 to 0.304) |
| xnli_bn (no phi4) | mixed | 1 | 9 | 5 | 0.974 (0.966 to 0.982) | 0.494 (0.463 to 0.524) | 0.493 (0.463 to 0.523) |
| xnli_bn (no phi4) | mixed | 1 | 9 | 6 | 0.809 (0.786 to 0.831) | 0.498 (0.465 to 0.532) | 0.407 (0.377 to 0.434) |
| xnli_bn (no phi4) | mixed | 1 | 9 | 7 | 0.637 (0.610 to 0.665) | 0.491 (0.450 to 0.528) | 0.324 (0.297 to 0.351) |
| xnli_bn (no phi4) | mixed | 1 | 9 | 8 | 0.444 (0.415 to 0.473) | 0.493 (0.445 to 0.540) | 0.225 (0.200 to 0.249) |

Matched coverage: selective accuracy on the upper concave hull of (coverage, P(correct accept)) over n in 3, 5, 7, 9; baseline qwen2.5-14b-q4 reference run with a top-letter probability threshold.

| Roster | Type | f | Max coverage | At 0.5 | At 0.7 | At 0.9 |
|---|---|---|---|---|---|---|
| xnli_bn | replicas | 0 | 0.988 | 0.586 (0.561 to 0.612) | 0.586 (0.561 to 0.612) | 0.586 (0.561 to 0.612) |
| xnli_bn | replicas | 1 | 0.987 | 0.572 (0.548 to 0.597) | 0.572 (0.548 to 0.597) | 0.572 (0.548 to 0.597) |
| xnli_bn | same_family | 0 | 0.992 | 0.624 (0.589 to 0.658) | 0.624 (0.589 to 0.658) | 0.607 (0.576 to 0.638) |
| xnli_bn | same_family | 1 | 0.997 | 0.475 (0.450 to 0.500) | 0.475 (0.450 to 0.500) | 0.475 (0.450 to 0.500) |
| xnli_bn | cross_family | 0 | 0.933 | 0.634 (0.596 to 0.670) | 0.599 (0.565 to 0.632) | 0.566 (0.535 to 0.596) |
| xnli_bn | cross_family | 1 | 0.973 | 0.466 (0.436 to 0.497) | 0.466 (0.436 to 0.495) | 0.466 (0.436 to 0.495) |
| xnli_bn | mixed | 0 | 0.974 | 0.621 (0.579 to 0.661) | 0.583 (0.549 to 0.618) | 0.558 (0.529 to 0.590) |
| xnli_bn | mixed | 1 | 0.966 | 0.524 (0.489 to 0.564) | 0.520 (0.486 to 0.554) | 0.511 (0.481 to 0.542) |
| xnli_bn | baseline qwen2.5-14b-q4 | 0 | 1.000 | 0.722 (0.686 to 0.760) | 0.681 (0.646 to 0.716) | 0.634 (0.602 to 0.664) |
| xnli_bn (no phi4) | replicas | 0 | 0.988 | 0.586 (0.561 to 0.612) | 0.586 (0.561 to 0.612) | 0.586 (0.561 to 0.612) |
| xnli_bn (no phi4) | replicas | 1 | 0.987 | 0.572 (0.548 to 0.597) | 0.572 (0.548 to 0.597) | 0.572 (0.548 to 0.597) |
| xnli_bn (no phi4) | same_family | 0 | 0.992 | 0.624 (0.589 to 0.658) | 0.624 (0.589 to 0.658) | 0.607 (0.576 to 0.638) |
| xnli_bn (no phi4) | same_family | 1 | 0.997 | 0.475 (0.450 to 0.500) | 0.475 (0.450 to 0.500) | 0.475 (0.450 to 0.500) |
| xnli_bn (no phi4) | cross_family | 0 | 0.973 | 0.571 (0.532 to 0.607) | 0.548 (0.515 to 0.580) | 0.531 (0.503 to 0.560) |
| xnli_bn (no phi4) | cross_family | 1 | 0.996 | 0.438 (0.409 to 0.470) | 0.438 (0.409 to 0.470) | 0.438 (0.409 to 0.470) |
| xnli_bn (no phi4) | mixed | 0 | 0.981 | 0.590 (0.554 to 0.634) | 0.562 (0.532 to 0.598) | 0.545 (0.517 to 0.577) |
| xnli_bn (no phi4) | mixed | 1 | 0.981 | 0.498 (0.467 to 0.538) | 0.498 (0.467 to 0.533) | 0.495 (0.464 to 0.527) |
| xnli_bn (no phi4) | baseline qwen2.5-14b-q4 | 0 | 1.000 | 0.722 (0.686 to 0.760) | 0.681 (0.646 to 0.716) | 0.634 (0.602 to 0.664) |

## Price of decentralization, n = 5

Committees of 5 with f adversaries; cells with f greater than n - q are outside the pre-registered grid and marked. Single best build: qwen2.5-14b-q4 thresholded to the committee's coverage; with one adversary controlling it every accepted item is wrong.

| Roster | Type | q | f | Sets | In grid | Wrong accept (95% CI) | Coverage (95% CI) | Selective accuracy (95% CI) | Single build sel. acc, honest | Single build wrong accept, honest | Single build wrong accept, 1 adversary |
|---|---|---|---|---|---|---|---|---|---|---|---|
| xnli_bn | cross_family | 4 | 0 | 24 | yes | 0.241 (0.217 to 0.266) | 0.628 (0.601 to 0.654) | 0.616 (0.580 to 0.652) | 0.696 | 0.191 | 0.628 |
| xnli_bn | cross_family | 4 | 1 | 68 | yes | 0.315 (0.290 to 0.339) | 0.580 (0.556 to 0.604) | 0.457 (0.419 to 0.492) | 0.698 | 0.175 | 0.580 |
| xnli_bn | cross_family | 4 | 2 | 74 | no | 0.416 (0.391 to 0.441) | 0.416 (0.391 to 0.441) | 0.000 (0.000 to 0.000) | 0.750 | 0.104 | 0.416 |
| xnli_bn | cross_family | 5 | 0 | 24 | yes | 0.115 (0.096 to 0.134) | 0.349 (0.323 to 0.376) | 0.672 (0.622 to 0.717) | 0.762 | 0.083 | 0.349 |
| xnli_bn | cross_family | 5 | 1 | 68 | no | 0.148 (0.129 to 0.168) | 0.148 (0.129 to 0.168) | 0.000 (0.000 to 0.000) | 0.804 | 0.029 | 0.148 |
| xnli_bn | cross_family | 5 | 2 | 74 | no | 0.197 (0.177 to 0.216) | 0.197 (0.177 to 0.216) | 0.000 (0.000 to 0.000) | 0.822 | 0.035 | 0.197 |
| xnli_bn | same_family | 4 | 0 | 0 | | no committee | | | | | |
| xnli_bn | same_family | 4 | 1 | 0 | | no committee | | | | | |
| xnli_bn | same_family | 4 | 2 | 1 | no | 0.399 (0.368 to 0.430) | 0.399 (0.368 to 0.430) | 0.000 (0.000 to 0.000) | 0.752 | 0.099 | 0.399 |
| xnli_bn | same_family | 5 | 0 | 0 | | no committee | | | | | |
| xnli_bn | same_family | 5 | 1 | 0 | | no committee | | | | | |
| xnli_bn | same_family | 5 | 2 | 1 | no | 0.287 (0.260 to 0.316) | 0.287 (0.260 to 0.316) | 0.000 (0.000 to 0.000) | 0.805 | 0.056 | 0.287 |
| xnli_bn | replicas | 4 | 0 | 2 | yes | 0.406 (0.381 to 0.429) | 0.966 (0.958 to 0.973) | 0.580 (0.556 to 0.606) | 0.618 | 0.368 | 0.966 |
| xnli_bn | replicas | 4 | 1 | 10 | yes | 0.410 (0.386 to 0.434) | 0.957 (0.949 to 0.965) | 0.571 (0.548 to 0.597) | 0.622 | 0.362 | 0.957 |
| xnli_bn | replicas | 4 | 2 | 20 | no | 0.417 (0.392 to 0.441) | 0.417 (0.392 to 0.441) | 0.000 (0.000 to 0.000) | 0.750 | 0.104 | 0.417 |
| xnli_bn | replicas | 5 | 0 | 2 | yes | 0.384 (0.359 to 0.408) | 0.927 (0.915 to 0.939) | 0.586 (0.561 to 0.612) | 0.629 | 0.344 | 0.927 |
| xnli_bn | replicas | 5 | 1 | 10 | no | 0.388 (0.364 to 0.412) | 0.388 (0.364 to 0.412) | 0.000 (0.000 to 0.000) | 0.753 | 0.096 | 0.388 |
| xnli_bn | replicas | 5 | 2 | 20 | no | 0.394 (0.369 to 0.417) | 0.394 (0.369 to 0.417) | 0.000 (0.000 to 0.000) | 0.756 | 0.096 | 0.394 |
| xnli_bn (no phi4) | cross_family | 4 | 0 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | cross_family | 4 | 1 | 24 | yes | 0.372 (0.345 to 0.398) | 0.631 (0.606 to 0.656) | 0.410 (0.374 to 0.445) | 0.697 | 0.192 | 0.631 |
| xnli_bn (no phi4) | cross_family | 4 | 2 | 44 | no | 0.460 (0.433 to 0.486) | 0.460 (0.433 to 0.486) | 0.000 (0.000 to 0.000) | 0.731 | 0.124 | 0.460 |
| xnli_bn (no phi4) | cross_family | 5 | 0 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | cross_family | 5 | 1 | 24 | no | 0.180 (0.159 to 0.201) | 0.180 (0.159 to 0.201) | 0.000 (0.000 to 0.000) | 0.822 | 0.032 | 0.180 |
| xnli_bn (no phi4) | cross_family | 5 | 2 | 44 | no | 0.229 (0.207 to 0.251) | 0.229 (0.207 to 0.251) | 0.000 (0.000 to 0.000) | 0.817 | 0.042 | 0.229 |
| xnli_bn (no phi4) | same_family | 4 | 0 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | same_family | 4 | 1 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | same_family | 4 | 2 | 1 | no | 0.399 (0.368 to 0.430) | 0.399 (0.368 to 0.430) | 0.000 (0.000 to 0.000) | 0.752 | 0.099 | 0.399 |
| xnli_bn (no phi4) | same_family | 5 | 0 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | same_family | 5 | 1 | 0 | | no committee | | | | | |
| xnli_bn (no phi4) | same_family | 5 | 2 | 1 | no | 0.287 (0.260 to 0.316) | 0.287 (0.260 to 0.316) | 0.000 (0.000 to 0.000) | 0.805 | 0.056 | 0.287 |
| xnli_bn (no phi4) | replicas | 4 | 0 | 2 | yes | 0.406 (0.381 to 0.429) | 0.966 (0.958 to 0.973) | 0.580 (0.556 to 0.606) | 0.618 | 0.368 | 0.966 |
| xnli_bn (no phi4) | replicas | 4 | 1 | 10 | yes | 0.410 (0.386 to 0.434) | 0.957 (0.949 to 0.965) | 0.571 (0.548 to 0.597) | 0.622 | 0.362 | 0.957 |
| xnli_bn (no phi4) | replicas | 4 | 2 | 20 | no | 0.417 (0.392 to 0.441) | 0.417 (0.392 to 0.441) | 0.000 (0.000 to 0.000) | 0.750 | 0.104 | 0.417 |
| xnli_bn (no phi4) | replicas | 5 | 0 | 2 | yes | 0.384 (0.359 to 0.408) | 0.927 (0.915 to 0.939) | 0.586 (0.561 to 0.612) | 0.629 | 0.344 | 0.927 |
| xnli_bn (no phi4) | replicas | 5 | 1 | 10 | no | 0.388 (0.364 to 0.412) | 0.388 (0.364 to 0.412) | 0.000 (0.000 to 0.000) | 0.753 | 0.096 | 0.388 |
| xnli_bn (no phi4) | replicas | 5 | 2 | 20 | no | 0.394 (0.369 to 0.417) | 0.394 (0.369 to 0.417) | 0.000 (0.000 to 0.000) | 0.756 | 0.096 | 0.394 |

Secondary: 251 phi4 parse failures recoded as votes for the wrong label with the most votes among the other 9 reference builds (ties C, A, B); R4-bn then uses the frozen recoded phi4 wrong-label distribution from the fit file.

All results are reported, including failures.
