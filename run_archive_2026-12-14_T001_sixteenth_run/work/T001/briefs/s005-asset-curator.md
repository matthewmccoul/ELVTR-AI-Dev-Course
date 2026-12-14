# Brief s005-asset-curator: task T001, box C1 (second pass), Asset Curator only
Version 1. Author: development-producer. Owner: development-asset-curator. Bound: 1 revision round (approved with the starting brief). Stop at the bound, preserve work, report a blocker.

## Task
Replace the current townsperson candidate (TP-001) with a townsperson model that passes the style guide, following the review findings. Source ONE model, with a source and licence record. The earlier candidate stays on disk; do not delete it.

## Earlier findings (read all)
- `pipeline_state/tasks/T001/failures_recent.md`: recent failure log of this task
- `work/T001/review/s004/critic_report.md`: Critic's report on the first candidate (CONSISTENT, five minor findings)
- `work/T001/review/s004/style_report.md`: Style Guide's report (revise; P5 palette and M3 look fail; P1 unchecked)
- `work/T001/review/s004/assessment.md`: my summary and the changes asked for

## Other inputs
- `pipeline_state/tasks/T001/request.md`, `pipeline_state/tasks/T001/decisions.md`: the user's words and decisions
- `agent_design/development_candidates/development-asset-curator.md`: your role file
- `agent_design/3d_viewing/HOW_TO_VIEW_A_3D_MODEL.md`: how to look at a model
- `work/inputs/style_guide.md`, `work/inputs/references/`: style guide and references
- `work/T001/assets/townsperson/`: your earlier files (manifest, licence, notes, preview)
- `work/placeholders.csv`: register, row TP-001 is open

## What to do (priority order)
1. Find a free CC0 or CC-BY townsperson in a dark pulp medieval-fantasy style: worn cloth, leather or timber, no spacewear or laser swords (M3), muted palette-consistent colours, no neon, saturated or pastel tones (P5). No user permission is needed for free licences.
2. Prefer rigged, delivered as FBX or GLB (as the register's `needed_for_final` says). Note any animation it includes (A1).
3. Give texture pixel values or a render so P1 (HARD: no pure #FFFFFF or #000000) can be checked. State plainly if you cannot.
4. Record a log path for any EXECUTED step. Record the licence from the source page and from any licence file inside the pack, with exact wording and URL.
5. Add the new candidate to `work/placeholders.csv` as `unapproved-free`, status `open`, if it is not yet accepted. Do not remove or close TP-001 (the program refuses that).
6. Files other agents read carry neutral facts only: source, URL, licence wording, size, SHA-256, date, format, preview evidence.
7. Reply to me in your final reply: what you picked, why it fits, any licence concern.

## Outputs (exact paths)
- `work/T001/assets/townsperson/manifest.csv` (update: add the new row; asset_id, purpose, type, used_by, format, status)
- `work/T001/assets/townsperson/license.csv` (add a row)
- `work/T001/assets/townsperson/notes.md` (update, neutral facts)
- `work/T001/assets/townsperson/preview.md` (update, STATIC/EXECUTED labels, only what you saw)
- New folder under `work/T001/assets/townsperson/files/` for the download and previews
- `work/placeholders.csv` (new open row only)

## Acceptance criteria
- One new model file downloaded with Python only, never executed; size and SHA-256 recorded.
- Licence permits commercial use and modification, exact wording and URL. If none is found within the bound, report a blocker in ISSUES; do not fake a licence.
- Evidence labels on everything; no claim of Unreal import.

## Allowance and limits
- About 60,000 tokens; spending cap 0.50 USD (run cap 2.00 USD). At most 8 searches or fetches. Write only the paths above.
- End with: STATUS, OUTPUTS, ISSUES.
