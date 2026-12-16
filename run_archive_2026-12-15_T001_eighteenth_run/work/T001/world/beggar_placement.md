# Beggar placement spec (npc_beggar, town side)

Version 0.5 | Task T001-s012-world (brief s012: housekeeping from s011 assessment, carry-forward item 1; sections 7, 12, 13 and 14 only) | Earlier: Version 0.4 | Task T001-s010-world (brief s010) | Earlier: Version 0.3 | Task T001-s008-world (brief s008, revision of T001-s006-world after review s007; step 8, box C1) | Author: development-world-designer | Status: PROPOSAL (all placement is PROPOSAL; the town layout is not fixed in the GDD; the Beggar's identity is the Narrative Designer's PROPOSAL awaiting user approval) | Inputs read: pipeline_state/tasks/T001/failures_recent.md; work/T001/review/s007/critic_report.md; work/T001/review/s007/style_report.md; work/T001/review/s007/assessment.md; work/T001/review/s011/assessment.md; work/T001/world/beggar_placement.md and .json (v0.4 / 0.3); work/T001/content/beggar/identity.md (v0.4); work/T001/content/beggar/beggar_strings.csv; GDD parts 01 Executive Summary, Scope of This Demo, Loot Resources and Town Services, Watchers and Town Characters, Assessment Consequences, Boss Encounter, Player Feedback, 04 Technical Strategy (as read in earlier rounds; the s008 brief names the toll rule only through the Critic and identity.md) | Evidence: STATIC (no level built; Unreal map building: NOT RUN)

## 1. Summary
The Beggar (`npc_beggar`, GDD: AI NPC, loosely Good) sits at the town side of the mine mouth, the way into the dungeon. He is placed where every adventurer passes on the way down, so he is easy to find without being in the way. He asks for coin, and he can be asked for rumors (GDD wording, Watchers and Town Characters). His placement is one stationary spot with a short set of animation states. He does not move, follow, or enter the dungeon.

## 2. Spot and placement (PROPOSAL)
| Field | Value (PROPOSAL) |
|---|---|
| Spot ID | `town_spot_beggar_mine_gate` |
| Zone | Town, the walkway between the town square and the mine mouth (PROPOSAL; "mine gate" is a generic name for this walkway. No toll gate is placed in this spec.) |
| Position | Against the wall on the town side of the walkway, out of the wind. Not on the path itself. |
| Facing | Faces the walkway, so the adventurer sees him on the way down and on return. His back is to the wall. |
| Approach | From the town square side, so the adventurer meets him before the mine mouth. Approach side is `town_square_side`. |
| Blocking | He must not block the path. Path clearance is TBD (World Designer to set with the Software Engineer in a later task). |
| Interaction radius | TBD (UI/UX Designer and Systems Designer). |
| Interaction prompt | TBD (UI/UX Designer). |

Reason for this spot (PROPOSAL): the identity file gives him "a seat out of the wind near the mine mouth" and says he listens to who goes in and out. The spot sits in that flow, in sight of the shop (PROPOSAL), and clear of the healer's and the seer's spaces.

No toll is placed by this spec (PROPOSAL note). The GDD's bandits "have taken to extorting people going in and out of the mine" (Watchers and Town Characters), and the bandit boss's toll is at the descent (Boss Encounter: "demanding a toll to let the adventurer pass"). The GDD does not say where the extortion of ordinary passers-by happens. The identity file states only that the crew extorts people going in and out of the mine and does not state a toll location. Whether any toll is collected at the town walkway or the mine mouth is an open question, not a fact, and is raised to the Systems Designer (section 8, item 9).

## 3. Town layout (PROPOSAL, not fixed by the GDD)
```mermaid
flowchart LR
  SQ([Town square: hub - PROPOSAL])
  SH[Shop]
  RS[Rest]
  HL[Healer]
  SE[Seer]
  CC[Character creation]
  MG[[Walkway to mine mouth - PROPOSAL]]
  BG(((npc_beggar at town_spot_beggar_mine_gate)))
  MM[/Mine mouth: dungeon entrance - PROPOSAL/]
  SQ --- SH
  SQ --- RS
  SQ --- HL
  SQ --- SE
  SQ --- CC
  SQ --> MG
  MG --- BG
  MG --> MM
  BG -. in sight of .- SH
```
Notes on the diagram: every service and the Beggar are on the town side of the mine mouth. Only the Beggar's spot is placed; the other points are PROPOSAL positions for the layout pass. The dotted edge is a sight line, not a rule.

