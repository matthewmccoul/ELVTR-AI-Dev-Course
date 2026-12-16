# Brief s010 for development-narrative-designer: crew location, row 24, stale note (task T001, step 10)
Version 1 | Task T001 step 10 (box C1, round 3) | Author: Producer | Evidence label expected: STATIC, EXECUTED for parse checks

## Goal
Clear three MINOR Critic items. No new content, no scope change. All text stays PROPOSAL; the user decisions (priced rumors, known-set rumor rule, backstory as lore, gods' gender) stay open and you must not settle them.

## Read first (each path is required reading)
- `pipeline_state/tasks/T001/failures_recent.md`: recent failure log.
- `work/T001/review/s009/critic_report.md`: Critic report (findings 1-3).
- `work/T001/review/s009/style_report.md`: Style report (N and I rules passed; do not regress them).
- `work/T001/review/s009/assessment.md`: Producer's change list (your items are 2, 3 and the Narrative line of 4).
- Your files in `work/T001/content/beggar/`; `work/T001/world/beggar_placement.md` line 22 (crew location is an open question).

## Changes
1. Remove "mine mouth" as the crew's location from `identity.md` lines 11 and 31 and `beggar_strings.csv` line 3. Use the GDD wording ("people going in and out of the mine") or label the location a PROPOSAL. Keep sentences short, no exclamation marks, blanks listed in the profile.
2. `beggar_strings.csv` row 24 (`beggar_rumor_god_vague`): add a PROPOSAL condition like rows 25-28 (context data only, never shown to the player, cut-offs TBD), or reword it so it states no Good-god standing. Keep it marked TBD in notes.md.
3. Fix the "line 103" claim in `notes.md` line 50 (placement line 103 is now a heading; the old note was replaced).
4. Update `beggar_profile.json` only if needed to match; keep it valid JSON.

## Outputs (edited in place)
`work/T001/content/beggar/identity.md`, `beggar_strings.csv`, `notes.md`, and `beggar_profile.json` only if needed.

## Acceptance criteria
No text puts the crew at the mine mouth as fact; row 24 has a condition or no standing claim; stale claim fixed; CSV and JSON parse (`python3 -I`, EXECUTED); revision note added to notes.md.

## Allowance and stop limit
About 12,000 tokens. One pass; at the bound stop and report. Cap 2.00 USD per run.

End with STATUS, OUTPUTS, ISSUES.
