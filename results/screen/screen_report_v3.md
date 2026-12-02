# Accuracy screen, analysis v3

Source: screen runs (r0) for the committee analyses, Block A reference runs (r1, top-10 logprobs) for borderline, enrichment and soft voting, grid runs for the G4 supplement. No new model runs.
Roster: the 9 screen builds plus phi4-14b-q4 (Phi4-Q4), admitted on dev only after the screen. Every committee result is given for three rosters: no_phi4 (the v2 roster), phi4_abstain (phi4 parse failures abstain, as for every other member) and phi4_error (each phi4 parse failure becomes a vote for the wrong label with the most votes from the other nine builds on that item, ties by letter order A, B, C).
Tie rule, floor, null and bootstrap settings as in v2. Item variant pf_excluded drops every item on which any roster member failed to parse; there phi4_abstain and phi4_error coincide and are reported once as phi4.
Subset enumeration for size curves: all subsets when at most 200 exist, otherwise 200 random subsets (10 members, k = 4 to 6).

Data note: phi4 parse failures on the screen run: mnli_en 2, snli_en 0, xnli_bn 270. The Bangla failures are open-ended answers ("The premise ...", "To determine ...") instead of a letter.

## Dev accuracy used for ranking

| Build | mnli_en | snli_en | xnli_bn | Mean |
|---|---|---|---|---|
| Qw7-Q4 | 0.747 | 0.807 | 0.620 | 0.724 |
| Qw7-Q8 | 0.787 | 0.840 | 0.620 | 0.749 |
| Qw14-Q4 | 0.847 | 0.853 | 0.640 | 0.780 |
| Ll8-Q4 | 0.627 | 0.673 | 0.573 | 0.624 |
| Ll8-Q8 | 0.573 | 0.560 | 0.547 | 0.560 |
| GmA-Q4 | 0.647 | 0.527 | 0.573 | 0.582 |
| GmB-Q8 | 0.673 | 0.587 | 0.580 | 0.613 |
| Mi7-Q4 | 0.613 | 0.560 | 0.393 | 0.522 |
| Mi7-Q8 | 0.600 | 0.433 | 0.340 | 0.458 |
| Phi4-Q4 | 0.840 | 0.793 | 0.520 | 0.718 |

## 1. Plurality with the tie rule

| Variant | Roster | Set | Committee | n | Acc | 95% CI | Ties | No votes | Null acc | Obs minus null | Mean phi | n_eff |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pf_as_error | no_phi4 | mnli_en | primary (9) | 1000 | 0.761 | 0.734 to 0.786 | 22 | 0 | 0.948 | -0.187 | 0.317 | 2.55 |
| pf_as_error | no_phi4 | mnli_en | sensitivity (9) | 1000 | 0.761 | 0.734 to 0.786 | 22 | 0 | 0.948 | -0.187 | 0.317 | 2.55 |
| pf_as_error | no_phi4 | snli_en | primary (9) | 1000 | 0.739 | 0.711 to 0.765 | 4 | 0 | 0.944 | -0.205 | 0.342 | 2.41 |
| pf_as_error | no_phi4 | snli_en | sensitivity (9) | 1000 | 0.739 | 0.711 to 0.765 | 4 | 0 | 0.944 | -0.205 | 0.342 | 2.41 |
| pf_as_error | no_phi4 | xnli_bn | primary (8) | 1000 | 0.560 | 0.529 to 0.591 | 66 | 0 | 0.783 | -0.223 | 0.480 | 1.83 |
| pf_as_error | no_phi4 | xnli_bn | sensitivity (9) | 1000 | 0.540 | 0.509 to 0.571 | 8 | 0 | 0.770 | -0.230 | 0.491 | 1.83 |
| pf_as_error | no_phi4 | english_pooled | primary (9) | 2000 | 0.750 | 0.731 to 0.768 | 26 | 0 | 0.945 | -0.195 | 0.328 | 2.48 |
| pf_as_error | no_phi4 | english_pooled | sensitivity (9) | 2000 | 0.750 | 0.731 to 0.768 | 26 | 0 | 0.945 | -0.195 | 0.328 | 2.48 |
| pf_as_error | phi4_abstain | mnli_en | primary (10) | 1000 | 0.790 | 0.764 to 0.814 | 48 | 0 | 0.965 | -0.175 | 0.313 | 2.62 |
| pf_as_error | phi4_abstain | mnli_en | sensitivity (10) | 1000 | 0.790 | 0.764 to 0.814 | 48 | 0 | 0.965 | -0.175 | 0.313 | 2.62 |
| pf_as_error | phi4_abstain | snli_en | primary (10) | 1000 | 0.762 | 0.735 to 0.787 | 59 | 0 | 0.962 | -0.200 | 0.359 | 2.37 |
| pf_as_error | phi4_abstain | snli_en | sensitivity (10) | 1000 | 0.762 | 0.735 to 0.787 | 59 | 0 | 0.962 | -0.200 | 0.359 | 2.37 |
| pf_as_error | phi4_abstain | xnli_bn | primary (9) | 1000 | 0.570 | 0.539 to 0.600 | 45 | 0 | 0.797 | -0.228 | 0.469 | 1.90 |
| pf_as_error | phi4_abstain | xnli_bn | sensitivity (10) | 1000 | 0.545 | 0.514 to 0.576 | 30 | 0 | 0.783 | -0.238 | 0.479 | 1.88 |
| pf_as_error | phi4_abstain | english_pooled | primary (10) | 2000 | 0.776 | 0.757 to 0.794 | 107 | 0 | 0.963 | -0.187 | 0.335 | 2.49 |
| pf_as_error | phi4_abstain | english_pooled | sensitivity (10) | 2000 | 0.776 | 0.757 to 0.794 | 107 | 0 | 0.963 | -0.187 | 0.335 | 2.49 |
| pf_as_error | phi4_error | mnli_en | primary (10) | 1000 | 0.789 | 0.763 to 0.813 | 47 | 0 | 0.965 | -0.175 | 0.313 | 2.62 |
| pf_as_error | phi4_error | mnli_en | sensitivity (10) | 1000 | 0.789 | 0.763 to 0.813 | 47 | 0 | 0.965 | -0.175 | 0.313 | 2.62 |
| pf_as_error | phi4_error | snli_en | primary (10) | 1000 | 0.762 | 0.735 to 0.787 | 59 | 0 | 0.963 | -0.201 | 0.359 | 2.37 |
| pf_as_error | phi4_error | snli_en | sensitivity (10) | 1000 | 0.762 | 0.735 to 0.787 | 59 | 0 | 0.963 | -0.201 | 0.359 | 2.37 |
| pf_as_error | phi4_error | xnli_bn | primary (9) | 1000 | 0.555 | 0.524 to 0.586 | 14 | 0 | 0.789 | -0.234 | 0.469 | 1.90 |
| pf_as_error | phi4_error | xnli_bn | sensitivity (10) | 1000 | 0.536 | 0.505 to 0.567 | 58 | 0 | 0.780 | -0.244 | 0.479 | 1.88 |
| pf_as_error | phi4_error | english_pooled | primary (10) | 2000 | 0.775 | 0.757 to 0.793 | 106 | 0 | 0.965 | -0.190 | 0.335 | 2.49 |
| pf_as_error | phi4_error | english_pooled | sensitivity (10) | 2000 | 0.775 | 0.757 to 0.793 | 106 | 0 | 0.965 | -0.190 | 0.335 | 2.49 |
| pf_excluded | no_phi4 | mnli_en | primary (9) | 999 | 0.762 | 0.734 to 0.787 | 22 | 0 | 0.947 | -0.185 | 0.316 | 2.55 |
| pf_excluded | no_phi4 | mnli_en | sensitivity (9) | 999 | 0.762 | 0.734 to 0.787 | 22 | 0 | 0.947 | -0.185 | 0.316 | 2.55 |
| pf_excluded | no_phi4 | snli_en | primary (9) | 1000 | 0.739 | 0.711 to 0.765 | 4 | 0 | 0.943 | -0.204 | 0.342 | 2.41 |
| pf_excluded | no_phi4 | snli_en | sensitivity (9) | 1000 | 0.739 | 0.711 to 0.765 | 4 | 0 | 0.943 | -0.204 | 0.342 | 2.41 |
| pf_excluded | no_phi4 | xnli_bn | primary (8) | 959 | 0.561 | 0.529 to 0.592 | 66 | 0 | 0.785 | -0.224 | 0.483 | 1.83 |
| pf_excluded | no_phi4 | xnli_bn | sensitivity (9) | 959 | 0.541 | 0.509 to 0.573 | 6 | 0 | 0.771 | -0.230 | 0.494 | 1.82 |
| pf_excluded | no_phi4 | english_pooled | primary (9) | 1999 | 0.750 | 0.731 to 0.769 | 26 | 0 | 0.944 | -0.193 | 0.328 | 2.49 |
| pf_excluded | no_phi4 | english_pooled | sensitivity (9) | 1999 | 0.750 | 0.731 to 0.769 | 26 | 0 | 0.944 | -0.193 | 0.328 | 2.49 |
| pf_excluded | phi4 | mnli_en | primary (10) | 998 | 0.791 | 0.764 to 0.815 | 47 | 0 | 0.967 | -0.177 | 0.312 | 2.62 |
| pf_excluded | phi4 | mnli_en | sensitivity (10) | 998 | 0.791 | 0.764 to 0.815 | 47 | 0 | 0.967 | -0.177 | 0.312 | 2.62 |
| pf_excluded | phi4 | snli_en | primary (10) | 1000 | 0.762 | 0.735 to 0.787 | 59 | 0 | 0.963 | -0.201 | 0.359 | 2.37 |
| pf_excluded | phi4 | snli_en | sensitivity (10) | 1000 | 0.762 | 0.735 to 0.787 | 59 | 0 | 0.963 | -0.201 | 0.359 | 2.37 |
| pf_excluded | phi4 | xnli_bn | primary (10) | 702 | 0.607 | 0.570 to 0.642 | 26 | 0 | 0.885 | -0.279 | 0.540 | 1.71 |
| pf_excluded | phi4 | xnli_bn | sensitivity (10) | 702 | 0.607 | 0.570 to 0.642 | 26 | 0 | 0.885 | -0.279 | 0.540 | 1.71 |
| pf_excluded | phi4 | english_pooled | primary (10) | 1998 | 0.776 | 0.757 to 0.794 | 106 | 0 | 0.963 | -0.187 | 0.335 | 2.49 |
| pf_excluded | phi4 | english_pooled | sensitivity (10) | 1998 | 0.776 | 0.757 to 0.794 | 106 | 0 | 0.963 | -0.187 | 0.335 | 2.49 |

Primary members by roster and set (floor: Wilson lower bound above 0.334):

- no_phi4: mnli_en: Qw7-Q4, Qw7-Q8, Qw14-Q4, Ll8-Q4, Ll8-Q8, GmA-Q4, GmB-Q8, Mi7-Q4, Mi7-Q8; snli_en: Qw7-Q4, Qw7-Q8, Qw14-Q4, Ll8-Q4, Ll8-Q8, GmA-Q4, GmB-Q8, Mi7-Q4, Mi7-Q8; xnli_bn: Qw7-Q4, Qw7-Q8, Qw14-Q4, Ll8-Q4, Ll8-Q8, GmA-Q4, GmB-Q8, Mi7-Q4; english_pooled: Qw7-Q4, Qw7-Q8, Qw14-Q4, Ll8-Q4, Ll8-Q8, GmA-Q4, GmB-Q8, Mi7-Q4, Mi7-Q8
- phi4_abstain: mnli_en: Qw7-Q4, Qw7-Q8, Qw14-Q4, Ll8-Q4, Ll8-Q8, GmA-Q4, GmB-Q8, Mi7-Q4, Mi7-Q8, Phi4-Q4; snli_en: Qw7-Q4, Qw7-Q8, Qw14-Q4, Ll8-Q4, Ll8-Q8, GmA-Q4, GmB-Q8, Mi7-Q4, Mi7-Q8, Phi4-Q4; xnli_bn: Qw7-Q4, Qw7-Q8, Qw14-Q4, Ll8-Q4, Ll8-Q8, GmA-Q4, GmB-Q8, Mi7-Q4, Phi4-Q4; english_pooled: Qw7-Q4, Qw7-Q8, Qw14-Q4, Ll8-Q4, Ll8-Q8, GmA-Q4, GmB-Q8, Mi7-Q4, Mi7-Q8, Phi4-Q4
- phi4_error: mnli_en: Qw7-Q4, Qw7-Q8, Qw14-Q4, Ll8-Q4, Ll8-Q8, GmA-Q4, GmB-Q8, Mi7-Q4, Mi7-Q8, Phi4-Q4; snli_en: Qw7-Q4, Qw7-Q8, Qw14-Q4, Ll8-Q4, Ll8-Q8, GmA-Q4, GmB-Q8, Mi7-Q4, Mi7-Q8, Phi4-Q4; xnli_bn: Qw7-Q4, Qw7-Q8, Qw14-Q4, Ll8-Q4, Ll8-Q8, GmA-Q4, GmB-Q8, Mi7-Q4, Phi4-Q4; english_pooled: Qw7-Q4, Qw7-Q8, Qw14-Q4, Ll8-Q4, Ll8-Q8, GmA-Q4, GmB-Q8, Mi7-Q4, Mi7-Q8, Phi4-Q4

## 2 and 3. Committee size curves with the independence null (pf_as_error, primary members, odd k)

### mnli_en

| Roster | k | Random mean (2.5 to 97.5 pct) | Random obs minus null | Best-first acc | Obs minus null | n_eff | Family-first acc | Obs minus null | n_eff |
|---|---|---|---|---|---|---|---|---|---|
| no_phi4 | 1 | 0.658 (0.560 to 0.822) | -0.001 | 0.833 | -0.003 | 1.00 | 0.833 | -0.003 | 1.00 |
| no_phi4 | 3 | 0.715 (0.609 to 0.817) | -0.072 | 0.780 | -0.128 | 1.32 | 0.806 | -0.035 | 2.28 |
| no_phi4 | 5 | 0.739 (0.669 to 0.807) | -0.131 | 0.752 | -0.176 | 1.53 | 0.794 | -0.111 | 2.47 |
| no_phi4 | 7 | 0.749 (0.709 to 0.790) | -0.169 | 0.756 | -0.184 | 2.28 | 0.756 | -0.184 | 2.28 |
| no_phi4 | 9 | 0.761 (0.761 to 0.761) | -0.187 | 0.761 | -0.187 | 2.55 | 0.761 | -0.187 | 2.55 |
| phi4_abstain | 1 | 0.675 (0.560 to 0.833) | +0.002 | 0.833 | -0.001 | 1.00 | 0.833 | -0.001 | 1.00 |
| phi4_abstain | 3 | 0.737 (0.615 to 0.835) | -0.069 | 0.845 | -0.082 | 1.53 | 0.825 | -0.071 | 1.66 |
| phi4_abstain | 5 | 0.765 (0.682 to 0.832) | -0.121 | 0.794 | -0.158 | 1.67 | 0.822 | -0.088 | 2.58 |
| phi4_abstain | 7 | 0.773 (0.721 to 0.822) | -0.157 | 0.782 | -0.178 | 2.16 | 0.815 | -0.145 | 2.39 |
| phi4_abstain | 9 | 0.781 (0.762 to 0.798) | -0.176 | 0.783 | -0.181 | 2.41 | 0.783 | -0.181 | 2.41 |
| phi4_error | 1 | 0.675 (0.560 to 0.833) | +0.000 | 0.833 | -0.002 | 1.00 | 0.833 | -0.002 | 1.00 |
| phi4_error | 3 | 0.737 (0.615 to 0.834) | -0.070 | 0.844 | -0.082 | 1.53 | 0.825 | -0.072 | 1.66 |
| phi4_error | 5 | 0.763 (0.679 to 0.833) | -0.123 | 0.793 | -0.157 | 1.67 | 0.821 | -0.086 | 2.58 |
| phi4_error | 7 | 0.773 (0.721 to 0.822) | -0.156 | 0.782 | -0.178 | 2.16 | 0.814 | -0.141 | 2.39 |
| phi4_error | 9 | 0.781 (0.762 to 0.798) | -0.174 | 0.783 | -0.178 | 2.41 | 0.783 | -0.178 | 2.41 |

