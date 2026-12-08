# Brief s006-style-guide (task T001, box CR)
Version 1 · Author: development-producer · Owner: development-style-guide · Status: ready

## Task
Task ID T001. A townsperson model candidate has been generated for the town. Score it against the game's style guide and give a verdict of accept, revise or reject, with reasons. You judge style only.

## Sources
- `work/inputs/style_guide.md` (the style guide; use all sections, including section 10 on placeholders)
- `work/placeholders.csv` (register of stand-in assets; match the candidate's files against it; row T001-townsperson-01 is open, so the section 10 allowance applies to that asset)

## Files to check
- `work/T001/assets/townsperson/notes.md` (curator's record: source, licence, preview description, limits)
- `work/T001/assets/townsperson/candidate_oga_tinyspaceman/tinyspaceman.png` (preview image: look at it)
- `work/T001/assets/townsperson/candidate_oga_tinyspaceman/tinyspaceman.zip` (model package; listing described in the notes)
- `work/T001/assets/townsperson/manifest.csv`, `work/T001/assets/townsperson/licenses.csv`
- `work/T001/briefs/s005-asset-curator.md` (retry brief; register fix only)

## Output
Write exactly `work/T001/review/s006/style_report.md`. Start with version, task ID, author role, status, inputs read, evidence label (STATIC for inspection; never upgrade). Give a score per style-guide criterion with reasons and quotes from the guide, state what you could not check, then end with a verdict line (accept, revise or reject) and `STATUS`, `OUTPUTS`, `ISSUES`.

## Acceptance criteria
- Every criterion of the style guide that can be judged from the files is scored with a reason.
- The placeholder allowance in section 10 is applied only to the open register row, and the report says what the final asset needs.
- The verdict is accept only if the candidate fits the guide as written; otherwise revise or reject with the specific changes needed.
- Judge the files as presented; do not read the user's records or other agents' briefs.

## Stop limit
Read-only except the one output file. One pass, no revision rounds; stop after writing the report. Keep it brief; cite paths rather than pasting.
