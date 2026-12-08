# Task T001: failure log (the newest 3 of 3 entries; the full log is failures.md)

Every error and failure of this task, oldest first. Written only by the program (run_pipeline.py and orchestration/invoke_agent.sh); agents cannot edit it. `program-detected` means the program saw it happen; `Producer-reported` means the Producer reported it and the program copied it here unchanged.

## #1 · 2026-12-08 08:50:23 UTC · step 1 · box P0 · development-producer · producer-reported (Producer-reported)
- What: Critic and Style Guide Agent consultations could not read work/T001/briefs/ (permission denied), so they answered without seeing the brief.
- Evidence: `work/T001/briefs/s001-consult-common.md`, `work/T001/step_results/s001-P0.json`
- What the program did next: none by the program: it cannot judge this; the failure analyst and the user can

## #2 · 2026-12-08 09:32:03 UTC · step 4 · box C1 · development-producer · box-check-failed (program-detected)
- What: placeholder T001-townsperson-01 has created_task 'T001-s004'; it must be T001
- Evidence: `pipeline_state/tasks/T001/step_logs/s004-C1.txt`, `pipeline_state/tasks/T001/step_briefs/s004-C1.md`, `work/T001/step_results/s004-C1.json`
- What the program did next: the box was stopped and the user was asked whether to run it again or end the task

## #3 · 2026-12-08 09:32:03 UTC · step 4 · box C1 · blocked (program-detected)
- What: box C1 did not finish: placeholder T001-townsperson-01 has created_task 'T001-s004'; it must be T001
- Evidence: `pipeline_state/tasks/T001/history.md`
- What the program did next: the user was asked whether to run the box again or end the task

