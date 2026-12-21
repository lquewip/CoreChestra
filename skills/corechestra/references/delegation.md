# Delegation

## Decide whether to split

Give a worker a question or deliverable that can be checked independently. Keep short tasks, tightly coupled edits and serial decisions with the lead. Count briefing, tool startup, duplicated context, merge time and verification against time saved. Independent evidence can justify a second pass even when it adds time.

For example, one worker can inventory callers while another checks compatibility requirements. If both must edit the same interface, let one own the edit and ask the other for findings.

## Assign ownership

- Start with the lead alone. Add workers as needed. Consider a single resource manager only when repeated assignment, replacement or dependency coordination would distract the lead. Retire that role when coordination subsides.
- The lead owns final decisions. A manager allocates available capacity. A feature lead owns technical decisions within a bounded area. One person or agent issues instructions to each worker.
- Only the lead or an explicitly designated manager or feature lead may delegate within an assigned budget. Count managers and descendants against the same allowance. Prefer up to three levels including the lead. Reserve a fourth for large work if supported. Never add another manager recursively.
- Treat a shared document, database, checkout or live application as one mutable resource whenever changes can invalidate each other. Serialize conflicting writes or isolate them and test the integrated result. Separate files alone do not ensure isolation.

## Brief and collect

Send the goal, permitted inputs and writes, constraints, acceptance test, and a short return format. Limit history to relevant evidence. Ask for changed paths, test results, unresolved questions and next dependencies. Prefer completion notifications over polling.

When model selection is available and authorized, match current capabilities to the task. Use lightweight models for bounded extraction, general models for routine implementation and stronger reasoning for complex judgment. Respect local limits. Do not infer pricing from model names. On repeated failure, preserve evidence and change the approach or skill level before retrying. Stop when additional authority is required or no safe path remains.

With explicit user permission for that worker’s local logs, the lead or designated manager can [inspect the worker’s latest context estimate](monitoring.md). Checkpoint first if a transfer is warranted. Do not rotate an active writer mid-change.
