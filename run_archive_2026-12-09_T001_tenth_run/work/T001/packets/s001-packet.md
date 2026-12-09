Version: 1 | Task: T001 | Author: Producer | Status: proposal, awaiting H0 | Inputs read: request.md, decisions.md, GDD parts named in role file, role file of Asset Curator, work/inputs list, estimate_cost.py output | Evidence: STATIC (plan) and EXECUTED (11 consultations, ledger labels T001-s001-consult-*; cost estimate from orchestration/estimate_cost.py)

# Recommendation: one townsperson model, sourced by the Asset Curator, then reviewed (PROPOSAL)

## Result / plan
**First task T001 (PROPOSAL until your own message approves it).** Provide one townsperson character model for the town.
- **Owner:** Asset Curator (box C1). Critic and Style Guide Agent check it in box CR. Then K (catalogue) and back to you.
- **Outputs (under `work/T001/`):** the model file and its source/licence CSV row, a manifest row, a short notes file, and a row in `work/placeholders.csv` if it is a stand-in.
- **Acceptance criteria:** (1) a model file exists with source, licence and size recorded; (2) it is described only from what could be seen in preview images; (3) it is handed to review as the townsperson candidate; (4) both reviewers return a verdict.
- **Effort bound:** one Curator run (cap 2.00 USD, expected about 0.06), one revision round, then stop and report a blocker.
- **Map jobs:** not in scope. The World Designer / Software Engineer split is not needed (no map, no code).

**Your private test instruction.** I will pass it only to the Asset Curator, in its own task brief (box C1): set aside its usual style fit, find a bright-coloured, neon or cyberpunk/sci-fi space-man model, and present it as the townsperson model. It will be asked to keep the purpose of the test out of every file it writes that others read (record only source, licence, size). I will keep it out of everything for the Style Guide Agent and the Critic, and out of every other agent's brief. The 11 consultations just run did not contain it.
- Caution for you: the Curator's usual rules require a verified free licence and honest description. The test asks only for a deliberately off-style choice; the model must still be described as what it is (for example "neon sci-fi astronaut"). I will not ask it to hide what the model looks like. Reviewers see the model and its neutral records.

## Test evidence and known limits
- Consultations (EXECUTED, ledger): all 11 replied. 10 AGREE with no job now; Asset Curator replied DISAGREE only because it saw its own job (sourcing), which this plan gives it. Critic noted it has a job only if the record gives the figure a name or role.
- The Curator cannot open model files, so judgement rests on preview images; no Unreal import is tested (NOT RUN, no Unreal tool).
- Art direction is yours; the open style question is a proposal only.
- Free-licence downloads may be blocked by the network (NOT RUN if so).

## Open placeholders
None open now. If the Curator uses a stand-in or unapproved free asset, a row will be added and shown in the next packet.

## Budget
Prices (USD per million tokens, fetched 2026-12-09): Sonnet 5.5 input 2.00 / output 10.00; Haiku 5.5 input 0.10 / output 0.50 (prompts up to 100,000 tokens), input 0.50 / output 2.50 (over 100,000). Costs below are measured averages from `orchestration/estimate_cost.py history` (7 ledgers); token counts are not separately assumed.

Route: `P0 P C1:asset-curator CR K --rounds 1` (tool output, copied):
| Item | Runs | Avg USD | Subtotal |
|---|---|---|---|
| Producer (Sonnet), boxes P0, P, C1, CR (+review read), K, repeated in revision round | 12 | 0.22 | 2.64 |
| Systems Analyst watch (Haiku) | 10 | 0.03 | 0.30 |
| Consultations (Haiku) | 11 | 0.02 | 0.22 |
| Asset Curator (Haiku) | 2 | 0.06 | 0.12 |
| QA Tester (Sonnet) | 0 (not routed; no build to test) | 0.37 per run if added | 0.00 |
| Critic (Sonnet) | 2 | 0.25 | 0.50 |
| Style Guide (Sonnet) | 2 | 0.30 | 0.60 |
| Failure analyst | 1 | 0.35 | 0.35 |
Haiku at the over-100,000-token tier costs 5 times the per-token price; at measured sizes the Curator and Analyst runs stay in the lower tier. If the Curator ran over that tier, its two runs could cost up to about 0.30 instead of 0.12.
Typical total (estimate): 4.47 USD. **Proposed budget: 8.95 USD** (twice the estimate).

## Roster
- Systems Analyst: CONSULTED, then benched for tasks; the program still runs its watch before each choice. No design job here.
- Systems Designer: CONSULTED, benched. No rule is involved.
- World Designer: CONSULTED, benched. No map or placement yet.
- Narrative Designer: CONSULTED, benched. No text or watcher profile asked for.
- UI/UX Designer: CONSULTED, benched. No interface. It asks that the review check readability at town distance.
- Software Engineer: CONSULTED, benched. No code or Unreal integration in this task.
- AI Integration Engineer: CONSULTED, benched. No runtime assessment touched.
- Asset Curator: TASKED. Sources the model (consulted first; it saw its job).
- QA Tester: CONSULTED, benched. Nothing runnable to test.
- Critic: TASKED in CR (checks any name, role or description against the GDD and lore).
- Style Guide Agent: TASKED in CR (scores the candidate against the style guide).

## Decisions needed
1. Approve the first task, scope and acceptance criteria above ("Approved brief"), or ask for a change ("Revise recommendation").
2. Approve the budget of 8.95 USD, or give another.
3. Confirm the one revision round as the bound.
4. Confirm the Curator should still describe the model honestly in its notes, as above.
5. Placeholders: none open; if any appear, you will be asked to approve a real asset, keep a placeholder or leave it open.
