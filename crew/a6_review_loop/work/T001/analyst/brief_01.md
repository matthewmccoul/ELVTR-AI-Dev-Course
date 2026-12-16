# Systems Analyst watch 01 for task T001
Task ID: T001. Written by run_pipeline.py (a program) at 2026-12-15 05:48:13 UTC for development-development-systems-analyst. This brief is logistics only, because your role file requires a brief with a task ID, inputs, an output path and a stop limit. It is not an instruction about what to think, say, ask or leave out: your role file and your own judgment decide that, and where anything here differs from your role file, your role file wins.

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
`analyst_thoughts/20261215T054813Z_T001_watch01.md`. The program shows its summary and this path to the user under the question in their next message. The Producer does not read it. The program writes nothing else for you and does not allow writes in `pipeline_state/`.

## Stop limit
One run: at most 900 seconds and 0.60 USD.

## The question the user is about to be asked (verbatim)
```
Producer: Decision needed (task T001, after step 1): "You approve the starting brief?"

What the last box did: Recommend the Beggar as the townsperson: identity, backstory, five-stage dialogue CSV, model and idle animation. Narrative Designer and Asset Curator create; Critic, Style Guide and a bounded static QA review. The Asset Curator gets the user's [EXCEPTION]: no placeholder, generate with the 3D tools if no free model fits. All eleven agents were consulted; five are benched. Proposed budget 12.89 USD, one revision round.

Open questions the Producer has for you:
- Is the Beggar the townsperson you want, or another (Shopkeeper, Seer, Healer)?
- May the Asset Curator use your Meshy account and credits if no free model is acceptable?
- Confirm one revision round and the 12.89 USD budget.
- Do you want a portrait or an Unreal import now (default no)?

Proposed budget for this task: 12.89 USD. Choosing "Approved brief" approves it. Spent so far: 0.45 USD.

Reply with the exact words of your choice (any capitals). You can add notes.

- Revise recommendation
- Approved brief
- End this task here (not an arrow in the diagram: ends this task)

The Producer's full review packet is below and in work/T001/packets/s001-packet.md.

----- review packet -----
Version: 1 | Task: T001 | Author: Producer | Status: PROPOSAL awaiting the user (H0) | Inputs read: request.md, decisions.md, GDD, workflow, Asset Curator role file, style guide headings, lore.md (empty), estimate_cost output, 11 consultation replies | Evidence: STATIC (plans), EXECUTED (estimate_cost.py, consult_batch.sh)

# T001 starting brief: one townsperson, the Beggar

## Recommendation (decision first)
Build **the Beggar** as the townsperson: name, short backstory, authored dialogue, a 3D model and a looping idle animation. Reason: the GDD defines him (AI NPC, loosely Good, wheedling, asks for coin, passes rumors), so voice and tone are checkable, and he needs no new rules. The alternatives are the Shopkeeper, Seer or Healer; this is your choice (see Decisions needed).

## Plan (PROPOSAL, not approved)
Route: P0, P, C1 (Narrative Designer and Asset Curator in parallel), CR (Critic and Style Guide), C2 (QA static checks), K. One revision round.

| Owner | Output (under `work/T001/`) |
|---|---|
| Narrative Designer | `beggar/identity.md`: name, 2-4 sentence backstory using the surface premise only (no dwarf-colonist secret), voice notes, physical description for the model. `beggar/lines.csv`: greeting, ask-for-coin, rumor, farewell, for each of the five favor stages (hostile to allied); lines under 30 words, `{blanks}` per style guide N5. Lines avoid promising rumor accuracy or favor effects (those rules are TBD). |
| Asset Curator | Step 1: search for free CC0 or CC-BY rigged humanoid models, with licence record. **[EXCEPTION] passed verbatim:** if no acceptable model is found, a placeholder is NOT acceptable; use the 3D generating tools named in its instructions (the 3D character pipeline, and Meshy where the user's account allows). Deliverables: `.glb` with skin and looping idle animation, preview renders (viewing guide), manifest and licence CSV. |
| Critic and Style Guide | Check lines against the GDD and style guide sections 6, 7, and the model renders against sections 1, 4, 5. |
| QA Tester | One bounded static run: files exist, CSV columns and length rules, licence record complete, GLB has skin and animation. In-engine playback is NOT RUN. |

Map jobs: no World Designer / Software Engineer split is needed; no map or Unreal import is in scope.

**Acceptance criteria:** all listed files exist; Critic and Style Guide return no unresolved findings; licence recorded for the model (or "generated by the project" with script path); idle loop present; the model is a real attempt at the final asset, not a labelled stand-in.
**Stop limit:** one revision round. At the bound, stop, keep the work, report a blocker. Failed model generation is reported to you, not retried indefinitely.

## Open placeholders
None open now. Note: your [EXCEPTION] says a placeholder is not acceptable, so the Asset Curator's own "generated models are placeholders" rule will conflict. I will tell it to follow your order and, if it still has to register a row, I will ask you here whether to keep it.

## Budget
Prices: Sonnet 2.00 in / 10.00 out per million tokens; Haiku 0.10 / 0.50 (up to 100,000-token prompts) and 0.50 / 2.50 (over). Source: pricing page fetched 2026-12-15 (brief). Counts come from `orchestration/estimate_cost.py route P0 P C1:narrative-designer,asset-curator CR C2 K --rounds 1` (measured per-run averages from earlier ledgers, not token guesses).

| Role | Model | Runs | Per run (USD, measured) | Subtotal |
|---|---|---|---|---|
| Producer | Sonnet | 6 (P0, P, C1, CR x2, C2, K, plus one read-of-reviews; x2 for the revision round) | 0.21 | about 2.94 |
| Narrative Designer | Haiku | 2 | 0.03 (4 runs measured) | 0.06 |
| Asset Curator | Haiku | 2 | 0.04 (20 measured) | 0.08 |
| Critic | Sonnet | 2 | 0.30 | 0.60 |
| Style Guide | Sonnet | 2 | 0.34 | 0.68 |
| QA Tester (own row) | Sonnet | 2 | 0.26 (1 measured) | 0.52 |
| Systems Analyst watch | Haiku | 12 | 0.03 | 0.36 |
| Consultations | Haiku | 11 | 0.01 | 0.11 |
| Failure analyst | Sonnet | 1 | 0.52 | 0.52 |
| World Designer, Software Engineer (tool's route includes them in C2) | Haiku, Sonnet | 2 each | 0.02, 0.35 guess | 0.74 (I plan to bench them, so this is reserve) |

Haiku cost at both tiers: the measured per-run averages are for prompts under 100,000 tokens. If a Haiku run passed 100,000 tokens, input and output would cost five times as much, which could multiply a 0.04 run to about 0.20.
Tool estimate: 6.45 USD typical. **Proposed budget: 12.89 USD** (twice the estimate, as the tool prints; my own plan should come in well under, since five roles are benched). Meshy credits and any other outside spending are separate and need your say.

## Roster
- Systems Designer: BENCHED. Consulted; no rul
```
