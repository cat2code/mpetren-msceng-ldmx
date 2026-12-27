# ML implementation consistency

Review of the live inputs in `thesis_report/overleaf_project/main.tex` and the separate `ml_ldmx/` checkout. References to M, R and A denote `sections/4Methodology.tex`, `sections/5Results.tex` and `sections/8Appendix.tex`. Paths beginning with `config/` refer to the active manuscript. Code paths below start in `ml_ldmx/`, with `src/` abbreviated to the package root `ml_ldmx/src/ml_ldmx/`. No training or inference was performed.

## Corrections that change the interpretation

### High · What improved the fraction MAE

**M:851–872, R:610–623,774 and `config/tables/results_contributor_performance.tex:21–22`.** The figures are supported. The interpretation attributes the full change to the event-level validity mask. The code also selects a *per-hit* contributor set and restricts the softmax to it. Even in an event with all three slots active, a singleton prediction forces the selected fraction to one. The empty set forces background to one. The comparison cannot isolate the effect of knowing the count.

Use **“Fraction MAE after contributor-set selection”** and replace R:617–621 with

> The mean absolute error over the four fractions was 0.141 for the raw softmax and 0.115 after post-processing. We excluded sets containing inactive slots, selected the highest-scoring remaining set for each hit and normalised the fraction scores over its members alone. An empty set assigned the entire fraction to background. The comparison measures the combined effect of these steps.

At M:868–875 and R:612, use “mixed versus non-mixed”. A mixed hit has at least two contributors. The negative class includes noise as well as single-origin hits. The dominant label is the largest **processed** fraction, including background. Native metrics use canonical labels without alignment.

Evidence from `src/eval/contributor_set_postprocessing.py:111–137`, `src/train/ecal_tpad_contributor_set_slot_model.py:59–108,181–187,246–262` and the TRACE run’s `config.json:56–68` and `final_metrics.json:177–194`. Both MAEs are hit-weighted over the same 30,079,515 hits, unlike the event-weighted training objective.

### High · Which model predicts the count

**R:575–577,682–689 and M:315–317,572–580.** The parenthesis at R:577 gives the baselines a count head. Their output widths instead assume a known multiplicity. For TRACE the two candidate patterns share the first two factors in their scores. In exact arithmetic their log-score difference is the third slot logit. Neither the first nor the second score can distinguish the counts. The implementation clips probabilities for numerical stability and awards ties to the first candidate.

> Each baseline assumes a known count through its number of origin classes. TRACE scores two possible slot patterns, (1,1,0) and (1,1,1). As both contain slots 1 and 2, the choice reduces to predicting three electrons when the third slot probability exceeds one half and two otherwise. Neither architecture has a separate count head.

See `src/eval/contributor_set_postprocessing.py:90–109` and TRACE `config.json:22–29`. The two constant targets still appear in the training loss. This distinction preserves the 99.983% result and its restricted interpretation.

### Medium · Which columns were standardised

**M:426–433,488–495 and A:123–128.** Both references to columns 3–6 omit the two TPad features. Zero is a storage convention for inapplicable fields. These entries generally become non-zero after centring.

> For each run we fitted a mean and sample standard deviation to each of columns 3–8 across all training rows, including zero-filled fields. We used the same transformation for validation and test events and left the two detector flags unchanged.

See `src/datasets/preprocess.py:24–60`, `scripts/train_hit_classifier_baseline.py:427–449` and `scripts/train_ecal_tpad_slot_model.py:444–467`. The baseline removes noise before fitting. TRACE keeps background rows. Delete the generalisation in A:128 or explicitly limit it to views derived after this step. The separate ECal-only TRACE branch drops TPad rows before fitting its own statistics (`scripts/train_ecal_tpad_contributor_set_slot_model.py:249–288`). This branch is distinct from deleting TPad rows at inference.

### High · TRACE hit comparison uses the true count at scoring time

