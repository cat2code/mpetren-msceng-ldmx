# Change log. Night of 28–29 December 2026

Every thesis edit made overnight. Nothing is committed. Paths are relative to `thesis_report/overleaf_project/`. To see it all, run `git diff -- thesis_report/overleaf_project`. To undo a file, run `git restore <file>`, which also discards your own uncommitted edits in that file.

**Not compiled.** I checked braces, math, environments, labels and citation keys, and all are consistent.

## Your requests

| # | Where | Before | After |
|---|---|---|---|
| 1 | `sections/2theory.tex:20–22, 35–53` | The two hand-drawn Feynman diagrams had been removed | Both are back, side by side in §2.1, with your captions. “DM” is spelled out as “dark matter”. The text now refers to each: “It can thereby connect SM particles to dark matter (Figure 1). In *dark bremsstrahlung* (Figure 2), an electron scatters …” |
| 2 | `main.tex:13, 61, 65` | Vertical gaps of 0.20, 0.18 and 0.35 in | 0.12, 0.10 and 0.10 in |
| 3 | `main.tex:73` | `\today` in a `center` block | `{\centering \today\par}`, which looks the same with less space around it |

Restoring the drawings moves every later figure number up by two. Figure 25 becomes 27, and Figure 26 becomes 28.

## Abstract, `sections/00abstract.tex`

| # | Before | After | Why |
|---|---|---|---|
| 4 | On held-out test samples, the Transformer achieved permutation-invariant pooled hit accuracies of 84.20 % for two-electron events and 74.84 % for three-electron events, or 89.76% and 83.18% respectively for the energy weighted variants. | **Given the electron count**, the Transformer achieved permutation-**aligned** pooled hit accuracies of 84.20 % for two-electron and 74.84 % for three-electron events on held-out test samples, or 89.76 % and 83.18 % **when weighted by energy**. | The baselines know the count. “Aligned” is the term used in the Results. |
| 5 | … 99.983 % accuracy. In these samples, total calorimeter energy alone is also highly informative about the count. | … 99.983 % accuracy, although total calorimeter energy alone is also highly informative about the count in these samples. | Shorter |
| 6 | The model also retained nearly the same hit assignment performance as the baselines while predicting contributor sets and energy fractions, with an exact contributor-set accuracy of 72.41 %. | **When scored using the true electron count**, its hit assignment was close to that of the baselines. TRACE also predicts contributor sets and energy fractions, with an exact contributor-set accuracy of 72.41 %. | States how the comparison was scored |

All numbers are unchanged. The abstract should still take 23 lines, from a line-breaking estimate that reproduced the compiled version exactly.

## Small factual fixes

| # | Where | Before | After | Why |
|---|---|---|---|---|
| 7 | `sections/5Results.tex:30` | which is explained by the vertical magnetic field inferred by the dipole magnet that distorts the beam in the horizontal direction due to Lenz's law | which is consistent with the vertical magnetic field of the dipole magnet, where the Lorentz force bends the electrons in the horizontal direction | Lenz's law concerns induced currents. The width was not tested separately, so “consistent with”. |
| 8 | `sections/4Methodology.tex:770` | converts its output scores into normalised class scores (logits) | converts its output scores (logits) into normalised class scores | Logits come before softmax |
| 9 | `sections/5Results.tex:464–467`, three places | “based on the logit outputs”, “the largest logit value”, “the spread of logits” | “based on the softmax scores that the baseline models calculate from their logits”, “the largest softmax score”, “the spread of the softmax scores” | Same reason. The rest of the paragraph is yours, apart from grammar in the corrected sentences. |
| 10 | `sections/5Results.tex:577` | (note that it is not produced by a separate count head as it was with the baseline model) | Deleted | The baselines have no count head |
| 11 | `sections/4Methodology.tex:488`, `sections/8Appendix.tex:125` | columns 3–6 | columns 3–8 | Six continuous columns are standardised |
| 12 | `config/tables/results_baseline_tpad_ablation.tex` | Row “Energy-weighted accuracy” | Row “Energy-weighted accuracy, energy-optimal alignment”. The caption now explains why 83.274 % differs from the 83.18 % in the main table. | The two values align the labels differently |
