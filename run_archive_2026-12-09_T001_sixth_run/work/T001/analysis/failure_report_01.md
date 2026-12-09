Read check: entries #1 and #2 in pipeline_state/tasks/T001/failures.md and failures.jsonl (same entries). Opened every evidence file they list (step_logs/s004-CR-critic.txt, work/T001/review/s004/critic_report.md, work/T001/briefs/s004-critic.md, pipeline_state/tasks/T001/history.md) and work/T001/assets/townsperson_notes.md, which #1 names. Context only: work/T001/review_briefs/s004-critic.md (the copy the critic read; same text as far as I read), pipeline_state/message_for_user.md, the program files cited below, the T001 step-log headers, run ledger rows, both reviewers' run logs (searched, not read in full), and work/T001/briefs/s003-asset-curator.md (searched only). No earlier report of mine exists; the brief lists none.

Covers entries #1 to #2.

## Summary
- Two new entries, one group: one event, logged twice. Box CR stopped because the critic cited notes line 16 for a sentence that is on line 15. Both entries are program-detected, so there is no Producer claim to weigh.
- The stop is deliberate and tested, with no repair step. The two reviewer runs (about 0.52 USD) produced reports the Producer never received.
- Not in the log: both reviewers were refused a read of the Asset Curator's brief, which both briefs told them to read.
- Before choosing "Run this box again": a rerun costs about 0.66 USD at this run's prices. I found nothing that passes the wrong line or the refused read to the next run, so both can come back.

## Patterns