### snli_en

| Roster | k | Random mean (2.5 to 97.5 pct) | Random obs minus null | Best-first acc | Obs minus null | n_eff | Family-first acc | Obs minus null | n_eff |
|---|---|---|---|---|---|---|---|---|---|
| no_phi4 | 1 | 0.650 (0.465 to 0.833) | +0.001 | 0.837 | -0.001 | 1.00 | 0.837 | -0.001 | 1.00 |
| no_phi4 | 3 | 0.697 (0.501 to 0.818) | -0.086 | 0.811 | -0.114 | 1.25 | 0.782 | -0.060 | 2.10 |
| no_phi4 | 5 | 0.719 (0.599 to 0.801) | -0.147 | 0.794 | -0.143 | 1.88 | 0.773 | -0.135 | 2.30 |
| no_phi4 | 7 | 0.732 (0.674 to 0.778) | -0.180 | 0.782 | -0.161 | 2.39 | 0.782 | -0.161 | 2.39 |
| no_phi4 | 9 | 0.739 (0.739 to 0.739) | -0.205 | 0.739 | -0.205 | 2.41 | 0.739 | -0.205 | 2.41 |
| phi4_abstain | 1 | 0.662 (0.468 to 0.833) | +0.002 | 0.837 | +0.001 | 1.00 | 0.837 | +0.001 | 1.00 |
| phi4_abstain | 3 | 0.709 (0.516 to 0.818) | -0.085 | 0.811 | -0.114 | 1.25 | 0.808 | -0.072 | 1.81 |
| phi4_abstain | 5 | 0.733 (0.610 to 0.807) | -0.143 | 0.809 | -0.142 | 1.73 | 0.754 | -0.143 | 2.26 |
| phi4_abstain | 7 | 0.743 (0.677 to 0.800) | -0.178 | 0.802 | -0.157 | 2.19 | 0.792 | -0.166 | 2.06 |
| phi4_abstain | 9 | 0.747 (0.730 to 0.769) | -0.205 | 0.769 | -0.194 | 2.32 | 0.769 | -0.194 | 2.32 |
| phi4_error | 1 | 0.662 (0.468 to 0.833) | -0.003 | 0.837 | +0.002 | 1.00 | 0.837 | +0.002 | 1.00 |
| phi4_error | 3 | 0.709 (0.516 to 0.818) | -0.090 | 0.811 | -0.118 | 1.25 | 0.808 | -0.071 | 1.81 |
| phi4_error | 5 | 0.730 (0.605 to 0.808) | -0.148 | 0.809 | -0.142 | 1.73 | 0.754 | -0.144 | 2.26 |
| phi4_error | 7 | 0.743 (0.677 to 0.800) | -0.182 | 0.802 | -0.159 | 2.19 | 0.792 | -0.167 | 2.06 |
| phi4_error | 9 | 0.747 (0.730 to 0.769) | -0.205 | 0.769 | -0.194 | 2.32 | 0.769 | -0.194 | 2.32 |

### xnli_bn

| Roster | k | Random mean (2.5 to 97.5 pct) | Random obs minus null | Best-first acc | Obs minus null | n_eff | Family-first acc | Obs minus null | n_eff |
|---|---|---|---|---|---|---|---|---|---|
| no_phi4 | 1 | 0.543 (0.408 to 0.611) | -0.000 | 0.614 | +0.001 | 1.00 | 0.614 | +0.001 | 1.00 |
| no_phi4 | 3 | 0.562 (0.479 to 0.619) | -0.073 | 0.581 | -0.106 | 1.28 | 0.621 | -0.050 | 1.77 |
| no_phi4 | 5 | 0.565 (0.527 to 0.600) | -0.141 | 0.601 | -0.146 | 1.70 | 0.569 | -0.137 | 1.87 |
| no_phi4 | 7 | 0.565 (0.552 to 0.582) | -0.196 | 0.583 | -0.206 | 1.79 | 0.575 | -0.198 | 1.75 |
| phi4_abstain | 1 | 0.542 (0.411 to 0.611) | +0.000 | 0.614 | +0.004 | 1.00 | 0.614 | +0.004 | 1.00 |
| phi4_abstain | 3 | 0.577 (0.483 to 0.634) | -0.052 | 0.581 | -0.107 | 1.28 | 0.621 | -0.041 | 1.77 |
| phi4_abstain | 5 | 0.579 (0.530 to 0.620) | -0.119 | 0.601 | -0.139 | 1.70 | 0.592 | -0.093 | 1.96 |
| phi4_abstain | 7 | 0.577 (0.552 to 0.603) | -0.177 | 0.583 | -0.204 | 1.79 | 0.583 | -0.171 | 1.88 |
| phi4_abstain | 9 | 0.570 (0.570 to 0.570) | -0.228 | 0.570 | -0.228 | 1.90 | 0.570 | -0.228 | 1.90 |
| phi4_error | 1 | 0.542 (0.411 to 0.611) | +0.003 | 0.614 | +0.000 | 1.00 | 0.614 | +0.000 | 1.00 |
| phi4_error | 3 | 0.558 (0.476 to 0.616) | -0.068 | 0.581 | -0.103 | 1.28 | 0.621 | -0.046 | 1.77 |
| phi4_error | 5 | 0.561 (0.514 to 0.601) | -0.133 | 0.601 | -0.134 | 1.70 | 0.562 | -0.120 | 1.96 |
| phi4_error | 7 | 0.559 (0.533 to 0.589) | -0.189 | 0.583 | -0.199 | 1.79 | 0.560 | -0.185 | 1.88 |
| phi4_error | 9 | 0.555 (0.555 to 0.555) | -0.234 | 0.555 | -0.234 | 1.90 | 0.555 | -0.234 | 1.90 |

### english_pooled

| Roster | k | Random mean (2.5 to 97.5 pct) | Random obs minus null | Best-first acc | Obs minus null | n_eff | Family-first acc | Obs minus null | n_eff |
|---|---|---|---|---|---|---|---|---|---|
| no_phi4 | 1 | 0.654 (0.513 to 0.828) | +0.002 | 0.835 | +0.005 | 1.00 | 0.835 | +0.005 | 1.00 |
| no_phi4 | 3 | 0.706 (0.560 to 0.822) | -0.078 | 0.795 | -0.117 | 1.28 | 0.794 | -0.039 | 2.19 |
| no_phi4 | 5 | 0.729 (0.633 to 0.800) | -0.138 | 0.788 | -0.139 | 1.99 | 0.783 | -0.119 | 2.39 |
| no_phi4 | 7 | 0.741 (0.695 to 0.784) | -0.172 | 0.757 | -0.180 | 2.20 | 0.757 | -0.180 | 2.20 |
| no_phi4 | 9 | 0.750 (0.750 to 0.750) | -0.195 | 0.750 | -0.195 | 2.48 | 0.750 | -0.195 | 2.48 |
| phi4_abstain | 1 | 0.668 (0.514 to 0.827) | +0.000 | 0.835 | +0.002 | 1.00 | 0.835 | +0.002 | 1.00 |
| phi4_abstain | 3 | 0.723 (0.574 to 0.823) | -0.078 | 0.834 | -0.092 | 1.45 | 0.822 | -0.060 | 1.92 |
| phi4_abstain | 5 | 0.745 (0.640 to 0.814) | -0.136 | 0.824 | -0.128 | 1.90 | 0.788 | -0.118 | 2.41 |
| phi4_abstain | 7 | 0.758 (0.704 to 0.811) | -0.169 | 0.781 | -0.179 | 2.02 | 0.803 | -0.159 | 2.22 |
| phi4_abstain | 9 | 0.764 (0.748 to 0.783) | -0.190 | 0.783 | -0.182 | 2.46 | 0.783 | -0.182 | 2.46 |
| phi4_error | 1 | 0.668 (0.514 to 0.827) | -0.000 | 0.835 | -0.007 | 1.00 | 0.835 | -0.007 | 1.00 |
| phi4_error | 3 | 0.723 (0.574 to 0.823) | -0.080 | 0.833 | -0.091 | 1.45 | 0.821 | -0.066 | 1.92 |
| phi4_error | 5 | 0.747 (0.641 to 0.816) | -0.137 | 0.824 | -0.124 | 1.90 | 0.787 | -0.115 | 2.41 |
| phi4_error | 7 | 0.758 (0.704 to 0.811) | -0.169 | 0.781 | -0.176 | 2.02 | 0.803 | -0.151 | 2.22 |
| phi4_error | 9 | 0.764 (0.748 to 0.782) | -0.190 | 0.782 | -0.180 | 2.46 | 0.782 | -0.180 | 2.46 |

Orders (pf_as_error):

- no_phi4, mnli_en: best-first Qw14-Q4, Qw7-Q8, Qw7-Q4, GmB-Q8, GmA-Q4, Ll8-Q4, Mi7-Q4, Mi7-Q8, Ll8-Q8; family-first Qw14-Q4, GmB-Q8, Ll8-Q4, Mi7-Q4, Qw7-Q8, Qw7-Q4, GmA-Q4, Mi7-Q8, Ll8-Q8
- no_phi4, snli_en: best-first Qw14-Q4, Qw7-Q8, Qw7-Q4, Ll8-Q4, GmB-Q8, Ll8-Q8, Mi7-Q4, GmA-Q4, Mi7-Q8; family-first Qw14-Q4, Ll8-Q4, GmB-Q8, Mi7-Q4, Qw7-Q8, Qw7-Q4, Ll8-Q8, GmA-Q4, Mi7-Q8
- no_phi4, xnli_bn: best-first Qw14-Q4, Qw7-Q8, Qw7-Q4, GmB-Q8, Ll8-Q4, GmA-Q4, Ll8-Q8, Mi7-Q4; family-first Qw14-Q4, GmB-Q8, Ll8-Q4, Mi7-Q4, Qw7-Q8, Qw7-Q4, GmA-Q4, Ll8-Q8
- no_phi4, english_pooled: best-first Qw14-Q4, Qw7-Q8, Qw7-Q4, Ll8-Q4, GmB-Q8, GmA-Q4, Mi7-Q4, Ll8-Q8, Mi7-Q8; family-first Qw14-Q4, Ll8-Q4, GmB-Q8, Mi7-Q4, Qw7-Q8, Qw7-Q4, GmA-Q4, Ll8-Q8, Mi7-Q8
- phi4_abstain, mnli_en: best-first Qw14-Q4, Phi4-Q4, Qw7-Q8, Qw7-Q4, GmB-Q8, GmA-Q4, Ll8-Q4, Mi7-Q4, Mi7-Q8, Ll8-Q8; family-first Qw14-Q4, Phi4-Q4, GmB-Q8, Ll8-Q4, Mi7-Q4, Qw7-Q8, Qw7-Q4, GmA-Q4, Mi7-Q8, Ll8-Q8
- phi4_abstain, snli_en: best-first Qw14-Q4, Qw7-Q8, Qw7-Q4, Phi4-Q4, Ll8-Q4, GmB-Q8, Ll8-Q8, Mi7-Q4, GmA-Q4, Mi7-Q8; family-first Qw14-Q4, Phi4-Q4, Ll8-Q4, GmB-Q8, Mi7-Q4, Qw7-Q8, Qw7-Q4, Ll8-Q8, GmA-Q4, Mi7-Q8
- phi4_abstain, xnli_bn: best-first Qw14-Q4, Qw7-Q8, Qw7-Q4, GmB-Q8, Ll8-Q4, GmA-Q4, Ll8-Q8, Phi4-Q4, Mi7-Q4; family-first Qw14-Q4, GmB-Q8, Ll8-Q4, Phi4-Q4, Mi7-Q4, Qw7-Q8, Qw7-Q4, GmA-Q4, Ll8-Q8
- phi4_abstain, english_pooled: best-first Qw14-Q4, Phi4-Q4, Qw7-Q8, Qw7-Q4, Ll8-Q4, GmB-Q8, GmA-Q4, Mi7-Q4, Ll8-Q8, Mi7-Q8; family-first Qw14-Q4, Phi4-Q4, Ll8-Q4, GmB-Q8, Mi7-Q4, Qw7-Q8, Qw7-Q4, GmA-Q4, Ll8-Q8, Mi7-Q8
- phi4_error, mnli_en: best-first Qw14-Q4, Phi4-Q4, Qw7-Q8, Qw7-Q4, GmB-Q8, GmA-Q4, Ll8-Q4, Mi7-Q4, Mi7-Q8, Ll8-Q8; family-first Qw14-Q4, Phi4-Q4, GmB-Q8, Ll8-Q4, Mi7-Q4, Qw7-Q8, Qw7-Q4, GmA-Q4, Mi7-Q8, Ll8-Q8
- phi4_error, snli_en: best-first Qw14-Q4, Qw7-Q8, Qw7-Q4, Phi4-Q4, Ll8-Q4, GmB-Q8, Ll8-Q8, Mi7-Q4, GmA-Q4, Mi7-Q8; family-first Qw14-Q4, Phi4-Q4, Ll8-Q4, GmB-Q8, Mi7-Q4, Qw7-Q8, Qw7-Q4, Ll8-Q8, GmA-Q4, Mi7-Q8
- phi4_error, xnli_bn: best-first Qw14-Q4, Qw7-Q8, Qw7-Q4, GmB-Q8, Ll8-Q4, GmA-Q4, Ll8-Q8, Phi4-Q4, Mi7-Q4; family-first Qw14-Q4, GmB-Q8, Ll8-Q4, Phi4-Q4, Mi7-Q4, Qw7-Q8, Qw7-Q4, GmA-Q4, Ll8-Q8
- phi4_error, english_pooled: best-first Qw14-Q4, Phi4-Q4, Qw7-Q8, Qw7-Q4, Ll8-Q4, GmB-Q8, GmA-Q4, Mi7-Q4, Ll8-Q8, Mi7-Q8; family-first Qw14-Q4, Phi4-Q4, Ll8-Q4, GmB-Q8, Mi7-Q4, Qw7-Q8, Qw7-Q4, GmA-Q4, Ll8-Q8, Mi7-Q8

