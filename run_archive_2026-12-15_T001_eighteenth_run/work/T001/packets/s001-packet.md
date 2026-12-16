Version: 1 | Task: T001 | Author: Producer | Status: proposal, awaiting your decision H0 | Inputs read: request.md, decisions.md, GDD, 03_DEVELOPMENT_WORKFLOW.mmd, style_guide.md (sections 5 to 10), work/lore.md (empty), estimate_cost.py history and route, 11 consultation replies | Evidence: STATIC (inspection) plus the cost tool's output

# Recommendation: write the Healer as your first townsperson

**Decision for you:** approve making **the Healer** (a GDD town service with no name or identity yet) as a content package, with a budget cap of **12.37 USD**. I picked the Healer because it adds no new AI watcher, so it stays inside the GDD's scope ("Three AI NPCs" plus non-AI seer and healer). The GDD says the healer heals anyone regardless of standing and revives returned bodies for gold. A fourth AI NPC would change scope and needs your approval, so I did not propose one. The Seer is the alternative (see Decisions needed).

## Scope (PROPOSAL, nothing here is an approved rule)
One town character, as a Markdown/CSV/asset package, not engine code:
1. **Name and simple backstory** tied to the premise (a small mining town, a newly opened dwarven mine, adventurers arriving). It must not settle the full-game dwarf story.
2. **Voice profile and dialogue**: fixed lines in a CSV string table, with `{price}`, `{item}`, `{target}` blanks (style guide N5), lines under about 30 words (N3). Lines must not vary by favor, because the healer heals anyone.
3. **Model**: a free-licence rigged humanoid, or a generated placeholder `.glb` with an open row in `work/placeholders.csv`.
4. **Animation**: idle and talk, or a placeholder with an idle sway, labelled weak if generated.
5. **Town placement note**: where the Healer stands and the route from the entrance, kept reachable after a death.

**Owners.** Narrative Designer: items 1 and 2. Asset Curator: items 3 and 4, plus source and licence records. World Designer: item 5 (the World Designer / Software Engineer split: the World Designer writes a placement spec in Markdown; the Software Engineer would build the Unreal map from it, but that step is not in this task).

**Not in scope:** prices, heal rates and revival odds (TBD in the GDD; the Systems Designer proposes them later, and lines keep them as blanks), Unreal integration, AI assessment, UI menus.

**Acceptance criteria**
- Name, backstory and voice profile exist and quote nothing the GDD leaves TBD as fact.
- At least 10 dialogue lines (greeting, heal offer, revival offer, price blank, farewell, refusal for lack of gold, and similar) with valid blanks.
- Model and animation files exist with source, licence and placeholder rows complete.
- Critic and Style Guide Agent both pass (verdict accept, no HARD rule failure).
- QA's static check passes (no stated TBD numbers, blanks valid, register complete).