## 4. Idle and interaction behaviour (PROPOSAL, looks only; timings TBD)
- **Idle:** stationary, leaning on the wall, cup held in both hands, slow breathing sway (PROPOSAL look). The idle loop is `BEG-ANM-001`, currently a placeholder clip that has not been played or verified (manifest and licence records).
- **Talk:** when a line plays, the Beggar faces the adventurer and gestures with one hand. Talk clip `BEG-ANM-002` (needed).
- **Begging stance:** one hand out, slumped, cup shaken once when the coin ask plays. `BEG-ANM-003` (needed).
- **Further states from the Narrative notes (no asset yet):** point (rumor direction), refuse (neutral to hostile lines), turn away (hostile), accept coin (thanks), bless (hand to chest). Each needs an asset ID when the Asset Curator adds one. Timings are TBD.
- **Hostile favor:** the Beggar turns his back, per the Narrative notes. Whether he does more is an open question (see section 8).

## 5. Conditions for appearance (PROPOSAL)
- Default: the Beggar is present at `town_spot_beggar_mine_gate` whenever the adventurer is in town.
- Absence, moving to another spot, or appearing in the dungeon: TBD. The GDD does not say. Raised as a question, not decided.
- Favor stage does not change whether he is present. It only changes the lines and the animation state (see section 6). This is PROPOSAL, because the GDD does not say whether a hostile watcher may leave.

## 6. Dialogue and state links
- Lines come from `work/T001/content/beggar/beggar_strings.csv` (27 draft rows, Narrative Designer). Referenced by path only. This spec does not change the lines; line wording is the Narrative Designer's.
- Favor stages used for line selection: hostile, threatening, neutral, friendly, allied (GDD Encounter Choices, 5-stage scale).
- Each stage pairs with the animation states in `beggar_placement.json`: the greeting line uses talk; the coin ask uses beg; a rumor uses point.
- Pairing is PROPOSAL; the Software Engineer wires it later.

## 7. Rumors and dungeon places (stable IDs)
The GDD says the Beggar asks for coin and can be asked for rumors, chosen at random, and that rumors become more accurate and helpful the more he likes the adventurer. The GDD does not say that rumors cost coin, and this spec does not assume a rumor price. Whether any rumor costs coin is a question for the user and the Systems Designer (section 8, item 10).

- Rumor string IDs that name a place: `beggar_rumor_monster_vague`, `beggar_rumor_monster_plain`, `beggar_rumor_item_vague`, `beggar_rumor_item_plain`.
- Their blanks `{area_name}` and `{area_vague}` need stable dungeon area IDs, for example `area_<id>`. **No dungeon area IDs exist yet.** The dungeon floor spec is not part of this task. This spec invents no IDs. The rumor target field is `TBD: dungeon_area_id`.
- Rule for which rumor form (vague or plain) plays at each stage, and whether a rumor can be false: TBD (Systems Designer). Not decided here.
- Item rumors must not reveal the position of a hidden feature (style guide information rule I4; Narrative notes item 4). PROPOSAL: item and area blanks are filled only from items and areas the player may already know. Which items and areas may be named is a Systems Designer or Producer decision (section 8, item 6).

