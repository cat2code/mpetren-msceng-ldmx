# Morning brief. 29 December 2026

**Your drawings are back, the front page is tightened and the small factual fixes are in.** Nothing is committed. I also inspected all 71 pages of your PDF. No new training is needed. My edits have not been compiled, so the next Overleaf build is the test.

## Do this first, in order

1. **Skim the [change log](09_change_log.md).** Twelve small edits, each with before and after.
2. **Paste the fixes you agree with** from [ready to paste](10_ready_to_paste.md). Section A has errors any reader would notice, such as a broken sentence in §4.3.3.
3. **Update Overleaf.** Upload the seven files changed overnight:
   - `main.tex`
   - `sections/00abstract.tex`, `2theory.tex`, `4Methodology.tex`, `5Results.tex`, `8Appendix.tex`
   - `config/tables/results_baseline_tpad_ablation.tex`

   Also upload `gravnet_convolution.tex` and `transformer_encoder.tex` from `config/fig/`. **Overleaf has old versions of these two**, and their text runs outside the boxes.
4. **Recompile from scratch**, so that cached citation numbers are cleared. Put the PDF and log in `compiled_projects/02/`.

## New from the PDF

- **Two citations print as [0]** on printed page 7. Recompiling from scratch may fix it. If not, see [10](10_ready_to_paste.md), G1.
- **The log has 92 LaTeX errors**, all from the glossary. The pages still print, but with a large gap. A likely one-line fix is in [10](10_ready_to_paste.md), G2.
- **PyTorch Geometric's paper lost its citation** when Chapter 2 was shortened. See [11](11_chapters_1_2_cuts.md).

Every page finding is in [07](07_production_review.md), Part 2.

## The ten fixes

| # | Fix | Status |
|---|---|---|
| 1 | Printed drafting notes | **Done**, confirmed in the PDF |
| 2 | TRACE's hit accuracy is scored with the true electron count | Abstract done. Results, Table IX and Conclusions: [10](10_ready_to_paste.md), B |
| 3 | Counting caveat about total energy | Abstract and §4.3.3 done. §4.4.1 and Conclusions: [10](10_ready_to_paste.md), C |
| 4 | Old confidence plot (`confidence_accuracy_by_layer.png`) | Open: [10](10_ready_to_paste.md), E |
| 5 | Lenz's law | **Done** |
| 6 | Logits and probabilities | **Done** |
| 7 | What improved the fraction error | Open: [10](10_ready_to_paste.md), D |
| 8 | Table VII energy row | **Done** |
| 9 | “Count head” remark | **Done** |
| 10 | Standardised columns 3–8 | **Done** |

Fixes 2, 3 and 7 matter most, because they affect what the results mean.

## Your decisions

1. **Chapters 1–2.** You have not read the short version yet. I recommend keeping it, with four small additions listed in [11](11_chapters_1_2_cuts.md).
2. **Generative AI statement.** It names only ChatGPT and Codex, and says all generated content was reviewed. Add any other tools you used, including Claude, and make sure the review statement is true for Chapters 1–2.
3. **LDMX design report figures.** The cutaway and the ECal schematic are reproduced from it. A short confirmation through your supervisor would settle reuse.

Settled: the title, the missing rule-based comparison, Table VII, `\today`, your email on the front page, and the popular science summary.

## If there is time

- Replace the unreadable contributor matrix: [10](10_ready_to_paste.md), F.
- Reference updates, [04](04_citation_audit.md), and language corrections, [06](06_editorial_review.md).
- Answer all three research questions in the Conclusions. Depth, confidence, model size and training time are missing: [05](05_examiner_review.md).

## Still uncertain

- Whether the date now fits on page 1. By measurement it should, with some margin.
- The PyTorch Geometric version on COSMOS, and the settings of the original single-electron sample.
- Whether noise hits were removed from the descriptive figures, as the text says ([01](01_scientific_integrity.md), P7).

Earlier reports: [01 physics](01_scientific_integrity.md) · [02 implementation](02_implementation_consistency.md) · [03 statistics](03_statistical_review.md) · [04 citations](04_citation_audit.md) · [05 examiner](05_examiner_review.md) · [06 editorial](06_editorial_review.md) · [08 results](08_results_reconciliation.md). Their line numbers are from 27 December.
