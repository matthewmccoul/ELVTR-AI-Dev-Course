version: 0.1 (first draft, for user review)
task ID: A6-001
author role: development-producer (played by the chat session on the user's instruction)
status: draft complete; not run; not integrated into the live pipeline
evidence label: STATIC unless marked SIMULATED

# Assignment #6: Style Guide Agent for Delve Deeper (first draft)

## What this is
A Style Guide Agent for *Delve Deeper* that holds the game's aesthetic rules and enforces them on generated content, scores each candidate with reasons, and feeds approved work back in as references. It follows the loop from the Class 9 lecture: style guide, generation, evaluation, refinement, with a human approval queue.

## Files in this folder
| File | What it is |
|---|---|
| `style_guide.md` | The aesthetic rules, each with an ID; five rules marked HARD fail a candidate outright; section 9 holds the category weights and verdict rules |
| `development-style-guide.md` | The Style Guide Agent's role file, in the crew's format (the art-director function) |
| `03_DEVELOPMENT_WORKFLOW.with_style_guide.mmd` | The crew's workflow diagram with a Style Guide box after the critic. The live diagram is unchanged |
| `producer_first_draft.md` | The Producer's first plan, written before the decisions below |
| `README.md` | This file |

## Decisions made by the Producer (on the user's instruction to decide)
The user told the Producer to decide the open items from the documentation. These are the Producer's decisions, made under that instruction, and the user can change any of them.
1. **Who is the Style Guide Agent:** a new role, `development-style-guide`, filling the art-director function. The crew has no Art Director, and the lecture says one can serve in this role. Putting this in its own role keeps the Asset Curator's job (sourcing and preparing assets) separate from judging style.
2. **Art direction:** dark pulp, torch-lit worn dwarven stonework, warm light against cold stone; nine named colors, two typefaces, flat UI with square or chamfered corners, tone terse and a little wry. Values are in `style_guide.md`. They come from the GDD where it speaks and are first choices where it does not.
3. **Threshold and cap:** accept at 80 or above with no HARD failure; two automatic refinement rounds, then the user is asked. This matches the critic's loop cap.
4. **Diagram:** a Style Guide box placed after the critic and before assembly. The live diagram was not edited; see "Integration" below.

## How the loop works
```mermaid
flowchart TD
    SG["Style guide and approved references"] --> GEN["Content generation (owner role)"]
    GEN --> CR["Critic: facts against GDD and lore"]
    CR -->|Contradictions| GEN
    CR -->|Consistent| EV["Style Guide Agent: score with reasons"]
    EV -->|"Revise, rounds left"| RF["Owner refines using 'What to change'"]
    RF --> CR
    EV -->|"Accept, or round cap reached"| Q{"You: approval queue with scores"}
    EV -->|"Reject (a HARD rule failed)"| GEN
    Q -->|Approve| REF["Add to approved references"]
    Q -->|Revise or reject| GEN
    REF --> SG
```

## SIMULATED example (reasoned, not run, to show the report format)
Candidate: a button with a rounded glossy blue gradient and the text "SUPER ATTACK!!" in a handwriting font.

| Rule | Result | Reason |
|---|---|---|
| P5 | fail | Saturated blue is outside the palette |
| U1 | fail | Corners are rounded about 12 px; limit is 4 px |
| U3 | fail | Gloss and gradient fill |
| T1 (HARD) | fail | Third typeface |
| T3 | fail | All caps body-length label |

Verdict: `reject` (a HARD rule failed). What to change: flat Deep umber fill, 2 px Dungeon stone border, chamfered corners, Alegreya Sans in Bone, label "Attack".

Candidate dialogue (Mysterious Figure): "Hey buddy, could you maybe grab me a sword? Thx!"
- N2 fail: modern slang ("Thx"). Voice fail: he is clipped, cryptic and does not explain.
- Revision for the owner to consider: "A blade. The one the bandit carries. Bring it." (Producer's illustration of the voice, not approved content.)

## Integration (not done; needs your go-ahead)
Adding the box to the live crew needs these edits, none of which have been made or tested:
1. Replace `03_DEVELOPMENT_WORKFLOW.mmd` with the `.with_style_guide.mmd` file.
2. Add a box `SG` to `pipeline.json`, with `"roles": ["development-style-guide"]`, a `guide` text like the critic's, a `verdict_arrows` mapping (accept and revise outcomes to "Meets style guide" or "Style violations"), and a loop cap of 2 on `SG` / "Style violations".
3. Add `development-style-guide` to `orchestration/allowlists.json` (suggested grants: Read Write Edit Glob Grep).
4. Copy `development-style-guide.md` into `agent_design/development_candidates/`.
5. Check `run_pipeline.py`: the critic's verdict checks are partly critic-specific code, and the style verdicts (accept, revise, reject) differ from the critic's two. Run `python3 run_pipeline.py --check` and `python3 tests/test_pipeline.py` afterward; the tests were not copied into this session.

## Assignment checklist
- [x] Style guide with concrete rules: `style_guide.md`
- [x] Agent that applies the rules: `development-style-guide.md`
- [x] Scores with reasons, and violations named by rule ID: role file sections 2 to 4
- [x] Refinement loop and cap: diagram above (the loop and the cap are crew-level; the role file has no loop section)
- [x] Approval queue showing scores: loop diagram above; role file section 3 says an `accept` only sends the candidate to the user's approval queue
- [x] Stylistic, not only technical, checks: technical checks are separate and do not raise the score
- [x] Approved work becomes references: `style_guide.md` section 7
- [x] Same process for dialogue: section 6 of the guide and the dialogue example above
- [ ] A real run on content: not done. Evidence so far is STATIC or SIMULATED
- [ ] Checked against the Classroom assignment text and rubric: not done (the requirements came from the lecture summary)

## Open items for the user
1. The Classroom assignment text, rubric and due date were not seen.
2. The palette, fonts and rules are the Producer's first choices; swap in your own where you disagree. Font licences are unchecked.
3. The live pipeline is unchanged and the new role has not run.
4. Only the Nov 9 version of the crew was available; the Nov 12 Assignment 4 zip may differ.
5. Offered next step: run the Style Guide Agent for real on one button and a few dialogue lines, through a staged run, to give the assignment an EXECUTED example. This costs money on your account (cap 2.00 USD per run), so I have not started it.

STATUS: done (first draft)
OUTPUTS: work/A6-001/style_guide.md, work/A6-001/development-style-guide.md, work/A6-001/03_DEVELOPMENT_WORKFLOW.with_style_guide.mmd, work/A6-001/README.md, work/A6-001/producer_first_draft.md
ISSUES: see "Open items for the user"
