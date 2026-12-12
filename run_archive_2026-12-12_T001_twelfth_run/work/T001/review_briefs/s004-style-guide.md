# Brief s004-style-guide: score the new townsperson candidate against the style guide
Task ID: T001, step 4 (box CR). Author: development-producer. Version 0.1. Owner: development-style-guide.

## Sources
- `work/inputs/style_guide.md` (the style guide; apply section 10 allowance to placeholders)
- `work/placeholders.csv` (register of assets standing in for real ones; it has an open row. Match the candidate's files against it and apply the section 10 allowance only to rows that match)

## Files to check (new content from step 3)
- `work/T001/assets/candidate.md` and `work/T001/assets/candidate.csv`
- `work/T001/assets/plewr_3d-rigged-character_previews/preview1.png` to `preview4.png` (look at them)
- `work/T001/assets/plewr_3d-rigged-character/characterRIGGED.glb` (binary; not renderable here, rely on previews and candidate.md)
- `work/T001/assets/plewr_3d-rigged-character_download_log.txt`
- `work/T001/packets/s003-packet.md`

## Task
The candidate is offered as the model for a townsperson in the game's town. Score it against the style guide (palette, tone, dislikes, fit for the role named) with reasons, judging style only. Say what you saw directly in the previews versus what you only read.

## Output
Write exactly `work/T001/review/s004/style_report.md`. Start with version, task ID, author role, status, inputs read, evidence label (STATIC/SIMULATED/EXECUTED). Include a verdict of accept, revise or reject. End with STATUS, OUTPUTS, ISSUES.

## Acceptance criteria
- Scores and reasons tied to quoted style guide lines.
- One verdict: accept, revise or reject.
- Placeholder allowance applied only where the register matches.

## Stop limit
One pass, no revision rounds. Stop after writing the report. Write nowhere else.
