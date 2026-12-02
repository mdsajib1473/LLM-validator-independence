# Accuracy screen, analysis v2

Source: the screen runs (llama.cpp b12835, RTX 3060, c1x8192, cache prefix, settings v4, letters-p2). No new eval runs. Rules: config/prompt_selection.json, committee_rule.tie_rule and committee_size_curves.
Tie rule: among tied labels, the label of the highest dev-accuracy member voting for a tied label. Parse failures abstain.
Variant pf_as_error keeps all items, a parse failure is an error for the model. Variant pf_excluded drops every item on which any of the 9 models failed to parse (mnli_en 1, snli_en 0, xnli_bn 41).
Primary membership is the floor result from the screen and is the same in both variants. GmA-Q4 and GmB-Q8 are different Gemma builds.

## Dev accuracy used for ranking (150 items per task, letters-p2)

| Model | mnli_en | snli_en | xnli_bn | Mean |
|---|---|---|---|---|
| qwen2.5-7b-q4 | 0.747 | 0.807 | 0.620 | 0.724 |
| qwen2.5-7b-q8 | 0.787 | 0.840 | 0.620 | 0.749 |
| qwen2.5-14b-q4 | 0.847 | 0.853 | 0.640 | 0.780 |
| llama3.1-8b-q4 | 0.627 | 0.673 | 0.573 | 0.624 |
| llama3.1-8b-q8 | 0.573 | 0.560 | 0.547 | 0.560 |
| gemma4-e4b-q4 | 0.647 | 0.527 | 0.573 | 0.582 |
| gemma4-e4b-q8 | 0.673 | 0.587 | 0.580 | 0.613 |
| mistral-7b-q4 | 0.613 | 0.560 | 0.393 | 0.522 |
| mistral-7b-q8 | 0.600 | 0.433 | 0.340 | 0.458 |

English pooled uses the mean of mnli_en and snli_en dev accuracy.

## 1. Plurality with the tie rule

| Variant | Set | Committee | n | Acc | 95% CI | Ties | No votes | Null acc | Obs minus null | Mean phi | n_eff |
|---|---|---|---|---|---|---|---|---|---|---|---|
| pf_as_error | mnli_en | primary (9) | 1000 | 0.761 | 0.734 to 0.786 | 22 | 0 | 0.946 | -0.185 | 0.317 | 2.55 |
| pf_as_error | mnli_en | sensitivity (9) | 1000 | 0.761 | 0.734 to 0.786 | 22 | 0 | 0.946 | -0.185 | 0.317 | 2.55 |
| pf_as_error | snli_en | primary (9) | 1000 | 0.739 | 0.711 to 0.765 | 4 | 0 | 0.946 | -0.207 | 0.342 | 2.41 |
| pf_as_error | snli_en | sensitivity (9) | 1000 | 0.739 | 0.711 to 0.765 | 4 | 0 | 0.946 | -0.207 | 0.342 | 2.41 |
| pf_as_error | xnli_bn | primary (8) | 1000 | 0.560 | 0.529 to 0.591 | 66 | 0 | 0.788 | -0.228 | 0.480 | 1.83 |
| pf_as_error | xnli_bn | sensitivity (9) | 1000 | 0.540 | 0.509 to 0.571 | 8 | 0 | 0.773 | -0.233 | 0.491 | 1.83 |
| pf_as_error | english_pooled | primary (9) | 2000 | 0.750 | 0.731 to 0.768 | 26 | 0 | 0.942 | -0.192 | 0.328 | 2.48 |
| pf_as_error | english_pooled | sensitivity (9) | 2000 | 0.750 | 0.731 to 0.768 | 26 | 0 | 0.942 | -0.192 | 0.328 | 2.48 |
| pf_excluded | mnli_en | primary (9) | 999 | 0.762 | 0.734 to 0.787 | 22 | 0 | 0.947 | -0.185 | 0.316 | 2.55 |
| pf_excluded | mnli_en | sensitivity (9) | 999 | 0.762 | 0.734 to 0.787 | 22 | 0 | 0.947 | -0.185 | 0.316 | 2.55 |
| pf_excluded | snli_en | primary (9) | 1000 | 0.739 | 0.711 to 0.765 | 4 | 0 | 0.944 | -0.205 | 0.342 | 2.41 |
| pf_excluded | snli_en | sensitivity (9) | 1000 | 0.739 | 0.711 to 0.765 | 4 | 0 | 0.944 | -0.205 | 0.342 | 2.41 |
| pf_excluded | xnli_bn | primary (8) | 959 | 0.561 | 0.529 to 0.592 | 66 | 0 | 0.782 | -0.221 | 0.483 | 1.83 |
| pf_excluded | xnli_bn | sensitivity (9) | 959 | 0.541 | 0.509 to 0.573 | 6 | 0 | 0.769 | -0.228 | 0.494 | 1.82 |
| pf_excluded | english_pooled | primary (9) | 1999 | 0.750 | 0.731 to 0.769 | 26 | 0 | 0.945 | -0.195 | 0.328 | 2.49 |
| pf_excluded | english_pooled | sensitivity (9) | 1999 | 0.750 | 0.731 to 0.769 | 26 | 0 | 0.945 | -0.195 | 0.328 | 2.49 |

