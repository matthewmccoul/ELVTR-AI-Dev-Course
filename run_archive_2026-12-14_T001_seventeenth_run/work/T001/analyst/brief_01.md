# Systems Analyst watch 01 for task T001
Task ID: T001. Written by run_pipeline.py (a program) at 2026-12-14 23:15:20 UTC for development-development-systems-analyst. This brief is logistics only, because your role file requires a brief with a task ID, inputs, an output path and a stop limit. It is not an instruction about what to think, say, ask or leave out: your role file and your own judgment decide that, and where anything here differs from your role file, your role file wins.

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
`analyst_thoughts/20261214T231520Z_T001_watch01.md`. The program shows its summary and this path to the user under the question in their next message. The Producer does not read it. The program writes nothing else for you and does not allow writes in `pipeline_state/`.

## Stop limit
One run: at most 900 seconds and 0.60 USD.

## The question the user is about to be asked (verbatim)
```
Producer: Decision needed (task T001, after step 1): "You approve the starting brief?"

What the last box did: Recommended building the GDD's non-AI Healer as the townsperson: Narrative writes name, backstory and dialog CSV; Asset Curator sources model and animation with licence records; World Designer writes a placement entry; Critic, Style Guide and QA check. Unreal import is NOT RUN. All eleven agents consulted (nine agreed, World Designer, Narrative Designer and Asset Curator were given jobs). Proposed budget 12.30 USD with two revision rounds.

Open questions the Producer has for you:
- Which townsperson: the Healer (recommended), another GDD character, or a new one?
- Approve budget 12.30 USD and two revision rounds?

Proposed budget for this task: 12.30 USD. Choosing "Approved brief" approves it. Spent so far: 0.41 USD.

Reply with the exact words of your choice (any capitals). You can add notes.

- Revise recommendation
- Approved brief
- End this task here (not an arrow in the diagram: ends this task)

The Producer's full review packet is below and in work/T001/packets/s001-packet.md.

----- review packet -----
Version: v1 | Task: T001 | Author: development-producer | Status: awaiting user decision H0 | Inputs read: request.md, decisions.md, GDD, 03_DEVELOPMENT_WORKFLOW.mmd, work/lore.md (empty), style guide section 5-6, estimate_cost.py output, 11 consultation replies | Evidence: STATIC / SIMULATED (nothing run yet)

# Recommended starting task (PROPOSAL until you approve)

**Decision first:** build the **Healer** as the townsperson. Reason: the GDD already defines the Healer as a town character, and it is not an AI watcher ("heals anyone, regardless of standing"). So no new rules, no assessor and no code are needed, and the work stays inside the approved scope. Alternatives: Beggar or Shopkeeper (both AI watchers, which pulls in the AI Integration Engineer and a watcher profile JSON), the Seer (not AI), or a brand-new townsperson (outside the GDD's named cast; needs your scope approval).

## Scope and outputs (all in `work/T001/`, label PROPOSAL)
| Piece | Owner | Output |
|---|---|---|
| Name, simple backstory tied to the mine's opening and the town's arrival (demo premise only, no full-game reveals), voice | Narrative Designer | `work/T001/content/healer_profile.md` |
| Dialog: greeting, services (heal, revive), farewell, a few idle lines; blanks `{price}`, `{revive_price}`; under 30 words per line; no mention of standing; no stated revival odds (TBD in GDD) | Narrative Designer | `work/T001/content/healer_strings.csv` |
| Model and idle/talk animation: sourced from free/owned collections with licence records; stand-ins logged in `work/placeholders.csv` | Asset Curator | `work/T001/assets/` plus source/licence CSV |
| Town placement entry: stable ID, position, access route, QA checks (Unreal placement NOT RUN) | World Designer | `work/T001/content/healer_placement.md` |
| Check against GDD/lore and style guide | Critic, Style Guide Agent | `work/T001/reviews/` |
| Check files against spec; every blank has a game-state source | QA Tester | `work/T001/qa/results.csv` |

**World Designer / Software Engineer split (PROPOSAL):** the World Designer writes the placement spec; the Software Engineer would later import and place it in Unreal. That second half is out of this task, because no agent has Unreal access.

## Sequence
P (brief) -> C1 Narrative + World + Asset Curator (Narrative first, so the Curator can match tone) -> CR Critic and Style Guide -> C2 QA -> your acceptance (C3) -> catalogue K.

## Acceptance criteria
1. Name, backstory (under 150 words), 8 to 15 dialog lines with string IDs, model and animation files or logged placeholders, and a placement entry all exist.
2. Critic: no GDD or lore contradiction. Style Guide Agent: verdict accept (rules N1-N6, A1).
3. Every asset has a source and licence record; each placeholder has an open row.
4. QA confirms files and blanks. The Unreal import is labelled NOT RUN.

## Stop limit
One revision round after CR, one after QA. At that bound: stop, keep the work, report a blocker to you.

## Milestones (PROPOSAL)
M1 text content (Narrative); M2 assets and placement; M3 reviews pass; M4 QA and your review.

# Test evidence and known limits
- Nothing is built or run in this box. The consultations are SIMULATED reasoning by each agent (11 runs, about 0.07 USD in total).
- No agent has Unreal access, so the model's import, rigging in-engine and playback cannot be verified here: NOT RUN until your machine does it. Animations are checked as files only.
- Healer prices and revival odds are GDD TBDs and stay as blanks.
- The Analyst noted that the Critic and Style Guide roles are on the roster, so they need no confirmation from you. I added output paths and a stop limit above.
- The QA cost figure in the budget is a guess (no measured QA run yet).

# Open placeholders
None open now. Expect the Asset Curator to open rows for any stand-in model or animation. Each packet will list them.

# Budget
Tool output (`orchestration/estimate_cost.py route P0 P C1:narrative-designer C1:asset-curator CR C2:qa-tester K --rounds 1`): typical total 6.15 USD; proposed budget = 2 x = **12.30 USD**. The tool's route counts one revision round, and the World Designer run is not in it (it adds about 0.04 USD).
Per-dispatch prices used: Sonnet in 2.00 / out 10.00 per million tokens; Haiku in 0.10 / out 0.50 (prompts up to 100,000 tokens), in 0.50 / out 2.50 (over 100,000). Source: the pricing page in the brief; costs per run are measured averages from the ledgers.

| Role | Model | Runs | Measured avg USD | Subtotal USD | Haiku cost if prompt over 100k tokens |
|---|---|---|---|---|---|
| Producer | Sonnet | about 14 | 0.21 | 2.94 | n/a |
| Systems Analyst (before each choice) | Haiku | about 14 | 0.03 | 0.42 | about 5x if over 100k |
| Narrative Designer | Haiku | 1 + revisions | 0.04 (assumed, as the Curator) | 0.08 | about 0.20 |
| Asset Curator | Haiku | 4 | 
```