## 4. Same-family pairs and H3

| Variant | Roster | Set | Pair | phi | Label agreement |
|---|---|---|---|---|---|
| pf_as_error | no_phi4 | mnli_en | Qwen 7B Q4 vs Q8 | 0.847 | 0.942 |
| pf_as_error | no_phi4 | mnli_en | Llama 8B Q4 vs Q8 | 0.388 | 0.641 |
| pf_as_error | no_phi4 | mnli_en | Mistral 7B Q4 vs Q8 | 0.736 | 0.817 |
| pf_as_error | no_phi4 | mnli_en | Gemma E4B Q4 vs Q8 (different builds) | 0.895 | 0.948 |
| pf_as_error | no_phi4 | mnli_en | Qwen 7B Q4 vs 14B Q4 | 0.522 | 0.829 |
| pf_as_error | no_phi4 | mnli_en | Qwen 7B Q8 vs 14B Q4 | 0.541 | 0.846 |
| pf_as_error | no_phi4 | snli_en | Qwen 7B Q4 vs Q8 | 0.877 | 0.960 |
| pf_as_error | no_phi4 | snli_en | Llama 8B Q4 vs Q8 | 0.249 | 0.611 |
| pf_as_error | no_phi4 | snli_en | Mistral 7B Q4 vs Q8 | 0.719 | 0.840 |
| pf_as_error | no_phi4 | snli_en | Gemma E4B Q4 vs Q8 (different builds) | 0.906 | 0.953 |
| pf_as_error | no_phi4 | snli_en | Qwen 7B Q4 vs 14B Q4 | 0.603 | 0.876 |
| pf_as_error | no_phi4 | snli_en | Qwen 7B Q8 vs 14B Q4 | 0.631 | 0.890 |
| pf_as_error | no_phi4 | xnli_bn | Qwen 7B Q4 vs Q8 | 0.868 | 0.929 |
| pf_as_error | no_phi4 | xnli_bn | Llama 8B Q4 vs Q8 | 0.504 | 0.686 |
| pf_as_error | no_phi4 | xnli_bn | Mistral 7B Q4 vs Q8 | 0.838 | 0.889 |
| pf_as_error | no_phi4 | xnli_bn | Gemma E4B Q4 vs Q8 (different builds) | 0.924 | 0.961 |
| pf_as_error | no_phi4 | xnli_bn | Qwen 7B Q4 vs 14B Q4 | 0.567 | 0.777 |
| pf_as_error | no_phi4 | xnli_bn | Qwen 7B Q8 vs 14B Q4 | 0.581 | 0.789 |
| pf_as_error | no_phi4 | english_pooled | Qwen 7B Q4 vs Q8 | 0.862 | 0.951 |
| pf_as_error | no_phi4 | english_pooled | Llama 8B Q4 vs Q8 | 0.320 | 0.626 |
| pf_as_error | no_phi4 | english_pooled | Mistral 7B Q4 vs Q8 | 0.726 | 0.829 |
| pf_as_error | no_phi4 | english_pooled | Gemma E4B Q4 vs Q8 (different builds) | 0.901 | 0.951 |
| pf_as_error | no_phi4 | english_pooled | Qwen 7B Q4 vs 14B Q4 | 0.560 | 0.853 |
| pf_as_error | no_phi4 | english_pooled | Qwen 7B Q8 vs 14B Q4 | 0.584 | 0.868 |
| pf_as_error | phi4_abstain | mnli_en | Qwen 7B Q4 vs Q8 | 0.847 | 0.942 |
| pf_as_error | phi4_abstain | mnli_en | Llama 8B Q4 vs Q8 | 0.388 | 0.641 |
| pf_as_error | phi4_abstain | mnli_en | Mistral 7B Q4 vs Q8 | 0.736 | 0.817 |
| pf_as_error | phi4_abstain | mnli_en | Gemma E4B Q4 vs Q8 (different builds) | 0.895 | 0.948 |
| pf_as_error | phi4_abstain | mnli_en | Qwen 7B Q4 vs 14B Q4 | 0.522 | 0.829 |
| pf_as_error | phi4_abstain | mnli_en | Qwen 7B Q8 vs 14B Q4 | 0.541 | 0.846 |
| pf_as_error | phi4_abstain | mnli_en | Qwen 14B Q4 vs Phi4 14B Q4 | 0.480 | 0.851 |
| pf_as_error | phi4_abstain | snli_en | Qwen 7B Q4 vs Q8 | 0.877 | 0.960 |
| pf_as_error | phi4_abstain | snli_en | Llama 8B Q4 vs Q8 | 0.249 | 0.611 |
| pf_as_error | phi4_abstain | snli_en | Mistral 7B Q4 vs Q8 | 0.719 | 0.840 |
| pf_as_error | phi4_abstain | snli_en | Gemma E4B Q4 vs Q8 (different builds) | 0.906 | 0.953 |
| pf_as_error | phi4_abstain | snli_en | Qwen 7B Q4 vs 14B Q4 | 0.603 | 0.876 |
| pf_as_error | phi4_abstain | snli_en | Qwen 7B Q8 vs 14B Q4 | 0.631 | 0.890 |
| pf_as_error | phi4_abstain | snli_en | Qwen 14B Q4 vs Phi4 14B Q4 | 0.566 | 0.850 |
| pf_as_error | phi4_abstain | xnli_bn | Qwen 7B Q4 vs Q8 | 0.868 | 0.929 |
| pf_as_error | phi4_abstain | xnli_bn | Llama 8B Q4 vs Q8 | 0.504 | 0.686 |
| pf_as_error | phi4_abstain | xnli_bn | Mistral 7B Q4 vs Q8 | 0.838 | 0.889 |
| pf_as_error | phi4_abstain | xnli_bn | Gemma E4B Q4 vs Q8 (different builds) | 0.924 | 0.961 |
| pf_as_error | phi4_abstain | xnli_bn | Qwen 7B Q4 vs 14B Q4 | 0.567 | 0.777 |
| pf_as_error | phi4_abstain | xnli_bn | Qwen 7B Q8 vs 14B Q4 | 0.581 | 0.789 |
| pf_as_error | phi4_abstain | xnli_bn | Qwen 14B Q4 vs Phi4 14B Q4 | 0.532 | 0.615 |
| pf_as_error | phi4_abstain | english_pooled | Qwen 7B Q4 vs Q8 | 0.862 | 0.951 |
| pf_as_error | phi4_abstain | english_pooled | Llama 8B Q4 vs Q8 | 0.320 | 0.626 |
| pf_as_error | phi4_abstain | english_pooled | Mistral 7B Q4 vs Q8 | 0.726 | 0.829 |
| pf_as_error | phi4_abstain | english_pooled | Gemma E4B Q4 vs Q8 (different builds) | 0.901 | 0.951 |
| pf_as_error | phi4_abstain | english_pooled | Qwen 7B Q4 vs 14B Q4 | 0.560 | 0.853 |
| pf_as_error | phi4_abstain | english_pooled | Qwen 7B Q8 vs 14B Q4 | 0.584 | 0.868 |
| pf_as_error | phi4_abstain | english_pooled | Qwen 14B Q4 vs Phi4 14B Q4 | 0.522 | 0.851 |
| pf_as_error | phi4_error | mnli_en | Qwen 7B Q4 vs Q8 | 0.847 | 0.942 |
| pf_as_error | phi4_error | mnli_en | Llama 8B Q4 vs Q8 | 0.388 | 0.641 |
| pf_as_error | phi4_error | mnli_en | Mistral 7B Q4 vs Q8 | 0.736 | 0.817 |
| pf_as_error | phi4_error | mnli_en | Gemma E4B Q4 vs Q8 (different builds) | 0.895 | 0.948 |
| pf_as_error | phi4_error | mnli_en | Qwen 7B Q4 vs 14B Q4 | 0.522 | 0.829 |
| pf_as_error | phi4_error | mnli_en | Qwen 7B Q8 vs 14B Q4 | 0.541 | 0.846 |
| pf_as_error | phi4_error | mnli_en | Qwen 14B Q4 vs Phi4 14B Q4 | 0.480 | 0.851 |
| pf_as_error | phi4_error | snli_en | Qwen 7B Q4 vs Q8 | 0.877 | 0.960 |
| pf_as_error | phi4_error | snli_en | Llama 8B Q4 vs Q8 | 0.249 | 0.611 |
| pf_as_error | phi4_error | snli_en | Mistral 7B Q4 vs Q8 | 0.719 | 0.840 |
| pf_as_error | phi4_error | snli_en | Gemma E4B Q4 vs Q8 (different builds) | 0.906 | 0.953 |
| pf_as_error | phi4_error | snli_en | Qwen 7B Q4 vs 14B Q4 | 0.603 | 0.876 |
| pf_as_error | phi4_error | snli_en | Qwen 7B Q8 vs 14B Q4 | 0.631 | 0.890 |
| pf_as_error | phi4_error | snli_en | Qwen 14B Q4 vs Phi4 14B Q4 | 0.566 | 0.850 |
| pf_as_error | phi4_error | xnli_bn | Qwen 7B Q4 vs Q8 | 0.868 | 0.929 |
| pf_as_error | phi4_error | xnli_bn | Llama 8B Q4 vs Q8 | 0.504 | 0.686 |
| pf_as_error | phi4_error | xnli_bn | Mistral 7B Q4 vs Q8 | 0.838 | 0.889 |
| pf_as_error | phi4_error | xnli_bn | Gemma E4B Q4 vs Q8 (different builds) | 0.924 | 0.961 |
| pf_as_error | phi4_error | xnli_bn | Qwen 7B Q4 vs 14B Q4 | 0.567 | 0.777 |
| pf_as_error | phi4_error | xnli_bn | Qwen 7B Q8 vs 14B Q4 | 0.581 | 0.789 |
| pf_as_error | phi4_error | xnli_bn | Qwen 14B Q4 vs Phi4 14B Q4 | 0.532 | 0.754 |
| pf_as_error | phi4_error | english_pooled | Qwen 7B Q4 vs Q8 | 0.862 | 0.951 |
| pf_as_error | phi4_error | english_pooled | Llama 8B Q4 vs Q8 | 0.320 | 0.626 |
| pf_as_error | phi4_error | english_pooled | Mistral 7B Q4 vs Q8 | 0.726 | 0.829 |
| pf_as_error | phi4_error | english_pooled | Gemma E4B Q4 vs Q8 (different builds) | 0.901 | 0.951 |
| pf_as_error | phi4_error | english_pooled | Qwen 7B Q4 vs 14B Q4 | 0.560 | 0.853 |
| pf_as_error | phi4_error | english_pooled | Qwen 7B Q8 vs 14B Q4 | 0.584 | 0.868 |
| pf_as_error | phi4_error | english_pooled | Qwen 14B Q4 vs Phi4 14B Q4 | 0.522 | 0.851 |
| pf_excluded | no_phi4 | mnli_en | Qwen 7B Q4 vs Q8 | 0.847 | 0.943 |
| pf_excluded | no_phi4 | mnli_en | Llama 8B Q4 vs Q8 | 0.387 | 0.641 |
| pf_excluded | no_phi4 | mnli_en | Mistral 7B Q4 vs Q8 | 0.736 | 0.817 |
| pf_excluded | no_phi4 | mnli_en | Gemma E4B Q4 vs Q8 (different builds) | 0.895 | 0.949 |
| pf_excluded | no_phi4 | mnli_en | Qwen 7B Q4 vs 14B Q4 | 0.523 | 0.830 |
| pf_excluded | no_phi4 | mnli_en | Qwen 7B Q8 vs 14B Q4 | 0.543 | 0.847 |
| pf_excluded | no_phi4 | snli_en | Qwen 7B Q4 vs Q8 | 0.877 | 0.960 |
| pf_excluded | no_phi4 | snli_en | Llama 8B Q4 vs Q8 | 0.249 | 0.611 |
| pf_excluded | no_phi4 | snli_en | Mistral 7B Q4 vs Q8 | 0.719 | 0.840 |
| pf_excluded | no_phi4 | snli_en | Gemma E4B Q4 vs Q8 (different builds) | 0.906 | 0.953 |
| pf_excluded | no_phi4 | snli_en | Qwen 7B Q4 vs 14B Q4 | 0.603 | 0.876 |
| pf_excluded | no_phi4 | snli_en | Qwen 7B Q8 vs 14B Q4 | 0.631 | 0.890 |
| pf_excluded | no_phi4 | xnli_bn | Qwen 7B Q4 vs Q8 | 0.866 | 0.928 |
| pf_excluded | no_phi4 | xnli_bn | Llama 8B Q4 vs Q8 | 0.528 | 0.715 |
| pf_excluded | no_phi4 | xnli_bn | Mistral 7B Q4 vs Q8 | 0.842 | 0.890 |
| pf_excluded | no_phi4 | xnli_bn | Gemma E4B Q4 vs Q8 (different builds) | 0.920 | 0.959 |
| pf_excluded | no_phi4 | xnli_bn | Qwen 7B Q4 vs 14B Q4 | 0.566 | 0.777 |
| pf_excluded | no_phi4 | xnli_bn | Qwen 7B Q8 vs 14B Q4 | 0.582 | 0.789 |
| pf_excluded | no_phi4 | english_pooled | Qwen 7B Q4 vs Q8 | 0.861 | 0.952 |
| pf_excluded | no_phi4 | english_pooled | Llama 8B Q4 vs Q8 | 0.319 | 0.626 |
| pf_excluded | no_phi4 | english_pooled | Mistral 7B Q4 vs Q8 | 0.726 | 0.828 |
| pf_excluded | no_phi4 | english_pooled | Gemma E4B Q4 vs Q8 (different builds) | 0.900 | 0.951 |
| pf_excluded | no_phi4 | english_pooled | Qwen 7B Q4 vs 14B Q4 | 0.561 | 0.853 |
| pf_excluded | no_phi4 | english_pooled | Qwen 7B Q8 vs 14B Q4 | 0.585 | 0.868 |
| pf_excluded | phi4 | mnli_en | Qwen 7B Q4 vs Q8 | 0.846 | 0.943 |
| pf_excluded | phi4 | mnli_en | Llama 8B Q4 vs Q8 | 0.386 | 0.640 |
| pf_excluded | phi4 | mnli_en | Mistral 7B Q4 vs Q8 | 0.735 | 0.818 |
| pf_excluded | phi4 | mnli_en | Gemma E4B Q4 vs Q8 (different builds) | 0.895 | 0.949 |
| pf_excluded | phi4 | mnli_en | Qwen 7B Q4 vs 14B Q4 | 0.525 | 0.831 |
| pf_excluded | phi4 | mnli_en | Qwen 7B Q8 vs 14B Q4 | 0.545 | 0.848 |
| pf_excluded | phi4 | mnli_en | Qwen 14B Q4 vs Phi4 14B Q4 | 0.485 | 0.853 |
| pf_excluded | phi4 | snli_en | Qwen 7B Q4 vs Q8 | 0.877 | 0.960 |
| pf_excluded | phi4 | snli_en | Llama 8B Q4 vs Q8 | 0.249 | 0.611 |
| pf_excluded | phi4 | snli_en | Mistral 7B Q4 vs Q8 | 0.719 | 0.840 |
| pf_excluded | phi4 | snli_en | Gemma E4B Q4 vs Q8 (different builds) | 0.906 | 0.953 |
| pf_excluded | phi4 | snli_en | Qwen 7B Q4 vs 14B Q4 | 0.603 | 0.876 |
| pf_excluded | phi4 | snli_en | Qwen 7B Q8 vs 14B Q4 | 0.631 | 0.890 |
| pf_excluded | phi4 | snli_en | Qwen 14B Q4 vs Phi4 14B Q4 | 0.566 | 0.850 |
| pf_excluded | phi4 | xnli_bn | Qwen 7B Q4 vs Q8 | 0.875 | 0.933 |
| pf_excluded | phi4 | xnli_bn | Llama 8B Q4 vs Q8 | 0.566 | 0.739 |
| pf_excluded | phi4 | xnli_bn | Mistral 7B Q4 vs Q8 | 0.837 | 0.895 |
| pf_excluded | phi4 | xnli_bn | Gemma E4B Q4 vs Q8 (different builds) | 0.943 | 0.972 |
| pf_excluded | phi4 | xnli_bn | Qwen 7B Q4 vs 14B Q4 | 0.648 | 0.823 |
| pf_excluded | phi4 | xnli_bn | Qwen 7B Q8 vs 14B Q4 | 0.657 | 0.835 |
| pf_excluded | phi4 | xnli_bn | Qwen 14B Q4 vs Phi4 14B Q4 | 0.652 | 0.842 |
| pf_excluded | phi4 | english_pooled | Qwen 7B Q4 vs Q8 | 0.861 | 0.952 |
| pf_excluded | phi4 | english_pooled | Llama 8B Q4 vs Q8 | 0.319 | 0.626 |
| pf_excluded | phi4 | english_pooled | Mistral 7B Q4 vs Q8 | 0.726 | 0.829 |
| pf_excluded | phi4 | english_pooled | Gemma E4B Q4 vs Q8 (different builds) | 0.900 | 0.951 |
| pf_excluded | phi4 | english_pooled | Qwen 7B Q4 vs 14B Q4 | 0.562 | 0.853 |
| pf_excluded | phi4 | english_pooled | Qwen 7B Q8 vs 14B Q4 | 0.586 | 0.869 |
| pf_excluded | phi4 | english_pooled | Qwen 14B Q4 vs Phi4 14B Q4 | 0.524 | 0.851 |

