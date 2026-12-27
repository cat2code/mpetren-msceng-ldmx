# Introduction and Background revision

## Executive summary

The Introduction now fits on one page. It asks how accurately the models group hits, when overlap makes that harder and whether TRACE can distinguish two from three electrons. The Background follows a beam electron through the detector to the reconstruction problem. The complete thesis fell from **81 to 70 PDF pages**. Methodology now starts on printed page 9, previously 19.

| Body text | Before | After | Reduction |
|---|---:|---:|---:|
| 1 Introduction, including 1.1 | 547 | 414 | 24% |
| 2.1 Dark matter and missing momentum | 1,334 | 252 | 81% |
| 2.2 LDMX detector and pile-up | 2,304 | 897 | 61% |
| 2.3 Set-based reconstruction | 1,812 | 1,063 | 41% |
| **2 Background** | **5,450** | **2,212** | **59%** |
| **Both chapters** | **5,997** | **2,626** | **56%** |

Counts use the “Words in text” field from TeXcount 3.1.1 with `-sub=subsection` on the two active files before and after editing. Headings, captions, formulae and imported figures are excluded. The chapter totals include their subsections.

## Editorial and scientific changes

- **Scope.** The baselines know the multiplicity. TRACE compares two allowed slot patterns. The 55/45 example shows why correct dominant-origin assignment leaves the energy split undetermined. Mixed-hit reconstruction remains exploratory. Removing TPad tracks at inference changes the input distribution, so the two tests measure sensitivity.
- **Physics.** I retained 2.1 as a short explanation of the search and one visible background. The history, candidate survey, freeze-out, WIMPs and projected reach had no role in the analysis. One reaction replaces two diagrams. Six figures were removed from the compiled document, including redundant detector views. All assets remain.
- **Detector.** The [design report](https://arxiv.org/abs/2508.11833) distinguishes the 34-plane simulation in its schematic from the proposed 32-plane instrument. The [v15 geometry](https://github.com/LDMX-Software/ldmx-sw/blob/v4.7.3/DetDescr/python/ecal_geometry.py) independently specifies 32 positions. The [track producer](https://github.com/LDMX-Software/ldmx-sw/blob/v4.7.3/TrigScint/src/TrigScint/TrigScintTrackProducer.cxx) averages cluster centroids and photoelectron counts. At unit Poisson mean, multi-electron buckets constitute 26.4% of buckets but carry 63.2% of electrons. The trigger example comes from Table 4.9 of the report.
- **Models.** The text separates row equivariance, event invariance and evaluation-time relabelling. The [original GravNet](https://arxiv.org/pdf/1902.07987) and [PyG 2.7.0](https://pytorch-geometric.readthedocs.io/en/2.7.0/_modules/torch_geometric/nn/conv/gravnet_conv.html) use different Gaussian exponents. The [original Transformer](https://arxiv.org/pdf/1706.03762) uses post-normalisation. The reported models use pre-normalisation and a final LayerNorm. A common message-passing equation and table replace the hardware-lottery discussion. Sparse message counts exclude neighbour search. Training times cannot establish trigger latency.

## Validation and scope

I built temporary copies with the existing `main.tex` and configuration using pdfLaTeX, Biber and MakeGlossaries from a temporary TeX Live 2026 installation. The final build resolved all 64 referenced labels, 31 cited keys and 16 glossary entries used in the edited chapters. I checked the rendered pages, Figures 1–4, Table I, Equations (1)–(5) and the transition to Methodology. Git diff and whitespace checks passed.

No box warnings remain in the edited chapters. Ten existing overfull lines remain in the contents, later chapters and bibliography, down from eleven overall. Existing package, bookmark and duplicate front-matter destination warnings remain. MakeGlossaries retried eight unnumbered front-matter locations and finished with zero rejected entries.

The two Chapter 2 TikZ inputs under `config/fig/` received spacing, arrow and caption corrections. The only other source change beyond the two chapter files was adding `pyg270-gravnet` to `references.bib`. Later chapters, glossary definitions and build settings are unchanged.

## Before publication

- Remove the visible alternative titles and stray full stop on the acknowledgements page once the title is settled.
- In §3.7.2, logits precede softmax. In §4.1.1, the Lorentz force governs deflection. The explanation of the horizontal width needs evidence.
- In §4.4.1, remove the speculation that the mixed-hit scores locate an intrinsic limit. The study establishes difficulty for these models and inputs.
- For the citation audit, pin `ml_ldmx-github` to the campaign revision, confirm the training environment against the pinned PyG version, check the publication metadata for `cirelli2026-darkmatter` and `pata2026-mlpf`, and verify reuse terms for design-report Figures 3.2 and 3.60. This was a targeted source check.
