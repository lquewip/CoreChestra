![CoreChestra — Core + Orchestra · Multi-Agent Orchestration for Codex](docs/images/corechestra.png)

**English** · [한국어](README.ko.md)　｜　[Before and after](#one-project-and-two-prompts) · [Team setup](#how-corechestra-builds-a-team) · [Quick start](#quick-start) · [Models](#models-and-review-depth) · [Context](#context-and-handoffs)

# CoreChestra

**Give Codex the goal and your priorities.** CoreChestra is a multi-agent orchestration skill that helps Codex decide when to split work, which model fits each task, and what to preserve for the next session.

## Why I built this

I kept finding myself assembling a team before I could fix a bug. Which model should I use? How many workers? Who should check the result? For small changes, combining everyone’s answers sometimes took longer than the fix. For bigger ones, I kept explaining the same hard-won decisions every time I opened a new session.

The **Core** is one lead accountable for the result. The **Orchestra** is the set of roles the task actually needs. Sometimes the lead can finish the job alone.

## One project and two prompts

**After · 166 characters**　Imagine commissioning an offline meeting assistant.

```text
$corechestra Build a Windows app that runs offline on a CPU-only laptop.
Summarize Korean meetings by speaker and let me click any decision
to hear the original remark.
```

<details>
<summary>Before · 1164 characters　Expand the prompt with staffing, experiments and review instructions</summary>

```text
Build a Windows app that runs offline on a CPU-only laptop.
Summarize Korean meetings by speaker and let me click any decision
to hear the original remark.

Use a lightweight model to check local speech engine specs and distribution terms.
Have a stronger model design a fair trial of two engines on the same recordings.
Test overlapping speakers and timestamp drift in long recordings.
If accuracy is close, compare processing time and peak memory.

Use a general model for audio import and the installer.
Use a strong reasoning model to separate suggestions from final decisions.
Have the lead define the timeline shared by the engine and the player.

Give independent reviewers fresh audio and no implementation notes.
Have them check each decision against the original speech.
Test installation, first launch and playback on a clean, disconnected PC.
Route failures to the owner and retest fixes on different recordings.

Add a resource manager only if reassignments become frequent.
Check worker context and save decisions, failed attempts and next tests
in a private HANDOFF.md as the project grows.
Ask before opening or directing separate sessions. Bring the results back here.
```

</details>

**1164 → 166 characters** means about 86% less typing in this example. The count includes spaces and the skill name and excludes line breaks. Actual token usage and cost depend on the work.

## How CoreChestra builds a team

**CoreChestra identifies what success looks like and assigns the roles needed to test it.** Take two remarks from a meeting. “Should we launch on Friday?” is a proposal. “Friday is our final launch date” confirms a decision. Only the second statement should appear as a decision, and clicking it should play the right speaker’s voice at the right moment.

Suppose engine trials, app development and release testing each need a sustained history. Here’s a possible team after the user approves separate sessions. **15 subagents join in stages** across the project. The four session leads are counted separately.

![Example team assembled by CoreChestra. Session A has a lead and three subagents for research, evaluation and resource management. With approval, sessions B, C and D each have a lead and four subagents for speech research, Windows development and independent QA respectively. The installer, benchmark report and test results return to A.](docs/images/sessions.svg)

**When does a new session earn its keep?** The lead runs a preliminary trial of two engines on the same short clip. Suppose the fast one misses overlapping speech and the accurate one runs too slowly on a laptop. The lead saves the trial results in a private `HANDOFF.md` and asks for approval.

> While the speech team tunes CPU performance, the app team can build playback against sample data. May I open and direct separate sessions for speech research, Windows development and independent testing, then bring their results back here?

Opening or directing separate sessions requires **explicit permission and host support**. Work that fits in one session stays there. Resource manager 03 joins only when frequent handoffs or reassignments make coordination expensive for the lead.

### How CoreChestra separates fixes from independent review

Follow **13 → 06 → 10 → 13** from the chart. QA reproduces a problem, the speech team isolates the cause, the app team changes the player, and QA checks the fix on fresh recordings.

![CoreChestra assigns fixes and independent checks to different agents. In this example, speech starts at 37:42 but playback starts at 37:50. Both engine and app added the silent interval. The app drops its second adjustment and independent QA checks timestamps and speakers on fresh audio.](docs/images/team.svg)

[Delegation and ownership](skills/corechestra/references/delegation.md) · [When to transfer work](skills/corechestra/references/continuity.md)

## Models and review depth

**Urgency and difficulty are separate decisions.** A lightweight model can extract supported formats from engine specifications. Tracing a playback error that only appears in long recordings can justify deeper reasoning even without a deadline.

![Examples of matching tasks to capabilities. Use lightweight models for extraction, general models for routine implementation, stronger reasoning for regressions, and independent review for release checks.](docs/images/routing.svg)

| Question | How it guides the choice |
| --- | --- |
| Is the answer easy to check? | Consider a lightweight model for repetitive work with clear rules. |
| Do competing explanations fit the evidence? | Increase reasoning effort. Revisit the evidence before repeating a failed approach. |
| Is there a lot of ground to cover? | Divide independent areas among reviewers. Keep a tightly coupled problem together. |
| What happens if the change is wrong? | Prioritize independent checks and integration tests. Max requires an explicit request or approval. |

The default pace is **Normal**. Faster modes apply only when requested for the current task. **Accelerated** runs independent tasks in parallel without duplicating coverage. **Fastest** allows limited overlap when that saves time. Ownership and acceptance checks stay in place at every pace.

Model choices depend on host capabilities and permissions. The skill guides assignment and review. It cannot switch the lead’s model mid-response.

<details>
<summary>See the four review levels</summary>

| Level | Typical use | Check |
| --- | --- | --- |
| V1 | Small, reversible fix | Inspect the result and test the change. |
| V2 | Routine feature or commit | Independent review at High in a separate context. |
| V3 | Release, integration or high-impact change | Examine interactions and regressions at Extra High. |
| V4 | A specific unresolved question | Use Max within the approved scope only. |

[Independent review procedure](skills/corechestra/references/verification.md)

</details>

## Context and handoffs

Before opening a long trace, ask **could another worker pick up the next check right now?** If a decision would be lost, write it down first. Then weigh the size of the next task against the context still available.

![Illustrative readings. The lead prepares a handoff at 58%, worker A continues at 31%, and worker B considers rotation after the current step at 83%.](docs/images/context.svg)

**Example · A `HANDOFF.md` for tomorrow**

> **Decided**　The engine returns timestamps in the original recording.<br>
> **Reproduced**　A clip with eight seconds of silence plays a 37:42 quote at 37:50.<br>
> **Changed**　Worker 10 removed the duplicate adjustment. The original test now passes.<br>
> **Next**　Worker 13 should verify the speaker and playback position on fresh audio with different pauses. Hold the release until that check passes.

For read-only work, keep the handoff in the reply. The next worker checks the files and pending changes before resuming. Keep the [blank template](skills/corechestra/assets/HANDOFF.template.md) in the repository. Store filled copies outside version control or in an approved ignored location.

## Quick start

1. Copy the entire [`skills/corechestra`](skills/corechestra) folder into your project’s `.agents/skills/` directory.
2. Check that `.agents/skills/corechestra/SKILL.md` exists.
3. In Codex, type `$corechestra` followed by your goal and constraints. Try the shorter [example above](#one-project-and-two-prompts).

<details>
<summary>Optional · Run the local context monitor</summary>

Use Python 3.10+ and a compatible local Codex installation. From the project root, run the following in a Codex shell with `CODEX_THREAD_ID` set.

```sh
python -B .agents/skills/corechestra/scripts/context_monitor.py
```

When running from the distribution repository, drop the `.agents/` prefix. The default command inspects only the current thread. Add `--tree` to include descendants, even workers that have already finished.

- The estimate divides the last reported call’s tokens by its context limit. Account quotas and billing are separate. Missing data stays unknown. Activity since the last sample may be absent during a running turn.
- The monitor reads a local database and bounded log tails that may contain conversations. Output is limited to anonymous node numbers, status and usage metadata. It makes no network requests and saves no report.
- Each invocation takes one snapshot. It never stops workers or creates sessions. If measurement is unavailable, use the scope and progress of the work to decide.

[Thresholds and limitations](skills/corechestra/references/monitoring.md)

</details>

---

**v0.2.0 · Preview**　[Skill instructions](skills/corechestra/SKILL.md) · [Installation scopes](https://learn.chatgpt.com/docs/build-skills) · [Synthetic tests](tests/test_context_monitor.py)

Run `python -B -m unittest discover -s tests -v` from the repository root. Review the [allowlist](.gitignore) and staged diff before adding distribution files.
