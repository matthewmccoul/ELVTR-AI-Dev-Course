# Brief s006-style-guide (task T001, step 6, box CR)
Author: development-producer. Reviewer: development-style-guide. Read-only review; write only the report path below.

## Task
Score the NEW townsperson content (the Beggar) against the style guide: `work/inputs/style_guide.md`. Judge style only (not lore or GDD contradictions; the Critic does that).

## Sources
- `work/inputs/style_guide.md`
- `work/placeholders.csv`: it does not currently exist, so no placeholder allowance (guide section 10) applies. If it does exist when you run, match the candidate's files against it.

## Files to check
- Text/voice: `work/T001/beggar/identity.md`, `work/T001/beggar/lines.csv`, `work/T001/beggar/narrative_notes.md`
- Model/visual: `work/T001/beggar/beggar.glb`, `work/T001/beggar/beggar_texture.png`, `work/T001/beggar/previews/front.png`, `side.png`, `back.png`, `threequarter.png`, `idle_frames.png`
- Records/context: `work/T001/beggar/asset_notes.md`, `work/T001/beggar/manifest.csv`, `work/T001/beggar/licence.csv`, `work/T001/packets/s005-packet.md`
- Generation scripts/logs (for reference): `work/T001/beggar/make_beggar.py`, `render_preview.py`, `run_make.log`, `run_preview.log`
- Task briefs for context: `work/T001/briefs/s005-narrative-designer.md`, `work/T001/briefs/s005-asset-curator.md`

## Output
Write exactly to `work/T001/review/s006/style_report.md`. Give scores per style-guide criterion with reasons and quotes (file and line, or image name), then a verdict: accept, revise or reject, with required changes if not accept. End with `STATUS: done | blocked | needs-revision`.

## Acceptance criteria
Every file group above is scored; each score has a reason; verdict given (accept only if no criterion fails).

## Stop limit
One pass; stop after writing the report. Do not edit the content or fetch outside sources. Token allowance about 15,000.
