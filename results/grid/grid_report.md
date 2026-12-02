# Grid report

Pre-registration: config/preregistration.md (sha256 in results/run_meta/preregistration.sha256). Reference run: Block A (llama.cpp b12835, c1x8192, cache prefix, settings v4, letters-p2, restart instance 2). A parse failure is its own label in flip rates and an error in phi. Intervals: percentile bootstrap over items, 2000 resamples, seed 2027.

## Run inventory and data quality

| Model | Variant | Block | Items | Planned | Complete | Request error rows | Parse failures | Spill | Mean latency s |
|---|---|---|---|---|---|---|---|---|---|
| qwen2.5-7b-q4 | screen | screen | 3000 | 3000 | yes | 0 | 0 | no | 0.1055 |
| qwen2.5-7b-q4 | ref | A | 3000 | 3000 | yes | 0 | 0 | no | 0.1076 |
| qwen2.5-7b-q4 | ollama | B | 3000 | 3000 | yes | 0 | 0 | no | 0.1158 |
| qwen2.5-7b-q4 | restart2 | C | 3000 | 3000 | yes | 0 | 0 | no | 0.1077 |
| qwen2.5-7b-q4 | restart3 | C | 3000 | 3000 | yes | 0 | 0 | no | 0.106 |
| qwen2.5-7b-q4 | restart4 | C | 3000 | 3000 | yes | 0 | 0 | no | 0.1086 |
| qwen2.5-7b-q4 | fa_off | D | 3000 | 3000 | yes | 0 | 0 | no | 0.1139 |
| qwen2.5-7b-q4 | ubatch512 | E | 3000 | 3000 | yes | 0 | 0 | no | 0.1078 |
| qwen2.5-7b-q4 | c1x3072 | F1 | 3000 | 3000 | yes | 0 | 0 | no | 0.1049 |
| qwen2.5-7b-q4 | c4x3072 | F2 | 3000 | 3000 | yes | 0 | 0 | no | 0.3723 |
| qwen2.5-7b-q4 | cpu | G | 900 | 900 | yes | 0 | 0 | no | 1.6173 |
| qwen2.5-7b-q4 | cache_off | H | 3000 | 3000 | yes | 0 | 0 | no | 0.119 |
| qwen2.5-7b-q8 | screen | screen | 3000 | 3000 | yes | 0 | 0 | no | 0.1103 |
| qwen2.5-7b-q8 | ref | A | 3000 | 3000 | yes | 0 | 0 | no | 0.1112 |
| qwen2.5-7b-q8 | ollama | B | 3000 | 3000 | yes | 0 | 0 | no | 0.1211 |
| qwen2.5-14b-q4 | screen | screen | 3000 | 3000 | yes | 0 | 0 | no | 0.2447 |
| qwen2.5-14b-q4 | ref | A | 3000 | 3000 | yes | 0 | 0 | no | 0.243 |
| qwen2.5-14b-q4 | ollama | B | 3000 | 3000 | yes | 0 | 0 | no | 0.2479 |
| qwen2.5-14b-q4 | restart2 | C | 3000 | 3000 | yes | 0 | 0 | no | 0.2428 |
| qwen2.5-14b-q4 | restart3 | C | 3000 | 3000 | yes | 0 | 0 | no | 0.2426 |
| qwen2.5-14b-q4 | restart4 | C | 3000 | 3000 | yes | 0 | 0 | no | 0.2429 |
| qwen2.5-14b-q4 | fa_off | D | 3000 | 3000 | yes | 0 | 0 | no | 0.2914 |
| qwen2.5-14b-q4 | ubatch512 | E | 3000 | 3000 | yes | 0 | 0 | no | 0.2427 |
| qwen2.5-14b-q4 | c1x3072 | F1 | 3000 | 3000 | yes | 0 | 0 | no | 0.2433 |
| qwen2.5-14b-q4 | c4x3072 | F2 | 3000 | 3000 | yes | 0 | 0 | no | 0.8294 |
| llama3.1-8b-q4 | screen | screen | 3000 | 3000 | yes | 0 | 40 | no | 0.1386 |
| llama3.1-8b-q4 | ref | A | 3000 | 3000 | yes | 0 | 40 | no | 0.1372 |
| llama3.1-8b-q4 | ollama | B | 3000 | 3000 | yes | 0 | 67 | no | 0.1476 |
| llama3.1-8b-q4 | restart2 | C | 3000 | 3000 | yes | 0 | 40 | no | 0.1371 |
| llama3.1-8b-q4 | restart3 | C | 3000 | 3000 | yes | 0 | 40 | no | 0.1363 |
| llama3.1-8b-q4 | restart4 | C | 3000 | 3000 | yes | 0 | 40 | no | 0.1359 |
| llama3.1-8b-q4 | fa_off | D | 3000 | 3000 | yes | 0 | 32 | no | 0.1479 |
| llama3.1-8b-q4 | ubatch512 | E | 3000 | 3000 | yes | 0 | 40 | no | 0.1367 |
| llama3.1-8b-q4 | c1x3072 | F1 | 3000 | 3000 | yes | 0 | 40 | no | 0.1366 |
| llama3.1-8b-q4 | c4x3072 | F2 | 3000 | 3000 | yes | 0 | 37 | no | 0.4548 |
| llama3.1-8b-q4 | cache_off | H | 3000 | 3000 | yes | 0 | 37 | no | 0.1574 |
| llama3.1-8b-q8 | screen | screen | 3000 | 3000 | yes | 0 | 2 | no | 0.16 |
| llama3.1-8b-q8 | ref | A | 3000 | 3000 | yes | 0 | 2 | no | 0.1575 |
| llama3.1-8b-q8 | ollama | B | 3000 | 3000 | yes | 0 | 2 | no | 0.1682 |
| gemma4-e4b-q4 | screen | screen | 3000 | 3000 | yes | 0 | 0 | no | 0.0808 |
| gemma4-e4b-q4 | ref | A | 3000 | 3000 | yes | 0 | 0 | no | 0.0791 |
| gemma4-e4b-q4 | ollama | B | 3000 | 3000 | yes | 0 | 0 | no | 0.1151 |
| gemma4-e4b-q8 | screen | screen | 3000 | 3000 | yes | 0 | 1 | no | 0.0875 |
| gemma4-e4b-q8 | ref | A | 3000 | 3000 | yes | 0 | 1 | no | 0.089 |
| gemma4-e4b-q8 | ollama | B | 3000 | 3000 | yes | 0 | 1 | no | 0.118 |
| gemma4-e4b-q8 | restart2 | C | 3000 | 3000 | yes | 0 | 1 | no | 0.0882 |
| gemma4-e4b-q8 | restart3 | C | 3000 | 3000 | yes | 0 | 1 | no | 0.0894 |
| gemma4-e4b-q8 | restart4 | C | 3000 | 3000 | yes | 0 | 1 | no | 0.0891 |
| gemma4-e4b-q8 | fa_off | D | 3000 | 3000 | yes | 0 | 1 | no | 0.0927 |
| gemma4-e4b-q8 | ubatch512 | E | 3000 | 3000 | yes | 0 | 1 | no | 0.0895 |
| gemma4-e4b-q8 | c1x3072 | F1 | 3000 | 3000 | yes | 0 | 1 | no | 0.0883 |
| gemma4-e4b-q8 | c4x3072 | F2 | 3000 | 3000 | yes | 0 | 1 | no | 0.2911 |
| mistral-7b-q4 | screen | screen | 3000 | 3000 | yes | 0 | 0 | no | 0.1499 |
| mistral-7b-q4 | ref | A | 3000 | 3000 | yes | 0 | 0 | no | 0.1492 |
| mistral-7b-q4 | ollama | B | 3000 | 3000 | yes | 0 | 0 | no | 0.1561 |
| mistral-7b-q4 | restart2 | C | 3000 | 3000 | yes | 0 | 0 | no | 0.147 |
| mistral-7b-q4 | restart3 | C | 3000 | 3000 | yes | 0 | 0 | no | 0.1479 |
| mistral-7b-q4 | restart4 | C | 3000 | 3000 | yes | 0 | 0 | no | 0.149 |
| mistral-7b-q4 | fa_off | D | 3000 | 3000 | yes | 0 | 0 | no | 0.1593 |
| mistral-7b-q4 | ubatch512 | E | 3000 | 3000 | yes | 0 | 0 | no | 0.1494 |
| mistral-7b-q4 | c1x3072 | F1 | 3000 | 3000 | yes | 0 | 0 | no | 0.149 |
| mistral-7b-q4 | c4x3072 | F2 | 3000 | 3000 | yes | 0 | 0 | no | 0.4778 |
| mistral-7b-q8 | screen | screen | 3000 | 3000 | yes | 0 | 0 | no | 0.1717 |
| mistral-7b-q8 | ref | A | 3000 | 3000 | yes | 0 | 0 | no | 0.1727 |
| mistral-7b-q8 | ollama | B | 3000 | 3000 | yes | 0 | 0 | no | 0.1803 |
| phi4-14b-q4 | screen | screen | 3000 | 3000 | yes | 0 | 272 | no | 0.2675 |
| phi4-14b-q4 | ref | A | 3000 | 3000 | yes | 0 | 272 | no | 0.267 |
| phi4-14b-q4 | ollama | B | 3000 | 3000 | yes | 0 | 277 | no | 0.2711 |

