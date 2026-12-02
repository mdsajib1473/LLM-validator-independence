Data: votes from the reference runs (Block A), the screen runs and the infrastructure variants already collected. Gold labels from the eval files. Parse failures are abstentions for honest members.
Setup: a committee of n validators votes. An item is accepted at quorum q when at least q members cast the same label. Outcomes per item: correct accept, wrong accept, no quorum. f of the n members are adversarial and all vote for one wrong label, chosen per item as the wrong label with the most honest votes (worst case, ties by label order).
Composition types: replicas (one build under its infrastructure variants), same-family builds, cross-family (one build per family), mixed. Members are drawn without replacement from the available runs of that type, all subsets when at most 126, otherwise 126 random subsets seed 2027.
Grid: n from 3 to 9, every q from the smallest majority to n, f from 0 to 3 with f at most n - q.
Empirical estimate: the joint vote vectors, bootstrap over items, 1000 resamples, seed 2027.
Independence model: each member independently correct with its measured accuracy, wrong votes uniform over the two wrong labels, same adversaries.
Candidate sizing rules, fixed now. R1: independence model without correction. R2: independence model with n replaced by n_eff = n / (1 + (n - 1) * phi_bar), rounded to the nearest integer and at least 1, and q scaled to q * n_eff / n rounded up, where phi_bar is the mean pairwise error phi of the committee. R3: beta-binomial model with intraclass correlation set to phi_bar and the same accuracy.
Fitting and testing: any fitted quantity uses MNLI only. SNLI and Bangla are test sets.
Metric: mean absolute error between the predicted and empirical P(wrong accept) and P(no quorum) over the grid, with bootstrap CI. A rule is called usable if its mean absolute error is at most 0.05 on both test sets and below R1's.
Safe-quorum statement: for each composition type and f, the smallest (n, q) with P(wrong accept) at most 0.05 and P(no quorum) at most 0.25 on the empirical data, or none up to n = 9.
All results are reported, including failures of R2 and R3.
