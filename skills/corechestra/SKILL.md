---
name: corechestra
description: Coordinate multi-step Codex work when independent tasks, risk-based review, context window monitoring, or a handoff across sessions need planning. Skip routine self-contained requests unless explicitly invoked.
metadata:
  version: "0.2.1"
---

# CoreChestra

Keep one lead responsible for scope, integration and the final answer. Follow the user's language and local operating rules. This skill grants no permissions.

## Start small

Pick a primary mode by the deliverable. Use **General** for routine help, **Research** to establish facts, **Planning** to decide an approach, **Execution** to make changes and **Review** to assess existing work. For substantial tasks, announce mode, pace, review level and the approach in one line. Reassess only the dimensions affected by changes in scope, risk or dependencies. Scale down when complexity drops.

- **Normal** by default. Work directly unless time saved or independent evidence justifies briefing and integration costs.
- **Accelerated** on request. Run independent tasks concurrently without redundant coverage.
- **Fastest** on request. Split bottlenecks more finely. Allow limited overlapping analysis when it shortens the critical path. Keep one writer per shared change.

Keep the requested pace for this task. More work alone never implies urgency. Preserve checks at every pace. Confirm scope expansion before acting.

## Route only when needed

- For [delegation](references/delegation.md), estimate the benefit before spawning. Respect the smallest applicable host, project and user limits. Use the minimum useful team.
- For [verification](references/verification.md), choose V1 for routine self-checks, V2 for independent review of ordinary changes, or V3 for integration and consequential changes. V4 requires explicit approval. Never select Max for any role without explicit user request or approval.
- Local context monitoring is **off by default**. Installing or invoking this skill never grants access to the Codex database or session logs. Use [a snapshot](references/monitoring.md) only with explicit user approval for the specified scope and only if it changes a decision. Without clear consent, skip access and use progress, task size and handoff readiness. Do not prompt on routine work.
- For [continuity](references/continuity.md), checkpoint early when another worker or session may need to resume. Keep live project state private.

Read only the guides that apply. Honor read-only tasks even when a guide suggests saving a checkpoint. Report the checkpoint inline if writing is outside scope. If a tool or permission is unavailable, do the safe local portion and disclose any missing independent check. Report the outcome, evidence, unresolved risks and any decision needed from the user.
