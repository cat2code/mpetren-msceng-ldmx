# Production and publication check

**Part 1 records the original source review. Part 2 awaits the compiled PDF from Overleaf.** The [morning brief](00_MORNING_BRIEF.md) tracks which findings have since been addressed, including removal of the flagged drafting notes. Figure and table numbers are computed from source order and need confirming in the PDF.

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

## Part 2. To do with the PDF

Use Eliot’s compiled PDF and, if available, the LaTeX log (`main.log` or `output.log`) and Biber log (`main.blg` or `output.blg`). Record the build and compare it with the current source before marking each rendered check complete.

Before compiling, check that Overleaf holds the current files. The revised version should have about 70 pages, against 81 before the revision.

- [ ] Page count and table of contents
- [ ] No “??” or missing citations, no visible drafting notes
- [ ] Figure and table numbers against the text
- [ ] Wrapped Figures 10 and 14, which are most likely to collide with text
- [ ] Full-height Figures 13, 17 and 20, and the landscape Figure 31
- [ ] Bibliography fields, especially the entries changed after report 04
- [ ] Glossary entries and page transitions
- [ ] Overfull lines, ten outside Chapters 1–2 at the last build
- [ ] Fonts embedded. `config/env.tex:72` sets no PDF title or author, so add `pdftitle` and `pdfauthor`
