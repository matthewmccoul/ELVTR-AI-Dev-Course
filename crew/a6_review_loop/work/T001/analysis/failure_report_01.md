Read check: opened failures.md and failures.jsonl (only entry #1 exists; no earlier entries or earlier reports to cover), the three evidence files for #1 (s001 step log, step brief, step result), the packet that failed (work/T001/packets/s001-packet.md), the retry's result, log, brief and packet, history.md, state.json, the next_history copy, roster.md, the T001 ledger rows, the 11 consultation logs, and run_pipeline.py, invoke_agent.sh, log_summary.py, pipeline.json and development-producer.md (selected parts).

Covers entries #1 to #1.

## Summary
- 1 new entry (#1), 1 group. Program-detected; neither Producer result lists a failure.
- Look first at #1's "what the program did next". It says the user was asked whether to run the box again. The user was not asked: the program re-ran the box itself, and the re-run passed.
- Cause: the packet called the Development Systems Analyst "Systems Analyst". The check wants the full name. The Analyst was consulted and listed, so it was not dropped.
- One instance so far, but the cause sits in the program's check, the brief's wording and the fixed log text, so it can recur. Two fixes would each have prevented #1.

## Patterns
One group: the Analyst's name fails the roster check (#1).

Shown (from the files):
- The packet's roster reads "Systems Analyst: CONSULTED, then benched..." (work/T001/packets/s001-packet.md). The check accepts only "Development Systems Analyst" or its ids (run_pipeline.py 646-671). The other ten roster names matched.
- Not dropped: ledger row T001-s001-consult-analyst exits 0, and its reply is "CONSULT-REPLY: AGREE". All 11 consultation logs contain a CONSULT-REPLY line (10 AGREE, the Asset Curator DISAGREE). The consultation claims hold; only the name failed.
- The program's own text uses both names. The starting brief says "the Systems Analyst that the program starts" (run_pipeline.py 1082), and the messages to the user say "Systems Analyst" (1972, 2036). The role file (development-producer.md, section 7) and the check say "Development Systems Analyst". The brief's only roster example is "Systems Designer" (1087).
- Automatic send-back: history.md records "sent back automatically (attempt 1 of 3)". The retry started at 04:59:52, one second after #1, passed every check, and reached H0. No later entries.
- No question was shown: the NEXT.md copy saved before the H0 question is the opening question (pipeline_state/next_history/20261209T050115808294Z.md).
- Cost: the first run 0.320 USD; the retry 0.198 USD (ledger), about a third of the 0.57 USD spent when the H0 message was written. The retry rewrote the packet, not only the roster line: a budget row label and "back to you" changed too.
- #1's evidence omits the packet with the failing line. The step log keeps only the last 1,500 characters of the Producer's final message (orchestration/log_summary.py line 59).

Suspected (not shown):
- The same mismatch will reappear in later starting packets, because the brief and the program use different names.

## Insights
- The log's action text is a constant (run_pipeline.py 1365-1378). It is written before advance() decides on the automatic send-back (2430-2436), and that send-back writes no entry. So every roster send-back is logged as "the user was asked", and failures.md never shows automatic send-backs; only history.md does.
- Automatic retries run before any budget exists. budget_usd is created as None (2337) and set only by the user's own answer, so the budget check (2422) does not apply. The limits are the per-run cap (2.00 USD, pipeline.json line 18) and three retries (line 226). From those caps (inference): up to four Producer runs before the user sees the box. The two runs here cost 0.20 and 0.32 USD.
- The Analyst's role id is "development-development-systems-analyst", the only doubled prefix in the crew. The Producer's short name matches the brief's own wording (inference: the likely cause).
- The send-back text asks the Producer to rewrite the whole packet (2117). So one missing name cost a full run; that is likely why the retry cost 0.198 USD (inference).

## Proposed fixes
Ranked by entries each would have prevented:
1. Name the exact roster names in the starting brief (run_pipeline.py template, lines 1082 and 1087): list the eleven names the check uses, and write "Development Systems Analyst" in the budget sentence. Would have prevented #1. `untested`: it depends on the Producer copying the names.
2. Accept the short name in the check (roster_line, 646-650): also match "Systems Analyst" for the Analyst. Would have prevented #1. Works alone or with fix 1.
3. Write the true action text (log_reasons, 1365-1378; send-back branch, 2430-2436): pass the action in from the caller, and log each automatic send-back as its own entry ("sent back automatically, attempt n of 3; the box runs again without asking the user"). Prevents no entry, but makes #1's record true and covers every later send-back.
4. Add the packet to the evidence for packet-check reasons (run_box, 1312-1313). Would have listed work/T001/packets/s001-packet.md under #1. Prevents none.
5. Narrow the send-back instruction (send_back_lines, 2117) to "change only the roster lines named above". Could cut the retry cost (0.198 USD here). `untested`.
6. For you to decide: limit automatic retries before a budget exists, for example one retry for roster-only failures, or a provisional cap set in the H0 message. Prevents none; limits the worst case. `untested`.
7. Say in the H0 message when a box was refused and re-run, with the entry number. Prevents none. `untested`.
8. Stop write_roster from repeating each name (work/T001/roster.md reads "Critic: Critic: TASKED...", run_pipeline.py 682). Cosmetic; no effect on checks.

## Gaps
- No earlier entries or reports exist for T001, and no other task's failure log is in the project (only T001 found), so I cannot say whether this check has fired before.
- The full run log (agent_design/tests/logs/T001-s001-producer__20261209T045841Z.json) contains no "Systems Analyst" text. I searched it and read no further.
- I checked the CONSULT-REPLY lines of all 11 consultations, and the full reply text of the Critic and the Asset Curator. I did not judge the replies.
- Not traced: the H0 message says "Spent so far: 0.57 USD", while the ledger now totals about 0.60 USD with the Analyst's watch row (0.029). I did not establish when that figure was taken.
- Not counted as a failure: step 2 reused step 1's cost figures instead of re-running estimate_cost.py, as its own ISSUES line says. The figures are the same tool output, so I treat it as a disclosed shortcut.
- run_pipeline.py changed by about ten lines while I was reading it. I cite the current line numbers; the send-back logic I checked did not change.
- I did not read the Analyst's watch notes (work/T001/analyst/thoughts_01.md). They are another agent's output, not evidence for #1.
