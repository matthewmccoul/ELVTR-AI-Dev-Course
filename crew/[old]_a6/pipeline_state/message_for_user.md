Producer: Decision needed (task T001, after step 1): "You approve the starting brief?"

What the last box did: Recommended T001: a crew-run fork (v2) of the Style Guide Agent, built through the pipeline for later A/B against the chat-written draft_v1. Eight steps: Asset Curator, Narrative, UI/UX, Critic, Producer assembly, Software Engineer proposal only, QA (executed demo), Analyst (A/B). Systems Designer, World Designer and AI Integration Engineer were consulted and benched (all AGREE). Budget 6.50 USD with table. Flags: assignment due date 22 Nov 2026 already passed, rubric unseen, Mordor files still missing, art direction and role choice left to the user.

Open questions the Producer has for you:
- Approve the starting brief and the 6.50 USD budget?
- Art direction: give your own palette/font/mood, or have the Asset Curator offer options?
- Who is the Style Guide Agent: new role, extended Asset Curator, or other?
- Quality threshold and loop cap (proposed 80 and two rounds)?
- The assignment due date (22 Nov 2026) has passed; does it still matter, and do you have the rubric?
- May the Software Engineer propose (not build) edits to the live workflow?
- How do you want to A/B v1 and v2?
- Mordor files: supply them or stop asking?

Proposed budget for this task: 6.50 USD. Choosing "Approved brief" approves it. Spent so far: 0.40 USD.
Review packet: work/T001/packets/s001-packet.md

