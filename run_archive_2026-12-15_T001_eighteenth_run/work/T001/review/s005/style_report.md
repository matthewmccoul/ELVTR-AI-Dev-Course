Version 1 | Task T001 (brief s005-style-guide) | Role: development-style-guide | Status: needs-revision (verdict revise) | Evidence: STATIC (inspection only; nothing run)

Read check:
- work/T001/review_briefs/s005-style-guide.md (28 lines)
- work/inputs/style_guide.md (149 lines; v0.1 draft, no RETIRED rules, so retired_rules.md not needed)
- work/inputs/references/information_rules.md (11 lines; rules I1 to I7 scored as section 7)
- work/placeholders.csv (3 lines; BEG-MDL-001 and BEG-ANM-001 are `open`)
- work/T001/content/beggar/identity.md (50), beggar_profile.json (82), beggar_strings.csv (28), beggar_style_row_proposal.md (13), notes.md (36)
- work/T001/assets/beggar/manifest.csv (5), license.csv (11), notes.md (55)
- work/T001/world/beggar_placement.md (90), beggar_placement.json (109)
- work/T001/assets/beggar/files/kenney_animated_characters_1/Preview.png (image viewed; the pack's own 2D preview, not a render of the FBX)
- References: work/inputs/references/old_module_blurbs.md (124), earthsea_passages.md (25)
- NOT opened (binary, per brief): characterMedium.fbx, idle.fbx. NOT viewed: the PDF and PNG references (eq1_gallery.pdf, typography_refs.pdf, ui_refs.pdf, mordor sheets). The model cannot be compared with them because it has not been rendered.

# Style report
Candidate: Beggar "Hob Tallow" (npc_beggar): dialogue, identity/backstory, placeholder model and idle animation, placement spec. Type: narrative text plus 3D asset placeholder plus records. Round: 1.

## Rule table
Dropped (no rules checked, weight rescaled): Typography (no text styling or fonts in the candidate), UI shape and layout (no panel or UI element), Animation and effects (A1 is waived; A2 to A4 do not apply because no effects or floating text exist).

| Rule | Result | Reason |
|---|---|---|
| P1 (HARD) | not checked | Text carries no colour. The FBX texture was not viewed, and the manifest says the skin it uses is unverified (manifest.csv line 6). |
| P2, P3, P4 | not checked | No screen or UI colour use in the candidate. |
| P5 | partial | The pack preview (Preview.png) shows a saturated red skin, cyan-blue shoes and near-white shirts, which are outside the palette table. Which skin PNG the FBX uses is unverified, so this is partial and not fail. |
| T1 to T4 | not checked | No fonts or UI text styling in the candidate. |
| U1 to U6 | not checked | No panels, icons or log in the candidate. |
| M1, M2, M4, M5 | waived (placeholder) | BEG-MDL-001 is an open register row (placeholders.csv line 2). |
| M3 | pass | The preview shows matte toon shading, with no glass, polished metal or concrete. The look is toy-like, but it is not a banned material. Judged from the 2D preview only. |
| A1 | waived (placeholder) | BEG-ANM-001 is an open register row (placeholders.csv line 3). |
| A2, A3, A4 | not checked | No floating text, effects or torch flicker in the candidate. |
| N1 | pass | Concrete detail throughout. identity.md line 7: "A stooped old hauler in a patched leather apron, one boot laced with wire, holding a dented tin cup in both hands." Dialogue is terse and a little wry, e.g. strings.csv line 21: "A man who lost two fingers there told me, so take it straight." The voice also matches the section 6 Beggar row: wheedling (line 8, "Bread doesn't pay for itself."), "they say" rumors (lines 20, 27), and plainer rumors for higher favor (lines 21, 23, 25). |
| N2 | pass | No slang, meta jokes or real-world references found. Minor: strings.csv line 10, "Your call, friend.", leans casual-modern. It is not slang, so it is not scored down. |
| N3 | partial | All 27 dialogue lines are under about 30 words, with sentences under about 20 (the longest, line 25, is about 20 words in two sentences). The backstory in identity.md line 11 runs over: "When the shaft broke through into the old workings below, the men who owned the claims kept the ore and left the haulers with the debts." (about 26 words). Also "Hob hauled rock on the town's shaft crew for most of his working life, carrying ore up from the faces with a tally board and a sore back." (about 28 words). Also "His younger brother Dell went down with a lamp to look for a way round the fall and did not come back up." (about 24 words). |
| N4 | pass | No exclamation marks in any line. |
| N5 | pass | Blanks are brace-wrapped names, e.g. `{player_name}`, `{coin_amount}`, `{item_name}`, `{monster_name}`, `{area_name}`, `{good_god}`. All are listed in beggar_profile.json lines 65-75. The form matches the guide's `{item}`-style pattern. |
| N6 | pass | Violence is brief and plain. Line 21: "lost two fingers". Line 23: "a dead man's pack". Identity line 11: the brother "did not come back up". |
| I1 (HARD) | pass | No enemy HP or mana shown anywhere. |
| I2 (HARD) | pass | No relationship number, bar or meter in any text or placement field. The favor stages appear only as a `context` metadata column in strings.csv and in the placement JSON. That is data, not player-facing text. |
| I3 (HARD) | pass | Warmth is shown by wording, not by naming a stage or score. Line 6 (allied): "You've earned a nod from me, and I don't hand those out." Line 2 (hostile): "I'm not talking to you, {player_name}. Walk on." No line names a stage or mechanic. |
| I4 | partial | Item rumors may point at loot the player has not found. Line 22: "Somebody's got a {item_name} stashed out past {area_vague}." Line 23: "A {item_name} went down into {area_name} with a dead man's pack." They stay at area level, and notes.md item 4 raises the risk and leaves it to the Systems Designer. The text is only safe if the game feeds it items and areas the player may already know. |
| I5 | not checked | This rule covers the seer's information. The Beggar is not the seer. |
| I6 | pass | God talk is NPC folk-talk with blanks only. Line 28: "{neutral_god} keeps its own counsel. Nobody knows what it makes of anybody, and that worries me more." This shows no god's reasoning. Line 27 follows the GDD example. Note: identity.md line 28 and profile line 38 list "gods who speak too loudly in the street" as a dislike. If taken literally it implies a god power that has not been authored. It reads as a figure of speech, so this is not scored down. |
| I7 | not checked | No message-log content in the candidate. |

Technical checks (separate, no effect on score): manifest.csv, license.csv and placeholders.csv agree on the two placeholder asset IDs and paths. The licence is CC0 and recorded. The format is FBX only, with no GLB (license.csv line 2). Talk and begging animations are missing (BEG-ANM-002 and BEG-ANM-003, status `needed`). beggar_placement.json animation states point and refuse have no asset IDs.

Placeholder allowances:
- BEG-MDL-001 (model, characterMedium.fbx), waived M1, M2, M4, M5. The final model must meet: M1, worn dwarven-world surfaces (leather apron, rust-dark or dented metal, tallow, dust); M2, a look that works under warm torch light against cold dark stone with deep shadow; M4, weathered and slightly strange, not cute (a worn, stooped old man, not a rounded toy figure); M5, one shared look with the other town and dungeon assets through a common filter or tint. P1 to P5 and M3 still apply to it.
- BEG-ANM-001 (idle, idle.fbx), waived A1. The final animation must meet: A1, heavy and deliberate, not floaty or springy (a slow breathing sway, the cup held in both hands). It also needs matching talk, begging, point, refuse, turn-away, accept-coin and bless clips.

Category scores (weights from section 9; kept total 65: Palette 15, Materials 15, Narrative 25, Information 10; each rescaled by 100/65):
- Palette: P5 partial = 0.5 of 1 rule; 15 x 100/65 = 23.08 x 0.5 = 11.54.
- Materials and environment: M3 pass = 1 of 1 rule (M1, M2, M4, M5 waived); 23.08 x 1.0 = 23.08.
- Narrative tone and voice: N1, N2, N4, N5, N6 pass and N3 partial = 5.5 of 6; 25 x 100/65 = 38.46 x 0.9167 = 35.26.
- Information rules: I1, I2, I3, I6 pass and I4 partial = 4.5 of 5 (I5, I7 not checked); 10 x 100/65 = 15.38 x 0.9 = 13.85.

Candidate score: 84 (11.54 + 23.08 + 35.26 + 13.85 = 83.73, rounded). No HARD rule failed.

What to change:
1. identity.md line 11 (backstory), N3: split the three long sentences into sentences under about 20 words. For example: "When the shaft broke through into the old workings, the claim owners kept the ore. They left the haulers with the debts."
2. beggar_strings.csv lines 22-23 (`beggar_rumor_item_vague`, `beggar_rumor_item_plain`) and notes.md item 4, I4: the item-rumor blanks may only be filled from items and areas the player may already know, never hidden loot or hidden features. That needs a Systems Designer or Producer decision recorded, so the text can be marked safe. No wording change is needed in the lines themselves.
3. Optional: identity.md line 28 and beggar_profile.json line 38, "gods who speak too loudly in the street": reword to show it is a figure of speech (for example, "preachers who shout about the gods in the street"). That keeps I6 clean (no invented god power).
4. Model BEG-MDL-001, P5: before the model is accepted as final, confirm which skin texture the FBX uses. No saturated colours outside the palette table are allowed (no red skin, no cyan-blue shoes). This is judged now because P rules are not waived for a placeholder. When the placeholder is replaced, the final asset must meet the allowances listed above.

Reference comparison:
- old_module_blurbs.md (narrative, tag 6): the Beggar's lines share its terse, named-dread and direct-address manner. Line 17, "Something down there is always listening.", and line 16, "The dark there doesn't forgive.", match its short ominous hooks. The Beggar's folksy wry register is milder than the blurbs and fits his table row.
- earthsea_passages.md (narrative, tag 6): the plain, declarative prose matches the Beggar's short sentences. The Earthsea habit of defining things by their cost is echoed in line 11, "the broth buys me another day." The backstory sentences run longer than Earthsea's plain style, which supports the N3 partial.
- Asset references (eq1_gallery.pdf, mordor sheets, materials_description.md): not compared. The FBX was not rendered, and the pack's 2D preview is a cartoon style that does not match the TSR-painting or Mordor-sprite looks. Only the placeholder allowance excuses this for now.

Candidate verdict: revise
(The guide's section 9 rule alone, a score of 80 or more with no HARD fail, would allow accept. The brief's acceptance criterion needs all new text and records to meet the guide, and N3, I4 and P5 are partial, so the verdict is revise. This is not an approval; only the user approves.)

Overall score: 84
Verdict: revise

STATUS: needs-revision
OUTPUTS: work/T001/review/s005/style_report.md
ISSUES:
1. I4 on the item rumors is an open Systems Designer or Producer decision; the style agent cannot settle it. Owner: Producer.
2. P5: the skin texture used by characterMedium.fbx is unverified. A 3D render of the FBX would settle it; the style agent has no viewer. Owner: Asset Curator.
3. The guide is silent on how P rules apply to a model's textures (P1 to P5 speak of UI and text). Proposal for the user: add a one-line scope note to section 1. The agent has not edited the guide.
4. beggar_style_row_proposal.md proposes a section 8 row. Under section 8, the user adds seed rows and the Producer adds `accepted` rows only at box K, only when the style review scored 90 or more with verdict accept. This candidate scored 84 with verdict revise, so no row can be added now. Owner: user.
