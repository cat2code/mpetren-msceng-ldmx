# Production and publication check

**Part 1 records the original source review. Part 2 covers the PDF compiled on 28 December.** The [morning brief](00_MORNING_BRIEF.md) tracks which findings have since been addressed, including removal of the flagged drafting notes. The figure and table numbers match that PDF. They move up by two once the Feynman drawings are compiled in.

## Part 1. Source and figure files

**Passed**

- 101 labels, none duplicated. Every reference points to an existing label. Every glossary key used is defined.
- All 31 cited keys exist in `references.bib`.
- All included image files exist. The results plots are 1,200 to 4,954 pixels wide.

**Figures needing action**

| Figure | File | Problem | Action |
|---|---|---|---|
| 25 | `confidence_accuracy_by_layer.png` | Panel titles say “validation events”, whereas the section says it uses the test sets. From an earlier run. | Replace with [the preview](previews/figure_25_final_test.pdf). |
| 26 | `contributor_set_confusion.png` | Counts overlap neighbouring cells and are unreadable. Shows fractions while the caption says percentages. Lowest resolution of the results plots. | Replace with [the preview](previews/figure_26_contributors.pdf). Mention the reordered classes and the row totals in the caption. |
| 7 | `readout_vs_truth.jpg` | Shows log(E), log(n_pe) and `centroid_y`. The text uses log(1+x), and the centroid is in channel units. | Relabel in the original drawing. |
| 34 | `interactive_event_display.jpeg` | Legend overlaps the colour bar. Energy has no unit. Caption says “red squares”, markers are diamonds. Continuous colour scale for three discrete labels. | Retake the screenshot, or crop the legend and correct the caption. |
| 27 | `contributor_hit_task_confusions.png` | Axis says “pure/noise”, caption says “pure-versus-mixed”. Title says “Contributor-model”. | Correct the caption to “mixed versus non-mixed (pure or noise)”. |
| 13 | `shower_geometry_and_separation.png` | Titles crowd the upper axes. The footnote touches the lowest axis label. The 2e curve is hidden behind 3e in the width panels. | Acceptable. Say in the caption that the width curves coincide. |

**Suggested caption for the new Figure 25**

> Event-balanced mean confidence and permutation-aligned accuracy across the ECal depth for the \(100{,}000\)-event \(2e\) (top) and \(3e\) (bottom) test samples. Shaded bands show pointwise \(95\,\%\) intervals, using a normal approximation for well-populated layers and an event bootstrap in the deepest layers.

**Text that goes with it.** `5Results.tex:510–515` still describes the old plot. In the new one, 3e confidence is slightly *below* accuracy in the first layers and above it in the last ones.

**Front matter**

- Remove the visible drafting notes listed in [report 06](06_editorial_review.md).
- `\today` prints the compilation date. Set a fixed date.
- Decide whether the personal email address should appear on a permanent public page.
- Decide whether the examiner should be named. Only the supervisor and co-supervisor are listed.

**Repository**

- The source comments contain private drafting notes and supervisor feedback. They do not print, but they would be public if the source is shared. The outer GitHub repository is public.
- Link the thesis to a tagged release of `ml_ldmx`, as the comment at `4Methodology.tex:104` already plans.

## Part 2. The compiled PDF

**Build.** `thesis_report/compiled_projects/01/Master_Thesis_LDMX.pdf`, 28 December 2026, 23:39 CET, 71 pages, with `output.log` and `output.blg`. I looked at every page. It predates the overnight edits in [09](09_change_log.md).

**Passed**

- No “??”, and no drafting notes in print. Biber reports no warnings. All fonts are embedded.
- The contents page matches the printed page numbers I compared.
- The title, counting paragraph and CLUE paragraphs match the project.

**Needs action**

| PDF page | Printed page | Problem | Action |
|---|---|---|---|
| 1–2 | – | The date falls onto an otherwise empty page | Fixed in source. Confirm in the next build. |
| 13 | 7 | Two citations print as **[0]**, and so does the reference on printed page 54 | Recompile from scratch, or see [10](10_ready_to_paste.md), G1 |
| 13, 14 | 7, 8 | **Overleaf has old versions of Figures 3 and 4.** Text runs over the edges of the boxes | Upload `config/fig/gravnet_convolution.tex` and `config/fig/transformer_encoder.tex` |
| 63–64 | 57–58 | 92 LaTeX errors in the glossary, a large gap, and stray commas before page numbers | [10](10_ready_to_paste.md), G2 |
| 52 | 46 | Broken sentence, “test events . Figure 30, errors occur” | [10](10_ready_to_paste.md), A |
| 18 | 12 | Missing full stop, “readout Their” | [10](10_ready_to_paste.md), A |
| 5 | – | Contents spells out “*electromagnetic calorimeter* (ECal)” in 4.2.3 | [10](10_ready_to_paste.md), A |
| 49, 51 | 43, 45 | Old Figure 25 and unreadable Figure 26 | [10](10_ready_to_paste.md), E and F |

**Cosmetic, optional**

- Printed pages 19–20. Figure 9 appears before Figure 8.
- Printed page 29. The heading of 4.1.4 is squeezed beside Figure 14. Lowering `[30]` to about `[26]` at `5Results.tex:149` should help, but check for overlap.
- Printed page 23. Two narrow lines remain from the wrapped Figure 10.
- Printed page 49. Mostly empty because of `\clearpage` before §4.4.
- Four references, five text lines and one contents line run 2 to 20 pt into the margin.
- The PDF has no title or author metadata. Add `pdftitle` and `pdfauthor` to `\hypersetup` in `config/env.tex`.

## Next build

- [ ] Date on page 1
- [ ] Both Feynman drawings in §2.1, with references to them
- [ ] No [0] anywhere. The drawing caption adds a new citation, so check that one too
- [ ] New Figures 5 and 6 (GravNet and Transformer) with text inside the boxes
- [ ] The wider row label in Table VII