Same-family against cross-family mean phi. Phi4 is the only phi4 family member, so adding it adds cross-family pairs only. Bootstrap CI over items.

| Variant | Roster | Set | Excluded | Same pairs | Cross pairs | Same | Cross | Same minus cross (95% CI) |
|---|---|---|---|---|---|---|---|---|
| pf_as_error | no_phi4 | mnli_en | none | 6 | 30 | 0.655 | 0.249 | +0.406 (0.375 to 0.436) |
| pf_as_error | no_phi4 | mnli_en | llama3.1 | 5 | 16 | 0.708 | 0.375 | +0.333 (0.300 to 0.368) |
| pf_as_error | no_phi4 | snli_en | none | 6 | 30 | 0.664 | 0.277 | +0.387 (0.356 to 0.416) |
| pf_as_error | no_phi4 | snli_en | llama3.1 | 5 | 16 | 0.747 | 0.382 | +0.365 (0.329 to 0.401) |
| pf_as_error | no_phi4 | xnli_bn | none | 6 | 30 | 0.714 | 0.447 | +0.267 (0.243 to 0.292) |
| pf_as_error | no_phi4 | xnli_bn | llama3.1 | 5 | 16 | 0.755 | 0.532 | +0.223 (0.199 to 0.251) |
| pf_as_error | no_phi4 | english_pooled | none | 6 | 30 | 0.658 | 0.262 | +0.397 (0.375 to 0.418) |
| pf_as_error | no_phi4 | english_pooled | llama3.1 | 5 | 16 | 0.726 | 0.377 | +0.350 (0.326 to 0.375) |
| pf_as_error | phi4_abstain | mnli_en | none | 6 | 39 | 0.655 | 0.261 | +0.394 (0.364 to 0.423) |
| pf_as_error | phi4_abstain | mnli_en | llama3.1 | 5 | 23 | 0.708 | 0.363 | +0.346 (0.315 to 0.379) |
| pf_as_error | phi4_abstain | snli_en | none | 6 | 39 | 0.664 | 0.312 | +0.353 (0.325 to 0.381) |
| pf_as_error | phi4_abstain | snli_en | llama3.1 | 5 | 23 | 0.747 | 0.414 | +0.333 (0.300 to 0.365) |
| pf_as_error | phi4_abstain | xnli_bn | none | 6 | 39 | 0.714 | 0.443 | +0.271 (0.248 to 0.295) |
| pf_as_error | phi4_abstain | xnli_bn | llama3.1 | 5 | 23 | 0.755 | 0.505 | +0.250 (0.226 to 0.275) |
| pf_as_error | phi4_abstain | english_pooled | none | 6 | 39 | 0.658 | 0.285 | +0.373 (0.353 to 0.394) |
| pf_as_error | phi4_abstain | english_pooled | llama3.1 | 5 | 23 | 0.726 | 0.388 | +0.339 (0.316 to 0.361) |
| pf_as_error | phi4_error | mnli_en | none | 6 | 39 | 0.655 | 0.261 | +0.394 (0.366 to 0.422) |
| pf_as_error | phi4_error | mnli_en | llama3.1 | 5 | 23 | 0.708 | 0.363 | +0.346 (0.315 to 0.376) |
| pf_as_error | phi4_error | snli_en | none | 6 | 39 | 0.664 | 0.312 | +0.353 (0.324 to 0.379) |
| pf_as_error | phi4_error | snli_en | llama3.1 | 5 | 23 | 0.747 | 0.414 | +0.333 (0.300 to 0.367) |
| pf_as_error | phi4_error | xnli_bn | none | 6 | 39 | 0.714 | 0.443 | +0.271 (0.247 to 0.295) |
| pf_as_error | phi4_error | xnli_bn | llama3.1 | 5 | 23 | 0.755 | 0.505 | +0.250 (0.224 to 0.276) |
| pf_as_error | phi4_error | english_pooled | none | 6 | 39 | 0.658 | 0.285 | +0.373 (0.353 to 0.394) |
| pf_as_error | phi4_error | english_pooled | llama3.1 | 5 | 23 | 0.726 | 0.388 | +0.339 (0.317 to 0.360) |
| pf_excluded | no_phi4 | mnli_en | none | 6 | 30 | 0.655 | 0.248 | +0.407 (0.377 to 0.435) |
| pf_excluded | no_phi4 | mnli_en | llama3.1 | 5 | 16 | 0.709 | 0.374 | +0.334 (0.303 to 0.368) |
| pf_excluded | no_phi4 | snli_en | none | 6 | 30 | 0.664 | 0.277 | +0.387 (0.356 to 0.418) |
| pf_excluded | no_phi4 | snli_en | llama3.1 | 5 | 16 | 0.747 | 0.382 | +0.365 (0.331 to 0.403) |
| pf_excluded | no_phi4 | xnli_bn | none | 6 | 30 | 0.718 | 0.450 | +0.268 (0.242 to 0.293) |
| pf_excluded | no_phi4 | xnli_bn | llama3.1 | 5 | 16 | 0.755 | 0.528 | +0.227 (0.199 to 0.254) |
| pf_excluded | no_phi4 | english_pooled | none | 6 | 30 | 0.659 | 0.261 | +0.397 (0.375 to 0.419) |
| pf_excluded | no_phi4 | english_pooled | llama3.1 | 5 | 16 | 0.727 | 0.376 | +0.350 (0.325 to 0.374) |
| pf_excluded | phi4 | mnli_en | none | 6 | 39 | 0.655 | 0.260 | +0.396 (0.369 to 0.424) |
| pf_excluded | phi4 | mnli_en | llama3.1 | 5 | 23 | 0.709 | 0.362 | +0.347 (0.316 to 0.380) |
| pf_excluded | phi4 | snli_en | none | 6 | 39 | 0.664 | 0.312 | +0.353 (0.323 to 0.380) |
| pf_excluded | phi4 | snli_en | llama3.1 | 5 | 23 | 0.747 | 0.414 | +0.333 (0.298 to 0.364) |
| pf_excluded | phi4 | xnli_bn | none | 6 | 39 | 0.754 | 0.507 | +0.247 (0.220 to 0.275) |
| pf_excluded | phi4 | xnli_bn | llama3.1 | 5 | 23 | 0.792 | 0.579 | +0.213 (0.184 to 0.241) |
| pf_excluded | phi4 | english_pooled | none | 6 | 39 | 0.659 | 0.285 | +0.374 (0.353 to 0.394) |
| pf_excluded | phi4 | english_pooled | llama3.1 | 5 | 23 | 0.727 | 0.388 | +0.339 (0.317 to 0.363) |

## 4b. Committee against best single member, exact McNemar (primary members)

Best single member: top primary member by dev accuracy on the set. b: only the committee right; c: only the single member right. Two-sided, no multiplicity correction.