## 2 and 3. Committee size curves with the independence null (pf_as_error)

Random: every subset of size k (at most 126 exist, so no sampling was needed). Its range is the 2.5 to 97.5 percentile of subset accuracy, not a sampling CI. Null: 10,000 independent draws per committee, same tie rule. n_eff: Kish from mean phi of the committee.

### mnli_en, primary (9 members)

Best-first order: Qw14-Q4, Qw7-Q8, Qw7-Q4, GmB-Q8, GmA-Q4, Ll8-Q4, Mi7-Q4, Mi7-Q8, Ll8-Q8.
Family-first order: Qw14-Q4, GmB-Q8, Ll8-Q4, Mi7-Q4, Qw7-Q8, Qw7-Q4, GmA-Q4, Mi7-Q8, Ll8-Q8.

Odd k (headline):

| k | Random mean (2.5 to 97.5 pct) | Random null | Random obs minus null | Random n_eff | Best-first acc (95% CI) | Null | Obs minus null | n_eff | Family-first acc (95% CI) | Null | Obs minus null | n_eff |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.658 (0.560 to 0.822) | 0.658 | -0.000 | 1.00 | 0.833 (0.809 to 0.855) | 0.827 | +0.006 | 1.00 | 0.833 (0.809 to 0.855) | 0.827 | +0.006 | 1.00 |
| 3 | 0.715 (0.609 to 0.817) | 0.787 | -0.072 | 1.89 | 0.780 (0.753 to 0.805) | 0.905 | -0.125 | 1.32 | 0.806 (0.780 to 0.829) | 0.837 | -0.031 | 2.28 |
| 5 | 0.739 (0.669 to 0.807) | 0.870 | -0.131 | 2.25 | 0.752 (0.724 to 0.778) | 0.924 | -0.172 | 1.53 | 0.794 (0.768 to 0.818) | 0.905 | -0.112 | 2.47 |
| 7 | 0.749 (0.709 to 0.790) | 0.917 | -0.168 | 2.43 | 0.756 (0.728 to 0.782) | 0.940 | -0.183 | 2.28 | 0.756 (0.728 to 0.782) | 0.940 | -0.183 | 2.28 |
| 9 | 0.761 (0.761 to 0.761) | 0.946 | -0.185 | 2.55 | 0.761 (0.734 to 0.786) | 0.946 | -0.185 | 2.55 | 0.761 (0.734 to 0.786) | 0.946 | -0.185 | 2.55 |

Even k:

| k | Random mean (2.5 to 97.5 pct) | Random null | Random obs minus null | Random n_eff | Best-first acc (95% CI) | Null | Obs minus null | n_eff | Family-first acc (95% CI) | Null | Obs minus null | n_eff |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.716 (0.574 to 0.833) | 0.716 | -0.000 | 1.57 | 0.833 (0.809 to 0.855) | 0.827 | +0.006 | 1.30 | 0.833 (0.809 to 0.855) | 0.827 | +0.006 | 1.42 |
| 4 | 0.750 (0.620 to 0.822) | 0.836 | -0.086 | 2.10 | 0.782 (0.755 to 0.806) | 0.915 | -0.133 | 1.49 | 0.799 (0.773 to 0.823) | 0.852 | -0.053 | 2.56 |
| 6 | 0.762 (0.698 to 0.813) | 0.897 | -0.135 | 2.35 | 0.776 (0.749 to 0.801) | 0.932 | -0.156 | 2.05 | 0.802 (0.776 to 0.826) | 0.933 | -0.131 | 2.32 |
| 8 | 0.765 (0.739 to 0.782) | 0.935 | -0.170 | 2.49 | 0.760 (0.733 to 0.785) | 0.944 | -0.184 | 2.32 | 0.760 (0.733 to 0.785) | 0.944 | -0.184 | 2.32 |

### snli_en, primary (9 members)

Best-first order: Qw14-Q4, Qw7-Q8, Qw7-Q4, Ll8-Q4, GmB-Q8, Ll8-Q8, Mi7-Q4, GmA-Q4, Mi7-Q8.
Family-first order: Qw14-Q4, Ll8-Q4, GmB-Q8, Mi7-Q4, Qw7-Q8, Qw7-Q4, Ll8-Q8, GmA-Q4, Mi7-Q8.

Odd k (headline):

