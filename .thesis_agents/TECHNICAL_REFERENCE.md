# Scientific and code reference · 26 December 2026

Use this when working on science, notation, results or reproducibility. It summarises the manuscript and local implementation at handover. The numbers are transcribed from the active tables, with no new training or evaluation. Verify the source again before publishing a change.

## Physics and data

- [Background](../thesis_report/overleaf_project/sections/2theory.tex) motivates the LDMX missing-momentum search. Invisible production can leave a low-momentum recoil electron. Ordinary hard bremsstrahlung followed by photonuclear interactions can also obscure energy. The thesis studies the reconstruction problem in inclusive simulation.
- The [design report](../thesis_report/design_report_ldmx.pdf) Fig. 3.60 illustrates 17 bilayers or 34 planes used in performance studies. The proposed detector has 16 bilayers or 32 planes. Independently, the `ldmx-det-v15-8gev` geometry used here has 32 silicon sampling positions with variable spacing and alternating x offsets. Check the [geometry and track producer links in the revision report](../thesis_report/finalization/background_revision_report.md).
- The silicon–tungsten ECal design has about 40 radiation lengths, seven hexagonal modules per plane and 432 readout cells per module. The effective Molière radius of about 25 mm is a lateral shower scale. It supplies no hard threshold for resolving two showers. Offline models use full-resolution reconstructed hits.
- Three trigger-scintillator modules supply clusters matched into trigger-pad (TPad) tracks. The track producer averages the constituent clusters' one-dimensional channel centroids and photoelectron counts. These counts describe scintillator light yield. Nearby electrons can share a candidate. The model receives no explicit correspondence between a track and a shower.
- At a Poisson mean of one, 26.4% of buckets contain several electrons and those buckets carry 63.2% of the electrons. Design report Table 4.9 gives a separate online trigger example. Accepting up to four tracks versus one increased simulated signal efficiency from 0.58 to 0.88 at about 1 kHz for a 0.1 GeV benchmark using the first 20 layers. Keep this distinct from the thesis's offline metrics.
- [Methodology](../thesis_report/overleaf_project/sections/4Methodology.tex) and the [Appendix](../thesis_report/overleaf_project/sections/8Appendix.tex) describe an existing pool of about one billion inclusive 8 GeV single-electron events from `ldmx-sw v4.6.2`. Disjoint sources were overlaid before joint digitisation and reconstruction in v4.7.3. Fixed counts of 2e or 3e produced ten million events per multiplicity. Poisson sampling was off. Credit Eliot's origin-identifier fix, `petren2026-ldmx-origin-id-pr`. The [overlay script](../to_send_to_cosmos_cluster/overlay_variable_inputs.py) is in the outer tree.

## Inputs, targets and metrics

- Each event is a variable-size unordered set. The combined row is `[is_ecal, is_tpad, x, y, z, E, centroid, PE]` with irrelevant fields zero-filled. Production transforms E and PE by `log1p(max(value, 0))` before training-set standardisation. The flags identify row types. ECal rows alone receive hit supervision. Model features exclude truth.
- Sum simulated energy deposits per electron in each matched cell before choosing the largest contribution. A dominant label discards the relative shares. Preserve the difference between deposited truth energy, raw reconstructed hit energy and the transformed model input. The baseline removes simulation noise hits. TRACE retains them as background.
- Training uses **canonical y**. Order origins by increasing unweighted mean y of the non-noise ECal hits each dominates. Reorder fraction columns consistently. This changes class names at load time and leaves tensor row order intact.
- **Row equivariance** means row predictions follow an input reordering. An **invariant event output** stays the same. **Label alignment** is a separate evaluation procedure. Choose the single global relabelling that maximises ordinary hit accuracy per event (2 or 6 candidates). Reuse it for energy weighting. Training curves can remain unaligned.
- Pooled accuracy counts every hit. Mean event accuracy weights events equally. Energy weighting uses untransformed reconstructed E. Paired bootstrap comparisons resample complete events for fixed checkpoints. They exclude training-seed variation. Keep percentages distinct from percentage-point differences.
- Truth-assisted projected centroids and RMS widths use weights `E_rec × f_truth`. Divide each pair's centroid distance by `sqrt(s_i² + s_j²)`, then take the smallest ratio in the event. Median values are 0.724 for 2e and 0.353 for 3e. A 3e event offers three pairs versus one for 2e. Smaller separation and deeper sparse layers are associated with lower accuracy. These plots alone cannot isolate causes or define an observable for real data.

