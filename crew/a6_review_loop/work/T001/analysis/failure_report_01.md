Read check: entry #1 (failures.md, failures.jsonl) and its evidence, work/T001/briefs/s001-consult-common.md and work/T001/step_results/s001-P0.json; the Critic, Style Guide and Asset Curator consult logs in full, the other eight searched for denials and reply lines; T001 ledger rows; orchestration/allowlists.json, invoke_agent.sh, log_summary.py; run_pipeline.py (lines 648-687, 1074-1095, 1645-1669, plus searches); pipeline.json; the T001 step brief, packet and Asset Curator brief. No earlier entries or reports exist for T001.
Covers entries #1 to #1.

## Summary
- 1 new entry (#1, Producer-reported). 1 group. A pattern, not a one-off: the same consultation template runs at box P0 in every task.
- The Producer is right, and the run logs confirm it: the Critic and the Style Guide Agent were each denied their consultation brief, and both answered AGREE without it.
- The cause is a deny rule in the program's config, working as written. It blocks `work/*/briefs/`, and the consultation template writes every consultation brief into that folder.
- Look first at: those two AGREE votes did not come from reading the brief. They cost 0.21 USD (43% of consultation spend), and the roster rule counts them as "consulted". The fault is in the program, not in a role file (Fix 1).

## Patterns

### Group 1: reviewers consulted without their brief (#1)
Verified (Producer-reported; the logs confirm it):
- `agent_design/tests/logs/T001-s001-consult-critic__20261208T084856Z.json` and `...-style-guide__20261208T084852Z.json` each show one denied Read of `work/T001/briefs/s001-consult-common.md`. Both replies say so and end "AGREE (no job for me now)".
- The other eight consult logs show no denial. The Asset Curator (no deny) read its brief; its reply quotes it.
- Each reviewer run had two turns, as the Asset Curator's did. So the denied read was probably its only tool call. [inference]
- No later failure traces to #1. No send-back is recorded.

Cause (proven from config and code):
- `orchestration/allowlists.json` `_deny` gives both reviewers `Read(./work/*/briefs/**)`. Its comment says this keeps a private instruction from the Style Guide Agent.
- That instruction is in `work/T001/briefs/s001-consult-asset-curator.md` (line 3). The common brief has none. So the rule also blocks an ordinary brief.
- `run_pipeline.py` line 1054 tells the Producer to write every consultation brief to `work/{tid}/briefs/`. The T001 step brief repeats this (line 18). `invoke_agent.sh` applies the deny in every mode (lines 135-137).
- The review box avoids this. `run_pipeline.py` lines 1653-1658 copy each reviewer's brief to `work/{tid}/review_briefs/`, which the deny does not cover. Consultations get no such copy.

Silence and roster (proven):
- No failure entry is written for a denial. `invoke_agent.sh` logs only guard refusals, timeouts and non-zero exits. `log_summary.py` prints `permission_denials=N` to the command output and nowhere else. The ledger has no such field, and `run_pipeline.py` never reads it. So #1 rests on the Producer's report alone.
- `run_pipeline.py` line 656 counts any ledger row whose label contains "-consult-" as consulted. Blind runs pass.

Cost (computed from the ledger):
- The two blind runs cost 0.2096 USD of the 0.4886 USD spent on all eleven consultations (43%).
- No recorded decision changed: both reviewers stay TASKED. The step summary's "ten agreed" includes the two blind replies (eight clean, two blind).

Classification: a design problem in the program's consultation template, deny rule and roster check. Not a one-off. [inference] `consult_boxes` in `pipeline.json` is `["P0", "P"]`, and the roster rule requires all eleven agents to be consulted. So any task that reaches P0 should hit the same two denials until the template or the deny changes. Seen once so far (T001).

### Suspicions (not proven)
- Possible test leak. The deny covers neither `work/*/packets/**` nor `work/*/step_results/**`. The packet (line 8) and the step result (questions_for_user, item 2) both refer to the private instruction. No log shows a reviewer reading them. The deny names Read and Edit only, so the logs cannot show whether Grep or Glob reach the same files.
- Generic dispatch. The "Dispatching" block (`run_pipeline.py` lines 1085-1090) has the Producer write every job brief to `work/{tid}/briefs/`. A Critic or Style Guide job sent that way would be blind for the same reason. Not seen in T001.
- The review box should be unaffected, since reviewers there read copies. Not run in this task; untested.

## Insights
- The rule is broader than its purpose. Its comment says it hides other agents' briefs. A consultation brief is the reviewer's own brief, so the rule blocks what the reviewer needs.
- The fix already exists in part. The review box copies briefs out of the denied folder; consultations and generic dispatch never got that step. [inference: the copy appears to have been added for reviews only; I cannot see the history.]
- The reply format left no honest value for "brief unread". The consult prompt (`invoke_agent.sh` line 132) allows only AGREE or DISAGREE on the last line, so two reviewers who had not read the brief could only say AGREE. [proven from the prompt text]
- Only the program can fix this. The reviewers asked for the brief's text or for read access. The Producer can do neither, because the consult prompt names only the brief path.
- A run that exits 0 is treated as clean. Failure checks look at exit codes, timeouts and guard refusals. Any agent under a deny rule could fail this way and be recorded as a normal run. [inference for other agents]
- The copy protects a folder, not content. Whatever the Producer writes into a reviewer's brief reaches that reviewer. [inference]
- The user's test depends on reviewers not learning the private instruction. The Asset Curator's brief says they must not be told (line 3). The deny protects that one brief; the packet and step result are open. Whether the Style Guide Agent may read those is the user's decision. [inference about the test's design]