**R:628–637,651–654,670–674,772, `config/tables/results_contributor_baseline_comparison.tex:5–10`, `sections/00abstract.tex:15–19` and `sections/7Conclusion.tex:25–28`.** The normal network and post-processing run without the true count. The comparison then removes truth-noise hits, drops the background component from the *prediction*, retains only the first K electron components for true multiplicity K, renormalises and takes the argmax. If their total is zero, the code substitutes a uniform distribution and the tie goes to the first slot. A two-electron event is aligned over two labels, even if TRACE predicted three. This is a separate scoring convention from the native dominant label. It cannot establish the same performance with all unavailable or background predictions counted as errors.

> For the comparison with fixed-count models only, we excluded truth-noise hits and restricted the processed fraction vector to the first K electron slots, where K is the true count. We renormalised these fractions and selected the largest. With no remaining mass, the uniform fallback assigned the first slot before alignment. We then selected one permutation of the K labels per event by ordinary hit accuracy. The true count entered this comparison only after inference.

Short caption or summary wording

> With scoring restricted to the true number of electron classes, TRACE achieved aligned pooled hit accuracies of 84.13% and 74.39% on its two- and three-electron test samples.

The recorded evaluation in `outputs/plots_development/019_contributor_slot_1m_best_test_origin_performance/` (below, **019**) explicitly states this conditioning in `manifest.json:2–14,21–36,43–58`. Its `summary.json:2–25` reproduces the table. The calculation is in `scripts/plot_contributor_dominant_origin_performance.py:189–248`. Native TRACE `final_metrics.json:194–218` records 15,710 + 14,519 + 6,422 = 36,651 electron-origin hits classified as background, about 0.122% of non-noise hits. The fallback can therefore matter even with excellent counting. That percentage is **not** an estimate of the gain. An independent check would fix background as a separate label and count extraneous predictions as errors, using the full per-hit outputs. Preserve the existing values with transparent labelling.

## What was held out

**Medium · M:480–484,692–698, R:190–194,222–234,628–637 and `sections/7Conclusion.tex:8–10`.** All five saved best checkpoints contain *identical integer lists* of 800,000 training, 100,000 validation and 100,000 test indices, disjoint within each run and covering every index once. Each model sees only its own training split for optimisation. Source selection changes the event represented by an integer. The baseline uses the first million entries of one multiplicity. TRACE concatenates the first 500,000 of each, with 2e first. The training sample is therefore 399,953 2e and 400,047 3e. Exact balance is a property of the selected million.

| TRACE test source | Events | Also baseline test | Baseline validation | Baseline training |
|---|---:|---:|---:|---:|
| 2e | 49,934 | 49,934 | 0 | 0 |
| 3e | 50,066 | 4,867 | 5,064 | 40,135 |

This is a **cross-model** overlap, with no evidence of a shared training and test index within any model. The last two columns assume unchanged source order in the recorded caches. These checks do not prove uniqueness of the underlying simulated primaries. Avoid claims that the test samples are independent or that no events can be paired.

> With seed 7 we randomly split each selected million by event index in proportions 80%, 10% and 10%. Within each multiplicity both baselines used the same events in each split. The TRACE test sample overlaps the baseline test samples but differs in size and composition. We therefore compare the full samples descriptively.

**Verification.** I inspected integer and scalar metadata in `checkpoints/best.pt` via ZIP and pickle opcode parsing, without loading model objects. Each local checkpoint’s SHA-256 matched its final evaluation manifest. The split is defined in `src/train/splits.py:13–27` and saved in `src/train/checkpoints.py:60–74`. See `src/datasets/ecal_tpad_shards.py:887–890,980–990,1019–1029,1111–1125` and TRACE `train.log:7–12`. Subtract 500,000 from mixed 3e indices and leave 2e indices unchanged before joining to a baseline. I cross-checked the intersections against `data/{2e,3e}/event_metrics.csv` in 019, `017_transformer_1m_best_test_performance` and `018_gravnet_1m_best_test_performance` under `outputs/plots_development/`. All common events agree in hit count, total raw energy and minimum width-normalised separation to within 10⁻¹⁰. All 100,000 events per multiplicity match across baselines.

As a diagnostic only, restricting both scores to the verified common test events gives 84.124% for the fixed Transformer and 84.135% for TRACE in 2e, and 74.907% and 74.474% in 3e. These are ratios of summed `aligned_correct_hits` to summed `num_hits`. The tiny 2e difference changes sign on common events. No ranking or equivalence claim follows. Do not silently substitute these subset results for the full-sample table.

