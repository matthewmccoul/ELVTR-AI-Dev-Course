Version: 1 | Task: T001 | Author: Producer | Status: routing note (brief approved by "Engage approved brief") | Inputs read: request.md, decisions.md, history.md, s002 NEXT, failure analyst summary | Evidence: STATIC

# Routing at box P
- Approved: "Make a townsperson" (2.30 USD total; 1.40 spent; one revision round).
- Arrow: "Required systems accepted" to C1 (Asset Curator creates). No rules, UI or code work is needed.
- Curator task brief: `work/T001/briefs/s003-asset-curator.md` (carries your instruction; nobody else's brief does).
- Sequence: C1 Asset Curator, then CR (Critic and Style Guide), then QA static check, then your review.

## Test evidence and known limits
- Nothing run in this box (no dispatch allowed). The failure analyst reports (`work/T001/analysis/failure_report_01.md`) that the Critic and Style Guide could not read consultation briefs under `work/T001/briefs/`; the CR box copies briefs to a readable place and names them, so the s002 fix should hold. STATIC; untested.
- Remaining budget about 0.90 USD against the plan's remaining estimate of 0.94 to 1.41: tight. Stop limit applies.

## Decisions needed
1. Analyst fixes to `orchestration/invoke_agent.sh` (name the review copy in the prompt; log permission denials as failures; add a test) change the program, not this task. Do you want them, as a separate task? Narrowing the reviewers' deny rule is a privacy decision; I do not propose it.
2. Budget: remaining funds may not cover a revision round; approve more or accept the stop limit?

## Open placeholders
None open now.