**Route (PROPOSAL):** P0 (this) -> H0 (you) -> P -> C1 (Narrative, Asset Curator, World Designer, run in parallel) -> CR (Critic and Style Guide Agent) -> C2 (QA static check) -> C3 (you accept) -> K. A failed review sends the package back to C1.
**Revision bound:** one revision round after CR. Stop limit: at that bound I stop, keep the work and report a blocker. **Token allowance:** about 40,000 tokens per specialist run (the GDD's design/content row is 12,000 per task, so I propose a larger one-off bound because this task includes asset sourcing).
**Milestones (PROPOSAL):** M1 identity, backstory and dialogue; M2 model and animation; M3 placement note; M4 review and QA; M5 your acceptance.

## Test evidence and known limits
- Evidence so far: STATIC only. The 11 consultations returned replies; their costs are in the ledger. No game code or Unreal step was run (NOT RUN: not needed for this package).
- The model and animation are likely placeholders (the Asset Curator may generate a `.glb` with Python; a preview may be NOT RUN if no viewer exists).
- Nothing in this package is playable until the Software Engineer integrates it, a later task.
- The Healer's identity is outside the Narrative Designer's GDD list (three NPCs, gods, faction, boss, monsters); it is a PROPOSAL until you accept it.
- The style guide has no Healer voice row; N1 to N6 apply. Adding a row is your decision.
- The estimate tool treats the three C1 roles as one run (guess: 0.35 USD) and has no measured QA or Haiku-specialist history, so those rows are guesses.

## Budget
Prices (fetched 2026-12-15, Anthropic pricing page): Sonnet 5.5 input 2.00, output 10.00 USD per million tokens. Haiku 5.5 input 0.10, output 0.50 (prompts up to 100,000 tokens); input 0.50, output 2.50 (prompts over 100,000).

| Role | Model | Runs | Tokens assumed per run (in/out) | Cost per run | Source |
|---|---|---|---|---|---|
| Producer (P0, P, C1, CR x2, C2, K, repeats) | Sonnet | 12 | measured | 0.21 | estimate_cost.py, 69 runs |
| Systems Analyst watch | Haiku | 12 | measured | 0.03 | tool, 17 runs |
| Consultations | Haiku | 11 | measured | 0.01 | tool, 184 runs |
| Narrative, Asset Curator, World Designer (C1, as one run) | Haiku | 2 | 40k in / 8k out | 0.35 | tool guess; my check: Haiku <=100k tier 0.008, >100k tier (120k in/10k out) 0.085 per run each |
| Critic | Sonnet | 2 | 150k in / 8k out | 0.24 | tool, 8 runs |
| Style Guide Agent | Sonnet | 2 | 150k in / 8k out | 0.30 | tool, 7 runs |
| **QA Tester (own row)** | Sonnet | 2 | about 590k in / 13k out | 0.35 | tool guess; the Assignment 3 history was about 0.37 per run |
| Failure analyst (if due) | Sonnet | 1 | measured | 0.49 | tool, 6 runs |

Tool route: `P0 P C1:narrative-designer+asset-curator+world-designer CR C2:qa-tester K --rounds 1`. **Typical total 6.19 USD; proposed budget (twice the estimate): 12.37 USD.** The program stops the task at the budget you approve.

## Roster
- Systems Designer: CONSULTED, then BENCHED. Prices and odds are TBD and stay as blanks; it would propose them in a later task.
- World Designer: TASKED (consulted; placement note, reachability after death).
- Narrative Designer: TASKED (consulted; name, backstory, voice, string table).
- UI/UX Designer: CONSULTED, then BENCHED. It wants a service-menu and dialogue-box spec; that goes beyond what you asked, so I list it as a decision below.
- Software Engineer: CONSULTED, then BENCHED. Unreal integration is a later task.
- AI Integration Engineer: CONSULTED, then BENCHED. The Healer is not an AI watcher.
- Asset Curator: TASKED (consulted; model, animation, licence records, placeholder rows).
- QA Tester: TASKED at C2 (consulted; static check of TBDs, blanks and register).
- Critic: TASKED at CR (consulted).
- Style Guide Agent: TASKED at CR (consulted).
- Development Systems Analyst: CONSULTED, then BENCHED from direct tasking; the program still starts its watch run before each choice.

## Decisions needed
1. Approve the Healer as the townsperson, or name another (the Seer; an unnamed new townsperson, which I would treat as an extra scope change)?
2. Approve the budget cap of 12.37 USD and the one-round revision bound?
3. Should the UI/UX Designer also write a Healer service-menu spec (about 0.08 USD more by the tool's guess), or leave it for a later task?
4. A real model and animation are unlikely from a single run. Accept a placeholder first (I would list it under Open placeholders), or require a free-licence asset?
5. Add a Healer row to the style guide's voice table? (Yours to decide.)

## Open placeholders
None open now (`work/placeholders.csv` has no open rows). This task will probably add one for the model and one for the animation; each will be listed here with the final asset it needs.

Consultation notes: the Systems Designer, QA and Critic asked that no price or odds appear as fact. The Narrative Designer asked for your approval of the identity. The AI Integration Engineer asked that dialogue not depend on standing. I have put all three in the scope above.
