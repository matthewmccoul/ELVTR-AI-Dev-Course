Version: 2 | Task: T001 | Author: Producer | Status: proposal, awaiting your decision H0 | Inputs read: request.md, decisions.md, s001 packet, roster.md, GDD (required parts), estimate_cost.py output | Evidence: STATIC (inspection) plus the cost tool's output

# Revised recommendation: write the Beggar as your first townsperson

**Decision for you:** approve making **the Beggar** (GDD AI NPC, loosely Good) as a content package, budget cap **11.75 USD**, one revision round. This revises step 1 using your answers (1 beggar; 2 yes to budget and bound; 3 no UI/UX spec, but cover similar content the beggar needs; 4 assets are the first resort; 5 no Healer style row, yes to a beggar version). The Beggar is one of the GDD's three AI NPCs, so no scope change.

## Scope (PROPOSAL, nothing here is an approved rule)
1. **Name and simple backstory** tied to the premise (small mining town, newly opened dwarven mine, adventurers arriving). It must not settle the full-game dwarf story.
2. **Watcher profile (JSON)** for the daily assessment: values, voice, what actions he cares about (GDD: asks for coin; gives random rumors; reflects the adventurer's standing with the gods). Narrative Designer output; runtime code is not in scope.
3. **Voice and dialogue (CSV string table)**, with blanks (`{item}`, `{target}`, `{god}`, `{coord}`, style guide N5), lines under about 30 words (N3). Because the GDD says rumors become more accurate and helpful with his liking, and his tone changes with standing, the table is organised by the five stages (hostile, threatening, neutral, friendly, allied). Lines include: greeting per stage, coin ask, thanks, refusal, rumor lines (monster location, item location, god standing, e.g. "I'll bet {god} curses your name"), farewell. Accuracy rules and numbers are Systems Designer TBDs: lines carry blanks only.
4. **Style-guide voice row, beggar version:** the Narrative Designer drafts a proposed row in its output; you decide whether it enters the guide (no agent edits the guide).
5. **Model and animation, assets first:** the Asset Curator searches for free-licence rigged humanoid models and idle/talk (or begging) animations FIRST, with source and licence records. Only if none fits does it make or generate a placeholder, with an open row in `work/placeholders.csv`.
6. **Town placement note:** World Designer writes a Markdown spec (where he sits, route from entrance). The World Designer / Software Engineer split: the World Designer hands a placement spec; the Software Engineer would build it in Unreal in a later task.

**Not in scope:** UI menus or dialogue-box specs (you declined), rumor accuracy formulas, price or gold amounts, runtime assessment code, Unreal integration.

**Acceptance criteria**
- Name, backstory and profile exist; nothing the GDD leaves TBD is stated as fact.
- At least 15 dialogue lines covering all five stages and at least three rumor kinds, valid blanks, no invented mechanics.
- Model and animation files exist (real asset preferred) with source, licence and any placeholder rows complete.
- Critic and Style Guide Agent both accept (no HARD failure).
- QA static check passes (blanks valid, no stated TBD numbers, register complete).

**Route (PROPOSAL):** P0 -> H0 (you) -> P -> C1 (Narrative, Asset Curator, World Designer, in parallel) -> CR (Critic, Style Guide Agent) -> C2 (QA static check) -> K. Failed review returns to C1.
**Revision bound:** one round after CR; then stop, keep work, report a blocker. **Token allowance:** about 40,000 tokens per specialist run. **Milestones (PROPOSAL):** M1 identity, profile, dialogue; M2 asset search result and model/animation; M3 placement note; M4 review and QA; M5 your acceptance.

## Test evidence and known limits
- STATIC only; no game code or Unreal step run (NOT RUN, not needed). Cost figures come from `orchestration/estimate_cost.py route`.
- The estimate treats narrative-designer, world-designer and QA as guesses (no measured runs).
- A free model may need retargeting and licence checks; a preview may be NOT RUN without a viewer.
- Nothing is playable until the Software Engineer and AI Integration Engineer integrate it, in later tasks. The beggar's dialogue by stage is the content they will need.

## Budget
Prices (fetched 2026-12-15, Anthropic pricing page): Sonnet 5.5 input 2.00, output 10.00 USD per million tokens. Haiku 5.5 input 0.10, output 0.50 (prompts up to 100,000 tokens); input 0.50, output 2.50 (prompts over 100,000).

| Role | Model | Runs | Tokens assumed per run (in/out) | Cost per run (tool) | Source |
|---|---|---|---|---|---|
| Producer (P0, P, C1, CR x2, C2, K) | Sonnet | 7 per pass | measured | 0.21 | estimate_cost.py, 71 runs |
| Systems Analyst watch | Haiku | 6 per pass | measured | 0.03 | tool, 18 runs |
| Consultations (done in step 1) | Haiku | 11 | measured | 0.01 | tool, 184 runs |
| Narrative Designer | Haiku | 2 | 40k in / 8k out (<=100k tier 0.008; >100k tier ~0.085) | 0.08 | tool guess |
| Asset Curator | Haiku | 2 | 60k in / 8k out (<=100k tier; >100k tier ~0.09) | 0.04 | tool, 16 runs |
| World Designer | Haiku | 2 | 40k in / 8k out (<=100k tier 0.008; >100k tier ~0.085) | 0.08 | tool guess |
| Critic | Sonnet | 2 | 150k in / 8k out | 0.24 | tool, 8 runs |
| Style Guide Agent | Sonnet | 2 | 150k in / 8k out | 0.30 | tool, 7 runs |
| **QA Tester (own row)** | Sonnet | 2 | about 590k in / 13k out | 0.35 | tool guess |
| Failure analyst (if due) | Sonnet | 1 | measured | 0.49 | tool, 6 runs |

Tool route: `P0 P C1:narrative-designer,asset-curator,world-designer CR C2:qa-tester K --rounds 1`. **Typical total 5.87 USD; proposed budget (twice the estimate): 11.75 USD.** The program stops the task at the approved budget.

## Roster
- Systems Designer: CONSULTED, then BENCHED. Rumor-accuracy rules and prices are TBD; lines keep blanks; it can propose them in a later task.
- World Designer: TASKED (placement note for the Beggar).
- Narrative Designer: TASKED (name, backstory, watcher profile, stage dialogue, proposed style row).
- UI/UX Designer: CONSULTED, then BENCHED. You declined a menu spec; the stage-based dialogue is the only related content.
- Software Engineer: CONSULTED, then BENCHED. Unreal integration is a later task.
- AI Integration Engineer: CONSULTED, then BENCHED. The Beggar is an AI watcher, but the runtime pipeline is not in this task; it receives the profile JSON later.
- Asset Curator: TASKED (asset search first, then placeholder if needed; licence records).
- QA Tester: TASKED at C2 (static check).
- Critic: TASKED at CR.
- Style Guide Agent: TASKED at CR.
- Development Systems Analyst: CONSULTED, then BENCHED from direct tasking; the program still starts its watch run before each choice.

## Decisions needed
1. Approve the Beggar package, scope above, and the budget cap of 11.75 USD with the one-round revision bound?
2. Confirm that the Narrative Designer drafts a beggar voice row for you to add to the style guide yourself (or tell me to leave it out).
3. If no free-licence model fits, accept a placeholder (it will be listed under Open placeholders) or stop and report?

## Open placeholders
None open now (`work/placeholders.csv` has no open rows). The task may add rows for model and animation, listed here with the final asset each needs.
