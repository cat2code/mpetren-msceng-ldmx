# Ready to paste

Fixes I found but did not apply. Paths are relative to `thesis_report/overleaf_project/`. Line numbers are from 29 December, after the overnight edits.

## A. Errors a reader will notice

| Where | Now | Change to |
|---|---|---|
| `5Results.tex:683–686` | Prints “test events . Figure 30, errors occur in both directions but are rare.” | `test events: \(49{,}931\) of \(49{,}934\) true \(2e\) events and \(50{,}052\) of \(50{,}066\) true \(3e\) events. As Figure~\ref{fig:results_count_confusion} shows, errors occur in both directions but are rare.` |
| `4Methodology.tex:166` | “in the same readout Their spatial overlap” | “in the same readout. Their spatial overlap” |
| `4Methodology.tex:880` | “in the Appendix. 7.5.” | `in Appendix~\ref{sec:appendix_diagnostics}.` |
| `5Results.tex:314` | The contents page prints “*electromagnetic calorimeter* (ECal) Hit Assignment Performance” | `\subsubsection{ECal Hit Assignment Performance}` |
| `main.tex:84` | “My sincerest gratitudes goes to … continous” | “My sincerest gratitude goes to … continuous” |
| `5Results.tex:532` | “outside of the ecal” | “outside of the ECal” |

The other language corrections are in [06](06_editorial_review.md).

## B. TRACE is scored with the true electron count (fix 2)

**§4.3.2, `5Results.tex:628`.** Replace the first sentence.

> For a direct comparison with the principal baseline task, events were separated by their true multiplicity \(m\) and truth-noise hits were excluded. TRACE's predicted energy fractions were restricted to the first \(m\) electron slots, and the \(m\) labels were aligned once per event. TRACE does not receive the electron count as input, but this comparison uses it for scoring.

**Table IX, `config/tables/results_contributor_baseline_comparison.tex`.** Change “Slot Model Transformer” to “TRACE” in both rows and in the caption, and add:

> TRACE is scored using the true electron count.

**§4.4.1, `5Results.tex:778`.** Change “After removing truth-noise hits and aligning labels” to:

> After removing truth-noise hits, restricting the slots to the true electron count and aligning labels

**Conclusions, `7Conclusion.tex:25`.** Replace the first sentence.

> When scored using the true electron count, TRACE retained nearly the same aligned dominant-origin performance while supporting a richer reconstruction output with both hit-level and event-level metrics.

## C. Counting caveat in the summary and Conclusions (fix 3)

Add after the 99.983 % sentence in §4.4.1 and in `7Conclusion.tex:25–28`.

> Total calorimeter energy is also highly informative in this setting, since each additional electron contributes a nominal \(8\,\mathrm{GeV}\).

## D. Fraction error (fix 7)

`5Results.tex:617–621`. Replace the first two sentences.

> Post-processing reduces the mean absolute error of the energy fractions from \(0.141\) to \(0.115\). It first excludes contributor sets that contain inactive slots, then selects the highest-scoring remaining set for each hit and normalises the fractions over its members. The improvement therefore reflects both the event-level validity and the predicted contributor set.

In Table VIII, change “validity-masked prediction” to “after post-processing”.

## E. Confidence by layer, now Figure 25 (fix 4)

The current plot says “validation events” and comes from an older run. Upload `previews/figure_25_final_test.pdf` to `config/fig/results/`, change the file name at `5Results.tex:520`, and replace the text at lines 510–515 and the caption.

> The layer profiles in Figure~\ref{fig:results_layer_confidence} show that mean confidence and mean accuracy follow each other closely through most of the ECal. For \(3e\) events, confidence is slightly below accuracy in the first layers and slightly above it in the last ones. The uncertainty grows in the sparsely populated final layers. Agreement between the two layer means does not by itself establish hit-level probability calibration.

> \caption{Event-balanced mean confidence and permutation-aligned accuracy across the ECal depth for the \(100{,}000\)-event \(2e\) (top) and \(3e\) (bottom) test samples. Shaded bands show pointwise \(95\,\%\) intervals, using a normal approximation for well-populated layers and an event bootstrap in the deepest layers.}

## F. Contributor confusion matrix, now Figure 26

Counts overlap and are unreadable in print. Upload `previews/figure_26_contributors.pdf` to `config/fig/results/`, change the file name at `5Results.tex:590`, and use this caption.

> \caption{Row-normalised test-set confusion matrix for the per-hit contributor set predicted by TRACE. Each class denotes the exact subset of electrons contributing simulated deposited energy to a hit. Cells show the percentage of each true class, and the right-hand column gives the number of true hits. Dashes mark empty cells.}

## G. Build settings

I could not test these two. Try them one at a time.

1. **Citation numbered [0].** Delete `defernumbers=true,` at `config/env.tex:88`. It is only needed for split bibliographies, and this thesis has one.
2. **Glossary errors.** The log has 92 LaTeX errors, all in the two glossary tables. They probably come from a conflict between the old `supertabular` layout and newer LaTeX. Change `style=super` to `style=long` at `config/env.tex:98`. This should also remove the large gap on the glossary page.

The acronym list also capitalises every word, giving “Light Dark Matter EXperiment” and “For A Set Of Values”. Deleting `config/glossary.tex:19` stops that.
