# Reproducing the numerical results

## Table VII uses a different definition of energy-weighted accuracy

**High priority · resolved from the saved exports.** Keep the main 3e Transformer result of **83.18%**. The 83.274% intact result in the TPad ablation answers a different question. Under the wording of §3.7, a reader would reasonably expect the two numbers to agree.

| Recomputed from event rows | Main baseline | Ablation, intact | Ablation, tracks removed | Intact minus removed, pp |
|---|---:|---:|---:|---:|
| Pooled hits, % | 74.844416 | 74.844416 | 74.725881 | +0.118535 |
| Mean event, % | 74.396365 | 74.396365 | 74.271757 | +0.124609 |
| Pooled energy, % | 83.178160 | 83.274401 | 83.031541 | +0.242859 |
| Mean event energy score, % | 83.191658 | 83.287569 | 83.044357 | +0.243211 |

The final row is diagnostic. It rules out a simple switch to equal event weights. The headline summary file gives 83.178966% from the main calculation. Reconstructing the ratio from event-level exports differs by 0.000806 percentage points, immaterial at the published two decimals. The 0.09624-point change between the two recomputed pooled scores is much larger.

### Evidence

1. [Methodology](../../overleaf_project/sections/4Methodology.tex), lines 730–765, chooses one permutation per event to maximise the number of correct hits. It reuses that permutation to score energy. [The baseline evaluator](../../../ml_ldmx/src/ml_ldmx/eval/permutation_aligned.py), lines 90–99 and 249–289, does this. The main manifest explicitly records this choice.
2. [The diagnostics helper](../../../ml_ldmx/src/ml_ldmx/eval/event_diagnostics.py), lines 200–239, optimises two mappings independently. It writes the score for the energy optimum in `permutation_invariant_energy_weighted_accuracy`. Pooling this field recovers both energy values and their reported contrast in [Table VII](../../overleaf_project/config/tables/results_baseline_tpad_ablation.tex).
3. The test manifests point to the same 3e pre-LN run and best checkpoint, epoch index 13 (epoch 14). I matched all 100,000 unique event IDs in order, 35,447,724 hits, every intact hit-optimal mapping and correct-hit count, and energy totals within relative tolerance 0.00001. The hit-optimal and energy-optimal mappings differ in 1,556 intact and 1,815 removed events. The intact events with different mappings account for 0.0962402 percentage points of the difference.
4. The median event-level hit change is zero, as stated. Differences are computed before rounding. Subtracting printed values can shift the last digit.

### Recommended publication fix

Keep the paired hit rows. In §3.7 immediately after the energy metric, give the Table VII exception. Label the row “Energy-weighted accuracy, energy-optimal alignment”. Replace the unqualified consistency statement around [Results lines 531–546](../../overleaf_project/sections/5Results.tex) with the following.

> We matched shower labels separately in each evaluation. For the two hit-accuracy measures we maximised the number of correctly assigned hits in each event. For the energy-weighted row of Table VII we instead maximised the total reconstructed energy assigned correctly. This second criterion gives 83.274% for the intact input, compared with 83.18% under the hit-based matching used in Table V. Removing TPad tracks reduced the energy-optimised score by 0.243 percentage points.

Use cross-references in LaTeX. Confirm the table numbering after changes. If a single convention is preferable, omit the energy row and its interpretation pending recomputation or regenerate **both** arms and their paired interval with the hit-optimal mapping. The removed export contains 680 events where the hit-optimal mapping is neither identity nor the energy optimum. Its energy score cannot in general be recovered from those two recorded scores. Replacing only the intact value would invalidate the comparison.

### Reproduce locally

From the outer root with Python 3.10+ and the local experiment exports, run the [read-only cross-check](check_energy.py).

```sh
python3 thesis_report/finalization/overnight_review/check_energy.py
```

It streams the `020_transformer_1m_best_test_performance_physical_axes` 3e event CSV and the two `tpad_ablation/best/test` CSVs under the pre-LN campaign in `ml_ldmx/outputs/`. The latter directory is the GPU evaluation. Do not mix in `test_cpu`. This check uses common per-event raw energies from the baseline after comparing the totals. It loads no checkpoints and reproduces point estimates only.

## What the count result establishes

**Keep 99.983% and give the reader a scale reference.** In this simulation each incoming electron starts at 8 GeV. A two-electron event therefore starts with 16 GeV and a three-electron event with 24 GeV. Even when the showers are difficult to separate, the total reconstructed energy can carry substantial information about this binary choice.

I joined the [TRACE comparison export](../../../ml_ldmx/scripts/plot_contributor_dominant_origin_performance.py) to the native predictions on all 100,000 unique mixed test indices and checked the true counts. The following are **post hoc review diagnostics**. No model was trained, selected or evaluated on new events for this review.

