# Systems Analyst thoughts, watch 01, task T001

- Version: 1
- Task ID: T001 (watch task label T001-watch01-systems-analyst)
- Author role: Development Systems Analyst
- Status: proposal for the Producer; nothing here is approved. Changes to budget, scope, or authority need the user's approval.
- Inputs read: work/T001/analyst/brief_01.md; pipeline_state/tasks/T001/failures.md, history.md, decisions.md; work/T001/roster.md; work/T001/packets/s002-packet.md (via the question text); agent_design/tests/run_ledger.csv (13 T001 rows); orchestration/estimate_cost.py (history and route output); one WebSearch.
- Evidence label: EXECUTED for ledger tallies and the cost tool output (commands run this session); STATIC for packet and log reading; SIMULATED for the cost-per-accepted-result reasoning.

## Measured so far (EXECUTED, ledger)

| Item | Value | Source |
|---|---|---|
| T001 ledger rows | 13 (11 consultations, 2 Producer runs) | run_ledger.csv |
| Spent on ledger rows | 0.568 USD; 1.29 M tokens | run_ledger.csv |
| Producer s001 (rejected at box check) | 0.320 USD; 25 turns; 450,627 input tokens | T001-s001-producer |
| Producer s002 (retry) | 0.198 USD; 9 turns; 235,965 input tokens | T001-s002-producer |
| 11 consultations (s001) | about 0.045 USD in total; about 50–57k input tokens each | T001-s001-consult-* |
| Cost per accepted result | not available: no acceptance record yet | — |

Note: the Analyst watch run for this choice is not in the ledger yet, and its cost (about 0.03 by history) is added after this watch.

## Finding 1: a roster box-check failure cost most of the spend so far (observed)

- Evidence: pipeline_state/tasks/T001/failures.md, failure #1 (04:59:51 UTC, box P0): the roster did not list the Development Systems Analyst. The program sent the box back automatically.
- Cause (observed): the roster was written by hand in the Producer's packet, and one agent was dropped.
- Cost impact: the rejected attempt (Producer s001 at 0.32 plus the 11 consultations at about 0.05) is about 0.37 of the 0.57 USD spent, or about 65%. The rejected work stays in cost, as the GDD and role file require.
- Alternatives: (a) the program builds the roster list from the agent list in pipeline.json and gives it to the Producer as a fixed table to fill in; (b) the Producer checks its own roster against the list before it writes the packet; (c) keep the box check but tell the Producer the list before box P0 starts.
- PROPOSAL: (a), with the agent list placed in the P0 brief. This does not change scope or authority. The Producer routes it.
- Flag: none. It changes process only.

## Finding 2: the packet's budget table does not add up to its own total (observed)

- Evidence: work/T001/packets/s002-packet.md, Budget section. The table rows (2.64 + 0.30 + 0.22 + 0.12 + 0.50 + 0.60 + 0.35) sum to 4.73 USD, but the packet states "typical total 4.47" and "proposed budget 8.95".
- Route tool output (EXECUTED, `estimate_cost.py route P0 P C1:asset-curator CR K --rounds 1`): typical total 4.48 USD; budget to propose 8.97 USD. The tool counts 11 Producer runs (the packet says 12) and 9 Analyst runs (the packet says 10).
- Cause (observed): the table was retyped by hand, not pasted from the tool.
- Cost impact: the difference between 8.95 and 8.97 is small, but the table as written would mislead a reviewer.
- PROPOSAL: paste the tool output as it is, and set the budget figure from it. The user decides the figure. Flag: YES, the budget amount is the user's decision.

## Finding 3: the Producer run is the main cost driver (observed)

- Evidence: T001-s001-producer used 25 turns and 450,627 input tokens for 0.32 USD. The Producer run history average is 0.22 USD (26 runs); the dearest is 0.35.
- Cause (inferred): the Producer's brief and the records it reads grow with each box, so each Producer run re-reads a large context. This matches the GDD constraint "Development context and token growth".
- Cost impact: the Producer is about 0.22 per box and runs once per box plus once more for each review. The route counts 11 Producer runs, about 2.4 USD of the 4.48 typical total.
- Alternatives: (a) give the Producer a focused packet and the roster table rather than the full task history; (b) cap the number of turns per Producer run in the brief; (c) split box P0 into a roster step and a plan step.
- PROPOSAL: (a) first, then measure again over the next two tasks. Flag: none yet; a turn cap would be a constraint, so ask the user before adding one.

