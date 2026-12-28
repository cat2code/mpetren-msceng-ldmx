# Thesis review. Five-minute brief

Source checked 27 December 2026, 23:39 CET, against the working draft in `thesis_report/overleaf_project/`. **The overnight review reproduced the main table numbers from saved results and found no issue requiring new training.** Of the ten fixes below, one is done in source, one is partly done, and eight are open. PDF verification is still pending.

**Title settled.** *Which Electron?* with the subtitle *Hit-Level Reconstruction of Overlapping Showers in LDMX with Transformers and Graph Neural Networks* is in `main.tex`. The printed title alternatives, the stray full stop on the acknowledgements page and the bold “LK feedback” note are gone from source.

## Fix before publication

| # | Status | What was verified or still needs doing | Detail |
|---|---|---|---|
| 1 | **Done in source** | The printed title suggestions and stray full stop were removed from `main.tex`. The bold “LK feedback” note was removed from `4Methodology.tex`. Confirm in the PDF. | [06](06_editorial_review.md) |
| 2 | **Open** | Disclose that scoring restricts TRACE's predicted slots using the true electron count for the 84.13% and 74.39% hit-assignment results. §4.3.2 already says the events were grouped by true multiplicity, but still describes aligning all three slots. Clarify the scoring in the abstract, §4.3.2, §4.4.1, Table IX and Conclusions. TRACE infers the count from detector inputs. | [01, P11](01_scientific_integrity.md) |
| 3 | **Partial** | The abstract now mentions the total-energy cue. §4.3.3 gives the nominal 8 GeV per electron and the retrospective 20 GeV threshold result (99.986% on truth-noise-filtered energies). Add the caveat where the result is restated in §4.4.1 and the Conclusions. | [08](08_results_reconciliation.md) |
| 4 | **Open** | Figure 25 still uses the development validation plot in `5Results.tex`. Use the [final-test preview](previews/figure_25_final_test.png) and update the caption and discussion together. | [07](07_production_review.md) |
| 5 | **Open** | `5Results.tex` still attributes the magnetic deflection to Lenz's law. Use the Lorentz force explanation and qualify the interpretation of the width. | [01, P6](01_scientific_integrity.md) |
| 6 | **Open** | `4Methodology.tex` and `5Results.tex` still confuse logits and softmax probabilities. Define confidence from the maximum softmax probability and entropy from the full probability distribution. | [06](06_editorial_review.md) |
| 7 | **Open** | `5Results.tex` and Table VIII still credit slot validity for the move from 0.141 to 0.115. Credit the joint post-processing, including the selected contributor set. | [02](02_implementation_consistency.md) |
| 8 | **Open** | Table VII still labels 83.274% simply “Energy-weighted accuracy”. Mark its energy-optimal alignment and retain both that value and 83.18%. | [08](08_results_reconciliation.md) |
| 9 | **Open** | The parenthesis in `5Results.tex` still says the baselines have a count head. Delete it. | [02](02_implementation_consistency.md) |
| 10 | **Open** | Change the standardisation range to 3–8 in `4Methodology.tex` and `8Appendix.tex`. Keep the separate description of 3–6 as the ECal-only columns in Methodology. | [02](02_implementation_consistency.md) |

## Worth doing

- Figure 26 still uses the original asset and caption. Use the [preview](previews/figure_26_contributors.png) and align the caption with its labels and row totals.
- The citation pass is open. The two publication updates, the PyTorch 2.7 links and the narrower Lai et al. claim are still pending. [04](04_citation_audit.md)
- The language and TRACE naming pass is open. The acknowledgements still contain the flagged wording and Table IX still says “Slot Model Transformer”. [06](06_editorial_review.md)
- The abstract has been revised for the counting caveat. The fixed-count baseline assumption and TRACE's truth-conditioned assignment comparison still need the disclosures in [06](06_editorial_review.md).
- The conclusions still omit depth, confidence, model size and training time. Use those results to close the loop on the three research questions. [05](05_examiner_review.md)

## Decisions for Eliot

1. **Settled and applied in source, 28 December.** Scope and Limitations acknowledges the missing rule-based hit-assignment benchmark. Outlook proposes the LDMX variant of CLUE for a future comparison on the same test events. Check the new citations in the next build.
2. **Table VII.** Relabel the energy row (recommended), or drop it.
3. **Design-report Figures 1 and 2.** Use appears consistent with Lund's guidance for theses. A short confirmation through your supervisor would settle it.
4. **Generative AI statement.** Confirm it covers every tool used.
5. **Chapter 1–2 revision.** Confirm that you have reviewed it.
6. **Front page.** The title is settled. The source still uses `\today` and shows your personal email. The fixed date and public email choices are open.

## Sound as it stands

- The Transformer and GravNet results, their paired comparison and its confidence intervals.
- 17 counting errors in 100,000. Training and test events are separate within every run.
- The physics background, and the caution about seeds, real data and trigger latency.
- All 31 references exist. The origin-ID fix is confirmed to be in `ldmx-sw` v4.7.3.

## Still uncertain

- The exact PyTorch Geometric version installed on COSMOS, and the settings of the original single-electron sample.
- Whether noise hits were removed from the descriptive figures as the text claims (01, P7).
- Layout. The compiled PDF has not been inspected.

## Order of work

1. Resolve the remaining decisions and apply the open and partial fixes, followed by the references and language corrections.
2. Compile the latest draft on Overleaf. Give the next reviewer the PDF and, if available, `main.log` and the Biber log (`main.blg` or `output.blg`).
3. Use the local handoff in `.thesis_agents/NEXT_AGENT.md` to reconcile intervening source edits and complete Part 2 of [07](07_production_review.md) on that build.

Reports 01 and 03 were written in parallel with 08. Where they call the energy difference or the origin of Figure 25 unresolved, 08 and 03 settle it.

Reports. [01 physics](01_scientific_integrity.md) · [02 implementation](02_implementation_consistency.md) · [03 statistics](03_statistical_review.md) · [04 citations](04_citation_audit.md) · [05 examiner](05_examiner_review.md) · [06 editorial](06_editorial_review.md) · [07 production](07_production_review.md) · [08 results](08_results_reconciliation.md)