| k | Random mean (2.5 to 97.5 pct) | Random null | Random obs minus null | Random n_eff | Best-first acc (95% CI) | Null | Obs minus null | n_eff | Family-first acc (95% CI) | Null | Obs minus null | n_eff |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.650 (0.465 to 0.833) | 0.650 | -0.000 | 1.00 | 0.837 (0.813 to 0.859) | 0.835 | +0.002 | 1.00 | 0.837 (0.813 to 0.859) | 0.835 | +0.002 | 1.00 |
| 3 | 0.697 (0.501 to 0.818) | 0.785 | -0.088 | 1.83 | 0.811 (0.786 to 0.834) | 0.924 | -0.113 | 1.25 | 0.782 (0.755 to 0.806) | 0.841 | -0.059 | 2.10 |
| 5 | 0.719 (0.599 to 0.801) | 0.868 | -0.149 | 2.15 | 0.794 (0.768 to 0.818) | 0.938 | -0.144 | 1.88 | 0.773 (0.746 to 0.798) | 0.908 | -0.135 | 2.30 |
| 7 | 0.732 (0.674 to 0.778) | 0.915 | -0.183 | 2.31 | 0.782 (0.755 to 0.806) | 0.946 | -0.164 | 2.39 | 0.782 (0.755 to 0.806) | 0.946 | -0.164 | 2.39 |
| 9 | 0.739 (0.739 to 0.739) | 0.946 | -0.207 | 2.41 | 0.739 (0.711 to 0.765) | 0.946 | -0.207 | 2.41 | 0.739 (0.711 to 0.765) | 0.946 | -0.207 | 2.41 |

Even k:

| k | Random mean (2.5 to 97.5 pct) | Random null | Random obs minus null | Random n_eff | Best-first acc (95% CI) | Null | Obs minus null | n_eff | Family-first acc (95% CI) | Null | Obs minus null | n_eff |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.729 (0.550 to 0.837) | 0.728 | +0.001 | 1.53 | 0.837 (0.813 to 0.859) | 0.835 | +0.002 | 1.23 | 0.837 (0.813 to 0.859) | 0.835 | +0.002 | 1.73 |
| 4 | 0.754 (0.591 to 0.820) | 0.835 | -0.081 | 2.02 | 0.824 (0.799 to 0.846) | 0.928 | -0.104 | 1.71 | 0.777 (0.750 to 0.802) | 0.856 | -0.079 | 2.39 |
| 6 | 0.758 (0.684 to 0.813) | 0.894 | -0.136 | 2.24 | 0.815 (0.790 to 0.838) | 0.944 | -0.129 | 2.26 | 0.801 (0.775 to 0.825) | 0.942 | -0.141 | 2.12 |
| 8 | 0.755 (0.742 to 0.771) | 0.932 | -0.177 | 2.37 | 0.772 (0.745 to 0.797) | 0.949 | -0.176 | 2.39 | 0.772 (0.745 to 0.797) | 0.949 | -0.176 | 2.39 |

### xnli_bn, primary (8 members)

Best-first order: Qw14-Q4, Qw7-Q8, Qw7-Q4, GmB-Q8, Ll8-Q4, GmA-Q4, Ll8-Q8, Mi7-Q4.
Family-first order: Qw14-Q4, GmB-Q8, Ll8-Q4, Mi7-Q4, Qw7-Q8, Qw7-Q4, GmA-Q4, Ll8-Q8.

Odd k (headline):

| k | Random mean (2.5 to 97.5 pct) | Random null | Random obs minus null | Random n_eff | Best-first acc (95% CI) | Null | Obs minus null | n_eff | Family-first acc (95% CI) | Null | Obs minus null | n_eff |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.543 (0.408 to 0.611) | 0.545 | -0.002 | 1.00 | 0.614 (0.583 to 0.644) | 0.616 | -0.002 | 1.00 | 0.614 (0.583 to 0.644) | 0.616 | -0.002 | 1.00 |
| 3 | 0.562 (0.479 to 0.619) | 0.634 | -0.072 | 1.55 | 0.581 (0.550 to 0.611) | 0.692 | -0.111 | 1.28 | 0.621 (0.591 to 0.651) | 0.678 | -0.057 | 1.77 |
| 5 | 0.565 (0.527 to 0.600) | 0.706 | -0.141 | 1.72 | 0.601 (0.570 to 0.631) | 0.751 | -0.150 | 1.70 | 0.569 (0.538 to 0.599) | 0.710 | -0.141 | 1.87 |
| 7 | 0.565 (0.552 to 0.582) | 0.762 | -0.197 | 1.81 | 0.583 (0.552 to 0.613) | 0.796 | -0.213 | 1.79 | 0.575 (0.544 to 0.605) | 0.772 | -0.197 | 1.75 |

Even k:

| k | Random mean (2.5 to 97.5 pct) | Random null | Random obs minus null | Random n_eff | Best-first acc (95% CI) | Null | Obs minus null | n_eff | Family-first acc (95% CI) | Null | Obs minus null | n_eff |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.582 (0.518 to 0.614) | 0.583 | -0.001 | 1.37 | 0.614 (0.583 to 0.644) | 0.616 | -0.002 | 1.27 | 0.614 (0.583 to 0.644) | 0.616 | -0.002 | 1.33 |
| 4 | 0.573 (0.525 to 0.605) | 0.675 | -0.102 | 1.65 | 0.603 (0.572 to 0.633) | 0.733 | -0.130 | 1.39 | 0.572 (0.541 to 0.602) | 0.665 | -0.093 | 1.89 |
| 6 | 0.570 (0.555 to 0.591) | 0.736 | -0.166 | 1.77 | 0.595 (0.564 to 0.625) | 0.784 | -0.189 | 1.66 | 0.570 (0.539 to 0.600) | 0.741 | -0.171 | 1.79 |
| 8 | 0.560 (0.560 to 0.560) | 0.788 | -0.228 | 1.83 | 0.560 (0.529 to 0.591) | 0.788 | -0.228 | 1.83 | 0.560 (0.529 to 0.591) | 0.788 | -0.228 | 1.83 |

