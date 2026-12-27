# 26 December 2026 · 01 · Introduction and Background

**Completed.** Retrospective record based on the [original author brief](../prompts/2026-12-26_background_revision.md), the [editorial report](../../thesis_report/finalization/background_revision_report.md) and the working files. The brief is historical.

## Scope and work saved

The author requested direct revision of Chapters 1 and 2 following examiner feedback. The [earlier proposal](../../thesis_report/finalization/background_review.md) predates the implemented changes. Under `thesis_report/overleaf_project/` the revision changed five files.

- [Introduction](../../thesis_report/overleaf_project/sections/1introduction.tex) now fits one printed page and asks three questions aligned with the actual results.
- [Background](../../thesis_report/overleaf_project/sections/2theory.tex) proceeds through missing momentum, detector response and pile-up to the set-based reconstruction problem. The [decision log](../DECISIONS.md) explains the cuts and scientific distinctions.
- [GravNet diagram](../../thesis_report/overleaf_project/config/fig/gravnet_convolution.tex) and [Transformer diagram](../../thesis_report/overleaf_project/config/fig/transformer_encoder.tex) received spacing, arrow and caption corrections.
- [Bibliography](../../thesis_report/overleaf_project/references.bib) gained `pyg270-gravnet`. The report under `thesis_report/finalization/` is a separate, untracked deliverable.

The chapter changes removed six figures from the compiled thesis and kept the underlying assets. The later chapters, glossary definitions and build settings were left intact. The preceding session reported that initial broad Git status and instruction discovery happened before the pasted exclusions were read. No backup file was opened or modified. Begin future discovery with the exclusions already in force.

## Checks at completion

| Body text | Before | After |
|---|---:|---:|
| Introduction including §1.1 | 547 | 414 |
| §2.1 Dark matter | 1,334 | 252 |
| §2.2 LDMX detector and pile-up | 2,304 | 897 |
| §2.3 Set-based reconstruction | 1,812 | 1,063 |
| Background | 5,450 | 2,212 |
| Both chapters | 5,997 | 2,626 |

Both versions compiled in temporary copies. The PDF went from 81 to 70 pages. The Introduction starts on printed page 1. Background occupies pages 2–9, with Methodology starting on page 9 instead of 19. Figures 1–4, Table I, equations (1)–(5) and the transition were visually checked. The check resolved 64 referenced labels, 31 cited keys across the document and 16 glossary entries in the revised chapters. The edited chapters used 17 distinct citation keys.

Git diff and whitespace checks passed. There were no box warnings in the edited chapters. Ten overfull lines remained elsewhere, down from eleven overall. Existing package, bookmark and duplicate destination warnings remained. MakeGlossaries retried eight front-matter locations and finished with zero rejected entries. The temporary PDF and TeX tree were removed. See [build notes](../BUILD.md).

**Next action.** The revision is complete. A separate citation audit was anticipated. [Open issues](../TASKS.md) also include possible later-chapter corrections and front-matter cleanup. No additional edits were authorised by this session.
