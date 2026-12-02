# Accuracy screen

llama.cpp b12835, RTX 3060, one request at a time, 8192 context, cache prefix, settings v4, letters-p2, 1,000 items per task.
Floor: lower bound of the 95 percent Wilson interval above 0.334. `*` marks a model below the floor on that task.
GmA-Q4 and GmB-Q8 are two different Gemma 4 E4B builds, not a quantization pair.

## Runs and VRAM check

| Model | Items | Layers on GPU | CUDA0 needed MiB | Dedicated MiB | Host model buffer MiB | Spill | Request errors |
|---|---|---|---|---|---|---|---|
| qwen2.5-7b-q4 | 3000 | 29/29 | 4910 | 5030 | 292 | no | 0 |
| qwen2.5-7b-q8 | 3000 | 29/29 | 7908 | 8026 | 552 | no | 0 |
| qwen2.5-14b-q4 | 3000 | 49/49 | 9942 | 10066 | 418 | no | 0 |
| llama3.1-8b-q4 | 3000 | 33/33 | 5676 | 5794 | 282 | no | 0 |
| llama3.1-8b-q8 | 3000 | 33/33 | 8877 | 8996 | 532 | no | 0 |
| gemma4-e4b-q4 | 3000 | 43/43 | 3442 | 3568 | 2730 | no | 0 |
| gemma4-e4b-q8 | 3000 | 43/43 | 5211 | 5340 | 3536 | no | 0 |
| mistral-7b-q4 | 3000 | 33/33 | 5370 | 5487 | 72 | no | 0 |
| mistral-7b-q8 | 3000 | 33/33 | 8481 | 8599 | 136 | no | 0 |

## Accuracy per model and task

| Model | Task | Accuracy | 95% CI | Clears floor | Entailment | Neutral | Contradiction | Parse failures |
|---|---|---|---|---|---|---|---|---|
| qwen2.5-7b-q4 | mnli_en | 0.750 | 0.722 to 0.776 | yes | 251 | 549 | 200 | 0 |
| qwen2.5-7b-q8 | mnli_en | 0.778 | 0.751 to 0.803 | yes | 245 | 516 | 239 | 0 |
| qwen2.5-14b-q4 | mnli_en | 0.833 | 0.809 to 0.855 | yes | 267 | 457 | 276 | 0 |
| llama3.1-8b-q4 | mnli_en | 0.603 | 0.572 to 0.633 | yes | 462 | 179 | 359 | 0 |
| llama3.1-8b-q8 | mnli_en | 0.574 | 0.543 to 0.604 | yes | 128 | 344 | 528 | 0 |
| gemma4-e4b-q4 | mnli_en | 0.611 | 0.580 to 0.641 | yes | 223 | 678 | 99 | 0 |
| gemma4-e4b-q8 | mnli_en | 0.639 | 0.609 to 0.668 | yes | 255 | 634 | 110 | 1 |
| mistral-7b-q4 | mnli_en | 0.576 | 0.545 to 0.606 | yes | 88 | 482 | 430 | 0 |
| mistral-7b-q8 | mnli_en | 0.556 | 0.525 to 0.587 | yes | 66 | 664 | 270 | 0 |
| qwen2.5-7b-q4 | snli_en | 0.796 | 0.770 to 0.820 | yes | 307 | 505 | 188 | 0 |
| qwen2.5-7b-q8 | snli_en | 0.817 | 0.792 to 0.840 | yes | 299 | 484 | 217 | 0 |
| qwen2.5-14b-q4 | snli_en | 0.837 | 0.813 to 0.859 | yes | 295 | 453 | 252 | 0 |
| llama3.1-8b-q4 | snli_en | 0.632 | 0.602 to 0.661 | yes | 463 | 289 | 248 | 0 |
| llama3.1-8b-q8 | snli_en | 0.585 | 0.554 to 0.615 | yes | 108 | 572 | 320 | 0 |
| gemma4-e4b-q4 | snli_en | 0.574 | 0.543 to 0.604 | yes | 256 | 732 | 12 | 0 |
| gemma4-e4b-q8 | snli_en | 0.615 | 0.584 to 0.645 | yes | 297 | 685 | 18 | 0 |
| mistral-7b-q4 | snli_en | 0.550 | 0.519 to 0.581 | yes | 132 | 708 | 160 | 0 |
| mistral-7b-q8 | snli_en | 0.444 | 0.413 to 0.475 | yes | 67 | 868 | 65 | 0 |
| qwen2.5-7b-q4 | xnli_bn | 0.557 | 0.526 to 0.588 | yes | 171 | 743 | 86 | 0 |
| qwen2.5-7b-q8 | xnli_bn | 0.593 | 0.562 to 0.623 | yes | 178 | 695 | 127 | 0 |
| qwen2.5-14b-q4 | xnli_bn | 0.614 | 0.583 to 0.644 | yes | 130 | 690 | 180 | 0 |
| llama3.1-8b-q4 | xnli_bn | 0.511 | 0.480 to 0.542 | yes | 272 | 503 | 185 | 40 |
| llama3.1-8b-q8 | xnli_bn | 0.495 | 0.464 to 0.526 | yes | 27 | 752 | 219 | 2 |
| gemma4-e4b-q4 | xnli_bn | 0.586 | 0.555 to 0.616 | yes | 202 | 704 | 94 | 0 |
| gemma4-e4b-q8 | xnli_bn | 0.599 | 0.568 to 0.629 | yes | 229 | 676 | 95 | 0 |
| mistral-7b-q4 | xnli_bn | 0.390 | 0.360 to 0.421 | yes | 19 | 865 | 116 | 0 |
| mistral-7b-q8 | xnli_bn | 0.353 | 0.324 to 0.383 | **no** | 12 | 975 | 13 | 0 |

