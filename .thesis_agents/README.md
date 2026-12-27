# Temporary workspace for thesis finalisation

Start an agent in the **outer project root**. Copy all of [START_HERE.md](START_HERE.md) into a fresh conversation or send this one line.

> Read `.thesis_agents/START_HERE.md` and follow it.

Append a new task if you have one. For a transfer in the middle of an assignment, “Continue the active task” is enough if the notes are current. A new agent may have no prior conversation. The leading dot can hide this directory in file browsers. Open the paths directly.

On macOS, run `pbcopy < .thesis_agents/START_HERE.md` from the outer root to copy the prompt to the clipboard.

If you are switching while the current agent can still respond, send it this message.

> Pause at the next safe point. Follow the handover procedure in `.thesis_agents/README.md`. Save my current brief, work on disk, decisions, pending checks and the exact next step. Leave the unfinished assignment active for the next agent.

## Reading order

1. [Project context](PROJECT_CONTEXT.md) holds the author's aims, working boundaries, source map and editorial preferences.
2. [Current state](CURRENT_STATE.md) is the short handover. [Tasks](TASKS.md) separates the active assignment from future suggestions. Check [decisions](DECISIONS.md) before revisiting a settled point.
3. Follow the relevant session link for the work in progress. For science, code or numerical claims use [Technical reference](TECHNICAL_REFERENCE.md). For compilation use [Build and validation](BUILD.md). Read the relevant primary files before acting.

The author's latest instructions govern. A prompt in `prompts/` records a past assignment. Its permissions applied to that assignment. Treat the live sources as authoritative for what the thesis currently says. Distinguish that from what the data, implementation and publications actually establish.

## Switching agents

- **At the start**, record the assignment, scope and immediate step in [Current state](CURRENT_STATE.md) and mark the task active. Start one file in `sessions/YYYY-MM-DD_NN_short_topic.md` using the next free number for the day. Link it from the state. Use project-relative paths and include the branch and revision for each repository involved.
- **During work**, checkpoint after meaningful edits and before lengthy validation. Update the session in place. Keep the rolling state short enough to read at a glance. A hard usage cutoff may leave no time for a final message. Say exactly which changes are on disk, which checks are pending and what command or section comes next.
- **When pausing or finishing**, reconcile the task list and state. Mark a mid-task handover as active and identify the outgoing session as paused. Label decisions by source and record their reasons. Save a substantial new brief in `prompts/` when useful, omitting secrets and unrelated personal material. Keep earlier session notes intact. If two agents work concurrently, name the owners and paths, use separate notes and coordinate updates to the shared state.
- **After interruption**, check the actual files against the notes before continuing. Preserve any intervening edits. If notes conflict, use the latest author direction and verified files, then correct the stale entry.

### Session template

```markdown
# YYYY-MM-DD NN — Topic
**Status** Active / paused / blocked / done
**Brief and scope** Author request, allowed outputs and any specific constraints.
**Starting point** Repository revisions, existing changes, relevant files.
**Work saved** Paths, exact progress, decisions and reasons.
**Checks** Commands and results, including failures and checks still pending.
**Next action** First concrete step, file or command, and any decision needed.
```

## Storage and retirement

The handover can be versioned in the outer repository. Only committed and pushed notes reach another machine through GitHub. The manuscript, review reports and separate `ml_ldmx/` checkout have their own state. Check that the required files are present before continuing. Experiment exports may only exist locally.

The outer GitHub repository is public. Review prompts, names, local paths and unpublished findings before publishing. Removing this folder later leaves earlier commits in Git history.

Keep lasting editorial reports in [thesis_report/finalization](../thesis_report/finalization/) when requested. After submission, keep any useful records and rename this directory to `.thesis_agents_archived/`, or remove it when the author is done with it. No build or thesis source depends on it.

## Overnight review handoff

For the December review use [NEXT_AGENT.md](NEXT_AGENT.md) as the standalone prompt. Send “Read `.thesis_agents/NEXT_AGENT.md` and follow it.” To copy the full prompt on macOS, use `pbcopy < .thesis_agents/NEXT_AGENT.md` from the outer root. [OVERNIGHT.md](OVERNIGHT.md) records current progress and ownership.
