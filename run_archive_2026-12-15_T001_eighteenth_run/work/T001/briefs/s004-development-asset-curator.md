# Brief s004 for development-asset-curator: the Beggar's model and animation (task T001)
Version 1 | Task T001 | Author: Producer | Evidence label expected: STATIC / EXECUTED (with log paths)

## Goal
The user asked for a townsperson with "a model, animation" (request.md). The user chose the Beggar and ruled (decisions.md): "there is an order of operations: you look for assets as the first resort." So search for free-licence assets first; make a placeholder only if nothing fits.

## Read first
- `pipeline_state/tasks/T001/request.md`: the user's request.
- `pipeline_state/tasks/T001/decisions.md`: the user's decisions.
- `pipeline_state/tasks/T001/failures_recent.md`: recent failure log (empty now).
- `work/inputs/style_guide.md`: style guide (art direction; section 10 governs placeholders).
- `work/inputs/references/` (split_palette.md, materials_description.md, typography_description.md, ui_description.md): visual direction notes.
- `work/placeholders.csv`: placeholder register (may not exist; open rows now: none).
- `agent_design/3d_viewing/HOW_TO_VIEW_A_3D_MODEL.md`: how to view models.
- GDD parts named in your role file. Appearance of the Beggar: a poor, loosely Good beggar in a remote mining town (humanoid, ragged clothes). Narrative Designer's `work/T001/content/beggar/notes.md` may appear later; do not wait for it.

## Outputs (exact paths)
- `work/T001/assets/beggar/manifest.csv`: asset_id, purpose, type, used_by, format, status.
- `work/T001/assets/beggar/license.csv`: source, url, license, attribution, commercial use, modification, open questions, verified, date.
- `work/T001/assets/beggar/notes.md`: what was searched, shortlist (leads vs selected), preview evidence and its label, what a final asset needs. Idle (begging stance, breathing) and talk animation: found, or stated missing.
- Downloaded or generated files in new folders under `work/T001/assets/beggar/files/`; any generator script beside its output.
- `work/placeholders.csv` row (status `open`) for any placeholder or unapproved free asset, per your role file.

## Acceptance criteria
- At least 3 search routes tried (for example OpenGameArt, itch.io, Kenney/Quaternius-style packs) before any placeholder; each lead has a recorded licence; only CC0 or CC-BY with attribution recorded counts as usable.
- Each downloaded file has size, SHA-256, URL and date in license.csv; nothing downloaded is executed.
- Models are judged only from previews you viewed; label evidence. Never claim Unreal import.
- No purchases or accounts; such sources are leads for the user, listed in ISSUES.

## Dependencies, allowance, stop limit
No upstream dependency. Token allowance about 40,000. Stop limit: one revision round; at the bound stop, preserve work, report a blocker. Spending cap 2.00 USD per run (program-set).

End with STATUS, OUTPUTS, ISSUES.
