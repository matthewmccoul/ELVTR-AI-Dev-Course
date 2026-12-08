# Fork: the goal-oriented Software Engineer with Haiku coders

> **Merged crew.** This folder is `crew/a6` with the review-loop work from `crew/review_loop` merged in (the review box with the Critic and the Style Guide Agent, the failure log, the failure analyst, carried-forward findings, the style references). This file describes the `crew/a6` half as it was written; `README.md` describes the review-loop half. The test results below are for `crew/a6` before the merge. The merged folder's tests have not been run. The statement below that nothing had run with real models was true when it was written; the Software Engineer and the Haiku coders later ran with real models in two Pong trial runs (1 to 4 December, scratch copies, scrapped by you), and nothing in this file rests on those runs.

This fork changes how a software task runs. The Nov 12 crew (unchanged) is in `crew/current/` (it was `delve_deeper_crew_current/` when this was written). As written, nothing here had been run with real models; see the note above and "What is verified".

## The workflow, as requested, and where each part lives
| Step you described | What happens in the fork |
|---|---|
| User gives a task to the Producer | Unchanged: opening question, then the starting-brief decision (H0). |
| Producer picks the Software Engineer if the task needs it | At box P the arrow **"Software task for the Software Engineer"** leads to box **S0**. The older arrow to I1 still serves AI-integration work. Rule text: `development-producer.md`, section 8. |
| The engineer scans, assesses, scores (Assignment 5) | In S0 the engineer (now **Sonnet**) writes `work/<task>/goal/gaps.json`, runs `python3 orchestration/gap_tools.py verify` and `score`, and writes `work/<task>/proposal.md`. `gap_tools.py` is the Assignment 5 logic as code: evidence check (a claimed symbol must exist in a file), priority score 3 x impact + 2 x urgency + unblocks (unblocks computed from `depends_on`), dependency gating, ties to the lower id. Method text: `development-software-engineer.md`, section 3. |
| Proposal to the Producer, who approves or denies | The Producer picks the arrow **"Proposal approved"** (to S1) or **"Proposal denied"** (back to S0, with `work/<task>/goal/denial-<n>.md`). Limit: **2 denials**, then the program asks the user (`loop_caps` in `pipeline.json`). A proposal that changes scope, rules or architecture the user has not approved is never the Producer's to approve (GDD human gate): it is denied with "needs the user" and the question goes to the user. |
| Approved: the engineer breaks the task into Haiku-sized pieces and deploys up to 4 Haiku agents at a time | Box **S1**. The engineer writes contracts, then one brief per piece (`work/<task>/briefs/piece-<id>.md`), then runs `orchestration/dispatch_batch.sh <batch> <brief> ...` (**at most 4 briefs**; each coder is `development-coder` on **Haiku**, own cap 0.50 USD, own 900 s limit). Sizing rule: the largest single call of a coder run stays under **75,000 prompt tokens** (a call over 100,000 reprices every later call of that run at Haiku's higher tier). Pieces write disjoint files. |
| It collects results, reviews, retasks or does higher-level work itself until done | Same S1 run: the engineer reads every result, runs the checks, reviews all pieces together against the contracts, retasks a coder with exact fixes (at most 2 retasks per piece) or does the harder work itself, rescans with `gap_tools.py` and repeats until `ALL REQUIREMENTS MET` or the brief's limit, then writes `work/<task>/software_report.md`. |
| Presents its work to the Producer, who reviews and decides | Box **R** (the Producer's own review) with arrows: **Send to QA** (box I2, then the user's "Feature accepted?"), **Reviewers needed first** (box RV: the Producer dispatches the specialists it picks, then returns to R), **Rework within the approved proposal** (back to S1), **New proposal needed** (back to S0), **Return to the user** (only when QA is not needed; needs a packet). Each loop arrow is capped at 2. |
| Possibly repeating the loop with the engineer | The arrows from R to S0 and S1 above, and the user's I3 arrow **"Rework through the Software Engineer"** (also to S0). |

## What changed, by file
- **New:** `agent_design/development_candidates/development-coder.md`; `orchestration/dispatch_batch.sh`; `orchestration/gap_tools.py`; `tests/test_subagents.py`; `tests/test_gap_tools.py`; this file.
- **Rewritten:** `development-software-engineer.md` (goal-oriented method, S0 and S1 procedures, contracts, sizing, review).
- **Edited:** `development-producer.md` (section 8; the one-level dispatch rule now names the exception); `03_DEVELOPMENT_WORKFLOW.mmd` (boxes S0, S1, R, RV and their arrows; copies in `README.md` and `02_GAME_DEVELOPMENT_PROCESS.md` updated to match); `pipeline.json` (boxes S0, S1, R, RV; four loop caps; `subagent_roles`, `coder_cap_usd`, `coder_timeout_s`, `max_parallel_coders`); `orchestration/models.json` (Software Engineer **sonnet**, coder **haiku**); `orchestration/allowlists.json` (engineer may run `dispatch_batch.sh`; coder: read, write, edit, search, `python3`, `run_check.sh`); `orchestration/invoke_agent.sh` (the guard: in a box that lists the coder, the Software Engineer may start it, and a coder starts nobody); `orchestration/log_summary.py` (ledger writes are locked, because up to 4 coders finish together); `run_pipeline.py` (the coder is not on the roster, is not offered for consultation, gets its cap and limits from `pipeline.json`, and the Producer's brief explains the sub-agent rule); `tests/test_pipeline.py` (twelve role files; the engineer's model); `tests/fake_claude/claude` (lets a stand-in specialist run commands).
- **Not changed:** the critic loop, the budget guard, cost flags, the roster rule for the other ten agents, the old I1/C2/D2 paths.

## What is verified (free tests, with the stand-in `claude`; no real model was used for these results)
- `python3 tests/test_pipeline.py`: 49 of 49 (the original suite, with two expectations updated for the twelve roles and the engineer's new model).
- `python3 tests/test_subagents.py`: 17 of 17. The engineer starts three coders at once; no other role can start coders; a coder cannot start anyone; a batch of five is refused; four coders finishing together leave an intact ledger; the task budget still stops coders; the pipeline walk (Software task, proposal denied twice, the user is asked, approved, S1 with two Haiku coders, R, QA, the user's question); the roster ignores the coder.
- `python3 tests/test_gap_tools.py`: 17 of 17.
- `run_pipeline.py --check` passes (21 places, 43 arrows).

## What is NOT verified
- **No real run.** The role files' wording, whether Sonnet follows the S0 and S1 procedures, whether Haiku coders stay under 75,000 tokens, and the quality of anything they write are untested.
- **Environment passing through two levels.** The earlier crew proved live that the Producer's shell passes the guard's settings to its commands. The same has not been proven for the engineer's shell reaching `dispatch_batch.sh` (the stand-in test proves the scripts, not Claude Code's tool shell).
- **The engineer's 25-minute default.** A run started by the Producer is a nested run (default limit 1500 s); the S1 guide tells the Producer to pass `--timeout 3000`. Multi-batch tasks may need more.
- **Concurrent cost.** Four coders in flight can pass the task budget by what they cost (each is capped at 0.50 USD).
- **No Unreal.** As before, engine-neutral code can be compiled and tested here; the Unreal layer is NOT RUN.
- **Producer approval and the GDD gate.** The Producer approves proposals only inside the user-approved scope; anything that changes scope, rules or architecture goes to the user. This is my reading of your flow combined with the GDD; change it if you meant otherwise.

## Defaults you may want to change (all in `pipeline.json` or the role files)
4 coders at a time; 0.50 USD and 900 s per coder; 75,000-token sizing target; 2 denials; 2 retasks per piece; 2 for each loop arrow out of R; the engineer on Sonnet with the per-run cap of 2.00 USD.

## Note on the tests
The stand-in `claude` must be executable. A zip loses that bit, and then the tests silently call the real `claude` and spend money. Both test files now restore the bit and refuse to run unless the stand-in is the `claude` they would use.

## One more caveat
`agent_design/agents_ten_development_roles_bundle.md` still holds the OLD Software Engineer and Producer text. `run_pipeline.py` unpacks it only for role files that are missing, so the fork's edited files are used as they are. If the `development_candidates/` folder is ever deleted, the old text would come back from the bundle.
