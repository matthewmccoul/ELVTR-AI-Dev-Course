# Step 6 of task T001: box CR "Critic and Style Guide Agent: check new content", part 2 of 2: assess the reviews
Written by run_pipeline.py (a program, not an agent) at 2026-12-12 01:29:18 UTC. You are development-producer.

Every reviewer has finished and its report has been checked by the program (the file exists, is complete and was written this round).

## The reports, labeled by who wrote them
- **development-critic** (verdict: CONTRADICTIONS): `work/T001/review/s006/critic_report.md`
- **development-style-guide** (verdict: revise): `work/T001/review/s006/style_report.md`

## The decision is already made, by the program
The arrow is **"A review found problems"** (to World, Systems, Narrative and Assets: create). At least one reviewer did not pass it. You cannot change it and you do not choose it. Do not add a "next" key.

## What to write
`work/T001/review/s006/assessment.md`: your assessment of this round. Read both full reports first. It must:
- name each report by its path;
- say what each reviewer found, in your words, and where the two reports conflict or overlap;
- say how this round's conflicts are to be handled (for example which reviewer's demand takes priority, and why, or how both can be met);
- if the content is going back for changes: say plainly what the content team must change, in priority order. The content team receives both full reports and this assessment;
- if it passes: say what carries forward (any caution a reviewer raised that is not a blocker).

## When you finish
Write `work/T001/step_results/s006-CR-decide.json` as JSON: {"status": "done", "summary": "<120 words or fewer>", "outputs": [the assessment path], "questions_for_user": [], "failures": []}. "failures" lists anything that went wrong that only you can see, each as {"summary": "...", "evidence": [paths]}; empty if none.
Then end with STATUS, OUTPUTS, ISSUES.

## Step data (also read by run_pipeline.py's checks)
```json
{
 "task": "T001",
 "step": 6,
 "box": "CR",
 "phase": "decide",
 "roles": [],
 "label_prefix": "T001-s006-",
 "result": "work/T001/step_results/s006-CR-decide.json",
 "assessment": "work/T001/review/s006/assessment.md",
 "reports": {
  "development-critic": "work/T001/review/s006/critic_report.md",
  "development-style-guide": "work/T001/review/s006/style_report.md"
 },
 "arrows": [],
 "budget_needed": false
}
```
