# Context snapshots

Use a snapshot when the result changes the next assignment, especially before a large input, repeated debugging, major milestone or handoff. Skip routine work. Avoid polling. The script never creates a worker, edits a checkpoint, or changes a session.

## Read only the needed scope

Run from this skill's directory, or resolve the script relative to SKILL.md. Python 3.10+ with the standard sqlite3 module is sufficient.

```sh
python -B scripts/context_monitor.py
python -B scripts/context_monitor.py --tree
python -B scripts/context_monitor.py --agent /root/example
```

- Default scope is the calling thread via CODEX_THREAD_ID. A manager uses its own subtree. Only supply `--thread ID` for a known, authorized thread if necessary. Never guess the active thread by recency.
- `--tree` includes completed descendants. Node numbers are anonymous positions within this snapshot. Do not treat them as durable IDs. Use `--agent` with an exact path from the active roster to confirm one worker before deciding.
- Read `used` as the last reported call's total, including input and output. Divide by that call's `limit`. This is a raw estimate, distinct from cumulative token usage, billing or a UI with a baseline adjustment. During an active turn, later work can be missing. Check `sample_utc` and current task status.
- Exit 0 means every selected node has a sample. Exit 1 means at least one reading is unknown. Exit 2 indicates a lookup or invocation problem. Do not infer spare capacity from unknown, stale or interrupted records. Use [qualitative continuity checks](continuity.md) when in doubt.

## Decide at a safe boundary

| Raw estimate | Lead or manager | Worker |
| --- | --- | --- |
| Below 50% | Continue | Continue |
| 50% to under 70% | Prepare a checkpoint if work may continue | Continue |
| 70% to under 80% | Refresh the checkpoint | Compare reuse with a fresh start |
| 80% to under 90% | Split off a new large unit | Prefer rotation after the current step |
| 90% or higher | Preserve state before further work | Handoff before new work |

These are defaults, not measured exhaustion points. Judge the coming load, context quality and transfer cost. A parent with children uses the lead policy. A manager without children should apply the lead column manually. Completed tasks need no action unless being reused. Never restart a completed worker just because its action is `continue`.

Before rotation, save a minimal private checkpoint, verify it, and transfer ownership once. Give the replacement one bounded next step. Confirm it understands the pending decision and reproduces a known check. If the task is read-only, give an inline summary. Follow all session and delegation permissions.

## Local data boundary

The current adapter expects a trusted local Codex home with `state_5.sqlite`, thread edges and session JSONL logs. This layout may change. It opens the database in read-only mode and scans up to the last 4 MiB per selected log. Log files can contain conversation text. Only event metadata and validated counts are used for output. No prompts, names, absolute paths, raw IDs or raw log lines are returned. Keep snapshots local.

An incomplete record, a new turn or a compaction without fresh usage, invalid counts and inaccessible logs can prevent measurement. Some contexts are too large for the bounded scan. The tree is capped at 128 nodes per query. A missing capability must never trigger a search through unrelated sessions.
