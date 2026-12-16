# Brief s007-narrative-designer: revise the Beggar's identity and lines after review
Task: T001 | Step 7, box C1 (revision round 1 of 1) | Owner: development-narrative-designer | From: Producer | Version 1

## Goal
Revise your own s005 files to answer the review. Edit in place; keep what passed (terse voice, no stage or score named, 20 rows, unique ids, lines under 30 words). Everything stays PROPOSAL.

## Earlier findings to carry (read each)
- `pipeline_state/tasks/T001/failures_recent.md`: recent failure log of this task (program-detected exits and the review send-back; no action for you).
- `work/T001/review/s006/critic_report.md`: Critic report (1 MAJOR, 6 MINOR) with line-numbered quotes.
- `work/T001/review/s006/style_report.md`: Style Guide report (accept, 93; optional fixes).
- `work/T001/review/s006/assessment.md`: my prioritised change list; follow items 1 to 4 and 7.

## Inputs
- `pipeline_state/tasks/T001/request.md`, `pipeline_state/tasks/T001/decisions.md`
- Your own files: `work/T001/beggar/identity.md`, `work/T001/beggar/lines.csv`, `work/T001/beggar/narrative_notes.md`
- `work/inputs/style_guide.md` sections 6 and 7; `work/inputs/references/information_rules.md`

## Required changes (priority order)
1. MAJOR (Critic #1): remove the claim that the Beggar knows "who went in and who came out" (identity.md:40 and :18). Keep only generic town talk (prices, goods, weather, what is said in the square). Make identity.md:42 and narrative_notes.md:39 agree: how each watcher knows things is an open GDD item for the user, not settled here. Re-check lines.csv rows around :10 ("boots going in") and :12 against this; reword if they imply he watches entrances.
2. Critic #2: fix the "hedged in all stages" claim in the notes and the allied line's context label (lines.csv:20), or hedge that line.
3. Critic #3: add a plain `{rumor}` friendly-stage line (replace or re-purpose one row so the total stays 20 rows, or add a 21st only if you state why in the notes). Do not state god behaviour beyond authored interventions.
4. Critic #4: label the gate, well and stairs as town-layout PROPOSALS for the World Designer, or drop "stairs".
5. Optional (Style N1): a little wheedling in lines.csv line 19.

## Acceptance criteria
CSV parses (run via `orchestration/run_check.sh python3 ...`, report EXIT); unique ids; no line over 30 words; each Critic item answered in a short "Revision log" section at the end of `narrative_notes.md` (item, what changed, line refs); no new invented mechanics.

## Output paths (edit in place)
`work/T001/beggar/identity.md`, `work/T001/beggar/lines.csv`, `work/T001/beggar/narrative_notes.md`

## Allowance and stop
About 20,000 tokens (Haiku; keep reads small). One pass only; then stop and report.

Start output with version, task ID, role, status, inputs read, evidence label. End with STATUS, OUTPUTS, ISSUES.
