# Systems Analyst watch 03 for task T001
Task ID: T001. Written by run_pipeline.py (a program) at 2026-12-15 04:25:35 UTC for development-development-systems-analyst. This brief is logistics only, because your role file requires a brief with a task ID, inputs, an output path and a stop limit. It is not an instruction about what to think, say, ask or leave out: your role file and your own judgment decide that, and where anything here differs from your role file, your role file wins.

## Inputs (records you may read)
- The question the user is about to be asked (verbatim, below), the task's ledger rows (`agent_design/tests/run_ledger.csv`, labels starting `T001-`), `pipeline_state/tasks/T001/failures.md` (the failure log), `pipeline_state/tasks/T001/` (history, decisions, request), `work/T001/` (packets, briefs, roster, reports, assets), and the program's cost tool `orchestration/estimate_cost.py`.
- Your earlier files: `analyst_thoughts/20261215T032259Z_T001_watch01.md`, `analyst_thoughts/20261215T032714Z_T001_watch02.md`

## Available to read at your discretion
Read them (Read, Grep, Glob) if and when you think they help; nothing here is required reading.
- `pipeline_state/tasks/T001/failures.md` and `pipeline_state/tasks/T001/failures.jsonl`: the task's failure log, the same entries readable and as JSON lines (each entry has its evidence paths).
- `work/T001/analysis/` (`failure_report_NN.md`): the failure analyst's reports on those entries, when it has written any.
- `pipeline_state/tasks/T001/step_logs/`: the output of each step the program ran (the failure analyst's and your own logs are here too).
- `agent_design/tests/logs/`: the run logs, one JSON file per agent run (label and time in the name).
- `agent_design/tests/run_ledger.csv`: the run ledger, one row per run with model and cost.

## Output path
`analyst_thoughts/20261215T042535Z_T001_watch03.md`. The program shows its summary and this path to the user under the question in their next message. The Producer does not read it. The program writes nothing else for you and does not allow writes in `pipeline_state/`.

## Stop limit
One run: at most 900 seconds and 0.60 USD.

## The question the user is about to be asked (verbatim)
```
Producer: The loop "A review found problems" out of box CR ("Critic and Style Guide Agent: check new content") has already run 2 times in task T001, which is its limit, and the Producer wants to send it round again.

What the last box did: Critic: CONSISTENT, three MINOR items (crew location wording, row 24 condition, stale records). Style Guide: revise, score 88; P5 skin unconfirmed and no render. Priority: Asset Curator settles the skin via render, recolour or replacement; then Narrative fixes the crew location and row 24; then World, Systems, Narrative and Asset Curator fix stale records. User decisions stay open.
Report from development-critic: work/T001/review/s009/critic_report.md
Report from development-style-guide: work/T001/review/s009/style_report.md
Producer's assessment: work/T001/review/s009/assessment.md

Reply with the exact words of your choice (the arrows are from the diagram):

- Reviews pass
- A review found problems
- Revise (write your changes after it, in your own words, for example `engage revise tell the Asset Curator ...`: the Producer drafts a new brief that includes your words as they are and asks you again; nothing runs until you approve it)
- End this task here (not an arrow in the diagram: ends this task)

Failure analyst: working on the new failure-log entries #1 to #5 while you read this. Its report will be under the question in your next message, and in work/T001/analysis/ when it is done. The question above does not wait for it.
```