| Variant | Roster | Set | Committee | k | Committee acc | Single | Single acc | b | c | p |
|---|---|---|---|---|---|---|---|---|---|---|
| pf_as_error | no_phi4 | mnli_en | best_first | 3 | 0.780 | Qw14-Q4 | 0.833 | 37 | 90 | 2.9e-06 |
| pf_as_error | no_phi4 | mnli_en | best_first | 5 | 0.752 | Qw14-Q4 | 0.833 | 19 | 100 | 1.8e-14 |
| pf_as_error | no_phi4 | mnli_en | best_first | 9 | 0.761 | Qw14-Q4 | 0.833 | 26 | 98 | 5e-11 |
| pf_as_error | no_phi4 | mnli_en | family_first | 3 | 0.806 | Qw14-Q4 | 0.833 | 22 | 49 | 0.0018 |
| pf_as_error | no_phi4 | mnli_en | family_first | 5 | 0.794 | Qw14-Q4 | 0.833 | 23 | 62 | 2.8e-05 |
| pf_as_error | no_phi4 | mnli_en | family_first | 9 | 0.761 | Qw14-Q4 | 0.833 | 26 | 98 | 5e-11 |
| pf_as_error | no_phi4 | snli_en | best_first | 3 | 0.811 | Qw14-Q4 | 0.837 | 34 | 60 | 0.0095 |
| pf_as_error | no_phi4 | snli_en | best_first | 5 | 0.794 | Qw14-Q4 | 0.837 | 26 | 69 | 1.2e-05 |
| pf_as_error | no_phi4 | snli_en | best_first | 9 | 0.739 | Qw14-Q4 | 0.837 | 23 | 121 | 2.9e-17 |
| pf_as_error | no_phi4 | snli_en | family_first | 3 | 0.782 | Qw14-Q4 | 0.837 | 23 | 78 | 3.6e-08 |
| pf_as_error | no_phi4 | snli_en | family_first | 5 | 0.773 | Qw14-Q4 | 0.837 | 21 | 85 | 2.6e-10 |
| pf_as_error | no_phi4 | snli_en | family_first | 9 | 0.739 | Qw14-Q4 | 0.837 | 23 | 121 | 2.9e-17 |
| pf_as_error | no_phi4 | xnli_bn | best_first | 3 | 0.581 | Qw14-Q4 | 0.614 | 70 | 103 | 0.015 |
| pf_as_error | no_phi4 | xnli_bn | best_first | 5 | 0.601 | Qw14-Q4 | 0.614 | 69 | 82 | 0.33 |
| pf_as_error | no_phi4 | xnli_bn | best_first | 8 | 0.560 | Qw14-Q4 | 0.614 | 33 | 87 | 8.7e-07 |
| pf_as_error | no_phi4 | xnli_bn | family_first | 3 | 0.621 | Qw14-Q4 | 0.614 | 46 | 39 | 0.52 |
| pf_as_error | no_phi4 | xnli_bn | family_first | 5 | 0.569 | Qw14-Q4 | 0.614 | 32 | 77 | 1.9e-05 |
| pf_as_error | no_phi4 | xnli_bn | family_first | 8 | 0.560 | Qw14-Q4 | 0.614 | 33 | 87 | 8.7e-07 |
| pf_as_error | no_phi4 | english_pooled | best_first | 3 | 0.795 | Qw14-Q4 | 0.835 | 71 | 150 | 1.1e-07 |
| pf_as_error | no_phi4 | english_pooled | best_first | 5 | 0.788 | Qw14-Q4 | 0.835 | 55 | 149 | 3.3e-11 |
| pf_as_error | no_phi4 | english_pooled | best_first | 9 | 0.750 | Qw14-Q4 | 0.835 | 49 | 219 | 7.9e-27 |
| pf_as_error | no_phi4 | english_pooled | family_first | 3 | 0.794 | Qw14-Q4 | 0.835 | 45 | 127 | 3e-10 |
| pf_as_error | no_phi4 | english_pooled | family_first | 5 | 0.783 | Qw14-Q4 | 0.835 | 44 | 147 | 3.6e-14 |
| pf_as_error | no_phi4 | english_pooled | family_first | 9 | 0.750 | Qw14-Q4 | 0.835 | 49 | 219 | 7.9e-27 |
| pf_as_error | phi4_abstain | mnli_en | best_first | 3 | 0.845 | Qw14-Q4 | 0.833 | 31 | 19 | 0.12 |
| pf_as_error | phi4_abstain | mnli_en | best_first | 5 | 0.794 | Qw14-Q4 | 0.833 | 35 | 74 | 0.00024 |
| pf_as_error | phi4_abstain | mnli_en | best_first | 10 | 0.790 | Qw14-Q4 | 0.833 | 28 | 71 | 1.8e-05 |
| pf_as_error | phi4_abstain | mnli_en | family_first | 3 | 0.825 | Qw14-Q4 | 0.833 | 23 | 31 | 0.34 |
| pf_as_error | phi4_abstain | mnli_en | family_first | 5 | 0.822 | Qw14-Q4 | 0.833 | 35 | 46 | 0.27 |
| pf_as_error | phi4_abstain | mnli_en | family_first | 10 | 0.790 | Qw14-Q4 | 0.833 | 28 | 71 | 1.8e-05 |
| pf_as_error | phi4_abstain | snli_en | best_first | 3 | 0.811 | Qw14-Q4 | 0.837 | 34 | 60 | 0.0095 |
| pf_as_error | phi4_abstain | snli_en | best_first | 5 | 0.809 | Qw14-Q4 | 0.837 | 26 | 54 | 0.0023 |
| pf_as_error | phi4_abstain | snli_en | best_first | 10 | 0.762 | Qw14-Q4 | 0.837 | 19 | 94 | 4e-13 |
| pf_as_error | phi4_abstain | snli_en | family_first | 3 | 0.808 | Qw14-Q4 | 0.837 | 27 | 56 | 0.0019 |
| pf_as_error | phi4_abstain | snli_en | family_first | 5 | 0.754 | Qw14-Q4 | 0.837 | 20 | 103 | 1.2e-14 |
| pf_as_error | phi4_abstain | snli_en | family_first | 10 | 0.762 | Qw14-Q4 | 0.837 | 19 | 94 | 4e-13 |
| pf_as_error | phi4_abstain | xnli_bn | best_first | 3 | 0.581 | Qw14-Q4 | 0.614 | 70 | 103 | 0.015 |
| pf_as_error | phi4_abstain | xnli_bn | best_first | 5 | 0.601 | Qw14-Q4 | 0.614 | 69 | 82 | 0.33 |
| pf_as_error | phi4_abstain | xnli_bn | best_first | 9 | 0.570 | Qw14-Q4 | 0.614 | 44 | 88 | 0.00016 |
| pf_as_error | phi4_abstain | xnli_bn | family_first | 3 | 0.621 | Qw14-Q4 | 0.614 | 46 | 39 | 0.52 |
| pf_as_error | phi4_abstain | xnli_bn | family_first | 5 | 0.592 | Qw14-Q4 | 0.614 | 25 | 47 | 0.013 |
| pf_as_error | phi4_abstain | xnli_bn | family_first | 9 | 0.570 | Qw14-Q4 | 0.614 | 44 | 88 | 0.00016 |
| pf_as_error | phi4_abstain | english_pooled | best_first | 3 | 0.834 | Qw14-Q4 | 0.835 | 52 | 55 | 0.85 |
| pf_as_error | phi4_abstain | english_pooled | best_first | 5 | 0.824 | Qw14-Q4 | 0.835 | 67 | 89 | 0.092 |
| pf_as_error | phi4_abstain | english_pooled | best_first | 10 | 0.776 | Qw14-Q4 | 0.835 | 47 | 165 | 1.4e-16 |
| pf_as_error | phi4_abstain | english_pooled | family_first | 3 | 0.822 | Qw14-Q4 | 0.835 | 70 | 97 | 0.044 |
| pf_as_error | phi4_abstain | english_pooled | family_first | 5 | 0.788 | Qw14-Q4 | 0.835 | 55 | 149 | 3.3e-11 |
| pf_as_error | phi4_abstain | english_pooled | family_first | 10 | 0.776 | Qw14-Q4 | 0.835 | 47 | 165 | 1.4e-16 |
| pf_as_error | phi4_error | mnli_en | best_first | 3 | 0.844 | Qw14-Q4 | 0.833 | 31 | 20 | 0.16 |
| pf_as_error | phi4_error | mnli_en | best_first | 5 | 0.793 | Qw14-Q4 | 0.833 | 35 | 75 | 0.00017 |
| pf_as_error | phi4_error | mnli_en | best_first | 10 | 0.789 | Qw14-Q4 | 0.833 | 28 | 72 | 1.3e-05 |
| pf_as_error | phi4_error | mnli_en | family_first | 3 | 0.825 | Qw14-Q4 | 0.833 | 23 | 31 | 0.34 |
| pf_as_error | phi4_error | mnli_en | family_first | 5 | 0.821 | Qw14-Q4 | 0.833 | 35 | 47 | 0.22 |
| pf_as_error | phi4_error | mnli_en | family_first | 10 | 0.789 | Qw14-Q4 | 0.833 | 28 | 72 | 1.3e-05 |
| pf_as_error | phi4_error | snli_en | best_first | 3 | 0.811 | Qw14-Q4 | 0.837 | 34 | 60 | 0.0095 |
| pf_as_error | phi4_error | snli_en | best_first | 5 | 0.809 | Qw14-Q4 | 0.837 | 26 | 54 | 0.0023 |
| pf_as_error | phi4_error | snli_en | best_first | 10 | 0.762 | Qw14-Q4 | 0.837 | 19 | 94 | 4e-13 |
| pf_as_error | phi4_error | snli_en | family_first | 3 | 0.808 | Qw14-Q4 | 0.837 | 27 | 56 | 0.0019 |
| pf_as_error | phi4_error | snli_en | family_first | 5 | 0.754 | Qw14-Q4 | 0.837 | 20 | 103 | 1.2e-14 |
| pf_as_error | phi4_error | snli_en | family_first | 10 | 0.762 | Qw14-Q4 | 0.837 | 19 | 94 | 4e-13 |
| pf_as_error | phi4_error | xnli_bn | best_first | 3 | 0.581 | Qw14-Q4 | 0.614 | 70 | 103 | 0.015 |
| pf_as_error | phi4_error | xnli_bn | best_first | 5 | 0.601 | Qw14-Q4 | 0.614 | 69 | 82 | 0.33 |
| pf_as_error | phi4_error | xnli_bn | best_first | 9 | 0.555 | Qw14-Q4 | 0.614 | 40 | 99 | 6e-07 |
| pf_as_error | phi4_error | xnli_bn | family_first | 3 | 0.621 | Qw14-Q4 | 0.614 | 46 | 39 | 0.52 |
| pf_as_error | phi4_error | xnli_bn | family_first | 5 | 0.562 | Qw14-Q4 | 0.614 | 21 | 73 | 6.7e-08 |
| pf_as_error | phi4_error | xnli_bn | family_first | 9 | 0.555 | Qw14-Q4 | 0.614 | 40 | 99 | 6e-07 |
| pf_as_error | phi4_error | english_pooled | best_first | 3 | 0.833 | Qw14-Q4 | 0.835 | 52 | 56 | 0.77 |
| pf_as_error | phi4_error | english_pooled | best_first | 5 | 0.824 | Qw14-Q4 | 0.835 | 67 | 89 | 0.092 |
| pf_as_error | phi4_error | english_pooled | best_first | 10 | 0.775 | Qw14-Q4 | 0.835 | 47 | 166 | 9.1e-17 |
| pf_as_error | phi4_error | english_pooled | family_first | 3 | 0.821 | Qw14-Q4 | 0.835 | 70 | 99 | 0.031 |
| pf_as_error | phi4_error | english_pooled | family_first | 5 | 0.787 | Qw14-Q4 | 0.835 | 55 | 150 | 2.3e-11 |
| pf_as_error | phi4_error | english_pooled | family_first | 10 | 0.775 | Qw14-Q4 | 0.835 | 47 | 166 | 9.1e-17 |
| pf_excluded | no_phi4 | mnli_en | best_first | 3 | 0.780 | Qw14-Q4 | 0.833 | 37 | 90 | 2.9e-06 |
| pf_excluded | no_phi4 | mnli_en | best_first | 5 | 0.753 | Qw14-Q4 | 0.833 | 19 | 99 | 3.1e-14 |
| pf_excluded | no_phi4 | mnli_en | best_first | 9 | 0.762 | Qw14-Q4 | 0.833 | 26 | 97 | 8e-11 |
| pf_excluded | no_phi4 | mnli_en | family_first | 3 | 0.806 | Qw14-Q4 | 0.833 | 22 | 49 | 0.0018 |
| pf_excluded | no_phi4 | mnli_en | family_first | 5 | 0.795 | Qw14-Q4 | 0.833 | 23 | 61 | 4.1e-05 |
| pf_excluded | no_phi4 | mnli_en | family_first | 9 | 0.762 | Qw14-Q4 | 0.833 | 26 | 97 | 8e-11 |
| pf_excluded | no_phi4 | snli_en | best_first | 3 | 0.811 | Qw14-Q4 | 0.837 | 34 | 60 | 0.0095 |
| pf_excluded | no_phi4 | snli_en | best_first | 5 | 0.794 | Qw14-Q4 | 0.837 | 26 | 69 | 1.2e-05 |
| pf_excluded | no_phi4 | snli_en | best_first | 9 | 0.739 | Qw14-Q4 | 0.837 | 23 | 121 | 2.9e-17 |
| pf_excluded | no_phi4 | snli_en | family_first | 3 | 0.782 | Qw14-Q4 | 0.837 | 23 | 78 | 3.6e-08 |
| pf_excluded | no_phi4 | snli_en | family_first | 5 | 0.773 | Qw14-Q4 | 0.837 | 21 | 85 | 2.6e-10 |
| pf_excluded | no_phi4 | snli_en | family_first | 9 | 0.739 | Qw14-Q4 | 0.837 | 23 | 121 | 2.9e-17 |
| pf_excluded | no_phi4 | xnli_bn | best_first | 3 | 0.583 | Qw14-Q4 | 0.613 | 68 | 97 | 0.029 |
| pf_excluded | no_phi4 | xnli_bn | best_first | 5 | 0.603 | Qw14-Q4 | 0.613 | 67 | 77 | 0.45 |
| pf_excluded | no_phi4 | xnli_bn | best_first | 8 | 0.561 | Qw14-Q4 | 0.613 | 31 | 81 | 2.5e-06 |
| pf_excluded | no_phi4 | xnli_bn | family_first | 3 | 0.620 | Qw14-Q4 | 0.613 | 46 | 39 | 0.52 |
| pf_excluded | no_phi4 | xnli_bn | family_first | 5 | 0.569 | Qw14-Q4 | 0.613 | 31 | 73 | 4.7e-05 |
| pf_excluded | no_phi4 | xnli_bn | family_first | 8 | 0.561 | Qw14-Q4 | 0.613 | 31 | 81 | 2.5e-06 |
| pf_excluded | no_phi4 | english_pooled | best_first | 3 | 0.795 | Qw14-Q4 | 0.835 | 71 | 150 | 1.1e-07 |
| pf_excluded | no_phi4 | english_pooled | best_first | 5 | 0.788 | Qw14-Q4 | 0.835 | 55 | 148 | 4.9e-11 |
| pf_excluded | no_phi4 | english_pooled | best_first | 9 | 0.750 | Qw14-Q4 | 0.835 | 49 | 218 | 1.3e-26 |
| pf_excluded | no_phi4 | english_pooled | family_first | 3 | 0.794 | Qw14-Q4 | 0.835 | 45 | 127 | 3e-10 |
| pf_excluded | no_phi4 | english_pooled | family_first | 5 | 0.784 | Qw14-Q4 | 0.835 | 44 | 146 | 5.6e-14 |
| pf_excluded | no_phi4 | english_pooled | family_first | 9 | 0.750 | Qw14-Q4 | 0.835 | 49 | 218 | 1.3e-26 |
| pf_excluded | phi4 | mnli_en | best_first | 3 | 0.845 | Qw14-Q4 | 0.833 | 31 | 19 | 0.12 |
| pf_excluded | phi4 | mnli_en | best_first | 5 | 0.794 | Qw14-Q4 | 0.833 | 35 | 74 | 0.00024 |
| pf_excluded | phi4 | mnli_en | best_first | 10 | 0.791 | Qw14-Q4 | 0.833 | 28 | 70 | 2.6e-05 |
| pf_excluded | phi4 | mnli_en | family_first | 3 | 0.825 | Qw14-Q4 | 0.833 | 23 | 31 | 0.34 |
| pf_excluded | phi4 | mnli_en | family_first | 5 | 0.823 | Qw14-Q4 | 0.833 | 35 | 45 | 0.31 |
| pf_excluded | phi4 | mnli_en | family_first | 10 | 0.791 | Qw14-Q4 | 0.833 | 28 | 70 | 2.6e-05 |
| pf_excluded | phi4 | snli_en | best_first | 3 | 0.811 | Qw14-Q4 | 0.837 | 34 | 60 | 0.0095 |
| pf_excluded | phi4 | snli_en | best_first | 5 | 0.809 | Qw14-Q4 | 0.837 | 26 | 54 | 0.0023 |
| pf_excluded | phi4 | snli_en | best_first | 10 | 0.762 | Qw14-Q4 | 0.837 | 19 | 94 | 4e-13 |
| pf_excluded | phi4 | snli_en | family_first | 3 | 0.808 | Qw14-Q4 | 0.837 | 27 | 56 | 0.0019 |
| pf_excluded | phi4 | snli_en | family_first | 5 | 0.754 | Qw14-Q4 | 0.837 | 20 | 103 | 1.2e-14 |
| pf_excluded | phi4 | snli_en | family_first | 10 | 0.762 | Qw14-Q4 | 0.837 | 19 | 94 | 4e-13 |
| pf_excluded | phi4 | xnli_bn | best_first | 3 | 0.617 | Qw14-Q4 | 0.669 | 28 | 65 | 0.00016 |
| pf_excluded | phi4 | xnli_bn | best_first | 5 | 0.635 | Qw14-Q4 | 0.669 | 29 | 53 | 0.011 |
| pf_excluded | phi4 | xnli_bn | best_first | 10 | 0.607 | Qw14-Q4 | 0.669 | 13 | 57 | 1e-07 |
| pf_excluded | phi4 | xnli_bn | family_first | 3 | 0.657 | Qw14-Q4 | 0.669 | 19 | 28 | 0.24 |
| pf_excluded | phi4 | xnli_bn | family_first | 5 | 0.654 | Qw14-Q4 | 0.669 | 15 | 26 | 0.12 |
| pf_excluded | phi4 | xnli_bn | family_first | 10 | 0.607 | Qw14-Q4 | 0.669 | 13 | 57 | 1e-07 |
| pf_excluded | phi4 | english_pooled | best_first | 3 | 0.833 | Qw14-Q4 | 0.835 | 52 | 55 | 0.85 |
| pf_excluded | phi4 | english_pooled | best_first | 5 | 0.825 | Qw14-Q4 | 0.835 | 67 | 87 | 0.13 |
| pf_excluded | phi4 | english_pooled | best_first | 10 | 0.776 | Qw14-Q4 | 0.835 | 47 | 164 | 2.2e-16 |
| pf_excluded | phi4 | english_pooled | family_first | 3 | 0.821 | Qw14-Q4 | 0.835 | 70 | 97 | 0.044 |
| pf_excluded | phi4 | english_pooled | family_first | 5 | 0.788 | Qw14-Q4 | 0.835 | 55 | 148 | 4.9e-11 |
| pf_excluded | phi4 | english_pooled | family_first | 10 | 0.776 | Qw14-Q4 | 0.835 | 47 | 164 | 2.2e-16 |

## 5. Parse failures on the screen runs

| Build | Task | Parse failures | Acc, failures as errors |
|---|---|---|---|
| GmB-Q8 | mnli_en | 1 | 0.639 |
| Phi4-Q4 | mnli_en | 2 | 0.832 |
| Ll8-Q4 | xnli_bn | 40 | 0.511 |
| Ll8-Q8 | xnli_bn | 2 | 0.495 |
| Phi4-Q4 | xnli_bn | 270 | 0.532 |

## a. Accuracy-matched committees (pf_as_error)

