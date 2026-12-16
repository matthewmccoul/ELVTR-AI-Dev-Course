# Brief s008 for development-world-designer: placement spec consistency (task T001, step 8)
Version 1 | Task T001 step 8 (box C1) | Author: Producer | Evidence label expected: STATIC, EXECUTED for JSON parse

## Goal
Align the Beggar's placement spec with the revised Beggar content. Edit in place. Unreal is NOT RUN. This is a PROPOSAL; do not change the town layout otherwise.

## Read first (each path is required reading)
- `pipeline_state/tasks/T001/failures_recent.md`: recent failure log.
- `work/T001/review/s007/critic_report.md`: Critic finding 1 (toll at the mine mouth; `beggar_placement.md` line 22 says it is not in the GDD) and finding 3 (stale `beggar_placement.md` line 103).
- `work/T001/review/s007/style_report.md`: Style Guide findings.
- `work/T001/review/s007/assessment.md`: Producer's change list (your items are 3 and 5).
- `work/T001/world/beggar_placement.md` and `beggar_placement.json`, and `work/T001/content/beggar/identity.md` (the Narrative Designer is fixing the toll wording in parallel: the toll location is dropped; the text says only that bandits extort people going in and out of the mine).

## Changes
1. Keep any toll location only as an open question in the placement file (not as fact), consistent with identity.md.
2. Update line 103 of `beggar_placement.md` to match the current files; mirror it in the JSON if affected.

## Outputs (exact paths)
`work/T001/world/beggar_placement.md`, `work/T001/world/beggar_placement.json`.

## Acceptance criteria
No priced-rumor wording; no toll location stated as fact; JSON parses (`python3 -I`, EXECUTED); new content labelled PROPOSAL.

## Allowance and stop limit
About 12,000 tokens. One pass; at the bound stop and report a blocker. Cap 2.00 USD per run.

End with STATUS, OUTPUTS, ISSUES.
