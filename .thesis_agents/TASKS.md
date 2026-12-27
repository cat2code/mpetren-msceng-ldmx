# Thesis task list · 27 December 2026

**Paused for handover.** [Next agent prompt](NEXT_AGENT.md) · [Review checkpoint](OVERNIGHT.md) · [Session](sessions/2026-12-27_01_overnight_review.md).

The original committee reached the usage limit. Resume report 04 from citation 10 of 31. Prepare the examiner, editorial and production reports 05–07 and finalise the morning brief. Saved reviews 01–03 and 08 resolve several earlier leads, including the two energy-alignment conventions, the campaign hashes and the input column range. No manuscript changes have been applied from the review.

## Earlier review questions · 26 December

The list below records the starting questions. Consult the saved reports and 27 December [technical notes](TECHNICAL_REFERENCE.md) before repeating any investigation.

- Identify the actual training campaign revision for `ml_ldmx-github` and the installed PyTorch Geometric release. Compare with `pyg270-gravnet`. Local HEAD and dependency pins alone do not prove the run environment.
- Check publication metadata for `cirelli2026-darkmatter` and `pata2026-mlpf` against the originals.
- Verify attribution and reuse terms for the LDMX design report Figures 3.2 and 3.60, now reproduced in Chapter 2.

## Recommendations awaiting scope

These are leads for a later pass. Locations refer to the 26 December snapshot and may drift. Search within the named active file.

| Where | What to check | Evidence or decision needed |
|---|---|---|
| `sections/4Methodology.tex` near line 488 and `sections/8Appendix.tex` near line 125 | The text refers to six continuous columns as 3–6. In the eight-column layout the six continuous entries are 3–8. | The [normalisation helper](../ml_ldmx/src/ml_ldmx/datasets/preprocess.py) defaults to zero-based index 2 through the end. Confirm the campaign uses this setting before revising both passages. |
| `sections/4Methodology.tex` §3.7.2, near line 772 | Logits are the inputs to softmax. Define confidence from its output. | Check the implemented prediction and entropy definitions. |
| `sections/5Results.tex` §4.1.1, near line 30 | Charged-particle deflection follows the Lorentz force. The cause of the horizontal width remains unestablished. | Verify the geometry and field evidence before attributing the observed spread. |
| `sections/5Results.tex` near line 577 | The parenthesis about a separate baseline count head conflicts with the fixed-multiplicity setup. | Check which model the sentence refers to. The reported baselines assume the count and TRACE derives it from slot scores. |
| `sections/5Results.tex` §4.4.1, near line 774 | Remove speculation that mixed-hit performance identifies an intrinsic bound. | Keep the measured limitations and Eliot's stated interpretation. |
| `config/tables/results_baseline_performance.tex` and `results_baseline_tpad_ablation.tex` | The intact 3e Transformer energy-weighted entries read 83.18% and 83.274%. | New observation during handover. Check aggregation, masks, sample, checkpoint and evaluation scripts before deciding whether the figures should agree. No correction made. |
| `main.tex` acknowledgements near line 95 | Visible “OTHER TITLE SUGGESTIONS” and a stray full stop remain. | Confirm final title with Eliot and clean the visible page when in scope. |
| `sections/8Appendix.tex`, statement on generative AI | Confirm the disclosure matches actual work and review. | Author to confirm once final editing is complete. |

**Final publication check, when requested.** Run the [build and validation procedure](BUILD.md) on the final version. Inspect the title, contents, glossary, floats, cross-references, bibliography, appendix, page transitions and remaining warnings. Record the results against the last successful build.

## Completed

- [Introduction and Background revision](sessions/2026-12-26_01_background_revision.md) with targeted source checks, full compilation and editorial report.
- [Local handover setup](sessions/2026-12-26_02_handover_setup.md) with reusable startup prompt and archived author brief.

- [English popular science summary](sessions/2026-12-26_03_english_summary.md) with two alternatives, editorial review and LTH checks. V3 recommended. Final selection and Swedish editing remain open.