## Targets, masks and measurement

### High · Logits and confidence

**M:770–787 and R:464–469.** The text calls softmax outputs logits and bounds logits by [0,1]. This reverses the terminology and changes the definition of the plotted quantity. The entropy equation itself is sound. See `src/eval/permutation_aligned.py:101–107,292–298,500–551` and the linear head in `src/models/ecal_transformer.py:60,94–97`.

> The classifier outputs real-valued logits. Softmax converts them to class probabilities that sum to one. Hit confidence is the largest of these probabilities. For each event we average hit confidence and, separately, normalised entropy over the retained ECal hits. Higher mean confidence and lower mean entropy were associated with higher aligned accuracy. These associations do not establish probability calibration.

At R:491–506 the upper curve ranks hits across the sample and the lower ranks events by mean confidence. Both reuse the alignment determined on all retained hits in the event.

### Medium · What changed when deposits were summed

**M:295–304,354–367,386–398,465–472 and A:107–118.** The supported final rule is the largest *summed* contribution. The production cache is described as legacy in the baseline `train.log:11` and TRACE `train.log:10`. Missing rule metadata also defaults to legacy. The model loader validates non-noise fractions and reconstructs the dominant label from the largest original fraction before canonical ordering. A legacy cache entry alone is no evidence of incorrect training. See `src/datasets/ecal_tpad_loading.py:59–82,105–188,285–289,332–376`, baseline `config.json:64` and TRACE `config.json:62`.

> We stored per-origin energy fractions in the shards. At loading, we selected the largest fraction to determine the dominant origin and ordered the origins by the unweighted mean y of the non-noise hits they dominated.

The final sentence of M:367 overstates the evidence. In `outputs/summed_origin_energy_20k/SUMMED_ORIGIN_20K_FINDINGS.md:38–69,81–93,102–121`, changing the rule changed 0.724% and 1.182% of labels. Scores changed when both training and scoring labels changed. The single-seed common-target comparison gives no clear training advantage on 20,000-event samples. It does not test the million-event models. Delete that sentence or use

> In a separate five-epoch Transformer study with 20,000 events per multiplicity and one seed, the two training rules gave similar accuracies when evaluated against the same targets.

**M:716–718.** The count of 297 improvements and the means 0.721932 and 0.736921 match a recalculation from the 3,000 records in `outputs/supervisor_demo_transformer_20k/transformer_3e_20k_seed7/ceiling_analysis/best/val/reference_event_accuracy.json`. Its `ceiling_manifest.json:2–15` and run `config.json:16–42`, `train.log:4–9` identify a two-layer development Transformer of width 64 with a 16,000/3,000/1,000 split. The earlier label convention is indicated by the development comparison above. The corresponding summed-target epoch-5 records give 298 improvements and different means. The active PNG is byte-identical to `outputs/plots_development/013_electron_shower_statistics_refined_layout_20k/08_3e_global_label_swap_recovery.png`. Its `manifest.json:16–18` identifies the redrawn data from `005_ceiling_geometry_detector_context/data/3e_centroid_axis_records.json`, whose `manifest.json:8–11` points back to the supervisor demo.

> Illustration using 3,000 three-electron validation events from an earlier 20,000-event Transformer study. Global relabelling improved 297 event scores (9.9%) and raised mean accuracy from 0.722 to 0.737.

Scope the split, optimiser and campaign statements at M:480,651 and 673 to the main runs. The development run predates the summed-rule commit 41e06cb. The preceding implementation at 11fbd97, `src/datasets/tensorize.py:166`, chose the largest individual deposit.

### Medium · Precisely define the TRACE targets

**M:349–361,371–391,609–646, R:569,586.** A stored zero-energy contribution is insufficient for membership. The numerical bit order is also useful for reading the confusion matrix.

> The set target contains each electron with strictly positive simulated energy fraction. Slots 1, 2 and 3 contribute bits of value 1, 2 and 4 respectively. Noise has the empty set and target fractions (1,0,0,0). For each set class the weight is proportional to the inverse square root of its training hit count. We normalised these eight weights to a mean of one. Each loss term then entered the objective with coefficient one.

