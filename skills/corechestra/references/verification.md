# Verification

Choose depth for difficulty, reviewer count for breadth, and independent overlap for the cost of a missed error. Keep these choices separate from pace.

| Level | Typical use | Evidence |
| --- | --- | --- |
| V1 | Reversible, narrow change | Inspect the result and run a focused check. |
| V2 | Ordinary change or commit | Use one independent reviewer with a strong reasoning model at High when available. Check the diff, immediate effects and tests. |
| V3 | Integration, release or high-impact change | Use a capable reviewer at Extra High when available. Examine interactions, regressions, overlooked requirements and recovery. |
| V4 | A bounded unresolved question with explicit approval | Use Max only within the approved scope if supported. Preserve independent evidence and checks. |

Default to V3 or below. If V3 is inconclusive, reproduce the issue, seek new evidence or try another approach. Explain what an escalation could resolve before asking. Urgency, risk or disagreement alone never authorizes Max.

## Independent review

Give a reviewer the original requirements, constraints, baseline, change and reproducible checks. Use a clean context when possible. Withhold the implementation narrative, expected verdict and other opinions until the first assessment. Reviewers read and report to the lead without editing.

Start with one reviewer. Split across components for breadth or assign distinct perspectives for cross-cutting concerns. Overlap only where an independent second opinion adds material value. Resolve disagreement by reproducing the behavior or checking primary evidence.

Ask for impact, trigger, location, evidence and untested boundaries. For follow-up edits, recheck the changed behavior and dependencies. Repeat wider checks when previous evidence is invalidated. Distinguish simulated results from live verification. If independence or requested reasoning settings cannot be established, label the actual check accurately.
