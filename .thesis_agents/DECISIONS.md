# Decisions and their basis

Use this record to preserve the reasons for earlier choices. Where a decision changes, add the date, who made it, the reason and which earlier entry it supersedes. Keep open questions in [Tasks](TASKS.md).

## 26 December 2026 · Author directions

- **Narrative.** Prioritise shower separation, comparison of the baseline models, the conditions under which they struggle and the restricted counting task. Treat contributor identification and energy sharing as exploratory. Eliot explicitly rejects an inference of fundamental limits from these scores.
- **Editing.** The examiner wanted a much shorter dark matter background. Eliot set a provisional 250–400 words for §2.1 and left the structure to editorial judgement. He values clarity per page and useful physical intuition.
- **Scope.** The [original brief](prompts/2026-12-26_background_revision.md) limited the revision to Chapters 1 and 2, with minimal consistency work elsewhere. Preserve assets and existing changes. Reserve systematic citation checking for a separate assignment.
- **Agent continuity.** Eliot approved a temporary root-level directory accessible from both the report and code workspace. He asked for a standalone copyable prompt, current state and longer-lived project context. The directory can be retired after the thesis is complete.

## 26 December 2026 · Implemented editorial choices

These choices are documented in the [revision report](../thesis_report/finalization/background_revision_report.md). They have not been individually signed off by the author.

- Keep §2.1 as a 252-word motivation. One invisible dark-bremsstrahlung benchmark and one visible background connect missing momentum to reliable reconstruction. Omit the history, WIMPs, thermal freeze-out, candidate survey and projected reach.
- Frame the Introduction around three research questions. Use the 55/45 example to distinguish dominant-origin assignment from sharing a hit's energy. Keep the TS ablations explicitly conditional on removing a modality at inference.
- Separate the 34-plane schematic from the proposed design and the actual simulation geometry. Keep the cutaway, ECal schematic and the author's two model diagrams. Six figures left the compiled document. No asset was deleted.
- Compare GravNet and attention with a common message-passing formulation and a table. Explain graph search costs and different batch sizes. Omit the hardware-lottery discussion. Distinguish the original methods from PyG and the pre-LN models.
- Add the versioned `pyg270-gravnet` reference for the implementation-specific Gaussian. Record the training-environment check as open.

## 26 December 2026 · Handover implementation

The local ignore rule lives inside `.thesis_agents/`. The root Git configuration and report build require no changes. Rolling state is separate from historical sessions so a new agent can act without rereading every log. The current setup has no automatic sync or checkpoint process. Each agent writes its own updates.

## 26 December 2026 · English popular science summary

- **Author directions.** Retain the invisible billiard ball for momentum and overlapping paint for shower assignment. Explain how others can reuse the software. The [summary brief](prompts/2026-12-26_english_summary.md) superseded the earlier exclusion of summary work only for the three new English files.
- **Editorial recommendation.** V3 lets the reader solve the paint puzzle first. V2 keeps the physics opening and GravNet comparison. No publication choice has been approved. Both omit the weighted and exact contributor scores to keep readings distinct from events. The [review](../thesis_report/popular_science_summary/editorial_review_en.md) records the precise interpretations.

## 27 December 2026 · Handover available to Git

Eliot wants to include the handover in Git. The original directory-local wildcard ignore rule was removed. The root ignore file is unchanged. Review the archived prompts and unpublished findings before pushing to the public repository. Agents still need explicit authorisation for Git writes.