## Reported runs

Each baseline uses a million events at one known multiplicity. TRACE uses 500,000 of each multiplicity combined. Each million splits into 800,000 training, 100,000 validation and 100,000 test events. Model selection uses validation loss. The best checkpoint tracks strict minima. The early-stopping criterion has its own minimum improvement. See the [architecture and timing table](../thesis_report/overleaf_project/config/tables/results_baseline_architecture.tex).

| Model | Actual configuration and interpretation |
|---|---|
| GravNet | Width 128, four residual blocks, k = 16, four learned coordinates, 128 propagated features in the campaign. Each block rebuilds its event-local graph. PyG 2.7.0 includes self as a candidate and uses exp(−10d²), while the original paper used exp(−d²). Aggregate by mean and maximum, then apply the block's ReLU, dropout, residual and BatchNorm. O(Nk) counts messages after neighbour search. |
| Baseline Transformer | Width 128, three pre-LayerNorm blocks, four heads, feed-forward width 256 and final LayerNorm. Full attention across valid tokens within each event, padding masked, detector coordinates supplied, no sequence positional encoding. O(N²) attention pairs. The original paper and the older post-LN campaign differ from this run. |
| TRACE | Width 192, three pre-LayerNorm blocks, eight heads and a detector-type embedding. A masked mean, maximum and log(1 + token count) form the event summary. Three slot validity scores select between active patterns `110` and `111`. Hit heads predict eight contributor subsets and four fractions including background. All three losses have equal coefficients. Post-processing excludes impossible sets, gates fractions and derives count, dominant origin and mixed status. |

The baselines each assume the count through their fixed output size. TRACE derives the count from slot validity. Neither needs a separate learned count head. A100 mean training minutes per epoch excluding validation were 38.3/40.1 for the Transformer (2e/3e, batch 64, 0.416 M parameters) and 46.8/49.7 for GravNet (batch 32, 0.268 M). Different batches, implementations and single trained instances limit generalisation. Trigger latency was never measured.

## Results to keep straight

[Results and Discussion](../thesis_report/overleaf_project/sections/5Results.tex) · [Conclusions and Outlook](../thesis_report/overleaf_project/sections/7Conclusion.tex) · [Abstract](../thesis_report/overleaf_project/sections/00abstract.tex)

| Permutation-aligned dominant origin | 2e pooled | 2e energy-weighted | 3e pooled | 3e energy-weighted |
|---|---:|---:|---:|---:|
| [Transformer](../thesis_report/overleaf_project/config/tables/results_baseline_performance.tex) | 84.20% | 89.76% | 74.84% | 83.18% |
| [GravNet](../thesis_report/overleaf_project/config/tables/results_baseline_performance.tex) | 83.79% | 89.26% | 74.01% | 82.13% |
| [TRACE, truth-noise removed](../thesis_report/overleaf_project/config/tables/results_contributor_baseline_comparison.tex) | 84.13% | 89.73% | 74.39% | 82.93% |

- The [paired baseline table](../thesis_report/overleaf_project/config/tables/results_baseline_paired.tex) gives Transformer minus GravNet **mean event** improvements of +0.417 and +0.850 percentage points. TRACE's mixed test split has 49,934 2e and 50,066 3e events. Its comparison with the baselines is descriptive.
- [Native TRACE evaluation](../thesis_report/overleaf_project/config/tables/results_contributor_performance.tex) uses epoch 15. Restricted count accuracy is 99.983% across 100,000 mixed events. Exact per-hit set accuracy is 72.41%. The native 77.04% dominant-origin score includes noise and uses no relabelling. Mixed-hit F1 is 0.551. Fraction MAE is 0.141 raw and 0.115 validity-masked.
- [Final 3e baseline ablation](../thesis_report/overleaf_project/config/tables/results_baseline_tpad_ablation.tex) gives +0.119 percentage points for intact minus removed TPad pooled hit accuracy on 100,000 events. The intact energy-weighted entry warrants a [cross-check](TASKS.md).
- [Counting ablation](../thesis_report/overleaf_project/config/tables/results_tpad_count.tex) uses an earlier 100,000-event development campaign and a 10,000-event test split. Intact minus removed gives +1.64 percentage points overall and +3.25 for true 3e. Both ablations remove an entire modality only at inference. They measure sensitivity under distribution shift. A causal claim about the additional information would require controlled retraining.

