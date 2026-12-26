# Background shortening review

Reviewed the active report selected by `overleaf_project/main.tex`, especially `sections/2theory.tex`, against the introduction, methodology, relevant results and conclusions. The unused `GOOD_theory.tex`, `old_stuff` files and standalone discussion file are not part of the current report. The report source has not been changed by this review.

The next step should be a structural shortening of the background, beginning with the dark-matter material and the opening LDMX subsection. Keep material that helps a reader understand the detector inputs, the shower-separation problem, the model choices or the interpretation of a result. Material whose only purpose is to introduce the wider field can be much shorter.

This is an editorial review of the supplied text, not a verification of the cited literature. Existing citation keys are retained in the example below. Layout and bibliography cleanup remain separate later tasks.

The background contains approximately **5,900 words**. A reasonable first target is **3,300–3,800 words**, a reduction of roughly **35–45%**. These are approximate source-text counts: comments, citations, cross-references, displayed equations and table bodies were excluded; headings and inline captions were included. Imported figure files were not expanded. These estimates are not compiled page counts.

| Current part | Approximate words | Suggested target |
| --- | ---: | ---: |
| Dark Matter Particle Physics | 1,470 | 150–250 |
| The Light Dark Matter eXperiment | 2,550 | 1,700–2,000 |
| Machine Learning for Set-Based Detector Reconstruction | 1,930 | 1,400–1,550 |

## Specific cuts and rewrites

Line numbers refer to the reviewed source and will change after editing.

| Location in `sections/2theory.tex` | Proposed revision | Reason |
| --- | --- | --- |
| Dark Matter Particle Physics, lines 2–230 | Replace with two or three short paragraphs: the unresolved particle interpretation, the LDMX missing-momentum benchmark, and why visible-event reconstruction matters. | The study uses non-signal electron simulations and does not calculate relic abundance or dark-matter sensitivity. |
| A Brief History of Dark Matter, line 32 | Remove the standalone history: Galileo, Lundmark/Zwicky, the development of cosmology and the three-item candidate checklist. | None of these is used in the reconstruction method or interpretation. Preserve the longer account in an earlier draft if desired; moving it into the submitted appendix would retain its length. |
| Thermal Relics and the Sub-GeV Frontier, line 115 | Remove the freeze-out tutorial, WIMP discussion, candidate mass-range figure and generic SM-to-DM diagram. Retain a brief explanation of the invisible dark-photon benchmark. | The reader needs the experiment's signature, but does not need a survey of candidate models to understand this work. Keep the dark-bremsstrahlung diagram only if it contributes beyond the retained detector schematic. |
| Search Strategy and Physics Goal, line 234 | Remove the second explanation of the mediator and invisible decay. Reduce the exposure discussion to the throughput motivation. Remove the exclusion plot and its explanation of the benchmark quantity `y`. | The production process is explained immediately above; the exclusion plot introduces parameters that the thesis never evaluates. This is a content cut, independent of later figure layout. |
| Detector Layout, line 325 | Retain a compact description of the detector chain and one informative overview, preferably the labelled cutaway. Remove the solid-model illustration and retain the signal schematic only if it adds something essential. | Three overview figures have overlapping explanatory roles. ECal and TS deserve the detailed descriptions because they supply the model inputs. |
| Electromagnetic Calorimeter and Electron Showers, line 412 | Shorten lightly. Keep sampling, shower development, granularity, the Molière scale and the geometry used in this study. Compress the CMS technology relationship and construction details. | The results use shower depth, transverse separation and the Molière radius. Cutting those explanations would make the analysis harder to interpret. |
| Trigger Scintillator and Trigger-Pad Tracks, line 490 | Keep most of the substance, with tighter prose. Define TS versus `TriggerPadTracks` once, and state the measured centroid, photoelectron count and imperfect correspondence with electron multiplicity. | These distinctions are necessary for the input representation, counting result and ablation interpretation. |
| Triggering, line 514; Pile-Up and Reconstruction, line 558; Practical Physics Reach, line 621 | Consolidate the repeated motivation. Keep a short trigger explanation, one Poisson example, the overlap problem and the reason retaining multi-electron events matters. Remove Practical Physics Reach as a separate subsection. | Exposure, useful events, online/offline scope and the purpose of this thesis are currently restated several times. Detailed clock rates and the benchmark trigger-efficiency example are optional context. |
| Learning a Reconstruction Mapping, line 661; MLPF Reference Case, line 702 | Condense to a short motivation for supervised reconstruction and a focused account of what TRACE borrows from particle flow. | Rule-based and learned reconstruction being complementary is explained repeatedly. The accelerator footnote and general history of ML uptake do not advance the task. |
| Detector Events as Unordered Sets, line 724 | Retain the unordered-set representation and permutation-equivariance equation. Shorten the comparison with image-based methods. | This directly explains the architecture choices. Input-order equivariance should remain distinct from the electron-label permutation alignment defined in methodology. |
| GravNet, line 767; Transformer, line 823 | Keep their information-exchange mechanisms and principal differences. Trim the wider model survey and repeated references to MLPF. Leave implementation-specific settings in methodology. | A reader needs to understand learned neighbours versus attention, but not several overlapping arguments for the same architecture choice. |
| GravNet–Transformer Analogy, line 885 | Retain the comparison table and approximately one short paragraph. Remove the extended hardware-lottery, TPU and FlashAttention discussion. | The hardware discussion is disproportionate to the evidence presented. The results report implementation-specific training times with different batch sizes, not a controlled inference-speed comparison. |

## Suggested reading order after revision

