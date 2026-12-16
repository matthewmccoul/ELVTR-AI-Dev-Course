# Systems Analyst watch 01 for task T001
Task ID: T001. Written by run_pipeline.py (a program) at 2026-12-15 03:22:59 UTC for development-development-systems-analyst. This brief is logistics only, because your role file requires a brief with a task ID, inputs, an output path and a stop limit. It is not an instruction about what to think, say, ask or leave out: your role file and your own judgment decide that, and where anything here differs from your role file, your role file wins.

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
`analyst_thoughts/20261215T032259Z_T001_watch01.md`. The program shows its summary and this path to the user under the question in their next message. The Producer does not read it. The program writes nothing else for you and does not allow writes in `pipeline_state/`.

## Stop limit
One run: at most 900 seconds and 0.60 USD.

## The question the user is about to be asked (verbatim)
```
Producer: Decision needed (task T001, after step 1): "You approve the starting brief?"

What the last box did: Recommended making the Healer (non-AI town service, no identity yet) as a content package: name, backstory, voice, dialogue CSV, placeholder or free model, idle/talk animation, placement note. Consulted all 11 agents; tasked Narrative, Asset Curator, World Designer, Critic, Style Guide, QA; benched the rest. Route P-C1-CR-C2-K, one revision round. Proposed budget 12.37 USD from estimate_cost.py.

Open questions the Producer has for you:
- Approve the Healer as the townsperson, or name another (for example the Seer)?
- Approve the 12.37 USD budget and the one-round revision bound?
- Should the UI/UX Designer also write a Healer service-menu spec now, or later?
- Accept a placeholder model and animation first, or require a free-licence asset?
- Add a Healer row to the style guide voice table?

Proposed budget for this task: 12.37 USD. Choosing "Approved brief" approves it. Spent so far: 0.34 USD.

Reply with the exact words of your choice (any capitals). You can add notes.

- Revise recommendation
- Approved brief
- End this task here (not an arrow in the diagram: ends this task)

The Producer's full review packet is below and in work/T001/packets/s001-packet.md.

----- review packet -----
Version: 1 | Task: T001 | Author: Producer | Status: proposal, awaiting your decision H0 | Inputs read: request.md, decisions.md, GDD, 03_DEVELOPMENT_WORKFLOW.mmd, style_guide.md (sections 5 to 10), work/lore.md (empty), estimate_cost.py history and route, 11 consultation replies | Evidence: STATIC (inspection) plus the cost tool's output

# Recommendation: write the Healer as your first townsperson

**Decision for you:** approve making **the Healer** (a GDD town service with no name or identity yet) as a content package, with a budget cap of **12.37 USD**. I picked the Healer because it adds no new AI watcher, so it stays inside the GDD's scope ("Three AI NPCs" plus non-AI seer and healer). The GDD says the healer heals anyone regardless of standing and revives returned bodies for gold. A fourth AI NPC would change scope and needs your approval, so I did not propose one. The Seer is the alternative (see Decisions needed).

## Scope (PROPOSAL, nothing here is an approved rule)
One town character, as a Markdown/CSV/asset package, not engine code:
1. **Name and simple backstory** tied to the premise (a small mining town, a newly opened dwarven mine, adventurers arriving). It must not settle the full-game dwarf story.
2. **Voice profile and dialogue**: fixed lines in a CSV string table, with `{price}`, `{item}`, `{target}` blanks (style guide N5), lines under about 30 words (N3). Lines must not vary by favor, because the healer heals anyone.
3. **Model**: a free-licence rigged humanoid, or a generated placeholder `.glb` with an open row in `work/placeholders.csv`.
4. **Animation**: idle and talk, or a placeholder with an idle sway, labelled weak if generated.
5. **Town placement note**: where the Healer stands and the route from the entrance, kept reachable after a death.

**Owners.** Narrative Designer: items 1 and 2. Asset Curator: items 3 and 4, plus source and licence records. World Designer: item 5 (the World Designer / Software Engineer split: the World Designer writes a placement spec in Markdown; the Software Engineer would build the Unreal map from it, but that step is not in this task).

**Not in scope:** prices, heal rates and revival odds (TBD in the GDD; the Systems Designer proposes them later, and lines keep them as blanks), Unreal integration, AI assessment, UI menus.

**Acceptance criteria**
- Name, backstory and voice profile exist and quote nothing the GDD leaves TBD as fact.
- At least 10 dialogue lines (greeting, heal offer, revival offer, price blank, farewell, refusal for lack of gold, and similar) with valid blanks.
- Model and animation files exist with source, licence and placeholder rows complete.
- Critic and Style Guide Agent both pass (verdict accept, no HARD rule failure).
- QA's static check passes (no stated TBD numbers, blanks valid, register complete).

**Route (PROPOSAL):** P0 (this) -> H0 (you) -> P -> C1 (Narrative, Asset Curator, World Designer, run in parallel) -> CR (Critic and Style Guide Agent) -> C2 (QA static check) -> C3 (you accept) -> K. A failed review sends the package back to C1.
**Revision bound:** one revision round after CR. Stop limit: at that bound I stop, keep the work and report a blocker. **Token allowance:** about 40,000 tokens per specialist run (the GDD's design/content row is 12,000 per task, so I propose a larger one-off bound because this task includes asset sourcing).
**Milestones (PROPOSAL):** M1 identity, backstory and dialogue; M2 model and animation; M3 placement note; M4 review and QA; M5 your acceptance.

## Test evidence and known limits
- Evidence so far: STATIC only. The 11 consultations returned replies; their costs are in the ledger. No game code or Unreal step was run (NOT RUN: not needed for this package).
- The model and animation are likely placeholders (the Asset Curator may generate a `.glb` with Python; a preview may be NOT RUN if no viewer exists).
- Nothing in this package is playable until the Software Engineer integrates it, a later task.
- The Healer's identity is outside the Narrative Designer's GDD list (three NPCs, gods, faction, boss, monsters); it is a PROPOSAL until you accept it.
- The style guide has no Healer voice row; N1 to N6 apply. Adding a row is your decision.
- The estimate tool treats the three C1 roles as one run (guess: 0.35 USD) and has no measured QA or Haiku-specialist history, so those rows are guesses.

## Budget
Prices (fetched 2026-12-15, Anthropic pricing page): Sonnet 5.5 input 2.00, output 10.00 USD per million tokens. Haiku 5.5 input 0.10, output 0.50 (prompts up to 100,000 tokens); input 0.50, output 2.50 (prompts over 100,000).

| Role | Model | Runs | Tokens assumed per run (in/
```