----- review packet -----
version: 0.1
task ID: T001 (step s001, box P0)
author role: development-producer
status: PROPOSAL, waiting for the user's decision H0
inputs read: pipeline_state/tasks/T001/{request,decisions,history}.md; step brief s001-P0.md; 03_DEVELOPMENT_WORKFLOW.mmd; FORK_CHANGES.md; NEXT.md; 08_Final_GDD_Extracted.txt (Scope of This Demo; Demo Foundation; Coordination and Human Review; Token Budget; Constraints and Mitigation; Revision Planning Basis); work/inputs/* (assignment_6_brief.txt, class9_lecture_summary.md, draft_v1/README.md, producer_first_draft.md, style_guide.md first 40 lines); three consultation replies. NOT read: the GDD "03 AI Architecture" role table (only the heading was located, at line ~412; the role lines were not read; the brief's team list stood in for it), the draft's role file and .mmd, and agent role files other than through the brief.
evidence label: STATIC (inspection). Three consultations were EXECUTED (logs via the runner ledger, labels `T001-s001-consult-*`).

# T001 starting brief: a crew-run fork of the Style Guide Agent

## 1. What you asked, and how I read it
Your words: "Do a fork of the draft with the correct procedure, bringing the other agents in as required by the producer's instructions. We'll discuss more then. I will eventually want to a/b the two drafts."

Reading (PROPOSAL, correct me): the chat-written draft in `work/inputs/draft_v1/` is version A. It was made by the chat playing Producer, with no agents tasked and no approvals. Version B is built through this pipeline: owners write their own parts, the Critic checks them, QA tests them, and you approve at each gate. The two are then compared. Version A is left untouched.

## 2. Recommended first task (T001) - PROPOSAL
**Goal:** a Style Guide Agent v2 for *Delve Deeper* that meets Assignment #6 (Generator -> Evaluator -> Refiner; every rule from the GDD; Evaluator gives SCORE and REASON, never pass/fail alone; the loop corrects itself without you stepping in).
**Scope:** design documents and one executed demonstration. No Unreal work. No change to the live pipeline (a change proposal only, see step 6).
**Output folder:** `work/T001/` (v2) so that it sits beside `work/inputs/draft_v1/` for the A/B.

### Steps, owners, dependencies
| # | Owner | Output (under work/T001/) | Depends on | Stop limit |
|---|---|---|---|---|
| 1 | Asset Curator | `assets/palette_fonts_candidates.md`: 2-3 palette options and font options, each with a source and licence record; references plus "dislike" examples | your art-direction reply (decision 2) | 1 run + 1 revision |
| 2 | Narrative Designer | `narrative/voice_rules.md`: checkable voice rules for the 3 NPCs (Shopkeeper, Beggar, Mysterious Figure); lines only as examples | GDD NPC text | 1 run + 1 revision |
| 3 | UI/UX Designer | `ui/ui_style_rules.md`: checkable HUD, menu, dialogue and message-log rules from the GDD HUD list | step 1 | 1 run + 1 revision |
| 4 | Critic (box CR) | `reviews/critic.md`: verbatim, line-numbered quotes against the GDD and lore | steps 1-3 | loop cap 2, then you |
| 5 | Producer | `style_guide_v2.md`: assembly of the owners' rules with IDs; no new rules of my own | 1-4 | - |
| 6 | Software Engineer | `goal/` proposal (S0 only): how a Style Guide box and role would enter the pipeline (workflow diagram, pipeline.json, allowlists, role file). Proposal only; architecture change is yours to approve | 5 | S0 only; no build |
| 7 | QA Tester | `qa/style_eval_test.md`: (a) is each rule checkable; (b) an EXECUTED run of Generator -> Evaluator -> Refiner on 1 UI element and 3-5 Mysterious Figure/Beggar lines, scores with reasons logged | 5 | 1 run + 1 retest |
| 8 | Development Systems Analyst | `analysis/ab_comparison.md`: v1 vs v2 on cost, process, specificity, checkability, provenance; plus a verdict on every cost flag | 7 | 1 run |

**Who is the Style Guide Agent** is an open decision for you (see section 6). The lecture says an existing Art Director can serve. The crew has none. v1 chose a new role. I do not decide it.

**World Designer / Software Engineer split for maps:** not applicable (no map job in this task).

**Acceptance criteria for the task:** (1) every rule traces to a GDD passage or is marked "proposal pending your approval"; (2) the Evaluator returns a score and a reason for each rule; (3) one demonstration run exists with logs, labelled EXECUTED; (4) the Critic has no unresolved contradiction; (5) a packet returns to you before anything becomes the basis for further work.

**Revision bound:** one revision round per specialist, cap 2 on the Critic loop; at the bound I stop and report a blocker with work preserved.

**Difference from v1 (for the A/B):** v1's palette, fonts, 80 threshold and the new-role choice were Producer decisions. In v2 art direction, threshold and role choice stay proposals until your own message approves them (GDD human review gate).

## 3. Roster
- Systems Designer: CONSULTED then BENCHED. Replied AGREE: the rules are art and voice, not mechanics. Noted open gaps (score formula, output schema); I will route them to the Analyst/QA. May be consulted on score-formula fairness later.
- World Designer: CONSULTED then BENCHED. Replied AGREE: no layouts exist yet. Offered a later lighting-readability note once a floor layout is briefed.
- Narrative Designer: TASKED (step 2). Owns voice and tone rules.
- UI/UX Designer: TASKED (step 3). UI appearance is a lecture parameter.
- Software Engineer: TASKED (step 6). Proposal only in S0.
- AI Integration Engineer: CONSULTED then BENCHED. Replied AGREE: runtime pipeline only. Will take a separate brief if the Evaluator needs a validated JSON schema.
- Asset Curator: TASKED (step 1). Palette, fonts, licences, references.
- QA Tester: TASKED (step 7). Own cost row below.
- Critic: TASKED (step 4). Checks new content against GDD and lore.
- Development Systems Analyst: TASKED (step 8) and on every cost flag.

(Consultation replies: `work/T001/` runner ledger, labels `T001-s001-consult-systems-designer`, `-world-designer`, `-ai-integration-engineer`; total actual cost about 0.009 USD.)

## 4. Budget
Prices (step brief, Anthropic pricing page fetched 2026-12-03): Sonnet 5.5 input 2.00, output 10.00 USD per million tokens. Haiku 5.5: up to 100k prompt tokens, input 0.10 / output 0.50; over 100k, input 0.50 / output 2.50.
Assumption per Haiku run: 60,000 input and 8,000 output tokens (tier 1); 150,000 and 8,000 (tier 2). Source: my estimate against the GDD's 12,000 tokens per design task and the measured Haiku average of about 0.07 USD per run (these are my guesses, not measurements). Sonnet runs use measured averages from the brief's cost history: QA 0.37, Producer 0.60, Analyst 1.09, Software Engineer 0.20 per run; Critic is not measured per run in the history (live probe 0.10 floor), so I assume 0.40.

| Role | Model | Runs | Tier 1 (<=100k) | Tier 2 (>100k) | Basis |
|---|---|---|---|---|---|
| Producer (incl. P0 so far about 0.25) | Sonnet | 3 more | 1.50 | 1.50 | measured 0.50-0.60 per run |
| Asset Curator | Haiku | 2 | 0.02 | 0.19 | 60k/8k; 150k/8k |
| Narrative Designer | Haiku | 2 | 0.02 | 0.19 | same |
| UI/UX Designer | Haiku | 2 | 0.02 | 0.19 | same |
| Critic | Sonnet | 2 | 0.80 | 0.80 | assumed 0.40 |
| Software Engineer (S0 only, no coders) | Sonnet | 1 | 0.30 | 0.30 | measured 0.20, rounded up |
| **QA Tester** | Sonnet | 2 | 0.74 | 0.74 | measured 0.37 per run |
| Development Systems Analyst | Sonnet | 1 | 1.10 | 1.10 | measured 1.09 |
| Flag consultations (Analyst), reserve | Sonnet | up to 1 | 0.50 | 0.50 | reserve |
| Subtotal | | | 5.00 | 5.55 | |
| Reserve 25% (GDD Token Budget) | | | 1.25 | 1.39 | |
| **Total** | | | **6.25** | **6.94** | |

PROPOSED budget_usd for T001: **6.50** (covers tier 1 with reserve; if Haiku prompts cross 100,000 tokens we may reach about 6.94 and I would report it as a blocker rather than exceed 6.50). Each run keeps the 2.00 USD per-run cap and gets its own `DD_MAX_BUDGET_USD`. QA, the largest historical spender, is capped at one run plus one retest.

## 5. Test evidence and known limits
- Nothing in v2 has been written or run yet. Evidence in this packet is STATIC (my reading) plus three EXECUTED consultations that only gave opinions.
- The GDD's "03 AI Architecture" role table was not read (see inputs). I based the roster on the step brief's team list. The Critic should check this.
- **Assignment dates and text:** the assignment brief gives a due date of 22 November 2026, 11:59 PM ET. Today is 2026-12-03, so the date has passed. I do not know whether you have an extension; flagged for you.
- The assignment text is in `work/inputs/assignment_6_brief.txt` (v1 had only the lecture summary). It states four "DO NOTs", including "no binary pass/fail grading" and "do not intervene in the loop". Neither lecture summary nor v1 fully reflects the second one: v1 asks you for approval after the loop. I propose the loop run unattended up to the cap and you approve afterwards as the lecture's approval queue; please confirm that matches the rubric. The Specificity rule ("a stranger can tell which game") is built into acceptance criterion 1.
- v1's checklist says the rubric was not seen. I have not seen the rubric either.
- **Known gap (Mordor files):** `Mordor-Original-Manual.pdf` and `Mordor-Recovered-Community-Archive.zip` are still not in `work/inputs/`. No part of a style guide depends on them (Mordor appears only as a reference game). I will not fill anything from memory. This is re-offered: place them in `work/inputs/` or tell me to stop asking.
- Unreal and Google Drive are not reachable by any agent; font and asset licences must be confirmed by the Asset Curator from public sources (WebSearch only) and by you.
- No code is built in this task. The live pipeline is not changed.

## 6. Decisions needed
1. Approve this starting brief and the 6.50 USD budget, or ask for a revision.
2. Art direction (yours under the GDD gate): do you want to give a palette/font/mood direction, or should the Asset Curator offer 2-3 options for you to choose from? (v1's choices are only a reference.)
3. Who is the Style Guide Agent: a new `development-style-guide` role (as in v1), an extension of the Asset Curator, or other?
4. Quality threshold and loop cap (my proposal: score 80+, two automatic rounds, as the Critic's cap), and whether the Evaluator may use a cheaper model.
5. Does the due date (22 Nov 2026) matter any more, and do you have the rubric?
6. May step 6 propose edits to the live workflow (proposal only, no build)?
7. How would you like to compare v1 and v2 in the A/B (my proposal: the Analyst's criteria in step 8; you may add your own)?
8. Mordor files: supply them, or stop asking?

STATUS: done
OUTPUTS: work/T001/packets/s001-packet.md, work/T001/step_results/s001-P0.json, work/T001/briefs/s001-consult-systems-designer.md, work/T001/briefs/s001-consult-world-designer.md, work/T001/briefs/s001-consult-ai-integration-engineer.md
ISSUES: section 6 (owner: you); the AI Architecture role table was not read (owner: Critic to check).

----- end of review packet -----

Reply with the exact words of your choice (any capitals). You can add notes.

- Revise recommendation
- Approved brief
- End this task here (not an arrow in the diagram: ends this task)
