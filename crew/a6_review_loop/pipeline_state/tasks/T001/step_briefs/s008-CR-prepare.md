# Step 8 of task T001: box CR "Critic and Style Guide Agent: check new content", part 1 of 2: prepare the reviews
Written by run_pipeline.py (a program, not an agent) at 2026-12-15 09:14:30 UTC. You are development-producer.

New content has been generated. This box checks it with these reviewers. **You do not dispatch them.** Dispatching is refused in this part. You write each reviewer's brief and one request file; run_pipeline.py then runs every reviewer itself, at the same time, and brings you both reports in part 2.

**Private instructions.** If the user's words (request.md, decisions.md) say something is only for you and certain agents, it must not appear in any other agent's brief, a reviewer's included, in your own words either. A reviewer reads its copy of its brief and the files the brief names; it may not read the user's records or the other agents' briefs. run_pipeline.py refuses a brief for a reviewer that is not given the user's words if it copies six or more of them in a row.

## Read first
- `pipeline_state/tasks/T001/request.md`, `pipeline_state/tasks/T001/decisions.md` and `pipeline_state/tasks/T001/history.md`: what the user asked, what they decided, the boxes run so far.
- `pipeline_state/tasks/T001/failures.md`: the failure log (what has gone wrong so far in this task).
- `03_DEVELOPMENT_WORKFLOW.mmd`; 02_GAME_DEVELOPMENT_PROCESS.md, section 3, and the two reviewers' role files. This box has two Producer runs (prepare, then decide); the program runs both reviewers itself.

## The new content (outputs of step 7, box C1)
- `work/T001/briefs/s007-narrative-designer.md`
- `work/T001/briefs/s007-asset-curator.md`
- `work/T001/beggar/identity.md`
- `work/T001/beggar/lines.csv`
- `work/T001/beggar/narrative_notes.md`
- `work/T001/beggar/beggar.glb`
- `work/T001/beggar/beggar_texture.png`
- `work/T001/beggar/make_beggar.py`
- `work/T001/beggar/previews/front.png`
- `work/T001/beggar/previews/side.png`
- `work/T001/beggar/previews/back.png`
- `work/T001/beggar/previews/threequarter.png`
- `work/T001/beggar/previews/idle_frames.png`
- `work/T001/beggar/manifest.csv`
- `work/T001/beggar/licence.csv`
- `work/T001/beggar/asset_notes.md`
- `work/T001/beggar/run_make.log`
- `work/T001/beggar/run_preview.log`

## The reviewers
- **development-critic** (critic): checks the new content against the GDD and work/lore.md for contradictions. It reads: `08_Final_GDD_Extracted.txt`, `work/lore.md`. Its brief: `work/T001/briefs/s008-critic.md`. Its report must go to exactly `work/T001/review/s008/critic_report.md`.
- **development-style-guide** (style-guide): scores the new content against work/inputs/style_guide.md with reasons and a verdict; assets that are open rows of the placeholder register work/placeholders.csv get the allowance in section 10 of the guide. It reads: `work/inputs/style_guide.md`, `work/placeholders.csv (if it exists)`. Its brief: `work/T001/briefs/s008-style-guide.md`. Its report must go to exactly `work/T001/review/s008/style_report.md`. Its brief must also name: `work/inputs/style_guide.md`. While any placeholder is open it must also name: `work/placeholders.csv` (the register of assets that stand in for real ones; the reviewer matches the candidate's files against it).

## The previous review round (step s006, round 1, arrow "A review found problems")
Each reviewer's brief must list that reviewer's own previous report, so it can see what it found before and whether it was fixed:
- development-critic: `work/T001/review/s006/critic_report.md`
- development-style-guide: `work/T001/review/s006/style_report.md`
- the assessment that followed it: `work/T001/review/s006/assessment.md`

## What to write
1. One brief for each reviewer, at the path above (task ID, source and version references, the files to check, the exact output path, acceptance criteria (the word "accept" must appear), and a stop limit (the word "stop" must appear). Links, not pasted text.
2. The request file `work/T001/review/s008/request.json`, exactly in this form:

       {
         "reviews": [
           {
             "role": "development-critic",
             "brief": "work/T001/briefs/s008-critic.md",
             "output": "work/T001/review/s008/critic_report.md"
           },
           {
             "role": "development-style-guide",
             "brief": "work/T001/briefs/s008-style-guide.md",
             "output": "work/T001/review/s008/style_report.md"
           }
         ]
       }

run_pipeline.py checks the request file and the briefs. If anything is wrong you get one message saying exactly what, and a second chance that needs only the request file rewritten.

## When you finish
Write `work/T001/step_results/s008-CR-prepare.json` as JSON: {"status": "done", "summary": "<120 words or fewer>", "outputs": [your brief and request paths], "questions_for_user": [], "failures": []}. "failures" lists anything that went wrong that only you can see, each as {"summary": "...", "evidence": [paths]}; empty if none.
Then end with STATUS, OUTPUTS, ISSUES.

## Step data (also read by run_pipeline.py's checks)
```json
{
 "task": "T001",
 "step": 8,
 "box": "CR",
 "phase": "prepare",
 "roles": [],
 "label_prefix": "T001-s008-",
 "result": "work/T001/step_results/s008-CR-prepare.json",
 "request": "work/T001/review/s008/request.json",
 "reviewers": {
  "development-critic": {
   "brief": "work/T001/briefs/s008-critic.md",
   "output": "work/T001/review/s008/critic_report.md"
  },
  "development-style-guide": {
   "brief": "work/T001/briefs/s008-style-guide.md",
   "output": "work/T001/review/s008/style_report.md"
  }
 },
 "arrows": [],
 "budget_needed": false
}
```
