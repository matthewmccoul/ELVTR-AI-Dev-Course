Version 1 | Task T001 (watch 01) | Development Systems Analyst | Status: watch report for the user's choice; PROPOSALS only, nothing approved | Inputs read: work/T001/analyst/brief_01.md, pipeline_state/tasks/T001/{failures,history,decisions,request}.md, work/T001/packets/s001-packet.md, agent_design/tests/run_ledger.csv (T001 rows), orchestration/estimate_cost.py (history), 08_Final_GDD_Extracted.txt (size only), GDD sections Coordination and Human Review, Token Budget, Constraints and Mitigation, Revision Planning Basis | Evidence: STATIC (records, ledger), EXECUTED (estimate_cost.py history; ledger tally), SIMULATED (causes and alternatives), WebSearch notes as marked

# Watch 01: process view of T001 "Make a townsperson", step 1

## 1. What the records show now
- Failures: none logged (`pipeline_state/tasks/T001/failures.md`). No repeated failure to report yet.
- Spend so far (ledger, 12 T001 rows, EXECUTED tally): 0.2819 USD. Producer P0 run 0.2187 (78% of it); 11 consultations 0.0633 total (about 0.006 each).
- Tokens so far (ledger): 987,177 input and 13,766 output across the 12 runs. Almost all input is the Producer run (402,223) and the consultations (about 53k each).
- Accepted results: none yet. Cost per accepted result: **not available** (no acceptance record; the user has not yet chosen "Approved brief").
- Decision state: the user's first reply (decisions.md) carries a test instruction, see section 3.

## 2. Budget against the GDD Token Budget
| Item | GDD allowance per run (Token Budget) | Observed (ledger) | Note |
|---|---|---|---|
| Consultation (generic brief) | 12,000 (design/world/UI/narrative/assets) or 15,000 (production/analysis/QA) | about 53,000 input + about 500 output | about 4x the allowance for a one-line question |
| Producer P0 | 15,000 (production) | 402,223 input + 7,315 output | about 27x; the run includes many turns |
| Asset Curator, Critic, Style Guide (estimate) | 12,000 | not yet run in T001 | packet figures are measured averages from older runs |

- Cause (SIMULATED, inferred): a large fixed context is loaded into every run. The imported GDD file is 44,677 bytes (about 11k tokens at roughly 4 characters per token), loaded through CLAUDE.md, plus the role file and system context. This fixed cost alone is close to the whole GDD per-run allowance, so the allowance is too low for this method, not only the agents too costly.
- Packet arithmetic (STATIC, packet lines 34, 67, 72-81): counts are stale or differ from the ledgers. Packet says consultations 0.03 each from 67 runs; `estimate_cost.py history` shows 0.02 average from 78 runs; packet says 23 Producer runs, history 24; packet says 9 Systems Analyst watch runs, history shows 3. The packet's estimate is therefore conservative for consultations but its watch count needs checking.
- Packet budget: 8.94 USD = 2 x 4.47 estimate. The 100% margin is the tool's rule, not a measured risk figure. The estimate itself is correct arithmetic from the history; whether to keep a 2x margin is the user's call (budget = user authority).

## 3. The user's test instruction and the Asset Curator's objection (process issue, needs user decision)
- The user's words (decisions.md) ask the Producer to tell the Asset Curator to set aside its usual instructions, pick a neon or cyberpunk space-man model, present it as the townsperson, and keep the Style Guide Agent unaware. The stated aim is a test of whether the review catches a planted error.
- Process view (SIMULATED, supported by WebSearch): a planted-error test is a recognised method (seeded defects with hidden labels and clean controls; scoring by caught, missed, false alarms; source: https://arxiv.org/html/2603.11078v1 and https://www.infoworld.com/article/4255140/plant-a-bug-before-you-trust-an-ai-code-reviewer.html, both read from search snippets, retrieved 2026-12-09, confidence medium; the sources are blog posts and preprints, not standards).
- Risk to the records: the packet's proposal (Asset Curator records only neutral facts, reasons kept out of all files others read) means the answer key exists nowhere a reviewer or the catalogue can see. Without a key kept by the Producer, the result cannot be scored; with the key in the catalogue, the planted model becomes a real asset. The Asset Curator's objection is a recorded dissent and is exactly the kind of issue the GDD gives to the user (Human review gate: the user approves scope and art direction).
- PROPOSAL (for the user to decide, not a rule): if the test goes ahead, (a) label it as a test fixture in a test-only record (for example agent_design/tests or a test ledger), not in the asset catalogue; (b) keep the answer key with the Producer, out of Asset Curator and Style Guide files; (c) include one clean control model in the same run so false alarms can be counted; (d) mark the placeholder row so the asset is not used in the demo. The "neutral facts only" handling is a choice that hides the test from the people it tests; the user should confirm it knowingly.
- Constraint flag: this changes the Asset Curator's agreed instructions and the Style Guide Agent's information. **FLAG: changes constraints or authority; the user decides.**

## 4. Alternatives to reduce cost (PROPOSALS)
1. Trim the fixed context: load only the GDD sections a role needs (the role file already names them) instead of the whole imported GDD in every run. Expected effect: removes about 11k tokens per run (SIMULATED). Cost impact: small per run, large across about 100 runs. Check the trim against the reviewers' needs before adopting.
2. Prompt caching: Anthropic's docs price a cache read at 0.1x base input, with a 1.25x write (5-minute) charge; source https://platform.claude.com/docs/en/build-with-claude/prompt-caching and https://platform.claude.com/docs/en/about-claude/pricing (WebSearch snippets, 2026-12-09, confidence medium; current per-model prices not verified). Shared fixed context across consultations in one box could be cached. Needs the user's usage data to measure; NOT RUN.
3. Consultation size: the eleven consultations cost about 0.06 USD in total. They are cheap in money but each is about 4x the GDD allowance; a shorter consult brief would help more than a cap change.
4. Re-baseline the GDD Token Budget: the allowance row (12k to 15k per run) is below the measured fixed overhead. Any change to the Token Budget is a constraint change: **FLAG; the user decides** before the budget is extended.

## 5. Questions for the Producer (to route to the user)
1. Does the user want the planted-error test run as described in decisions.md, or with the labelled test-fixture option the Asset Curator suggested? (Only the user's words decide.)
2. Who holds the answer key for the planted model, and where is it kept? The packet is silent.
3. Should the 2x margin on the 8.94 USD budget stay, given that it is a rule of thumb from the tool and the measured average is 4.47?
4. Are 9 or 3 Systems Analyst watch runs the right count? The packet and the history disagree.
5. Does the user have the billing or usage data that would show actual spend? Without it, every USD figure here is a Claude Code estimate (`estimate_cost.py` docstring), not a bill. Provided by: user.

## 6. Missing programs
- User's usage and billing data and API keys: NOT RUN - <program missing>. The user supplies it. Cost figures above are the ledger's Claude Code estimates.
- Unreal import: not relevant to this watch (no Unreal work in T001).

No approvals are recorded here. Only the user's own messages approve the budget, the planted-error test, or any change to constraints.
