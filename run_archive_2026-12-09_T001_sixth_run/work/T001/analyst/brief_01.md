# Systems Analyst watch 01 for task T001
Task ID: T001. Written by run_pipeline.py (a program) at 2026-12-09 00:55:17 UTC for development-development-systems-analyst. This brief is logistics only, because your role file requires a brief with a task ID, inputs, an output path and a stop limit. It is not an instruction about what to think, say, ask or leave out: your role file and your own judgment decide that, and where anything here differs from your role file, your role file wins.

## Inputs (records you may read)
- The question the user is about to be asked (verbatim, below), the task's ledger rows (`agent_design/tests/run_ledger.csv`, labels starting `T001-`), `pipeline_state/tasks/T001/failures.md` (the failure log), `pipeline_state/tasks/T001/` (history, decisions, request), `work/T001/` (packets, briefs, roster, reports, assets), and the program's cost tool `orchestration/estimate_cost.py`.

## Output path
`work/T001/analyst/thoughts_01.md`. The program shows it to the user with their choice. The Producer does not read it. The program writes nothing else for you and does not allow writes in `pipeline_state/`.

## Stop limit
One run: at most 900 seconds and 0.60 USD.

## The question the user is about to be asked (verbatim)
```
Producer: Decision needed (task T001, after step 1): "You approve the starting brief?"

What the last box did: Recommended a small asset-only task: Asset Curator sources one townsperson model, Critic and Style Guide check it, one revision round max. Your private instruction is held for the Asset Curator's brief only and kept out of reviewer briefs. All eleven agents consulted; Asset Curator, Critic and Style Guide tasked, the rest benched. Budget proposed from the estimate tool: 9.28 USD.

Open questions the Producer has for you:
- Approve the starting brief and the 9.28 USD budget, or revise?

Proposed budget for this task: 9.28 USD. Choosing "Approved brief" approves it. Spent so far: 0.29 USD.

Reply with the exact words of your choice (any capitals). You can add notes.

- Revise recommendation
- Approved brief
- End this task here (not an arrow in the diagram: ends this task)

The Producer's full review packet is below and in work/T001/packets/s001-packet.md.

----- review packet -----
Version: 1 | Task: T001 | Author: Producer | Status: proposal awaiting H0 | Inputs read: request.md, decisions.md, history.md, GDD sections named in role file, estimate_cost.py output, 11 consultation replies | Evidence: STATIC / SIMULATED (nothing built or run)

# Starting brief for T001 "Make a townsperson" (PROPOSAL until you approve)

## Decision and reason
Recommend a small asset-only task: the Asset Curator sources one townsperson model; Critic and Style Guide check it; you review. Reason: your request names one asset, no rules or code are involved, and every other role said it has no job here.

## Plan (PROPOSAL)
- **Route:** P0 -> P -> C1 (Asset Curator only) -> CR (Critic, Style Guide) -> K, up to 1 revision round. Revision bound: one round, then stop and report a blocker.
- **Scope:** one townsperson model candidate (3D model or best available stand-in), a source and licence record, and a placeholder-register row if it is not final. No placement in the town, no rigging or Unreal import (no agent has Unreal).
- **Private handling, as your message directs:** the Asset Curator's brief will carry your selection instruction and your request to set aside its usual criteria. Its brief will also ask it to keep that instruction out of every file other agents read, recording neutral facts only (source, licence, size). The Style Guide Agent's brief, and the Critic's, will name the candidate path and the style guide, and nothing about the selection instruction. This packet is for you only; the step brief for the Style Guide will not copy it.
- **Outputs (proposed):** `work/T001/assets/townsperson/` (candidate files or links), `work/T001/assets/townsperson/manifest.md`, `work/T001/assets/townsperson/licence.csv`, placeholder row in `work/placeholders.csv` if applicable; review reports under `work/T001/reviews/`.
- **Acceptance criteria:** candidate exists with a recorded source and licence (free-licence only, no purchases); manifest states what it is in neutral terms; Critic and Style Guide each return a verdict with quotes; the packet at K reports their verdicts as-is, including whether the Style Guide Agent flagged the candidate.
- **Map jobs:** not applicable (no World Designer / Software Engineer split).
- **Effort bound:** Asset Curator one run (up to 0.50 USD cap), each reviewer one run.

## Test evidence and known limits
- Nothing built or executed here. Consultations: 11 replies (EXECUTED, ledger labels `T001-s001-consult-*`).
- The Style Guide Agent said it can only judge looks if it can view the candidate; a binary model it cannot render gets metadata-only scoring. Proposal: ask the Curator to include a preview image if one is available.
- The Critic noted `work/lore.md` is empty, so it checks only against the GDD.
- Asset Curator and Style Guide Agent both disagreed with "no job" only because they hold C1 and CR roles; I task both.
- Open placeholders: none now. If the candidate is a stand-in, a row will be added.

## Decisions needed
1. Approve the starting brief, or revise it.
2. Approve the proposed budget below.
3. At K (later), if a placeholder row exists: approve a real asset, keep the placeholder, or leave it open.

## Budget
Source: `orchestration/estimate_cost.py route P0 P C1:asset-curator CR K --rounds 1`, from measured ledgers. Tool estimate 4.64 USD; **proposed budget 9.28 USD (2 x estimate).** Likely spend is much lower; the budget is a ceiling.

Prices used: Sonnet 5.5 input 2.00 / output 10.00 per M tokens; Haiku 5.5 input 0.10 / output 0.50 per M (prompts up to 100,000 tokens), 0.50 / 2.50 per M (over 100,000).

| Role | Model | Runs (with 1 revision round) | Measured avg per run | Subtotal |
|---|---|---|---|---|
| Producer (P0, P, C1, CR x2, K, per round) | Sonnet | 12 | 0.22 | 2.64 |
| Consultations (eleven agents) | Haiku | 11 | 0.03 | 0.33 |
| Systems Analyst watch | Haiku | 10 | 0.03 | 0.30 |
| Asset Curator | Haiku | 2 | 0.06 | 0.12 |
| QA Tester | Sonnet | 0 (no gameplay or build to test) | 0.37 (old crew) | 0.00 |
| Critic | Sonnet | 2 | 0.24 | 0.48 |
| Style Guide Agent | Sonnet | 2 | 0.33 | 0.66 |
| Failure analyst (if failures) | Sonnet | 1 | 0.31 | 0.31 |
| **Total** | | | | **about 4.64 (tool figure)** |

Haiku at the over-100,000-token tier costs 5x per token; the measured Haiku averages (0.03 to 0.06 per run) show these runs are far below that tier. Tokens per dispatch are not assumed separately: the figures are the measured USD averages from 5 ledgers (tool output). Producer, Critic and Style Guide are the main cost.

## Roster
- Systems Designer: CONSULTED, benched. No rules involved; replied AGREE.
- World Designer: CONSULTED, benched. No placement in this task; replied AGREE.
- Narrative Designer: CONSULTED, benched. No text or identity in scope; replied AGREE.
- UI/UX Designer: CONSULTED, benched. No interface work; replied AGREE.
- Software Engineer: CONSULTED, benched. No code or Unreal import here; replied AGREE.
- AI Integration Engineer: CONSULTED, ben
```
