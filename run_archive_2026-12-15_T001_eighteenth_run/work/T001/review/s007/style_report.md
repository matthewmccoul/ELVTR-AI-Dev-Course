Version 1 | Task T001 (brief s007-style-guide) | Role: development-style-guide | Status: needs-revision (verdict revise) | Evidence: STATIC (inspection only; nothing run)

Read check:
- work/T001/review_briefs/s007-style-guide.md (34 lines)
- work/inputs/style_guide.md (149 lines; v0.1 draft, no RETIRED rules, so retired_rules.md not needed)
- work/inputs/references/information_rules.md (11 lines; I1 to I7 scored as section 7)
- work/placeholders.csv (3 lines; BEG-MDL-001 and BEG-ANM-001 are `open`)
- work/T001/review/s005/style_report.md (83), work/T001/review/s005/assessment.md (59)
- work/T001/content/beggar/identity.md (50), beggar_profile.json (83), beggar_strings.csv (28), notes.md (48), beggar_style_row_proposal.md (13), rumor_rule_proposal.md (30)
- work/T001/assets/beggar/manifest.csv (5), notes.md (74)
- work/T001/world/beggar_placement.md (103), beggar_placement.json (121)
- NOT opened (binary, per brief): characterMedium.fbx, idle.fbx. No image viewed this round (Preview.png was viewed in round 1; its findings are carried over, not re-seen). Narrative and asset reference files were not re-opened this round; the comparison below relies on the round 1 reading. The model has still not been rendered.

# Style report
Candidate: Beggar "Hob Tallow" (npc_beggar): dialogue, identity/backstory, placeholder model and idle animation, placement spec. Type: narrative text plus 3D asset placeholder plus records. Round: 2.

## Round 1 items
| Item | State | Evidence |
|---|---|---|
| N3 (backstory sentences over ~20 words) | **fixed** | identity.md line 11 is now split into short sentences, e.g. "When the shaft broke into the old workings below, the claim owners kept the ore." and "They left the haulers with the debts." The longest, "Folk ask him what is moving down there, and he tells them what he has heard.", is about 15 words. Dialogue lines are all under about 30 words; the longest sentence is about 21 words (strings.csv line 25 has two sentences, the first about 12). |
| I4 (item rumors vs hidden loot) | **partly fixed** | rumor_rule_proposal.md lines 6-7 now record the rule (blanks only from the known set; never unfound loot, secret doors, hidden traps, unvisited areas), labelled PROPOSAL, "not approved". beggar_placement.md line 72 and notes.md item 4 point to it. The lines are unchanged: strings.csv line 22 "Somebody's got a {item_name} stashed out past {area_vague}. Don't ask me who." and line 23 "A {item_name} went down into {area_name} with a dead man's pack." They are safe only if the user approves the rule and the game follows it. "stashed" suggests concealed loot, which the rule would have to exclude. |
| P5 (stand-in model colours) | **still open (record improved)** | assets/beggar/notes.md section 10 item 2 says the skin is UNCONFIRMED: the FBX names no texture, and the red and cyan skins seen in Preview.png are not linked to any PNG. manifest.csv line 2 now says "skin texture unconfirmed, pack skins red and cyan do not fit". No recolour was made and no render exists, so P5 cannot be passed. |
| Optional wording ("gods who speak too loudly in the street") | **fixed** | identity.md line 28 and beggar_profile.json line 38 now read "preachers who shout about the gods". |

Other round 1 items seen fixed (style-relevant only): the rumor price is removed from strings (line 19 "Ask away.", line 13 has no threshold); the "wet stairs" and gate lines are gone (line 3 now "The crew's counting heads."); the god lines are pronoun-neutral except line 27, which uses the GDD's "his" example; manifest.csv line 3 reads "idle clip (unverified: not played)". beggar_placement.md line 6 now uses the GDD wording, so the "sells rumors" problem in notes.md line 48 is out of date (that note is stale; see Technical checks).

## Rule table
Dropped (no rules checked, weight rescaled): Typography (no fonts or text styling in the candidate), UI shape and layout (no panel, icon or log), Animation and effects (A1 waived; A2 to A4 do not apply: no floating text, effects or flicker).

