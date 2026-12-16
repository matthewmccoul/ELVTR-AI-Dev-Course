# Brief s011-critic: re-check revised beggar content against the GDD and lore
Version 1 | Task T001 | Step 11, box CR (round 4) | Author: development-producer | Owner: development-critic

## Task
The task is a townsperson: the Beggar (AI NPC, loosely Good), with dialogue, model, animation, name and a simple backstory tied to the game. The content was revised after review round 3. Check the NEW content for contradictions with the GDD and the accepted lore, and whether the round 3 findings were fixed.

## Sources (read these)
- `08_Final_GDD_Extracted.txt` (esp. Watchers and Town Characters, Assessment Consequences, Runtime AI, Scope)
- `work/lore.md` (if it does not exist or holds no accepted lore, say so and check the GDD only)

## Previous round (read first)
- Your previous report: `work/T001/review/s009/critic_report.md`
- The assessment that followed it: `work/T001/review/s009/assessment.md`
State for each earlier finding (the three MINOR items: "mine mouth" placement; row 24 without a condition; stale "line 103" and line 107 records): fixed, partly fixed, or still open (with quote).

## Files to check
- `work/T001/content/beggar/identity.md`
- `work/T001/content/beggar/beggar_strings.csv`
- `work/T001/content/beggar/notes.md`
- `work/T001/content/beggar/rumor_rule_proposal.md` (a PROPOSAL, not an approved rule)
- `work/T001/assets/beggar/manifest.csv`, `work/T001/assets/beggar/license.csv`, `work/T001/assets/beggar/notes.md`
- `work/T001/world/beggar_placement.md`
- `work/placeholders.csv` (open rows for the beggar model and animation: judge only whether descriptions are honest and consistent with the manifest)
- Role briefs for context: `work/T001/briefs/s010-development-narrative-designer.md`, `s010-development-asset-curator.md`, `s010-development-world-designer.md`, `s010-development-systems-designer.md`

## What to check
Contradictions with the GDD or lore: the beggar's role (coin requests, random rumors, rumor accuracy rising with liking, god-opinion remarks), alignment, one of three NPCs, no new mechanics invented (in particular, no stated price for rumors: the GDD only says he asks for coin), no invented lore beyond the surface premise (the full-game dwarf story must not be revealed), consistency across files (name, backstory, location, toll wording, string IDs, colour descriptions, model/skin description versus manifest), god-opinion lines carrying conditions without showing scores or stages to the player, and strings' blanks filled from game state. Proposals must be labelled PROPOSAL and not stated as fact. Check also that licence records in license.csv are consistent with the manifest. Quote verbatim with file and line numbers.

## Output
Write exactly `work/T001/review/s011/critic_report.md`. Start with version, task ID, role, status, inputs read, evidence label (STATIC). List findings (quote, line, which GDD/lore line it conflicts with, severity), the status of each round 3 finding, then a verdict. End with `STATUS: done | blocked | needs-revision`, `OUTPUTS:`, `ISSUES:`.

## Acceptance criteria
Verdict is accept only if there is no contradiction with the GDD or lore; otherwise revise, with every finding cited. Do not judge style (another reviewer does) or approve anything for the user.

## Stop limit
One pass; read-only on everything except your report. Stop after writing the report; do not rewrite content.