1. **Physics motivation and LDMX:** the missing-momentum signature and the detector overview.
2. **Detector information used in this work:** ECal hits, electromagnetic showers and reconstructed TS candidates.
3. **Pile-up and the reconstruction task:** why showers overlap, why multiplicity matters, and the offline scope.
4. **Learning from unordered detector objects:** supervised targets, particle-flow inspiration and permutation equivariance.
5. **GravNet and Transformer encoders:** their mechanisms and a concise comparison.

These can be implemented within the current section hierarchy; reorganising every heading is unnecessary for the first pass. The important change is that the chapter reaches the reconstruction problem much earlier.

## Example replacement for the dark-matter opening

The following is a proposed replacement for the current Dark Matter Particle Physics subsection, including its history and thermal-relic subsections. It is not intended to be pasted alongside the existing opening of Search Strategy and Physics Goal: that subsection must then start with the experimental setup instead of repeating dark bremsstrahlung.

```latex
\subsection{Physics Motivation}
\label{sec:dm_particle_physics}

Astronomical and cosmological observations reveal gravitational effects that,
within general relativity, cannot be explained by the observed ordinary
matter alone. \Gls{dm} is the leading explanation, but its particle nature
remains unknown. This motivates searches for particles beyond the \gls{sm},
including the sub-GeV candidates targeted by \gls{ldmx}
\cite{bertone2016-history-dark-matter,cirelli2026-darkmatter,ldmx2025-overview}.

LDMX searches for invisible-particle production through missing momentum in
electron fixed-target interactions. In a benchmark process, an incoming
electron scatters in the field of a target nucleus and radiates a dark
photon, which decays into invisible dark-sector particles. The measured
recoil electron then carries less momentum than the incoming electron,
without additional visible activity accounting for the imbalance. Tracking
and calorimetry are needed to distinguish this signature from ordinary
interactions in which visible particles escape detection
\cite{akesson2018-ldmx,ldmx2025-overview}.

The reconstruction problem studied here arises when several beam electrons
enter the same readout window and produce overlapping calorimeter showers.
Recovering per-electron information could help make these events useful to
the experiment. This thesis studies that capability using simulated
non-signal events; it does not evaluate dark-matter sensitivity.
```

This opening retains the connection to the physics goal while allowing the detector and reconstruction study to carry the background. The detailed particle-production mechanism is useful context, but should be described only once.

## Corrections and gaps to address with the content pass

These findings should be resolved as the relevant passages are revised. They are not an exhaustive audit of the report.

- **An incorrect named mechanism:** `sections/5Results.tex:30` attributes charged-particle deflection in the dipole field to Lenz's law. The relevant mechanism is the Lorentz force. The further claim that this explains the observed distribution width should be supported or phrased as a possible contribution; correcting the name alone does not establish the cause of the measured width.
- **Conflicting simulation versions:** `sections/4Methodology.tex:134` says the single-electron source was generated with the configuration in the version table, which lists `v4.7.3`. The dataset table at line 208 lists `v4.6.2` for that source. Verify the production records and distinguish source-event generation from overlay/digitisation, rather than choosing a version from the prose.
- **An imprecise account of stochastic transport:** `sections/2theory.tex:581` uses “nondeterministically reversible” as an explanation of stochastic propagation. Remove this phrase. State the independent-transport approximation plainly and retain the point that the combined detector response can lose origin information. If the independence equation is removed here, adjust its explicit reuse in `sections/4Methodology.tex:156`.
- **An unnecessarily confusing inverse equation:** `sections/2theory.tex:671` introduces a formal inverse and immediately explains why it does not generally exist. Use a direct task formulation such as `R_theta(X) approximately T(Y)`, defining `T(Y)` as the truth-derived targets. This also matches the actual outputs more closely than implying full recovery of the generated event.
- **An overstatement about offline processing:** `sections/2theory.tex:546` says offline reconstruction has “no deadline.” Replace with “is not subject to the trigger's real-time latency constraint.” Keep the distinction between the full-resolution study inputs and coarse trigger inputs.
- **An ambiguous description of TS information:** `sections/2theory.tex:509` says the candidates provide electron “energy.” The methodology defines their inputs as centroid and photoelectron count. Describe those measured quantities directly; do not imply a calibrated measurement of each incoming electron's beam energy without establishing one.
- **Study geometry versus cited detector design:** retain the explanation at `sections/2theory.tex:428` distinguishing the 32-layer study geometry from the 34-layer performance simulations cited from the design report. The layer-resolved results need this context even in a shorter background.
- **A missing link to the actual sampling:** when retaining the Poisson motivation, state briefly that the study conditions on fixed two- and three-electron samples. The methodology says Poisson sampling was disabled; the background should not leave the reader expecting an inclusive Poisson-distributed dataset.
- **Obvious prose repairs:** examples include “gravity is disconnected described separately,” “wo-electron,” and “techincally” in the background. Replace relative dating such as “the latest iteration from the start of this year” with a year or a specific study.
- **Visible draft material:** `main.tex:95` contains an uncommented OTHER TITLE SUGGESTIONS block that will appear in the compiled report. Remove it during final content cleanup. This is separate from the many commented drafting notes, which do not contribute to the printed length.

The first revision should cover **Dark Matter Particle Physics and Search Strategy and Physics Goal together**, aiming for approximately **400–550 words combined**, before captions. This removes the largest self-contained digression and prevents the shorter opening from leaving repeated explanations directly below it. Then consolidate the pile-up motivation and shorten the architecture comparison. After those edits, check surviving cross-references and compile to confirm the actual reduction before beginning layout work.