See `src/eval/contributor_set_postprocessing.py:15–31`, `scripts/train_ecal_tpad_contributor_set_slot_model.py:308–345`, TRACE `config.json:26–29,65–88` and `src/train/ecal_tpad_contributor_set_slot_model.py:18–74`. Equal coefficients do not imply equal contributions to the loss. Specify that the fraction softmax in the loss is the **raw** four-way distribution and the event denominator counts ECal hits including retained background.

Slot targets are derived from canonical hard hits or positive fraction mass. Count truth comes from event metadata where available (`src/train/ecal_tpad_slot_batching.py:81–121`). The canonical mapping first enumerates origins dominating at least one hit. An electron that never dominates a hit would receive no dedicated column in this path. This is a potential edge case, not an observed test failure. I checked every saved validation and test record in TRACE `val_event_predictions.json` and `test_event_predictions.json`. All 200,000 slot targets agree with multiplicity. On test data the third-slot threshold alone reproduces all 100,000 predictions, including three 2e overcounts and fourteen 3e undercounts.

### Medium · Interpretation of class and layer plots

- **R:337–355,586.** “Rows refer to the true canonical labels. Columns refer to predictions after the event-wide relabelling. The middle label in three-electron events has lower recall. Its intermediate mean y need not imply the smallest transverse distance to another shower.” The matrix counts aligned predictions (`src/eval/permutation_aligned.py:448–465`). Likewise at R:586, “Among mixed sets, {1,3} has the lowest recall. These slots are the extremes in mean y.” Their separation in two dimensions and the cause of the errors cannot be read from label order. See TRACE `final_metrics.json:220–301`.
- **M:755–768,792–841, R:375–405.** “At each layer we average over events with at least one retained hit there, using the same full-event assignment of labels. The energy weights are reconstructed hit energies clipped at zero.” Replace “deposited energy” at R:405 with “reconstructed energy”. The code forms geometric weights from that energy times the truth fraction, drops origins of zero total weight and omits width ratios with denominator at most 10⁻¹². See `src/eval/permutation_aligned.py:171–244,248–256,310–355` and `scripts/plot_permutation_aligned_validation.py:256–284`. Ordinary hit count fixes the permutation, with the first lexicographic maximiser retained in a tie (`src/eval/event_diagnostics.py:200–211`). No energy re-optimisation occurs in this evaluation.
- **R:295–298.** “Validation accuracy changed little after the first epoch, although cross-entropy continued to improve.” Comparable accuracies alone cannot identify how many individual decisions changed.

## Campaign evidence and reproducibility

**Medium · M:16–25,95–104,531–537,651–685, R:190–224,569–573 and `references.bib:16–22`.** The repository citation predates the August campaigns. The following directories under `ml_ldmx/outputs/` contain the recorded submission revisions in `campaign_manifest.txt:1–18`. Submission precedes job start, so an exact execution revision remains unconfirmed. The full run names are in `scripts/submit_cosmos_final_model_performance_plots.sh:17–26`.

| Campaign | Submission commit | Matching jobs in submitted_jobs.tsv |
|---|---|---|
| `cosmos_baselines/report_baselines_1m_b32_20260806_013942` | `6a31f590f33c59d04eca37f3921405847c2fc6a5` | 3463505 and 3463506, GravNet only |
| `cosmos_baselines/report_preln_transformer_1m_20260809_032654` | `304501172cb29f6dd0065a6bee17dce0509affbe` | 3472013 and 3472014, pre-LN Transformer |
| `cosmos_contributor_set_slot/contributor_slot_1m_20260809_161449` | `a674b079c67d25233ad6e04ee6876f8680bef5ae` | 3472923, TRACE |

Training arguments match `scripts/submit_cosmos_baseline_1m_campaign.sh:16–31,159–166` (ignore the older Transformer calls), `scripts/submit_cosmos_preln_transformer_1m_campaign.sh:98–102` and `scripts/submit_cosmos_contributor_set_slot_1m.sh:79–100`. The current checkout is `c8932cc55c5cfca2608896c1c26ae181aa40b6cf`. Package changes since the two later submissions concern plotting. Changes since the GravNet submission also include model families, views and analysis. The core GravNet model, supervised loss, target loader and scaler agree across those revisions.

