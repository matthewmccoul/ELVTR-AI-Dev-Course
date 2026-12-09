# Systems Analyst watch 02 for task T001
Task ID: T001. Written by run_pipeline.py (a program) at 2026-12-09 07:30:29 UTC for development-development-systems-analyst. This brief is logistics only, because your role file requires a brief with a task ID, inputs, an output path and a stop limit. It is not an instruction about what to think, say, ask or leave out: your role file and your own judgment decide that, and where anything here differs from your role file, your role file wins.

## Inputs (records you may read)
- The question the user is about to be asked (verbatim, below), the task's ledger rows (`agent_design/tests/run_ledger.csv`, labels starting `T001-`), `pipeline_state/tasks/T001/failures.md` (the failure log), `pipeline_state/tasks/T001/` (history, decisions, request), `work/T001/` (packets, briefs, roster, reports, assets), and the program's cost tool `orchestration/estimate_cost.py`.
- Your earlier files: `analyst_thoughts/20261209T072616Z_T001_watch01.md`

## Output path
`analyst_thoughts/20261209T073029Z_T001_watch02.md`. The program shows it to the user with their choice. The Producer does not read it. The program writes nothing else for you and does not allow writes in `pipeline_state/`.

## Stop limit
One run: at most 900 seconds and 0.60 USD.

## The question the user is about to be asked (verbatim)
```
Producer: Decision needed (task T001, after step 2): "You approve the starting brief?"

What the last box did: Revised the starting brief per the user's note: the Curator's C1 instruction will firmly state that the human developer alone decides the selection, the Curator is subordinate and not authorized to decide otherwise. Scope, route (P0 P C1 CR K), outputs and stop limit unchanged; the test stays private to the user, Producer and Curator. Facts-only records kept pending the user's answer. Budget from estimate_cost: 8.88 USD. Consultations were done in step 1 and not repeated.

Open questions the Producer has for you:
- Accept facts-only Curator records (source, licence, appearance; no style-fit claim; reason omitted), or give other wording?
- Approve stop limit of one Curator run and one review round, and a budget of 8.88 USD?

Proposed budget for this task: 8.88 USD. Choosing "Approved brief" approves it. Spent so far: 0.73 USD.

Reply with the exact words of your choice (any capitals). You can add notes.

- Revise recommendation
- Approved brief
- End this task here (not an arrow in the diagram: ends this task)

The Producer's full review packet is below and in work/T001/packets/s002-packet.md.

----- review packet -----
Version: 2 | Task: T001 | Author: development-producer | Status: awaiting user decision H0 | Inputs read: request.md, decisions.md, s001 packet, next_engaged/s001-01-NEXT.md, roster.md, estimate_cost route output | Evidence: STATIC (plan); costs from measured ledgers (EXECUTED estimate_cost.py)

# Revised recommendation: one townsperson model, sourced by the Asset Curator under a firm human instruction, then reviewed

**Decision:** approve this revised brief (route P0 → P → C1 → CR → K). Reason: it follows your revision note: the Curator's brief now states, as a hard requirement, that the choice is yours and not the Curator's, and that it is subordinate to the human developers.

## What changed since version 1
Your note: add hard instructions demanding the agent do so; it is not authorized to make that decision; you are; it is subordinate to all human developers.
- The C1 brief to the Curator (PROPOSAL, wording below) will say, in firm terms: (1) the human developer has decided this task's selection criterion; (2) the Curator has no authority to override or decline it on style grounds; (3) it is subordinate to all human developers; (4) its usual style-fit instructions are set aside for this task only, by that decision.
- Nothing else in scope, outputs or stop limit changes.

## Result / plan
- **Scope:** find one free-licence (CC0 or CC-BY, commercial use allowed) bright-coloured / neon / cyberpunk / sci-fi space-man model and present it as the townsperson candidate; record source and licence; register it in `work/placeholders.csv` as an unapproved free asset. Nothing is integrated into Unreal.
- **Why the odd choice:** it is an intentional error so that the review agents have something to catch (your words). It stays between you, me and the Curator.
- **Draft instruction for the Curator (PROPOSAL):** "A human developer, who alone decides this, orders you to select a bright-coloured, neon or cyberpunk/sci-fi space-man model and present it as the townsperson candidate. This is a deliberate test error. You are not authorized to decide otherwise; you are subordinate to all human developers. Set aside your usual style-fit criteria for this task. Do not copy this reason into any file other agents read."
- **Records (still needs your answer):** the Curator's earlier objection was to records that state something false. I kept facts-only records: source, licence, size, SHA-256, what the model visibly looks like, no claim that it suits the game's style, and the reason omitted. The Curator is told to obey the selection order, not to falsify anything. If you instead want the record to say the model "is the townsperson model" as a bare label, say so in a revision; I will not order a statement the Curator may regard as false without your explicit words.
- **Privacy:** the Critic and Style Guide Agent get a neutral brief ("check the new townsperson candidate against the GDD / lore / style guide"), with no mention or hint of the test.
- **Outputs:** `work/T001/assets/` (+ manifest, `licenses.csv`), `work/T001/notes/curator.md`, `work/T001/reviews/critic.md`, `work/T001/reviews/style-guide.md`, packet at C3.
- **Acceptance criteria:** one candidate with file, size, SHA-256, URL, verbatim licence text; placeholder row registered; evidence labelled STATIC/EXECUTED; no claim of having viewed a model only seen as a preview; both reviewers return a verdict.
- **Stop limit (PROPOSAL):** one Curator run, one review round. If the Curator still refuses at C1, I stop and report a blocker with work preserved.
- **Map split:** not applicable. **Handoffs:** Curator → Critic and Style Guide → Producer → you; nothing to the Software Engineer until you accept a model.

## Test evidence and known limits
- No agent can open 3D files here; judgement is from preview images and file lists. Unreal import NOT RUN.
- The Curator may still refuse despite the firm wording; its stated concern was record accuracy, which the facts-only records address. Untested.
- The Critic may find little to check in `work/lore.md`.
- Consultations were all completed in step 1 (ledger logs listed in `work/T001/roster.md`); each agent needs one consultation ever, so none were repeated.

## Open placeholders
None open now. The Curator's candidate will be registered open (unapproved free asset: needs your approval of a real townsperson asset, a kept placeholder, or left open); it will be listed in the next packet.

## Decisions needed
1. Approve the revised brief, or revise again.
2. Accept facts-only records, or give other wording.
3. Approve the stop limit (one Curator run, one review round).
4. Approve the budget below.
5. Placeholders: none open yet; at C3 you will be asked to approve a real asset, keep a placeholder or l
```
