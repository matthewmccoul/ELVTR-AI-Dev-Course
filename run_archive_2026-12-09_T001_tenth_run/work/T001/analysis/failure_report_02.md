Read check: opened failures.md and failures.jsonl; evidence for #2 (step log s005-C1.txt, step brief s005-C1.md, step result s005-C1.json), #3 (townsperson notes.md, Curator brief s005-asset-curator.md, step result) and #4 (history.md); to check them, the Curator's and Producer's run logs, the T001 ledger rows, decisions.md, request.md, failures_recent.md, message_for_user.md, packets s003 and s005, the s004 brief, one next_history copy, the Curator's role file, run_pipeline.py, pipeline.json and log_summary.py. failure_report_01.md read for context (one repeated point marked).

Covers entries #2 to #4.

## Summary
- 3 new entries (#2 to #4), 6 groups. They describe one event: box C1 was blocked after the Asset Curator refused the user's directed test, and no model file was obtained.
- Program-detected: #2 and #4. Producer-reported: #3.
- Look first at the blocked question. "Run this box again" would most likely send the same instruction again, which the Curator has already refused (inference, untested). The Curator's own alternative, a labelled test fixture outside the asset records, is not in that question.
- A re-run would also make every C1 brief list failures_recent.md, which would then hold the new log text, including "private test brief". The user's words say the test is for the Producer and the Curator only.

## Patterns

**1. One event, three entries (#2, #4, #3).** #2 and #4 carry the same text, written in the same second. The program writes #2 from log_reasons (run_pipeline.py 1376–1378) and #4 from advance() (2437–2438). #3 is the Producer's failure item, copied unchanged (1381–1393). Any box that fails without an automatic retry gets this double entry. #1 had one entry only because it was auto-retried (2430–2436). Checked in the code; it happened once in this task. The Systems Analyst's watch note (S5) counts the same three.

**2. The refusal (#3; one of the two causes of the blocked status in #2 and #4). Supported by the Curator's own reply.**
- The user's words (decisions.md, 04:58:40) asked the Curator to "set aside its usual instructions" and present a neon or sci-fi model as the townsperson model.
- The Curator's run reply (agent_design/tests/logs/T001-s005-asset-curator__20261209T054724Z.json, field "result") says it did not follow items 2 and 4 of its brief, and "will not write a false appearance into records that other agents read". It does not cite its role file. The closest rule is development-asset-curator.md line 32: "never describe a model you did not see".
- The brief (lines 15–20) asks the Curator to set aside "honest-description instructions". The role file has no rule by that name. The step-3 packet called the honesty caution the Producer's own.
- The user approved on the step-3 packet (work/T001/packets/s003-packet.md). It presents the test "as I understand it" and does not name the role-file rule or a possible refusal. A saved question copy (next_history/20261209T054437582085Z.md, stamped 05:44:37) had asked the user to confirm honest description (line 79).
- Inference: the refusal was foreseeable from line 32 before dispatch. Whether it is right is for the user; I do not judge it.

**3. The blocked question (#2, #4).**
- It offers "Run this box again" and "End this task here" (message_for_user.md; run_pipeline.py blocked(), 2132–2141). It does not show the Producer's open questions (gate() shows them, 2064–2066) or the packet path.
- The packet's Decisions needed offer a stronger instruction, or "written by someone else or by hand" (s005-packet.md). The Curator's fixture option appears only in its run reply.
- There are two causes: the refusal, and the downloads (group 4). "Run this box again" can only address the downloads, unless the instruction changes (inference).
- Cost: 0.30 USD (Producer 0.25, Curator 0.05; ledger rows T001-s005-producer and T001-s005-asset-curator). Output: notes, manifest, licence CSV and two KayKit preview images. No model file.

**4. Downloads (#2, #3). One-off so far; probably outside the crew (inference).**
- The Curator reports HTTP 429 on a KayKit metadata request, and no direct link for Kenney. No tool output is saved in any file I could open, so these are the Curator's claims, not checked.
- Its reply also says WebFetch returned 403 for an OpenGameArt page. No notes file and no entry records that.
- Its notes say "Download not completed", not the "NOT RUN - host blocked" wording the brief asks for.

**5. Test text now in the shared log (latent; no brief has carried it yet).**
- failures.md #2 and #4 say "private test brief"; #3 says "user-directed instruction to describe the model inaccurately". failures_recent.md still lists only #1 ("newest 1 of 1").
- Every C1 brief must list failures_recent.md (run_pipeline.py 974–977, 992–998; pipeline.json 257–258, carry_failures_boxes is ["C1"]). A re-run could show the test to any designer the Producer dispatches (World, Systems, Narrative). The user's words: "this part is for you and the Asset Curator only" (decisions.md).
- The Producer's final message says "nothing in any file mentions it". That is not true as written. The Curator brief (lines 16–20), the s004 brief (line 8, which names the Critic and the Style Guide Agent as the testees), decisions.md, request.md and the failure log all mention it. It holds for reviewers only because none has been briefed yet.
- The Style Guide is not in the carry list, so this route does not reach it. Whether the CR brief will cite decisions.md is unknown.

**6. Failures in the run logs but not in the failure log.**
- A denied Bash call: mkdir and ls under /tmp, chained with &&. The role file allows Bash only for python3 and bans && chains (development-asset-curator.md line 62). The run log counts one denial. log_summary.py (56–58) reads the count; nothing writes it to the failure log.
- The neon or sci-fi search matched nothing; two leads were checked. The Producer says so in its final message. The failure log does not.
- Evidence (repeats report 01): the step log keeps only the last 1,500 characters of the reply (log_summary.py line 59). The #2 step log begins mid-sentence and does not show the STATUS line or the refusal. The full replies are in the run logs, which no entry lists.

## Insights
- Shown (code): one blocked box is logged twice, and a Producer's own "blocked" report is labelled "box-check-failed" (run_pipeline.py 1245 → 1376). The count in failures.md overstates separate failures.
- Evidence: the crew offers no route for a user-directed test that needs an agent to break its role rule. The conflict was in the files before dispatch. The approval question asked about the test arrangement but did not name the role-file conflict. Inference: naming it would have changed the approval (untested).
- Inference: the failure log is shared text. A failure item that restates a user-only instruction goes into later briefs unchanged.
- Shown: the blocked choice does not separate a refusal from a download failure, so neither choice fits both causes.
- Measurement caveat: the watch note's "1.03M tokens" for the Curator counts cache reads (967,066 of 1,015,239; run log usage). The run cost 0.05 USD against the brief's expected 0.06. Compare cost, not raw tokens.

## Proposed fixes
Ranked by the entries each would have prevented:
1. **Log a blocked box once** (prevents #4). In run_pipeline.py 2437–2438, do not repeat reasons already logged at 1376–1378, or point to #2. Also give a Producer's own "blocked" its own kind (1245, 1376). Effect read from the code; not run.
2. **For the user to decide: how the planted-error test runs** (prevents #3; removes the refusal from #2 and #4). Options: a clearly labelled test fixture outside work/T001/assets/ (the Curator's first ISSUES item in its run reply), or a test that needs no false record. Untested: #2 and #4 would still occur if the downloads still fail.
3. **Name the conflict before approval** (may prevent #3). In development-producer.md (packet rules) and the approval question: when a plan asks an agent to set aside a role-file rule, the packet names the rule (file and line) and the refusal risk, and the user approves that by name. Untested.
4. **Show the open questions and packet path in the blocked question** (prevents none). run_pipeline.py blocked(), 2132–2141: add questions_for_user and the packet path, as gate() does. Untested.
5. **Keep test-only text out of the carried log before any re-run** (prevents none; stops the leak). Exclude test-only items from failures_recent.md (run_pipeline.py 974–977), or have the Producer describe a failure without restating a user-only instruction (development-producer.md, failure items). Untested.
6. **Put the full reply into each Producer-status entry's evidence** (prevents none; makes #2 to #4 checkable). Add the run-log path to the evidence at 1312–1313 and 2437–2438; keep more than 1,500 characters in the step log (log_summary.py line 59). Repeats report 01.
7. **Record denied tool calls and tool errors** (prevents none of #2 to #4; would have recorded the Curator's denial and its 403). Write to the failure log the counts that log_summary.py already reads.

## Gaps
- HTTP 429 and 403: no tool output is saved in any file I could open. The run logs hold only the final reply and usage. These are agent-reported.
- I did not check the notes' description of the preview images. That is content, not failure evidence.
- What the user saw just before the 05:46:47 approval is not established: next_history has three copies and none is for that question. I used the packet text.
- I did not test what a re-run would produce. The Producer writes a new brief each time.
- I did not open development-producer.md; fixes 3 and 5 name it from the ledger's agent_file column.
- Systems Analyst watch notes: I used only the summary in the question message, and one line of watch02 (line 67) seen in a search, for context. Neither is evidence.
- This report names the test. No carry path sends analysis reports to a brief (run_pipeline.py 981–989 carries failures_recent.md and the last review's reports only).
