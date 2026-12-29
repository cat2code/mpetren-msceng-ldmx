# What was cut from Chapters 1 and 2

Compared with the version before the shortening (`4b440919`). The text went from about 6,000 to 2,600 words. **I recommend keeping the short version.** It is clearer and answers the examiner's request for less dark matter background. No later reference points to a removed section, figure or equation.

## Worth putting back

| Cut | Why it matters | Suggested text |
|---|---|---|
| Credit to PyTorch Geometric | **The paper is no longer cited anywhere**, although your GravNet model is built on it | In `2theory.tex`, after “The PyTorch Geometric implementation”, add `\cite{fey2019-pytorch-geometric}`. The entry is still in `references.bib`. |
| Why use machine learning at all | A reader may ask, especially as no rule-based method was compared | “Simulation supplies detector responses paired with the true origin of each hit, which makes the task suited to supervised learning. A learned model can combine many correlated measurements without specifying each decision rule by hand, but it depends on the simulation and the training data.” |
| `ml_ldmx` as an aim of its own | Now one sentence at the end of the Introduction, although the Conclusions call it a contribution | “A further aim was to build a reusable framework, \texttt{ml\_ldmx}, that takes LDMX simulation data through target construction, training and evaluation.” |
| Where LDMX is and who builds it | Helps readers outside the field | “The experiment is planned at SLAC in California by an international collaboration that includes Lund University.” Check the wording with your supervisor. |

## Your choice

- **Missing-momentum schematic** (`beam_electron_schematic.jpg`). Intuitive for non-specialists, but your restored drawing now covers part of its role. It is from the 2018 design report, so it needs the same reuse check as the other two.
- **Knut Lundmark's 1930 work.** A nice Lund connection. One sentence would be enough.

## Fine to leave out

History of dark matter, freeze-out and WIMPs, the mass-range and exclusion plots, exposure targets, the solid-model view, CNN comparison, FlashAttention and the hardware lottery. None is used in the analysis.
