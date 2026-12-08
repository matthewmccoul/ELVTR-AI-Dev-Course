# Brief s005-asset-curator (task T001, box C1, retry)
Version 1 · Author: development-producer · Owner: development-asset-curator · Status: ready

## Context
Your earlier run (brief `work/T001/briefs/s004-asset-curator.md`, which still applies, including its private part and its rule to keep that part out of every file you write) found and downloaded the townsperson candidate. The box failed only because the register row had created_task `T001-s004`; it must be `T001`. `work/placeholders.csv` does not exist now (the program undid the refused change). Do not redownload; the files are in place.

## Inputs
- `pipeline_state/tasks/T001/failures_recent.md`: the task's failure log; entries #2 and #3 are this error.
- `work/T001/briefs/s004-asset-curator.md`: earlier brief (still applies).
- `work/T001/assets/townsperson/notes.md`, `manifest.csv`, `licenses.csv`: your earlier outputs.
- `work/inputs/style_guide.md`: section 10, register rules.

## Do
1. Create `work/placeholders.csv` with header `asset_id,file,kind,why_placeholder,needed_for_final,created_task,created_date,status,resolution` and ONE row: asset_id `T001-townsperson-01`, file `work/T001/assets/townsperson/candidate_oga_tinyspaceman/tinyspaceman.zip`, kind `unapproved-free`, a neutral why_placeholder (free download not yet accepted by reviewers; OBJ format, no rig, no animation), needed_for_final (rigged humanoid townsperson, GLB or FBX, looping idle, CC0 or CC-BY recorded), **created_task `T001`**, created_date 2026-12-08, status `open`, empty resolution.
2. In `work/T001/assets/townsperson/notes.md` change the header line `Task: T001-s004 (...)` to `Task: T001` and keep everything else. Check manifest.csv and licenses.csv hold no `T001-s004` task value; fix if so.
3. Keep neutral wording only; no private wording in any file.

## Outputs (exact paths)
- `work/placeholders.csv`
- `work/T001/assets/townsperson/notes.md`
- `work/T001/assets/townsperson/manifest.csv`, `licenses.csv` (only if changed)

## Acceptance
Register has exactly one open row with created_task `T001`; notes header says Task: T001. Evidence label STATIC.

## Allowance and stop limit
About 5,000 tokens; cap 0.10 USD; one pass, at most 6 turns. End with STATUS, OUTPUTS, ISSUES.