Block wall time (hours): A 1.27, B 1.38, C 2.20, D 0.80, E 0.73, F1 0.73, F2 0.63, G 0.41, H 0.28, I-preflight 0.03, I-dev 0.07, I-screen 0.25, I-A 0.25, I-B 0.25.

CPU arm (Block G): 900 items, mean request latency 1.62 s, wall time per item 1.62 s.

## Block A against the screen run (same flags, restart instances 1 and 2)

| Model | Task | n | Flips | Rate | 95% CI |
|---|---|---|---|---|---|
| qwen2.5-7b-q4 | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| qwen2.5-7b-q4 | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| qwen2.5-7b-q4 | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| qwen2.5-7b-q8 | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| qwen2.5-7b-q8 | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| qwen2.5-7b-q8 | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| qwen2.5-14b-q4 | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| qwen2.5-14b-q4 | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| qwen2.5-14b-q4 | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| llama3.1-8b-q4 | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| llama3.1-8b-q4 | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| llama3.1-8b-q4 | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| llama3.1-8b-q8 | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| llama3.1-8b-q8 | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| llama3.1-8b-q8 | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| gemma4-e4b-q4 | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| gemma4-e4b-q4 | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| gemma4-e4b-q4 | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| gemma4-e4b-q8 | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| gemma4-e4b-q8 | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| gemma4-e4b-q8 | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| mistral-7b-q4 | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| mistral-7b-q4 | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| mistral-7b-q4 | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| mistral-7b-q8 | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| mistral-7b-q8 | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| mistral-7b-q8 | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| phi4-14b-q4 | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| phi4-14b-q4 | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 |
| phi4-14b-q4 | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 |

## Flip rates against the reference, English

| Model | Variant | Block | Task | n | Flips | Rate | 95% CI | G1 variant |
|---|---|---|---|---|---|---|---|---|
| qwen2.5-7b-q4 | ollama | B | mnli_en | 1000 | 19 | 0.0190 | 0.011 to 0.028 | yes |
| qwen2.5-7b-q4 | ollama | B | snli_en | 1000 | 21 | 0.0210 | 0.013 to 0.031 | yes |
| qwen2.5-7b-q4 | restart2 | C | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-7b-q4 | restart2 | C | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-7b-q4 | restart3 | C | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-7b-q4 | restart3 | C | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-7b-q4 | restart4 | C | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-7b-q4 | restart4 | C | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-7b-q4 | fa_off | D | mnli_en | 1000 | 12 | 0.0120 | 0.006 to 0.019 | yes |
| qwen2.5-7b-q4 | fa_off | D | snli_en | 1000 | 10 | 0.0100 | 0.005 to 0.017 | yes |
| qwen2.5-7b-q4 | ubatch512 | E | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | yes |
| qwen2.5-7b-q4 | ubatch512 | E | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | yes |
| qwen2.5-7b-q4 | c1x3072 | F1 | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-7b-q4 | c1x3072 | F1 | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-7b-q4 | c4x3072 | F2 | mnli_en | 1000 | 14 | 0.0140 | 0.008 to 0.022 | yes |
| qwen2.5-7b-q4 | c4x3072 | F2 | snli_en | 1000 | 8 | 0.0080 | 0.003 to 0.014 | yes |
| qwen2.5-7b-q4 | cpu | G | mnli_en | 300 | 5 | 0.0167 | 0.003 to 0.033 | yes |
| qwen2.5-7b-q4 | cpu | G | snli_en | 300 | 6 | 0.0200 | 0.007 to 0.037 | yes |
| qwen2.5-7b-q4 | cache_off | H | mnli_en | 1000 | 7 | 0.0070 | 0.002 to 0.013 | no |
| qwen2.5-7b-q4 | cache_off | H | snli_en | 1000 | 5 | 0.0050 | 0.001 to 0.010 | no |
| qwen2.5-7b-q4 | c4x3072_vs_c1x3072 | F2 vs F1 | mnli_en | 1000 | 14 | 0.0140 | 0.007 to 0.022 | no |
| qwen2.5-7b-q4 | c4x3072_vs_c1x3072 | F2 vs F1 | snli_en | 1000 | 8 | 0.0080 | 0.003 to 0.014 | no |
| qwen2.5-7b-q8 | ollama | B | mnli_en | 1000 | 8 | 0.0080 | 0.003 to 0.014 | yes |
| qwen2.5-7b-q8 | ollama | B | snli_en | 1000 | 6 | 0.0060 | 0.002 to 0.011 | yes |
| qwen2.5-14b-q4 | ollama | B | mnli_en | 1000 | 9 | 0.0090 | 0.004 to 0.015 | yes |
| qwen2.5-14b-q4 | ollama | B | snli_en | 1000 | 15 | 0.0150 | 0.008 to 0.023 | yes |
| qwen2.5-14b-q4 | restart2 | C | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-14b-q4 | restart2 | C | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-14b-q4 | restart3 | C | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-14b-q4 | restart3 | C | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-14b-q4 | restart4 | C | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-14b-q4 | restart4 | C | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-14b-q4 | fa_off | D | mnli_en | 1000 | 6 | 0.0060 | 0.002 to 0.011 | yes |
| qwen2.5-14b-q4 | fa_off | D | snli_en | 1000 | 4 | 0.0040 | 0.001 to 0.008 | yes |
| qwen2.5-14b-q4 | ubatch512 | E | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | yes |
| qwen2.5-14b-q4 | ubatch512 | E | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | yes |
| qwen2.5-14b-q4 | c1x3072 | F1 | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-14b-q4 | c1x3072 | F1 | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-14b-q4 | c4x3072 | F2 | mnli_en | 1000 | 7 | 0.0070 | 0.003 to 0.013 | yes |
| qwen2.5-14b-q4 | c4x3072 | F2 | snli_en | 1000 | 6 | 0.0060 | 0.002 to 0.011 | yes |
| qwen2.5-14b-q4 | c4x3072_vs_c1x3072 | F2 vs F1 | mnli_en | 1000 | 7 | 0.0070 | 0.002 to 0.013 | no |
| qwen2.5-14b-q4 | c4x3072_vs_c1x3072 | F2 vs F1 | snli_en | 1000 | 6 | 0.0060 | 0.002 to 0.011 | no |
| llama3.1-8b-q4 | ollama | B | mnli_en | 1000 | 47 | 0.0470 | 0.034 to 0.061 | yes |
| llama3.1-8b-q4 | ollama | B | snli_en | 1000 | 46 | 0.0460 | 0.033 to 0.060 | yes |
| llama3.1-8b-q4 | restart2 | C | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| llama3.1-8b-q4 | restart2 | C | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| llama3.1-8b-q4 | restart3 | C | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| llama3.1-8b-q4 | restart3 | C | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| llama3.1-8b-q4 | restart4 | C | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| llama3.1-8b-q4 | restart4 | C | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| llama3.1-8b-q4 | fa_off | D | mnli_en | 1000 | 30 | 0.0300 | 0.020 to 0.041 | yes |
| llama3.1-8b-q4 | fa_off | D | snli_en | 1000 | 33 | 0.0330 | 0.023 to 0.044 | yes |
| llama3.1-8b-q4 | ubatch512 | E | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | yes |
| llama3.1-8b-q4 | ubatch512 | E | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | yes |
| llama3.1-8b-q4 | c1x3072 | F1 | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| llama3.1-8b-q4 | c1x3072 | F1 | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| llama3.1-8b-q4 | c4x3072 | F2 | mnli_en | 1000 | 37 | 0.0370 | 0.026 to 0.050 | yes |
| llama3.1-8b-q4 | c4x3072 | F2 | snli_en | 1000 | 27 | 0.0270 | 0.018 to 0.037 | yes |
| llama3.1-8b-q4 | cache_off | H | mnli_en | 1000 | 29 | 0.0290 | 0.019 to 0.039 | no |
| llama3.1-8b-q4 | cache_off | H | snli_en | 1000 | 28 | 0.0280 | 0.018 to 0.039 | no |
| llama3.1-8b-q4 | c4x3072_vs_c1x3072 | F2 vs F1 | mnli_en | 1000 | 37 | 0.0370 | 0.026 to 0.049 | no |
| llama3.1-8b-q4 | c4x3072_vs_c1x3072 | F2 vs F1 | snli_en | 1000 | 27 | 0.0270 | 0.018 to 0.038 | no |
| llama3.1-8b-q8 | ollama | B | mnli_en | 1000 | 20 | 0.0200 | 0.012 to 0.029 | yes |
| llama3.1-8b-q8 | ollama | B | snli_en | 1000 | 29 | 0.0290 | 0.020 to 0.040 | yes |
| gemma4-e4b-q4 | ollama | B | mnli_en | 1000 | 8 | 0.0080 | 0.003 to 0.014 | yes |
| gemma4-e4b-q4 | ollama | B | snli_en | 1000 | 5 | 0.0050 | 0.001 to 0.010 | yes |
| gemma4-e4b-q8 | ollama | B | mnli_en | 1000 | 9 | 0.0090 | 0.004 to 0.015 | yes |
| gemma4-e4b-q8 | ollama | B | snli_en | 1000 | 8 | 0.0080 | 0.003 to 0.014 | yes |
| gemma4-e4b-q8 | restart2 | C | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| gemma4-e4b-q8 | restart2 | C | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| gemma4-e4b-q8 | restart3 | C | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| gemma4-e4b-q8 | restart3 | C | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| gemma4-e4b-q8 | restart4 | C | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| gemma4-e4b-q8 | restart4 | C | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| gemma4-e4b-q8 | fa_off | D | mnli_en | 1000 | 13 | 0.0130 | 0.006 to 0.020 | yes |
| gemma4-e4b-q8 | fa_off | D | snli_en | 1000 | 3 | 0.0030 | 0.000 to 0.007 | yes |
| gemma4-e4b-q8 | ubatch512 | E | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | yes |
| gemma4-e4b-q8 | ubatch512 | E | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | yes |
| gemma4-e4b-q8 | c1x3072 | F1 | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| gemma4-e4b-q8 | c1x3072 | F1 | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| gemma4-e4b-q8 | c4x3072 | F2 | mnli_en | 1000 | 9 | 0.0090 | 0.004 to 0.015 | yes |
| gemma4-e4b-q8 | c4x3072 | F2 | snli_en | 1000 | 4 | 0.0040 | 0.001 to 0.008 | yes |
| gemma4-e4b-q8 | c4x3072_vs_c1x3072 | F2 vs F1 | mnli_en | 1000 | 9 | 0.0090 | 0.004 to 0.015 | no |
| gemma4-e4b-q8 | c4x3072_vs_c1x3072 | F2 vs F1 | snli_en | 1000 | 4 | 0.0040 | 0.001 to 0.008 | no |
| mistral-7b-q4 | ollama | B | mnli_en | 1000 | 29 | 0.0290 | 0.019 to 0.039 | yes |
| mistral-7b-q4 | ollama | B | snli_en | 1000 | 40 | 0.0400 | 0.028 to 0.052 | yes |
| mistral-7b-q4 | restart2 | C | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| mistral-7b-q4 | restart2 | C | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| mistral-7b-q4 | restart3 | C | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| mistral-7b-q4 | restart3 | C | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| mistral-7b-q4 | restart4 | C | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| mistral-7b-q4 | restart4 | C | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| mistral-7b-q4 | fa_off | D | mnli_en | 1000 | 16 | 0.0160 | 0.008 to 0.024 | yes |
| mistral-7b-q4 | fa_off | D | snli_en | 1000 | 26 | 0.0260 | 0.017 to 0.037 | yes |
| mistral-7b-q4 | ubatch512 | E | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | yes |
| mistral-7b-q4 | ubatch512 | E | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | yes |
| mistral-7b-q4 | c1x3072 | F1 | mnli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| mistral-7b-q4 | c1x3072 | F1 | snli_en | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| mistral-7b-q4 | c4x3072 | F2 | mnli_en | 1000 | 12 | 0.0120 | 0.006 to 0.019 | yes |
| mistral-7b-q4 | c4x3072 | F2 | snli_en | 1000 | 21 | 0.0210 | 0.013 to 0.031 | yes |
| mistral-7b-q4 | c4x3072_vs_c1x3072 | F2 vs F1 | mnli_en | 1000 | 12 | 0.0120 | 0.006 to 0.019 | no |
| mistral-7b-q4 | c4x3072_vs_c1x3072 | F2 vs F1 | snli_en | 1000 | 21 | 0.0210 | 0.013 to 0.030 | no |
| mistral-7b-q8 | ollama | B | mnli_en | 1000 | 13 | 0.0130 | 0.007 to 0.020 | yes |
| mistral-7b-q8 | ollama | B | snli_en | 1000 | 9 | 0.0090 | 0.004 to 0.015 | yes |
| phi4-14b-q4 | ollama | B | mnli_en | 1000 | 6 | 0.0060 | 0.002 to 0.011 | yes |
| phi4-14b-q4 | ollama | B | snli_en | 1000 | 7 | 0.0070 | 0.003 to 0.012 | yes |