## mnli_en

Clear the floor: qwen2.5-7b-q4, qwen2.5-7b-q8, qwen2.5-14b-q4, llama3.1-8b-q4, llama3.1-8b-q8, gemma4-e4b-q4, gemma4-e4b-q8, mistral-7b-q4, mistral-7b-q8. Below the floor: none.

Primary phi matrix (models that clear the floor):

| |Qw7-Q4|Qw7-Q8|Qw14-Q4|Ll8-Q4|Ll8-Q8|GmA-Q4|GmB-Q8|Mi7-Q4|Mi7-Q8|
|---|---|---|---|---|---|---|---|---|---|
| Qw7-Q4 |1.00|0.85|0.52|0.00|0.05|0.55|0.55|0.27|0.35|
| Qw7-Q8 |0.85|1.00|0.54|0.05|0.14|0.49|0.49|0.34|0.38|
| Qw14-Q4 |0.52|0.54|1.00|0.05|0.17|0.40|0.41|0.33|0.37|
| Ll8-Q4 |0.00|0.05|0.05|1.00|0.39|-0.03|0.01|0.16|-0.02|
| Ll8-Q8 |0.05|0.14|0.17|0.39|1.00|0.01|-0.01|0.53|0.37|
| GmA-Q4 |0.55|0.49|0.40|-0.03|0.01|1.00|0.90|0.22|0.37|
| GmB-Q8 |0.55|0.49|0.41|0.01|-0.01|0.90|1.00|0.17|0.31|
| Mi7-Q4 |0.27|0.34|0.33|0.16|0.53|0.22|0.17|1.00|0.74|
| Mi7-Q8 |0.35|0.38|0.37|-0.02|0.37|0.37|0.31|0.74|1.00|

Sensitivity phi matrix (all models, `*` below the floor):

| |Qw7-Q4|Qw7-Q8|Qw14-Q4|Ll8-Q4|Ll8-Q8|GmA-Q4|GmB-Q8|Mi7-Q4|Mi7-Q8|
|---|---|---|---|---|---|---|---|---|---|
| Qw7-Q4 |1.00|0.85|0.52|0.00|0.05|0.55|0.55|0.27|0.35|
| Qw7-Q8 |0.85|1.00|0.54|0.05|0.14|0.49|0.49|0.34|0.38|
| Qw14-Q4 |0.52|0.54|1.00|0.05|0.17|0.40|0.41|0.33|0.37|
| Ll8-Q4 |0.00|0.05|0.05|1.00|0.39|-0.03|0.01|0.16|-0.02|
| Ll8-Q8 |0.05|0.14|0.17|0.39|1.00|0.01|-0.01|0.53|0.37|
| GmA-Q4 |0.55|0.49|0.40|-0.03|0.01|1.00|0.90|0.22|0.37|
| GmB-Q8 |0.55|0.49|0.41|0.01|-0.01|0.90|1.00|0.17|0.31|
| Mi7-Q4 |0.27|0.34|0.33|0.16|0.53|0.22|0.17|1.00|0.74|
| Mi7-Q8 |0.35|0.38|0.37|-0.02|0.37|0.37|0.31|0.74|1.00|

