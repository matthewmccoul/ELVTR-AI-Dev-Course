# Brief s004-critic: check the new townsperson candidate against the GDD and lore
Task ID: T001, step 4 (box CR). Author: development-producer. Version 0.1. Owner: development-critic.

## Sources
- `08_Final_GDD_Extracted.txt` (the approved GDD, read in full where relevant: premise, scope, town, NPCs, player feedback)
- `work/lore.md`

## Files to check (new content from step 3)
- `work/T001/briefs/s003-asset-curator.md` (what was asked)
- `work/T001/assets/candidate.md` and `work/T001/assets/candidate.csv`
- `work/T001/assets/plewr_3d-rigged-character_previews/preview1.png` to `preview4.png`
- `work/T001/assets/plewr_3d-rigged-character_download_log.txt`
- `work/T001/assets/plewr_3d-rigged-character/characterRIGGED.glb` (binary; use the candidate.md description, do not try to render)
- `work/placeholders.csv`
- `work/T001/packets/s003-packet.md`

## Task
Check the candidate townsperson model and its records for contradictions with the GDD and `work/lore.md` (setting, premise, town, tone, claims about what the model is, scope). Quote verbatim with line numbers. Do not judge visual style; the Style Guide Agent does that.

## Output
Write exactly `work/T001/review/s004/critic_report.md`. Start with version, task ID, author role, status, inputs read, evidence label (STATIC/SIMULATED/EXECUTED). End with STATUS, OUTPUTS, ISSUES.

## Acceptance criteria
- Each finding has a verbatim, line-numbered quote from the GDD or lore and from the new content.
- A clear verdict: accept, revise or reject, with reasons.
- Nothing invented; unclear points listed as questions.

## Stop limit
One pass, no revision rounds. Stop after writing the report. Write nowhere else.
