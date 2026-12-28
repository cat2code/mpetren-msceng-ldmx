# Editorial review

Chapters 1 and 2 were revised on 26 December and read well. This report covers the rest. Paths are relative to `thesis_report/overleaf_project/`. Line numbers are from 27 December. Corrections with a scientific reason are in reports 01–03 and are not repeated.

## Must fix. Visible drafting remains

| Where | Problem | Fix |
|---|---|---|
| `sections/4Methodology.tex:700` | Prints in bold “The following math was quickly simplified and rewritten, in line with LK feedback” | Delete the line. |
| `main.tex:92–109` | Prints a stray full stop, “OTHER TITLE SUGGESTIONS:” and seven titles | Delete. |
| `sections/4Methodology.tex:14`, 37, 41, 147, `5Results.tex:467, 575`, `8Appendix.tex:47` | `''word''` prints two closing quotation marks | Use ``` ``word'' ```. |
| `sections/5Results.tex:684–686` | A commented line leaves “test events” followed by a line starting “. Figure 30” | Restore the counts as below. |

> The derived count is correct for \(99.983\,\%\) of the \(100{,}000\) test events: \(49{,}931\) of \(49{,}934\) true \(2e\) events and \(50{,}052\) of \(50{,}066\) true \(3e\) events (Figure~\ref{fig:results_count_confusion}).

## Language errors

| Where | Now | Change to |
|---|---|---|
| `main.tex:84` | sincerest gratitudes goes to … their continous guidance | sincere gratitude goes to … continuous guidance |
| `main.tex:90` | performing random walk on my keyboard; Expanding | performing random walks on my keyboard, expanding |
| `4Methodology.tex:67` | is the coordinates in 3D space | are its coordinates |
| `4Methodology.tex:255` | The networks still produces | The networks still produce |
| `4Methodology.tex:317` | This lead to | This led to |
| `4Methodology.tex:525` | did not either include | did not include |
| `5Results.tex:244` | an universal | a universal |
| `5Results.tex:337` | The confusion also show … matrices implies | The matrices also show … imply |
| `5Results.tex:342` | their lower accuracies does not have | their lower accuracy does not carry |
| `5Results.tex:416` | guaranties | guarantees |
| `5Results.tex:440` | a factor that factors prediction difficulty | a factor in prediction difficulty |
| `5Results.tex:688` | recognzied | recognised |
| `5Results.tex:704` | there are som spurious | there are some spurious |
| `5Results.tex:766` | resolve a Transformer a small advantage | resolve a small Transformer advantage |
| `5Results.tex:769` | a expected result | delete the clause |
| `5Results.tex:772` | analzying | analysing |
| `8Appendix.tex:19` | has a implemented wrap-around logic | wraps to the start |

British spelling is used in most places. Change “summarized”, “standardized”, “optimizer” and “normalized” in running text. Leave software names alone.

## Paragraphs worth rewriting

**Confidence introduction, `5Results.tex:464–467`.** The longest and weakest passage. It reverses logits and probabilities and repeats itself. Replace the whole paragraph.

> Softmax converts the model's logits into class scores that sum to one. We take the largest score as the confidence of a hit and average it over the event. Normalised entropy uses the full distribution over the electron labels. Events with higher mean confidence were reconstructed more accurately (Figure~\ref{fig:results_confidence}), and events with higher entropy less accurately (Figure~\ref{fig:results_entropy}). Both quantities can therefore rank events by difficulty. They come from the model itself, and this agreement does not show that the scores are calibrated probabilities.

**Transverse maps, `5Results.tex:28–32`.** Use the replacement in report 01, P6. It removes the reference to Lenz's law.

**Confusion matrices, `5Results.tex:337`.** Use the replacement in report 01, P10.

**Slot description, `5Results.tex:575–577`.**

> For each event TRACE predicts three slot-validity scores, and for each hit a contributor set and four energy fractions. The electron count follows from the valid slots and the dominant origin from the largest fraction.

**Truth handling, `4Methodology.tex:262–282`.** Two consecutive paragraphs say the same thing, and a source comment notes that they need harmonising. Keep the second and delete the first after moving its sentence on the noise flag.

**Summary of findings, `5Results.tex:744–789`.** It repeats most headline numbers from the preceding sections. Cut it to one paragraph per research question. Remove the sentence about “the boundary of how much ambiguity one can remove”, which conflicts with the author's own position on fundamental limits.

**Chapter openings, `4Methodology.tex:9–14`.** Delete “In simpler terms it could be said that this chapter will answer the question…”.

## Consistency

- **One name for TRACE.** The text also uses “slot model”, “Slot Model Transformer” (Table IX), “contributor-set slot model”, “multi-task slot model”, “contributor-set model” and “experimental model”. Use TRACE throughout, tables included.
- **One term for the metric.** “Permutation-invariant”, “permutation-aligned” and “aligned” alternate. “Permutation-aligned” is the most precise.
- **Abstract.** State that the baselines know the electron count. The first mention of accuracy currently leaves this out.

## Suggested abstract

About 25 words longer than the present one, with the corrections built in. Numbers are unchanged.

> The \gls{ldmx} searches for sub-GeV dark matter through missing momentum. Several electrons in one readout window can produce overlapping calorimeter showers and obscure which electron caused each hit. This thesis evaluates a Transformer and GravNet, which treat each event as an unordered set of detector objects, on simulated events with two or three electrons.
>
> With the electron count given, the Transformer assigned \(84.20\,\%\) of hits to the correct dominant electron in two-electron events and \(74.84\,\%\) in three-electron events, after aligning the arbitrary electron labels. The correctly assigned hits carried \(89.76\,\%\) and \(83.18\,\%\) of the reconstructed energy. GravNet was at most about one percentage point lower. Accuracy fell as showers moved closer together and with depth in the calorimeter.
>
> \gls{trace}, a multi-task model inspired by \gls{mlpf}, infers the count itself. It distinguished two from three electrons in \(99.983\,\%\) of events, a task in which the total energy is also informative. When scored with the true count, its hit assignment was close to that of the baselines. It identified the exact set of contributing electrons for \(72.41\,\%\) of hits, and shared hits were the hardest.
>
> Removing trigger-pad inputs at inference reduced performance slightly, but this test cannot separate the value of the information from the effect of changing the input. The results support set-based learning for offline hit assignment in simulated pile-up. The reusable \texttt{ml\_ldmx} framework supports further studies.