## Flip rates against the reference, Bangla

| Model | Variant | Block | Task | n | Flips | Rate | 95% CI | G1 variant |
|---|---|---|---|---|---|---|---|---|
| qwen2.5-7b-q4 | ollama | B | xnli_bn | 1000 | 14 | 0.0140 | 0.007 to 0.022 | yes |
| qwen2.5-7b-q4 | restart2 | C | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-7b-q4 | restart3 | C | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-7b-q4 | restart4 | C | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-7b-q4 | fa_off | D | xnli_bn | 1000 | 6 | 0.0060 | 0.002 to 0.011 | yes |
| qwen2.5-7b-q4 | ubatch512 | E | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | yes |
| qwen2.5-7b-q4 | c1x3072 | F1 | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-7b-q4 | c4x3072 | F2 | xnli_bn | 1000 | 4 | 0.0040 | 0.000 to 0.008 | yes |
| qwen2.5-7b-q4 | cpu | G | xnli_bn | 300 | 2 | 0.0067 | 0.000 to 0.017 | yes |
| qwen2.5-7b-q4 | cache_off | H | xnli_bn | 1000 | 4 | 0.0040 | 0.001 to 0.008 | no |
| qwen2.5-7b-q4 | c4x3072_vs_c1x3072 | F2 vs F1 | xnli_bn | 1000 | 4 | 0.0040 | 0.001 to 0.008 | no |
| qwen2.5-7b-q8 | ollama | B | xnli_bn | 1000 | 5 | 0.0050 | 0.001 to 0.010 | yes |
| qwen2.5-14b-q4 | ollama | B | xnli_bn | 1000 | 12 | 0.0120 | 0.006 to 0.019 | yes |
| qwen2.5-14b-q4 | restart2 | C | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-14b-q4 | restart3 | C | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-14b-q4 | restart4 | C | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-14b-q4 | fa_off | D | xnli_bn | 1000 | 9 | 0.0090 | 0.004 to 0.015 | yes |
| qwen2.5-14b-q4 | ubatch512 | E | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | yes |
| qwen2.5-14b-q4 | c1x3072 | F1 | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| qwen2.5-14b-q4 | c4x3072 | F2 | xnli_bn | 1000 | 6 | 0.0060 | 0.002 to 0.011 | yes |
| qwen2.5-14b-q4 | c4x3072_vs_c1x3072 | F2 vs F1 | xnli_bn | 1000 | 6 | 0.0060 | 0.002 to 0.011 | no |
| llama3.1-8b-q4 | ollama | B | xnli_bn | 1000 | 96 | 0.0960 | 0.078 to 0.114 | yes |
| llama3.1-8b-q4 | restart2 | C | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| llama3.1-8b-q4 | restart3 | C | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| llama3.1-8b-q4 | restart4 | C | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| llama3.1-8b-q4 | fa_off | D | xnli_bn | 1000 | 49 | 0.0490 | 0.036 to 0.063 | yes |
| llama3.1-8b-q4 | ubatch512 | E | xnli_bn | 1000 | 1 | 0.0010 | 0.000 to 0.003 | yes |
| llama3.1-8b-q4 | c1x3072 | F1 | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| llama3.1-8b-q4 | c4x3072 | F2 | xnli_bn | 1000 | 52 | 0.0520 | 0.039 to 0.066 | yes |
| llama3.1-8b-q4 | cache_off | H | xnli_bn | 1000 | 60 | 0.0600 | 0.046 to 0.076 | no |
| llama3.1-8b-q4 | c4x3072_vs_c1x3072 | F2 vs F1 | xnli_bn | 1000 | 52 | 0.0520 | 0.039 to 0.066 | no |
| llama3.1-8b-q8 | ollama | B | xnli_bn | 1000 | 13 | 0.0130 | 0.006 to 0.020 | yes |
| gemma4-e4b-q4 | ollama | B | xnli_bn | 1000 | 13 | 0.0130 | 0.006 to 0.021 | yes |
| gemma4-e4b-q8 | ollama | B | xnli_bn | 1000 | 9 | 0.0090 | 0.004 to 0.015 | yes |
| gemma4-e4b-q8 | restart2 | C | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| gemma4-e4b-q8 | restart3 | C | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| gemma4-e4b-q8 | restart4 | C | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| gemma4-e4b-q8 | fa_off | D | xnli_bn | 1000 | 6 | 0.0060 | 0.002 to 0.011 | yes |
| gemma4-e4b-q8 | ubatch512 | E | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | yes |
| gemma4-e4b-q8 | c1x3072 | F1 | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| gemma4-e4b-q8 | c4x3072 | F2 | xnli_bn | 1000 | 10 | 0.0100 | 0.004 to 0.016 | yes |
| gemma4-e4b-q8 | c4x3072_vs_c1x3072 | F2 vs F1 | xnli_bn | 1000 | 10 | 0.0100 | 0.004 to 0.016 | no |
| mistral-7b-q4 | ollama | B | xnli_bn | 1000 | 29 | 0.0290 | 0.019 to 0.040 | yes |
| mistral-7b-q4 | restart2 | C | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| mistral-7b-q4 | restart3 | C | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| mistral-7b-q4 | restart4 | C | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| mistral-7b-q4 | fa_off | D | xnli_bn | 1000 | 12 | 0.0120 | 0.006 to 0.019 | yes |
| mistral-7b-q4 | ubatch512 | E | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | yes |
| mistral-7b-q4 | c1x3072 | F1 | xnli_bn | 1000 | 0 | 0.0000 | 0.000 to 0.000 | no |
| mistral-7b-q4 | c4x3072 | F2 | xnli_bn | 1000 | 11 | 0.0110 | 0.005 to 0.018 | yes |
| mistral-7b-q4 | c4x3072_vs_c1x3072 | F2 vs F1 | xnli_bn | 1000 | 11 | 0.0110 | 0.005 to 0.018 | no |
| mistral-7b-q8 | ollama | B | xnli_bn | 1000 | 3 | 0.0030 | 0.000 to 0.007 | yes |
| phi4-14b-q4 | ollama | B | xnli_bn | 1000 | 46 | 0.0460 | 0.033 to 0.059 | yes |