## 8. Open questions (raised, not decided)
1. Town layout: where the square, shop, rest, healer, seer and character creation sit relative to the walkway to the mine mouth. PROPOSAL only; owner: user or Producer (layout pass).
2. Conditions for the Beggar's appearance, absence, or moving. Owner: Systems Designer.
3. Whether a hostile Beggar does anything beyond refusing and turning away. Owner: Systems Designer.
4. How the Beggar learns of events (GDD silent). Owner: Systems Designer with AI Integration Engineer.
5. Rumor stage rule and accuracy. Owner: Systems Designer.
6. Rule that item and area blanks may only name items and areas the player may already know (style guide I4). Owner: Systems Designer or Producer; then the Narrative Designer marks the item-rumor lines safe.
7. Dungeon area IDs and item IDs to fill rumor blanks. Owner: World Designer in the dungeon-floor task, then Software Engineer.
8. Interaction radius, prompt and path clearance. Owner: UI/UX Designer and Software Engineer.
9. Whether the bandits collect any toll or extortion outside the descent, and if so where (the GDD places the boss's toll at the descent and extortion "in and out of the mine", but gives no location for the extortion). Not a fact in this spec. Owner: Systems Designer.
10. Whether any rumor costs coin. The GDD is silent. Owner: user (rule change) with Systems Designer.
11. Animation timings. Owner: Software Engineer with the Asset Curator.

## 9. Handoffs
- Software Engineer (later task): build and wire `npc_beggar` at `town_spot_beggar_mine_gate` from `beggar_placement.json`. Check the spot is not blocking.
- Asset Curator: `BEG-ANM-002` and `BEG-ANM-003` are needed. The placeholder model and idle are open in the register; see `work/T001/assets/beggar/`.
- QA Tester: check that the Beggar is present in town, the spot is reachable, and the rumor blanks are filled from game state, not left empty.

## 10. Unreal and maps
- Town map building and placement in Unreal: `NOT RUN - Unreal Engine not available to this agent; only the Producer, Software Engineer and QA Tester can run it.`
- No level was built, opened or tested. The placement is a spec only.

## 11. Revision record (v0.2, brief s006)
- Removed the statement that the Beggar sells rumors (section 1). The GDD wording is used.
- Removed the rumor price field and the `coin_amount` blank from the rumor links; the price question is raised (section 8, item 10).
- Marked the "mine gate" walkway as a generic PROPOSAL name and recorded that no toll is placed here (section 2).
- Tied the bandit toll to the GDD and raised any other toll as a question (section 2, section 8 item 9).
- Recorded the item-rumor blanks rule (I4) as PROPOSAL pending a decision (section 7).
- Town layout unchanged otherwise.
## 12. Revision record (v0.3, brief s008)
- Section 2 and open question 9: the toll location is no longer implied. It is an open question for the Systems Designer, consistent with identity.md (v0.3 at the time, which stated only that the crew extorts people going in and out of the mine; v0.4 also gives no toll location, STATIC check in s012).
- Corrected the identity quote in section 2 to the file's actual words ("a seat out of the wind near the mine mouth").
- Replaced the stale v0.2 note on the placement, checked against the current files (STATIC): the rumor-price line and the "wet stairs" line are gone from the Beggar text, and identity.md v0.3 stated no toll location.
- Done in v0.3 (checked STATIC in `beggar_strings.csv`, v0.4 check): the item-rumor lines 22 and 23 were reworded (style I4), and the god-line conditions are on rows 25 to 28. Row 24 (`beggar_rumor_god_vague`) got a PROPOSAL condition in the Narrative Designer's v0.4 pass; that pass is not re-checked here.
- Crew wording: the "mine mouth" crew wording removal is now done (superseded in v0.5, section 14). `beggar_strings.csv` line 3 no longer says "mine mouth", and `identity.md` v0.4 gives the crew no toll location. The residue in `beggar_strings.csv` line 7 ("before the crew makes you pay on the way in") was judged safe by the Critic in s011 (carry-forward item 1); it is closed as safe, with no change to the line.
- Still open, not changed here: the backstory (PROPOSAL, awaiting user decision).
- Town layout otherwise unchanged. Map building: NOT RUN.

## 13. Revision record (v0.4, brief s010)
- Lines 106 and 107 (section 12) were stale: they listed the item-rumor lines and god-line conditions as still open, though v0.3 changed them. They now record those as done, and the "mine mouth" crew wording as in progress under Narrative step 10, not done.
- Version header moved to 0.4. Section 2 and open question 9 are unchanged; the crew's location stays open (section 2, "Reason for this spot", and section 8 item 9).
- `beggar_placement.json` was not edited: it does not repeat the stale claim. Its `version` field still reads "0.3" (see ISSUES).
- No design change. Evidence: STATIC (text inspection of `beggar_strings.csv` and `identity.md` references). Map building: NOT RUN.

## 14. Revision record (v0.5, brief s012)
- Housekeeping from the s011 assessment, carry-forward item 1 (owner: World Designer for these lines only).
- Section 12 (v0.3 record) and section 7: "I4" is now "style guide information rule I4" (section 7). The GDD does not contain I4.
- Section 12, crew wording: marked done. The `identity.md` version it cites is now v0.4, which gives no toll location. `beggar_strings.csv` line 3 is fixed; line 7 is closed as safe per the s011 Critic (no text change).
- `beggar_placement.json` mirrored: version 0.5, task_id T001-s012-world, identity v0.4 in inputs_read, `crew_wording` set to done.
- Unchanged: the toll question (section 8, item 9), priced rumors and the known-set rule (section 8, items 6 and 10), the backstory and the gods' identities (PROPOSAL awaiting user decision), and the town layout.
- Evidence: STATIC. Map building and placement in Unreal: NOT RUN.
