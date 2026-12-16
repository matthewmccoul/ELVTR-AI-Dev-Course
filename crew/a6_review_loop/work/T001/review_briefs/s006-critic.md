# Brief s006-critic (task T001, step 6, box CR)
Author: development-producer. Reviewer: development-critic. Read-only review; write only the report path below.

## Task
Check the NEW townsperson content (the Beggar, GDD "Watchers and Town Characters": AI NPC, loosely Good) against the GDD and the accepted lore.

## Sources
- `08_Final_GDD_Extracted.txt` (GDD, final revision)
- `work/lore.md` (accepted lore)

## Files to check
- `work/T001/beggar/identity.md`
- `work/T001/beggar/lines.csv`
- `work/T001/beggar/narrative_notes.md`
- `work/T001/beggar/asset_notes.md`
- `work/T001/beggar/manifest.csv`
- `work/T001/beggar/licence.csv`
- `work/T001/packets/s005-packet.md`
- Task briefs for context: `work/T001/briefs/s005-narrative-designer.md`, `work/T001/briefs/s005-asset-curator.md`
- Visual (check for lore/GDD contradictions only; style is another reviewer's job): `work/T001/beggar/previews/front.png`, `side.png`, `back.png`, `threequarter.png`, `idle_frames.png`

## What to look for
- Contradictions with the GDD: Beggar role (asks for coin; random rumors on monsters/items/standing with gods; rumor accuracy rises with liking), alignment link to the Good god, relationship stages and 0-100 bands, demeanor/dialogue as the way daily changes show, no invented mechanics (the LLM does not invent mechanics), lines' blanks filled from game state.
- Contradictions with `work/lore.md` and the premise (remote mountain mining town, ancient dwarven mine; the dwarves' later-floor secret must not be revealed in the demo).
- Backstory consistent and "simple", tied to the game.
- Asset/licence record claims plausible and not contradicting the files.

## Output
Write exactly to `work/T001/review/s006/critic_report.md`. Give verbatim, line-numbered quotes for each finding, a severity, and the fix. End with a verdict: accept, revise or reject, and then the line `STATUS: done | blocked | needs-revision`.

## Acceptance criteria
Report covers every file listed; every finding quotes source line(s); verdict given (accept only if no contradiction remains).

## Stop limit
One pass; stop after writing the report. Do not rewrite the content, do not research outside the named sources. Token allowance about 15,000.


## Sent back by the program: your last run failed
The program checked every quote in your report work/T001/review/s006/critic_report.md against the file and line it cites. These did not match:
- FAIL  identity.md:18: file not found inside the project: 'crushed left leg'
- 31 of 32 quotes verified
Open each cited file, find the exact text, and correct the line number or the quote. Write the whole report again to the same path (work/T001/review/s006/critic_report.md) with every quote checked.
Do not change a finding or your verdict because of this note; only fix what is named.
