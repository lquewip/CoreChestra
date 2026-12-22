# Verification

Choose depth for difficulty, reviewer count for breadth, and independent overlap for the cost of a missed error. Keep these choices separate from pace.

| Level | Typical use | Evidence |
| --- | --- | --- |
| V1 | Reversible, narrow change | Inspect the result and run a focused check. |
| V2 | Ordinary change or commit | Use one independent reviewer with a strong reasoning model at High when available. Check the diff, immediate effects and tests. |
| V3 | Integration, release or high-impact change | Use a capable reviewer at Extra High when available. Examine interactions, regressions, overlooked requirements and recovery. |
| V4 | A bounded unresolved question with explicit approval | Use Max only within the approved scope if supported. Preserve independent evidence and checks. |

Default to V3 or below. If V3 is inconclusive, reproduce the issue, seek new evidence or try another approach. Explain what an escalation could resolve before asking. Urgency, risk or disagreement alone never authorizes Max.

## Pass the review level

- The lead states the level and required checks in the reviewer’s task message, e.g. `Verification: V3` with specific integration and failure cases. Keep model and effort settings separate. Preserve the level through relays and retries. Only the assigned reviewer performs this review, without recursive delegation.
- The reviewer acknowledges the assigned level in the first status and final finding. Follow the assigned checks even for a small or read-only fixture. If the assignment is missing, contradictory or unsupported, flag the gap to the lead before proceeding. Never infer the level from effort or treat a forwarded label as permission for Max.
- The lead compares the assignment, acknowledgement and evidence. If the level was dropped or changed, correct the brief and have the reviewer complete any missing checks before counting the result. Report any remaining gap. A matching label alone cannot establish coverage.

## Independent review

Give a reviewer the original requirements, constraints, baseline, change and reproducible checks. Use a clean context when possible. Withhold the implementation narrative, expected verdict and other opinions until the first assessment. Reviewers read and report to the lead without editing.

Start with one reviewer. Split across components for breadth or assign distinct perspectives for cross-cutting concerns. Overlap only where an independent second opinion adds material value. Resolve disagreement by reproducing the behavior or checking primary evidence.

Ask for impact, trigger, location, evidence and untested boundaries. For follow-up edits, recheck the changed behavior and dependencies. Repeat wider checks when previous evidence is invalidated. Distinguish simulated results from live verification. If independence or requested reasoning settings cannot be established, label the actual check accurately.