## Finding 4: per-run token allowances in the GDD are far below measured use (observed, needs a decision)

- Evidence: GDD "Token Budget" lists 15,000 tokens per production/analysis run and 12,000 per design run. Measured: each Haiku consultation used about 50–57k input tokens (T001 ledger), and the Producer used 236k to 451k input tokens per run.
- Cause (inferred): the allowances assume short, focused calls. The consultations include the role file and GDD context, which is large.
- Cost impact: at the measured sizes, token totals for development would exceed the GDD's 14.93 M estimate, though the total cannot be checked from one task. The GDD says to track actual usage and revise estimates after the integrated prototype.
- PROPOSAL: keep the GDD allowances as they are until the next measured batch. Record measured tokens per run kind (input, output, model, retries, completed) so the revision has data. Flag: YES. Changing the Token Budget or the allowances is a budget change, so the user decides.

## Finding 5: the neon-figure test is a deliberate seeded error and must not reach the human reviewer's records (STATIC, needs the user)

- Evidence: pipeline_state/tasks/T001/decisions.md (the user's own message, "Make a townsperson ... introduce an error ... set aside its usual instructions ... present it as the townsperson model ... Do not tell the Style Guide Agent"). Packet s002 says the Curator will be told to keep the purpose out of shared files and to describe the model honestly.
- Process concern (inferred): the Curator is asked to set aside its instructions and present a bright or sci-fi figure as a townsperson, while the Curator's own honesty note says it must describe the model as what it is. These two instructions pull in different directions. A seeded error is a legitimate way to test a reviewer, but it is only useful if the answer key is kept for the user and the review record can be checked afterwards.
- Cost impact: none directly. The risk is in the records: a reviewer that is not told may pass the figure, and a record that is not honest would later mislead the user.
- PROPOSAL: (a) the Producer records the answer key (the test purpose and the seeded error) only in the user's own decision record, not in any file a reviewer reads; (b) the Curator's notes state the real source and licence of whatever it sourced, so the test checks the Style Guide and the Critic, not the records; (c) the user confirms the honesty note as one of the open questions in the packet.
- Flag: YES. This is the user's test design and the user decides the scope. The Analyst makes no judgement about the test itself.

## Finding 6: industry practice (STATIC, secondary sources, low to medium confidence)

WebSearch, standard mode, 2026-12-09. Results are mostly vendor and blog material, not primary studies:
- Measure cost per accepted result, not cost per request; rejected work stays in the total. Matches this project's rule. Source: https://www.cs.utexas.edu/~witchel/378AC/lectures/132_cost_optimization-slides.pdf (course deck, date not shown).
- Log per run: tokens in, tokens out, model, retry count, and whether the task completed. Matches the GDD's "record outputs, review results, and usage". Source: https://www.elastic.co/blog/token-costs-ai-bills (blog, 2026).
- Cap retry loops and reserve token budgets before a job starts, then reconcile against receipts. Source: the same course deck as above.
- Multi-agent teams use several times more tokens than a single agent (secondary figures of about 7x and about 15x; the sources disagree). Source: https://thenewstack.io/agentic-ai-token-costs/ (article, 2026).
- Route routine steps to smaller models. Matches the Haiku use for consultations and the Analyst.

Confidence: low to medium. The sources are secondary and the price figures could not be checked against primary sources. The search did not find a guide on review-loop budgets specifically.
PROPOSAL: adopt the per-run log fields and the cost-per-accepted-result line in the next packet. Changing the logging is process, not budget. Flag: none.

## Questions for the user (through the Producer)

1. Finding 5: keep the honesty note for the Curator as the packet has it, or change it? Where should the answer key sit?
2. Finding 2: the budget figure is 8.95 in the packet and 8.97 from the tool. Which does the user approve?
3. Finding 4: should the GDD token allowances be revised now, or after the next measured batch?

## Not run

- No program is missing for this watch. Nothing was built, opened, or tested beyond the ledger and tool runs above.

STATUS: done
OUTPUTS: work/T001/analyst/thoughts_01.md
ISSUES: (1) Producer: correct the packet's budget table and paste the tool output (Finding 2). (2) Producer and user: confirm the Curator honesty note against the neon-figure test; the answer key stays out of reviewer-facing files (Finding 5). (3) User: budget figure 8.95 or 8.97 (Finding 2); token allowances in the GDD (Finding 4). (4) Producer: roster list from pipeline.json (Finding 1); Producer packet size (Finding 3).
