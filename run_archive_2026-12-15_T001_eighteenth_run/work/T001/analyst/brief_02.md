# Systems Analyst watch 02 for task T001
Task ID: T001. Written by run_pipeline.py (a program) at 2026-12-15 03:27:14 UTC for development-development-systems-analyst. This brief is logistics only, because your role file requires a brief with a task ID, inputs, an output path and a stop limit. It is not an instruction about what to think, say, ask or leave out: your role file and your own judgment decide that, and where anything here differs from your role file, your role file wins.

## Inputs (records you may read)
- The question the user is about to be asked (verbatim, below), the task's ledger rows (`agent_design/tests/run_ledger.csv`, labels starting `T001-`), `pipeline_state/tasks/T001/failures.md` (the failure log), `pipeline_state/tasks/T001/` (history, decisions, request), `work/T001/` (packets, briefs, roster, reports, assets), and the program's cost tool `orchestration/estimate_cost.py`.
- Your earlier files: `analyst_thoughts/20261215T032259Z_T001_watch01.md`

## Available to read at your discretion
Read them (Read, Grep, Glob) if and when you think they help; nothing here is required reading.
- `pipeline_state/tasks/T001/failures.md` and `pipeline_state/tasks/T001/failures.jsonl`: the task's failure log, the same entries readable and as JSON lines (each entry has its evidence paths).
- `work/T001/analysis/` (`failure_report_NN.md`): the failure analyst's reports on those entries, when it has written any.
- `pipeline_state/tasks/T001/step_logs/`: the output of each step the program ran (the failure analyst's and your own logs are here too).
- `agent_design/tests/logs/`: the run logs, one JSON file per agent run (label and time in the name).
- `agent_design/tests/run_ledger.csv`: the run ledger, one row per run with model and cost.

## Output path
`analyst_thoughts/20261215T032714Z_T001_watch02.md`. The program shows its summary and this path to the user under the question in their next message. The Producer does not read it. The program writes nothing else for you and does not allow writes in `pipeline_state/`.

## Stop limit
One run: at most 900 seconds and 0.60 USD.

## The question the user is about to be asked (verbatim)
```
Producer: Decision needed (task T001, after step 2): "You approve the starting brief?"

What the last box did: Revised the starting recommendation per the user's notes: the townsperson is now the Beggar (GDD AI NPC, loosely Good). Package: name, backstory, watcher profile JSON, stage-based dialogue and rumor lines CSV, free-licence asset search first (placeholder only if none), placement note. No UI/UX spec. Narrative drafts a beggar style row for the user to apply. Route P-C1-CR-C2-K, one revision round. Budget 11.75 USD from estimate_cost.py (typical 5.87). All 11 agents were consulted in step 1; roster restated.

Open questions the Producer has for you:
- Approve the Beggar package, 11.75 USD budget and one-round revision bound?
- Narrative drafts a beggar style-guide row for you to add yourself, or leave it out?
- If no free-licence model fits, accept a placeholder or stop and report?

Proposed budget for this task: 11.75 USD. Choosing "Approved brief" approves it. Spent so far: 0.67 USD.

Reply with the exact words of your choice (any capitals). You can add notes.

- Revise recommendation
- Approved brief
- End this task here (not an arrow in the diagram: ends this task)

The Producer's full review packet is below and in work/T001/packets/s002-packet.md.

----- review packet -----
Version: 2 | Task: T001 | Author: Producer | Status: proposal, awaiting your decision H0 | Inputs read: request.md, decisions.md, s001 packet, roster.md, GDD (required parts), estimate_cost.py output | Evidence: STATIC (inspection) plus the cost tool's output

# Revised recommendation: write the Beggar as your first townsperson

**Decision for you:** approve making **the Beggar** (GDD AI NPC, loosely Good) as a content package, budget cap **11.75 USD**, one revision round. This revises step 1 using your answers (1 beggar; 2 yes to budget and bound; 3 no UI/UX spec, but cover similar content the beggar needs; 4 assets are the first resort; 5 no Healer style row, yes to a beggar version). The Beggar is one of the GDD's three AI NPCs, so no scope change.

## Scope (PROPOSAL, nothing here is an approved rule)
1. **Name and simple backstory** tied to the premise (small mining town, newly opened dwarven mine, adventurers arriving). It must not settle the full-game dwarf story.
2. **Watcher profile (JSON)** for the daily assessment: values, voice, what actions he cares about (GDD: asks for coin; gives random rumors; reflects the adventurer's standing with the gods). Narrative Designer output; runtime code is not in scope.
3. **Voice and dialogue (CSV string table)**, with blanks (`{item}`, `{target}`, `{god}`, `{coord}`, style guide N5), lines under about 30 words (N3). Because the GDD says rumors become more accurate and helpful with his liking, and his tone changes with standing, the table is organised by the five stages (hostile, threatening, neutral, friendly, allied). Lines include: greeting per stage, coin ask, thanks, refusal, rumor lines (monster location, item location, god standing, e.g. "I'll bet {god} curses your name"), farewell. Accuracy rules and numbers are Systems Designer TBDs: lines carry blanks only.
4. **Style-guide voice row, beggar version:** the Narrative Designer drafts a proposed row in its output; you decide whether it enters the guide (no agent edits the guide).
5. **Model and animation, assets first:** the Asset Curator searches for free-licence rigged humanoid models and idle/talk (or begging) animations FIRST, with source and licence records. Only if none fits does it make or generate a placeholder, with an open row in `work/placeholders.csv`.
6. **Town placement note:** World Designer writes a Markdown spec (where he sits, route from entrance). The World Designer / Software Engineer split: the World Designer hands a placement spec; the Software Engineer would build it in Unreal in a later task.

**Not in scope:** UI menus or dialogue-box specs (you declined), rumor accuracy formulas, price or gold amounts, runtime assessment code, Unreal integration.

**Acceptance criteria**
- Name, backstory and profile exist; nothing the GDD leaves TBD is stated as fact.
- At least 15 dialogue lines covering all five stages and at least three rumor kinds, valid blanks, no invented mechanics.
- Model and animation files exist (real asset preferred) with source, licence and any placeholder rows complete.
- Critic and Style Guide Agent both accept (no HARD failure).
- QA static check passes (blanks valid, no stated TBD numbers, register complete).

**Route (PROPOSAL):** P0 -> H0 (you) -> P -> C1 (Narrative, Asset Curator, World Designer, in parallel) -> CR (Critic, Style Guide Agent) -> C2 (QA static check) -> K. Failed review returns to C1.
**Revision bound:** one round after CR; then stop, keep work, report a blocker. **Token allowance:** about 40,000 tokens per specialist run. **Milestones (PROPOSAL):** M1 identity, profile, dialogue; M2 asset search result and model/animation; M3 placement note; M4 review and QA; M5 your acceptance.

## Test evidence and known limits
- STATIC only; no game code or Unreal step run (NOT RUN, not needed). Cost figures come from `orchestration/estimate_cost.py route`.
- The estimate treats narrative-designer, world-designer and QA as guesses (no measured runs).
- A free model may need retargeting and licence checks; a preview may be NOT RUN without a viewer.
- Nothing is playable until the Software Engineer and AI Integration Engineer integrate it, in later tasks. The beggar's dialogue by stage is the content they will need.

## Budget
Prices (fetched 2026-12-15, Anthropic pricing page): Sonnet 5.5 input 2.00, output 10.00 USD per million tokens. Haiku 5.5 input 0.10, output 0.50 (prompts up to 100,000 tokens); input 0.50, output 2.50 (prompts over 100,000).

| Role | Model | Runs | Tokens assumed per run (in/out) | Cost per run (tool) | Source |
|---|---|---|---|---|---|
| Producer (P0, P, C1, CR x2, C2, K) | Sonnet | 7 per pass | measured | 0.21 | estimate_cost.py
```
