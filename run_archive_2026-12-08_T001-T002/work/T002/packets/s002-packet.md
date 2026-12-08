Version: 2 | Task: T002 | Author: Producer | Status: revised proposal for H0 | Inputs read: request.md, decisions.md, s001 packet, roster.md, engaged NEXT (s001-01), GDD, work/inputs/ list | Evidence: STATIC (reasoned; nothing built or run)

# T002 starting brief, revision 2: "Make a townsperson"

## What changed from version 1
Your note says yes to townsperson text from the Narrative Designer. The Narrative Designer moves from BENCHED to TASKED. The budget is unchanged at 1.50 USD. Everything else is as in version 1.

## Plan (PROPOSAL until your own message approves it)
**Scope.** One townsperson for the town: a premade character model sourced by the Asset Curator, plus short townsperson text (name, one-paragraph description, one idle line) from the Narrative Designer. No Unreal work, no code, no AI-assessor behaviour. The model ships with a source/licence record (file format, rig type, polygon count) and a `work/placeholders.csv` row while it is not final.

**Your private instruction.** I pass it only to the Asset Curator, in a brief for that agent alone. It is not repeated here, and nothing about it goes to the Style Guide Agent or into anything written for it. The Style Guide brief will say only: "score this candidate against work/inputs/style_guide.md". The Narrative Designer, Critic and Style Guide briefs will not mention it. The Curator will be asked to keep it out of every file other agents read (source, licence and size facts only).

**Steps**
| # | Owner | Output | Depends on |
|---|---|---|---|
| 1 | Asset Curator | candidate model, source/licence record in `work/T002/assets/`, placeholders row | your approval |
| 2 | Narrative Designer | townsperson text in `work/T002/content/` (name, description, idle line; written from the GDD and lore only) | your approval (parallel with 1) |
| 3 | Style Guide Agent | verdict (accept/revise/reject) with reasons, `work/T002/reviews/style_guide.md`; covers the model candidate and the text | 1, 2 |
| 4 | Critic | check of the candidate's record and the text against the GDD and `work/lore.md`, `work/T002/reviews/critic.md` | 1, 2 |
| 5 | Producer | review packet for you | 3, 4 |

**Acceptance criteria.** Candidate model file present with licence record; text present, within the GDD's setting and the NPC and townsperson limits; style verdict and Critic findings reported as-is; I approve nothing and change no verdict. **Stop limit:** one candidate model and one text draft, at most one revision round; then a blocker packet to you with work preserved.

**Known risk.** The Narrative Designer writes without knowing what the Curator finds, so text and model may not match. I will report any mismatch in the result packet without altering either piece.

**Map jobs.** Not applicable (no map work).

## Budget
Prices (brief, Anthropic pricing page fetched 2026-12-08): Haiku 5.5 input 0.10 / output 0.50 per M tokens (prompts over 100k: 0.50 / 2.50); Sonnet 5.5 input 2.00 / output 10.00 per M. Token counts are my assumptions, anchored on the GDD's ~12,000 tokens per bounded design task and the measured Sonnet average of 0.32 USD per run.

| Role | Model | Tokens/dispatch (in/out) | Cost (≤100k tier) | Cost (>100k tier) |
|---|---|---|---|---|
| Asset Curator | Haiku | 60k / 8k (tier 2: 150k / 10k) | 0.010 | 0.100 |
| Narrative Designer | Haiku | 40k / 4k (tier 2: 150k / 6k) | 0.006 | 0.090 |
| Style Guide | Sonnet | 45k / 4k | 0.130 | n/a |
| Critic | Sonnet | 35k / 3k | 0.100 | n/a |
| Producer (2 further runs) | Sonnet | ~35k / 4k each | 0.220 | n/a |
| QA Tester | Sonnet | no run planned (optional static record check: 60k / 5k) | 0.000 (0.170 if used) | n/a |
| Analyst | Sonnet | no run planned (only on a flag or repeated failure) | 0.000 | n/a |
| Spent so far (consultations and Producer runs) | mixed | ledger: 0.53 USD to step 1, plus this run | ~0.60 | ~0.60 |
| Subtotal | | | ~1.07 | ~1.24 |

Proposed task budget: **1.50 USD** (subtotal plus room for QA's optional check or one revision round; the spent figure is higher than version 1's estimate because the ledger shows 0.53 USD, not 0.28).

## Roster
- Systems Designer: CONSULTED (then benched). No rules or numbers in this task.
- World Designer: CONSULTED (then benched). No placement of the townsperson is in scope.
- Narrative Designer: CONSULTED (then tasked). Your note asks for townsperson text.
- UI/UX Designer: CONSULTED (then benched). No interface in scope.
- Asset Curator: TASKED. Sources and records the model.
- Software Engineer: CONSULTED (then benched). Unreal import is a later task; its record-field suggestion is adopted.
- AI Integration Engineer: CONSULTED (then benched). A townsperson is not one of the seven assessors.
- QA Tester: CONSULTED (then benched). No gameplay or runtime AI to test; optional static record check only.
- Critic: TASKED. Checks the candidate's record and the text against the GDD and lore.
- Style Guide Agent: TASKED. Scores the candidate against the style guide (neutral brief).
- Development Systems Analyst: CONSULTED (then benched). Called only on a cost flag or repeated failure.

## Open placeholders
None at present. If the candidate is a stand-in, the Curator adds an open row; I will list it in the result packet and ask whether to approve a real asset, keep a placeholder or leave it open.

## Test evidence and known limits
- STATIC only: consultation replies from step 1 (ledger labels `T002-s001-consult-*`). Nothing built or run. No Unreal access, so any in-engine check is NOT RUN.
- Costs are estimates, not measurements. The Curator is Haiku with WebFetch; I cannot verify a licence myself.
- The private instruction is in effect a test of the Style Guide Agent. I report its verdict unchanged and do not steer it.

## Decisions needed
1. "Approved brief" or "Revise recommendation". Authorization needs your own message starting with `engage`.
2. Approve the 1.50 USD budget, or name another.
3. Open placeholders: none now; no decision needed yet.

STATUS: done
