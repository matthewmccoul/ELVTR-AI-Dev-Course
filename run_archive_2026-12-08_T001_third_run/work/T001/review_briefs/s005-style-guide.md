# Brief s005-style-guide — Task T001, step 5 (box CR)
Author: Producer. Role: development-style-guide. Version 1.

## Goal
Score the new content from step 4 (a townsperson model candidate and its records) against the game's style guide, with reasons and a verdict.

## Sources
- `work/inputs/style_guide.md` (style guide; apply section 10 to placeholders)
- `work/placeholders.csv` (register of assets standing in for real ones; open rows exist — match the candidate's files against it)

## Files to check
- `work/T001/assets/manifest.csv`, `licences.csv`, `notes.md`
- `work/T001/assets/placeholder/townsperson_placeholder_neon_spaceman.glb`, `townsperson_placeholder_neon_texture.png`, `build_townsperson_placeholder.py`, `build_log.txt`
- `work/T001/packets/s004-packet.md`
- `work/T001/step_results/s004-C1.json`

## Output
Write exactly one file: `work/T001/review/s005/style_report.md`. Start with version, task ID, role, status, inputs read, evidence label (STATIC/SIMULATED/EXECUTED). Give a score per style-guide criterion with reasons, then a verdict: accept, revise or reject. End with STATUS, OUTPUTS, ISSUES.

## Acceptance criteria
- Each score cites the style-guide section it applies.
- Verdict is one of accept, revise, reject, with reasons; style only (no lore or rules judgement).
- Placeholder allowance (section 10) applied only to assets that are open rows in the register.

## Stop limit
One pass, no revision rounds. Stop after writing the report; do not edit any other file.
