# Brief s005-narrative-designer: the Beggar's identity and lines
Task: T001 | Step 5, box C1 | Owner: development-narrative-designer | From: Producer | Version 2 (re-run of s004; the earlier run died on a usage limit, no output exists)

## Goal
Write the Beggar (GDD "Watchers and Town Characters": AI NPC, loosely Good, asks for coin, gives random rumors that grow more accurate and helpful with his liking). Static text only. No runtime profile.

## Earlier findings to carry (read each)
- `pipeline_state/tasks/T001/failures_recent.md`: recent failure log of this task (the entries are usage-limit/exit-code failures of the earlier attempt, not content problems).

## Inputs (read)
- `pipeline_state/tasks/T001/request.md`: the user's request.
- `pipeline_state/tasks/T001/decisions.md`: the user's decisions.
- `work/inputs/style_guide.md`: sections 0, 6 (N1 to N6), 7 (information rules).
- `work/inputs/references/information_rules.md`, `work/inputs/references/gdd_identity_passages.md`.
- GDD parts named in your role file (already in your context).

## Outputs (exact paths)
1. `work/T001/beggar/identity.md`: name; 2 to 4 sentence backstory using only the surface premise (a mining town broke into an old dwarven mine; no dwarf-colonist secret); voice notes; allowed knowledge and forbidden revelations; a short physical description (build, age, clothes, props, colours) for the Asset Curator to model. Mark all of it PROPOSAL.
2. `work/T001/beggar/lines.csv`: columns `string_id,speaker,context,text,status`. For each of the five favor stages (hostile, threatening, neutral, friendly, allied) write four lines: greeting, ask_for_coin, rumor, farewell (20 rows). Status `proposed`. Blanks only as `{item}`, `{target}`, `{place}`, `{amount}`, `{god}` style (N5). Rumor lines use a blank for content; do not promise rumor accuracy or favor effects (rules TBD). Lines under 30 words, sentences under 20 (N3), no slang or meta (N2), exclamation marks only for threats (N4). Include a god-opinion rumor variant for the friendly stage if it fits (GDD example "I'll bet {god} curses your name").
3. `work/T001/beggar/narrative_notes.md`: short notes, questions for the Producer, evidence labels.

Write `identity.md` first (the Asset Curator reads its physical description).

## Acceptance criteria
Files exist; CSV parses with python3 (check via `orchestration/run_check.sh`, report EXIT); exactly 20 data rows with unique ids; no line over 30 words; no unfilled invented mechanics; backstory consistent with the GDD.

## Allowance and stop
About 25,000 tokens total. One pass; one revision round after review, then stop and report.

Start output with version, task ID, role, status, inputs read, evidence label. End with STATUS, OUTPUTS, ISSUES.