## Code navigation

Paths below start in the **separate [ml_ldmx repository](../ml_ldmx/)**. Consult its implementation and campaign settings together. General README defaults, older sizing studies and today's checkout can differ from the actual run. These are reference paths. Do not execute job submissions for editorial checks.

| Question | Where to look |
|---|---|
| Final pre-LN baseline | [Launcher](../ml_ldmx/scripts/submit_cosmos_preln_transformer_1m_campaign.sh) and [Transformer model](../ml_ldmx/src/ml_ldmx/models/ecal_transformer.py) |
| GravNet settings | [Baseline launcher](../ml_ldmx/scripts/submit_cosmos_baseline_1m_campaign.sh) and [model](../ml_ldmx/src/ml_ldmx/models/gnn_gravnet.py). Use the GravNet calls in this launcher. Its Transformer calls are earlier runs. |
| TRACE | [Campaign](../ml_ldmx/scripts/submit_cosmos_contributor_set_slot_1m.sh), [contributor-set model](../ml_ldmx/src/ml_ldmx/models/ecal_tpad_contributor_set_slot_model.py), [training](../ml_ldmx/src/ml_ldmx/train/ecal_tpad_contributor_set_slot_model.py) and [post-processing](../ml_ldmx/src/ml_ldmx/eval/contributor_set_postprocessing.py). Other slot and MLPF-lite files are distinct models. |
| Evaluation | [Performance plots](../ml_ldmx/scripts/submit_cosmos_final_model_performance_plots.sh), [permutation alignment](../ml_ldmx/scripts/plot_permutation_aligned_validation.py), [count ablation](../ml_ldmx/scripts/analyze_contributor_set_tpad_ablation.py) |
| Provenance leads | [Pinned requirements](../ml_ldmx/requirements.txt), [model family](../ml_ldmx/docs/maintained_model_family_design.md), [contributor design](../ml_ldmx/docs/contributor_set_slot_model.md), [historical baseline notes](../ml_ldmx/docs/cosmos_thesis_baseline_runs.md) and [scripts manual](../ml_ldmx/scripts/README.md). Verify the campaign commit and environment independently. |

## Corrections verified on 27 December · supersede corresponding earlier notes

See [results reconciliation](../thesis_report/finalization/overnight_review/08_results_reconciliation.md), [implementation](../thesis_report/finalization/overnight_review/02_implementation_consistency.md) and [statistics](../thesis_report/finalization/overnight_review/03_statistical_review.md). These are review findings. The active LaTeX still reflects the pre-review state.

- Campaign manifest revisions under `ml_ldmx/outputs/` are GravNet `6a31f590f33c59d04eca37f3921405847c2fc6a5`, pre-LN Transformer `304501172cb29f6dd0065a6bee17dce0509affbe` and TRACE `a674b079c67d25233ad6e04ee6876f8680bef5ae`. Avoid citing a single checkout as the source for every model. Runtime package evidence is separate.
- Final evaluation directories in `ml_ldmx/outputs/plots_development/` start with 020 (Transformer), 018 (GravNet), 019 (TRACE). Earlier `thesis_results` baseline exports are validation, final in-memory models. The development counting ablation in the 10 August 1m draft directory is usable for Table X.
- Main energy accuracy uses hit-optimal assignment, 83.18% for 3e. Table VII reoptimises for energy, 83.274% intact and 83.032% removed. Both were reproduced on the same events. Explain or recompute both arms. Never change just one number.
- TRACE count is genuinely inferred. Its 17 errors in 100,000 are confirmed. The 84.13% and 74.39% aligned hit comparison uses true multiplicity to restrict outputs after inference as well as removing truth-noise hits. Native 77.04% is different. The 0.115 fraction MAE follows both validity and contributor-set gating. The 20 GeV midpoint check is post hoc, truth-filtered and unsuitable as a fair published comparison. A separately trained ECal-only TRACE GPU run exists with validation minimum epoch 14 versus final epoch 15.
- Final Figure 25 needs replacement or relabelling. The current plot has 3,000 validation events per multiplicity from earlier runs. For final event-layer profiles the interval method depends on occupancy. See the [review-only previews](../thesis_report/finalization/overnight_review/previews/).