| Rule | Result | Reason |
|---|---|---|
| P1 (HARD) | not checked | Text carries no colour. The FBX texture is unconfirmed (assets notes.md section 10 item 2). Needs: the texture assigned to the model, or a render. |
| P2, P3, P4 | not checked | No screen or UI colour use in the candidate. |
| P5 | partial | Preview.png (round 1) showed saturated red skin, cyan-blue shoes and near-white shirts, outside the palette table. The skin the FBX will use is unconfirmed, so partial, not fail. Not waived: section 10 waives only M1, M2, M4, M5, A1. |
| T1 to T4 | not checked | No fonts or UI text styling. |
| U1 to U6 | not checked | No panels, icons or log. |
| M1, M2, M4, M5 | waived (placeholder) | BEG-MDL-001 is an open row (placeholders.csv line 2). |
| M3 | pass | The pack preview (round 1) shows matte toon shading, no glass, polished metal, plastic or concrete. Judged from the 2D preview only; the FBX was not rendered. |
| A1 | waived (placeholder) | BEG-ANM-001 is an open row (placeholders.csv line 3). |
| A2, A3, A4 | not checked | No floating text, effects or flicker. |
| N1 | pass | Concrete detail. identity.md line 7: "A stooped old hauler in a patched leather apron, one boot laced with wire, holding a dented tin cup in both hands." strings.csv line 21: "A man who lost two fingers there told me, so take it straight." Voice fits the section 6 Beggar row: wheedling (line 8 "Bread doesn't pay for itself."), "they say" rumors (lines 20, 27), plainer rumors at higher stages (lines 21, 23, 25). |
| N2 | pass | No slang, meta jokes or real-world references. Line 10 "Your call, friend." is casual but not slang. |
| N3 | pass | All dialogue lines under about 30 words, sentences under about 20; backstory now split (see Round 1 items). |
| N4 | pass | No exclamation marks in any line. |
| N5 | pass | Blanks are brace-wrapped and all nine are listed in beggar_profile.json lines 65-75: `{player_name}`, `{coin_amount}`, `{monster_name}`, `{area_name}`, `{area_vague}`, `{item_name}`, `{good_god}`, `{evil_god}`, `{neutral_god}`. |
| N6 | pass | Violence is brief and plain. Line 21 "lost two fingers"; line 23 "a dead man's pack"; identity.md line 11 "He never came back up." |
| I1 (HARD) | pass | No enemy HP or mana anywhere. |
| I2 (HARD) | pass | No relationship number, bar or meter. Favor stages appear only in the `context` column and placement JSON (data, not player text). |
| I3 (HARD) | pass | Warmth is shown by wording. Line 2: "I'm not talking to you, {player_name}. Walk on." Line 6: "You've earned a nod from me, and I don't hand those out." No line names a stage or score. |
| I4 | partial | Lines 22-23 can point at hidden loot unless the proposed known-set rule is approved and built. The rule is recorded (rumor_rule_proposal.md lines 6-7) but is a PROPOSAL, not approved. Becomes pass when the user approves it (or the lines are reworded to name only seen items). |
| I5 | not checked | Covers the seer; the Beggar is not the seer. Note: rumor_rule_proposal.md line 11 keeps body and hidden-item positions with the Seer, consistent with the guide. |
| I6 | pass | Gods appear only as NPC folk-talk with blanks. Line 28: "Nobody knows what {neutral_god} makes of anybody, and that worries me more." Line 26 "{good_god} still keeps an eye on this corner" is a figure of speech and adds no authored power. No god reasoning is shown. |
| I7 | not checked | No message-log content. |

Technical checks (separate, no effect on score): manifest.csv, placeholders.csv and the placement JSON agree on BEG-MDL-001 and BEG-ANM-001 paths and status. FBX only, no GLB. Talk and begging animations still missing (BEG-ANM-002, BEG-ANM-003 `needed`); point, refuse, turn_away, accept_coin and bless have no asset IDs (placement JSON lines 69-73). Stale text: notes.md line 48 says beggar_placement.md line 6 "still says 'sells rumors'", but it no longer does; beggar_placement.md line 103 says the "wet stairs" and gate lines are "not changed here", but they are gone from the strings. beggar_style_row_proposal.md (v0.1) still stands as a proposal only. beggar_profile.json lines 22 and strings line 10 ("friend" at allied) are consistent (the rule is "never 'friend' to a stranger"). The files were not re-parsed this round (notes.md says parse checks were run in the narrative round: EXECUTED there, not re-run here).