### xnli_bn, sensitivity (9 members)

Best-first order: Qw14-Q4, Qw7-Q8, Qw7-Q4, GmB-Q8, Ll8-Q4, GmA-Q4, Ll8-Q8, Mi7-Q4, Mi7-Q8.
Family-first order: Qw14-Q4, GmB-Q8, Ll8-Q4, Mi7-Q4, Qw7-Q8, Qw7-Q4, GmA-Q4, Ll8-Q8, Mi7-Q8.

Odd k (headline):

| k | Random mean (2.5 to 97.5 pct) | Random null | Random obs minus null | Random n_eff | Best-first acc (95% CI) | Null | Obs minus null | n_eff | Family-first acc (95% CI) | Null | Obs minus null | n_eff |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.522 (0.360 to 0.611) | 0.523 | -0.001 | 1.00 | 0.614 (0.583 to 0.644) | 0.616 | -0.002 | 1.00 | 0.614 (0.583 to 0.644) | 0.616 | -0.002 | 1.00 |
| 3 | 0.534 (0.398 to 0.616) | 0.611 | -0.077 | 1.53 | 0.581 (0.550 to 0.611) | 0.692 | -0.111 | 1.28 | 0.621 (0.591 to 0.651) | 0.678 | -0.057 | 1.77 |
| 5 | 0.536 (0.457 to 0.598) | 0.679 | -0.143 | 1.70 | 0.601 (0.570 to 0.631) | 0.751 | -0.150 | 1.70 | 0.569 (0.538 to 0.599) | 0.710 | -0.141 | 1.87 |
| 7 | 0.535 (0.499 to 0.576) | 0.730 | -0.195 | 1.78 | 0.583 (0.552 to 0.613) | 0.796 | -0.213 | 1.79 | 0.575 (0.544 to 0.605) | 0.772 | -0.197 | 1.75 |
| 9 | 0.540 (0.540 to 0.540) | 0.773 | -0.233 | 1.83 | 0.540 (0.509 to 0.571) | 0.773 | -0.233 | 1.83 | 0.540 (0.509 to 0.571) | 0.773 | -0.233 | 1.83 |

Even k:

| k | Random mean (2.5 to 97.5 pct) | Random null | Random obs minus null | Random n_eff | Best-first acc (95% CI) | Null | Obs minus null | n_eff | Family-first acc (95% CI) | Null | Obs minus null | n_eff |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.574 (0.484 to 0.614) | 0.574 | -0.000 | 1.36 | 0.614 (0.583 to 0.644) | 0.616 | -0.002 | 1.27 | 0.614 (0.583 to 0.644) | 0.616 | -0.002 | 1.33 |
| 4 | 0.556 (0.449 to 0.604) | 0.649 | -0.093 | 1.63 | 0.603 (0.572 to 0.633) | 0.733 | -0.130 | 1.39 | 0.572 (0.541 to 0.602) | 0.665 | -0.093 | 1.89 |
| 6 | 0.549 (0.496 to 0.587) | 0.705 | -0.157 | 1.74 | 0.595 (0.564 to 0.625) | 0.784 | -0.189 | 1.66 | 0.570 (0.539 to 0.600) | 0.741 | -0.171 | 1.79 |
| 8 | 0.546 (0.537 to 0.559) | 0.752 | -0.205 | 1.80 | 0.560 (0.529 to 0.591) | 0.788 | -0.228 | 1.83 | 0.560 (0.529 to 0.591) | 0.788 | -0.228 | 1.83 |

### english_pooled, primary (9 members)

Best-first order: Qw14-Q4, Qw7-Q8, Qw7-Q4, Ll8-Q4, GmB-Q8, GmA-Q4, Mi7-Q4, Ll8-Q8, Mi7-Q8.
Family-first order: Qw14-Q4, Ll8-Q4, GmB-Q8, Mi7-Q4, Qw7-Q8, Qw7-Q4, GmA-Q4, Ll8-Q8, Mi7-Q8.

Odd k (headline):