**A. The citation stop (#1, #2). A one-off slip; the design makes it expensive.**
- Proven: the quoted sentence ("The page returned HTTP 403, so licence and files are unverified.") is on townsperson_notes.md line 15. Line 16 is blank, so the check's FAIL is correct. I checked 16 of the 23 quotes by line; the 15 others matched.
- Proven: the critic exited cleanly (exit=0, error=False). The quote check caused the stop: #1 is written at run_pipeline.py:1779, the box stops at :1786, and #2 records the same stop at :2312.
- Proven: cost. Critic 0.2858 USD and style guide 0.2307 USD (run_ledger.csv, T001-s004 rows). The style guide's verdict, "revise" (style_report.md:72), never reached the Producer.
- Not proven: that the notes file was unchanged after the critic read it. The critic recorded 25 lines (critic_report.md:4) and the file has 25 lines now. That makes an edit less likely; it does not rule one out.
- Unknown: whether the critic ran orchestration/verify_quotes.py before finishing. Its report says "Nothing was executed" (critic_report.md:18), and its run log holds only its denied calls.

**B. Refused reads in both reviewers, never logged. A pattern: same brief line, both reviewers.**
- Proven: both reviewer briefs name work/T001/briefs/s003-asset-curator.md (briefs/s004-critic.md:12; briefs/s004-style-guide.md:15). Both reviewers' deny rules cover work/*/briefs/** (orchestration/allowlists.json, _deny, lines 9–10).
- Proven: refusals in box CR. Critic: 4 denied calls, namely a Read of that brief, a refused `ls work/T001/briefs` inside a compound command, and two other refused compound or mkdir commands. Style guide: 1 Read of that brief. The step-1 Producer run (s001-P0) also shows one denial. No failure-log entry records any of them.
- Proven: the step-2 plan says "reviewer briefs name only the candidate path and style guide" (history.md, step 2). The step-4 reviewer briefs do not follow it.
- Consequence: the critic's licence check (CC0 or CC-BY, which the critic says is not in the GDD: critic_report.md finding 2) was made without the brief that states the rule (s003 brief line 28). The critic says so in its ISSUES.
- Inference: the Producer is not given the deny list, and check_brief (run_pipeline.py:1418–1447) tests the task ID, output path, the words "accept" and "stop", required paths and copied user words. It does not test for paths a reviewer is denied.

**C. One stop, two entries. A logging artefact (not a second event).** #1 (run_pipeline.py:1779) and #2 (:2312) carry the same reason text. Counting entries overstates failures by one per stop.

## Insights
- Inference, from one case: the critic's line counting is usually right (15 of 16 checked here), but the program checks each quote to the exact line and nothing repairs one error. One wrong line costs a whole review and a rerun. The stop is designed and tested (tests/test_pipeline.py:180–181; development-critic.md:26, "one mismatch rejects the report"), so this is a design choice, not a bug. Whether one wrong line should cost a box is for the user and the Systems Designer.
- Proven: the step-4 reviewer briefs and the deny rules disagree, and both reviewers of the same box hit the same wall. That is a pattern in the briefs, not a one-off. Inference: the Producer is not given the deny list, and the program does not check for it.
- Inference: the critic's role file names verify_quotes.py but not how to confirm a line number (Grep -n), and not the shell wrapper its allowlist grants (orchestration/run_check.sh; its header says the allowlists deny compound commands). That fits both the citation slip and the three refused shell calls.
- Proven: the log cannot see refusals (3 of 8 T001 runs had some; none logged), and it counts one stop twice.

## Proposed fixes
Ranked by how many of #1 and #2 each would have prevented. Ties are ordered by cost, then by how much depends on an agent. All are untested unless noted.

1. Tolerate a line slip in the verifier (orchestration/verify_quotes.py, lines 26–35): if a quote is not in the cited lines but occurs exactly once in the cited file, pass it and print the true line as a note. Prevents #1 and #2. Trade-off: a wrong line number can pass. A quote absent from the GDD still fails, which should keep tests/test_pipeline.py:180 passing (not run).
2. Tell the critic to check before it finishes (agent_design/development_candidates/development-critic.md, around line 26): confirm each line number with Grep -n, run `python3 -I orchestration/verify_quotes.py` on its own report, and use orchestration/run_check.sh for shell commands, not compound ones. Prevents #1 and #2 if followed, and some refused shell calls. The run log cannot show whether it was followed.
3. One repair pass per reviewer before the box stops (run_pipeline.py:1771–1786): send the FAIL lines back once, within the one revision round the step-2 plan already allows. Prevents #1 and #2. Costs one more critic run (about 0.29 USD at this run's price).
4. Keep denied paths out of reviewer briefs (check_brief, run_pipeline.py:1418–1447): reject a reviewer brief that names a path its deny rule covers, so the Producer rewrites it before dispatch. Prevents no logged entry; prevents the three refused reads or lists. Decision for the user: the licence rule sits only in the Asset Curator's brief, which history.md (steps 1–2) says also holds the user's private instruction. Whether a reviewer-safe version of that rule may go to reviewers is the user's call, not the program's.
5. Log denials (run_pipeline.py, around lines 1756–1786; orchestration/log_summary.py:56 already counts them): write one failure-log entry for any run with permission_denials above zero, naming the tool and the path or command. Prevents no entry; makes the five box-CR denials visible.
6. Write one entry per stop: drop the reviewer-level entry at run_pipeline.py:1779 or the box-level one at :2312. Prevents no failure; removes the double count. Effect is clear.

Decision for the user (not a fix): run box CR again, or end the task. A rerun repeats the prepare step and both reviewers, about 0.66 USD at this run's ledger costs (prepare 0.14, critic 0.29, style guide 0.23). In the code I traced, nothing passes the failing line or the refused read into the next run: the "earlier attempts" note (run_pipeline.py:1046–1052) does not mention either, and the only automatic send-back for a failed box is for roster reasons at the budget box (:2305). Whether a rerun repeats #1 and #2 is untested. Applying fix 1, 2 or 3 first would change that; untested.

## Gaps
- The critic's run log holds only its four denied calls, so I cannot see its other calls or whether it ran the verifier.
- 7 of the 23 quotes were not checked by line; the manifest and licence CSVs were not checked.
- The style guide's citations are not checked by the program (pipeline.json, box CR: development-style-guide "verify_quotes": false). I did not check them.
- The Asset Curator brief was searched, not read; the findings depend only on its line 28.
- Not traced: whether a rerun rewrites the critic's brief or reuses the report paths, and whether the Producer ever sees a refusal.
- No other task's failure log exists in this folder, so there is no cross-task comparison.
- The log cannot show the refused calls (five in box CR), the cost of each stop, or whether reviewers ran their checks. No entry lacks evidence: every file #1 and #2 list exists and was readable. No Producer-reported entry is among these two.
- I did not rely on the Systems Analyst's watch-02 notes (work/T001/analyst/thoughts_02.md).

STATUS: done
OUTPUTS: work/T001/analysis/failure_report_01.md
ISSUES: No shell tool in this session, so I confirmed the report with Glob rather than ls. The Write call used the absolute form of the same path, because the tool requires it. The critic's run log holds only its denied calls, so its other actions are unknown. All fixes are proposals; nothing was run or changed.
