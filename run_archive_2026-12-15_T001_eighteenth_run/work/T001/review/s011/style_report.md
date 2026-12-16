Version 1 | Task T001 (brief s011-style-guide, round 4) | Role: development-style-guide | Status: done (verdict accept, limited coverage; see caveats) | Evidence: STATIC (inspection only; nothing run by me)

Read check:
- work/T001/review_briefs/s011-style-guide.md (36 lines)
- work/inputs/style_guide.md (149 lines; v0.1 draft, no RETIRED rules, so retired_rules.md not opened)
- work/inputs/references/information_rules.md (11 lines; I1 to I7 scored as section 7)
- work/placeholders.csv (3 lines; BEG-MDL-001 and BEG-ANM-001 `open`)
- work/T001/review/s009/style_report.md (97), work/T001/review/s009/assessment.md (40)
- work/T001/content/beggar/beggar_strings.csv (28 lines), identity.md (50), notes.md (64), rumor_rule_proposal.md (33)
- work/T001/assets/beggar/manifest.csv (5), license.csv (11), notes.md (86)
- work/T001/world/beggar_placement.md: Grep only (lines 6, 12, 20, 105-113 seen); not read in full.
- Folder listing of work/T001/assets/beggar/: no PNG skin recolour, no render. Pack skins (4 PNGs) exist but were already viewed in round 3 and not re-opened. No .fbx opened.
- Role briefs s010-*: not opened (their outputs were read directly). Approved references (section 8): not opened; see Reference comparison.

# Style report
Candidate: Beggar "Hob Tallow" (npc_beggar): dialogue, identity/backstory, placeholder model and idle animation, rumor-rule proposal. Type: narrative text plus 3D placeholder assets plus records. Round: 4.

## Round 3 findings
| Finding | State | Evidence |
|---|---|---|
| P5 (skin, palette, render) | **fixed for the file as shipped; render still NOT RUN (honestly marked)** | assets/beggar/notes.md line 68: "Evidence: EXECUTED for the parse ... render NOT RUN - no viewer." Line 71: "No texture or video node ... So none of the four pack PNGs is referenced by the file as shipped." Line 74: "Effective flat colour as shipped: 0.8 x 1.0 = neutral grey, about #CCCCCC (saturation 0, measured)." Line 76 caveat: "a pack PNG ... must not be assigned to this model. If one is, P5 fails again." manifest.csv line 2 and license.csv row 6 carry the same wording. I cannot read the FBX, so I did not re-measure; I rely on the Curator's labelled EXECUTED parse. No recolour, no render, no replacement. A flat grey is not saturated, so P5 passes on that measurement. |
| I4 (rumor safety) | **partly fixed (unchanged since round 3)** | beggar_strings.csv line 22: "Somebody was seen waving a {item_name} about out past {area_vague}. Don't ask me who." Line 23: "A {item_name} was seen lying in {area_name}, and plenty of folk have walked past it. Go careful when you look." Both context cells: "{item_name} is filled only from items the player has seen (rumor_rule_proposal.md, PROPOSAL)". The text names only items already in the open. In play this is guaranteed only if the known-set rule (rumor_rule_proposal.md line 6, "may be filled only from the world's known set") is approved and built; it is still "PROPOSAL, not approved" (line 1). I score the text. |
| Stale notes: assets/beggar/notes.md lines 71 and 75 ("not viewed") | **fixed** | The file was rewritten; no "not viewed" claim about zombieA.png or zombieC.png remains (section 11 item 2 lists only the two skins viewed in round 2, and says nothing false). |
| Numbering, sections 10-11 | **fixed** | Sections run 1 to 12 in order; section 11 items 1 to 5, section 12 items 1 to 7, no restart. |
| beggar_placement.md line 107; rumor_rule_proposal.md line 30; content notes.md line 50 | **fixed** | placement lines 106-107 now recorded as done (line 113: "Lines 106 and 107 (section 12) were stale ... They now record those as done"); rumor_rule_proposal.md line 30 no longer cites "line 103"; notes.md line 50 says "line 103 is now a section heading". |
| New small stale item | **open, housekeeping only** | beggar_placement.md line 108 still says the crew "mine mouth" removal is "In progress, not a done fact" and that strings line 7 ("before the crew makes you pay on the way in") is "not confirmed"; identity.md lines 11 and 31 and strings line 3 no longer place the crew at the mine mouth, so that note is now out of date (owner: World Designer). No score effect. |