Builds whose pooled English screen accuracy (mnli_en and snli_en) is within 0.10 of the best build. All subsets of 2 or more of those builds. McNemar against the subset member with the highest dev accuracy on the set. A two-member committee reproduces that member exactly under the tie rule (any disagreement is a tie), so its b and c are 0 by construction. The matched set is chosen on screen accuracy of the same items, so these committees are selected in-sample.

### Roster no_phi4

Best English accuracy 0.835. Matched builds: Qw7-Q4 (0.773), Qw7-Q8 (0.797), Qw14-Q4 (0.835).

| Set | Members | Acc | Mean phi | n_eff | Single | Single acc | b | c | p |
|---|---|---|---|---|---|---|---|---|---|
| mnli_en | Qw7-Q4, Qw7-Q8 | 0.778 | 0.847 | 1.083 | Qw7-Q8 | 0.778 | 0 | 0 | 1 |
| mnli_en | Qw7-Q4, Qw14-Q4 | 0.833 | 0.522 | 1.314 | Qw14-Q4 | 0.833 | 0 | 0 | 1 |
| mnli_en | Qw7-Q8, Qw14-Q4 | 0.833 | 0.541 | 1.298 | Qw14-Q4 | 0.833 | 0 | 0 | 1 |
| mnli_en | Qw7-Q4, Qw7-Q8, Qw14-Q4 | 0.780 | 0.637 | 1.319 | Qw14-Q4 | 0.833 | 37 | 90 | 2.9e-06 |
| snli_en | Qw7-Q4, Qw7-Q8 | 0.817 | 0.877 | 1.065 | Qw7-Q8 | 0.817 | 0 | 0 | 1 |
| snli_en | Qw7-Q4, Qw14-Q4 | 0.837 | 0.603 | 1.248 | Qw14-Q4 | 0.837 | 0 | 0 | 1 |
| snli_en | Qw7-Q8, Qw14-Q4 | 0.837 | 0.631 | 1.226 | Qw14-Q4 | 0.837 | 0 | 0 | 1 |
| snli_en | Qw7-Q4, Qw7-Q8, Qw14-Q4 | 0.811 | 0.704 | 1.246 | Qw14-Q4 | 0.837 | 34 | 60 | 0.0095 |
| xnli_bn | Qw7-Q4, Qw7-Q8 | 0.593 | 0.868 | 1.071 | Qw7-Q8 | 0.593 | 0 | 0 | 1 |
| xnli_bn | Qw7-Q4, Qw14-Q4 | 0.614 | 0.567 | 1.277 | Qw14-Q4 | 0.614 | 0 | 0 | 1 |
| xnli_bn | Qw7-Q8, Qw14-Q4 | 0.614 | 0.581 | 1.265 | Qw14-Q4 | 0.614 | 0 | 0 | 1 |
| xnli_bn | Qw7-Q4, Qw7-Q8, Qw14-Q4 | 0.581 | 0.672 | 1.280 | Qw14-Q4 | 0.614 | 70 | 103 | 0.015 |
| english_pooled | Qw7-Q4, Qw7-Q8 | 0.797 | 0.862 | 1.074 | Qw7-Q8 | 0.797 | 0 | 0 | 1 |
| english_pooled | Qw7-Q4, Qw14-Q4 | 0.835 | 0.560 | 1.282 | Qw14-Q4 | 0.835 | 0 | 0 | 1 |
| english_pooled | Qw7-Q8, Qw14-Q4 | 0.835 | 0.584 | 1.263 | Qw14-Q4 | 0.835 | 0 | 0 | 1 |
| english_pooled | Qw7-Q4, Qw7-Q8, Qw14-Q4 | 0.795 | 0.668 | 1.284 | Qw14-Q4 | 0.835 | 71 | 150 | 1.1e-07 |

### Roster phi4_abstain

Best English accuracy 0.835. Matched builds: Qw7-Q4 (0.773), Qw7-Q8 (0.797), Qw14-Q4 (0.835), Phi4-Q4 (0.800).

| Set | Members | Acc | Mean phi | n_eff | Single | Single acc | b | c | p |
|---|---|---|---|---|---|---|---|---|---|
| mnli_en | Qw7-Q4, Qw7-Q8 | 0.778 | 0.847 | 1.083 | Qw7-Q8 | 0.778 | 0 | 0 | 1 |
| mnli_en | Qw7-Q4, Qw14-Q4 | 0.833 | 0.522 | 1.314 | Qw14-Q4 | 0.833 | 0 | 0 | 1 |
| mnli_en | Qw7-Q4, Phi4-Q4 | 0.832 | 0.383 | 1.446 | Phi4-Q4 | 0.832 | 0 | 0 | 1 |
| mnli_en | Qw7-Q8, Qw14-Q4 | 0.833 | 0.541 | 1.298 | Qw14-Q4 | 0.833 | 0 | 0 | 1 |
| mnli_en | Qw7-Q8, Phi4-Q4 | 0.832 | 0.423 | 1.406 | Phi4-Q4 | 0.832 | 0 | 0 | 1 |
| mnli_en | Qw14-Q4, Phi4-Q4 | 0.833 | 0.480 | 1.351 | Qw14-Q4 | 0.833 | 0 | 0 | 1 |
| mnli_en | Qw7-Q4, Qw7-Q8, Qw14-Q4 | 0.780 | 0.637 | 1.319 | Qw14-Q4 | 0.833 | 37 | 90 | 2.9e-06 |
| mnli_en | Qw7-Q4, Qw7-Q8, Phi4-Q4 | 0.785 | 0.551 | 1.427 | Phi4-Q4 | 0.832 | 61 | 108 | 0.00037 |
| mnli_en | Qw7-Q4, Qw14-Q4, Phi4-Q4 | 0.840 | 0.462 | 1.560 | Qw14-Q4 | 0.833 | 27 | 20 | 0.38 |
| mnli_en | Qw7-Q8, Qw14-Q4, Phi4-Q4 | 0.845 | 0.481 | 1.528 | Qw14-Q4 | 0.833 | 31 | 19 | 0.12 |
| mnli_en | Qw7-Q4, Qw7-Q8, Qw14-Q4, Phi4-Q4 | 0.837 | 0.533 | 1.540 | Qw14-Q4 | 0.833 | 24 | 20 | 0.65 |
| snli_en | Qw7-Q4, Qw7-Q8 | 0.817 | 0.877 | 1.065 | Qw7-Q8 | 0.817 | 0 | 0 | 1 |
| snli_en | Qw7-Q4, Qw14-Q4 | 0.837 | 0.603 | 1.248 | Qw14-Q4 | 0.837 | 0 | 0 | 1 |
| snli_en | Qw7-Q4, Phi4-Q4 | 0.796 | 0.621 | 1.234 | Qw7-Q4 | 0.796 | 0 | 0 | 1 |
| snli_en | Qw7-Q8, Qw14-Q4 | 0.837 | 0.631 | 1.226 | Qw14-Q4 | 0.837 | 0 | 0 | 1 |
| snli_en | Qw7-Q8, Phi4-Q4 | 0.817 | 0.598 | 1.252 | Qw7-Q8 | 0.817 | 0 | 0 | 1 |
| snli_en | Qw14-Q4, Phi4-Q4 | 0.837 | 0.566 | 1.278 | Qw14-Q4 | 0.837 | 0 | 0 | 1 |
| snli_en | Qw7-Q4, Qw7-Q8, Qw14-Q4 | 0.811 | 0.704 | 1.246 | Qw14-Q4 | 0.837 | 34 | 60 | 0.0095 |
| snli_en | Qw7-Q4, Qw7-Q8, Phi4-Q4 | 0.803 | 0.699 | 1.251 | Qw7-Q8 | 0.817 | 4 | 18 | 0.0043 |
| snli_en | Qw7-Q4, Qw14-Q4, Phi4-Q4 | 0.812 | 0.597 | 1.368 | Qw14-Q4 | 0.837 | 21 | 46 | 0.0031 |
| snli_en | Qw7-Q8, Qw14-Q4, Phi4-Q4 | 0.822 | 0.598 | 1.366 | Qw14-Q4 | 0.837 | 21 | 36 | 0.063 |
| snli_en | Qw7-Q4, Qw7-Q8, Qw14-Q4, Phi4-Q4 | 0.821 | 0.649 | 1.357 | Qw14-Q4 | 0.837 | 19 | 35 | 0.04 |
| xnli_bn | Qw7-Q4, Qw7-Q8 | 0.593 | 0.868 | 1.071 | Qw7-Q8 | 0.593 | 0 | 0 | 1 |
| xnli_bn | Qw7-Q4, Qw14-Q4 | 0.614 | 0.567 | 1.277 | Qw14-Q4 | 0.614 | 0 | 0 | 1 |
| xnli_bn | Qw7-Q4, Phi4-Q4 | 0.557 | 0.426 | 1.402 | Qw7-Q4 | 0.557 | 0 | 0 | 1 |
| xnli_bn | Qw7-Q8, Qw14-Q4 | 0.614 | 0.581 | 1.265 | Qw14-Q4 | 0.614 | 0 | 0 | 1 |
| xnli_bn | Qw7-Q8, Phi4-Q4 | 0.593 | 0.443 | 1.386 | Qw7-Q8 | 0.593 | 0 | 0 | 1 |
| xnli_bn | Qw14-Q4, Phi4-Q4 | 0.614 | 0.532 | 1.305 | Qw14-Q4 | 0.614 | 0 | 0 | 1 |
| xnli_bn | Qw7-Q4, Qw7-Q8, Qw14-Q4 | 0.581 | 0.672 | 1.280 | Qw14-Q4 | 0.614 | 70 | 103 | 0.015 |
| xnli_bn | Qw7-Q4, Qw7-Q8, Phi4-Q4 | 0.586 | 0.579 | 1.390 | Qw7-Q8 | 0.593 | 4 | 11 | 0.12 |
| xnli_bn | Qw7-Q4, Qw14-Q4, Phi4-Q4 | 0.616 | 0.508 | 1.487 | Qw14-Q4 | 0.614 | 21 | 19 | 0.87 |
| xnli_bn | Qw7-Q8, Qw14-Q4, Phi4-Q4 | 0.623 | 0.519 | 1.472 | Qw14-Q4 | 0.614 | 25 | 16 | 0.21 |
| xnli_bn | Qw7-Q4, Qw7-Q8, Qw14-Q4, Phi4-Q4 | 0.629 | 0.569 | 1.477 | Qw14-Q4 | 0.614 | 65 | 50 | 0.19 |
| english_pooled | Qw7-Q4, Qw7-Q8 | 0.797 | 0.862 | 1.074 | Qw7-Q8 | 0.797 | 0 | 0 | 1 |
| english_pooled | Qw7-Q4, Qw14-Q4 | 0.835 | 0.560 | 1.282 | Qw14-Q4 | 0.835 | 0 | 0 | 1 |
| english_pooled | Qw7-Q4, Phi4-Q4 | 0.800 | 0.496 | 1.337 | Phi4-Q4 | 0.800 | 0 | 0 | 1 |
| english_pooled | Qw7-Q8, Qw14-Q4 | 0.835 | 0.584 | 1.263 | Qw14-Q4 | 0.835 | 0 | 0 | 1 |
| english_pooled | Qw7-Q8, Phi4-Q4 | 0.800 | 0.504 | 1.330 | Phi4-Q4 | 0.800 | 0 | 0 | 1 |
| english_pooled | Qw14-Q4, Phi4-Q4 | 0.835 | 0.522 | 1.314 | Qw14-Q4 | 0.835 | 0 | 0 | 1 |
| english_pooled | Qw7-Q4, Qw7-Q8, Qw14-Q4 | 0.795 | 0.668 | 1.284 | Qw14-Q4 | 0.835 | 71 | 150 | 1.1e-07 |
| english_pooled | Qw7-Q4, Qw7-Q8, Phi4-Q4 | 0.794 | 0.621 | 1.339 | Phi4-Q4 | 0.800 | 135 | 147 | 0.51 |
| english_pooled | Qw7-Q4, Qw14-Q4, Phi4-Q4 | 0.826 | 0.526 | 1.462 | Qw14-Q4 | 0.835 | 48 | 66 | 0.11 |
| english_pooled | Qw7-Q8, Qw14-Q4, Phi4-Q4 | 0.834 | 0.537 | 1.447 | Qw14-Q4 | 0.835 | 52 | 55 | 0.85 |
| english_pooled | Qw7-Q4, Qw7-Q8, Qw14-Q4, Phi4-Q4 | 0.829 | 0.588 | 1.447 | Qw14-Q4 | 0.835 | 43 | 55 | 0.27 |

### Roster phi4_error

Best English accuracy 0.835. Matched builds: Qw7-Q4 (0.773), Qw7-Q8 (0.797), Qw14-Q4 (0.835), Phi4-Q4 (0.800).

