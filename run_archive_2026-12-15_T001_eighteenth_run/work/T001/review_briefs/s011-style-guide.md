# Brief s011-style-guide: re-score revised beggar content against the style guide
Version 1 | Task T001 | Step 11, box CR (round 4) | Author: development-producer | Owner: development-style-guide

## Task
The task is a townsperson: the Beggar (AI NPC, loosely Good), with dialogue, model, animation, name and a simple backstory. The content was revised after review round 3. Score the NEW content against the style guide, with reasons and a verdict, and say whether the round 3 findings were fixed.

## Sources (read these)
- `work/inputs/style_guide.md` (the style guide; section 10 gives the allowance for placeholders)
- `work/placeholders.csv` (the register of assets that stand in for real ones; match the candidate's files against its open rows, for the beggar model and animation, and apply the section 10 allowance to them)

## Previous round (read first)
- Your previous report: `work/T001/review/s009/style_report.md`
- The assessment that followed it: `work/T001/review/s009/assessment.md`
State for each earlier finding (P5 skin/palette/render; I4 rumor safety; stale notes at assets/beggar/notes.md lines 71 and 75 and the section 10-11 numbering): fixed, partly fixed, or still open (with quote).

## Files to check
- `work/T001/content/beggar/identity.md`
- `work/T001/content/beggar/beggar_strings.csv`
- `work/T001/content/beggar/notes.md`
- `work/T001/content/beggar/rumor_rule_proposal.md` (a PROPOSAL, not an approved rule)
- `work/T001/assets/beggar/manifest.csv`, `work/T001/assets/beggar/license.csv`, `work/T001/assets/beggar/notes.md`
- `work/T001/assets/beggar/` (list the folder for any PNG skin, recoloured skin or render; images may be viewed to judge palette; `.fbx` cannot be read, do not open it)
- `work/T001/world/beggar_placement.md`
- Role briefs for context: `work/T001/briefs/s010-development-narrative-designer.md`, `s010-development-asset-curator.md`, `s010-development-world-designer.md`, `s010-development-systems-designer.md`

## What to check
Style only: the text rules (N, I), the presentation and palette rules (P), and placeholder honesty under section 10. Do not judge GDD or lore consistency (the Critic does). Say whether the stand-in model's skin is now confirmed and within the palette, whether a render exists (or is honestly marked NOT RUN), and whether the hidden-loot lines at beggar_strings.csv name only items the player has seen. Give each rule a pass, partial or fail with a verbatim, line-numbered quote.

## Output
Write exactly `work/T001/review/s011/style_report.md`. Start with version, task ID, role, status, inputs read, evidence label (STATIC). Give the per-rule scores, a total, the round 3 finding statuses, and a verdict of accept, revise or reject. End with `STATUS: done | blocked | needs-revision`, `OUTPUTS:`, `ISSUES:`.

## Acceptance criteria
Verdict is accept only if there is no HARD fail and no rule below the guide's pass level; otherwise revise (or reject), with every reason cited. Judge style only; approve nothing for the user.

## Stop limit
One pass; read-only on everything except your report. Stop after writing the report; do not rewrite content.
