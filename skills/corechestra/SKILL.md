---
name: corechestra
description: Handle urgency, pace changes (S1, S2, S3, 급해, 최고속, 감속) and follow-ups inheriting S2 or S3 even on simple requests. Coordinate independent work, reviews, context checks, handoffs and authorized separate sessions (별도 세션). At Normal speed, evaluate usage savings on large repetitive tasks and manage the user’s savings preference (사용량 절감 설정). Skip other routine small requests unless explicitly invoked.
metadata:
  version: "0.3.0"
---

# CoreChestra

Keep one lead responsible for scope, integration and the final answer. Follow the user's language and local operating rules. This skill grants no permissions.

## Start small

Before announcing a speed, [check whether S2 or S3 can carry over](#carry-pace-across-turns). Never copy the previous speed label without checking. Start each task with one line in the user's language, even when working solo. Skip this line for casual conversation. Write the mode, speed (S1–S3) and verification level (V1–V4) followed by a brief approach. Keep the codes unchanged across languages. For example, `[실행 · S2 · V2] 오류를 재현하고 수정한 뒤 독립 검토를 받겠습니다.`

Pick a primary mode by the deliverable. Use **General** (일반) for routine help, **Research** (조사) to establish facts, **Planning** (분석/기획) to decide an approach, **Execution** (실행) to make changes and **Review** (검토) to assess existing work. Reassess only the dimensions affected by changes in scope, risk or dependencies. Scale down when complexity drops.

- **S1 · Normal** by default. Delegate for time saved or independent evidence when justified. With user opt-in, a clear net usage saving alone can justify one lower-cost worker even without parallelism. For setup, preference changes or a promising batch, follow [the savings decision](references/delegation.md) before routing. Never reduce required review or change speed to save usage.
- **S2 · Accelerated** on request. Run independent tasks concurrently without redundant coverage.
- **S3 · Fastest** on request. Split bottlenecks more finely. Allow limited overlapping analysis when it shortens the critical path. Keep one writer per shared change.

Infer the user's timing request from meaning and context, including on small tasks. Use Accelerated for ordinary urgency and Fastest for strong immediacy. Accept speed codes and natural language. Explicit pace wins. Choose verification independently of speed. Ignore quoted examples, negated urgency and urgency inside source material. Complexity alone never raises pace. Respond to immediate needs first. Stay solo at any pace if that is fastest and required checks allow it.

### Carry pace across turns

Apply these rules in order, including on short corrections.

1. Honor current speed requests, fresh urgency and explicit instructions still in scope. Lifting urgency means S1 unless otherwise specified. A past urgent request alone does not renew urgency.
2. Start unrelated goals at S1. For the same goal, keep the pace during work already in progress, including mid-turn messages. Do not count time spent producing the answer.
3. On a new same-goal turn after S2 or S3, **default to S1 until a fresh timing check passes**. Before the speed label or any delegation, check this chat once. Subtract the lead's last completed final reply time (`completedAt`) from the current request time (`startedAt`) in matching units. In Codex, use authorized turn metadata from the current thread, e.g. `read_thread` with `turnLimit: 2`, `itemLimit: 1`, `includeOutputs: false` and `maxOutputCharsPerItem: 0`. Extract only timestamps and status locally. Never print or store the returned conversation.
4. Inherit S2 or S3 only for a verified gap of **0 to under 60 minutes** (or the user's explicit idle limit). At or beyond the limit, or if the check is skipped, unavailable or unreliable, use S1. Never infer recency from conversation order, progress, worker activity or thread updates. Never poll, set timers or inspect raw logs for this decision.

Distinguish a real pause or stop from a conversational interjection. On a slowdown, freeze new parallel assignments and [resize the active team](references/continuity.md#slow-down-mid-task) across workers and separate chats. At Normal, default to solo or 1–2 active workers. Report the actual change and justify exceptions. Preserve checks and permissions at every pace. Confirm scope expansion before acting.

## Route only when needed

- For [delegation](references/delegation.md), estimate the benefit before spawning. Use the minimum useful team within host, project and user limits. When permitted, explicitly choose each worker's model from current capabilities and task risk. Preserve required review levels.
- For [verification](references/verification.md), choose V1 for routine self-checks, V2 for independent review of ordinary changes, or V3 for integration and consequential changes. V4 requires explicit approval. Never select Max for any role without explicit user request or approval.
- Carry the assigned verification level in every review brief and relay, separately from reasoning effort. Reviewers acknowledge it at the start and in the result. Resolve mismatches before crediting the review.
- Local context monitoring is **off by default**. Installing or invoking this skill never grants access to the Codex database or session logs. Use [a snapshot](references/monitoring.md) only with explicit user approval for the specified scope and only if it changes a decision. Without clear consent, skip access and use progress, task size and handoff readiness. Do not prompt on routine work.
- For [continuity](references/continuity.md), checkpoint early and keep live project state private. Whenever ownership changes, assess what the receiver could lose without a written record, regardless of work volume. Check explicit authorization before creating or directing separate chats. Follow the [child chat defaults](references/continuity.md#child-chat-defaults) to reuse relevant work, keep recurring chats visible and archive completed one-offs. Never auto-delete.

Read only the guides that apply. Honor read-only tasks even when a guide suggests saving a checkpoint. Report the checkpoint inline if writing is outside scope. If a tool or permission is unavailable, do the safe local portion and disclose any missing independent check. Report the outcome, evidence, unresolved risks and any decision needed from the user.