## Skin and render answers
- Is the stand-in's skin confirmed and within the palette? Confirmed by the Curator's parse (flat grey #CCCCCC, no texture), and within P5 because it has no saturation. Not confirmed by any image.
- Does a render exist? No. notes.md line 68 and manifest line 2 mark it NOT RUN honestly. In an engine, the model would look untextured grey (notes.md line 77), which a render would still need to confirm.
- Do the hidden-loot lines name only items the player has seen? By authored intent, yes (lines 22-23 and their context cells). By guarantee, only once the PROPOSAL rule is approved and built.

## Rule table
Dropped (no rules checked, weight rescaled): Typography (no fonts or text styling), UI shape and layout (no panel, icon or log), Materials and environment (M3 not checked, see below; M1, M2, M4, M5 waived), Animation and effects (A1 waived; A2 to A4 do not apply).

| Rule | Result | Reason |
|---|---|---|
| P1 (HARD) | not checked | Text carries no colour; the model's colour is #CCCCCC, not pure white, but the guide does not define P1 for model materials, and there is no render. Needs: the guide's scope note, and a render. |
| P2, P3, P4 | not checked | No screen or UI colour use. |
| P5 | pass | notes.md line 74: "neutral grey, about #CCCCCC (saturation 0, measured)"; no neon or pastel. Caveat: not seen in a render (line 68 "render NOT RUN"), and it fails again if a pack skin is assigned (line 76). Section 10 does not waive P5. |
| T1 to T4, U1 to U6 | not checked | No fonts, panels, icons or log. |
| M1, M2, M4, M5 | waived (placeholder) | BEG-MDL-001 is an open row (placeholders.csv line 2). |
| M3 | not checked | The skin PNGs, which supported a pass in round 3, are no longer the model's colour. The FBX carries a flat grey diffuse of 0.8, but no gloss or specular data and no render, so I cannot tell if it reads as plastic. Needs a render. |
| A1 | waived (placeholder) | BEG-ANM-001 is an open row (placeholders.csv line 3). |
| A2, A3, A4 | not checked | No floating text, effects or flicker. |
| N1 | pass | Specific physical detail. identity.md line 7: "A stooped old hauler in a patched leather apron, one boot laced with wire, holding a dented tin cup in both hands." Strings line 21: "A man who lost two fingers there told me, so take it straight." Beggar voice fits section 6: wheedling (line 8 "Bread doesn't pay for itself."), "they say" rumors (lines 20, 27), plainer rumors at higher stages (lines 21, 23). |
| N2 | pass | No slang, meta jokes or real-world references. Line 10 "Your call, friend." is casual, not slang. |
| N3 | pass | Longest sentence is line 4: "I used to haul ore out of that hole, so I know the look of someone heading in." (18 words). Longest line is line 25 ("I'd bet {evil_god} curses your name over supper, {player_name}. As for {good_god}, don't count on a word in your favor.", about 23 words), under 30. Backstory sentences are short (identity.md line 11: "He never came back up."). |
| N4 | pass | No exclamation mark in any text line (strings lines 2-28; identity.md). |
| N5 | pass | Blanks keep the `{item}` form: `{player_name}`, `{coin_amount}`, `{monster_name}`, `{area_name}`, `{area_vague}`, `{item_name}`, `{good_god}`, `{evil_god}`, `{neutral_god}`. |
| N6 | pass | Violence brief and plain: line 21 "lost two fingers"; identity.md line 11 "He never came back up." |
| I1 (HARD) | pass | No enemy HP or mana anywhere. |
| I2 (HARD) | pass | No relationship number, bar or meter in player text. Stages appear only in `context` cells (data). |
| I3 (HARD) | pass | Warmth is shown by wording. Line 2: "I'm not talking to you, {player_name}. Walk on." Line 6: "You've earned a nod from me, and I don't hand those out." Conditions on lines 24-28 sit in the context column ("context data only, never shown to the player"). Line 25 ("don't count on a word in your favor") is a vague folk guess, not a stage or score. |
| I4 | pass | Lines 22-23 (quoted above) describe only items already out in the open; lines 20-21 name no hidden feature. Caveat: guaranteed in play only when the unapproved known-set rule is built. |
| I5 | not checked | Covers the seer; the Beggar is not the seer. |
| I6 | pass | Gods appear only as NPC folk-talk with blanks. Line 28: "Nobody knows what {neutral_god} makes of anybody, and that worries me more." Line 24: "Folk say a god has been looking your way. Or maybe it was {evil_god}. Gods are hard to read." shows no god reasoning or invented power. |
| I7 | not checked | No message-log content. |

Technical checks (separate, no effect on score): manifest.csv, placeholders.csv and notes agree on BEG-MDL-001 and BEG-ANM-001 (FBX only, no GLB; status `open` or `placeholder`; idle clip "unverified: not played"). Register row BEG-MDL-001 `why_placeholder` still describes a "cartoon style" and does not record the measured grey (Producer's register; no style effect). Talk and begging animations still missing (BEG-ANM-002, BEG-ANM-003 `needed`). Parse checks (content notes.md section 8) are the Narrative Designer's EXECUTED claims; I did not re-run them.

Placeholder allowances:
- BEG-MDL-001 (model, characterMedium.fbx), waived M1, M2, M4, M5. The final model must meet: M1, surfaces that read as worn dwarven stonework world (leather apron, rust-dark or dented metal, tallow, dust); M2, a look that works under warm torch light against cold dark stone with deep shadow; M4, weathered and slightly strange, not cute (a worn, stooped old man, not a rounded toy figure); M5, one shared look with the other assets through a common filter, tint or texture treatment. P1 to P5 and M3 still apply to it now.
- BEG-ANM-001 (idle, idle.fbx), waived A1. The final animation must meet: A1, heavy and deliberate, not floaty or springy. It also needs talk, begging, point, refuse, turn-away, accept-coin and bless clips.

Category scores (kept weights: Palette 15, Narrative 25, Information 10 = 50; each rescaled by 100/50 = 2):
- Palette: P5 pass = 1 of 1 checked; 15 x 2 = 30 x 1.0 = 30.
- Narrative tone and voice: N1 to N6 pass = 6 of 6; 25 x 2 = 50 x 1.0 = 50.
- Information rules: I1, I2, I3, I4, I6 pass = 5 of 5 (I5, I7 not checked); 10 x 2 = 20 x 1.0 = 20.

Candidate score: 100 (30 + 50 + 20). No HARD rule failed. The score is high because only three of seven categories could be judged; M3, P1 and the model's look need a render before they count.

What to change:
1. Housekeeping (no score effect): World Designer to update beggar_placement.md line 108, because the crew "mine mouth" wording is already gone from identity.md and strings line 3.
2. Next review of the model, not now: Asset Curator or Software Engineer to render characterMedium.fbx (or import it in Unreal) so P5, P1 and M3 can be judged from an image. Do not assign any pack PNG skin to the model (P5, "no saturated colors outside the table").
3. For the user (not a Style Guide decision): approve or change the known-set rumor rule so that strings lines 22-23 are safe in play (I4). Also decide whether P1 and P5 cover model textures (the guide is silent).
4. Final assets (not now): meet the placeholder allowances above when BEG-MDL-001 and BEG-ANM-001 are replaced.

Reference comparison:
- Approved references (section 8) were not re-opened this round. The Beggar's short, plain sentences still match the narrative seeds (old_module_blurbs.md, earthsea_passages.md) as compared in rounds 1 to 3: line 16 "The dark doesn't forgive." and line 17 "Something down there is always listening." keep the blurbs' ominous-hook manner.
- Asset references (eq1_gallery.pdf, mordor sheets): not compared. The model is not rendered, and a flat grey stand-in cannot be compared with them. Only the section 10 allowance excuses M1, M2, M4, M5.
- No row can be added to section 8: placeholders are never added, and only the user's reply opens that path.

Candidate verdict: accept
(Section 9: score 100 and no HARD fail. The brief's rule, no rule below pass, is also met: every checked rule is a pass. This only sends it to the user's approval queue; I approve nothing. Both placeholders remain open and must be listed to the user.)

Overall score: 100
Verdict: accept

STATUS: done
OUTPUTS: work/T001/review/s011/style_report.md
ISSUES:
1. P5 passes only on the Curator's parse of the FBX (flat grey #CCCCCC). No render exists (NOT RUN). I could not re-measure. M3 and P1 stay `not checked` until a render exists (Owner: Asset Curator or Software Engineer).
2. I4: the text is safe, but the known-set rumor rule is still a PROPOSAL awaiting the user (Owner: user, then Software Engineer).
3. The guide is silent on how P1, P5 and M3 apply to model textures and materials. Proposal for the user: add a one-line scope note to the guide (I did not edit it).
4. beggar_placement.md line 108 is stale (Owner: World Designer).
5. BEG-MDL-001 and BEG-ANM-001 stay `open`; the user's packet must list them.