## Borderline items

Normalized top-letter probability: probability mass of A, B and C among the reference run's top 10 first-token logprobs, normalized over the three letters.

| Set | G1 flips | No letter in top 10 | Share below 0.5 | Below 0.7 | Below 0.9 | All reference items below 0.5 / 0.7 / 0.9 |
|---|---|---|---|---|---|---|
| english | 663 | 0 | 0.3906 | 0.917 | 0.9819 | 0.0452 / 0.1726 / 0.2779 |
| bangla | 408 | 28 | 0.4216 | 0.7672 | 0.8382 | 0.0392 / 0.1701 / 0.316 |
| all | 1071 | 28 | 0.4024 | 0.8599 | 0.9272 | 0.0432 / 0.1718 / 0.2906 |

## Jaccard overlap of flip sets across variants (core builds)

qwen2.5-7b-q4, english:

| Variant A | Variant B | Flips A | Flips B | Both | Jaccard |
|---|---|---|---|---|---|
| c1x3072 | c4x3072 | 0 | 22 | 0 | 0.0 |
| c1x3072 | cache_off | 0 | 12 | 0 | 0.0 |
| c1x3072 | cpu | 0 | 11 | 0 | 0.0 |
| c1x3072 | fa_off | 0 | 22 | 0 | 0.0 |
| c1x3072 | ollama | 0 | 40 | 0 | 0.0 |
| c1x3072 | restart2 | 0 | 0 | 0 | None |
| c1x3072 | restart3 | 0 | 0 | 0 | None |
| c1x3072 | restart4 | 0 | 0 | 0 | None |
| c1x3072 | ubatch512 | 0 | 0 | 0 | None |
| c4x3072 | cache_off | 22 | 12 | 5 | 0.1724 |
| c4x3072 | cpu | 22 | 11 | 5 | 0.1786 |
| c4x3072 | fa_off | 22 | 22 | 8 | 0.2222 |
| c4x3072 | ollama | 22 | 40 | 14 | 0.2917 |
| c4x3072 | restart2 | 22 | 0 | 0 | 0.0 |
| c4x3072 | restart3 | 22 | 0 | 0 | 0.0 |
| c4x3072 | restart4 | 22 | 0 | 0 | 0.0 |
| c4x3072 | ubatch512 | 22 | 0 | 0 | 0.0 |
| cache_off | cpu | 12 | 11 | 2 | 0.0952 |
| cache_off | fa_off | 12 | 22 | 7 | 0.2593 |
| cache_off | ollama | 12 | 40 | 9 | 0.2093 |
| cache_off | restart2 | 12 | 0 | 0 | 0.0 |
| cache_off | restart3 | 12 | 0 | 0 | 0.0 |
| cache_off | restart4 | 12 | 0 | 0 | 0.0 |
| cache_off | ubatch512 | 12 | 0 | 0 | 0.0 |
| cpu | fa_off | 11 | 22 | 2 | 0.0645 |
| cpu | ollama | 11 | 40 | 5 | 0.1087 |
| cpu | restart2 | 11 | 0 | 0 | 0.0 |
| cpu | restart3 | 11 | 0 | 0 | 0.0 |
| cpu | restart4 | 11 | 0 | 0 | 0.0 |
| cpu | ubatch512 | 11 | 0 | 0 | 0.0 |
| fa_off | ollama | 22 | 40 | 13 | 0.2653 |
| fa_off | restart2 | 22 | 0 | 0 | 0.0 |
| fa_off | restart3 | 22 | 0 | 0 | 0.0 |
| fa_off | restart4 | 22 | 0 | 0 | 0.0 |
| fa_off | ubatch512 | 22 | 0 | 0 | 0.0 |
| ollama | restart2 | 40 | 0 | 0 | 0.0 |
| ollama | restart3 | 40 | 0 | 0 | 0.0 |
| ollama | restart4 | 40 | 0 | 0 | 0.0 |
| ollama | ubatch512 | 40 | 0 | 0 | 0.0 |
| restart2 | restart3 | 0 | 0 | 0 | None |
| restart2 | restart4 | 0 | 0 | 0 | None |
| restart2 | ubatch512 | 0 | 0 | 0 | None |
| restart3 | restart4 | 0 | 0 | 0 | None |
| restart3 | ubatch512 | 0 | 0 | 0 | None |
| restart4 | ubatch512 | 0 | 0 | 0 | None |

qwen2.5-7b-q4, bangla:

| Variant A | Variant B | Flips A | Flips B | Both | Jaccard |
|---|---|---|---|---|---|
| c1x3072 | c4x3072 | 0 | 4 | 0 | 0.0 |
| c1x3072 | cache_off | 0 | 4 | 0 | 0.0 |
| c1x3072 | cpu | 0 | 2 | 0 | 0.0 |
| c1x3072 | fa_off | 0 | 6 | 0 | 0.0 |
| c1x3072 | ollama | 0 | 14 | 0 | 0.0 |
| c1x3072 | restart2 | 0 | 0 | 0 | None |
| c1x3072 | restart3 | 0 | 0 | 0 | None |
| c1x3072 | restart4 | 0 | 0 | 0 | None |
| c1x3072 | ubatch512 | 0 | 0 | 0 | None |
| c4x3072 | cache_off | 4 | 4 | 0 | 0.0 |
| c4x3072 | cpu | 4 | 2 | 0 | 0.0 |
| c4x3072 | fa_off | 4 | 6 | 3 | 0.4286 |
| c4x3072 | ollama | 4 | 14 | 0 | 0.0 |
| c4x3072 | restart2 | 4 | 0 | 0 | 0.0 |
| c4x3072 | restart3 | 4 | 0 | 0 | 0.0 |
| c4x3072 | restart4 | 4 | 0 | 0 | 0.0 |
| c4x3072 | ubatch512 | 4 | 0 | 0 | 0.0 |
| cache_off | cpu | 4 | 2 | 0 | 0.0 |
| cache_off | fa_off | 4 | 6 | 1 | 0.1111 |
| cache_off | ollama | 4 | 14 | 2 | 0.125 |
| cache_off | restart2 | 4 | 0 | 0 | 0.0 |
| cache_off | restart3 | 4 | 0 | 0 | 0.0 |
| cache_off | restart4 | 4 | 0 | 0 | 0.0 |
| cache_off | ubatch512 | 4 | 0 | 0 | 0.0 |
| cpu | fa_off | 2 | 6 | 0 | 0.0 |
| cpu | ollama | 2 | 14 | 0 | 0.0 |
| cpu | restart2 | 2 | 0 | 0 | 0.0 |
| cpu | restart3 | 2 | 0 | 0 | 0.0 |
| cpu | restart4 | 2 | 0 | 0 | 0.0 |
| cpu | ubatch512 | 2 | 0 | 0 | 0.0 |
| fa_off | ollama | 6 | 14 | 1 | 0.0526 |
| fa_off | restart2 | 6 | 0 | 0 | 0.0 |
| fa_off | restart3 | 6 | 0 | 0 | 0.0 |
| fa_off | restart4 | 6 | 0 | 0 | 0.0 |
| fa_off | ubatch512 | 6 | 0 | 0 | 0.0 |
| ollama | restart2 | 14 | 0 | 0 | 0.0 |
| ollama | restart3 | 14 | 0 | 0 | 0.0 |
| ollama | restart4 | 14 | 0 | 0 | 0.0 |
| ollama | ubatch512 | 14 | 0 | 0 | 0.0 |
| restart2 | restart3 | 0 | 0 | 0 | None |
| restart2 | restart4 | 0 | 0 | 0 | None |
| restart2 | ubatch512 | 0 | 0 | 0 | None |
| restart3 | restart4 | 0 | 0 | 0 | None |
| restart3 | ubatch512 | 0 | 0 | 0 | None |
| restart4 | ubatch512 | 0 | 0 | 0 | None |

