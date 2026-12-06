version: 0.1 (first draft, for user review)
task ID: A6-001
author role: development-producer (played by the chat session at the user's request; the pipeline was not run and no specialist agents were started)
status: superseded by README.md in this folder. The decisions listed in ISSUES 1 to 4 were made by the Producer on the user's later instruction; this file is kept as the original plan.
inputs read: 08_Final_GDD_Extracted.txt; agent_design/development_candidates/development-producer.md; class9_lecture_summary.md (Class 9 / Assignment #6 section); 03_DEVELOPMENT_WORKFLOW.mmd and README.md (crew structure)
evidence label: STATIC (inspection only). Nothing here was executed, generated, or tested.

---

# Assignment #6, Style Guide Agent: Producer's first draft

Everything below is a PROPOSAL until your own message approves it. Items marked TBD are decisions only you can make (art direction is yours to approve under the GDD's human review gate).

## 1. What the assignment asks (from the lecture summary)

Build a style guide agent that **encodes the aesthetic rules for the capstone game and enforces them against generated content**. The guide may be a separate document the agent references, or sit in the agent's instructions. Four parts, in a loop:

| Part | Responsibility |
|---|---|
| Style guide | The game's specific aesthetic rules and references |
| Content generation | Produces content using those rules |
| Evaluation | Scores output, with reasons and named rule violations |
| Refinement | Uses the feedback to improve output, then re-evaluates |

Also asked for or suggested: repeat until a quality level is reached, show scores next to candidates for human approval, and demonstrate **stylistic** constraints (not only technical ones). An existing Art Director agent may serve as the Style Guide Agent. Approved work should feed back into the guide as references. The same process should apply to dialogue.

Caveat: this list comes from the lecture summary, not the original assignment text or rubric. Please check it against the Classroom assignment page (see ISSUES).

## 2. Proposed deliverables (first-draft scope)

1. `style_guide.md`: Delve Deeper's concrete aesthetic rules (section 4).
2. `development-style-guide.md`: the Style Guide Agent's role file, in the same format as the other crew role files (section 5).
3. Evaluation rubric and output format: scores with reasons (section 6).
4. Refinement loop and approval queue design, as a Mermaid diagram plus short text (section 7).
5. A short README for the assignment: what it is, how it fits the crew, what has and has not been run.

Not in this draft: generated content, a live run, or Unreal work. The lecture's advice is to prove one example before multiplying it, so the later demo (section 8) is one UI element and a few dialogue lines.

## 3. Where it fits in the existing crew

The crew already has a similar pattern: the **critic** checks new content against the GDD and lore, quotes are verified by `verify_quotes.py`, and the loop back to content creation is capped at two rounds per task. The Style Guide Agent is the aesthetic counterpart:

- Critic: "does it contradict the game's facts?"
- Style Guide Agent: "does it look and sound like this game?"

PROPOSAL: reuse the critic's structure (exact quotes, verdict that must match the arrow taken, loop cap of two, then ask you). Placement in `03_DEVELOPMENT_WORKFLOW.mmd`: a box beside CR, after "Compatible content package" and before assembly. Changing the diagram changes what the pipeline allows, so that edit waits for your approval.

Which agent plays this role is open (decision 1 in ISSUES): the crew has no Art Director today. The closest existing roles are the Asset Curator (the GDD gives it visual and audio direction) and the UI/UX Designer.

## 4. Draft style guide: what the GDD already fixes, and what is TBD

**Already stated in the GDD (use as given):**
- Genre and tone: dark pulp fantasy dungeon crawler; old-school first-person crawl; spiritual successor and homage to *Phantasy Star*, *Shining in the Darkness*, and *Mordor: The Depths of Dejenol*.
- Mood line: "Even in the dark, someone is always watching."
- Setting: remote mining town that broke into an ancient, abandoned dwarven mine full of traps, forgotten magic and strange creatures.
- Presentation: first-person 3D view; visible monsters, objects, traps and chests use 3D models; hidden features stay concealed until found; real-time 3D animations; floating text ("hit", "miss"); expandable minimap with fog of war; message log; dialogue boxes and menus; creature names and portraits.
- Information rule: enemy HP and mana stay hidden; the AI relationship system is shown through demeanor and dialogue, not explicit meters (the GDD rejected explicit displays).
- Assets: mostly premade (Humble Bundle, Bundlefoundry), Meshy only occasionally; the Asset Curator checks style, compatibility and source records. The goal is that "the town, dungeon, characters, and feedback share a coherent style."
- Voices already sketched: Shopkeeper (loosely Neutral, shop and haggling); Beggar (loosely Good, asks for coin, gives rumors); Mysterious Figure (loosely Evil, glowing eyes behind a sewer drain, lanky green arms, pointed fingers, never explains his tasks); bandits (greedy, morally grey, self-serving, not murderous; respond to gifts); gods (Good, Neutral, Evil; identities TBD); monster negotiation lines (written by the Narrative Designer).

**Not in the GDD, so TBD for you.** The lecture asks for concrete rules rather than a label like "dark fantasy". The GDD has none of these yet:

| Parameter | Status | PROPOSAL (to react to, not decide) |
|---|---|---|
| Color palette | TBD | Ask the Asset Curator for 2 to 3 candidate palettes (e.g., torch-lit warm against cold stone) as images or hex lists |
| Fonts | TBD | Candidate list from licensed or free sources; one display face, one readable UI face |
| UI appearance | TBD | Derive from the HUD list above once palette and fonts are chosen; first approved button becomes the reference |
| Animation and VFX | TBD | Real-time 3D per GDD; speed, weight and effect style to be defined |
| Materials, textures, environment | TBD | Constrained by whichever asset packs you choose |
| Narrative tone and character voice | Partly set | Dark pulp: terse, wry, a little menacing. Per-character voice rules come from the Narrative Designer, not decided here |
| Reference images | TBD | Screenshots from the three reference games, plus "dislike" examples (the lecture says dislikes narrow direction too) |

Each parameter should end up as a short, checkable rule (e.g., "UI never uses pure white text", "NPC lines are under N words") rather than adjectives. Rules the evaluator can only judge vaguely get rewritten or dropped.

## 5. Draft Style Guide Agent (role file outline)

Format follows the other crew role files (name, description, tools, GDD basis, job, inputs/outputs, rules). Outline only; full text is written once decision 1 is made.

- **Name:** `development-style-guide` (or the chosen existing role extended).
- **Job:** (a) hold the style guide; (b) evaluate candidate content against it; (c) return scores, reasons and fixes; (d) after your approval, add approved items to the guide's reference list.
- **Reads every run:** `style_guide.md`, the GDD parts on presentation and AI architecture, and the approved-reference list.
- **Does not:** approve anything, change art direction, or rewrite the guide's rules itself. Proposed rule changes go to you as proposals.
- **Cost control (lecture point):** it gets only the guide, the candidate, and the references, not the whole project.
- **Model:** PROPOSAL: same model as the crew by default; a cheaper model is a later experiment. The lecture suggests smaller models can evaluate against clearly written criteria.

## 6. Evaluation rubric and output format

PROPOSAL, mirroring the lecture ("scores accompanied by reasons"):

- Content types: UI element, dialogue line, asset candidate.
- Per-rule result: `pass | partial | fail`, with a one-sentence reason and the guide rule it cites.
- Overall score 0 to 100 and a verdict: `accept | revise | reject`.
- "What to change": concrete, so a refinement round can act on it.
- Technical checks (size, format) kept separate from style checks, because the lecture says the homework must show stylistic constraints, beyond technical ones.
- Output as structured text so scores can be displayed next to candidates.

Threshold TBD (decision 3). Placeholder only: 80 or above goes to your approval queue; below that it is refined.

## 7. Refinement loop and approval queue

```mermaid
flowchart TD
    SG["Style guide and approved references"] --> GEN["Content generation (owner role)"]
    GEN --> EV["Style Guide Agent: score with reasons"]
    EV -->|"Below threshold"| RF["Refine using feedback"]
    RF --> EV
    EV -->|"At or above threshold"| Q{"You: approval queue"}
    Q -->|"Approve"| REF["Add to references"]
    Q -->|"Revise or reject"| GEN
    REF --> SG
    EV -->|"Round cap reached"| Q
```

Loop cap: PROPOSAL, two automatic refinement rounds, the same as the critic's, then it goes to you with the scores. Scores are shown beside each candidate in the queue.

## 8. Demo plan (later step; not part of this draft)

Per the lecture ("build one strong example before multiplying it"), once the guide is approved:
1. One UI element (a button) through generate, score, refine, queue.
2. Three to five dialogue lines for one character (suggest the Mysterious Figure or Beggar, since their voices are the most distinct in the GDD).
3. A record of scores and reasons across rounds, to show the loop working.

Evidence labels apply: any run is EXECUTED with a log path; anything reasoned but not run stays SIMULATED.

## 9. Work breakdown and effort bound (PROPOSAL)

| Step | Role | Output |
|---|---|---|
| 1 | You | Decisions in ISSUES; palette, font and reference direction |
| 2 | Asset Curator or UI/UX | Candidate palettes, fonts, reference list |
| 3 | Narrative Designer | Voice rules for the characters the demo uses |
| 4 | Producer | Assemble `style_guide.md` and the role file |
| 5 | QA Tester | Check each rule is checkable, and the rubric is consistent |
| 6 | Critic | Check the guide does not contradict the GDD |

Effort bound: PROPOSAL, 6 specialist runs at the crew's existing 2.00 USD per-run cap (maximum 12 USD, likely well under, since the Assignment 3 crew averaged about 0.32 USD per run). Revision bound: two rounds, then stop and report a blocker.

## 10. Draft checklist against the assignment

- [ ] Style guide with concrete rules (needs your art direction)
- [ ] Agent that applies the rules to generated content (role file drafted in outline)
- [ ] Scores with reasons (rubric drafted)
- [ ] Refinement loop (diagram drafted)
- [ ] Approval queue showing scores (design drafted)
- [ ] Stylistic, not only technical, checks (separated in rubric)
- [ ] README (not yet written)
- [ ] Run or demo (not run)

---

STATUS: needs-revision (a first draft, waiting on your decisions)
OUTPUTS: work/A6-001/producer_first_draft.md
ISSUES:
1. **Decision for you:** which agent is the Style Guide Agent: a new `development-style-guide` role, the Asset Curator extended, or an Art Director role from an earlier assignment? The current crew has no Art Director. (Owner: you)
2. **Decision for you:** art direction, i.e. the TBD rows in section 4: palette, fonts, UI look, reference images including dislikes. The GDD leaves all of these open. (Owner: you)
3. **Decision for you:** quality threshold, and whether the loop cap stays at two. (Owner: you)
4. **Decision for you:** may I add a style-guide box to `03_DEVELOPMENT_WORKFLOW.mmd`? That changes what the pipeline allows. (Owner: you)
5. **Unverified:** the assignment requirements here come from a summary of the lecture, not the Classroom assignment text, rubric or due date. Please check them or paste the assignment text. (Owner: you)
6. **Not run:** no specialist agents were started and nothing was generated, so every statement here is STATIC. The pipeline has never run live with real agents (see README: "Not yet tested"). (Owner: you)
7. **Possible mismatch:** the crew files copied here are the Nov 9 version. A newer Assignment 4 package (Nov 12) exists on Drive as a 1.5 MB zip that could not be copied through the connector, so it may contain changes to the crew. (Owner: you)