## Proposed fixes
Ranked by entries prevented, then by what else each changes. Nothing has been run, so all three effects are `untested`. I have not edited anything.

1. Give consultations the review box's copy step. Prevents #1 (both denials).
   - Where: `run_pipeline.py` near line 1054, and `invoke_agent.sh` consult mode (lines 131-134). For reviewer roles, copy the brief to `work/<tid>/review_briefs/` and give the reviewer that path.
   - Keep the Asset Curator's brief in `briefs/`; it is not a reviewer's brief. Keep private text out of reviewer briefs, because the copy carries whatever is written.
   - Would also cover generic dispatch if the same copy is used there.
   - Effect: `untested`. Owner: pipeline owner (program change).

2. Narrow the deny to the private material. Prevents #1. It changes what reviewers can read, so the user decides.
   - Where: `orchestration/allowlists.json` `_deny`, for `development-critic` and `development-style-guide`.
   - Deny the file that holds the private instruction, or keep such briefs under `pipeline_state/` (already denied) if the program writes them. Decide whether `packets/` and `step_results/` stay closed to reviewers.
   - Effect: `untested` (path matching; Grep and Glob).

3. Record denials, and stop counting blind consults as consulted. Prevents none of the denials. It would have made #1 program-detected.
   - Where: `invoke_agent.sh`, after the run: read `permission_denials` from the run log and write a program-detected failure through `failure_log.py`. `run_pipeline.py` `check_roster` (line 656): skip consult runs that recorded a denial on their brief. The step summary: count clean and blind replies separately.
   - Risk: on its own it sends the packet back up to three times, about 0.21 USD per round at observed prices, and each round is blind again. Do it only after Fix 1.
   - Effect: `untested`.

Decision for the user: whether to pay about 0.21 USD to re-consult the two reviewers once Fix 1 is in.

## Gaps
- The run logs hold final results, not transcripts. "One tool call each" is inferred from two turns and one denial.
- Not checked: whether Grep or Glob reach the denied folder. No log shows it.
- Not checked: what the Producer's output showed at consult time. Its own step log says it saw the denial, so I took that as seen.
- The eight clean replies: I checked their reply lines and denial counts, not their full text.
- Entry #1 cites the brief and the Producer's own step result. The step result is not independent evidence. The independent evidence (the run logs) is not in the entry. The entry's claim itself is supported.
- Recorded nowhere: the denial as a program event, the cost of the blind runs, and the roster's acceptance of them.
- The Asset Curator's DISAGREE on the Producer's middle path is in the packet, not the failure log. I did not classify it as a failure.
- Costs are the ledger's `cost_usd` values (Claude Code's own estimates), not invoice figures.
- This session has no shell, so I could not run `ls`. I confirmed the written file with Glob.

STATUS: done
OUTPUTS: work/T001/analysis/failure_report_01.md
ISSUES: The Write tool needs an absolute path, so I used the absolute form of the brief's path under this crew folder (the only one without an [old] tag); it is the same file. No `ls` tool here; existence confirmed with Glob. Fix effects are untested; the one user decision is under Proposed fixes.
