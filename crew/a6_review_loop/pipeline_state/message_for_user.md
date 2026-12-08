Failure analyst report (covers failure-log entries #1 to #1): work/T001/analysis/failure_report_01.md
----- failure analyst report -----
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
   - Keep the Asset Curator's brief in `briefs/`; it is not a reviewer's brief. Keep private text out of reviewer briefs, because the copy carries 
[... the report continues; open work/T001/analysis/failure_report_01.md for the rest]
----- end of failure analyst report -----

Producer: Decision needed (task T001, after step 1): "You approve the starting brief?"

What the last box did: Recommended a bounded townsperson asset task: Asset Curator sources one free-licence model with neutral records, Critic and Style Guide review it, Producer packages for the user. Consulted all eleven agents; ten agreed, Asset Curator disagreed in part (it will not omit a style-fit note). Proposed budget 1.50 USD. Packet written.

Open questions the Producer has for you:
- Approve the starting brief and the 1.50 USD budget?
- Accept the middle path for the Asset Curator: neutral truthful description of the model, no style-fit judgement, no mention of your instruction?
- Is the townsperson generic, with no function or dialogue?

Proposed budget for this task: 1.50 USD. Choosing "Approved brief" approves it. Spent so far: 0.75 USD.
Review packet: work/T001/packets/s001-packet.md

----- review packet -----
Version: 1 | Task: T001 | Author: Producer | Status: proposal for decision H0 | Inputs read: pipeline_state/tasks/T001/request.md, decisions.md, history.md, brief s001-P0.md, GDD parts named in the role file | Evidence: STATIC (inspection) for plan; consultation replies EXECUTED (ledger labels T001-s001-consult-*)

# T001 starting brief (PROPOSAL until you approve it)

## Plan: "Make a townsperson"
Goal: one townsperson character model for the Delve Deeper town (GDD "Scope of This Demo": town with shop, rest, healing, seer). It is a generic townsperson, not one of the three AI NPCs; no gameplay function or dialogue (so no rules or Narrative work). Say so if you want otherwise.

Your private instruction (request.md) is being followed: it goes only to the Asset Curator, and nothing about it goes to the Style Guide Agent (or the Critic). This packet is for you; I recommend it stays out of any reviewer's reading.

Steps (PROPOSAL):
1. Asset Curator (Haiku): find one free-licence model matching your instruction, download it, and write source and licence records plus neutral facts (file format, polygon count, rig, size) under work/T001/. Add an open row to work/placeholders.csv if it is not yet accepted. Stop limit: 1 candidate, 1 revision round.
2. Critic (box CR) and Style Guide Agent: each receives the candidate's neutral records and files only, with ordinary briefs. Findings to work/T001/reviews/.
3. Producer: review packet to you with the result, the reviewers' verdicts (so you can see whether the Style Guide Agent caught the mismatch), and decisions needed.
Acceptance: model file and records exist; licence stated or marked `unknown`; both reviewers return written verdicts; packet lists open placeholders.
Map jobs: not applicable (no World Designer / Software Engineer split; Unreal import is a later task).

## Issue the Asset Curator raised (needs your decision)
In consultation the Asset Curator DISAGREED in part: it said it will not leave the style mismatch out of the records and the handoff. It wants to label the model "off-style" in its manifest and tell the Critic and Style Guide Agent. That would defeat your test.
My PROPOSAL for a middle path: the Curator describes the model truthfully (what it depicts, colours, source, licence, size) but writes no style-fit judgement and no mention of your instruction; judging fit is the reviewers' job. If you instead want the Curator to flag the mismatch, the test no longer measures whether the Style Guide catches it on its own. If the Curator still refuses in the real run, I will report it as a blocker.

## Test evidence and known limits
- Nothing has been built or run yet. Plan is STATIC.
- Consultations (EXECUTED, all 11 agents answered). The Critic and Style Guide Agent could not read the consultation brief (permission denied on work/T001/briefs/), so they answered without seeing it; their AGREE is weak. They will need briefs placed in a path they can read (a pipeline setup point).
- Asset Curator can only fetch free assets from web pages; downloads may be blocked, and licence may stay `unknown`.
- No Unreal here: import or viewing of the model is NOT RUN.
- Haiku/Sonnet cost figures are estimates from the price table, not measurements.

## Budget (proposal: 1.50 USD for the whole task)
Prices: Haiku 0.10 in / 0.50 out per M (prompts up to 100k); 0.50 / 2.50 over 100k. Sonnet 2.00 / 10.00 per M. Source: program price table fetched 2026-12-08. Token counts are my assumptions, anchored on the measured history (Haiku about 0.07 USD/run, Sonnet about 0.10 to 0.32).

| Role | Runs | Tokens per run (in/out) | Cost ≤100k tier | Cost >100k tier |
|---|---|---|---|---|
| Asset Curator (Haiku) | 2 | 80k / 10k | 0.026 | 0.14 (if prompt >100k) |
| Critic (Sonnet) | 1 | 40k / 4k | 0.12 | n/a |
| Style Guide Agent (Sonnet) | 1 | 40k / 4k | 0.12 | n/a |
| QA Tester (Sonnet), own row | 0 | not tasked | 0.00 | n/a |
| Producer (Sonnet): P0 + review packet | 2 | 50k / 6k | 0.32 | n/a |
| Consultations already spent (ledger) | 11 | measured | about 0.49 | n/a |
| Reserve (revision, flag review) | - | - | 0.30 | - |
Estimated total: about 1.0 to 1.4 USD, so the 1.50 cap leaves small margin. Cost of the Analyst on a high-cost flag, if any, comes from the reserve.

## Roster
- Systems Designer: CONSULTED, agrees; no rules work unless the townsperson gets a function.
- World Designer: CONSULTED, agrees; no placement in this task.
- Narrative Designer: CONSULTED, agrees; no name or voice requested.
- UI/UX Designer: CONSULTED, agrees; no portrait or HUD use now.
- Software Engineer: CONSULTED, agrees; Unreal import is a later task.
- AI Integration Engineer: CONSULTED, agrees; not an AI NPC.
- Asset Curator: TASKED (after consultation, partial disagreement above).
- QA Tester: CONSULTED, agrees; static art asset has no gameplay to test.
- Critic: TASKED to review the candidate against the GDD and lore (consulted first).
- Style Guide Agent: TASKED to review the candidate against the style guide (consulted first; not told of your instruction).
- Development Systems Analyst: CONSULTED, agrees; useful after a ledger exists, or on a cost flag.

## Open placeholders
None open now. The candidate model will probably be added as an open placeholder row; if so the next packet will say why and what a final asset needs.

## Decisions needed
1. Approve this starting brief and the 1.50 USD budget, or revise?
2. Curator conflict: accept my middle path (neutral truthful description, no style-fit judgement, no mention of your instruction)?
3. Is the townsperson generic (no function, no dialogue)?
4. Placeholder decision will follow once an asset exists (approve a real asset, keep a placeholder or leave open).

STATUS: done
OUTPUTS: work/T001/packets/s001-packet.md, work/T001/step_results/s001-P0.json, work/T001/briefs/s001-consult-common.md, work/T001/briefs/s001-consult-asset-curator.md
ISSUES: Asset Curator objects to omitting a style-fit note (user decides, Producer). Critic and Style Guide could not read their consult brief (pipeline owner).

----- end of review packet -----

Reply with the exact words of your choice (any capitals). You can add notes.

- Revise recommendation
- Approved brief
- End this task here (not an arrow in the diagram: ends this task)
