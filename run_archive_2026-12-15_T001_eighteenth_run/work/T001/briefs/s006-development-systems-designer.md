# Brief s006 for development-systems-designer: item-rumor rule (task T001, revision round 1)
Version 1 | Task T001 step 6 (box C1) | Author: Producer | Evidence label expected: STATIC

## Goal
The Style Guide flagged rule I4 (information rules): the Beggar's item-rumor lines (`work/T001/content/beggar/beggar_strings.csv` lines 22-23) are safe only if their blanks are filled from items and areas the player may already know. Record that as a PROPOSAL rule. Also answer, as PROPOSAL only, the other Beggar rule questions listed in `work/T001/content/beggar/notes.md` section 1 (items 2 and 3) in one line each, or leave them TBD. Do not touch GDD TBDs as decisions.

## Read first (each path is required reading)
- `pipeline_state/tasks/T001/failures_recent.md`: recent failure log.
- `work/T001/review/s005/critic_report.md`: Critic findings (the MAJOR one: the Beggar must not charge for rumors; you must not propose a price).
- `work/T001/review/s005/style_report.md`: Style Guide findings (see I4).
- `work/T001/review/s005/assessment.md`: Producer's change list (your item is 2).
- `work/inputs/references/information_rules.md` and `work/inputs/style_guide.md` (information rules).
- `work/T001/content/beggar/notes.md` and `beggar_strings.csv`.
- GDD: Beggar line under "Watchers and Town Characters"; Seer line (the seer, not the beggar, tells where items and bodies are, for gold).

## Output (exact path)
`work/T001/content/beggar/rumor_rule_proposal.md`: a short (under 300 words) PROPOSAL: allowed sources for item/area/monster rumor blanks (only known or already-discovered items and areas; never hidden loot, secret doors, or hidden traps), what a low-stage rumor may omit, and what must be passed to the Software/AI engineers. Label it PROPOSAL, not approved. State no numbers, thresholds or prices.

## Acceptance
Rule is implementable from game state, consistent with the GDD (the Beggar's rumors get more accurate and helpful with higher favor; "chosen at random"), and does not contradict the Seer's role.

## Allowance and stop limit
About 15,000 tokens. One round; at the bound stop and report a blocker. Cap 2.00 USD per run.

End with STATUS, OUTPUTS, ISSUES.
