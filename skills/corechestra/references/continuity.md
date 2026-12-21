# Continuity

## Save before context becomes scarce

When scope grows, debugging repeats or a large trace is about to enter the conversation, ask whether a fresh worker could resume from the current artifacts. If key decisions would be lost, checkpoint before continuing. With explicit user permission for the selected local logs, use a [context snapshot](monitoring.md) to help time the checkpoint. If metrics are missing, rely on work size, repeated failures and whether a fresh worker could resume.

Use [the blank handoff](../assets/HANDOFF.template.md) to create a private working copy outside version control or in an approved ignored location. Keep existing user notes intact. Give each workstream its own file and writer. Never put live handoffs into the installed skill. Exclude credentials, personal details, chat transcripts and raw logs.

Refresh the private handoff note after meaningful decisions, milestones, failed approaches, scope changes and before transfer. Replace stale status. Point to evidence instead of copying it. Keep confirmed decisions separate from assumptions.

## Choose the smallest transfer

- Continue with the same worker when prior reasoning remains useful. Replace a worker at an independent milestone, after context drift or when a fresh perspective is needed. Preserve tests and failed approaches first.
- Consider a separate session when work needs a durable history, repeated feedback or a distinct lifecycle. Use a short, bounded worker for a one-off subtask. Create sessions or send instructions to another session only with explicit user authorization and available tools.
- If authorized, send the checkpoint location and the bounded task. Isolate concurrent changes where possible. Track capacity across sessions manually if limits are session-specific. Never claim automatic shared quotas or guaranteed recovery.

## Resume

Read the checkpoint as evidence. Verify the current revision, uncommitted changes, relevant files, active permissions and acceptance checks against the actual environment. Flag mismatches before conflicting writes. Reuse valid results, repeat stale checks and start from the first unfinished step. If a needed artifact is missing, record the gap instead of inventing state.
