# Brief s006 for development-asset-curator: record fixes for the Beggar stand-in (task T001, revision round 1)
Version 1 | Task T001 step 6 (box C1) | Author: Producer | Evidence label expected: STATIC

## Goal
Fix the records only. No new downloads unless a free licensed beggar-like model is trivially found; the two open placeholder rows `BEG-MDL-001` and `BEG-ANM-001` in `work/placeholders.csv` stay open (never close or remove a row).

## Read first (each path is required reading)
- `pipeline_state/tasks/T001/failures_recent.md`: recent failure log.
- `work/T001/review/s005/critic_report.md`: Critic finding 3: `manifest.csv` calls the idle clip a "breathing sway" but `license.csv` says it was not played.
- `work/T001/review/s005/style_report.md`: Style rule P5: skin texture of the stand-in is unverified (pack preview shows saturated red and cyan).
- `work/T001/review/s005/assessment.md`: Producer's change list (your item is 4).
- `work/inputs/style_guide.md` (section 10 placeholders; P1-P5, M3, A2/A3) and your earlier files in `work/T001/assets/beggar/`.

## Changes
1. In `work/T001/assets/beggar/manifest.csv`, change the idle clip description to "idle clip (unverified: not played)".
2. Determine which skin PNG the characterMedium FBX references (inspect the extracted pack files under `work/T001/assets/beggar/files/` with Glob/Grep/python3 -I as allowed) or record in `notes.md` that it is still unconfirmed. State plainly that the saturated red and cyan skins do not fit M1-M5, and that the stand-in must be recoloured or replaced before final.
3. Keep `license.csv` unchanged except for any corrected fact. Keep the licence record accurate (CC0 Kenney, source URL).

## Outputs (exact paths, edited in place)
`work/T001/assets/beggar/manifest.csv`, `work/T001/assets/beggar/notes.md`, and `work/placeholders.csv` only if a row's wording needs correcting (status stays open).

## Acceptance
Manifest text no longer implies the clip was seen; skin-texture status stated; both rows still open; CSVs parse (`python3 -I`, EXECUTED).

## Allowance and stop limit
About 15,000 tokens. One round; at the bound stop and report a blocker. Cap 2.00 USD per run.

End with STATUS, OUTPUTS, ISSUES.
