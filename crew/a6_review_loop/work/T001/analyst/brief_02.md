# Systems Analyst watch 02 for task T001
Task ID: T001. Written by run_pipeline.py (a program) at 2026-12-15 06:33:17 UTC for development-development-systems-analyst. This brief is logistics only, because your role file requires a brief with a task ID, inputs, an output path and a stop limit. It is not an instruction about what to think, say, ask or leave out: your role file and your own judgment decide that, and where anything here differs from your role file, your role file wins.

## Inputs (records you may read)
- The question the user is about to be asked (verbatim, below), the task's ledger rows (`agent_design/tests/run_ledger.csv`, labels starting `T001-`), `pipeline_state/tasks/T001/failures.md` (the failure log), `pipeline_state/tasks/T001/` (history, decisions, request), `work/T001/` (packets, briefs, roster, reports, assets), and the program's cost tool `orchestration/estimate_cost.py`.
- Your earlier files: `analyst_thoughts/20261215T054813Z_T001_watch01.md`

## Available to read at your discretion
Read them (Read, Grep, Glob) if and when you think they help; nothing here is required reading.
- `pipeline_state/tasks/T001/failures.md` and `pipeline_state/tasks/T001/failures.jsonl`: the task's failure log, the same entries readable and as JSON lines (each entry has its evidence paths).
- `work/T001/analysis/` (`failure_report_NN.md`): the failure analyst's reports on those entries, when it has written any.
- `pipeline_state/tasks/T001/step_logs/`: the output of each step the program ran (the failure analyst's and your own logs are here too).
- `agent_design/tests/logs/`: the run logs, one JSON file per agent run (label and time in the name).
- `agent_design/tests/run_ledger.csv`: the run ledger, one row per run with model and cost.

## Output path
`analyst_thoughts/20261215T063317Z_T001_watch02.md`. The program shows its summary and this path to the user under the question in their next message. The Producer does not read it. The program writes nothing else for you and does not allow writes in `pipeline_state/`.

## Stop limit
One run: at most 900 seconds and 0.60 USD.

## The question the user is about to be asked (verbatim)
```
Producer: Decision needed (task T001, after step 2): "You approve the starting brief?"

What the last box did: Revised the starting brief as the user asked. The Asset Curator rule now says: the model is either an acceptable premade model or a generated model accepted as the real final Beggar; a generated model is NOT a placeholder and gets no placeholder row; no premade model is acceptable as a placeholder. Route, Beggar, roster, one revision round and 12.89 USD budget unchanged. Unanswered step-1 questions remain open.

Open questions the Producer has for you:
- Approve the Beggar as the townsperson, or name another (Shopkeeper, Seer, Healer)?
- May the Asset Curator use your Meshy account and credits (generation now counts as final)?
- Confirm one revision round and the 12.89 USD budget.
- Portrait or Unreal import now (default no)?

Proposed budget for this task: 12.89 USD. Choosing "Approved brief" approves it. Spent so far: 0.73 USD.

Reply with the exact words of your choice (any capitals). You can add notes.

- Revise recommendation
- Approved brief
- End this task here (not an arrow in the diagram: ends this task)

The Producer's full review packet is below and in work/T001/packets/s002-packet.md.

----- review packet -----
Version: 2 | Task: T001 | Author: Producer | Status: PROPOSAL awaiting the user (H0) | Inputs read: request.md, decisions.md, next_engaged/s001-01-NEXT.md, work/T001/packets/s001-packet.md, GDD, step brief s002-P0 | Evidence: STATIC (plans); budget figures carried over from version 1 (EXECUTED estimate_cost.py run in step 1, not re-run)

# T001 starting brief, revised: one townsperson, the Beggar

## What changed since version 1 (your revision)
You told me to edit the brief so the Asset Curator is told the generated model is NOT a placeholder, and that no premade model is acceptable as a placeholder. Done below. Nothing else changed: the Beggar, the route, the budget and the stop limit stand as proposed.

## Recommendation (decision first)
Build **the Beggar**: name, short backstory, authored dialogue, a 3D model and a looping idle animation. The GDD defines him (AI NPC, loosely Good, wheedling, asks for coin, passes rumors), so voice and tone are checkable and no new rules are needed. Alternatives: Shopkeeper, Seer, Healer (your choice).

## Plan (PROPOSAL, not approved)
Route: P0, P, C1 (Narrative Designer and Asset Curator in parallel), CR (Critic and Style Guide), C2 (QA static checks), K. One revision round.

| Owner | Output (under `work/T001/`) |
|---|---|
| Narrative Designer | `beggar/identity.md`: name, 2-4 sentence backstory using the surface premise only (no dwarf-colonist secret), voice notes, physical description for the model. `beggar/lines.csv`: greeting, ask-for-coin, rumor, farewell, for each of the five favor stages (hostile to allied); lines under 30 words, `{blanks}` per style guide N5. Lines avoid promising rumor accuracy or favor effects (TBD rules). |
| Asset Curator | Rule for the brief (your [EXCEPTION], revised): the model must be one of two things only. (a) An acceptable free-licence rigged humanoid model that fits the Beggar and the style guide, with licence record; or (b) a model generated with the 3D tools named in its instructions (the 3D character pipeline, and Meshy if you allow it), which is accepted as the real, final Beggar model. **A generated model is NOT a placeholder** and must not be registered in `work/placeholders.csv`, labelled a stand-in, or described as temporary. **No premade model may be used as a placeholder**: a premade model is used only if it is acceptable as the final model. If no premade model is acceptable, generate. This overrides the Curator's own rule that generated models are placeholders. Deliverables: `.glb` with skin and looping idle animation, preview renders (viewing guide), manifest and licence CSV ("generated by the project" plus script path for a generated model). |
| Critic and Style Guide | Lines against the GDD and style guide sections 6, 7; model renders against sections 1, 4, 5. A generated model is judged as a final asset, on its merits. |
| QA Tester | One bounded static run: files exist, CSV columns and length rules, licence record complete, GLB has skin and animation. In-engine playback NOT RUN. |

Map jobs: no World Designer / Software Engineer split needed; no map or Unreal import in scope.

**Acceptance criteria:** all listed files exist; Critic and Style Guide return no unresolved findings; licence or generation record present; idle loop present; the model is a real final asset (acceptable premade or accepted generated), never a labelled stand-in; no placeholder row is opened for it.
**Stop limit:** one revision round. At the bound, stop, keep the work, report a blocker. Failed generation is reported to you, not retried indefinitely.

## Open placeholders
None open. Under your revision no placeholder row is to be created for the Beggar's model. If the Curator still opens one, I will report it here and ask you to approve a real asset, keep it or leave it open; I will not mark anything `kept` without your words.

## Budget
Prices: Sonnet 2.00 in / 10.00 out per million tokens; Haiku 0.10 / 0.50 (prompts up to 100,000 tokens) and 0.50 / 2.50 (over 100,000). Source: pricing page fetched 2026-12-15 (step brief). Per-run costs are measured averages from earlier ledgers via `orchestration/estimate_cost.py route P0 P C1:narrative-designer,asset-curator CR C2 K --rounds 1` (run in step 1), not token guesses; token counts per run are not separately assumed.

| Role | Model | Runs | Per run (USD, measured) | Subtotal |
|---|---|---|---|---|
| Producer | Sonnet | about 14 (P0, P, C1, CR x2, C2, K, read-of-reviews; doubled for the revision round) | 0.21 | about 2.94 |
| Narrative Designer | Haiku | 2 | 0.03 | 0.06 |
| Asset Curator | Haiku | 2 | 0.04 | 0.08 |
| Critic | Sonnet | 2 | 0.30 | 0.60 |
| Style Guide | Sonnet | 2 | 0.34 | 0.68 |
| QA Tester (own row) | Sonnet | 2 | 0.26 | 0.52 |
| Sy
```
