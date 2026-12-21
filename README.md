# Agent Orchestration for Codex

**Decide when to split work, how deeply to review it, and what the next session needs to know.**

[한국어](README.ko.md) · [Quick start](#quick-start) · [Review levels](skills/agent-orchestration/references/verification.md) · [Handoff template](skills/agent-orchestration/assets/HANDOFF.template.md)

**v0.1.0**  ·  Preview  ·  Markdown skill  ·  No runtime dependencies

A release review can start with one small change and grow into three interacting fixes. This skill helps Codex keep the review focused, assign independent checks where they pay off, and capture decisions before a long debugging session buries them.

## Quick start

1. Copy the entire [`agent-orchestration` folder](skills/agent-orchestration) into your project's `.agents/skills/` directory. The entry point should be `.agents/skills/agent-orchestration/SKILL.md`.
2. Open the project in Codex. If the skill does not appear, restart Codex. See the [Codex skill guide](https://learn.chatgpt.com/docs/build-skills) for other installation scopes.
3. Try this request with a local change.

```text
Use $agent-orchestration to review the current diff for release.
Focus on interactions between changes. Keep the review read-only.
```

## What changes during a task?

| Situation | How the skill guides Codex |
| --- | --- |
| A small fix is easy to verify | Keep one owner and run a focused check. |
| Changes span several components | Split independent checks and reserve integration decisions for the lead. |
| Two workers need the same file | Assign one writer or isolate changes before merging. |
| A long investigation may span sessions | Capture decisions, failed attempts and the next check in a private checkpoint. |

**Pace and review depth are independent.** A faster review can cover more areas in parallel while keeping the same acceptance criteria. Max reasoning requires explicit approval.

## Inside the skill

[Entry point](skills/agent-orchestration/SKILL.md) · [Delegation](skills/agent-orchestration/references/delegation.md) · [Verification](skills/agent-orchestration/references/verification.md) · [Continuity](skills/agent-orchestration/references/continuity.md)

The entry point routes each task to the relevant guides. Available models, agent limits and session controls depend on the host. The skill supplies instructions. It cannot enforce quotas, grant permissions or guarantee recovery.

## Keep checkpoints private

The template is blank. Save filled copies outside version control. Keep transcripts, personal settings, secrets and raw logs out of shared artifacts. This repository ignores new files by default. Review the allowlist and staged diff before adding a distribution file.

## Next steps

Planned examples cover interrupted work, conflicting review findings and handoffs across multiple workstreams.
