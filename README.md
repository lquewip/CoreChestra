![CoreChestra — Core + Orchestra · Multi-Agent Orchestration for Codex](docs/images/corechestra.png)

**English** · [한국어](README.ko.md)　｜　[Before and after](#one-project-and-two-prompts) · [Team setup](#how-corechestra-builds-a-team) · [Quick start](#quick-start) · [Models](#models-and-review-depth) · [Context](#context-and-handoffs) · [Privacy](#local-records-and-privacy)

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

Download **CoreChestra-v0.2.1.zip** from GitHub **Releases**. The automatically generated source archive has a different layout. If the release asset is unavailable, use the manual installation below.

For a **new installation**, run this command from your project root, replacing the ZIP path with its actual location. If `.agents/skills/corechestra/` already exists, follow the update instructions first. Extraction can overwrite matching files.

```sh
python -m zipfile -e "CoreChestra-v0.2.1.zip" ".agents/skills"
```

1. Verify that `.agents/skills/corechestra/SKILL.md` exists. Without Python, extract the archive’s `corechestra` folder into `.agents/skills/`. From source, copy the entire [skill directory](skills/corechestra) there instead.
2. Open a new Codex session in the project and select `$corechestra`. If it is missing, check the folder layout and restart Codex.
3. Try `$corechestra Find this project’s test instructions and list the steps in order.` See the [larger example](#one-project-and-two-prompts) for a multi-stage task.

<details>
<summary>Verify the download, update, migrate or uninstall</summary>

- **Verify** — Before extracting, compare the command output below with the value in `CoreChestra-v0.2.1.zip.sha256` from the same release.
- **Update** — Finish active tasks and move the existing `corechestra` directory to a safe backup location outside the repository and skill search paths. Repeat the install command with the new ZIP filename. To roll back, move the new directory aside and restore the backup.
- **From v0.2.0 or earlier** — Move the old `agent-orchestration` directory aside too. Replace `$agent-orchestration` with `$corechestra` in instructions you maintain and check a new session. Historical tags retain the old name.
- **Uninstall** — Move only this project’s `.agents/skills/corechestra/` out of the search path and remove any invocation instructions you added. Delete the moved folder after checking for custom files. Private handoffs and Codex history remain separate.

```sh
python -c "import hashlib,pathlib; print(hashlib.sha256(pathlib.Path('CoreChestra-v0.2.1.zip').read_bytes()).hexdigest())"
```

</details>

## Compatibility

| Feature | Requirements and limits |
| --- | --- |
| Planning and handoffs | A Codex host with [project skills](https://learn.chatgpt.com/docs/build-skills). Manual installation and core instructions work without Python. In read-only work the handoff stays in the reply. |
| Agents, models and sessions | Capabilities depend on the host. If delegation is unavailable, the lead works directly and discloses any missing independent review. Creating or directing another session needs explicit permission. |
| Optional context estimates | Python 3.10+ with standard-library `sqlite3` and compatible local Codex records. Use qualitative signals if remote execution or a different storage layout prevents measurement. |
| Tested scope | ZIP installation and synthetic tests on Windows with Python 3.12. macOS, Linux, other Python versions and compatibility across Codex releases remain unverified. |

## Local records and privacy

**Local monitoring is off by default.** Installing or invoking `$corechestra` grants no permission to read records. Without explicit consent, use the size and progress of the work to plan a handoff.

- **Scope** — Consent covers one snapshot of the approved target by default. Distinguish the current session, a named worker and the full subtree including finished workers. Broader or repeated access requires permission for that scope and duration. You can withdraw it at any time.
- **Inputs** — The monitor opens local `state_5.sqlite` in read-only mode and reads up to the last 4 MiB of each selected JSONL log. Logs may contain conversations. To locate one worker, `--agent` traverses subtree IDs and relationships and compares worker paths inside SQLite. It retrieves the log path and reads the log only for a unique match. The storage layout can change.
- **Output** — Anonymous node numbers, status, timestamp, token counts and recommendations. The script omits raw text, names, paths and actual IDs. It makes no network requests and saves no report. When an agent runs it, the summary may enter its working context.

<details>
<summary>Take one authorized snapshot</summary>

From the project root, use a Codex shell with `CODEX_THREAD_ID` set. This command selects **only the current session**.

```sh
python -B .agents/skills/corechestra/scripts/context_monitor.py --allow-local-logs
```

Every call needs `--allow-local-logs`. Without it, the CLI returns `consent_required` before opening the database or logs. The flag signals intent and cannot authenticate who gave permission. Use `--agent` with an exact worker path for one authorized worker, or add `--tree` only with permission for the entire subtree.

The estimate divides the last call’s tokens by its context limit. Recent activity can be missing. Account quotas and billing are separate. Missing data stays unknown. The monitor never creates sessions or stops workers.

[Thresholds and limitations](skills/corechestra/references/monitoring.md)

</details>

---

**v0.2.1**　[MIT license](LICENSE) · [Changelog](CHANGELOG.md) · [Skill instructions](skills/corechestra/SKILL.md) · [Synthetic tests](tests/test_context_monitor.py)

From the repository root, run `python -B -m unittest discover -s tests -v` to test and `python -B tools/build_release.py` to build the release assets. Review the [allowlist](.gitignore) before adding files.
