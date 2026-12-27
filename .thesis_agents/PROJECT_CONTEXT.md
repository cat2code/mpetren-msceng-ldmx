# Project memory · LDMX master's thesis

This is the durable part of the handover. It draws on Eliot's instructions, the [original brief](prompts/2026-12-26_background_revision.md), the active manuscript, the previous [revision report](../thesis_report/finalization/background_revision_report.md) and the local code. No separate saved project memory was available at setup. Do not assume access to earlier conversations. Update this file when lasting facts or preferences change. Put temporary progress in [Current state](CURRENT_STATE.md).

## Author and purpose

Eliot Montesino Petrén is finalising an Engineering Physics master's thesis at Lund University, LTH. The current title page reads *Learning to Separate: Set-Based Neural Reconstruction of Overlapping Electron Showers in LDMX*. Confirm the title before publication. The examiner has approved both the written report and the oral presentation. The examiner's specific feedback concerned the disproportionate length of the dark matter background. The subsequent revision addressed it.

The remaining work centres on getting the report ready for publication. The research question starts when several electrons produce overlapping showers and a cell reports one energy. A 55/45 split and a 100/0 split have the same dominant electron. They pose very different problems for estimating individual energies.

### What Eliot wants the reader to take away

1. Given the count, compare GravNet and a Transformer on assignment of simulated ECal hits to the dominant electron. Compare model size and training time with the experimental conditions made clear.
2. Explain how separation, depth and multiplicity relate to accuracy and whether model confidence identifies difficult cases.
3. With the count withheld, ask whether one model can distinguish **two from three** incident electrons while separating showers. TRACE stands for Transformer for Reconstruction and Attribution of Calorimeter Energy.
4. The trigger-pad studies and reusable `ml_ldmx` framework are additional contributions. Exact contributor sets and energy fractions are exploratory TRACE outputs. Their moderate performance shows what remains difficult for these models and inputs. A fundamental reconstruction limit has not been measured.

The work concerns offline reconstruction on simulated inclusive events without a dark-sector signal. Keep the physics motivation proportional to that scope. See the [technical reference](TECHNICAL_REFERENCE.md) for what was simulated, how metrics work, headline results and code paths.

## Editorial preferences

- For the thesis manuscript, write for a final-year MSc Engineering Physics reader with strong physics, mathematics and programming and some ML. Explain specialist detector concepts, GravNet and attention where the argument first needs them.
- Eliot's guiding principle is **less is more**. Preserve physical intuition, mathematical precision, important assumptions, the author's contributions and a natural academic voice. Follow the manuscript's British English. Avoid generic academic filler, excessive formality and repeated previews.
- Reorder, combine or replace passages when the brief allows. Let examples, equations, captions and tables do real explanatory work. Add explanation where it helps. There is no uniform word reduction target.
- Keep claims tied to the evidence. Distinguish the published method, the software implementation and the configuration actually trained. Prefer original publications and versioned technical sources. Preserve BibTeX keys where appropriate. Keep citations beside the claims they support. Flag unresolved points rather than inventing details.
- Work autonomously on the actual brief. Validate changes, review the diff and give Eliot a short summary of outcomes, remaining uncertainties and decisions that need him.

For the [popular science summary](prompts/2026-12-26_english_summary.md), write for a curious adult with no specialist background. Use natural British English and a personal voice. Follow the [LTH instructions](../thesis_report/popular_science_summary/popular_science_summary_instructions.md). The separate English brief authorised three new files only. Preserve the originals and leave Swedish editing for a future request.

## Working boundaries

Eliot set these boundaries for the revision. Preserve them across handovers unless he explicitly changes the relevant scope. The previous editing brief is complete.

- The only active thesis project is [thesis_report/overleaf_project](../thesis_report/overleaf_project/). **Never interact with `thesis_report/overleaf_project_backup_26_dec/`**, including searches, file discovery and Git scans. Leave every historical Overleaf project alone. Use explicit allowed paths. Avoid broad repository or `thesis_report/` scans and unscoped Git status or diff.
- Read [the design report](../thesis_report/design_report_ldmx.pdf) and [supporting sources](../thesis_report/reports_and_potential_sources/) as reference material. Use the maintained [ml_ldmx](../ml_ldmx/) implementation for code checks. Keep code, data, model configurations, the presentation and popular science summaries untouched under the existing scope.
- Respect all author and prior agent edits. Do not stage, commit, push, restore or discard changes. Keep underlying image assets even if a figure leaves the compiled document. Restrict changes to the requested files and record any necessary adjustments elsewhere.
- The previous brief allowed direct revisions to Chapters 1 and 2, minimal mechanical consistency adjustments and the requested editorial report. Later-chapter findings were flagged for Eliot. A follow-up brief sets the scope for new work.

## Source map

Follow the uncommented inputs in [main.tex](../thesis_report/overleaf_project/main.tex). Section numbers and file prefixes diverge. These paths are relative to `thesis_report/overleaf_project/`.

| Printed part | Current source |
|---|---|
| Front matter | `main.tex` and `sections/00abstract.tex` |
| 1 Introduction, 2 Background | `sections/1introduction.tex`, `sections/2theory.tex` |
| 3 Methodology | `sections/4Methodology.tex` |
| 4 Results and Discussion | `sections/5Results.tex` |
| 5 Conclusions and Outlook | `sections/7Conclusion.tex` |
| 6 References, then glossary | `references.bib`, `config/env.tex` and `config/glossary.tex` |
| 7 Appendix | `sections/8Appendix.tex` |
| Figures and tables | `config/fig/` includes TikZ sources and assets. `config/tables/` contains the reported result tables. |

Discussion is integrated into Results. Commented inputs such as `6Discussion.tex`, alternative drafts and author comments do not establish the printed text. The [earlier review](../thesis_report/finalization/background_review.md) proposed changes. The [revision report](../thesis_report/finalization/background_revision_report.md) records what was implemented. For the code, use `ml_ldmx/` even if the outer README points to an earlier directory.
