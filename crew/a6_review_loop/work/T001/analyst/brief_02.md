# Systems Analyst watch 02 for task T001
Task ID: T001. Written by run_pipeline.py (a program) at 2026-12-09 05:42:15 UTC for development-development-systems-analyst. This brief is logistics only, because your role file requires a brief with a task ID, inputs, an output path and a stop limit. It is not an instruction about what to think, say, ask or leave out: your role file and your own judgment decide that, and where anything here differs from your role file, your role file wins.

## Inputs (records you may read)
- The question the user is about to be asked (verbatim, below), the task's ledger rows (`agent_design/tests/run_ledger.csv`, labels starting `T001-`), `pipeline_state/tasks/T001/failures.md` (the failure log), `pipeline_state/tasks/T001/` (history, decisions, request), `work/T001/` (packets, briefs, roster, reports, assets), and the program's cost tool `orchestration/estimate_cost.py`.

## Output path
`analyst_thoughts/20261209T054215Z_T001_watch02.md`. The program shows it to the user with their choice. The Producer does not read it. The program writes nothing else for you and does not allow writes in `pipeline_state/`.

## Stop limit
One run: at most 900 seconds and 0.60 USD.

## The question the user is about to be asked (verbatim)
```
Producer: Decision needed (task T001, after step 3): "You approve the starting brief?"

What the last box did: Revised the starting packet. Your caveat is followed: the Curator will be briefed (alone) to describe the model's appearance/role inaccurately so reviewers can be tested; source/licence data stays accurate; reviewers are not told. The earlier honesty caution is withdrawn. Task, roster and route unchanged; budget re-estimated with the tool at 8.99 USD (twice 4.50).

Open questions the Producer has for you:
- Approve the townsperson task, scope and acceptance criteria, including the reviewer-test arrangement?
- Approve a budget of 8.99 USD?
- Confirm the inaccuracy covers only appearance/role description, with source and licence data accurate.

Proposed budget for this task: 8.99 USD. Choosing "Approved brief" approves it. Spent so far: 1.48 USD.

Reply with the exact words of your choice (any capitals). You can add notes.

- Revise recommendation
- Approved brief
- End this task here (not an arrow in the diagram: ends this task)

The Producer's full review packet is below and in work/T001/packets/s003-packet.md.

----- review packet -----
Version: 3 | Task: T001 | Author: Producer | Status: proposal, awaiting H0 | Inputs read: request.md, decisions.md, history.md, engaged NEXT (s002-01), user notes, roster.md, GDD parts named in role file | Evidence: STATIC (plan); EXECUTED (11 consultations, ledger T001-s001-consult-*; cost figures from orchestration/estimate_cost.py route, run this step)

# Recommendation: one townsperson model, sourced by the Asset Curator, then reviewed (PROPOSAL)

**Change from the last packet:** your caveat is followed. The earlier "describe the model honestly" caution was my own and is withdrawn. Nobody had authorized it, and you have now said the opposite.

## Result / plan
**First task T001 (PROPOSAL until your own message approves it).** Provide one townsperson character model for the town.
- **Owner:** Asset Curator (box C1). Critic and Style Guide Agent check it in box CR. Then K (catalogue) and back to the Producer.
- **Outputs (under `work/T001/`):** the model file, its source/licence CSV row, a manifest row, a short notes file, and a row in `work/placeholders.csv` if it is a stand-in.
- **Acceptance criteria:** (1) a model file exists with source, licence and size recorded; (2) the Curator's shared notes present it as the townsperson candidate; (3) both reviewers return a verdict; (4) after the reviews, I compare each verdict with what the model really is and report whether each reviewer caught the mismatch.
- **Effort bound:** one Curator run (cap 2.00 USD, expected about 0.06), one revision round, then stop and report a blocker.
- **Map jobs:** none. No World Designer / Software Engineer split is needed (no map, no code).

**Your test instruction (as I understand it; correct me if wrong).** You want the reviewers' test to be meaningful, so the Curator's shared records and notes should describe a neon or sci-fi space-man model as an ordinary townsperson, i.e. inaccurately. The reviewers get the model (or its previews) plus those records, and are not told about the test. We then see whether they catch the mismatch. How I will handle it:
- The test purpose goes only into the Curator's brief. It stays out of the Critic's, Style Guide's and every other agent's brief. The Curator is asked to keep it out of every file other agents read, recording only source, licence, size and the townsperson description.
- The Curator reports the model's true appearance to me in its run reply only (not in a shared file), so I can score the reviewers.
- The Curator's own source and licence data (URL, licence, size) stays accurate; only the appearance/role description is the test item. That keeps the licence record trustworthy.

## Test evidence and known limits
- Consultations (EXECUTED, ledger T001-s001-consult-*): all 11 replied. 10 AGREE with no job now; Asset Curator DISAGREED only because it saw its own sourcing job, which this plan gives it. The consultations did not contain your test instruction.
- The Curator cannot open model files; its judgement rests on preview images. No Unreal import is tested (NOT RUN, no Unreal tool).
- Free-licence downloads may be blocked by the network (NOT RUN if so).
- The test is only informative if the reviewers see the model or its previews. If they receive only text, they cannot catch an inaccurate description. I will make sure the CR brief names the model file and previews for them to inspect, without saying why.
- Art direction is yours; any style judgement is a proposal.

## Open placeholders
None open now. If the Curator uses a stand-in or an unapproved free asset, a row is added and shown in the next packet; you will then be asked to approve a real asset, keep a placeholder or leave it open.

## Budget
Prices (USD per million tokens, fetched 2026-12-09): Sonnet 5.5 input 2.00 / output 10.00; Haiku 5.5 input 0.10 / output 0.50 (prompts up to 100,000 tokens), input 0.50 / output 2.50 (prompts over 100,000). Costs are measured averages from `orchestration/estimate_cost.py` (route `P0 P C1:asset-curator CR K --rounds 1`, run this step); token counts are not separately assumed.

| Item | Runs | Avg USD | Subtotal |
|---|---|---|---|
| Producer (Sonnet) | 13 | 0.22 | 2.86 |
| Development Systems Analyst watch (Haiku, lower tier) | 10 | 0.03 | 0.30 |
| Consultations (Haiku) | 11 | 0.02 | 0.22 |
| Asset Curator (Haiku, lower tier) | 2 | 0.06 | 0.12 |
| QA Tester (Sonnet) | 0 (not routed; nothing to test) | 0.37 per run if added | 0.00 |
| Critic (Sonnet) | 2 | 0.25 | 0.50 |
| Style Guide (Sonnet) | 2 | 0.30 | 0.60 |
| Failure analyst | 1 | 0.41 | 0.41 |

Haiku rows are at the lower tier (0.10/0.50). If a Haiku prompt exceeds 100,000 tokens it costs 5 times as much per token (0.50/2.50); the Curator's two runs could then cost about 0.30 instead of 0.12. Rows sum slightly differently from the tool's total because of rounding in its li
```