Kish effective votes: primary n=9, mean phi 0.317, n_eff 2.545; sensitivity n=9, mean phi 0.317, n_eff 2.545.
Plurality vote accuracy: primary {'acc': 0.744, 'ties_or_no_votes': 22}, sensitivity {'acc': 0.744, 'ties_or_no_votes': 22} (ties count as errors).

## snli_en

Clear the floor: qwen2.5-7b-q4, qwen2.5-7b-q8, qwen2.5-14b-q4, llama3.1-8b-q4, llama3.1-8b-q8, gemma4-e4b-q4, gemma4-e4b-q8, mistral-7b-q4, mistral-7b-q8. Below the floor: none.

Primary phi matrix (models that clear the floor):

| |Qw7-Q4|Qw7-Q8|Qw14-Q4|Ll8-Q4|Ll8-Q8|GmA-Q4|GmB-Q8|Mi7-Q4|Mi7-Q8|
|---|---|---|---|---|---|---|---|---|---|
| Qw7-Q4 |1.00|0.88|0.60|0.22|0.19|0.49|0.52|0.33|0.35|
| Qw7-Q8 |0.88|1.00|0.63|0.19|0.18|0.44|0.46|0.32|0.33|
| Qw14-Q4 |0.60|0.63|1.00|0.16|0.18|0.36|0.37|0.29|0.26|
| Ll8-Q4 |0.22|0.19|0.16|1.00|0.25|0.06|0.11|0.10|-0.09|
| Ll8-Q8 |0.19|0.18|0.18|0.25|1.00|0.05|0.02|0.45|0.39|
| GmA-Q4 |0.49|0.44|0.36|0.06|0.05|1.00|0.91|0.35|0.48|
| GmB-Q8 |0.52|0.46|0.37|0.11|0.02|0.91|1.00|0.31|0.45|
| Mi7-Q4 |0.33|0.32|0.29|0.10|0.45|0.35|0.31|1.00|0.72|
| Mi7-Q8 |0.35|0.33|0.26|-0.09|0.39|0.48|0.45|0.72|1.00|

Sensitivity phi matrix (all models, `*` below the floor):

| |Qw7-Q4|Qw7-Q8|Qw14-Q4|Ll8-Q4|Ll8-Q8|GmA-Q4|GmB-Q8|Mi7-Q4|Mi7-Q8|
|---|---|---|---|---|---|---|---|---|---|
| Qw7-Q4 |1.00|0.88|0.60|0.22|0.19|0.49|0.52|0.33|0.35|
| Qw7-Q8 |0.88|1.00|0.63|0.19|0.18|0.44|0.46|0.32|0.33|
| Qw14-Q4 |0.60|0.63|1.00|0.16|0.18|0.36|0.37|0.29|0.26|
| Ll8-Q4 |0.22|0.19|0.16|1.00|0.25|0.06|0.11|0.10|-0.09|
| Ll8-Q8 |0.19|0.18|0.18|0.25|1.00|0.05|0.02|0.45|0.39|
| GmA-Q4 |0.49|0.44|0.36|0.06|0.05|1.00|0.91|0.35|0.48|
| GmB-Q8 |0.52|0.46|0.37|0.11|0.02|0.91|1.00|0.31|0.45|
| Mi7-Q4 |0.33|0.32|0.29|0.10|0.45|0.35|0.31|1.00|0.72|
| Mi7-Q8 |0.35|0.33|0.26|-0.09|0.39|0.48|0.45|0.72|1.00|

Kish effective votes: primary n=9, mean phi 0.3418, n_eff 2.41; sensitivity n=9, mean phi 0.3418, n_eff 2.41.
Plurality vote accuracy: primary {'acc': 0.735, 'ties_or_no_votes': 4}, sensitivity {'acc': 0.735, 'ties_or_no_votes': 4} (ties count as errors).

## xnli_bn

Clear the floor: qwen2.5-7b-q4, qwen2.5-7b-q8, qwen2.5-14b-q4, llama3.1-8b-q4, llama3.1-8b-q8, gemma4-e4b-q4, gemma4-e4b-q8, mistral-7b-q4. Below the floor: mistral-7b-q8.

Primary phi matrix (models that clear the floor):