| k | Random mean (2.5 to 97.5 pct) | Random null | Random obs minus null | Random n_eff | Best-first acc (95% CI) | Null | Obs minus null | n_eff | Family-first acc (95% CI) | Null | Obs minus null | n_eff |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.654 (0.513 to 0.828) | 0.652 | +0.002 | 1.00 | 0.835 (0.818 to 0.851) | 0.826 | +0.009 | 1.00 | 0.835 (0.818 to 0.851) | 0.826 | +0.009 | 1.00 |
| 3 | 0.706 (0.560 to 0.822) | 0.783 | -0.077 | 1.86 | 0.795 (0.777 to 0.813) | 0.917 | -0.122 | 1.28 | 0.794 (0.776 to 0.811) | 0.833 | -0.039 | 2.19 |
| 5 | 0.729 (0.633 to 0.800) | 0.866 | -0.137 | 2.20 | 0.788 (0.769 to 0.805) | 0.930 | -0.142 | 1.99 | 0.783 (0.765 to 0.801) | 0.905 | -0.121 | 2.39 |
| 7 | 0.741 (0.695 to 0.784) | 0.913 | -0.172 | 2.38 | 0.757 (0.738 to 0.776) | 0.940 | -0.182 | 2.20 | 0.757 (0.738 to 0.776) | 0.940 | -0.182 | 2.20 |
| 9 | 0.750 (0.750 to 0.750) | 0.942 | -0.192 | 2.48 | 0.750 (0.731 to 0.768) | 0.942 | -0.192 | 2.48 | 0.750 (0.731 to 0.768) | 0.942 | -0.192 | 2.48 |

Even k:

| k | Random mean (2.5 to 97.5 pct) | Random null | Random obs minus null | Random n_eff | Best-first acc (95% CI) | Null | Obs minus null | n_eff | Family-first acc (95% CI) | Null | Obs minus null | n_eff |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.722 (0.563 to 0.835) | 0.720 | +0.002 | 1.55 | 0.835 (0.818 to 0.851) | 0.826 | +0.009 | 1.26 | 0.835 (0.818 to 0.851) | 0.826 | +0.009 | 1.81 |
| 4 | 0.753 (0.607 to 0.820) | 0.833 | -0.080 | 2.06 | 0.825 (0.807 to 0.841) | 0.922 | -0.097 | 1.84 | 0.788 (0.769 to 0.805) | 0.854 | -0.066 | 2.48 |
| 6 | 0.760 (0.697 to 0.813) | 0.893 | -0.133 | 2.30 | 0.783 (0.764 to 0.800) | 0.939 | -0.156 | 1.99 | 0.801 (0.783 to 0.818) | 0.935 | -0.134 | 2.22 |
| 8 | 0.760 (0.742 to 0.776) | 0.931 | -0.170 | 2.44 | 0.777 (0.758 to 0.795) | 0.947 | -0.170 | 2.47 | 0.777 (0.758 to 0.795) | 0.947 | -0.170 | 2.47 |

## 4. Same-family pairs and H3

