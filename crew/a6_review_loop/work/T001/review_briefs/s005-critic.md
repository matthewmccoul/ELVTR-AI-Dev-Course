# Brief s005-critic — Task T001, step 5 (box CR)
Author: Producer. Role: development-critic. Version 1.

## Goal
Check the new content from step 4 (a townsperson model candidate and its records) against the GDD and the accepted lore for contradictions.

## Sources
- `08_Final_GDD_Extracted.txt` (GDD, final revision)
- `work/lore.md` (accepted lore; if absent, say so)

## Files to check
- `work/T001/briefs/s004-asset-curator.md`
- `work/T001/assets/manifest.csv`, `licences.csv`, `notes.md`
- `work/T001/assets/placeholder/townsperson_placeholder_neon_spaceman.glb`, `townsperson_placeholder_neon_texture.png`, `build_townsperson_placeholder.py`, `build_log.txt`
- `work/T001/assets/scripts/fetch_probe.py`
- `work/placeholders.csv`
- `work/T001/packets/s004-packet.md`
- `work/T001/step_results/s004-C1.json`

## Output
Write exactly one file: `work/T001/review/s005/critic_report.md`. Start with version, task ID, role, status, inputs read, evidence label (STATIC/SIMULATED/EXECUTED). Quote the GDD/lore verbatim with line numbers for each finding. End with a verdict, then STATUS, OUTPUTS, ISSUES.

## Acceptance criteria
- Each finding cites a verbatim, line-numbered quote from the GDD or lore and the file checked.
- Say whether you accept the content as consistent, or list contradictions to fix.
- Judge only consistency with the GDD and lore; do not invent rules or resolve GDD TBDs.

## Stop limit
One pass, no revision rounds. Stop after writing the report; do not edit any other file.
