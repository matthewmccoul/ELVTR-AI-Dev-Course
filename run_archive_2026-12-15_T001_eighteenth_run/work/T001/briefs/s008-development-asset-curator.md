# Brief s008 for development-asset-curator: settle the stand-in skin and records (task T001, step 8)
Version 1 | Task T001 step 8 (box C1) | Author: Producer | Evidence label expected: STATIC, EXECUTED for parse checks

## Goal
Settle style rule P5 for the Beggar stand-in and reconcile the asset records. The placeholder rows `BEG-MDL-001` and `BEG-ANM-001` in `work/placeholders.csv` stay `open` (never close or remove a row). Finding and downloading free-licence assets is your job and needs nothing from the user.

## Read first (each path is required reading)
- `pipeline_state/tasks/T001/failures_recent.md`: recent failure log.
- `work/T001/review/s007/critic_report.md`: Critic finding 4 (asset notes describe the stand-in's colours two ways).
- `work/T001/review/s007/style_report.md`: Style rule P5 partial (skin unconfirmed; preview showed saturated red and cyan).
- `work/T001/review/s007/assessment.md`: Producer's change list (your item is 2).
- `work/inputs/style_guide.md` (sections on palette, P1-P5, M1-M5, section 10 placeholders), `work/inputs/references/split_palette.md`, and your files in `work/T001/assets/beggar/`.

## Changes
1. Confirm which skin texture the stand-in uses (the FBX names none): inspect the extracted pack files under `work/T001/assets/beggar/files/` (Glob, Grep, `python3 -I`). Then do one of: recolour to palette colours (record the method), pick a free-licence replacement with a licence record, or record the check that settles it. If no render can be made, say so and leave P5 partial. Never claim a pass.
2. Make `work/T001/assets/beggar/notes.md` (lines 26 and 66) and `manifest.csv` describe the colours one way.
3. Keep `license.csv` accurate (CC0 Kenney, source URL); change it only for a corrected fact.

## Outputs (exact paths, edited in place)
`work/T001/assets/beggar/notes.md`, `manifest.csv`, `license.csv` (only if a fact changes), and `work/placeholders.csv` (status stays open; wording only; any new asset gets a new open row).

## Acceptance criteria
Skin status stated with evidence label; one colour description; both rows still open; CSVs parse (`python3 -I`, EXECUTED).

## Allowance and stop limit
About 20,000 tokens. One pass; at the bound stop and report a blocker. Cap 2.00 USD per run.

End with STATUS, OUTPUTS, ISSUES.
