# Brief s006 for development-world-designer: placement spec fixes (task T001, revision round 1)
Version 1 | Task T001 step 6 (box C1) | Author: Producer | Evidence label expected: STATIC, EXECUTED for JSON parse

## Goal
Fix the Beggar's placement spec after review. Edit in place. Unreal is NOT RUN.

## Read first (each path is required reading)
- `pipeline_state/tasks/T001/failures_recent.md`: recent failure log.
- `work/T001/review/s005/critic_report.md`: Critic finding 1 (MAJOR: `beggar_placement.md` line 6 says the Beggar sells rumors for coin; the GDD only says he "asks for coin" and "can be asked for rumors") and finding 4 (crew toll at a "gate" and "wet stairs" are not in any source).
- `work/T001/review/s005/style_report.md`: Style Guide findings.
- `work/T001/review/s005/assessment.md`: Producer's change list (your items are 1 and 6).
- `work/T001/world/beggar_placement.md` and `beggar_placement.json`.

## Changes
1. Remove any statement that rumors are bought. Say the Beggar asks for coin and can be asked for rumors. Update the JSON to match (no price field).
2. Mark the gate and "wet stairs" as PROPOSAL / generic; tie any bandit toll to the GDD (bandits extort people going in and out of the mine; the boss's toll is at the descent).
3. Do not change the town layout otherwise, and do not invent mechanics.

## Outputs (exact paths)
`work/T001/world/beggar_placement.md`, `work/T001/world/beggar_placement.json`.

## Acceptance
No priced-rumor wording; JSON parses (`python3 -I`, EXECUTED); all new content labelled PROPOSAL.

## Allowance and stop limit
About 12,000 tokens. One round; at the bound stop and report a blocker. Cap 2.00 USD per run.

End with STATUS, OUTPUTS, ISSUES.