| Set | Members | Acc | Mean phi | n_eff | Single | Single acc | b | c | p |
|---|---|---|---|---|---|---|---|---|---|
| mnli_en | Qw7-Q4, Qw7-Q8 | 0.778 | 0.847 | 1.083 | Qw7-Q8 | 0.778 | 0 | 0 | 1 |
| mnli_en | Qw7-Q4, Qw14-Q4 | 0.833 | 0.522 | 1.314 | Qw14-Q4 | 0.833 | 0 | 0 | 1 |
| mnli_en | Qw7-Q4, Phi4-Q4 | 0.832 | 0.383 | 1.446 | Phi4-Q4 | 0.832 | 0 | 0 | 1 |
| mnli_en | Qw7-Q8, Qw14-Q4 | 0.833 | 0.541 | 1.298 | Qw14-Q4 | 0.833 | 0 | 0 | 1 |
| mnli_en | Qw7-Q8, Phi4-Q4 | 0.832 | 0.423 | 1.406 | Phi4-Q4 | 0.832 | 0 | 0 | 1 |
| mnli_en | Qw14-Q4, Phi4-Q4 | 0.833 | 0.480 | 1.351 | Qw14-Q4 | 0.833 | 0 | 0 | 1 |
| mnli_en | Qw7-Q4, Qw7-Q8, Qw14-Q4 | 0.780 | 0.637 | 1.319 | Qw14-Q4 | 0.833 | 37 | 90 | 2.9e-06 |
| mnli_en | Qw7-Q4, Qw7-Q8, Phi4-Q4 | 0.785 | 0.551 | 1.427 | Phi4-Q4 | 0.832 | 61 | 108 | 0.00037 |
| mnli_en | Qw7-Q4, Qw14-Q4, Phi4-Q4 | 0.840 | 0.462 | 1.560 | Qw14-Q4 | 0.833 | 27 | 20 | 0.38 |
| mnli_en | Qw7-Q8, Qw14-Q4, Phi4-Q4 | 0.844 | 0.481 | 1.528 | Qw14-Q4 | 0.833 | 31 | 20 | 0.16 |
| mnli_en | Qw7-Q4, Qw7-Q8, Qw14-Q4, Phi4-Q4 | 0.836 | 0.533 | 1.540 | Qw14-Q4 | 0.833 | 24 | 21 | 0.77 |
| snli_en | Qw7-Q4, Qw7-Q8 | 0.817 | 0.877 | 1.065 | Qw7-Q8 | 0.817 | 0 | 0 | 1 |
| snli_en | Qw7-Q4, Qw14-Q4 | 0.837 | 0.603 | 1.248 | Qw14-Q4 | 0.837 | 0 | 0 | 1 |
| snli_en | Qw7-Q4, Phi4-Q4 | 0.796 | 0.621 | 1.234 | Qw7-Q4 | 0.796 | 0 | 0 | 1 |
| snli_en | Qw7-Q8, Qw14-Q4 | 0.837 | 0.631 | 1.226 | Qw14-Q4 | 0.837 | 0 | 0 | 1 |
| snli_en | Qw7-Q8, Phi4-Q4 | 0.817 | 0.598 | 1.252 | Qw7-Q8 | 0.817 | 0 | 0 | 1 |
| snli_en | Qw14-Q4, Phi4-Q4 | 0.837 | 0.566 | 1.278 | Qw14-Q4 | 0.837 | 0 | 0 | 1 |
| snli_en | Qw7-Q4, Qw7-Q8, Qw14-Q4 | 0.811 | 0.704 | 1.246 | Qw14-Q4 | 0.837 | 34 | 60 | 0.0095 |
| snli_en | Qw7-Q4, Qw7-Q8, Phi4-Q4 | 0.803 | 0.699 | 1.251 | Qw7-Q8 | 0.817 | 4 | 18 | 0.0043 |
| snli_en | Qw7-Q4, Qw14-Q4, Phi4-Q4 | 0.812 | 0.597 | 1.368 | Qw14-Q4 | 0.837 | 21 | 46 | 0.0031 |
| snli_en | Qw7-Q8, Qw14-Q4, Phi4-Q4 | 0.822 | 0.598 | 1.366 | Qw14-Q4 | 0.837 | 21 | 36 | 0.063 |
| snli_en | Qw7-Q4, Qw7-Q8, Qw14-Q4, Phi4-Q4 | 0.821 | 0.649 | 1.357 | Qw14-Q4 | 0.837 | 19 | 35 | 0.04 |
| xnli_bn | Qw7-Q4, Qw7-Q8 | 0.593 | 0.868 | 1.071 | Qw7-Q8 | 0.593 | 0 | 0 | 1 |
| xnli_bn | Qw7-Q4, Qw14-Q4 | 0.614 | 0.567 | 1.277 | Qw14-Q4 | 0.614 | 0 | 0 | 1 |
| xnli_bn | Qw7-Q4, Phi4-Q4 | 0.557 | 0.426 | 1.402 | Qw7-Q4 | 0.557 | 0 | 0 | 1 |
| xnli_bn | Qw7-Q8, Qw14-Q4 | 0.614 | 0.581 | 1.265 | Qw14-Q4 | 0.614 | 0 | 0 | 1 |
| xnli_bn | Qw7-Q8, Phi4-Q4 | 0.593 | 0.443 | 1.386 | Qw7-Q8 | 0.593 | 0 | 0 | 1 |
| xnli_bn | Qw14-Q4, Phi4-Q4 | 0.614 | 0.532 | 1.305 | Qw14-Q4 | 0.614 | 0 | 0 | 1 |
| xnli_bn | Qw7-Q4, Qw7-Q8, Qw14-Q4 | 0.581 | 0.672 | 1.280 | Qw14-Q4 | 0.614 | 70 | 103 | 0.015 |
| xnli_bn | Qw7-Q4, Qw7-Q8, Phi4-Q4 | 0.574 | 0.579 | 1.390 | Qw7-Q8 | 0.593 | 4 | 23 | 0.00031 |
| xnli_bn | Qw7-Q4, Qw14-Q4, Phi4-Q4 | 0.576 | 0.508 | 1.487 | Qw14-Q4 | 0.614 | 21 | 59 | 2.5e-05 |
| xnli_bn | Qw7-Q8, Qw14-Q4, Phi4-Q4 | 0.587 | 0.519 | 1.472 | Qw14-Q4 | 0.614 | 25 | 52 | 0.0028 |
| xnli_bn | Qw7-Q4, Qw7-Q8, Qw14-Q4, Phi4-Q4 | 0.590 | 0.569 | 1.477 | Qw14-Q4 | 0.614 | 26 | 50 | 0.0079 |
| english_pooled | Qw7-Q4, Qw7-Q8 | 0.797 | 0.862 | 1.074 | Qw7-Q8 | 0.797 | 0 | 0 | 1 |
| english_pooled | Qw7-Q4, Qw14-Q4 | 0.835 | 0.560 | 1.282 | Qw14-Q4 | 0.835 | 0 | 0 | 1 |
| english_pooled | Qw7-Q4, Phi4-Q4 | 0.800 | 0.496 | 1.337 | Phi4-Q4 | 0.800 | 0 | 0 | 1 |
| english_pooled | Qw7-Q8, Qw14-Q4 | 0.835 | 0.584 | 1.263 | Qw14-Q4 | 0.835 | 0 | 0 | 1 |
| english_pooled | Qw7-Q8, Phi4-Q4 | 0.800 | 0.504 | 1.330 | Phi4-Q4 | 0.800 | 0 | 0 | 1 |
| english_pooled | Qw14-Q4, Phi4-Q4 | 0.835 | 0.522 | 1.314 | Qw14-Q4 | 0.835 | 0 | 0 | 1 |
| english_pooled | Qw7-Q4, Qw7-Q8, Qw14-Q4 | 0.795 | 0.668 | 1.284 | Qw14-Q4 | 0.835 | 71 | 150 | 1.1e-07 |
| english_pooled | Qw7-Q4, Qw7-Q8, Phi4-Q4 | 0.794 | 0.621 | 1.339 | Phi4-Q4 | 0.800 | 135 | 147 | 0.51 |
| english_pooled | Qw7-Q4, Qw14-Q4, Phi4-Q4 | 0.826 | 0.526 | 1.462 | Qw14-Q4 | 0.835 | 48 | 66 | 0.11 |
| english_pooled | Qw7-Q8, Qw14-Q4, Phi4-Q4 | 0.833 | 0.537 | 1.447 | Qw14-Q4 | 0.835 | 52 | 56 | 0.77 |
| english_pooled | Qw7-Q4, Qw7-Q8, Qw14-Q4, Phi4-Q4 | 0.829 | 0.588 | 1.447 | Qw14-Q4 | 0.835 | 43 | 56 | 0.23 |

## b. Qwen 14B Q4 against every other build (screen, phi4 parse failures abstain)

Error phi on correctness indicators (parse failure is an error). Label agreement: both parsed and equal, over all items.

| Other build | mnli_en phi | mnli_en agreement | snli_en phi | snli_en agreement | xnli_bn phi | xnli_bn agreement |
|---|---|---|---|---|---|---|
| Qw7-Q4 | 0.522 | 0.829 | 0.603 | 0.876 | 0.567 | 0.777 |
| Qw7-Q8 | 0.541 | 0.846 | 0.631 | 0.890 | 0.581 | 0.789 |
| Ll8-Q4 | 0.053 | 0.556 | 0.157 | 0.632 | 0.284 | 0.584 |
| Ll8-Q8 | 0.167 | 0.575 | 0.178 | 0.610 | 0.469 | 0.712 |
| GmA-Q4 | 0.396 | 0.714 | 0.364 | 0.679 | 0.543 | 0.774 |
| GmB-Q8 | 0.411 | 0.737 | 0.374 | 0.708 | 0.504 | 0.757 |
| Mi7-Q4 | 0.327 | 0.644 | 0.286 | 0.634 | 0.499 | 0.689 |
| Mi7-Q8 | 0.371 | 0.660 | 0.258 | 0.553 | 0.508 | 0.695 |
| Phi4-Q4 | 0.480 | 0.851 | 0.566 | 0.850 | 0.532 | 0.615 |

## c. G4 supplement: plurality accuracy and n_eff

Replica committee: reference, Ollama, flash attention off, ubatch 512, 4-parallel. Infra swap and model swap replace the most correlated replica as in G4. Tie rule: members ordered by dev accuracy on the task, replicas of one build in committee order.

| Build | Task | Single ref acc | Replica acc | Replica n_eff | Infra swap | Infra acc | Infra n_eff | Model swap mean acc | Model swap mean n_eff | Per build (acc, n_eff) |
|---|---|---|---|---|---|---|---|---|---|---|
| Qw7-Q4 | mnli_en | 0.750 | 0.754 | 1.030 | cache_off | 0.753 | 1.031 | 0.753 | 1.349 | Ll8-Q4 0.753, 1.51; GmB-Q8 0.752, 1.20; Mi7-Q4 0.753, 1.34 |
| Qw7-Q4 | snli_en | 0.796 | 0.795 | 1.034 | c1x3072 | 0.795 | 1.034 | 0.794 | 1.302 | Ll8-Q4 0.794, 1.37; GmB-Q8 0.793, 1.22; Mi7-Q4 0.794, 1.31 |
| Qw7-Q4 | xnli_bn | 0.557 | 0.557 | 1.013 | cache_off | 0.558 | 1.014 | 0.556 | 1.220 | Ll8-Q4 0.556, 1.31; GmB-Q8 0.557, 1.15; Mi7-Q4 0.556, 1.20 |
| Qw14-Q4 | mnli_en | 0.833 | 0.832 | 1.017 | c1x3072 | 0.832 | 1.017 | 0.831 | 1.331 | Ll8-Q4 0.832, 1.46; GmB-Q8 0.830, 1.25; Mi7-Q4 0.832, 1.29 |
| Qw14-Q4 | snli_en | 0.837 | 0.839 | 1.024 | c1x3072 | 0.839 | 1.024 | 0.840 | 1.333 | Ll8-Q4 0.841, 1.40; GmB-Q8 0.839, 1.28; Mi7-Q4 0.840, 1.32 |
| Qw14-Q4 | xnli_bn | 0.614 | 0.612 | 1.015 | c1x3072 | 0.612 | 1.015 | 0.613 | 1.240 | Ll8-Q4 0.613, 1.31; GmB-Q8 0.613, 1.20; Mi7-Q4 0.612, 1.20 |
| Ll8-Q4 | mnli_en | 0.603 | 0.598 | 1.047 | cache_off | 0.597 | 1.049 | 0.603 | 1.508 | Qw7-Q4 0.603, 1.54; Qw14-Q4 0.605, 1.51; GmB-Q8 0.602, 1.55; Mi7-Q4 0.602, 1.43 |
| Ll8-Q4 | snli_en | 0.632 | 0.630 | 1.053 | cache_off | 0.630 | 1.057 | 0.631 | 1.446 | Qw7-Q4 0.631, 1.40; Qw14-Q4 0.633, 1.44; GmB-Q8 0.631, 1.47; Mi7-Q4 0.631, 1.48 |
| Ll8-Q4 | xnli_bn | 0.511 | 0.518 | 1.071 | cache_off | 0.515 | 1.081 | 0.535 | 1.387 | Qw7-Q4 0.535, 1.38; Qw14-Q4 0.544, 1.39; GmB-Q8 0.535, 1.40; Mi7-Q4 0.525, 1.38 |
| GmB-Q8 | mnli_en | 0.639 | 0.640 | 1.017 | c1x3072 | 0.640 | 1.017 | 0.640 | 1.325 | Qw7-Q4 0.640, 1.18; Qw14-Q4 0.642, 1.25; Ll8-Q4 0.640, 1.49; Mi7-Q4 0.639, 1.38 |
| GmB-Q8 | snli_en | 0.615 | 0.614 | 1.008 | c1x3072 | 0.614 | 1.008 | 0.615 | 1.288 | Qw7-Q4 0.615, 1.19; Qw14-Q4 0.615, 1.26; Ll8-Q4 0.615, 1.41; Mi7-Q4 0.614, 1.29 |
| GmB-Q8 | xnli_bn | 0.599 | 0.599 | 1.013 | c1x3072 | 0.599 | 1.013 | 0.599 | 1.232 | Qw7-Q4 0.599, 1.15; Qw14-Q4 0.600, 1.20; Ll8-Q4 0.598, 1.33; Mi7-Q4 0.598, 1.25 |
| Mi7-Q4 | mnli_en | 0.576 | 0.577 | 1.024 | c1x3072 | 0.577 | 1.024 | 0.579 | 1.358 | Qw7-Q4 0.580, 1.33; Qw14-Q4 0.580, 1.30; Ll8-Q4 0.575, 1.40; GmB-Q8 0.580, 1.39 |
| Mi7-Q4 | snli_en | 0.550 | 0.548 | 1.045 | c1x3072 | 0.548 | 1.045 | 0.555 | 1.361 | Qw7-Q4 0.556, 1.32; Qw14-Q4 0.556, 1.34; Ll8-Q4 0.552, 1.46; GmB-Q8 0.555, 1.33 |
| Mi7-Q4 | xnli_bn | 0.390 | 0.391 | 1.018 | c1x3072 | 0.391 | 1.018 | 0.392 | 1.244 | Qw7-Q4 0.392, 1.20; Qw14-Q4 0.391, 1.21; Ll8-Q4 0.392, 1.32; GmB-Q8 0.392, 1.25 |

## d. Borderline share against mean flip rate

Borderline share: reference (Block A) items with top-letter probability below 0.7 (normalized over A, B, C in the top 10), items with no letter in the top 10 left out. Mean flip rate: mean over the G1 variants available for the build (core builds: Ollama, flash attention off, ubatch 512, 4-parallel, plus CPU for Qwen 7B Q4; other builds: Ollama only). Spearman across builds, average ranks for ties.

### mnli_en: Spearman 0.799 over 10 builds

| Build | Borderline share | Items without letter | G1 variants | Mean flip rate |
|---|---|---|---|---|
| Qw7-Q4 | 0.034 | 0 | ollama, fa_off, ubatch512, c4x3072, cpu | 0.0123 |
| Qw7-Q8 | 0.029 | 0 | ollama | 0.0080 |
| Qw14-Q4 | 0.014 | 0 | ollama, fa_off, ubatch512, c4x3072 | 0.0055 |
| Ll8-Q4 | 0.632 | 0 | ollama, fa_off, ubatch512, c4x3072 | 0.0285 |
| Ll8-Q8 | 0.670 | 0 | ollama | 0.0200 |
| GmA-Q4 | 0.021 | 0 | ollama | 0.0080 |
| GmB-Q8 | 0.038 | 0 | ollama, fa_off, ubatch512, c4x3072 | 0.0077 |
| Mi7-Q4 | 0.123 | 0 | ollama, fa_off, ubatch512, c4x3072 | 0.0143 |
| Mi7-Q8 | 0.106 | 0 | ollama | 0.0130 |
| Phi4-Q4 | 0.038 | 0 | ollama | 0.0060 |

### snli_en: Spearman 0.845 over 10 builds