> The campaign manifests record submission revisions 6a31f59 (GravNet), 3045011 (pre-LN Transformer) and a674b07 (TRACE) of ml_ldmx. All five runs used seed 7 and NVIDIA A100 PCIe 40 GB GPUs. The baseline runtime records identify Python 3.11.5 and PyTorch 2.7.0+cu126. The project specifies PyTorch Geometric 2.7.0.

See each `train.log:1`, baseline `run_overview.json:5–8` and all three revisions of `requirements.txt:1–14`. The installed PyG and extension versions and TRACE interpreter build remain unverified. Slurm wrappers print the runtime commit and Python version (`scripts/sbatch/cosmos_train_baseline.sbatch:131–154`, `scripts/sbatch/cosmos_train_contributor_set_slot.sbatch:95–104`), but local `outputs/slurm/` is empty.

**Medium · Dataset scope.** At M:181–184,204–212 use “approximately ten million events per multiplicity”. `outputs/plots_development/016_electron_shower_statistics_full_cache/summary.json:37–44,114–121` records 9,989,969 2e and 10,014,980 3e processed events. Three and four events respectively have a different count of positive-weight origins from the recorded multiplicity. `015_electron_shower_statistics_1m_per_sample/summary.json` at the same lines records a million of each and zero such discrepancies. This is a geometry diagnostic (`scripts/develop_electron_shower_statistics.py:156–181,400–412`). Neither cache count establishes how many primaries were generated or whether any were reused. At M:100–102 cite a separate location for simulation and overlay scripts if available. The tracked ML scripts do not substantiate the claim that the exact production scripts are archived there.

### Verified training and evaluation lineage

| Run | Parameters | Batch | Epochs completed | Best epoch | Mean training minutes per epoch |
|---|---:|---:|---:|---:|---:|
| GravNet 2e | 267,666 | 32 | 11 | 10 | 46.8 |
| GravNet 3e | 267,795 | 32 | 11 | 9 | 49.7 |
| Transformer 2e | 415,618 | 64 | 11 | 10 | 38.3 |
| Transformer 3e | 415,747 | 64 | 15 | 14 | 40.1 |
| TRACE mixed | 1,155,855 | 32 | 15 | 15 | 47.8 |

I used each baseline `train.log:18–20` and TRACE `train.log:15`, run `config.json:9–65`, and the minima of `val_loss` and means of `train_elapsed_sec` in `history.csv:2–12` or `:2–16`. These agree with `config/tables/results_baseline_architecture.tex:5–17` and the selected checkpoints in 017 and 018 `manifest.json:21–30,46–56` and 019 `manifest.json:20–30,42–52`. The timer includes data retrieval and metric updates (`src/train/hit_classifier_baseline.py:119–160`). Use “mean training-loop time per epoch, excluding validation” and remove the unquantified batch-64 extrapolation at R:219. These logs do not isolate the cost of neighbour search.

**Medium · Final versus selected epochs.** Replace R:221–224 with “We selected the checkpoint with the lowest validation loss in each run, then compared the selected checkpoints on the held-out test sets.” Training scripts evaluate the model still in memory at the end (`scripts/train_hit_classifier_baseline.py:1156–1164,1234–1249` and `scripts/train_ecal_tpad_contributor_set_slot_model.py:636–650`). Baseline `final_metrics.json` differs in epoch and scoring convention from the headline evaluation. TRACE’s last epoch happens to be its selected one.

**Low · Stopping rule.** At M:672–685 use “Patience reset when validation loss fell by more than 10⁻⁴ below the last qualifying minimum. We saved every strict minimum, including smaller improvements.” In the 2e Transformer `history.csv:9–12`, epoch 10 improved on epoch 8 by 0.00009039. It saved the best parameters while patience reached three at epoch 11. R:300–306 is consistent. See `src/train/early_stopping.py:14–41` and `scripts/train_hit_classifier_baseline.py:1076–1156`. On resumption the split is recomputed and checked, and patience reconstructed from history. Random-number generator state is absent (`src/train/checkpoints.py:53–75,110–116`). Avoid implying bitwise-identical resumed training.

### Checks that support retaining the method

