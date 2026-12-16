Version 1 | Task T001 (brief s009-style-guide, round 3) | Role: development-style-guide | Status: needs-revision (verdict revise) | Evidence: STATIC (inspection only; nothing run)

Read check:
- work/T001/review_briefs/s009-style-guide.md (37 lines)
- work/inputs/style_guide.md (149 lines; v0.1 draft, no RETIRED rules, so retired_rules.md not needed)
- work/inputs/references/information_rules.md (11 lines; I1 to I7 scored as section 7)
- work/placeholders.csv (3 lines; BEG-MDL-001 and BEG-ANM-001 are `open`)
- work/T001/review/s007/style_report.md (92), work/T001/review/s007/assessment.md (40)
- work/T001/content/beggar/beggar_strings.csv (28 lines), identity.md (50), beggar_profile.json (85), notes.md (56), rumor_rule_proposal.md (31)
- work/T001/assets/beggar/manifest.csv (5), notes.md (88)
- work/T001/world/beggar_placement.md: searched with Grep (lines 6, 12, 22, 58, 62, 83, 97-107 seen); not read in full. beggar_placement.json: not opened (it carries no player text or colour; the brief's style rules do not need it).
- Role briefs s008-*: not opened (context only; their outputs were read directly).
- Images viewed: skins_extracted/survivorFemaleA.png, survivorMaleB.png, zombieA.png, zombieC.png (all four). Folder listing: those four PNGs only. NOT opened: any .fbx. No render of the model exists.

# Style report
Candidate: Beggar "Hob Tallow" (npc_beggar): dialogue, identity/backstory, placeholder model and idle animation, placement spec, rumor-rule proposal. Type: narrative text plus 3D placeholder assets plus records. Round: 3.

## Round 2 findings
| Finding | State | Evidence |
|---|---|---|
| I4 (item rumors vs hidden loot) | **fixed (text)**; the fill rule is still a PROPOSAL | beggar_strings.csv line 22 now reads "Somebody was seen waving a {item_name} about out past {area_vague}. Don't ask me who." and line 23 "A {item_name} was seen lying in {area_name}, and plenty of folk have walked past it. Go careful when you look." "stashed" and "dead man's pack" are gone. Both lines now describe something already out in the open ("seen waving", "seen lying ... plenty of folk have walked past it"), and both context cells say "{item_name} is filled only from items the player has seen (rumor_rule_proposal.md, PROPOSAL)". So the lines name only items the player has seen, by authored intent. That is only guaranteed in play when the game fills the blank from the known set (rumor_rule_proposal.md line 6, PROPOSAL, not approved). I score the text, which is what the guide asks me to judge. |
| P5 (stand-in model colours) | **still open** | assets/beggar/notes.md line 76: "The FBX ... still names no skin, so which of the four skins it uses is still UNCONFIRMED." Line 77: "Render: NOT RUN". Line 78: "P5 stays PARTIAL. No recolour was made". No render, no recolour, no replacement. manifest.csv line 2: "skin texture unconfirmed ... outside palette P5". |
| Stale notes | **partly fixed** | Fixed: content notes.md line 50 now says beggar_placement.md line 6 uses GDD wording; beggar_placement.md lines 104-106 replace the old "not changed here" note; the assets notes colour wording is now one description (lines 32, 64, 66-67 match manifest.csv line 2). Still stale: beggar_placement.md line 107 says the item-rumor lines 22 and 23 and the god-line conditions (lines 25 and 27) are "not changed here" and "still owned by the Narrative Designer"; content notes.md section 7 (lines 53-55) shows they were changed in v0.3. rumor_rule_proposal.md line 30 says beggar_placement.md "line 103 still has an old 'not changed here' note"; that line was replaced. assets/beggar/notes.md lines 71 and 75 say zombieA.png and zombieC.png were "not viewed"; I viewed them this round (below). |

## Skin check (new this round; STATIC, viewed)
- survivorFemaleA.png: flat saturated dark red face and body (about #8A2018), light-cyan shirt panel, a saturated blue (#3070C0) patch, orange (#E07840) block. Outside the palette table; Ember red is reserved for danger (P4) and this is not that.
- survivorMaleB.png: salmon-orange skin (about #F89878), brown hair, pale blue-grey shirt. Salmon is not in the table; borderline pastel.
- zombieA.png: desaturated blue-grey skin, but a saturated cyan UV patch (about #30B0D0) and an orange block. Cyan is outside the palette (neon-leaning, P5).
- zombieC.png: desaturated blue-grey skin, near-black navy shirt with a white skull; the least saturated of the four, still not in the table.
- All four sheets carry areas of pure white (the UV background and shirt elements). The guide does not say whether P1 covers model textures, so P1 is `not checked` for them.
- Whether the stand-in model uses any of these four is not confirmed (the FBX names no texture; no render). The skin is therefore not confirmed and not shown to be within the palette. Every pack skin has at least some colour outside the table. Result: P5 partial.

## Rule table
Dropped (no rules checked, weight rescaled): Typography (no fonts or text styling), UI shape and layout (no panel, icon or log), Animation and effects (A1 waived; A2 to A4 do not apply).

| Rule | Result | Reason |
|---|---|---|
| P1 (HARD) | not checked | Text carries no colour. The texture sheets contain pure white areas, but the model's assigned skin is unconfirmed and the guide does not define P1 for textures. Needs: the skin assigned to the model, or a render. |
| P2, P3, P4 | not checked | No screen or UI colour use. |
| P5 | partial | The skin is unconfirmed (notes.md line 76) and all four pack skins have colours outside the table (red, salmon, cyan, orange). Not fail, because the grey-blue zombie bodies are desaturated and the model's real skin is unknown. Not waived: section 10 waives only M1, M2, M4, M5, A1. |
| T1 to T4, U1 to U6 | not checked | No fonts, panels, icons or log. |
| M1, M2, M4, M5 | waived (placeholder) | BEG-MDL-001 is an open row (placeholders.csv line 2). |
| M3 | pass | The four skin sheets are flat matte toon colour with grime patches, no glass, polished metal, plastic or concrete. Judged from the textures only; the FBX was not rendered. |
| A1 | waived (placeholder) | BEG-ANM-001 is an open row (placeholders.csv line 3). |
| A2, A3, A4 | not checked | No floating text, effects or flicker. |
| N1 | pass | Specific physical detail. identity.md line 7: "A stooped old hauler in a patched leather apron, one boot laced with wire, holding a dented tin cup in both hands." strings line 21: "A man who lost two fingers there told me, so take it straight." Beggar voice fits section 6: wheedling (line 8 "Bread doesn't pay for itself."), "they say" rumors (lines 20, 27), plainer rumors at higher stages (lines 21, 23). Line 22 ("Somebody was seen waving a {item_name} about ...") keeps that voice. |
| N2 | pass | No slang, meta jokes or real-world references. Line 10 "Your call, friend." is casual, not slang. |
| N3 | pass | Longest dialogue sentence is line 4, "I used to haul ore out of that hole, so I know the look of someone heading in." (18 words); no line is near 30 words. identity.md line 11 sentences are short ("He never came back up."). |
| N4 | pass | No exclamation marks in any text line. |
| N5 | pass | Nine brace blanks in text (`{player_name}`, `{coin_amount}`, `{monster_name}`, `{area_name}`, `{area_vague}`, `{item_name}`, `{good_god}`, `{evil_god}`, `{neutral_god}`), all listed in beggar_profile.json lines 65-75. |
| N6 | pass | Violence is brief and plain: line 21 "lost two fingers"; identity.md line 11 "He never came back up." The "dead man's pack" line is gone. |
| I1 (HARD) | pass | No enemy HP or mana anywhere. |
| I2 (HARD) | pass | No relationship number, bar or meter in player text. Stages appear only in `context` cells (data). |
| I3 (HARD) | pass | Warmth is shown by wording. Line 2: "I'm not talking to you, {player_name}. Walk on." Line 6: "You've earned a nod from me, and I don't hand those out." The god conditions in lines 25-28 sit in the context column, marked "context data only, never shown to the player". Line 25's text is a vague, folk-style guess ("I'd bet {evil_god} curses your name over supper"), not a stage or score. |
| I4 | pass | Lines 22-23 (quoted above) now describe only items seen out in the open and no longer imply concealed loot; lines 20-21 and 24-25 name no hidden feature. Caveat: the guarantee in play depends on the known-set rule, which is unapproved (see Round 2). |
| I5 | not checked | Covers the seer; the Beggar is not the seer. |
| I6 | pass | Gods appear only as NPC folk-talk with blanks. Line 28: "Nobody knows what {neutral_god} makes of anybody, and that worries me more." Line 26 "{good_god} still keeps an eye on this corner" is a figure of speech. No god reasoning or invented power. |
| I7 | not checked | No message-log content. |

Technical checks (separate, no effect on score): manifest.csv, placeholders.csv and notes agree on BEG-MDL-001 and BEG-ANM-001 (FBX only, no GLB; status open; idle clip "unverified: not played"). Talk and begging animations still missing (BEG-ANM-002, BEG-ANM-003 `needed`). assets/beggar/notes.md numbering is untidy (section 11 ends with items "3." to "6." restarting after item 5; items repeat the licence and register notes). Parse checks were claimed EXECUTED by the Narrative Designer (content notes.md line 37); I did not re-run them.

Placeholder allowances:
- BEG-MDL-001 (model, characterMedium.fbx), waived M1, M2, M4, M5. The final model must meet: M1, surfaces that read as worn dwarven stonework world (leather apron, rust-dark or dented metal, tallow, dust); M2, a look that works under warm torch light against cold dark stone with deep shadow; M4, weathered and slightly strange, not cute (a worn, stooped old man, not a rounded toy figure); M5, one shared look with the other assets through a common filter, tint or texture treatment. P1 to P5 and M3 still apply to it now.
- BEG-ANM-001 (idle, idle.fbx), waived A1. The final animation must meet: A1, heavy and deliberate, not floaty or springy. It also needs talk, begging, point, refuse, turn-away, accept-coin and bless clips.

Category scores (weights from section 9; kept total 65: Palette 15, Materials 15, Narrative 25, Information 10; each rescaled by 100/65):
- Palette: P5 partial = 0.5 of 1 rule checked; 15 x 100/65 = 23.08 x 0.5 = 11.54.
- Materials and environment: M3 pass = 1 of 1 (M1, M2, M4, M5 waived); 23.08 x 1.0 = 23.08.
- Narrative tone and voice: N1 to N6 pass = 6 of 6; 25 x 100/65 = 38.46 x 1.0 = 38.46.
- Information rules: I1, I2, I3, I4, I6 pass = 5 of 5 (I5, I7 not checked); 10 x 100/65 = 15.38 x 1.0 = 15.38.

Candidate score: 88 (11.54 + 23.08 + 38.46 + 15.38 = 88.46, rounded down). No HARD rule failed.

What to change:
1. BEG-MDL-001, P5 ("no saturated colors outside the table (no neon, no pastel)"): the Asset Curator must settle which skin the stand-in uses. A render of characterMedium.fbx with its assigned skin settles it, or recolour the chosen PNG to palette colours and render it, or replace the model with a licensed asset in palette colours. Keep both register rows `open` until then, and do not claim a pass without a render.
2. Records, housekeeping (no score effect): World Designer to update beggar_placement.md line 107 (items 22-23 and the god-line conditions were changed in v0.3). Systems Designer to update rumor_rule_proposal.md line 30 (the placement line 103 note was replaced). Asset Curator to correct assets/beggar/notes.md lines 71 and 75 ("not viewed") and to tidy the numbering in sections 10-11.
3. For the user (not a Style Guide decision): approve or change the known-set rumor rule, so that lines 22-23 stay safe in play. The Software Engineer builds it after approval.
4. Final asset (not now): meet the placeholder allowances above when BEG-MDL-001 and BEG-ANM-001 are replaced.

Reference comparison:
- Narrative references (old_module_blurbs.md, earthsea_passages.md): not re-opened this round; the comparison below rests on the round 1 reading carried through the s007 report. The Beggar's short plain sentences still fit both. Line 16 "The dark doesn't forgive." and line 17 "Something down there is always listening." keep the blurbs' ominous-hook manner. The reworded line 23 stays plain and concrete.
- Asset references (eq1_gallery.pdf, mordor sheets, materials_description.md): not compared. The model is not rendered, and the pack's flat cartoon skins do not match the TSR-painting or Mordor looks. Only the section 10 allowance excuses this for M1, M2, M4, M5; the palette still counts.
- No row can be added to section 8: the verdict is not accept, and placeholders are never added.

Candidate verdict: revise
(Section 9 alone would give accept at 88 with no HARD fail. The brief requires no rule below pass, and P5 is still partial, so the verdict is revise. This is not an approval; only the user approves.)

Overall score: 88
Verdict: revise

STATUS: needs-revision
OUTPUTS: work/T001/review/s009/style_report.md
ISSUES:
1. P5: the stand-in model's skin is still unconfirmed and no render exists; all four pack skins have colours outside the palette. Needs a render, a recolour or a replacement (Owner: Asset Curator).
2. I4: the text is fixed, but the item-rumor known-set rule is still a PROPOSAL awaiting the user (Owner: user, then Software Engineer).
3. Stale records: beggar_placement.md line 107; rumor_rule_proposal.md line 30; assets/beggar/notes.md lines 71 and 75 and its numbering (Owners: World Designer, Systems Designer, Asset Curator).
4. The guide is silent on how P1 and P5 apply to model textures. Proposal for the user: add a one-line scope note to section 1 (the agent has not edited the guide).
