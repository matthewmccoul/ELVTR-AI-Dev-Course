# Brief: T001-s004 Critic review of new content
Version 1 · Task T001 · Author: development-producer · Box CR · Source: 08_Final_GDD_Extracted.txt (final revision), work/lore.md

## What to check
Check the new content for contradictions with the GDD and work/lore.md. Quote verbatim with line numbers.
- work/T001/assets/townsperson_candidate.md (a candidate free 3D model for a town character slot; sci-fi armoured figure, CC0)
- work/T001/assets/license.csv
- work/T001/assets/manifest.csv
- work/placeholders.csv (open row TOWNSPERSON-CAND-01)
- work/T001/briefs/s003-development-asset-curator.md
- work/T001/step_results/s003-C1.json
- Binary files (do not open): work/T001/assets/downloads/townsperson_candidate/ (.glb, .webp).

## Questions
- Does the candidate or its description claim anything that contradicts the GDD (setting, tone, roles of the three NPCs, no assigned AI role for the model)?
- Is it consistent with lore (dark pulp fantasy, mining-town premise)? A sci-fi look is expected to be noted; say whether it is a contradiction or only a style matter.
- Are any claims (licence, scope, "not accepted") consistent with the records?

## Output
Write exactly to `work/T001/review/s004/critic_report.md`. Start with version, task ID, role, status, inputs read, evidence label (STATIC/SIMULATED/EXECUTED). End with verdict, then STATUS, OUTPUTS, ISSUES.

## Acceptance criteria
Report lists each finding with verbatim quoted line numbers from the GDD/lore and the content, a verdict (accept / revise / reject) and reasons. Judge content vs GDD/lore only, not style.

## Stop limit
One pass, read-only except the report; stop after writing it. No revision rounds.
