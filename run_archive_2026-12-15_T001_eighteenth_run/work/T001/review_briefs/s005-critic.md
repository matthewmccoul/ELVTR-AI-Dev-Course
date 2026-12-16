# Brief s005-critic: check new beggar content against the GDD and lore
Version 1 | Task T001 | Step 5, box CR | Author: development-producer | Owner: development-critic

## Task
The task is a townsperson: the Beggar (AI NPC, loosely Good), with dialogue, model, animation, name and a simple backstory tied to the game. Check the NEW content for contradictions with the GDD and the accepted lore.

## Sources (read these)
- `08_Final_GDD_Extracted.txt` (esp. Watchers and Town Characters, Assessment Consequences, Runtime AI, Scope)
- `work/lore.md`

## Files to check
- `work/T001/content/beggar/identity.md`
- `work/T001/content/beggar/beggar_profile.json`
- `work/T001/content/beggar/beggar_strings.csv`
- `work/T001/content/beggar/beggar_style_row_proposal.md`
- `work/T001/content/beggar/notes.md`
- `work/T001/assets/beggar/manifest.csv`, `license.csv`, `notes.md`
- `work/T001/world/beggar_placement.md`, `beggar_placement.json`
- `work/placeholders.csv` (open rows BEG-MDL-001, BEG-ANM-001: stand-in model and idle clip; judge only whether their descriptions are honest and consistent with the manifest)
- Role briefs for context: `work/T001/briefs/s004-development-narrative-designer.md`, `s004-development-asset-curator.md`, `s004-development-world-designer.md`

Binary files (`.fbx`) cannot be read; do not try to open them.

## What to check
Contradictions with the GDD or lore: the beggar's role (coin requests, random rumors, rumor accuracy rising with liking, god-opinion remarks), alignment, one of three NPCs, no new mechanics invented, no invented lore beyond the surface premise (full-game dwarf story must not be revealed), consistency across files (name, backstory, location, string IDs), and strings' blanks filled from game state. Quote verbatim with file and line numbers.

## Output
Write exactly `work/T001/review/s005/critic_report.md`. Start with version, task ID, role, status, inputs read, evidence label (STATIC). List findings (quote, line, which GDD/lore line it conflicts with, severity), then a verdict. End with `STATUS: done | blocked | needs-revision`, `OUTPUTS:`, `ISSUES:`.

## Acceptance criteria
Verdict is accept only if there is no contradiction with the GDD or lore; otherwise revise, with every finding cited. Do not judge style (another reviewer does) or approve anything for the user.

## Stop limit
One pass; read-only on everything except your report. Stop after writing the report; do not rewrite content.


## Sent back by the program: your last run failed
The program checked every quote in your report work/T001/review/s005/critic_report.md against the file and line it cites. These did not match:
- FAIL  work/T001/content/beggar/beggar_profile.json:9: not found in those lines: 'AI NPC, loosely Good; asks for coin; gives rumors; linked to'
- FAIL  beggar_strings.csv:27: file not found inside the project: 'They say {evil_god} checks for you under his bed at night, {'
- FAIL  beggar_strings.csv:28: file not found inside the project: '{neutral_god} keeps its own counsel.'
- FAIL  beggar_strings.csv:25: file not found inside the project: "As for {good_god}, don't count on them to speak for you."
- FAIL  manifest.csv:2: file not found inside the project: 'Kenney CC0 survivor-type rigged model (not a beggar, cartoon'
- FAIL  license.csv:6: file not found inside the project: 'Which of the four skin PNGs this FBX uses is not verified'
- FAIL  placeholders.csv:3: file not found inside the project: 'not viewed in any viewer'
- FAIL  beggar_strings.csv:16: file not found inside the project: 'Mind the wet stairs down, {player_name}. The dark there does'
- FAIL  beggar_strings.csv:7: file not found inside the project: 'Pay it here, or pay the crew at the gate.'
- FAIL  beggar_strings.csv:3: file not found inside the project: "The crew's counting heads."
- 11 of 21 quotes verified
Open each cited file, find the exact text, and correct the line number or the quote. Write the whole report again to the same path (work/T001/review/s005/critic_report.md) with every quote checked.
Do not change a finding or your verdict because of this note; only fix what is named.