- **M:250–302,404–458 and A:61–94.** Branch names, cell matching, unsorted observation order, two flags, eight fields, clipped log1p and separate raw energies agree with `src/io/branches.py:16–45`, `src/io/root_reader.py:89–109,282–326` and `src/datasets/tensorize.py:23–46,212–254,338–349,441–505`. An unmatched non-noise row raises an error. File-level skipping is configurable (`src/datasets/ecal_tpad_shards.py:396–407`). At M:287–290 prefer “The networks receive reconstructed features. Simulation truth supplies targets, evaluation labels and the baseline noise selection.” The 27,603 background hits at R:34–42 reconcile as 22,070 training, 2,725 validation and 2,808 test from TRACE `config.json:69–77` and `final_metrics.json:28–34,194–200`.
- **M:543–580,591–611 and A:181–244.** The two architecture diagrams agree with `src/models/gnn_gravnet.py:39–86`, `src/models/ecal_transformer.py:41–60,94–97` and `src/models/ecal_tpad_contributor_set_slot_model.py:48–87,134–161`. The [PyG 2.7.0 convolution](https://github.com/pyg-team/pytorch_geometric/blob/2.7.0/torch_geometric/nn/conv/gravnet_conv.py#L53-L118) supports self-candidacy, mean and maximum aggregation and exp(−10d²) in `sections/2theory.tex:297–321`. The [PyTorch 2.7.0 encoder](https://github.com/pytorch/pytorch/blob/v2.7.0/torch/nn/modules/transformer.py#L706-L942) supports the pre-LN account at lines 366–377. Training-time GravNet batch normalisation pools nodes across the batch although the graph edges remain event-local. TRACE’s log count includes every valid ECal and TPad row.
- **M:609–666.** Baseline cross-entropy averages over supervised hits. TRACE averages per-event objectives. Masks, optimisation and clipping agree with `src/train/hit_classifier_batching.py:67–88,104–164`, `src/train/hit_classifier_baseline.py:44–64,143–150`, `src/train/ecal_tpad_contributor_set_slot_model.py:30–74,307–341`, `scripts/train_hit_classifier_baseline.py:995–996` and `scripts/train_ecal_tpad_contributor_set_slot_model.py:464–465,521–524,558–559`. The baseline histories show a constant learning rate. TRACE’s `history.csv:2,9,16` shows 0.0003 at epoch 1, 0.00015 at epoch 8 and 0.000075 at epoch 15.

### Medium · Keep the TPad studies separate

At R:531–536 the 3e baseline uses epoch 14 (the stored zero-based 13 in `tpad_ablation/best/test/ceiling_manifest.json:2–9`). The evaluation removes tokens after preprocessing (`scripts/analyze_hit_classifier_ceiling.py:169–197,224–233`). Its summary is native, so use event-level aligned fields for the comparison. The energy-weighting discrepancy requires a separate numerical check.

At R:714–737 use “For an earlier TRACE model trained on a 100,000-event sample, we removed TPad rows only at inference. The removal also changed the number of tokens in the event summary. The difference measures sensitivity of that checkpoint to the intervention.” See `scripts/analyze_contributor_set_tpad_ablation.py:137–157,185–187,430–443` and `outputs/cosmos_contributor_set_slot/contributor_slot_scaling_20260807_051224/contributor_slot_100k_h192_l3_b8_seed7/tpad_mechanism/best/test/tpad_mechanism_summary.json:20–24,188–192,348–362`. This was epoch 14 of the development run, with 10,000 test events.

R:735–737 should say “A comparison of separately trained, validation-selected models across several seeds remains follow-up work.” A single-seed ECal-only counterpart already exists in `outputs/cosmos_contributor_set_slot/contributor_slot_ecal_only_1m_race_20260820_144055/ecal_only_contributor_slot_1m_h192_l3_heads8_b32_seed7_gpu/`. Its `history.csv:15–16` selects epoch 14 while `final_metrics.json:4–6,189` reports epoch 15. I independently matched all 100,000 final event records by source, entry, index and truth. They show 24 count errors without TPad and 17 with TPad, including ten common errors. These final-epoch observations do not replace the validation-selected comparison and establish neither equivalence nor an improvement across seeds.