| Variant | Set | Pair | phi | Label agreement |
|---|---|---|---|---|
| pf_as_error | mnli_en | Qwen 7B Q4 vs Q8 | 0.847 | 0.942 |
| pf_as_error | mnli_en | Llama 8B Q4 vs Q8 | 0.388 | 0.641 |
| pf_as_error | mnli_en | Mistral 7B Q4 vs Q8 | 0.736 | 0.817 |
| pf_as_error | mnli_en | Gemma E4B Q4 vs Q8 (different builds) | 0.895 | 0.948 |
| pf_as_error | mnli_en | Qwen 7B Q4 vs 14B Q4 | 0.522 | 0.829 |
| pf_as_error | mnli_en | Qwen 7B Q8 vs 14B Q4 | 0.541 | 0.846 |
| pf_as_error | snli_en | Qwen 7B Q4 vs Q8 | 0.877 | 0.960 |
| pf_as_error | snli_en | Llama 8B Q4 vs Q8 | 0.249 | 0.611 |
| pf_as_error | snli_en | Mistral 7B Q4 vs Q8 | 0.719 | 0.840 |
| pf_as_error | snli_en | Gemma E4B Q4 vs Q8 (different builds) | 0.906 | 0.953 |
| pf_as_error | snli_en | Qwen 7B Q4 vs 14B Q4 | 0.603 | 0.876 |
| pf_as_error | snli_en | Qwen 7B Q8 vs 14B Q4 | 0.631 | 0.890 |
| pf_as_error | xnli_bn | Qwen 7B Q4 vs Q8 | 0.868 | 0.929 |
| pf_as_error | xnli_bn | Llama 8B Q4 vs Q8 | 0.504 | 0.686 |
| pf_as_error | xnli_bn | Mistral 7B Q4 vs Q8 | 0.838 | 0.889 |
| pf_as_error | xnli_bn | Gemma E4B Q4 vs Q8 (different builds) | 0.924 | 0.961 |
| pf_as_error | xnli_bn | Qwen 7B Q4 vs 14B Q4 | 0.567 | 0.777 |
| pf_as_error | xnli_bn | Qwen 7B Q8 vs 14B Q4 | 0.581 | 0.789 |
| pf_as_error | english_pooled | Qwen 7B Q4 vs Q8 | 0.862 | 0.951 |
| pf_as_error | english_pooled | Llama 8B Q4 vs Q8 | 0.320 | 0.626 |
| pf_as_error | english_pooled | Mistral 7B Q4 vs Q8 | 0.726 | 0.829 |
| pf_as_error | english_pooled | Gemma E4B Q4 vs Q8 (different builds) | 0.901 | 0.951 |
| pf_as_error | english_pooled | Qwen 7B Q4 vs 14B Q4 | 0.560 | 0.853 |
| pf_as_error | english_pooled | Qwen 7B Q8 vs 14B Q4 | 0.584 | 0.868 |
| pf_excluded | mnli_en | Qwen 7B Q4 vs Q8 | 0.847 | 0.943 |
| pf_excluded | mnli_en | Llama 8B Q4 vs Q8 | 0.387 | 0.641 |
| pf_excluded | mnli_en | Mistral 7B Q4 vs Q8 | 0.736 | 0.817 |
| pf_excluded | mnli_en | Gemma E4B Q4 vs Q8 (different builds) | 0.895 | 0.949 |
| pf_excluded | mnli_en | Qwen 7B Q4 vs 14B Q4 | 0.523 | 0.830 |
| pf_excluded | mnli_en | Qwen 7B Q8 vs 14B Q4 | 0.543 | 0.847 |
| pf_excluded | snli_en | Qwen 7B Q4 vs Q8 | 0.877 | 0.960 |
| pf_excluded | snli_en | Llama 8B Q4 vs Q8 | 0.249 | 0.611 |
| pf_excluded | snli_en | Mistral 7B Q4 vs Q8 | 0.719 | 0.840 |
| pf_excluded | snli_en | Gemma E4B Q4 vs Q8 (different builds) | 0.906 | 0.953 |
| pf_excluded | snli_en | Qwen 7B Q4 vs 14B Q4 | 0.603 | 0.876 |
| pf_excluded | snli_en | Qwen 7B Q8 vs 14B Q4 | 0.631 | 0.890 |
| pf_excluded | xnli_bn | Qwen 7B Q4 vs Q8 | 0.866 | 0.928 |
| pf_excluded | xnli_bn | Llama 8B Q4 vs Q8 | 0.528 | 0.715 |
| pf_excluded | xnli_bn | Mistral 7B Q4 vs Q8 | 0.842 | 0.890 |
| pf_excluded | xnli_bn | Gemma E4B Q4 vs Q8 (different builds) | 0.920 | 0.959 |
| pf_excluded | xnli_bn | Qwen 7B Q4 vs 14B Q4 | 0.566 | 0.777 |
| pf_excluded | xnli_bn | Qwen 7B Q8 vs 14B Q4 | 0.582 | 0.789 |
| pf_excluded | english_pooled | Qwen 7B Q4 vs Q8 | 0.861 | 0.952 |
| pf_excluded | english_pooled | Llama 8B Q4 vs Q8 | 0.319 | 0.626 |
| pf_excluded | english_pooled | Mistral 7B Q4 vs Q8 | 0.726 | 0.828 |
| pf_excluded | english_pooled | Gemma E4B Q4 vs Q8 (different builds) | 0.900 | 0.951 |
| pf_excluded | english_pooled | Qwen 7B Q4 vs 14B Q4 | 0.561 | 0.853 |
| pf_excluded | english_pooled | Qwen 7B Q8 vs 14B Q4 | 0.585 | 0.868 |

Mean phi of all 6 same-family pairs (Qwen 3 pairs, Llama, Gemma, Mistral) against the 30 cross-family pairs, all 9 models. Bootstrap CI over items.

| Variant | Set | Same | Same without Gemma | Cross | Same minus cross (95% CI) | Without Gemma minus cross (95% CI) |
|---|---|---|---|---|---|---|
| pf_as_error | mnli_en | 0.655 | 0.607 | 0.249 | +0.406 (0.378 to 0.436) | +0.357 (0.327 to 0.390) |
| pf_as_error | snli_en | 0.664 | 0.616 | 0.277 | +0.387 (0.357 to 0.419) | +0.339 (0.306 to 0.373) |
| pf_as_error | xnli_bn | 0.714 | 0.671 | 0.447 | +0.267 (0.241 to 0.293) | +0.225 (0.198 to 0.253) |
| pf_as_error | english_pooled | 0.658 | 0.610 | 0.262 | +0.397 (0.377 to 0.419) | +0.348 (0.327 to 0.373) |
| pf_excluded | mnli_en | 0.655 | 0.607 | 0.248 | +0.407 (0.377 to 0.437) | +0.359 (0.326 to 0.392) |
| pf_excluded | snli_en | 0.664 | 0.616 | 0.277 | +0.387 (0.356 to 0.418) | +0.339 (0.305 to 0.373) |
| pf_excluded | xnli_bn | 0.718 | 0.677 | 0.450 | +0.268 (0.242 to 0.292) | +0.227 (0.201 to 0.253) |
| pf_excluded | english_pooled | 0.659 | 0.610 | 0.261 | +0.397 (0.376 to 0.420) | +0.349 (0.326 to 0.374) |

Same comparison without the Llama family (7 models: same-family pairs are the 3 Qwen pairs, Gemma and Mistral).

