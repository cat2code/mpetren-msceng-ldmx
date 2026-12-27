# Overnight thesis review · 27 December 2026

**In progress.** The active manuscript, working code and both English alternatives are frozen for this review. All proposed changes stay in this directory.

## Checks under way

- Establish whether the two published 3e energy-weighted scores can be compared.
- Trace detector assumptions, labels, masks and event statistics to their sources.
- Check every active citation and prepare the examiner, editorial and production reviews.

The English drafts await Eliot's choice. Review findings do not constitute edits or approval.

## First verified findings

- [Table VII](08_results_reconciliation.md) independently optimises energy matching. This accounts for 83.274% versus 83.18% on the same events. Keep the main result and label the exception.
- Figure 25 matches an earlier validation plot byte for byte. It does not show the final 100,000-event test samples.
- The fresh temporary build produced 70 pages. Detailed source, figure and publication checks continue.

- Native TRACE count verified at 17 errors in 100,000. A [diagnostic midpoint check](08_results_reconciliation.md) missed only 14 on a truth-filtered sample. The fixed beam energy makes the restricted count particularly informative about total deposited energy. The two tasks of counting and separating need distinct interpretations.
- A separately trained ECal-only TRACE run already exists. Its validation-selected epoch differs from the saved final predictions. A follow-up should compare the selected checkpoints.