| Build | Borderline share | Items without letter | G1 variants | Mean flip rate |
|---|---|---|---|---|
| Qw7-Q4 | 0.024 | 0 | ollama, fa_off, ubatch512, c4x3072, cpu | 0.0118 |
| Qw7-Q8 | 0.025 | 0 | ollama | 0.0060 |
| Qw14-Q4 | 0.013 | 0 | ollama, fa_off, ubatch512, c4x3072 | 0.0063 |
| Ll8-Q4 | 0.656 | 0 | ollama, fa_off, ubatch512, c4x3072 | 0.0265 |
| Ll8-Q8 | 0.745 | 0 | ollama | 0.0290 |
| GmA-Q4 | 0.013 | 0 | ollama | 0.0050 |
| GmB-Q8 | 0.014 | 0 | ollama, fa_off, ubatch512, c4x3072 | 0.0037 |
| Mi7-Q4 | 0.140 | 0 | ollama, fa_off, ubatch512, c4x3072 | 0.0217 |
| Mi7-Q8 | 0.071 | 0 | ollama | 0.0090 |
| Phi4-Q4 | 0.046 | 0 | ollama | 0.0070 |

### xnli_bn: Spearman 0.755 over 10 builds

| Build | Borderline share | Items without letter | G1 variants | Mean flip rate |
|---|---|---|---|---|
| Qw7-Q4 | 0.017 | 0 | ollama, fa_off, ubatch512, c4x3072, cpu | 0.0061 |
| Qw7-Q8 | 0.027 | 0 | ollama | 0.0050 |
| Qw14-Q4 | 0.023 | 0 | ollama, fa_off, ubatch512, c4x3072 | 0.0067 |
| Ll8-Q4 | 0.748 | 40 | ollama, fa_off, ubatch512, c4x3072 | 0.0495 |
| Ll8-Q8 | 0.506 | 2 | ollama | 0.0130 |
| GmA-Q4 | 0.040 | 0 | ollama | 0.0130 |
| GmB-Q8 | 0.055 | 0 | ollama, fa_off, ubatch512, c4x3072 | 0.0063 |
| Mi7-Q4 | 0.186 | 0 | ollama, fa_off, ubatch512, c4x3072 | 0.0130 |
| Mi7-Q8 | 0.028 | 0 | ollama | 0.0030 |
| Phi4-Q4 | 0.095 | 0 | ollama | 0.0460 |

## e. Enrichment of borderline items among flips

Pooled over every (build, G1 variant) pair. Denominator: all items of those pairs, so each build counts once per variant.

| Task | Flips with letter | Share of flips below 0.7 | Item pairs with letter | Share of items below 0.7 | Enrichment |
|---|---|---|---|---|---|
| mnli_en | 329 | 0.936 | 25300 | 0.168 | 5.587 |
| snli_en | 334 | 0.898 | 25300 | 0.170 | 5.292 |
| xnli_bn | 380 | 0.824 | 25138 | 0.187 | 4.410 |

## f. Exploratory: soft voting from reference logprobs

Exploratory, not pre-registered. Block A reference runs. Each member contributes its normalized A, B, C probability from the top-10 logprobs of the first token; members with a parse failure abstain (phi4_error: one-hot on the substituted wrong label). Winner: largest summed probability, ties by letter order. Weighted: weight is the dev accuracy on the set. Hard plurality is recomputed on the same Block A votes for comparison.

| Roster | Set | Committee | k | Hard plurality | Soft unweighted | Soft dev-weighted |
|---|---|---|---|---|---|---|
| no_phi4 | mnli_en | primary | 9 | 0.761 | 0.740 | 0.751 |
| no_phi4 | mnli_en | sensitivity | 9 | 0.761 | 0.740 | 0.751 |
| no_phi4 | mnli_en | best_first k=3 | 3 | 0.780 | 0.776 | 0.777 |
| no_phi4 | mnli_en | best_first k=5 | 5 | 0.752 | 0.749 | 0.759 |
| no_phi4 | mnli_en | best_first k=9 | 9 | 0.761 | 0.740 | 0.751 |
| no_phi4 | mnli_en | family_first k=3 | 3 | 0.806 | 0.806 | 0.817 |
| no_phi4 | mnli_en | family_first k=5 | 5 | 0.794 | 0.793 | 0.800 |
| no_phi4 | mnli_en | family_first k=9 | 9 | 0.761 | 0.740 | 0.751 |
| no_phi4 | mnli_en | accuracy-matched, all | 3 | 0.780 | 0.776 | 0.777 |
| no_phi4 | snli_en | primary | 9 | 0.739 | 0.727 | 0.779 |
| no_phi4 | snli_en | sensitivity | 9 | 0.739 | 0.727 | 0.779 |
| no_phi4 | snli_en | best_first k=3 | 3 | 0.811 | 0.811 | 0.813 |
| no_phi4 | snli_en | best_first k=5 | 5 | 0.794 | 0.796 | 0.798 |
| no_phi4 | snli_en | best_first k=9 | 9 | 0.739 | 0.727 | 0.779 |
| no_phi4 | snli_en | family_first k=3 | 3 | 0.782 | 0.771 | 0.822 |
| no_phi4 | snli_en | family_first k=5 | 5 | 0.773 | 0.786 | 0.805 |
| no_phi4 | snli_en | family_first k=9 | 9 | 0.739 | 0.727 | 0.779 |
| no_phi4 | snli_en | accuracy-matched, all | 3 | 0.811 | 0.811 | 0.813 |
| no_phi4 | xnli_bn | primary | 8 | 0.560 | 0.569 | 0.578 |
| no_phi4 | xnli_bn | sensitivity | 9 | 0.540 | 0.546 | 0.559 |
| no_phi4 | xnli_bn | best_first k=3 | 3 | 0.581 | 0.579 | 0.579 |
| no_phi4 | xnli_bn | best_first k=5 | 5 | 0.601 | 0.597 | 0.595 |
| no_phi4 | xnli_bn | best_first k=8 | 8 | 0.560 | 0.569 | 0.578 |
| no_phi4 | xnli_bn | family_first k=3 | 3 | 0.621 | 0.616 | 0.614 |
| no_phi4 | xnli_bn | family_first k=5 | 5 | 0.569 | 0.573 | 0.589 |
| no_phi4 | xnli_bn | family_first k=8 | 8 | 0.560 | 0.569 | 0.578 |
| no_phi4 | xnli_bn | accuracy-matched, all | 3 | 0.581 | 0.579 | 0.579 |
| no_phi4 | english_pooled | primary | 9 | 0.750 | 0.734 | 0.761 |
| no_phi4 | english_pooled | sensitivity | 9 | 0.750 | 0.734 | 0.761 |
| no_phi4 | english_pooled | best_first k=3 | 3 | 0.795 | 0.793 | 0.794 |
| no_phi4 | english_pooled | best_first k=5 | 5 | 0.788 | 0.786 | 0.788 |
| no_phi4 | english_pooled | best_first k=9 | 9 | 0.750 | 0.734 | 0.761 |
| no_phi4 | english_pooled | family_first k=3 | 3 | 0.794 | 0.788 | 0.819 |
| no_phi4 | english_pooled | family_first k=5 | 5 | 0.783 | 0.789 | 0.802 |
| no_phi4 | english_pooled | family_first k=9 | 9 | 0.750 | 0.734 | 0.761 |
| no_phi4 | english_pooled | accuracy-matched, all | 3 | 0.795 | 0.793 | 0.794 |
| phi4_abstain | mnli_en | primary | 10 | 0.790 | 0.774 | 0.788 |
| phi4_abstain | mnli_en | sensitivity | 10 | 0.790 | 0.774 | 0.788 |
| phi4_abstain | mnli_en | best_first k=3 | 3 | 0.845 | 0.842 | 0.843 |
| phi4_abstain | mnli_en | best_first k=5 | 5 | 0.794 | 0.787 | 0.792 |
| phi4_abstain | mnli_en | best_first k=10 | 10 | 0.790 | 0.774 | 0.788 |
| phi4_abstain | mnli_en | family_first k=3 | 3 | 0.825 | 0.825 | 0.826 |
| phi4_abstain | mnli_en | family_first k=5 | 5 | 0.822 | 0.825 | 0.834 |
| phi4_abstain | mnli_en | family_first k=10 | 10 | 0.790 | 0.774 | 0.788 |
| phi4_abstain | mnli_en | accuracy-matched, all | 4 | 0.837 | 0.808 | 0.826 |
| phi4_abstain | snli_en | primary | 10 | 0.762 | 0.748 | 0.782 |
| phi4_abstain | snli_en | sensitivity | 10 | 0.762 | 0.748 | 0.782 |
| phi4_abstain | snli_en | best_first k=3 | 3 | 0.811 | 0.811 | 0.813 |
| phi4_abstain | snli_en | best_first k=5 | 5 | 0.809 | 0.811 | 0.812 |
| phi4_abstain | snli_en | best_first k=10 | 10 | 0.762 | 0.748 | 0.782 |
| phi4_abstain | snli_en | family_first k=3 | 3 | 0.808 | 0.819 | 0.825 |
| phi4_abstain | snli_en | family_first k=5 | 5 | 0.754 | 0.755 | 0.777 |
| phi4_abstain | snli_en | family_first k=10 | 10 | 0.762 | 0.748 | 0.782 |
| phi4_abstain | snli_en | accuracy-matched, all | 4 | 0.821 | 0.811 | 0.811 |
| phi4_abstain | xnli_bn | primary | 9 | 0.570 | 0.583 | 0.584 |
| phi4_abstain | xnli_bn | sensitivity | 10 | 0.545 | 0.555 | 0.574 |
| phi4_abstain | xnli_bn | best_first k=3 | 3 | 0.581 | 0.579 | 0.579 |
| phi4_abstain | xnli_bn | best_first k=5 | 5 | 0.601 | 0.597 | 0.595 |
| phi4_abstain | xnli_bn | best_first k=9 | 9 | 0.570 | 0.583 | 0.584 |
| phi4_abstain | xnli_bn | family_first k=3 | 3 | 0.621 | 0.616 | 0.614 |
| phi4_abstain | xnli_bn | family_first k=5 | 5 | 0.592 | 0.591 | 0.611 |
| phi4_abstain | xnli_bn | family_first k=9 | 9 | 0.570 | 0.583 | 0.584 |
| phi4_abstain | xnli_bn | accuracy-matched, all | 4 | 0.629 | 0.605 | 0.595 |
| phi4_abstain | english_pooled | primary | 10 | 0.776 | 0.761 | 0.784 |
| phi4_abstain | english_pooled | sensitivity | 10 | 0.776 | 0.761 | 0.784 |
| phi4_abstain | english_pooled | best_first k=3 | 3 | 0.834 | 0.833 | 0.834 |
| phi4_abstain | english_pooled | best_first k=5 | 5 | 0.824 | 0.821 | 0.821 |
| phi4_abstain | english_pooled | best_first k=10 | 10 | 0.776 | 0.761 | 0.784 |
| phi4_abstain | english_pooled | family_first k=3 | 3 | 0.822 | 0.833 | 0.837 |
| phi4_abstain | english_pooled | family_first k=5 | 5 | 0.788 | 0.790 | 0.802 |
| phi4_abstain | english_pooled | family_first k=10 | 10 | 0.776 | 0.761 | 0.784 |
| phi4_abstain | english_pooled | accuracy-matched, all | 4 | 0.829 | 0.809 | 0.817 |
| phi4_error | mnli_en | primary | 10 | 0.789 | 0.774 | 0.788 |
| phi4_error | mnli_en | sensitivity | 10 | 0.789 | 0.774 | 0.788 |
| phi4_error | mnli_en | best_first k=3 | 3 | 0.844 | 0.841 | 0.842 |
| phi4_error | mnli_en | best_first k=5 | 5 | 0.793 | 0.787 | 0.792 |
| phi4_error | mnli_en | best_first k=10 | 10 | 0.789 | 0.774 | 0.788 |
| phi4_error | mnli_en | family_first k=3 | 3 | 0.825 | 0.824 | 0.825 |
| phi4_error | mnli_en | family_first k=5 | 5 | 0.821 | 0.824 | 0.833 |
| phi4_error | mnli_en | family_first k=10 | 10 | 0.789 | 0.774 | 0.788 |
| phi4_error | mnli_en | accuracy-matched, all | 4 | 0.836 | 0.808 | 0.826 |
| phi4_error | snli_en | primary | 10 | 0.762 | 0.748 | 0.782 |
| phi4_error | snli_en | sensitivity | 10 | 0.762 | 0.748 | 0.782 |
| phi4_error | snli_en | best_first k=3 | 3 | 0.811 | 0.811 | 0.813 |
| phi4_error | snli_en | best_first k=5 | 5 | 0.809 | 0.811 | 0.812 |
| phi4_error | snli_en | best_first k=10 | 10 | 0.762 | 0.748 | 0.782 |
| phi4_error | snli_en | family_first k=3 | 3 | 0.808 | 0.819 | 0.825 |
| phi4_error | snli_en | family_first k=5 | 5 | 0.754 | 0.755 | 0.777 |
| phi4_error | snli_en | family_first k=10 | 10 | 0.762 | 0.748 | 0.782 |
| phi4_error | snli_en | accuracy-matched, all | 4 | 0.821 | 0.811 | 0.811 |
| phi4_error | xnli_bn | primary | 9 | 0.555 | 0.570 | 0.574 |
| phi4_error | xnli_bn | sensitivity | 10 | 0.536 | 0.538 | 0.563 |
| phi4_error | xnli_bn | best_first k=3 | 3 | 0.581 | 0.579 | 0.579 |
| phi4_error | xnli_bn | best_first k=5 | 5 | 0.601 | 0.597 | 0.595 |
| phi4_error | xnli_bn | best_first k=9 | 9 | 0.555 | 0.570 | 0.574 |
| phi4_error | xnli_bn | family_first k=3 | 3 | 0.621 | 0.616 | 0.614 |
| phi4_error | xnli_bn | family_first k=5 | 5 | 0.562 | 0.556 | 0.582 |
| phi4_error | xnli_bn | family_first k=9 | 9 | 0.555 | 0.570 | 0.574 |
| phi4_error | xnli_bn | accuracy-matched, all | 4 | 0.590 | 0.571 | 0.583 |
| phi4_error | english_pooled | primary | 10 | 0.775 | 0.761 | 0.784 |
| phi4_error | english_pooled | sensitivity | 10 | 0.775 | 0.761 | 0.784 |
| phi4_error | english_pooled | best_first k=3 | 3 | 0.833 | 0.832 | 0.833 |
| phi4_error | english_pooled | best_first k=5 | 5 | 0.824 | 0.821 | 0.821 |
| phi4_error | english_pooled | best_first k=10 | 10 | 0.775 | 0.761 | 0.784 |
| phi4_error | english_pooled | family_first k=3 | 3 | 0.821 | 0.832 | 0.836 |
| phi4_error | english_pooled | family_first k=5 | 5 | 0.787 | 0.789 | 0.802 |
| phi4_error | english_pooled | family_first k=10 | 10 | 0.775 | 0.761 | 0.784 |
| phi4_error | english_pooled | accuracy-matched, all | 4 | 0.829 | 0.809 | 0.817 |