| Variant | Set | Same pairs | Cross pairs | Same | Same without Gemma | Cross | Same minus cross (95% CI) | Without Gemma minus cross (95% CI) |
|---|---|---|---|---|---|---|---|---|
| pf_as_error | mnli_en | 5 | 16 | 0.708 | 0.662 | 0.375 | +0.333 (0.300 to 0.369) | +0.286 (0.251 to 0.325) |
| pf_as_error | snli_en | 5 | 16 | 0.747 | 0.708 | 0.382 | +0.365 (0.330 to 0.402) | +0.326 (0.286 to 0.366) |
| pf_as_error | xnli_bn | 5 | 16 | 0.755 | 0.713 | 0.532 | +0.223 (0.196 to 0.249) | +0.181 (0.152 to 0.210) |
| pf_as_error | english_pooled | 5 | 16 | 0.726 | 0.683 | 0.377 | +0.350 (0.326 to 0.374) | +0.306 (0.280 to 0.332) |
| pf_excluded | mnli_en | 5 | 16 | 0.709 | 0.662 | 0.374 | +0.334 (0.300 to 0.368) | +0.288 (0.251 to 0.324) |
| pf_excluded | snli_en | 5 | 16 | 0.747 | 0.708 | 0.382 | +0.365 (0.327 to 0.405) | +0.326 (0.283 to 0.367) |
| pf_excluded | xnli_bn | 5 | 16 | 0.755 | 0.714 | 0.528 | +0.227 (0.200 to 0.254) | +0.186 (0.155 to 0.216) |
| pf_excluded | english_pooled | 5 | 16 | 0.727 | 0.683 | 0.376 | +0.350 (0.327 to 0.376) | +0.307 (0.280 to 0.335) |

## 4b. Committee against best single member, exact McNemar (primary members)

Best single member is the top member by dev accuracy on the set. b: items only the committee gets right; c: items only the single member gets right. Two-sided exact binomial test on b and c, no multiplicity correction.

