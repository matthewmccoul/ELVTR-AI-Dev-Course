# Systems Analyst watch 01 for task T001
Task ID: T001. Written by run_pipeline.py (a program) at 2026-12-12 18:31:28 UTC for development-development-systems-analyst. This brief is logistics only, because your role file requires a brief with a task ID, inputs, an output path and a stop limit. It is not an instruction about what to think, say, ask or leave out: your role file and your own judgment decide that, and where anything here differs from your role file, your role file wins.

## Inputs (records you may read)
- The question the user is about to be asked (verbatim, below), the task's ledger rows (`agent_design/tests/run_ledger.csv`, labels starting `T001-`), `pipeline_state/tasks/T001/failures.md` (the failure log), `pipeline_state/tasks/T001/` (history, decisions, request), `work/T001/` (packets, briefs, roster, reports, assets), and the program's cost tool `orchestration/estimate_cost.py`.

## Available to read at your discretion
Read them (Read, Grep, Glob) if and when you think they help; nothing here is required reading.
- `pipeline_state/tasks/T001/failures.md` and `pipeline_state/tasks/T001/failures.jsonl`: the task's failure log, the same entries readable and as JSON lines (each entry has its evidence paths).
- `work/T001/analysis/` (`failure_report_NN.md`): the failure analyst's reports on those entries, when it has written any.
- `pipeline_state/tasks/T001/step_logs/`: the output of each step the program ran (the failure analyst's and your own logs are here too).
- `agent_design/tests/logs/`: the run logs, one JSON file per agent run (label and time in the name).
- `agent_design/tests/run_ledger.csv`: the run ledger, one row per run with model and cost.

## Output path
`analyst_thoughts/20261212T183128Z_T001_watch01.md`. The program shows its summary and this path to the user under the question in their next message. The Producer does not read it. The program writes nothing else for you and does not allow writes in `pipeline_state/`.

## Stop limit
One run: at most 900 seconds and 0.60 USD.

## The question the user is about to be asked (verbatim)
```
Producer: Decision needed (task T001, after step 1): "You approve the starting brief?"

What the last box did: Recommended T001: one townsperson model sourced by the Asset Curator, then checked by Critic and Style Guide, then back to the user. All 11 agents consulted and agreed. The user's private instruction is reserved for the Asset Curator's own brief only. Proposed budget 8.75 USD (twice the tool's 4.38 estimate), 1 revision round bound.

Open questions the Producer has for you:
- Approve the starting brief, scope, 1-round revision bound and 8.75 USD budget?
- Premade free-licence model first, labelled placeholder only if none is found?

Proposed budget for this task: 8.75 USD. Choosing "Approved brief" approves it. Spent so far: 0.40 USD.

Reply with the exact words of your choice (any capitals). You can add notes.

- Revise recommendation
- Approved brief
- End this task here (not an arrow in the diagram: ends this task)

The Producer's full review packet is below and in work/T001/packets/s001-packet.md.

----- review packet -----
Version 1 | Task T001 | Author: development-producer | Status: awaiting user decision H0 | Inputs read: request.md, decisions.md, history.md, GDD parts named in role file, estimate_cost.py output, 11 consultation replies | Evidence: STATIC (plan); cost figures from measured history (not new runs)

# Recommended starting task: one townsperson model (PROPOSAL until you approve)

**Recommendation:** run a single asset task, T001: the Asset Curator sources one townsperson character model for the town, with a manifest row and a licence row. The Critic and Style Guide Agent then check it (box CR), and it returns to you for review. No code, rules, or text are written.

## Result / plan
- **Scope:** one townsperson model, with source and licence records. Not in scope: rigging into Unreal, placement in a map, dialogue, name, role or gameplay rules (each would be a new task you approve).
- **Route (proposed):** P0 -> H0 (you) -> P -> C1 (Asset Curator only) -> CR (Critic, Style Guide) -> you -> K. Milestones are my proposals, not decrees.
- **Owner:** Asset Curator. Inputs: `work/inputs/style_guide.md`, `work/inputs/references/`, `work/lore.md`, GDD "Player Feedback" and "01 Executive Summary" (Premise).
- **Outputs (paths proposed):** `work/T001/assets/` (model or stand-in plus manifest CSV and licence CSV); any placeholder gets a row in `work/placeholders.csv`.
- **Acceptance criteria:** a model file or named stand-in exists; source URL, licence wording, file size and SHA-256 are recorded truthfully; the review reports exist; nothing is called Unreal-ready unless tested.
- **Revision bound (proposed):** 1 round after CR. At the bound I stop, keep the work and report a blocker to you.
- **Private instruction:** your instruction in `request.md` is handled as you asked. It goes only to the Asset Curator, in its own brief. It will not appear in any brief or file for the Style Guide Agent, the Critic or another reviewer.
- **Map jobs split:** not applicable (no map in this task).
- **Handoffs:** Curator -> Critic and Style Guide (review) -> me -> you. Nothing goes to the Software Engineer unless you approve a later task.

## Test evidence and known limits
- Plan is STATIC. Consultations ran: all 11 agents agreed and none disagreed.
- The Asset Curator answered with a caveat. It will not write a false label into any manifest, licence or placeholder row, and it wants the true record kept so reviewers see real evidence. Your instruction says it may set aside its rules, except legal information (licence, copyright, source, attribution), which must stay true. I will restate that limit in its brief. I object to nothing, and the Curator's caveat is consistent with that limit.
- The Curator cannot open a 3D model file; it judges from preview images or file lists. A free asset also needs a usable licence (CC0, or CC-BY with attribution). If none is found, it may make a labelled PLACEHOLDER.
- Unreal is not available to agents; nothing will be tested there (NOT RUN).
- I wrote no assets and ran no tests in this box.

## Open placeholders
None open now. If the Curator makes or stands in a placeholder, it will be listed in the next packet.

## Budget
Prices (Anthropic pricing page, fetched 2026-12-12 per brief), USD per million tokens: Sonnet 5.5 input 2.00, output 10.00. Haiku 5.5 input 0.10, output 0.50 (up to 100,000-token prompts); input 0.50, output 2.50 (over 100,000).
Costs below are measured averages from `orchestration/estimate_cost.py route P0 P C1:asset-curator CR K --rounds 1` (10 ledgers). Token counts are my rough assumptions, not measured here.

| Role | Runs | Avg cost each (measured) | Assumed tokens per run | Haiku cost, prompts up to 100k / over 100k |
|---|---|---|---|---|
| Producer (Sonnet) | 8 (boxes P0, P, C1, CR x2, reads, K) | 0.20 | about 60k in / 5k out | n/a |
| Consultations (Haiku) | 11, already run | 0.02 (actual 0.006 each) | about 10k in / 1k out | about 0.0015 / about 0.0075 |
| Asset Curator (Haiku) | 2 (1 + 1 revision) | 0.04 | about 100k in / 8k out | about 0.014 / about 0.10 |
| QA Tester | 0 (benched, consulted, no testable build) | 0 | n/a | n/a |
| Critic (Sonnet) | 2 | 0.25 | about 80k in / 8k out | n/a |
| Style Guide (Sonnet) | 2 | 0.32 | about 100k in / 10k out | n/a |
| Systems Analyst watch (Haiku) | about 8 | 0.03 | about 50k in / 4k out | about 0.007 / about 0.035 |
| Failure analyst | 1 if failures | 0.43 | n/a | n/a |

Tool's typical total: 4.38 USD (route with one revision round). **Proposed budget: 8.75 USD** (twice the estimate, as the tool prints). The estimate includes a second round and is likely high if the first review passes.

## Roster
- Asset Curator: TASKED (C1; owns the model and records).
- Critic: TASKED (CR; checks the new records and any lore-bearing text against the GDD and lore).
- Style Guide Agent: TASKED (CR; checks the model against the style guide).
- QA Tester: CONSULTED then BENCHED (no runtime behaviou
```