qwen2.5-14b-q4, english:

| Variant A | Variant B | Flips A | Flips B | Both | Jaccard |
|---|---|---|---|---|---|
| c1x3072 | c4x3072 | 0 | 13 | 0 | 0.0 |
| c1x3072 | fa_off | 0 | 10 | 0 | 0.0 |
| c1x3072 | ollama | 0 | 24 | 0 | 0.0 |
| c1x3072 | restart2 | 0 | 0 | 0 | None |
| c1x3072 | restart3 | 0 | 0 | 0 | None |
| c1x3072 | restart4 | 0 | 0 | 0 | None |
| c1x3072 | ubatch512 | 0 | 0 | 0 | None |
| c4x3072 | fa_off | 13 | 10 | 7 | 0.4375 |
| c4x3072 | ollama | 13 | 24 | 9 | 0.3214 |
| c4x3072 | restart2 | 13 | 0 | 0 | 0.0 |
| c4x3072 | restart3 | 13 | 0 | 0 | 0.0 |
| c4x3072 | restart4 | 13 | 0 | 0 | 0.0 |
| c4x3072 | ubatch512 | 13 | 0 | 0 | 0.0 |
| fa_off | ollama | 10 | 24 | 6 | 0.2143 |
| fa_off | restart2 | 10 | 0 | 0 | 0.0 |
| fa_off | restart3 | 10 | 0 | 0 | 0.0 |
| fa_off | restart4 | 10 | 0 | 0 | 0.0 |
| fa_off | ubatch512 | 10 | 0 | 0 | 0.0 |
| ollama | restart2 | 24 | 0 | 0 | 0.0 |
| ollama | restart3 | 24 | 0 | 0 | 0.0 |
| ollama | restart4 | 24 | 0 | 0 | 0.0 |
| ollama | ubatch512 | 24 | 0 | 0 | 0.0 |
| restart2 | restart3 | 0 | 0 | 0 | None |
| restart2 | restart4 | 0 | 0 | 0 | None |
| restart2 | ubatch512 | 0 | 0 | 0 | None |
| restart3 | restart4 | 0 | 0 | 0 | None |
| restart3 | ubatch512 | 0 | 0 | 0 | None |
| restart4 | ubatch512 | 0 | 0 | 0 | None |

qwen2.5-14b-q4, bangla:

| Variant A | Variant B | Flips A | Flips B | Both | Jaccard |
|---|---|---|---|---|---|
| c1x3072 | c4x3072 | 0 | 6 | 0 | 0.0 |
| c1x3072 | fa_off | 0 | 9 | 0 | 0.0 |
| c1x3072 | ollama | 0 | 12 | 0 | 0.0 |
| c1x3072 | restart2 | 0 | 0 | 0 | None |
| c1x3072 | restart3 | 0 | 0 | 0 | None |
| c1x3072 | restart4 | 0 | 0 | 0 | None |
| c1x3072 | ubatch512 | 0 | 0 | 0 | None |
| c4x3072 | fa_off | 6 | 9 | 5 | 0.5 |
| c4x3072 | ollama | 6 | 12 | 2 | 0.125 |
| c4x3072 | restart2 | 6 | 0 | 0 | 0.0 |
| c4x3072 | restart3 | 6 | 0 | 0 | 0.0 |
| c4x3072 | restart4 | 6 | 0 | 0 | 0.0 |
| c4x3072 | ubatch512 | 6 | 0 | 0 | 0.0 |
| fa_off | ollama | 9 | 12 | 3 | 0.1667 |
| fa_off | restart2 | 9 | 0 | 0 | 0.0 |
| fa_off | restart3 | 9 | 0 | 0 | 0.0 |
| fa_off | restart4 | 9 | 0 | 0 | 0.0 |
| fa_off | ubatch512 | 9 | 0 | 0 | 0.0 |
| ollama | restart2 | 12 | 0 | 0 | 0.0 |
| ollama | restart3 | 12 | 0 | 0 | 0.0 |
| ollama | restart4 | 12 | 0 | 0 | 0.0 |
| ollama | ubatch512 | 12 | 0 | 0 | 0.0 |
| restart2 | restart3 | 0 | 0 | 0 | None |
| restart2 | restart4 | 0 | 0 | 0 | None |
| restart2 | ubatch512 | 0 | 0 | 0 | None |
| restart3 | restart4 | 0 | 0 | 0 | None |
| restart3 | ubatch512 | 0 | 0 | 0 | None |
| restart4 | ubatch512 | 0 | 0 | 0 | None |

llama3.1-8b-q4, english:

| Variant A | Variant B | Flips A | Flips B | Both | Jaccard |
|---|---|---|---|---|---|
| c1x3072 | c4x3072 | 0 | 64 | 0 | 0.0 |
| c1x3072 | cache_off | 0 | 57 | 0 | 0.0 |
| c1x3072 | fa_off | 0 | 63 | 0 | 0.0 |
| c1x3072 | ollama | 0 | 93 | 0 | 0.0 |
| c1x3072 | restart2 | 0 | 0 | 0 | None |
| c1x3072 | restart3 | 0 | 0 | 0 | None |
| c1x3072 | restart4 | 0 | 0 | 0 | None |
| c1x3072 | ubatch512 | 0 | 0 | 0 | None |
| c4x3072 | cache_off | 64 | 57 | 37 | 0.4405 |
| c4x3072 | fa_off | 64 | 63 | 33 | 0.3511 |
| c4x3072 | ollama | 64 | 93 | 36 | 0.2975 |
| c4x3072 | restart2 | 64 | 0 | 0 | 0.0 |
| c4x3072 | restart3 | 64 | 0 | 0 | 0.0 |
| c4x3072 | restart4 | 64 | 0 | 0 | 0.0 |
| c4x3072 | ubatch512 | 64 | 0 | 0 | 0.0 |
| cache_off | fa_off | 57 | 63 | 28 | 0.3043 |
| cache_off | ollama | 57 | 93 | 34 | 0.2931 |
| cache_off | restart2 | 57 | 0 | 0 | 0.0 |
| cache_off | restart3 | 57 | 0 | 0 | 0.0 |
| cache_off | restart4 | 57 | 0 | 0 | 0.0 |
| cache_off | ubatch512 | 57 | 0 | 0 | 0.0 |
| fa_off | ollama | 63 | 93 | 32 | 0.2581 |
| fa_off | restart2 | 63 | 0 | 0 | 0.0 |
| fa_off | restart3 | 63 | 0 | 0 | 0.0 |
| fa_off | restart4 | 63 | 0 | 0 | 0.0 |
| fa_off | ubatch512 | 63 | 0 | 0 | 0.0 |
| ollama | restart2 | 93 | 0 | 0 | 0.0 |
| ollama | restart3 | 93 | 0 | 0 | 0.0 |
| ollama | restart4 | 93 | 0 | 0 | 0.0 |
| ollama | ubatch512 | 93 | 0 | 0 | 0.0 |
| restart2 | restart3 | 0 | 0 | 0 | None |
| restart2 | restart4 | 0 | 0 | 0 | None |
| restart2 | ubatch512 | 0 | 0 | 0 | None |
| restart3 | restart4 | 0 | 0 | 0 | None |
| restart3 | ubatch512 | 0 | 0 | 0 | None |
| restart4 | ubatch512 | 0 | 0 | 0 | None |

llama3.1-8b-q4, bangla:

| Variant A | Variant B | Flips A | Flips B | Both | Jaccard |
|---|---|---|---|---|---|
| c1x3072 | c4x3072 | 0 | 52 | 0 | 0.0 |
| c1x3072 | cache_off | 0 | 60 | 0 | 0.0 |
| c1x3072 | fa_off | 0 | 49 | 0 | 0.0 |
| c1x3072 | ollama | 0 | 96 | 0 | 0.0 |
| c1x3072 | restart2 | 0 | 0 | 0 | None |
| c1x3072 | restart3 | 0 | 0 | 0 | None |
| c1x3072 | restart4 | 0 | 0 | 0 | None |
| c1x3072 | ubatch512 | 0 | 1 | 0 | 0.0 |
| c4x3072 | cache_off | 52 | 60 | 34 | 0.4359 |
| c4x3072 | fa_off | 52 | 49 | 23 | 0.2949 |
| c4x3072 | ollama | 52 | 96 | 33 | 0.287 |
| c4x3072 | restart2 | 52 | 0 | 0 | 0.0 |
| c4x3072 | restart3 | 52 | 0 | 0 | 0.0 |
| c4x3072 | restart4 | 52 | 0 | 0 | 0.0 |
| c4x3072 | ubatch512 | 52 | 1 | 1 | 0.0192 |
| cache_off | fa_off | 60 | 49 | 31 | 0.3974 |
| cache_off | ollama | 60 | 96 | 31 | 0.248 |
| cache_off | restart2 | 60 | 0 | 0 | 0.0 |
| cache_off | restart3 | 60 | 0 | 0 | 0.0 |
| cache_off | restart4 | 60 | 0 | 0 | 0.0 |
| cache_off | ubatch512 | 60 | 1 | 1 | 0.0167 |
| fa_off | ollama | 49 | 96 | 22 | 0.1789 |
| fa_off | restart2 | 49 | 0 | 0 | 0.0 |
| fa_off | restart3 | 49 | 0 | 0 | 0.0 |
| fa_off | restart4 | 49 | 0 | 0 | 0.0 |
| fa_off | ubatch512 | 49 | 1 | 0 | 0.0 |
| ollama | restart2 | 96 | 0 | 0 | 0.0 |
| ollama | restart3 | 96 | 0 | 0 | 0.0 |
| ollama | restart4 | 96 | 0 | 0 | 0.0 |
| ollama | ubatch512 | 96 | 1 | 1 | 0.0104 |
| restart2 | restart3 | 0 | 0 | 0 | None |
| restart2 | restart4 | 0 | 0 | 0 | None |
| restart2 | ubatch512 | 0 | 1 | 0 | 0.0 |
| restart3 | restart4 | 0 | 0 | 0 | None |
| restart3 | ubatch512 | 0 | 1 | 0 | 0.0 |
| restart4 | ubatch512 | 0 | 1 | 0 | 0.0 |

