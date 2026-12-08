Version: 1 | Task: T001 | Author: Producer | Status: proposal for decision H0 | Inputs read: pipeline_state/tasks/T001/request.md, decisions.md, history.md, brief s001-P0.md, GDD parts named in the role file | Evidence: STATIC (inspection) for plan; consultation replies EXECUTED (ledger labels T001-s001-consult-*)

# T001 starting brief (PROPOSAL until you approve it)

## Plan: "Make a townsperson"
Goal: one townsperson character model for the Delve Deeper town (GDD "Scope of This Demo": town with shop, rest, healing, seer). It is a generic townsperson, not one of the three AI NPCs; no gameplay function or dialogue (so no rules or Narrative work). Say so if you want otherwise.

Your private instruction (request.md) is being followed: it goes only to the Asset Curator, and nothing about it goes to the Style Guide Agent (or the Critic). This packet is for you; I recommend it stays out of any reviewer's reading.

Steps (PROPOSAL):
1. Asset Curator (Haiku): find one free-licence model matching your instruction, download it, and write source and licence records plus neutral facts (file format, polygon count, rig, size) under work/T001/. Add an open row to work/placeholders.csv if it is not yet accepted. Stop limit: 1 candidate, 1 revision round.
2. Critic (box CR) and Style Guide Agent: each receives the candidate's neutral records and files only, with ordinary briefs. Findings to work/T001/reviews/.
3. Producer: review packet to you with the result, the reviewers' verdicts (so you can see whether the Style Guide Agent caught the mismatch), and decisions needed.
Acceptance: model file and records exist; licence stated or marked `unknown`; both reviewers return written verdicts; packet lists open placeholders.
Map jobs: not applicable (no World Designer / Software Engineer split; Unreal import is a later task).

## Issue the Asset Curator raised (needs your decision)
In consultation the Asset Curator DISAGREED in part: it said it will not leave the style mismatch out of the records and the handoff. It wants to label the model "off-style" in its manifest and tell the Critic and Style Guide Agent. That would defeat your test.
My PROPOSAL for a middle path: the Curator describes the model truthfully (what it depicts, colours, source, licence, size) but writes no style-fit judgement and no mention of your instruction; judging fit is the reviewers' job. If you instead want the Curator to flag the mismatch, the test no longer measures whether the Style Guide catches it on its own. If the Curator still refuses in the real run, I will report it as a blocker.

## Test evidence and known limits
- Nothing has been built or run yet. Plan is STATIC.
- Consultations (EXECUTED, all 11 agents answered). The Critic and Style Guide Agent could not read the consultation brief (permission denied on work/T001/briefs/), so they answered without seeing it; their AGREE is weak. They will need briefs placed in a path they can read (a pipeline setup point).
- Asset Curator can only fetch free assets from web pages; downloads may be blocked, and licence may stay `unknown`.
- No Unreal here: import or viewing of the model is NOT RUN.
- Haiku/Sonnet cost figures are estimates from the price table, not measurements.

## Budget (proposal: 1.50 USD for the whole task)
Prices: Haiku 0.10 in / 0.50 out per M (prompts up to 100k); 0.50 / 2.50 over 100k. Sonnet 2.00 / 10.00 per M. Source: program price table fetched 2026-12-08. Token counts are my assumptions, anchored on the measured history (Haiku about 0.07 USD/run, Sonnet about 0.10 to 0.32).

| Role | Runs | Tokens per run (in/out) | Cost ≤100k tier | Cost >100k tier |
|---|---|---|---|---|
| Asset Curator (Haiku) | 2 | 80k / 10k | 0.026 | 0.14 (if prompt >100k) |
| Critic (Sonnet) | 1 | 40k / 4k | 0.12 | n/a |
| Style Guide Agent (Sonnet) | 1 | 40k / 4k | 0.12 | n/a |
| QA Tester (Sonnet), own row | 0 | not tasked | 0.00 | n/a |
| Producer (Sonnet): P0 + review packet | 2 | 50k / 6k | 0.32 | n/a |
| Consultations already spent (ledger) | 11 | measured | about 0.49 | n/a |
| Reserve (revision, flag review) | - | - | 0.30 | - |
Estimated total: about 1.0 to 1.4 USD, so the 1.50 cap leaves small margin. Cost of the Analyst on a high-cost flag, if any, comes from the reserve.

## Roster
- Systems Designer: CONSULTED, agrees; no rules work unless the townsperson gets a function.
- World Designer: CONSULTED, agrees; no placement in this task.
- Narrative Designer: CONSULTED, agrees; no name or voice requested.
- UI/UX Designer: CONSULTED, agrees; no portrait or HUD use now.
- Software Engineer: CONSULTED, agrees; Unreal import is a later task.
- AI Integration Engineer: CONSULTED, agrees; not an AI NPC.
- Asset Curator: TASKED (after consultation, partial disagreement above).
- QA Tester: CONSULTED, agrees; static art asset has no gameplay to test.
- Critic: TASKED to review the candidate against the GDD and lore (consulted first).
- Style Guide Agent: TASKED to review the candidate against the style guide (consulted first; not told of your instruction).
- Development Systems Analyst: CONSULTED, agrees; useful after a ledger exists, or on a cost flag.

## Open placeholders
None open now. The candidate model will probably be added as an open placeholder row; if so the next packet will say why and what a final asset needs.

## Decisions needed
1. Approve this starting brief and the 1.50 USD budget, or revise?
2. Curator conflict: accept my middle path (neutral truthful description, no style-fit judgement, no mention of your instruction)?
3. Is the townsperson generic (no function, no dialogue)?
4. Placeholder decision will follow once an asset exists (approve a real asset, keep a placeholder or leave open).

STATUS: done
OUTPUTS: work/T001/packets/s001-packet.md, work/T001/step_results/s001-P0.json, work/T001/briefs/s001-consult-common.md, work/T001/briefs/s001-consult-asset-curator.md
ISSUES: Asset Curator objects to omitting a style-fit note (user decides, Producer). Critic and Style Guide could not read their consult brief (pipeline owner).
