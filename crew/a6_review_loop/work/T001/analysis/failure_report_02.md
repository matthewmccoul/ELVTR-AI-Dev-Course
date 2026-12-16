Read check: entries #1 to #12 from failures.md and failures.jsonl (identical); all 22 distinct evidence paths the entries list (all present); context: both role files, the Critic's three run logs and its review brief, allowlists.json, the step-6 prompt, invoke_agent.sh lines 150-170, run_pipeline.py (grep and lines 2376-2390), the workflow diagram, decisions.md, the GDD lines the Critic cites, and the T001 ledger rows.

Covers entries #1 to #12.

## Summary
- 12 new entries in three groups: one account usage limit (#1 to #9), the Critic's review (#10 to #11), and a manifest.csv defect (#12).
- Look first at #12. The step-9 packet asks you to accept the Beggar package or request a revision. The file is broken: the data row of manifest.csv has 8 fields under a 6-column header (my count). The workflow sends it back only through your "content revision" choice.
- Nine of twelve entries are one event: the account hit its 5-hour usage limit at 06:42 UTC (reset 07:30 UTC). The program logged it only as "exit code 1". All 18 runs after the reset exited cleanly.
- Money: $0.25 went on the one run that produced nothing (#3). The send-back (#11) cost about $1.49 in steps 7 and 8.

## Patterns

**A. Usage limit, #1 to #9 (one cause; no failure caused another).**
- Shown: five runs ended on the limit: narrative #1, curator #2, Producer #3, analysis #6, Systems Analyst #8. Their logs carry `api_error_type: rate_limit_error` and `api_error: usage_limit_reached`. The step logs behind #4, #7 and #9 print "You've hit your 5-hour limit · resets 2:30am (America/New_York)". The first refusal came about 30 seconds into the Producer's run (started 06:42:23). Four of the five cost $0. The Producer's run used 16 turns and $0.25, and wrote no step result (#4, #5).
- Shown: the wording is generic. invoke_agent.sh:168 writes "the run ended with exit code $RC" for any non-zero exit. plain_reason (run_pipeline.py:2378-2386) maps only exit code 6. log_summary.py records is_error, not the message. The question the user was shown, as copied into work/T001/analyst/brief_03.md, says only "exit code 1".
- Shown: the analysis (#6, #7) and the Systems Analyst watch (#8, #9) were set up at 06:42:59, the same second as the box failure (#4, #5). run_pipeline.py:2081-2082 starts a watch before every question to the user. Both were refused at once, adding four entries and no output.
- Shown: no failure after the reset. The user's reply "engage run this box again" came at 09:02:08 UTC (decisions.md).
- Not shown: whether the crew's own spend caused the limit. This task's ledger rows through s003 total about $0.93 before 06:42, but the ledger covers this task only.

**B. Critic review, #10 to #11.**
- #10 (program-detected; the check was right): the first report cited "identity.md:18" (a bare name) with the words 'crushed left leg'. identity.md:18 says "crushed his left leg below the knee". The retry (7 turns, $0.13) fixed that one quote; the current quote matches line 18. No second quote failure is logged.
- Not logged: the first Critic run had four denied tool calls. Two were Reads of work/T001/briefs/s005-*.md. allowlists.json denies reviewers work/*/briefs/** (to keep private user instructions from reviewers). The Producer's review brief still names those two files (review_briefs/s006-critic.md:19), although the step prompt says a reviewer "may not read ... the other agents' briefs" (s006-CR-prepare.md:6). The other two denials were the Critic's own cd and cat commands, which its allowlist does not grant. Its finding 5 depends on the unread briefs, and its report says so.
- #11 (summary accurate): one MAJOR and six minor findings; Style Guide 93. I checked the two GDD passages the MAJOR cites (08_Final_GDD_Extracted.txt:352-354 and 779-780): they say what the Critic quotes. One revision (step 7) and one re-review (step 8) closed it, and both passed. No loop.
- Not logged: the Critic wrote two verdicts in both rounds (critic_report s006 lines 59 and 63; s008 lines 72 and 76). The brief asks for "accept, revise or reject" (briefs/s006-critic.md:29). The role file and run_pipeline.py:1284-1285 use CONSISTENT or CONTRADICTIONS, and the program takes the last one. The arrows were right only because the Critic also wrote the role's word.

**C. manifest.csv, #12 (Producer-reported; the file supports it).**
- Shown: the `type` and `format` cells have unquoted commas, so the data row has 8 fields under 6 headers. QA's D1 says the same.
- Shown: the narrative briefs require a CSV parse (s004 line 23, s005 line 25, s007 line 26), and so does the QA brief (s009 line 11). The Asset Curator's briefs (s004, s005, s007) do not. So QA caught it one box late, at C2. The Producer cannot run run_check.sh (not on its allowlist; history.md step 7).
- Shown: C2 has one exit, to you (03_DEVELOPMENT_WORKFLOW.mmd:46). The only route back to C1 is your "content revision" choice (line 47).
- Inference: the GDD's human review gate covers scope, rules, architecture, art, budget and release, and says "Routine work may proceed within an approved task" (08_Final_GDD_Extracted.txt:635-638). A mechanical fix like this may not need you.

## Insights
- Classification. One-off: the usage limit (#1 to #9) and the quote error (#10). Design problems: generic failure wording (#1 to #9); optional runs started into an outage (#6 to #9); a reviewer brief that names denied folders (#10); the verdict template (#10, #11); a Curator brief with no parse rule (#12).
- Rules sit in prompts, not checks. The reviewer-brief rule and the verdict format were broken with no program check to stop them. Inference: the program checks copied user words, not other agents' brief names.
- No loop: one send-back, closed in one round. No agent failed twice after the reset.
- Inference: a skip rule for optional runs during an outage would have prevented four entries.

## Proposed fixes
Ranked by entries prevented:
1. Skip optional runs (the Systems Analyst watch, the failure analysis) while the last run was refused for the usage limit, until the reset; log one plain entry instead. Prevents #6, #7, #8, #9. Where: run_pipeline.py, the launch points (ANALYZE_SPAWN, line 41; maybe_watch, lines 2081-2110). `untested`: I did not trace the launch conditions.
2. Add a CSV parse and field-count rule to the Asset Curator's briefs and acceptance criteria, checked with run_check.sh. Prevents #12 (the defect would not reach C2). Where: the Producer's Curator brief template, and agent_design/development_candidates/development-asset-curator.md. `untested`: depends on the Curator running the check.
3. Let a mechanical defect return to C1 without a user choice (a C2 to C1 arrow for routine fixes). Prevents no entry, but #12 would be fixed before you were asked. Where: 03_DEVELOPMENT_WORKFLOW.mmd. This is a process change for you to decide. `untested`.
4. Name the usage limit and its reset time where the run's error is read (invoke_agent.sh:168; plain_reason in run_pipeline.py), and in the question to you. Prevents none; #1 to #9 become one visible outage. `untested`: whether it changes your decisions.
5. Remove other agents' brief names from reviewer briefs in the Producer's template, and add a check that refuses a reviewer brief naming work/*/briefs/. Keep the allowlist deny. Prevents none logged (the denials are not in the log). `untested`.
6. Use the role's verdict words in the review-brief template (CONSISTENT or CONTRADICTIONS, not accept, revise or reject). Prevents none logged; both rounds carried two verdicts. `untested` for side effects.

## Gaps
- No shell tool here, so I could not run ls or orchestration/verify_quotes.py. I confirmed the output file with Glob.
- The first Critic report was overwritten. #10's original quote is known only from the program's FAIL line and the retry's log.
- The second quote check is not logged (only failures are). The retry says it passed; I could not confirm.
- #3: the log has totals only, so I cannot say what the 16 turns did.
- How much of the 5-hour window the crew used, and how much your other sessions used: unknown.
- run_pipeline.py: I read grep hits and the lines cited, not the full launch logic. Fixes 1 and 4 depend on that.
- #10 cites work/T001/briefs/s006-critic.md. The Critic ran on work/T001/review_briefs/s006-critic.md (ledger). The retry's ISSUES repeat the denial, but its log records none.
- The analysis brief says earlier entries were covered by earlier reports. None were: analysis-01 failed (#6, #7), work/T001/analysis/ has no failure_report_01.md, and result_01.ingested shows last_count 0.
- analyst_thoughts/ holds 2026-12-09 notes under the same task ID, from an earlier run. I did not use them.

STATUS: done
OUTPUTS: work/T001/analysis/failure_report_02.md
ISSUES: no shell tool, so ls was replaced by Glob for the existence check; the Critic's first report is overwritten (#10 checked from the log); the second quote check is unlogged.
