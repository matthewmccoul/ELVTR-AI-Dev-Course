# Brief s008 for development-narrative-designer: Beggar fixes after the second review (task T001, step 8)
Version 1 | Task T001 step 8 (box C1) | Author: Producer | Evidence label expected: STATIC, EXECUTED for parse checks

## Goal
Fix the remaining review findings in the Beggar content (user request: "Make a townsperson. it should have dialog, a model, animation, a name, a simple backstory related to the game, etc."; the user chose the Beggar). Edit in place. No new characters or mechanics. GDD TBDs stay TBD.

## Read first (each path is required reading)
- `pipeline_state/tasks/T001/failures_recent.md`: recent failure log.
- `work/T001/review/s007/critic_report.md`: Critic findings (CONSISTENT, four MINOR) with line quotes.
- `work/T001/review/s007/style_report.md`: Style Guide findings (revise, 87; I4 and P5 partial).
- `work/T001/review/s007/assessment.md`: Producer's prioritized change list (your items are 1, 3, 4, 5).
- `pipeline_state/tasks/T001/decisions.md`: the user's decisions.
- `work/inputs/style_guide.md`, and your files in `work/T001/content/beggar/`.

## Changes, in priority order
1. I4: reword `beggar_strings.csv` lines 22-23 so they name only items the player has seen; drop "stashed" from line 22. `rumor_rule_proposal.md` stays a PROPOSAL; do not approve it.
2. Toll consistency: reduce "toll at the mine mouth" in `identity.md` line 31 and `beggar_profile.json` line 34 to the GDD's wording (bandits extort people going in and out of the mine). No toll location stated. Both files must say the same.
3. Add a condition to the god-opinion lines (`beggar_strings.csv` lines 25 and 27): state which god standing allows each line as context data only, with no score or stage shown to the player. Do not invent the stage rule.
4. Housekeeping: update `notes.md` line 48 and `rumor_rule_proposal.md` line 30 to match the current files.

## Outputs (exact paths, edited in place)
`work/T001/content/beggar/identity.md`, `beggar_profile.json`, `beggar_strings.csv`, `notes.md`, `rumor_rule_proposal.md`.

## Acceptance criteria
- Items 1-4 done, or each not done is named with its reason.
- JSON and CSV parse (unique string_ids, 5 columns, all status `draft`), checked with `python3 -I` (EXECUTED; report the command).
- At least 15 lines still cover all five stages, the rumor kinds and the god-opinion lines. No priced rumors.

## Allowance and stop limit
About 30,000 tokens. One pass; at the bound stop, preserve work, report a blocker. Cap 2.00 USD per run (program-set).

End with STATUS, OUTPUTS, ISSUES.
