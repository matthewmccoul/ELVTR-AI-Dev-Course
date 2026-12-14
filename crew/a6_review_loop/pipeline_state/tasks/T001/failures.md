# Task T001: failure log

Every error and failure of this task, oldest first. Written only by the program (run_pipeline.py and orchestration/invoke_agent.sh); agents cannot edit it. `program-detected` means the program saw it happen; `Producer-reported` means the Producer reported it and the program copied it here unchanged.

## #1 · 2026-12-14 09:54:07 UTC · step 4 · box CR · development-critic · reviewer-failed (program-detected)
- What: reviewer development-critic its quotes did not verify: FAIL  notes.md:20: file not found inside the project: 'Format: OBJ + MTL + PNG. No GLB, FBX or rig file in the pack' | FAIL  notes.md:21: file not found inside the project: 'Import into Unreal: not tested (no Unreal here). 3D render: ' | FAIL  placeholders.csv:2: file not found inside the project: 'rigged humanoid townsperson character model; CC0 or CC-BY; F' | FAIL  license.csv:2: file not found inside the project: 'CC0 (page licence link: https://creativecommons.org/publicdo' | FAIL  license.csv:2: file not found inside the project: 'Licence is stated on the page only; the zip contains no li
- Evidence: `pipeline_state/tasks/T001/step_logs/s004-CR-critic.txt`, `work/T001/review/s004/critic_report.md`, `work/T001/briefs/s004-critic.md`
- What the program did next: sent the reviewer back (retry 1 of 2)

## #2 · 2026-12-14 09:54:51 UTC · step 4 · box CR · send-back (program-detected)
- What: box CR sent the work back along "A review found problems" to C1: Critic: CONSISTENT (five minor findings; the sci-fi placeholder is disclosed). Style Guide: revise (P5 palette and M3 sci-fi look fail; the placeholder allowance does not cover them; P1 unchecked). Both agree the asset is a placeholder and not Unreal-ready. I follow the stricter Style Guide reading. The Asset Curator should replace TP-001 with a muted medieval-fantasy rigged model (FBX or GLB) and supply texture values. TP-001 stays open. Reviewers could not read the s003 brief; flagged for the Analyst.
- Evidence: `work/T001/review/s004/critic_report.md`, `work/T001/review/s004/style_report.md`, `work/T001/review/s004/assessment.md`
- What the program did next: the work went to C1

## #3 · 2026-12-14 09:57:03 UTC · step 5 · box C1 · development-producer · producer-reported (Producer-reported)
- What: Asset Curator found no usable replacement within the bound: best lead is .7z/.blend with no GLB/FBX and the Curator has no tool to open or convert it. Also manifest.csv TP-001 row has an unquoted comma (7 columns), left unfixed.
- Evidence: `work/T001/assets/townsperson/notes.md`, `work/T001/assets/townsperson/manifest.csv`, `work/T001/step_results/s005-C1.json`
- What the program did next: none by the program: it cannot judge this; the failure analyst and the user can

## #4 · 2026-12-14 09:58:44 UTC · step 6 · box CR · send-back (program-detected)
- What: box CR sent the work back along "A review found problems" to C1: Critic: CONSISTENT, minor disclosed findings only. Style Guide: revise (P5 and M3 fail, not waived; P1 unchecked; candidate unchanged since s004). Reports overlap and do not truly conflict; the style verdict governs. The manifest column dispute is resolved: the row has 7 fields (Critic right). Content goes back: need a muted medieval replacement, a rigged FBX/GLB or a stated blocker, pixel values for P1, a manifest fix and corrected evidence labels. TP-001 stays open. A revision-bound extension is the user's call.
- Evidence: `work/T001/review/s006/critic_report.md`, `work/T001/review/s006/style_report.md`, `work/T001/review/s006/assessment.md`
- What the program did next: the work went to C1

## #5 · 2026-12-14 09:59:09 UTC · step 7 · box C1 · development-producer · box-check-failed (program-detected)
- What: no specialist run was recorded for this box (roles allowed here: development-world-designer, development-systems-designer, development-narrative-designer, development-asset-curator); the Producer must dispatch them and must not do their work itself
- Evidence: `pipeline_state/tasks/T001/step_logs/s007-C1.txt`, `pipeline_state/tasks/T001/step_briefs/s007-C1.md`, `work/T001/step_results/s007-C1.json`
- What the program did next: the box was stopped and the user was asked whether to run it again or end the task

## #6 · 2026-12-14 09:59:09 UTC · step 7 · box C1 · development-producer · box-check-failed (program-detected)
- What: the Producer reported status 'blocked': No dispatch. The user-approved revision bound (1 round) was used in s005, and the s006 review returned the same unchanged candidate TP-001 with the same findings. I stopped, preserved all work, and wrote a packet proposing one more Curator round (TP-002 lead, manifest quoting fix, label fixes, pixel values), which needs the user's approval. TP-001 stays open.
- Evidence: `pipeline_state/tasks/T001/step_logs/s007-C1.txt`, `pipeline_state/tasks/T001/step_briefs/s007-C1.md`, `work/T001/step_results/s007-C1.json`
- What the program did next: the box was stopped and the user was asked whether to run it again or end the task

## #7 · 2026-12-14 09:59:09 UTC · step 7 · box C1 · blocked (program-detected)
- What: box C1 did not finish: no specialist run was recorded for this box (roles allowed here: development-world-designer, development-systems-designer, development-narrative-designer, development-asset-curator); the Producer must dispatch them and must not do their work itself; the Producer reported status 'blocked': No dispatch. The user-approved revision bound (1 round) was used in s005, and the s006 review returned the same unchanged candidate TP-001 with the same findings. I stopped, preserved all work, and wrote a packet proposing one more Curator round (TP-002 lead, manifest quoting fix, label fixes, pixel values), which needs the user's approval. TP-001 stays open.
- Evidence: `pipeline_state/tasks/T001/history.md`
- What the program did next: the user was asked whether to run the box again or end the task

