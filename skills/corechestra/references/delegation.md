# Delegation

## Decide whether to split

Give a worker a question or deliverable that can be checked independently. Keep short tasks, tightly coupled edits and serial decisions with the lead. Count briefing, tool startup, duplicated context, merge time and verification against time saved. Independent evidence can justify a second pass even when it adds time.

For example, one worker can inventory callers while another checks compatibility requirements. If both must edit the same interface, let one own the edit and ask the other for findings.

## Normal speed and usage savings

Only the lead manages this choice. Show, change or reset it on request, even on a small turn. Report the effective value and scope. Resolve task override → session choice → user-level `AGENTS.md` line `CoreChestra savings = on` or `CoreChestra savings = off`. New explicit choices take effect immediately. Saving or resetting clears older temporary overrides. A task override expires after the task. A project or worker cannot opt the user in. Honor stricter rules.

- **Unset** — at explicit setup or the first promising Normal batch, ask at most once per session, before committing to a worker, in the user's language. “May I use one cheaper worker when total usage is likely to fall? Delegation adds overhead. Save on or off in your global AGENTS.md, try once, or decide later?” If deferred or unanswered, continue without savings-only delegation. Skip small tasks.
- **Save** only an explicitly persistent choice. Edit just that preference in user-level instructions, preserving other text. Reset removes it. Verify and state the effective scope. If saving fails, apply the requested choice in this session only and disclose that the file did not change. Never store it in the project, skill or `config.toml`.
- **Off** disables only the savings motive. Required review and other valid reasons still apply. This choice grants no extra data access, spend, session or speed permissions.

For **on** or a one-task opt-in, compare only remaining work. No extra estimator, price lookup or log scan.

1. Use the best direct alternative, including existing context, cache and simple scripts. Keep short, risky, tightly coupled or judgment-heavy tasks with the lead.
2. Consider one capable lower-cost worker for a substantial bounded batch with a short brief and easily checked results. Require reliable relative costs or host efficiency guidance. Never infer savings from names, reasoning level or context percentage alone.
3. Compare both paths using the same usage units and model rates when known. Count startup, copied context, worker input, tools, reasoning and output, plus lead briefing, merge, verification and likely rework. Keep the same quality bar. If a plausible correction erases the advantage or the comparison is uncertain, stay direct.
4. On a clear win, explicitly select the authorized model for one scoped worker and pass only needed context without inheriting the entire conversation. A sequential handoff is fine. Ask for evidence and exceptions. Spot-check results and stop on quality drift. If model assignment is unavailable, stay direct. Never claim measured savings without comparative data.

For example, delegate classifying many independent notes against a fixed rubric. Request counts, sample references and exceptions. Count files locally. Keep decisions requiring a full reread with the lead.

## Assign ownership

- Start with the lead alone. Add workers as needed. Consider a single resource manager only when repeated assignment, replacement or dependency coordination would distract the lead. Retire that role when coordination subsides.
- The lead owns final decisions. A manager allocates available capacity. A feature lead owns technical decisions within a bounded area. One person or agent issues instructions to each worker.
- Only the lead or an explicitly designated manager or feature lead may delegate within an assigned budget. Count managers and descendants against the same allowance. Prefer up to three levels including the lead. Reserve a fourth for large work if supported. Never add another manager recursively.
- Treat a shared document, database, checkout or live application as one mutable resource whenever changes can invalidate each other. Serialize conflicting writes or isolate them and test the integrated result. Separate files alone do not ensure isolation.

## Choose a model for each assignment

Once delegation is justified, check the host's current model descriptions and supported reasoning levels for the intended worker or separate chat. Reuse the list for the batch. Respect explicit user choices and required review levels. When authorized, explicitly select a suitable model and effort. Avoid inheriting the lead's settings by default. Never pin names, predict future IDs or rank models by version.

- For simple, low-risk extraction or classification with easy checks, prefer an efficient lightweight option. For visual or tool work, require the relevant capabilities.
- For scoped research, routine coding and tests with clear acceptance criteria, prefer a fast general model with the needed tools.
- For conflicting evidence, ambiguous requirements, high-impact decisions or difficult debugging, use stronger reasoning from the start. Follow [verification requirements](verification.md) for independent review.

Choose the most efficient option that can reliably meet the quality bar. If capability evidence is missing, keep a known capable option. If selection is unavailable, respect host defaults only when they meet the requirements. Never claim a specific assignment without confirmation. If a quality check fails, preserve evidence and reassess the approach or escalate before retrying. Keep savings-only delegation subject to the separate savings test above.

## Brief and collect

Send the goal, permitted inputs and writes, constraints, acceptance test, and a short return format. Limit history to relevant evidence. Ask for changed paths, test results, unresolved questions and next dependencies. Prefer completion notifications over polling.

For reviewers, include the assigned level in both the allocation and the [review brief](verification.md#pass-the-review-level). When another chat handles dispatch, return a ready-to-send brief. The authorized sender checks the actual outgoing message against the assignment, including on reassignment. A title, model setting or planning rationale alone cannot carry the level.

Stop when additional authority is required or no safe path remains.

With explicit user permission for that worker’s local logs, the lead or designated manager can [inspect the worker’s latest context estimate](monitoring.md). Checkpoint first if a transfer is warranted. Do not rotate an active writer mid-change.
