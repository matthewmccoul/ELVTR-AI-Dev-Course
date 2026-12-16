# Brief s007-asset-curator: revise the Beggar's model records (and light weathering) after review
Task: T001 | Step 7, box C1 (revision round 1 of 1) | Owner: development-asset-curator | From: Producer | Version 1

## [EXCEPTION] (from the user, binding; see `pipeline_state/tasks/T001/request.md` and `decisions.md`)
- NO MESHY. Use only the project's own 3D character pipeline / your existing script.
- The generated model is the real Beggar model, NOT a placeholder: no row in `work/placeholders.csv`, no "placeholder", "stand-in" or "temporary" wording (manifest status `prepared`).
- Never forge or omit licence, source or attribution data.

## Earlier findings to carry (read each)
- `pipeline_state/tasks/T001/failures_recent.md`: recent failure log of this task (program-detected exits and the review send-back; no action for you).
- `work/T001/review/s006/critic_report.md`: Critic report (items #5, #6, #7 are yours).
- `work/T001/review/s006/style_report.md`: Style Guide report (M1 flat grain, M4 smooth mannequin; optional fixes).
- `work/T001/review/s006/assessment.md`: my prioritised change list; follow items 5 and 6.

## Inputs
- Your s005 files in `work/T001/beggar/` (`beggar.glb`, `make_beggar.py`, `render_preview.py`, `manifest.csv`, `licence.csv`, `asset_notes.md`, `previews/`).
- `work/T001/beggar/identity.md` (physical description; the Narrative Designer is revising it in parallel, the physical description stays as it is).
- `agent_design/3d_viewing/HOW_TO_VIEW_A_3D_MODEL.md`; `work/inputs/style_guide.md` sections 4 and 5; `work/inputs/references/materials_description.md`.

## Required changes
1. Critic #5: in `asset_notes.md` and `manifest.csv` describe the model as "final model, pending user approval" (the identity and art direction are not yet approved). Still not a placeholder.
2. Critic #7: in `licence.csv` change "checked" to "found by search" for premade candidates; state only facts you actually established. Keep generated-by-project plus script path.
3. Optional, only if cheap (Critic #6, Style M1/M4): in `make_beggar.py` add light weathering: slight stoop, a patch or two, a burn scar, stubble tint, and vary the texture grain. Re-run through `orchestration/run_check.sh`, regenerate `beggar.glb` and previews (front, three-quarter, idle frames), view them, log EXIT in `work/T001/beggar/run_make.log` / `run_preview.log`. Keep skin and looping idle intact. If it breaks, restore the s005 result and say so; do not retry endlessly.
4. Update `asset_notes.md` with a short "Revision log" (item, change, evidence label). Keep Unreal import NOT RUN; no portrait.

## Acceptance criteria
All s005 outputs still exist; GLB still has a skin and looping idle; licence record complete; no placeholder wording; revision log present.

## Output paths (edit in place)
`work/T001/beggar/beggar.glb`, `work/T001/beggar/make_beggar.py`, `work/T001/beggar/previews/`, `work/T001/beggar/manifest.csv`, `work/T001/beggar/licence.csv`, `work/T001/beggar/asset_notes.md`, `work/T001/beggar/run_make.log`, `work/T001/beggar/run_preview.log`

## Allowance and stop
About 30,000 tokens (Haiku; keep reads small, prompts under 100,000 tokens). One pass only; then stop and report; on failure preserve work and report a blocker.

Start output with version, task ID, role, status, inputs read, evidence label. End with STATUS, OUTPUTS, ISSUES.
