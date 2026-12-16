# Brief s010 for development-asset-curator: settle the stand-in skin, fix stale notes (task T001, step 10)
Version 1 | Task T001 step 10 (box C1, round 3) | Author: Producer | Evidence label expected: STATIC, EXECUTED for parse checks

## Goal
Settle style rule P5 for the Beggar stand-in and fix stale asset notes. Rows `BEG-MDL-001` and `BEG-ANM-001` in `work/placeholders.csv` stay `open` (never close or remove one). Finding and downloading free-licence assets is your job and needs nothing from the user.

## Read first (each path is required reading)
- `pipeline_state/tasks/T001/failures_recent.md`: recent failure log.
- `work/T001/review/s009/critic_report.md`: Critic report (stale records, finding 3).
- `work/T001/review/s009/style_report.md`: Style report (P5 partial, "What to change" item 1 and 2, skin check section).
- `work/T001/review/s009/assessment.md`: Producer's change list (your items are 1 and the Asset Curator line of 4).
- `work/inputs/style_guide.md` (palette, P1-P5, section 10), `work/inputs/references/split_palette.md`, and your files in `work/T001/assets/beggar/`.

## Changes
1. P5: settle which skin the stand-in uses. Try, in order: (a) render or otherwise inspect characterMedium.fbx with its assigned skin (inspect the FBX for texture names with `python3 -I`; if no renderer exists say `NOT RUN - <reason>`); (b) recolour the chosen PNG to palette colours (record method, write the new PNG under `work/T001/assets/beggar/`); (c) find a free-licence replacement in palette colours with a licence record and a new open placeholder row. Never claim a pass without a render or a measured palette check; label evidence.
2. Correct `assets/beggar/notes.md` lines 71 and 75: zombieA.png and zombieC.png were viewed by the Style Guide (all four skins viewed). Tidy numbering in sections 10-11 (no restarts, no repeated licence/register notes).
3. Keep manifest.csv, notes.md and placeholders.csv describing colours one way. license.csv changes only for a corrected fact.

## Outputs (edited in place)
`work/T001/assets/beggar/notes.md`, `manifest.csv`, `license.csv` (only if a fact changes), `work/placeholders.csv` (status stays open; wording only; any new asset gets a new open row), plus any recoloured PNG.

## Acceptance criteria
Skin status stated with evidence label; one colour description; both rows open; stale lines fixed; CSVs parse (`python3 -I`, EXECUTED).

## Allowance and stop limit
About 20,000 tokens. One pass; at the bound stop and report a blocker. Cap 2.00 USD per run.

End with STATUS, OUTPUTS, ISSUES.
