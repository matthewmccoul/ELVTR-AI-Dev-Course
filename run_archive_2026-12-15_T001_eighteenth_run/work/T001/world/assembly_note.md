Version 0.1 | Task T001-s012-world (brief s012) | Author: development-world-designer | Status: PROPOSAL (every item below is PROPOSAL; nothing here is an approved rule) | Inputs read: work/T001/world/beggar_placement.md (v0.5); work/T001/world/beggar_placement.json (v0.5); work/T001/content/beggar/identity.md (v0.4); work/T001/content/beggar/beggar_strings.csv; work/T001/review/s011/assessment.md; GDD Watchers and Town Characters | Evidence: STATIC (text inspection; no level built). Unreal assembly: NOT RUN.

# Town assembly note: the Beggar (npc_beggar)

## 1. What the Beggar's town assembly consists of (PROPOSAL)
| Part | Value (PROPOSAL) | Source |
|---|---|---|
| Spawn point | Stationary spot `town_spot_beggar_mine_gate`: against the town-side wall of the walkway to the mine mouth, facing the walkway, not on the path | `beggar_placement.json`, `placement.spot_id` |
| Interaction trigger | Player comes within an interaction radius of the spot (radius TBD, UI/UX Designer and Software Engineer); a prompt is shown (wording TBD, UI/UX Designer) | `placement.interaction_radius`, `interaction_prompt` (both TBD) |
| Rumor gate | A request for a rumor is offered only as `beggar_rumor_offer` plays. Which rumor form (vague or plain) plays, and whether a rumor can be false, are TBD (Systems Designer). Item and area blanks name only what the player may already know (PROPOSAL, style guide I4; pending Systems Designer or Producer decision) | placement.md sections 7 and 8 (items 5 to 7) |
| Favor stage input | Five stages (hostile to allied) choose the lines and the animation state. The stage is not shown to the player | `line_to_state_pairs`; GDD Encounter Choices |
| Strings file read | `work/T001/content/beggar/beggar_strings.csv`, 27 draft rows (Narrative Designer) | placement.md section 6 |
| Profile file read | `work/T001/content/beggar/identity.md` (v0.4; name Hob Tallow is a PROPOSAL awaiting user approval) | identity.md |
| Animation states | idle (BEG-ANM-001, placeholder), talk (BEG-ANM-002, needed), beg (BEG-ANM-003, needed); point, refuse, turn_away, accept_coin, bless have no asset ID yet | `animation_states` |
| Model | BEG-MDL-001, placeholder stand-in (not a beggar) | `model` |

## 2. Split of work (PROPOSAL)
- **World Designer (this crew member):** placement spec and placement data (`beggar_placement.md` and `.json`); the trigger's location and extent as a spec only; the rumor-gate rule as it is decided by others; the spot's relation to the walkway and the shop.
- **Software Engineer (later task, benched now):** the Unreal actor for `npc_beggar`; the trigger volume or interaction component at the spawn point; loading the strings table and the profile values; wiring favor stage to lines and states; path clearance check.
- **Asset Curator:** BEG-ANM-002 and BEG-ANM-003, plus asset IDs for the other states; a real model to replace BEG-MDL-001 if the user approves one.
- **Narrative Designer:** the strings and identity files. Nothing in this note changes their wording.

## 3. What is not decided (raised, not decided)
- Interaction radius, prompt, and path clearance (UI/UX Designer; Software Engineer).
- Whether the Beggar is absent, moves, or enters the dungeon (Systems Designer; default is present in town only, PROPOSAL).
- Rumor price, the known-set rule, and the backstory (user decisions, awaiting reply).
- Gods' identities and gender (user decision; `{good_god}`, `{evil_god}`, `{neutral_god}` stay placeholders).
- Where any toll or extortion other than the boss's descent toll is collected (Systems Designer; not placed here).

## 4. Unreal assembly status
- Unreal assembly of the town and the Beggar's actor, trigger, and string-table load: **NOT RUN**. The Software Engineer is benched for this task, and Unreal Engine can be run only by the Producer, Software Engineer and QA Tester through scoped wrappers. The Unreal build is a later task.
- Nothing in this note has been built, opened, or tested.
