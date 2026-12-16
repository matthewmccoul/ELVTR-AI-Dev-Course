# Brief s010 for development-world-designer: stale placement notes (task T001, step 10)
Version 1 | Task T001 step 10 (box C1, round 3) | Author: Producer | Evidence label expected: STATIC

## Goal
Fix stale records in the Beggar placement spec. No new design.

## Read first (each path is required reading)
- `pipeline_state/tasks/T001/failures_recent.md`: recent failure log.
- `work/T001/review/s009/critic_report.md`: Critic report (finding 3).
- `work/T001/review/s009/style_report.md`: Style report (What to change item 2).
- `work/T001/review/s009/assessment.md`: Producer's change list (World Designer line of item 4).
- `work/T001/world/beggar_placement.md` (and `.json` only if it repeats the claim); `work/T001/content/beggar/notes.md` section 7 (what changed in v0.3).

## Changes
1. `beggar_placement.md` line 107 lists as still open: the crew-toll residue, the god-line conditions (lines 25-28) and item-rumor lines 22-23. Update it: the item-rumor lines and god-line conditions were changed in v0.3; the Narrative Designer is now removing the "mine mouth" crew wording (step 10), so state that as in progress, not as a done fact.
2. Make lines 106-107 consistent with each other and with that pending fix. Keep the crew location an open question (line 22).
3. Add a short revision note (v0.4, brief s010).

## Outputs (edited in place)
`work/T001/world/beggar_placement.md` (and `beggar_placement.json` only if it repeats the stale claim).

## Acceptance criteria
No claim that changed lines are unchanged; lines 106-107 agree; revision note present; JSON still parses if touched (`python3 -I`).

## Allowance and stop limit
About 6,000 tokens. One pass. Cap 2.00 USD per run.

End with STATUS, OUTPUTS, ISSUES.