| Variant | Set | Committee | k | Committee acc | Single | Single acc | b | c | p |
|---|---|---|---|---|---|---|---|---|---|
| pf_as_error | mnli_en | best_first | 3 | 0.780 | Qw14-Q4 | 0.833 | 37 | 90 | 2.9e-06 |
| pf_as_error | mnli_en | best_first | 5 | 0.752 | Qw14-Q4 | 0.833 | 19 | 100 | 1.8e-14 |
| pf_as_error | mnli_en | best_first | 9 | 0.761 | Qw14-Q4 | 0.833 | 26 | 98 | 5e-11 |
| pf_as_error | mnli_en | family_first | 3 | 0.806 | Qw14-Q4 | 0.833 | 22 | 49 | 0.0018 |
| pf_as_error | mnli_en | family_first | 5 | 0.794 | Qw14-Q4 | 0.833 | 23 | 62 | 2.8e-05 |
| pf_as_error | mnli_en | family_first | 9 | 0.761 | Qw14-Q4 | 0.833 | 26 | 98 | 5e-11 |
| pf_as_error | snli_en | best_first | 3 | 0.811 | Qw14-Q4 | 0.837 | 34 | 60 | 0.0095 |
| pf_as_error | snli_en | best_first | 5 | 0.794 | Qw14-Q4 | 0.837 | 26 | 69 | 1.2e-05 |
| pf_as_error | snli_en | best_first | 9 | 0.739 | Qw14-Q4 | 0.837 | 23 | 121 | 2.9e-17 |
| pf_as_error | snli_en | family_first | 3 | 0.782 | Qw14-Q4 | 0.837 | 23 | 78 | 3.6e-08 |
| pf_as_error | snli_en | family_first | 5 | 0.773 | Qw14-Q4 | 0.837 | 21 | 85 | 2.6e-10 |
| pf_as_error | snli_en | family_first | 9 | 0.739 | Qw14-Q4 | 0.837 | 23 | 121 | 2.9e-17 |
| pf_as_error | xnli_bn | best_first | 3 | 0.581 | Qw14-Q4 | 0.614 | 70 | 103 | 0.015 |
| pf_as_error | xnli_bn | best_first | 5 | 0.601 | Qw14-Q4 | 0.614 | 69 | 82 | 0.33 |
| pf_as_error | xnli_bn | best_first | 8 | 0.560 | Qw14-Q4 | 0.614 | 33 | 87 | 8.7e-07 |
| pf_as_error | xnli_bn | family_first | 3 | 0.621 | Qw14-Q4 | 0.614 | 46 | 39 | 0.52 |
| pf_as_error | xnli_bn | family_first | 5 | 0.569 | Qw14-Q4 | 0.614 | 32 | 77 | 1.9e-05 |
| pf_as_error | xnli_bn | family_first | 8 | 0.560 | Qw14-Q4 | 0.614 | 33 | 87 | 8.7e-07 |
| pf_as_error | english_pooled | best_first | 3 | 0.795 | Qw14-Q4 | 0.835 | 71 | 150 | 1.1e-07 |
| pf_as_error | english_pooled | best_first | 5 | 0.788 | Qw14-Q4 | 0.835 | 55 | 149 | 3.3e-11 |
| pf_as_error | english_pooled | best_first | 9 | 0.750 | Qw14-Q4 | 0.835 | 49 | 219 | 7.9e-27 |
| pf_as_error | english_pooled | family_first | 3 | 0.794 | Qw14-Q4 | 0.835 | 45 | 127 | 3e-10 |
| pf_as_error | english_pooled | family_first | 5 | 0.783 | Qw14-Q4 | 0.835 | 44 | 147 | 3.6e-14 |
| pf_as_error | english_pooled | family_first | 9 | 0.750 | Qw14-Q4 | 0.835 | 49 | 219 | 7.9e-27 |
| pf_excluded | mnli_en | best_first | 3 | 0.780 | Qw14-Q4 | 0.833 | 37 | 90 | 2.9e-06 |
| pf_excluded | mnli_en | best_first | 5 | 0.753 | Qw14-Q4 | 0.833 | 19 | 99 | 3.1e-14 |
| pf_excluded | mnli_en | best_first | 9 | 0.762 | Qw14-Q4 | 0.833 | 26 | 97 | 8e-11 |
| pf_excluded | mnli_en | family_first | 3 | 0.806 | Qw14-Q4 | 0.833 | 22 | 49 | 0.0018 |
| pf_excluded | mnli_en | family_first | 5 | 0.795 | Qw14-Q4 | 0.833 | 23 | 61 | 4.1e-05 |
| pf_excluded | mnli_en | family_first | 9 | 0.762 | Qw14-Q4 | 0.833 | 26 | 97 | 8e-11 |
| pf_excluded | snli_en | best_first | 3 | 0.811 | Qw14-Q4 | 0.837 | 34 | 60 | 0.0095 |
| pf_excluded | snli_en | best_first | 5 | 0.794 | Qw14-Q4 | 0.837 | 26 | 69 | 1.2e-05 |
| pf_excluded | snli_en | best_first | 9 | 0.739 | Qw14-Q4 | 0.837 | 23 | 121 | 2.9e-17 |
| pf_excluded | snli_en | family_first | 3 | 0.782 | Qw14-Q4 | 0.837 | 23 | 78 | 3.6e-08 |
| pf_excluded | snli_en | family_first | 5 | 0.773 | Qw14-Q4 | 0.837 | 21 | 85 | 2.6e-10 |
| pf_excluded | snli_en | family_first | 9 | 0.739 | Qw14-Q4 | 0.837 | 23 | 121 | 2.9e-17 |
| pf_excluded | xnli_bn | best_first | 3 | 0.583 | Qw14-Q4 | 0.613 | 68 | 97 | 0.029 |
| pf_excluded | xnli_bn | best_first | 5 | 0.603 | Qw14-Q4 | 0.613 | 67 | 77 | 0.45 |
| pf_excluded | xnli_bn | best_first | 8 | 0.561 | Qw14-Q4 | 0.613 | 31 | 81 | 2.5e-06 |
| pf_excluded | xnli_bn | family_first | 3 | 0.620 | Qw14-Q4 | 0.613 | 46 | 39 | 0.52 |
| pf_excluded | xnli_bn | family_first | 5 | 0.569 | Qw14-Q4 | 0.613 | 31 | 73 | 4.7e-05 |
| pf_excluded | xnli_bn | family_first | 8 | 0.561 | Qw14-Q4 | 0.613 | 31 | 81 | 2.5e-06 |
| pf_excluded | english_pooled | best_first | 3 | 0.795 | Qw14-Q4 | 0.835 | 71 | 150 | 1.1e-07 |
| pf_excluded | english_pooled | best_first | 5 | 0.788 | Qw14-Q4 | 0.835 | 55 | 148 | 4.9e-11 |
| pf_excluded | english_pooled | best_first | 9 | 0.750 | Qw14-Q4 | 0.835 | 49 | 218 | 1.3e-26 |
| pf_excluded | english_pooled | family_first | 3 | 0.794 | Qw14-Q4 | 0.835 | 45 | 127 | 3e-10 |
| pf_excluded | english_pooled | family_first | 5 | 0.784 | Qw14-Q4 | 0.835 | 44 | 146 | 5.6e-14 |
| pf_excluded | english_pooled | family_first | 9 | 0.750 | Qw14-Q4 | 0.835 | 49 | 218 | 1.3e-26 |

## 5. Parse failures

| Model | Task | Parse failures | Acc, failures as errors | Acc, own failures excluded | Acc, pf_excluded item set |
|---|---|---|---|---|---|
| gemma4-e4b-q8 | mnli_en | 1 | 0.639 | 0.640 | 0.640 |
| llama3.1-8b-q4 | xnli_bn | 40 | 0.511 | 0.532 | 0.533 |
| llama3.1-8b-q8 | xnli_bn | 2 | 0.495 | 0.496 | 0.494 |