| |Qw7-Q4|Qw7-Q8|Qw14-Q4|Ll8-Q4|Ll8-Q8|GmA-Q4|GmB-Q8|Mi7-Q4|
|---|---|---|---|---|---|---|---|---|
| Qw7-Q4 |1.00|0.87|0.57|0.29|0.40|0.66|0.62|0.52|
| Qw7-Q8 |0.87|1.00|0.58|0.28|0.37|0.64|0.60|0.47|
| Qw14-Q4 |0.57|0.58|1.00|0.28|0.47|0.54|0.50|0.50|
| Ll8-Q4 |0.29|0.28|0.28|1.00|0.50|0.26|0.25|0.29|
| Ll8-Q8 |0.40|0.37|0.47|0.50|1.00|0.33|0.28|0.59|
| GmA-Q4 |0.66|0.64|0.54|0.26|0.33|1.00|0.92|0.45|
| GmB-Q8 |0.62|0.60|0.50|0.25|0.28|0.92|1.00|0.40|
| Mi7-Q4 |0.52|0.47|0.50|0.29|0.59|0.45|0.40|1.00|

Sensitivity phi matrix (all models, `*` below the floor):

| |Qw7-Q4|Qw7-Q8|Qw14-Q4|Ll8-Q4|Ll8-Q8|GmA-Q4|GmB-Q8|Mi7-Q4|Mi7-Q8*|
|---|---|---|---|---|---|---|---|---|---|
| Qw7-Q4 |1.00|0.87|0.57|0.29|0.40|0.66|0.62|0.52|0.58|
| Qw7-Q8 |0.87|1.00|0.58|0.28|0.37|0.64|0.60|0.47|0.51|
| Qw14-Q4 |0.57|0.58|1.00|0.28|0.47|0.54|0.50|0.50|0.51|
| Ll8-Q4 |0.29|0.28|0.28|1.00|0.50|0.26|0.25|0.29|0.24|
| Ll8-Q8 |0.40|0.37|0.47|0.50|1.00|0.33|0.28|0.59|0.57|
| GmA-Q4 |0.66|0.64|0.54|0.26|0.33|1.00|0.92|0.45|0.52|
| GmB-Q8 |0.62|0.60|0.50|0.25|0.28|0.92|1.00|0.40|0.48|
| Mi7-Q4 |0.52|0.47|0.50|0.29|0.59|0.45|0.40|1.00|0.84|
| Mi7-Q8* |0.58|0.51|0.51|0.24|0.57|0.52|0.48|0.84|1.00|

Kish effective votes: primary n=8, mean phi 0.48, n_eff 1.835; sensitivity n=9, mean phi 0.4914, n_eff 1.825.
Plurality vote accuracy: primary {'acc': 0.535, 'ties_or_no_votes': 66}, sensitivity {'acc': 0.537, 'ties_or_no_votes': 8} (ties count as errors).

## English committee, pooled mnli_en and snli_en (2,000 items)

Primary members (clear the floor on both English tasks): qwen2.5-7b-q4, qwen2.5-7b-q8, qwen2.5-14b-q4, llama3.1-8b-q4, llama3.1-8b-q8, gemma4-e4b-q4, gemma4-e4b-q8, mistral-7b-q4, mistral-7b-q8. Flagged: none.

| |Qw7-Q4|Qw7-Q8|Qw14-Q4|Ll8-Q4|Ll8-Q8|GmA-Q4|GmB-Q8|Mi7-Q4|Mi7-Q8|
|---|---|---|---|---|---|---|---|---|---|
| Qw7-Q4 |1.00|0.86|0.56|0.11|0.12|0.52|0.53|0.30|0.34|
| Qw7-Q8 |0.86|1.00|0.58|0.12|0.16|0.46|0.47|0.33|0.35|
| Qw14-Q4 |0.56|0.58|1.00|0.10|0.17|0.38|0.39|0.31|0.31|
| Ll8-Q4 |0.11|0.12|0.10|1.00|0.32|0.01|0.06|0.13|-0.06|
| Ll8-Q8 |0.12|0.16|0.17|0.32|1.00|0.03|0.00|0.49|0.38|
| GmA-Q4 |0.52|0.46|0.38|0.01|0.03|1.00|0.90|0.28|0.43|
| GmB-Q8 |0.53|0.47|0.39|0.06|0.00|0.90|1.00|0.24|0.38|
| Mi7-Q4 |0.30|0.33|0.31|0.13|0.49|0.28|0.24|1.00|0.73|
| Mi7-Q8 |0.34|0.35|0.31|-0.06|0.38|0.43|0.38|0.73|1.00|

Kish effective votes: primary n=9, mean phi 0.3279, n_eff 2.484; sensitivity n=9, mean phi 0.3279, n_eff 2.484.
Plurality vote accuracy: primary {'acc': 0.7395, 'ties_or_no_votes': 26}, sensitivity {'acc': 0.7395, 'ties_or_no_votes': 26}.
