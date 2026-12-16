# Brief s007-style-guide: re-score revised beggar content against the style guide
Version 1 | Task T001 | Step 7, box CR (round 2) | Author: development-producer | Owner: development-style-guide

## Task
The task is a townsperson: the Beggar (AI NPC, loosely Good), with dialogue, model, animation, name and backstory. The content was revised after review round 1. Score the NEW content for style only, and say whether round 1 items were fixed.

## Sources (read these)
- `work/inputs/style_guide.md` (use section 10 for placeholder allowance)
- `work/placeholders.csv`: register of stand-in assets. Open rows BEG-MDL-001 (`.../Model/characterMedium.fbx`) and BEG-ANM-001 (`.../Animations/idle.fbx`) match the candidate's asset files; give them the section 10 allowance rather than failing them as final art, and say what a real asset needs.

## Previous round (read first)
- Your previous report: `work/T001/review/s005/style_report.md`
- The assessment that followed it: `work/T001/review/s005/assessment.md`
State for each earlier partial item (N3, I4, P5, and the optional wording note): fixed, partly fixed, or still open.

## Files to check
- `work/T001/content/beggar/identity.md`
- `work/T001/content/beggar/beggar_profile.json`
- `work/T001/content/beggar/beggar_strings.csv`
- `work/T001/content/beggar/notes.md`
- `work/T001/content/beggar/beggar_style_row_proposal.md`
- `work/T001/content/beggar/rumor_rule_proposal.md` (a PROPOSAL)
- `work/T001/assets/beggar/manifest.csv`, `work/T001/assets/beggar/notes.md`
- `work/T001/assets/beggar/files/kenney_animated_characters_1/Model/characterMedium.fbx` and `.../Animations/idle.fbx` (binary: judge via manifest and notes, do not open)
- `work/T001/world/beggar_placement.md`, `beggar_placement.json`

## Output
Write exactly `work/T001/review/s007/style_report.md`. Start with version, task ID, role, status, inputs read, evidence label (STATIC). Give scores per guide criterion with reasons and line-numbered quotes, then a verdict: accept, revise or reject. End with `STATUS: done | blocked | needs-revision`, `OUTPUTS:`, `ISSUES:`.

## Acceptance criteria
Verdict is accept only if all new text and asset records meet the guide (placeholders per section 10). Otherwise revise or reject, stating what must change. Judge style only; GDD/lore contradictions belong to the Critic. You approve nothing for the user.

## Stop limit
One pass; read-only except your report. Stop after writing the report.
