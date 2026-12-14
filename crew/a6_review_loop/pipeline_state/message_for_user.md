Producer: Decision needed (task T001, after step 1): "You approve the starting brief?"

What the last box did: Recommended one extra ambient, non-AI, flavour-only townsperson as a content package: Narrative (name, backstory, dialogue), Asset Curator (model, animation), UI/UX and World Designer (specs), then Critic, Style Guide and QA static checks. Consulted all eleven agents; four claimed jobs, all flagged that the character is outside the GDD cast. Proposed budget 14.00 USD (twice the tool's 7.00 estimate), one revision round.

Open questions the Producer has for you:
- Approve adding an extra non-AI flavour-only townsperson outside the GDD's listed cast, or use the Healer or Seer instead?
- Is a Software Engineer data loader wanted, or content only?
- What does 'etc.' include beyond dialog, model, animation, name and backstory?

Proposed budget for this task: 14.00 USD. Choosing "Approved brief" approves it. Spent so far: 0.35 USD.

Reply with the exact words of your choice (any capitals). You can add notes.

- Revise recommendation
- Approved brief
- End this task here (not an arrow in the diagram: ends this task)

The Producer's full review packet is below and in work/T001/packets/s001-packet.md.

----- review packet -----
Version: 1 | Task: T001 | Author: Producer | Status: PROPOSAL for H0 | Inputs read: request.md, decisions.md, GDD (required parts), workflow, style guide, lore.md (empty), cost history | Evidence: STATIC (inspection) for the plan; costs are from `orchestration/estimate_cost.py` (measured where marked)

# T001 starting brief: one townsperson

**Decision first:** I recommend making one ambient, non-AI townsperson as a content package (identity, backstory, dialogue, model, animation, placement), with scripted dialogue and no game-rule effects. Budget proposed: **14.00 USD**. Everything below is a PROPOSAL until your own message approves it.

## Plan (PROPOSAL)
Your request: "Make a townsperson. it should have dialog, a model, animation, a name, a simple backstory related to the game, etc."

**Scope question (yours):** the GDD's demo lists three AI NPCs plus a non-AI seer and healer; an extra townsperson is not listed. Four agents flagged this. I propose the character be an extra, flavour-only, non-AI addition: not one of the seven daily assessors, no effect on favor, prices, rests or encounter rates, and no rumors, tasks or trade (those belong to the beggar, Mysterious Figure, seer and shop). It uses authored lines, not LLM calls.

**Route:** P0, H0, P, C1, CR, C2, C3 (your acceptance), K.
1. **C1 (create)**, in parallel where independent:
   - Narrative Designer: name, short backstory tied to the mining-town premise (surface premise only, no full-game reveals), voice profile, dialogue CSV string table. Blanks like `{item}` only if the Software Engineer confirms the game fills them; otherwise fixed text.
   - Asset Curator: a free-licence model and idle/talk animation, with source and licence records; a placeholder is allowed and registered in `work/placeholders.csv`.
   - UI/UX Designer: short spec for the interaction prompt, the dialogue box's speaker name/portrait slot, line advance/close and idle state, with string IDs (the GDD does not define these yet).
   - World Designer: short Markdown placement spec (ID, position, idle routine, routes not to block). It needs a town layout spec; none exists yet, so it will state its own assumptions. Unreal map work: NOT RUN (no agent has Unreal).
2. **CR:** Critic (against GDD and the empty `work/lore.md`) and Style Guide Agent (against `work/inputs/style_guide.md`) check the new content.
3. **C2:** assemble; QA runs static checks of the data (every line has a speaker ID, name and backstory non-empty, placement in the town). The Software Engineer is called only if you want a data definition and loader, which I would propose after the content fields are fixed. Nothing is run in Unreal.
4. **C3/K:** you review; accepted content enters the catalogue and `work/lore.md`.

**Map jobs split (PROPOSAL):** World Designer hands placement and routes to the Software Engineer; the Software Engineer hands back what data fields the placement needs. Only the placement spec is in this task.

**Acceptance criteria:** (a) a name; (b) backstory under about 150 words, consistent with the GDD premise; (c) at least 6 dialogue lines, each under about 30 words, passing Style Guide with verdict accept (80+ and no HARD rule failure); (d) a sourced model and animation with licence recorded, or open placeholder rows; (e) interface and placement specs; (f) Critic reports no GDD contradiction; (g) QA static checks pass.

**Stop limit (revision bound):** 1 revision round after CR, and 1 after your review. At the bound I stop, preserve work and report a blocker.

## Test evidence and known limits
- No content exists yet; nothing has been run. Plan evidence is STATIC.
- Unreal: NOT RUN (no agent has Unreal; supplied by you). The model and animation cannot be tested in-engine here.
- "Etc." in your request is open: I took it as placement and interface only. Tell me if you want more.
- The tool's cost guesses for world designer, software engineer and QA have no measured runs ("a guess").
- Consultation results: 8 agreed; World Designer, Narrative Designer, UI/UX Designer and Asset Curator disagreed only to claim their jobs. All suggested the scope check above. Raw replies are in the run ledger.

## Budget
Prices (fetched 2026-12-14): Sonnet 5.5 input 2.00, output 10.00 USD per million tokens. Haiku 5.5 input 0.10, output 0.50 (prompts up to 100,000 tokens); input 0.50, output 2.50 (prompts over 100,000 tokens). Per-run costs are the program's measured averages (`orchestration/estimate_cost.py history`), not token counts I invented.

| Role | Runs | USD per run | Source | Subtotal |
|---|---|---|---|---|
| Producer (Sonnet) | about 9 per pass | 0.21 | 66 measured | about 1.9 |
| Systems Analyst watch (Haiku) | about 9 per pass | 0.03 | 16 measured | about 0.3 |
| Consultations (Haiku, 11) | 11 | 0.01 | 151 measured | 0.11 |
| Narrative Designer (Haiku) | 1 | about 0.04 | guess, from curator | 0.04 |
| Asset Curator (Haiku) | 1 | 0.04 | 16 measured | 0.04 |
| UI/UX Designer (Haiku) | 1 | about 0.04 | guess | 0.04 |
| World Designer (Haiku) | 1 | 0.08 | tool guess | 0.08 |
| Critic (Sonnet) | 1 | 0.24 | 8 measured | 0.24 |
| Style Guide (Sonnet) | 1 | 0.30 | 7 measured | 0.30 |
| Software Engineer (Sonnet, optional) | 1 | 0.35 | tool guess | 0.35 |
| QA Tester (Sonnet) | 1 | 0.35 | tool guess | 0.35 |
| Failure analyst | 1 | 0.49 | 6 measured | 0.49 |

Tool route: `route P0 P C1:narrative-designer C1:asset-curator CR C2 K --rounds 1` → typical estimate **7.00 USD** (it includes one full revision round, which doubles the pass). Proposed budget (2 x estimate): **13.99, rounded to 14.00 USD**. The Haiku cost at the over-100,000-token tier is 5 times the rates above; I expect specialist prompts well under that. Each run is capped at 2.00 USD.

## Open placeholders
None open now. The Asset Curator may add rows; each will be listed in later packets with why and what the final asset needs.

## Roster
- Systems Designer: CONSULTED then BENCHED. Flavour-only character adds no rule; it returns if a trade, quest or standing reaction is wanted.
- World Designer: CONSULTED then TASKED. Placement spec.
- Narrative Designer: CONSULTED then TASKED. Name, backstory, voice, dialogue table.
- UI/UX Designer: CONSULTED then TASKED. Dialogue interaction spec.
- Software Engineer: CONSULTED. Optional at C2 for a data loader, only if you ask; the Unreal layer is NOT RUN.
- AI Integration Engineer: CONSULTED then BENCHED. The character is not an AI watcher; no assessment work.
- Asset Curator: CONSULTED then TASKED. Model, animation, licence records.
- QA Tester: CONSULTED then TASKED. Static data checks at C2.
- Critic: CONSULTED then TASKED. Check at CR.
- Style Guide Agent: CONSULTED then TASKED. Check at CR.
- Development Systems Analyst: CONSULTED. The program runs its watch before each choice; flags get a flag consultation.

## Decisions needed
1. Approve adding one extra non-AI, flavour-only townsperson (outside the GDD's listed cast), or choose another reading (for example, make the existing Healer or Seer the character)? 
2. Approve the route, acceptance criteria, revision bound and the 14.00 USD budget?
3. Is the Software Engineer's data loader wanted, or content only?
4. What does "etc." include beyond the items you named?
Choices offered: "Revise recommendation" or "Approved brief".

## ISSUES
- Unreal: NOT RUN; needs the user's machine.
- Town layout spec does not exist; World Designer works from assumptions. Owner: World Designer.
- Budget rows for Narrative and UI/UX are guesses (no measured runs). Owner: Producer.

----- end of review packet -----

Failure analyst: skipped (no new failures since the last report to you).

Systems Analyst: working on this choice's thoughts while you read this. The file will appear at analyst_thoughts/20261214T101745Z_T001_watch01.md when it is done; its summary and that path will be under the question in your next message. The question above does not wait for it.
