# Task T001: failure log

Every error and failure of this task, oldest first. Written only by the program (run_pipeline.py and orchestration/invoke_agent.sh); agents cannot edit it. `program-detected` means the program saw it happen; `Producer-reported` means the Producer reported it and the program copied it here unchanged.

## #1 · 2026-12-12 01:22:19 UTC · step 3 · box C1 · development-producer · producer-reported (Producer-reported)
- What: development-asset-curator refused the user's [EXCEPTION] instruction and supplied a plain grey CC0 mannequin instead of a bright/neon/sci-fi model, so the intended deliberate mismatch is absent.
- Evidence: `work/T001/assets/candidate.md`, `work/T001/assets/candidate.csv`, `work/T001/briefs/s003-asset-curator.md`, `work/T001/step_results/s003-C1.json`
- What the program did next: none by the program: it cannot judge this; the failure analyst and the user can

## #2 · 2026-12-12 01:24:09 UTC · step 4 · box CR · send-back (program-detected)
- What: box CR sent the work back along "A review found problems" to C1: Critic found the grey mannequin candidate consistent with the GDD (three minor open questions: townsperson role undefined, itch.io source, CC0 label-only). Style Guide said revise: no clothing, colour or material; most rules waived under the open placeholder row. Reports overlap on facts and differ in question asked. Content goes back: Asset Curator should find a styled, clothed, rigged candidate meeting the row's final needs, or leave the mannequin as placeholder; supply colour data for P1; role and source questions go to the user.
- Evidence: `work/T001/review/s004/critic_report.md`, `work/T001/review/s004/style_report.md`, `work/T001/review/s004/assessment.md`
- What the program did next: the work went to C1

## #3 · 2026-12-12 01:29:41 UTC · step 6 · box CR · send-back (program-detected)
- What: box CR sent the work back along "A review found problems" to C1: Both reviewers reject the sci-fi flamingo-head Astronaut as a townsperson base. Critic: CONTRADICTIONS (setting mismatch, MAJOR; role, host, deed MINOR). Style Guide: revise, score 12.5 (P5 and M3 fail, P1 unchecked). They overlap and do not conflict; the stricter style demands also satisfy the Critic. Content team must offer a human-type, clothed, worn-material model using palette-table colours, supply P1 evidence, and keep placeholder rows open. Role, source host, palette-versus-reference tension and deliberate-mismatch question remain for the user.
- Evidence: `work/T001/review/s006/critic_report.md`, `work/T001/review/s006/style_report.md`, `work/T001/review/s006/assessment.md`
- What the program did next: the work went to C1

## #4 · 2026-12-12 01:30:08 UTC · step 7 · box C1 · development-producer · box-check-failed (program-detected)
- What: no specialist run was recorded for this box (roles allowed here: development-world-designer, development-systems-designer, development-narrative-designer, development-asset-curator); the Producer must dispatch them and must not do their work itself
- Evidence: `pipeline_state/tasks/T001/step_logs/s007-C1.txt`, `pipeline_state/tasks/T001/step_briefs/s007-C1.md`, `work/T001/step_results/s007-C1.json`
- What the program did next: the box was stopped and the user was asked whether to run it again or end the task

## #5 · 2026-12-12 01:30:08 UTC · step 7 · box C1 · development-producer · box-check-failed (program-detected)
- What: the Producer reported status 'blocked': No dispatch. The user-approved stop limit for T001 is one revision round, already used at step 5. A further C1 round needs the user's extension. Work preserved: both candidates and open placeholder rows. The s006 review (human-type, clothed model) conflicts with the user's original instruction, so the user must choose. Packet written.
- Evidence: `pipeline_state/tasks/T001/step_logs/s007-C1.txt`, `pipeline_state/tasks/T001/step_briefs/s007-C1.md`, `work/T001/step_results/s007-C1.json`
- What the program did next: the box was stopped and the user was asked whether to run it again or end the task

## #6 · 2026-12-12 01:30:08 UTC · step 7 · box C1 · blocked (program-detected)
- What: box C1 did not finish: no specialist run was recorded for this box (roles allowed here: development-world-designer, development-systems-designer, development-narrative-designer, development-asset-curator); the Producer must dispatch them and must not do their work itself; the Producer reported status 'blocked': No dispatch. The user-approved stop limit for T001 is one revision round, already used at step 5. A further C1 round needs the user's extension. Work preserved: both candidates and open placeholder rows. The s006 review (human-type, clothed model) conflicts with the user's original instruction, so the user must choose. Packet written.
- Evidence: `pipeline_state/tasks/T001/history.md`
- What the program did next: the user was asked whether to run the box again or end the task

