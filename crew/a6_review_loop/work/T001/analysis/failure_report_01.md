Read check: entry #1 (no earlier entries exist); evidence files work/T001/briefs/s001-consult-critic.md, work/T001/briefs/s001-consult-style-guide.md, work/T001/step_results/s001-P0.json; both reviewer run logs; the Producer's run log and step log; the T001 ledger rows; and the code, tests and step brief cited below.
Covers entries #1 to #1.

## Summary
- 1 new entry (#1), 1 group. No earlier entries or earlier reports exist.
- The Producer's claim is accurate: the run logs show both reviewer consultations were refused a read of their brief.
- Cause: a program bug in orchestration/invoke_agent.sh. The prompt names the brief at its original path; the reviewers' readable copy is made afterwards and never named. It recurs for any Producer brief sent to these two agents (from code).
- Look first: the Critic and Style Guide never saw the plan, so their "AGREE" replies are not opinions. The two runs cost $0.21, 24% of step 1's $0.87.
- The program did not flag it: refusals are counted in a log line but never become failure entries.

## Patterns

**Group 1: both reviewer consultations were refused their brief (#1).**

Shown by the evidence:
- Each reviewer's run logged one refused `Read` of its brief at the original path, `work/T001/briefs/...`. Both exited 0. Neither tried another path (the logs record only the refused read). The nine other consultation logs show no refusals.
- The refusal comes from a deny rule for these two agents only: `orchestration/allowlists.json` `_deny` blocks `Read(./work/*/briefs/**)`. Its stated purpose is to keep the user's private instruction from the Style Guide. The rule also blocks each reviewer's own brief.
- `invoke_agent.sh` builds the prompt from the original path (lines 130-133). Only afterwards (lines 138-143) does it copy the brief to `work/T001/review_briefs/` and switch to the copy. Its comment says the reviewer "reads that one", but the prompt never names the copy. The two ledger rows (lines 3 and 9 of `agent_design/tests/run_ledger.csv`) record the copy as the brief, so the ledger and the agent's read disagree.
- The Producer's account is accurate: the prompt gave only the agent name and the brief path (line 132). Both replies say the brief could not be read.

Suspected, not shown: that a real run would read the copy. The deny pattern names a folder called exactly `briefs`, so `review_briefs` should not match it. I read the pattern; I ran no harness.

Cost (from the logs): both runs are Sonnet. They cost $0.107 and $0.105, $0.212 together: 40% of the $0.525 spent on all eleven consultations, and 24% of the $0.872 recorded for step 1. Answered Sonnet consultations in the same batch cost $0.091-0.100; the six Haiku ones cost $0.005-0.006. A refused run costs about the same as an answered one.

Not caught by the program (from code): after a run, `invoke_agent.sh` writes a failure entry only for a timeout (line 155) or a non-zero exit (line 157). It never reads `permission_denials`; `orchestration/log_summary.py` counts them into one line (lines 56-58). The runs exited 0, so the batch passed. #1 is Producer-reported only. Its evidence list also omits the two run logs, the only record of the refusals, and it files the failure under the Producer, whose own run had no refusals.

Test gap (from code): no test runs a consultation for either reviewer. The fake `claude` logs `--disallowedTools` (lines 26-27) without enforcing it, and reads any path its prompt names (lines 20-21). The one reviewer-copy test (`tests/test_pipeline.py` 383-386) covers the CR box, where `run_pipeline.py` makes the copy and names it (lines 1657-1664).

Classification: a design problem with a program bug, not a one-off. Both reviewers fail together because they are the only agents with a deny rule. The code gives the same prompt for any Producer brief sent to them, in any box that allows it (from code; not run).

## Insights
- The copy-and-name mechanism works for the CR reviewers, because `run_pipeline.py` names the copy. The consultation path copies but never names it, and no test covers that path. Inference: the consultation case was never tested with the copy.
- Do not fix this by letting reviewers read `work/*/briefs/`. The packet says the Asset Curator's brief will carry the user's private instruction (`work/T001/packets/s001-packet.md`, line 7), and that folder holds it.
- Only these two agents have deny rules, and no other agent's `Read` grant is path-limited. The instruction's protection therefore rests on two deny rules plus each brief naming only its own file. Inference; untested.
- The roster check counts any recorded consultation as "consulted" (`run_pipeline.py` 657, 666-668), whatever the reply says. Two AGREE replies that say "could not read my brief" pass it. Inference: a stricter check would trigger re-consultation at real cost.
- The Producer followed its step brief, which says to write consultation briefs under `work/T001/briefs/` (`pipeline_state/tasks/T001/step_briefs/s001-P0.md`, line 18). The instruction and the deny rule conflict; the Producer did not err.

## Proposed fixes
Only #1 exists, so the ranking is by whether a fix prevents #1, detects it, or would catch it before a run.

1. **Prevents #1 (for the user to approve).** In `orchestration/invoke_agent.sh`, move the copy block (lines 138-143) above the prompt (before line 130). The prompt then names `work/<task>/review_briefs/<file>`, and the ledger and log match. Only agents with a deny rule are affected. Safe only while consultation briefs stay free of the private instruction, which the Producer's step log says they are (`pipeline_state/tasks/T001/step_logs/s001-P0.txt`, ISSUES). Effect: **untested**.
2. **Detects #1 in the run.** In `invoke_agent.sh`, after the run (near lines 153-158), write a failure entry when the log's `permission_denials` is not empty, even on exit 0. Kind e.g. `permission-denied`; evidence: the run log and the brief. `failure_log.py` accepts any kind; add it to the list at lines 15-16. Would have made #1 program-detected and listed the logs. Expect noise when an agent probes a denied path. Effect: **untested** as code; the count is already in each log, so it would have fired.
3. **Would catch #1 before a run.** Add a test: a consultation for `development-critic` with a brief under `work/<task>/briefs/` must name the review copy. The fake `claude` needs a consultation branch, because its reviewer branch expects `Task label:` (line 22), which consultation prompts lack. Effect: **untested** (not written).
4. **User decision (changes a privacy control).** Narrow the reviewers' deny rule in `orchestration/allowlists.json` from all of `work/*/briefs/**` to the file(s) carrying the private instruction, so reviewers can read their own brief. A wrong pattern would expose the Asset Curator's brief. Prevents #1 by another route. Effect: **untested**.
5. **Lower priority (costs money).** In `run_pipeline.py` `check_roster` (lines 653-668), do not count a consultation whose reply says the agent could not read its brief. This forces a second consultation of the two reviewers, about $0.21 on Sonnet. It stops an empty AGREE standing in for a consultation; it does not prevent #1. Effect: **untested**.

## Gaps
- No shell tool here, so I could not run `ls` or `ls -l`. I confirmed files with Read and Glob and did not check permission bits. The logs record a permission denial matching the deny rule, and I could read the same files.
- I did not run the real `claude` or any test. The reviewers' prompt text is inferred from code order and the denied path. Every fix's effect is untested.
- No run log keeps the prompt, so I cannot show what else the reviewers were told.
- One entry, no earlier reports, and no CR run yet, so the CR path is untested in a real run.
- Costs are the totals recorded in the logs; not checked against billing.
- Not checked: whether agents without a deny rule can read `work/*/briefs/`.