gemma4-e4b-q8, english:

| Variant A | Variant B | Flips A | Flips B | Both | Jaccard |
|---|---|---|---|---|---|
| c1x3072 | c4x3072 | 0 | 13 | 0 | 0.0 |
| c1x3072 | fa_off | 0 | 16 | 0 | 0.0 |
| c1x3072 | ollama | 0 | 17 | 0 | 0.0 |
| c1x3072 | restart2 | 0 | 0 | 0 | None |
| c1x3072 | restart3 | 0 | 0 | 0 | None |
| c1x3072 | restart4 | 0 | 0 | 0 | None |
| c1x3072 | ubatch512 | 0 | 0 | 0 | None |
| c4x3072 | fa_off | 13 | 16 | 5 | 0.2083 |
| c4x3072 | ollama | 13 | 17 | 9 | 0.4286 |
| c4x3072 | restart2 | 13 | 0 | 0 | 0.0 |
| c4x3072 | restart3 | 13 | 0 | 0 | 0.0 |
| c4x3072 | restart4 | 13 | 0 | 0 | 0.0 |
| c4x3072 | ubatch512 | 13 | 0 | 0 | 0.0 |
| fa_off | ollama | 16 | 17 | 6 | 0.2222 |
| fa_off | restart2 | 16 | 0 | 0 | 0.0 |
| fa_off | restart3 | 16 | 0 | 0 | 0.0 |
| fa_off | restart4 | 16 | 0 | 0 | 0.0 |
| fa_off | ubatch512 | 16 | 0 | 0 | 0.0 |
| ollama | restart2 | 17 | 0 | 0 | 0.0 |
| ollama | restart3 | 17 | 0 | 0 | 0.0 |
| ollama | restart4 | 17 | 0 | 0 | 0.0 |
| ollama | ubatch512 | 17 | 0 | 0 | 0.0 |
| restart2 | restart3 | 0 | 0 | 0 | None |
| restart2 | restart4 | 0 | 0 | 0 | None |
| restart2 | ubatch512 | 0 | 0 | 0 | None |
| restart3 | restart4 | 0 | 0 | 0 | None |
| restart3 | ubatch512 | 0 | 0 | 0 | None |
| restart4 | ubatch512 | 0 | 0 | 0 | None |

gemma4-e4b-q8, bangla:

| Variant A | Variant B | Flips A | Flips B | Both | Jaccard |
|---|---|---|---|---|---|
| c1x3072 | c4x3072 | 0 | 10 | 0 | 0.0 |
| c1x3072 | fa_off | 0 | 6 | 0 | 0.0 |
| c1x3072 | ollama | 0 | 9 | 0 | 0.0 |
| c1x3072 | restart2 | 0 | 0 | 0 | None |
| c1x3072 | restart3 | 0 | 0 | 0 | None |
| c1x3072 | restart4 | 0 | 0 | 0 | None |
| c1x3072 | ubatch512 | 0 | 0 | 0 | None |
| c4x3072 | fa_off | 10 | 6 | 2 | 0.1429 |
| c4x3072 | ollama | 10 | 9 | 5 | 0.3571 |
| c4x3072 | restart2 | 10 | 0 | 0 | 0.0 |
| c4x3072 | restart3 | 10 | 0 | 0 | 0.0 |
| c4x3072 | restart4 | 10 | 0 | 0 | 0.0 |
| c4x3072 | ubatch512 | 10 | 0 | 0 | 0.0 |
| fa_off | ollama | 6 | 9 | 4 | 0.3636 |
| fa_off | restart2 | 6 | 0 | 0 | 0.0 |
| fa_off | restart3 | 6 | 0 | 0 | 0.0 |
| fa_off | restart4 | 6 | 0 | 0 | 0.0 |
| fa_off | ubatch512 | 6 | 0 | 0 | 0.0 |
| ollama | restart2 | 9 | 0 | 0 | 0.0 |
| ollama | restart3 | 9 | 0 | 0 | 0.0 |
| ollama | restart4 | 9 | 0 | 0 | 0.0 |
| ollama | ubatch512 | 9 | 0 | 0 | 0.0 |
| restart2 | restart3 | 0 | 0 | 0 | None |
| restart2 | restart4 | 0 | 0 | 0 | None |
| restart2 | ubatch512 | 0 | 0 | 0 | None |
| restart3 | restart4 | 0 | 0 | 0 | None |
| restart3 | ubatch512 | 0 | 0 | 0 | None |
| restart4 | ubatch512 | 0 | 0 | 0 | None |

mistral-7b-q4, english:

| Variant A | Variant B | Flips A | Flips B | Both | Jaccard |
|---|---|---|---|---|---|
| c1x3072 | c4x3072 | 0 | 33 | 0 | 0.0 |
| c1x3072 | fa_off | 0 | 42 | 0 | 0.0 |
| c1x3072 | ollama | 0 | 69 | 0 | 0.0 |
| c1x3072 | restart2 | 0 | 0 | 0 | None |
| c1x3072 | restart3 | 0 | 0 | 0 | None |
| c1x3072 | restart4 | 0 | 0 | 0 | None |
| c1x3072 | ubatch512 | 0 | 0 | 0 | None |
| c4x3072 | fa_off | 33 | 42 | 16 | 0.2712 |
| c4x3072 | ollama | 33 | 69 | 14 | 0.1591 |
| c4x3072 | restart2 | 33 | 0 | 0 | 0.0 |
| c4x3072 | restart3 | 33 | 0 | 0 | 0.0 |
| c4x3072 | restart4 | 33 | 0 | 0 | 0.0 |
| c4x3072 | ubatch512 | 33 | 0 | 0 | 0.0 |
| fa_off | ollama | 42 | 69 | 20 | 0.2198 |
| fa_off | restart2 | 42 | 0 | 0 | 0.0 |
| fa_off | restart3 | 42 | 0 | 0 | 0.0 |
| fa_off | restart4 | 42 | 0 | 0 | 0.0 |
| fa_off | ubatch512 | 42 | 0 | 0 | 0.0 |
| ollama | restart2 | 69 | 0 | 0 | 0.0 |
| ollama | restart3 | 69 | 0 | 0 | 0.0 |
| ollama | restart4 | 69 | 0 | 0 | 0.0 |
| ollama | ubatch512 | 69 | 0 | 0 | 0.0 |
| restart2 | restart3 | 0 | 0 | 0 | None |
| restart2 | restart4 | 0 | 0 | 0 | None |
| restart2 | ubatch512 | 0 | 0 | 0 | None |
| restart3 | restart4 | 0 | 0 | 0 | None |
| restart3 | ubatch512 | 0 | 0 | 0 | None |
| restart4 | ubatch512 | 0 | 0 | 0 | None |

mistral-7b-q4, bangla:

| Variant A | Variant B | Flips A | Flips B | Both | Jaccard |
|---|---|---|---|---|---|
| c1x3072 | c4x3072 | 0 | 11 | 0 | 0.0 |
| c1x3072 | fa_off | 0 | 12 | 0 | 0.0 |
| c1x3072 | ollama | 0 | 29 | 0 | 0.0 |
| c1x3072 | restart2 | 0 | 0 | 0 | None |
| c1x3072 | restart3 | 0 | 0 | 0 | None |
| c1x3072 | restart4 | 0 | 0 | 0 | None |
| c1x3072 | ubatch512 | 0 | 0 | 0 | None |
| c4x3072 | fa_off | 11 | 12 | 5 | 0.2778 |
| c4x3072 | ollama | 11 | 29 | 6 | 0.1765 |
| c4x3072 | restart2 | 11 | 0 | 0 | 0.0 |
| c4x3072 | restart3 | 11 | 0 | 0 | 0.0 |
| c4x3072 | restart4 | 11 | 0 | 0 | 0.0 |
| c4x3072 | ubatch512 | 11 | 0 | 0 | 0.0 |
| fa_off | ollama | 12 | 29 | 10 | 0.3226 |
| fa_off | restart2 | 12 | 0 | 0 | 0.0 |
| fa_off | restart3 | 12 | 0 | 0 | 0.0 |
| fa_off | restart4 | 12 | 0 | 0 | 0.0 |
| fa_off | ubatch512 | 12 | 0 | 0 | 0.0 |
| ollama | restart2 | 29 | 0 | 0 | 0.0 |
| ollama | restart3 | 29 | 0 | 0 | 0.0 |
| ollama | restart4 | 29 | 0 | 0 | 0.0 |
| ollama | ubatch512 | 29 | 0 | 0 | 0.0 |
| restart2 | restart3 | 0 | 0 | 0 | None |
| restart2 | restart4 | 0 | 0 | 0 | None |
| restart2 | ubatch512 | 0 | 0 | 0 | None |
| restart3 | restart4 | 0 | 0 | 0 | None |
| restart3 | ubatch512 | 0 | 0 | 0 | None |
| restart4 | ubatch512 | 0 | 0 | 0 | None |