| Decision rule | Errors in 49,934 true 2e | Errors in 50,066 true 3e | Accuracy |
|---|---:|---:|---:|
| TRACE native slot decision | 3 | 14 | 99.983% |
| Reconstructed energy at least 20 GeV implies 3e | 3 | 11 | 99.986% |
| At least three TPad tracks implies 3e | 6 | 13,072 | 86.922% |
| Exact equality of track count and true count | 6,787 | 13,073 | 80.140% |

The midpoint check uses summed **raw** reconstructed energy after the comparison export removed truth-noise hits. That selection requires simulation truth. TRACE's native decision uses all input objects. Only **two** events are misclassified by both the midpoint and TRACE. These observations neither identify TRACE's internal rule nor demonstrate superiority of either approach. The 79.9% equality rate in the thesis describes a different, two-million-event sample and can stand with its denominator.

**Minimal edit** for §4.3.2 and the outlook, requiring no new result in the thesis.

> Each incident electron had a nominal energy of 8 GeV. The total energy in the calorimeter alone can therefore help distinguish two incident electrons from three, even when their showers overlap. The counting result does not show how well the model would generalise to a wider range of incident energies or multiplicities.

For a new quantitative reference, fix the 20 GeV midpoint before a fresh comparison, use **all** reconstructed ECal hits including noise, and compare errors on the identical held-out events. Do not copy the filtered diagnostic into a table as a fair competitor. Distinguish counting from assigning deposits throughout.

### A separately trained ECal-only run already exists

[Results lines 730–738](../../overleaf_project/sections/5Results.tex) and [Conclusions lines 49–52](../../overleaf_project/sections/7Conclusion.tex) can be more precise about what remains. The [September audit](../../../ml_ldmx/outputs/tpad_importance_review_20260921/REVIEW.md) identifies a completed GPU comparison run. I matched the two final-epoch prediction files independently by mixed index, source file, source entry, source label and true multiplicity. On 100,000 events both models got 99,969 right, both missed 10, only the full model was right on 14, and only the ECal-only model was right on 7. These 17 versus 24 errors belong to **epoch 15** of both runs. The validation minima in the two histories were at epochs 15 and 14 respectively. Do not substitute this check for a paired comparison of the selected checkpoints, or for the earlier inference-only ablation.

> A controlled follow-up would compare the validation-selected checkpoints of separately trained ECal-only and ECal-plus-TPad models on the same events and repeat the comparison across training seeds.

[Reproduce the counts](check_counts.py) from the outer root with `python3 thesis_report/finalization/overnight_review/check_counts.py`. The script skips the optional paired check if the separately trained GPU export is absent. All input paths are explicit. The final model exports are local and may be absent from a clone.

## Other headline results

I checked [Table V](../../overleaf_project/config/tables/results_baseline_performance.tex) and [Table IX](../../overleaf_project/config/tables/results_contributor_baseline_comparison.tex) against the test summaries in `ml_ldmx/outputs/plots_development/`. The following figures are percentages before the final two-decimal display rounding.

| Source prefix and multiplicity | Pooled | Event mean | Event median | Energy |
|---|---:|---:|---:|---:|
| 020 Transformer 2e | 84.1970 | 83.7334 | 85.8974 | 89.7637 |
| 020 Transformer 3e | 74.8444 | 74.3964 | 75.8152 | 83.1790 |
| 018 GravNet 2e | 83.7924 | 83.3161 | 85.7692 | 89.2596 |
| 018 GravNet 3e | 74.0089 | 73.5465 | 75.1366 | 82.1300 |
| 019 TRACE 2e | 84.1349 | 83.6709 | 85.7778 | 89.7267 |
| 019 TRACE 3e | 74.3936 | 73.9299 | 75.4286 | 82.9313 |

All published table entries here round correctly. The 2e Transformer minus TRACE contrast rounds to **0.06** percentage points from the source values. [Results line 633](../../overleaf_project/sections/5Results.tex) gives 0.07 by subtracting already rounded percentages. The TRACE rows condition on true multiplicity for scoring. See [implementation review](02_implementation_consistency.md) for the distinction from native predictions. The earlier `thesis_results/report_draft_20260810_1m/tables/baseline_paired_comparison.csv` contains validation results from a final in-memory model, so it cannot be used to validate Table VI.

Table VIII's native metrics agree with `final_metrics.json` from the full model run named in [check_counts.py](check_counts.py). The development count changes in Table X and their intervals agree with `thesis_results/report_draft_20260810_1m/tables/tpad_count_paired_effects.csv`, test split, epoch 14 of the earlier run. The separate [statistical review](03_statistical_review.md) covers the uncertainty calculations and limits.
