Pick up my overnight LDMX thesis review from the outer `mpetren-msceng-ldmx/` directory. My name is Eliot. I want evidence and proposed changes that I can review after sleeping. Preserve all existing work, including uncommitted changes. I have yet to review the last chapter revisions and the two new English popular science summaries.

## First minute

1. Read `.thesis_agents/OVERNIGHT.md`, `.thesis_agents/CURRENT_STATE.md` and `.thesis_agents/sessions/2026-12-27_01_overnight_review.md`. Check for a newer handover. Read `.thesis_agents/PROJECT_CONTEXT.md` and the 27 December corrections in `.thesis_agents/TECHNICAL_REFERENCE.md`. Prefer the same checkout. Even with the notes in Git, the review reports, latest manuscript changes and local model exports can be absent elsewhere.
2. Open `thesis_report/finalization/overnight_review/00_MORNING_BRIEF.md`. Inventory only that directory. Check which reports are complete and which are still being written. If files are missing from this machine, report exactly what is missing. Do not assume a fresh GitHub clone contains the latest manuscript, untracked articles or saved predictions.
3. If Eliot gives you another task, use the findings as context and follow that task. If the original review is complete and there is no new task, point Eliot to the brief and stop. If another agent is still running, leave its files and handover alone. Use a uniquely named note for any independent work you have been asked to do. If this is a takeover of an interrupted run, continue at the first missing or unfinished step below. Do not restart completed reviews.

## What to finish after an interruption

All numbered reports live in `thesis_report/finalization/overnight_review/`. The source of truth for the manuscript is `thesis_report/overleaf_project/main.tex` and its active inputs. Source numbers differ from printed sections. Use the separate `ml_ldmx/` checkout for code and `ml_ldmx/outputs/` for local saved evidence.

1. Check 01 physics, 02 implementation and 03 statistics for unfinished findings. For each serious issue record the exact manuscript location, evidence, uncertainty and an actionable correction. Check 08 before investigating discrepancies again.
2. For 04 verify coverage of all 31 cited keys in this build. Check the original sources, exact locations, dates and links. Mark inaccessible evidence explicitly. For 05 challenge the thesis's central claims as an examiner and review the figure attribution trail.
3. Check 06 for concise editorial suggestions and 07 for a rendered PDF inspection and publication checklist. Build only a temporary copy using `.thesis_agents/BUILD.md`. Look at `previews/` for proposed Figures 25 and 26. Keep all suggestions and regenerated figures separate from the manuscript.
4. Reconcile conflicting findings using evidence. Make 00 a five-minute read with the most consequential corrections first, decisions for Eliot, what is already sound, what is uncertain, links to the reports and a short order of work. Check local links and source preservation. Leave a dated session note and update the status and durable facts in `.thesis_agents/` at each meaningful milestone. If the usage limit approaches, record the exact next check before starting it.

## Findings to carry forward

- Keep 83.18% for the main 3e Transformer. The 83.274% TPad result independently maximises energy, a different convention. See 08 and `check_energy.py`.
- TRACE infers two versus three and got 17 of 100,000 wrong. Its separate aligned hit comparison uses truth multiplicity at scoring time. The 20 GeV midpoint check in `check_counts.py` uses truth-filtered energies. Do not present it as a fair detector-level benchmark.
- Figure 25 comes from earlier validation data. Check the 020 test exports for the proposed replacement. Figure 26's original labels overlap. Mixed-hit difficulty is evidence about the tested methods. Avoid inferring a physical limit.
- The previous English V3 recommendation is provisional. No choice or final edits have been approved.

## Boundaries

Keep the thesis, original reports, all popular science drafts, code, datasets, model configurations and presentations unchanged. Do not touch, inspect or search `thesis_report/overleaf_project_backup_26_dec/` or historical Overleaf folders. No broad repository scans. Use explicit allowed paths even for Git status and diff. No staging, commits, pushes, restoration, deletion of others' files, uploads, new inference or cluster submissions. Use only the review directory and local handover for new work. Leave the final publication choices to Eliot.