Placeholder allowances:
- BEG-MDL-001 (model, characterMedium.fbx), waived M1, M2, M4, M5. The final model must meet: M1, worn dwarven-world surfaces (leather apron, rust-dark or dented metal, tallow, dust); M2, a look that works under warm torch light against cold dark stone with deep shadow; M4, weathered and slightly strange, not cute (a worn, stooped old man, not a rounded toy figure); M5, one shared look with the other town and dungeon assets through a common filter, tint or texture treatment. P1 to P5 and M3 still apply to it now.
- BEG-ANM-001 (idle, idle.fbx), waived A1. The final animation must meet: A1, heavy and deliberate, not floaty or springy (slow breathing sway, the cup held in both hands). It also needs talk, begging, point, refuse, turn-away, accept-coin and bless clips.

Category scores (weights from section 9; kept total 65: Palette 15, Materials 15, Narrative 25, Information 10; each rescaled by 100/65):
- Palette: P5 partial = 0.5 of 1 rule checked; 15 x 100/65 = 23.08 x 0.5 = 11.54.
- Materials and environment: M3 pass = 1 of 1 (M1, M2, M4, M5 waived); 23.08 x 1.0 = 23.08.
- Narrative tone and voice: N1 to N6 all pass = 6 of 6; 25 x 100/65 = 38.46 x 1.0 = 38.46.
- Information rules: I1, I2, I3, I6 pass, I4 partial = 4.5 of 5 (I5, I7 not checked); 10 x 100/65 = 15.38 x 0.9 = 13.85.

Candidate score: 87 (11.54 + 23.08 + 38.46 + 13.85 = 86.93, rounded). No HARD rule failed.

What to change:
1. Item-rumor lines (strings.csv lines 22-23) and rumor_rule_proposal.md, I4: the user must approve the known-set rule (hidden features "concealed until found by searching or magic; nothing in the candidate ... gives them away beforehand"), and the Software Engineer must build it. Alternatively reword lines 22-23 so they name only items the player has seen (for example, drop "stashed" from line 22). Not a Style Guide decision.
2. BEG-MDL-001, P5 ("no saturated colors outside the table (no neon, no pastel)"): confirm and record which skin the stand-in uses, then recolour it to palette colours or replace it. Until then P5 stays partial. If the user wants this settled sooner, a render of the FBX with its assigned skin is needed (no viewer available to this agent).
3. Housekeeping (no score effect): update notes.md line 48 and beggar_placement.md line 103 so they match the current files.
4. Final asset (not now): meet the allowances above when BEG-MDL-001 and BEG-ANM-001 are replaced.

Reference comparison:
- Narrative (old_module_blurbs.md, earthsea_passages.md; compared from the round 1 reading, files not re-opened this round): the Beggar's short sentences still match both. The shortened backstory is now closer to Earthsea's plain declarative style ("He never came back up."). Line 16 "The dark doesn't forgive." and line 17 "Something down there is always listening." remain in the blurbs' ominous-hook manner.
- Asset references (eq1_gallery.pdf, mordor sheets, materials_description.md): not compared. The FBX is not rendered, and the pack's cartoon preview does not match the TSR-painting or Mordor looks. Only the section 10 allowance excuses this for M1, M2, M4, M5.
- The section 8 row proposed in beggar_style_row_proposal.md cannot be added: the score is under 90 and the verdict is not accept. It is the user's decision in any case.

Candidate verdict: revise
(Section 9 alone would allow accept at 87 with no HARD fail. The brief requires all new text and records to meet the guide, and I4 and P5 are still partial, so the verdict is revise. This is not an approval; only the user approves.)

Overall score: 87
Verdict: revise

STATUS: needs-revision
OUTPUTS: work/T001/review/s007/style_report.md
ISSUES:
1. I4: the item-rumor rule is a PROPOSAL awaiting the user's approval (Owner: user, then Software Engineer to build it).
2. P5: the stand-in model's skin is unconfirmed, and the preview shows red and cyan outside the palette. Needs a recolour, a replacement, or a render to settle (Owner: Asset Curator).
3. The guide is silent on how P rules apply to model textures. Proposal for the user: add a one-line scope note to section 1 (unchanged from round 1; the agent has not edited the guide).
4. Stale notes (notes.md line 48; beggar_placement.md line 103) need a tidy-up (Owner: Narrative Designer and World Designer).
