# Examiner's review

Read as a critical examiner on 27 December 2026. Paths are relative to `thesis_report/overleaf_project/`. Detailed evidence sits in reports [01](01_scientific_integrity.md)–[04](04_citation_audit.md) and [08](08_results_reconciliation.md). This report tests whether the central claims survive a direct challenge.

**Verdict.** The core result is sound. Two set-based models assign hits to electrons in simulated 2e and 3e events, with a small and well-measured advantage for the Transformer checkpoint. The weak points are in how four results are *described*. None needs new training.

## Central claims under challenge

| Claim | Challenge | Holds? | What to do |
|---|---|---|---|
| Transformer reaches 84.20% and 74.84% pooled hit accuracy | Compared with what? | Numbers yes. Context missing. | See question 1. |
| Transformer slightly better than GravNet | One seed each, different batch sizes | Yes, as worded for fixed checkpoints | Keep. Remove “somewhat of a expected result” (`5Results.tex:769`), which is unsupported. |
| Higher energy-weighted accuracy | Is this the share of energy recovered? | Only as “energy in correctly labelled hits” | Say that a correctly labelled 55/45 hit gets full credit. |
| TRACE keeps nearly the same accuracy while also counting | Was the count really unknown? | Unknown to the network. **Used in scoring.** | Disclose in the abstract, Results and Conclusions. |
| 99.983% counting accuracy | Does this show the showers were resolved? | No | State that total energy differs by 8 GeV between the classes. |
| Fraction error falls from 0.141 to 0.115 because of slot validity | Is that the only change? | No | Attribute it to the whole post-processing step. |
| TPad removal shows a “task-dependent role” | Different models, samples and endpoints | Not established | “The observed reduction was larger for counting in the development model.” |
| Mixed deposits are “the main reconstruction challenge” | Most wrong sets are on single-contributor hits (86.9%) | Per hit yes, in total no | “Mixed hits were harder per hit.” |

## Questions to be ready for

1. **What would a simple method achieve?** The thesis compares two neural networks with each other. No rule-based or geometric reference was found in the text, the scripts or the saved outputs. The only stated floor is the 50% and 33% guaranteed by label alignment. This is the largest gap in the argument, and the text also contrasts ML with “rule-based” models without testing one. *Without new work*, state the absence as a limitation. *With a small amount of work*, a nearest-centroid assignment on the same test events would give a reference. A version using truth centroids must be labelled as truth-assisted. Suggested limitation.

   > No rule-based assignment method was evaluated on these samples. The results compare two learned models and do not measure the gain over conventional clustering.

2. **Why not count electrons from the total energy?** A 20 GeV threshold made 14 errors in 100,000 against 17 for TRACE. That check was made afterwards on truth-filtered energies, so it is a warning about interpretation and not a competing result.
3. **Would this work with a signal event?** The energy cue for counting weakens when energy is missing, which is the case LDMX cares about. The thesis already limits its scope to inclusive events. Add this specific consequence.
4. **Does label order matter physically?** The thesis answers this well. Keep `4Methodology.tex:730–752`.
5. **How do you know test events are independent of training events?** Splits are disjoint within every run. TRACE's 3e test events overlap the *baselines'* training sample, which matters only for cross-model comparison. The guarantee that no simulated electron was reused rests on the job configuration. A production manifest has not been checked.
6. **Is the 3e task harder because of overlap or because there are three classes?** Both change together. In matched separation bins the 2e and 3e means are similar at strong overlap (67.21% and 67.22%) and differ at moderate overlap (83.45% and 80.50%). Keep “consistent with”.
7. **What is new?** Lead with the comparison, the difficulty analysis, the count-free model, the `ldmx-sw` origin fix and the reusable framework. The fix is confirmed to be in v4.7.3 and is easy to miss in the text.

## Do the conclusions answer the research questions?

| Question in §1.1 | Answered? | Gap |
|---|---|---|
| 1. Accuracy, size and training time | Yes | The conclusions never mention size or training time. One sentence would close the loop. |
| 2. Separation, depth, multiplicity and confidence | Partly | The conclusions omit depth and confidence. Add that accuracy falls with depth and that confidence ranks difficult cases without being shown to be calibrated. |
| 3. Counting while separating | Yes | Needs the scoring disclosure and the energy caveat. |

The first paragraph of the conclusions also lists trigger-pad information as a main question. The revised Introduction treats it as a separate sensitivity study. Align the two.

## Reuse of the two design-report figures

Figures 1 and 2 reproduce Figures 3.2 and 3.60 of the LDMX design report.

- The [arXiv record](https://arxiv.org/abs/2508.11833) carries the [non-exclusive distribution licence](http://arxiv.org/licenses/nonexclusive-distrib/1.0/). It lets arXiv distribute the paper and gives third parties no reuse rights.
- [Lund University's guidance](https://www.staff.lu.se/support-and-tools/legal-division/patents-copyright-publication-and-reproduction/faq-copyright) says published works of art and photographs may be reproduced in scholarly presentations such as theses, in connection with the text and with the creator named. Images on a cover, or copies sold to the public, need permission. It does not mention technical drawings specifically.
- Both captions name the source and figure number, and both figures illustrate the text directly.

**Assessment.** Reproduction looks consistent with the university's guidance. This is not legal advice. The simplest safeguard is a short email to the supervisor, who works within LDMX, asking the collaboration to confirm. If confirmed, add “Reproduced with permission of the LDMX Collaboration”. Do not add that phrase before then.

All other figures appear to be the author's own. The Transformer diagram credits NNTikZ, which is MIT-licensed.

## Generative AI statement

`8Appendix.tex:288` names ChatGPT 5.6 Sol and Codex. The later editing and this review used other agents, including Claude. Only Eliot can state what was used and how it was reviewed. Suggested form, to be corrected as needed.

> Generative AI tools, including ChatGPT, Codex and Claude, were used for language editing, LaTeX, software development, literature and consistency checks, and discussion of technical concepts.

The sentence “All generated content has been reviewed” must be true on the day of publication. The Chapter 1–2 revision is still unreviewed by the author.
