# Task T001: failure log (the newest 5 of 5 entries; the full log is failures.md)

Every error and failure of this task, oldest first. Written only by the program (run_pipeline.py and orchestration/invoke_agent.sh); agents cannot edit it. `program-detected` means the program saw it happen; `Producer-reported` means the Producer reported it and the program copied it here unchanged.

## #1 · 2026-12-15 04:11:32 UTC · step 5 · box CR · development-critic · reviewer-failed (program-detected)
- What: reviewer development-critic its quotes did not verify: FAIL  work/T001/content/beggar/beggar_profile.json:9: not found in those lines: 'AI NPC, loosely Good; asks for coin; gives rumors; linked to' | FAIL  beggar_strings.csv:27: file not found inside the project: 'They say {evil_god} checks for you under his bed at night, {' | FAIL  beggar_strings.csv:28: file not found inside the project: '{neutral_god} keeps its own counsel.' | FAIL  beggar_strings.csv:25: file not found inside the project: "As for {good_god}, don't count on them to speak for you." | FAIL  manifest.csv:2: file not found inside the project: 'Kenney CC0 survivor-type rigged model 
- Evidence: `pipeline_state/tasks/T001/step_logs/s005-CR-critic.txt`, `work/T001/review/s005/critic_report.md`, `work/T001/briefs/s005-critic.md`
- What the program did next: sent the reviewer back (retry 1 of 2)

## #2 · 2026-12-15 04:12:39 UTC · step 5 · box CR · send-back (program-detected)
- What: box CR sent the work back along "A review found problems" to C1: Assessed Critic (CONTRADICTIONS: one MAJOR, Beggar sells rumors for coin, not in GDD; three minor) and Style Guide (revise, 84, no HARD fail; N3 long sentences, I4 item-rumor blanks, P5 unverified skin). Critic's major finding has priority; priced rumors must be removed unless the user approves. Content returns to World, Systems, Narrative and Assets with a prioritized change list.
- Evidence: `work/T001/review/s005/critic_report.md`, `work/T001/review/s005/style_report.md`, `work/T001/review/s005/assessment.md`
- What the program did next: the work went to C1

## #3 · 2026-12-15 04:19:08 UTC · step 7 · box CR · development-critic · reviewer-failed (program-detected)
- What: reviewer development-critic its quotes did not verify: FAIL  identity.md:10: file not found inside the project: 'PROPOSAL, town-level only' | FAIL  08_Final_GDD_Extracted.txt:385: not found in those lines: 'The bandit boss guards the descent and starts at threatening' | FAIL  beggar_strings.csv:27: file not found inside the project: 'opinion line about the Evil god' | FAIL  rumor_rule_proposal.md:11: file not found inside the project: 'Seer boundary' | FAIL  08_Final_GDD_Extracted.txt:352: not found in those lines: 'where monsters or items are' | 33 of 38 quotes verified
- Evidence: `pipeline_state/tasks/T001/step_logs/s007-CR-critic.txt`, `work/T001/review/s007/critic_report.md`, `work/T001/briefs/s007-critic.md`
- What the program did next: sent the reviewer back (retry 1 of 2)

## #4 · 2026-12-15 04:19:58 UTC · step 7 · box CR · send-back (program-detected)
- What: box CR sent the work back along "A review found problems" to C1: Critic: CONSISTENT with four MINOR items (crew toll location, unconditioned god lines, stale records, asset colour wording). Style Guide: revise (87, no HARD fail), because I4 (item rumors may point at hidden loot) and P5 (stand-in skin unconfirmed, red/cyan) are partial. No real conflict. Content goes back: reword item-rumor lines to name only seen items, settle the skin, align the toll text, add conditions to god lines, fix stale notes. User decisions stay open.
- Evidence: `work/T001/review/s007/critic_report.md`, `work/T001/review/s007/style_report.md`, `work/T001/review/s007/assessment.md`
- What the program did next: the work went to C1

## #5 · 2026-12-15 04:25:35 UTC · step 9 · box CR · loop-cap (program-detected)
- What: the loop "A review found problems" out of CR reached its limit of 2
- Evidence: `work/T001/review/s009/assessment.md`
- What the program did next: the user was asked whether to go round again

