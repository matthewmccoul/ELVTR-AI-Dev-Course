# Beggar item and area rumor rule (PROPOSAL, not approved)

Version 1 | Task T001 step 6 (brief s006) | Author: development-systems-designer | Status: PROPOSAL, for user review | Inputs read: s005 reviews; information_rules.md; style_guide.md; beggar notes and strings; GDD | Evidence: STATIC

## Rule
1. **Allowed sources.** Blanks `{item_name}`, `{area_name}`, `{area_vague}` and `{monster_name}` may be filled only from the world's known set: items the party has seen in the open, areas with cleared fog, and monster types already met.
2. **Never eligible.** Unfound loot, secret doors, hidden traps, unvisited areas, anything concealed until searched or magically found (I4).
3. **Selection.** A rumor is picked at random from eligible types. If none is eligible, a no-news line is used (to be authored).
4. **Low-stage form.** A low-stage rumor may use the vague form and omit exact locations. It never adds facts the adventurer lacks.
5. **Free.** Rumors are asked for, not sold (Critic finding 1).
6. **Seer boundary.** The Beggar gives no body locations or hidden-item positions; approximate locating stays with the paid Seer.

## Hand-off to Software and AI Integration Engineers
- Build an eligible-set query from world state; drop any rumor whose blank the set cannot fill.
- Fill blanks only from that query, never from full item, map or monster tables.
- Pick the text form from favor stage; never show stage or score (I3).
- Log the chosen rumor type for QA, hidden from the player.
- The LLM never names items or areas.

## Answers to notes.md section 1 (PROPOSAL)
- **Item 2 (accuracy and stage):** vague form at lower stages, plain form at higher; cut-off stages and whether rumors can be false stay TBD (Systems Designer).
- **Item 3 (hostile Beggar):** keep refusal and farewell, no combat, since the GDD gives attacks on sight only to monster groups and the faction; user to confirm.

STATUS: done
OUTPUTS: work/T001/content/beggar/rumor_rule_proposal.md
ISSUES:
- User must approve or change this rule (Owner: user).
- Any priced-rumor idea is a user decision; none is proposed (Owner: user).
- No-news rumor line needs authoring (Owner: Narrative Designer).
- `beggar_placement.md` line 6 already uses the GDD wording (no sold rumors) and was checked in s008. Its old "not changed here" note was replaced in v0.3 (its revision record); remaining stale revision-record lines are for the World Designer to update (Owner: World Designer).
- Strings rows `beggar_rumor_item_vague` and `beggar_rumor_item_plain` were reworded in v0.3 to name only the item and area; they rely on this rule being approved and built (Owner: user, then Software Engineer).

Revision note (brief s010, STATIC): the stale "line 103" claim in the placement-file issue above was reworded without a line number; the rule itself is unchanged and remains PROPOSAL, for user review.
