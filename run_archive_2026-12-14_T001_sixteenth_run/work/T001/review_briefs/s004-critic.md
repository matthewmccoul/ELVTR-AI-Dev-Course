# Brief s004-critic — Task T001, box CR (Critic)
Version 1 | Author: development-producer | Role: development-critic

## Task
Check the NEW content below against the GDD (`08_Final_GDD_Extracted.txt`) and `work/lore.md` for contradictions or unsupported claims. Quote verbatim with line numbers. Style is not your job (the Style Guide Agent covers it).

## Files to check
- `work/T001/briefs/s003-asset-curator.md` (the task it answered)
- `work/T001/assets/townsperson/notes.md`, `manifest.csv`, `license.csv`, `preview.md`
- `work/T001/assets/townsperson/files/oga_low_poly_spaceman/` (a free CC0 "Low Poly Spaceman" model pack, a townsperson placeholder candidate)
- `work/placeholders.csv` (row TP-001 is open)
- `work/T001/step_results/s003-C1.json`

## Points to check
- Does the asset or its description fit the GDD (dark pulp fantasy, mountain mining town, premade-asset approach, Asset Curator role and its output: Unreal-ready assets plus source/licence records)?
- Do the records claim anything the files do not support (licence, source, formats, "Unreal-ready", rig)? Note that a spaceman is a mismatch with the setting unless clearly labelled a placeholder.
- Does anything contradict `work/lore.md`?

## Output
Write exactly `work/T001/review/s004/critic_report.md`. Start with version, task ID, role, status, inputs read, evidence label (STATIC unless you ran something). End with a verdict (accept, revise or reject), findings with quotes, and `STATUS`, `OUTPUTS`, `ISSUES`.

## Acceptance criteria
Verdict is accept only if no contradiction with the GDD or lore is found, or each is covered by an open placeholder row. Otherwise revise or reject with reasons.

## Stop limit
One pass, no revision rounds. Stop after writing the report; do not edit any content file.


## Sent back by the program: your last run failed
The program checked every quote in your report work/T001/review/s004/critic_report.md against the file and line it cites. These did not match:
- FAIL  notes.md:20: file not found inside the project: 'Format: OBJ + MTL + PNG. No GLB, FBX or rig file in the pack'
- FAIL  notes.md:21: file not found inside the project: 'Import into Unreal: not tested (no Unreal here). 3D render: '
- FAIL  placeholders.csv:2: file not found inside the project: 'rigged humanoid townsperson character model; CC0 or CC-BY; F'
- FAIL  license.csv:2: file not found inside the project: 'CC0 (page licence link: https://creativecommons.org/publicdo'
- FAIL  license.csv:2: file not found inside the project: 'Licence is stated on the page only; the zip contains no lice'
- FAIL  license.csv:2: file not found inside the project: 'STATIC: page read 2026-12-14'
- 7 of 13 quotes verified
Open each cited file, find the exact text, and correct the line number or the quote. Write the whole report again to the same path (work/T001/review/s004/critic_report.md) with every quote checked.
Do not change a finding or your verdict because of this note; only fix what is named.