## Replica committees per build (reference, Ollama, flash attention off, ubatch 512, 4-parallel)

Mean over all subsets of size k. Tie rule from config/prompt_selection.json; replicas share one dev accuracy, so ties go to the first replica in the order listed.

| Build | Task | Single ref acc | k | Subsets | Mean plurality acc | Mean phi | n_eff |
|---|---|---|---|---|---|---|---|
| qwen2.5-7b-q4 | mnli_en | 0.750 | 2 | 10 | 0.751 | 0.9642 | 1.0182 |
| qwen2.5-7b-q4 | mnli_en | 0.750 | 3 | 10 | 0.751 | 0.9642 | 1.0245 |
| qwen2.5-7b-q4 | mnli_en | 0.750 | 4 | 5 | 0.751 | 0.9642 | 1.0276 |
| qwen2.5-7b-q4 | mnli_en | 0.750 | 5 | 1 | 0.754 | 0.9642 | 1.0295 |
| qwen2.5-7b-q4 | snli_en | 0.796 | 2 | 10 | 0.799 | 0.9592 | 1.0208 |
| qwen2.5-7b-q4 | snli_en | 0.796 | 3 | 10 | 0.796 | 0.9592 | 1.028 |
| qwen2.5-7b-q4 | snli_en | 0.796 | 4 | 5 | 0.796 | 0.9592 | 1.0316 |
| qwen2.5-7b-q4 | snli_en | 0.796 | 5 | 1 | 0.795 | 0.9592 | 1.0338 |
| qwen2.5-7b-q4 | xnli_bn | 0.557 | 2 | 10 | 0.558 | 0.9842 | 1.008 |
| qwen2.5-7b-q4 | xnli_bn | 0.557 | 3 | 10 | 0.557 | 0.9842 | 1.0106 |
| qwen2.5-7b-q4 | xnli_bn | 0.557 | 4 | 5 | 0.557 | 0.9842 | 1.012 |
| qwen2.5-7b-q4 | xnli_bn | 0.557 | 5 | 1 | 0.557 | 0.9842 | 1.0128 |
| qwen2.5-14b-q4 | mnli_en | 0.833 | 2 | 10 | 0.831 | 0.9787 | 1.0108 |
| qwen2.5-14b-q4 | mnli_en | 0.833 | 3 | 10 | 0.832 | 0.9787 | 1.0144 |
| qwen2.5-14b-q4 | mnli_en | 0.833 | 4 | 5 | 0.832 | 0.9787 | 1.0163 |
| qwen2.5-14b-q4 | mnli_en | 0.833 | 5 | 1 | 0.832 | 0.9787 | 1.0174 |
| qwen2.5-14b-q4 | snli_en | 0.837 | 2 | 10 | 0.839 | 0.9704 | 1.015 |
| qwen2.5-14b-q4 | snli_en | 0.837 | 3 | 10 | 0.839 | 0.9704 | 1.0201 |
| qwen2.5-14b-q4 | snli_en | 0.837 | 4 | 5 | 0.838 | 0.9704 | 1.0227 |
| qwen2.5-14b-q4 | snli_en | 0.837 | 5 | 1 | 0.839 | 0.9704 | 1.0242 |
| qwen2.5-14b-q4 | xnli_bn | 0.614 | 2 | 10 | 0.611 | 0.9816 | 1.0093 |
| qwen2.5-14b-q4 | xnli_bn | 0.614 | 3 | 10 | 0.613 | 0.9816 | 1.0124 |
| qwen2.5-14b-q4 | xnli_bn | 0.614 | 4 | 5 | 0.613 | 0.9816 | 1.014 |
| qwen2.5-14b-q4 | xnli_bn | 0.614 | 5 | 1 | 0.612 | 0.9816 | 1.015 |
| llama3.1-8b-q4 | mnli_en | 0.603 | 2 | 10 | 0.598 | 0.9436 | 1.029 |
| llama3.1-8b-q4 | mnli_en | 0.603 | 3 | 10 | 0.600 | 0.9436 | 1.0391 |
| llama3.1-8b-q4 | mnli_en | 0.603 | 4 | 5 | 0.601 | 0.9436 | 1.0442 |
| llama3.1-8b-q4 | mnli_en | 0.603 | 5 | 1 | 0.598 | 0.9436 | 1.0473 |
| llama3.1-8b-q4 | snli_en | 0.632 | 2 | 10 | 0.630 | 0.9376 | 1.0322 |
| llama3.1-8b-q4 | snli_en | 0.632 | 3 | 10 | 0.629 | 0.9376 | 1.0434 |
| llama3.1-8b-q4 | snli_en | 0.632 | 4 | 5 | 0.631 | 0.9376 | 1.0491 |
| llama3.1-8b-q4 | snli_en | 0.632 | 5 | 1 | 0.630 | 0.9376 | 1.0526 |
| llama3.1-8b-q4 | xnli_bn | 0.511 | 2 | 10 | 0.510 | 0.9169 | 1.0434 |
| llama3.1-8b-q4 | xnli_bn | 0.511 | 3 | 10 | 0.515 | 0.9169 | 1.0587 |
| llama3.1-8b-q4 | xnli_bn | 0.511 | 4 | 5 | 0.517 | 0.9169 | 1.0665 |
| llama3.1-8b-q4 | xnli_bn | 0.511 | 5 | 1 | 0.518 | 0.9169 | 1.0713 |
| gemma4-e4b-q8 | mnli_en | 0.639 | 2 | 10 | 0.639 | 0.9792 | 1.0105 |
| gemma4-e4b-q8 | mnli_en | 0.639 | 3 | 10 | 0.639 | 0.9792 | 1.0141 |
| gemma4-e4b-q8 | mnli_en | 0.639 | 4 | 5 | 0.639 | 0.9792 | 1.0159 |
| gemma4-e4b-q8 | mnli_en | 0.639 | 5 | 1 | 0.640 | 0.9792 | 1.0169 |
| gemma4-e4b-q8 | snli_en | 0.615 | 2 | 10 | 0.614 | 0.9899 | 1.0051 |
| gemma4-e4b-q8 | snli_en | 0.615 | 3 | 10 | 0.614 | 0.9899 | 1.0068 |
| gemma4-e4b-q8 | snli_en | 0.615 | 4 | 5 | 0.614 | 0.9899 | 1.0076 |
| gemma4-e4b-q8 | snli_en | 0.615 | 5 | 1 | 0.614 | 0.9899 | 1.0082 |
| gemma4-e4b-q8 | xnli_bn | 0.599 | 2 | 10 | 0.599 | 0.9838 | 1.0082 |
| gemma4-e4b-q8 | xnli_bn | 0.599 | 3 | 10 | 0.599 | 0.9838 | 1.0109 |
| gemma4-e4b-q8 | xnli_bn | 0.599 | 4 | 5 | 0.599 | 0.9838 | 1.0123 |
| gemma4-e4b-q8 | xnli_bn | 0.599 | 5 | 1 | 0.599 | 0.9838 | 1.0132 |
| mistral-7b-q4 | mnli_en | 0.576 | 2 | 10 | 0.575 | 0.9702 | 1.0151 |
| mistral-7b-q4 | mnli_en | 0.576 | 3 | 10 | 0.577 | 0.9702 | 1.0203 |
| mistral-7b-q4 | mnli_en | 0.576 | 4 | 5 | 0.576 | 0.9702 | 1.0229 |
| mistral-7b-q4 | mnli_en | 0.576 | 5 | 1 | 0.577 | 0.9702 | 1.0245 |
| mistral-7b-q4 | snli_en | 0.550 | 2 | 10 | 0.549 | 0.9467 | 1.0274 |
| mistral-7b-q4 | snli_en | 0.550 | 3 | 10 | 0.550 | 0.9467 | 1.0369 |
| mistral-7b-q4 | snli_en | 0.550 | 4 | 5 | 0.550 | 0.9467 | 1.0417 |
| mistral-7b-q4 | snli_en | 0.550 | 5 | 1 | 0.548 | 0.9467 | 1.0446 |
| mistral-7b-q4 | xnli_bn | 0.390 | 2 | 10 | 0.391 | 0.9782 | 1.011 |
| mistral-7b-q4 | xnli_bn | 0.390 | 3 | 10 | 0.391 | 0.9782 | 1.0148 |
| mistral-7b-q4 | xnli_bn | 0.390 | 4 | 5 | 0.391 | 0.9782 | 1.0166 |
| mistral-7b-q4 | xnli_bn | 0.390 | 5 | 1 | 0.391 | 0.9782 | 1.0178 |

## G1

Operationalization: condition 1: median flip rate over all (model, G1 variant) pairs on the task; condition 2: within each build, mean pairwise error phi over the reference and its G1 variants, each pair on its common items, required for every build; G1 variants: Ollama, flash attention off, ubatch 512, 4-parallel at 3072, CPU.

| Task | Pairs | Median flip rate | Median at most 0.03 | Mean of build mean phi | Builds below 0.90 | Every build at least 0.90 |
|---|---|---|---|---|---|---|
| mnli_en | 26 | 0.0105 | True | 0.9724 | none | True |
| snli_en | 26 | 0.008 | True | 0.9687 | none | True |
| xnli_bn | 26 | 0.009 | True | 0.9729 | none | True |

Condition 1 failed on 0 tasks, condition 2 failed on 0 tasks. G1 verdict: **not refuted**.

Per build mean phi: mnli_en: qwen2.5-7b-q4 0.9587, qwen2.5-7b-q8 0.9827, qwen2.5-14b-q4 0.9787, llama3.1-8b-q4 0.9436, llama3.1-8b-q8 0.9653, gemma4-e4b-q4 0.9832, gemma4-e4b-q8 0.9792, mistral-7b-q4 0.9702, mistral-7b-q8 0.9798, phi4-14b-q4 0.9821; snli_en: qwen2.5-7b-q4 0.9564, qwen2.5-7b-q8 0.9832, qwen2.5-14b-q4 0.9704, llama3.1-8b-q4 0.9376, llama3.1-8b-q8 0.9511, gemma4-e4b-q4 0.9898, gemma4-e4b-q8 0.9899, mistral-7b-q4 0.9467, mistral-7b-q8 0.9818, phi4-14b-q4 0.9803; xnli_bn: qwen2.5-7b-q4 0.9863, qwen2.5-7b-q8 0.9896, qwen2.5-14b-q4 0.9816, llama3.1-8b-q4 0.9169, llama3.1-8b-q8 0.98, gemma4-e4b-q4 0.9732, gemma4-e4b-q8 0.9838, mistral-7b-q4 0.9782, mistral-7b-q8 0.9956, phi4-14b-q4 0.9441.

## G2

| Set | Share of G1 flips below 0.7 | Verdict (at least 0.70) |
|---|---|---|
| english | 0.917 | supported |
| bangla | 0.7672 | supported |
| all | 0.8599 | supported |

## G3

Instances: screen (r0), Block A (r1), Block C (r2 to r4). Share of items where every instance gives the same label.

| Build | Instances | Task | n | All identical | Share | At least 0.995 |
|---|---|---|---|---|---|---|
| qwen2.5-7b-q4 | 5 | mnli_en | 1000 | 1000 | 1.0 | True |
| qwen2.5-7b-q4 | 5 | snli_en | 1000 | 1000 | 1.0 | True |
| qwen2.5-7b-q4 | 5 | xnli_bn | 1000 | 1000 | 1.0 | True |
| qwen2.5-7b-q8 | 2 | mnli_en | 1000 | 1000 | 1.0 | True |
| qwen2.5-7b-q8 | 2 | snli_en | 1000 | 1000 | 1.0 | True |
| qwen2.5-7b-q8 | 2 | xnli_bn | 1000 | 1000 | 1.0 | True |
| qwen2.5-14b-q4 | 5 | mnli_en | 1000 | 1000 | 1.0 | True |
| qwen2.5-14b-q4 | 5 | snli_en | 1000 | 1000 | 1.0 | True |
| qwen2.5-14b-q4 | 5 | xnli_bn | 1000 | 1000 | 1.0 | True |
| llama3.1-8b-q4 | 5 | mnli_en | 1000 | 1000 | 1.0 | True |
| llama3.1-8b-q4 | 5 | snli_en | 1000 | 1000 | 1.0 | True |
| llama3.1-8b-q4 | 5 | xnli_bn | 1000 | 1000 | 1.0 | True |
| llama3.1-8b-q8 | 2 | mnli_en | 1000 | 1000 | 1.0 | True |
| llama3.1-8b-q8 | 2 | snli_en | 1000 | 1000 | 1.0 | True |
| llama3.1-8b-q8 | 2 | xnli_bn | 1000 | 1000 | 1.0 | True |
| gemma4-e4b-q4 | 2 | mnli_en | 1000 | 1000 | 1.0 | True |
| gemma4-e4b-q4 | 2 | snli_en | 1000 | 1000 | 1.0 | True |
| gemma4-e4b-q4 | 2 | xnli_bn | 1000 | 1000 | 1.0 | True |
| gemma4-e4b-q8 | 5 | mnli_en | 1000 | 1000 | 1.0 | True |
| gemma4-e4b-q8 | 5 | snli_en | 1000 | 1000 | 1.0 | True |
| gemma4-e4b-q8 | 5 | xnli_bn | 1000 | 1000 | 1.0 | True |
| mistral-7b-q4 | 5 | mnli_en | 1000 | 1000 | 1.0 | True |
| mistral-7b-q4 | 5 | snli_en | 1000 | 1000 | 1.0 | True |
| mistral-7b-q4 | 5 | xnli_bn | 1000 | 1000 | 1.0 | True |
| mistral-7b-q8 | 2 | mnli_en | 1000 | 1000 | 1.0 | True |
| mistral-7b-q8 | 2 | snli_en | 1000 | 1000 | 1.0 | True |
| mistral-7b-q8 | 2 | xnli_bn | 1000 | 1000 | 1.0 | True |
| phi4-14b-q4 | 2 | mnli_en | 1000 | 1000 | 1.0 | True |
| phi4-14b-q4 | 2 | snli_en | 1000 | 1000 | 1.0 | True |
| phi4-14b-q4 | 2 | xnli_bn | 1000 | 1000 | 1.0 | True |

Cells with 5 instances: 15, meeting the threshold: 15. G3 verdict: **supported**. Ollama restarts: not run; no block in the grid restarts Ollama.

## G4

Replica committee: reference, Ollama, flash attention off, ubatch 512, 4-parallel. The most correlated replica (highest mean phi to the other four) is replaced either by the least correlated infrastructure run not in the committee (screen, restarts, c1x3072, cache off) or by the reference run of each different-family core build; model swap gain is the mean over those builds.

| Build | Task | Replica n_eff | Replaced | Infra replacement | Infra gain | Mean model swap gain | Min model swap gain | Verdict |
|---|---|---|---|---|---|---|---|---|
| qwen2.5-7b-q4 | mnli_en | 1.0295 | ref | cache_off | 0.0018 | 0.3191 | 0.1714 | supported |
| qwen2.5-7b-q4 | snli_en | 1.0338 | ref | c1x3072 | 0.0 | 0.2684 | 0.1862 | supported |
| qwen2.5-7b-q4 | xnli_bn | 1.0128 | ref | cache_off | 0.001 | 0.2068 | 0.1394 | supported |
| qwen2.5-14b-q4 | mnli_en | 1.0174 | ref | c1x3072 | 0.0 | 0.3142 | 0.2295 | supported |
| qwen2.5-14b-q4 | snli_en | 1.0242 | ref | c1x3072 | 0.0 | 0.3092 | 0.2537 | supported |
| qwen2.5-14b-q4 | xnli_bn | 1.015 | ref | c1x3072 | 0.0 | 0.2253 | 0.1874 | supported |
| llama3.1-8b-q4 | mnli_en | 1.0473 | ref | cache_off | 0.0022 | 0.4603 | 0.3857 | supported |
| llama3.1-8b-q4 | snli_en | 1.0526 | ref | cache_off | 0.0042 | 0.3935 | 0.3449 | supported |
| llama3.1-8b-q4 | xnli_bn | 1.0713 | ubatch512 | cache_off | 0.0093 | 0.3159 | 0.3049 | supported |
| gemma4-e4b-q8 | mnli_en | 1.0169 | ref | c1x3072 | 0.0 | 0.3085 | 0.1659 | supported |
| gemma4-e4b-q8 | snli_en | 1.0082 | ref | c1x3072 | 0.0 | 0.2803 | 0.1827 | supported |
| gemma4-e4b-q8 | xnli_bn | 1.0132 | ref | c1x3072 | 0.0 | 0.2189 | 0.1368 | supported |
| mistral-7b-q4 | mnli_en | 1.0245 | ref | c1x3072 | 0.0 | 0.3337 | 0.2779 | supported |
| mistral-7b-q4 | snli_en | 1.0446 | ref | c1x3072 | 0.0 | 0.3162 | 0.272 | supported |
| mistral-7b-q4 | xnli_bn | 1.0178 | ref | c1x3072 | 0.0 | 0.226 | 0.1787 | supported |
