Read check:
- work/T001/review_briefs/s006-style-guide.md (25 lines)
- work/inputs/style_guide.md (149 lines; v0.1 draft, no RETIRED rules, so retired_rules.md not read)
- work/inputs/references/information_rules.md (11 lines; rules I1 to I7 scored as section 7)
- work/inputs/references/materials_description.md (35 lines)
- work/T001/beggar/identity.md (61 lines)
- work/T001/beggar/lines.csv (21 lines, 20 data rows)
- work/T001/beggar/narrative_notes.md (49 lines)
- work/T001/beggar/asset_notes.md (47 lines)
- work/T001/beggar/manifest.csv (2 lines)
- work/T001/beggar/make_beggar.py (lines 26-45 and 144-157 only: colours and texture)
- Images viewed: beggar_texture.png, previews/front.png, side.png, back.png, threequarter.png, idle_frames.png
- work/placeholders.csv: does not exist, so no placeholders and no section 10 allowance.
- Not read, as they hold no style content: beggar.glb (binary; judged through the previews), licence.csv, run_make.log, run_preview.log, render_preview.py, work/T001/packets/s005-packet.md, the two s005 briefs.
- Not viewed: the reference PDFs (eq1_gallery.pdf, typography_refs.pdf, ui_refs.pdf) and the two Mordor sheet PNGs. See Reference comparison.

# Style report
Candidate: the Beggar (Hobb Teague), new townsperson content. Type: NPC text and voice, plus one 3D character model with a looping idle animation. Round: 1 (first review; the brief gives no earlier round).
Evidence: STATIC (inspection of files and rendered previews). Nothing was run in this role.

Categories dropped as not applicable: Typography (T1 to T4; no typeface, UI text or font in the candidate) and UI shape and layout (U1 to U6; no UI element). Kept weights: Palette 15, Materials 15, Animation 10, Narrative 25, Information 10, total 75. Each kept weight is rescaled by 100/75.

## Rule table

### Palette (P)
| Rule | Result | Reason |
|---|---|---|
| P1 (HARD) | pass | The material colours in make_beggar.py lines 29-37 run from #2A211B to #B9B1A1. The texture is a multiplier of grey grain (224-254, line 153), so no pure white or black reaches the render. |
| P2 | pass | The palette colours used are Deep umber and Dungeon stone, plus a darkened Bone (linen, #A89C86). That is within six. |
| P3 | not checked | No Torch amber in the candidate, so the rule does not apply. |
| P4 | not checked | No Ember red in the candidate, so the rule does not apply. |
| P5 | pass | All colours are muted earth tones (skin #8C7360, ash #B9B1A1, tin #6E6A62, sack #6F6250). None is neon or pastel. |

### Materials and environment (M)
| Rule | Result | Reason |
|---|---|---|
| M1 | partial | The colours are worn cloth, ash timber, tin and sack, which suits the guide. But the surfaces are flat colour with only grey grain (asset_notes.md 5: "The texture is grey grain only"). The model has no patches, folds or visible wear. |
| M2 | not checked | The previews use a neutral flat-shaded viewer, so torch light against stone cannot be judged. This needs an Unreal lit-scene screenshot. |
| M3 | pass | metallicFactor is 0.0 and roughnessFactor is 0.95 (make_beggar.py line 266). The tin cup is dull grey. Nothing in the previews is polished, glassy or plastic. |
| M4 | partial | The figure is muted and drab, not cute. But front.png and threequarter.png show a smooth ellipsoid-and-cylinder mannequin. There is no stoop, scar, face or weathering, so it is neither "weathered" nor "slightly strange". asset_notes.md 5 says the same: "reads as a simple mannequin". |
| M5 | not checked | There is no second asset to compare against, so one look across packs cannot be judged. Needed: a screenshot with another model or a town set. |

### Animation (A)
| Rule | Result | Reason |
|---|---|---|
| A1 | pass | The 2.0 s idle is a slow sway, counter-nod and cup shake. The maximum displacement is 0.017 m (asset_notes.md 4). idle_frames.png shows small, slow change and nothing springy. |
| A2 | not checked | There is no floating text in the candidate. |
| A3 | not checked | There are no effects in the candidate. |
| A4 | not checked | There is no torch in the candidate. |

### Narrative tone and voice (N), lines.csv
| Rule | Result | Reason |
|---|---|---|
| N1 | pass | The lines are terse and concrete. Line 10: "Morning. The gate's busy with boots going in." Line 9: "Off with you. Watch the stairs, they're wet." Line 18: "My friend. Come out of the wind." Voice table (Beggar): wheedling and folksy, with "they say" rumors, shown at lines 7, 11, 12, 16 ("Spare {amount} for an old leg? Only if you can spare it."). Hostile is curt, allied is plainer, as the table asks. Minor: line 19, "Only if you can spare {amount}", is more gentle than wheedling. |
| N2 | pass | No slang, meta jokes or real-world references anywhere in the 20 lines. |
| N3 | pass | The longest line is 17 words (narrative_notes.md), under 30. No sentence reaches 20 words. |
| N4 | pass | The only "!" is line 3: "Coin for the cup? Put {amount} in it and keep your hands where I can see them!". That is a threat in the hostile stage. All other lines end in "." or "?". |
| N5 | pass | The blanks are {amount}, {rumor} and {god}, in the required single-brace lowercase form. |
| N6 | pass | The lines show no violence. identity.md line 18 states the leg injury in one brief sentence: "crushed his left leg below the knee". |

### Information rules (I), information_rules.md
| Rule | Result | Reason |
|---|---|---|
| I1 (HARD) | pass | No enemy HP or mana appears in any line or asset. |
| I2 (HARD) | pass | No relationship numbers, bars or meters. Stage differences show only through tone. |
| I3 (HARD) | pass | No line names a score or stage. Line 16: "They say {god} has been asking after you. Good or bad, I couldn't tell you." No stage is stated and no mechanic is revealed. The word "stage" appears only in the context column, not in the text. |
| I4 | pass | No line or art hints at a trap, secret door or hidden loot. |
| I5 | not checked | The Beggar is not the seer; no coordinates or exact standings appear. |
| I6 | pass | Line 16 shows a god's attention only through NPC dialogue. It gives no reasoning and invents no power. |
| I7 | not checked | There is no message-log content in the candidate. |

Placeholder allowances: none. work/placeholders.csv does not exist, and asset_notes.md 6 says there is no register row. The model is scored against all rules.

## Category scores
(Raw weight x points / rules checked, then rescaled by 100/75.)
- Palette: P1, P2 and P5 pass, so 3/3. Raw 15, rescaled 20.00.
- Materials and environment: M1 0.5, M3 1, M4 0.5, so 2/3 (M2 and M5 not checked). Raw 10.00, rescaled 13.33.
- Animation and effects: A1 passes, so 1/1. Raw 10, rescaled 13.33.
- Narrative tone and voice: N1 to N6 all pass, so 6/6. Raw 25, rescaled 33.33.
- Information rules: I1, I2, I3, I4 and I6 pass, so 5/5. Raw 10, rescaled 13.33.
- Dropped: Typography and UI shape and layout.

Overall score: 93.3 (20.00 + 13.33 + 13.33 + 33.33 + 13.33). No HARD rule fails.

Technical checks (not style, not scored): the GLB is 1446 vertices and 2000 triangles, per asset_notes.md. It was not checked with a glTF validator and not imported into Unreal (both NOT RUN per asset_notes.md 5). I did not open the GLB; I judged it only through the previews. The Asset Curator's preview renderer draws no texture, so the grain was not seen on the model.

## What to change
No change is required for acceptance. The optional fixes below would raise the score and clear the Materials findings:
1. Model body (M4, M1): add weathering and one odd detail, as identity.md already lists: a stoop in the pose, patched coat panels, the burn scar on the right hand, and a face with grey stubble. The model currently shows none of these. M4 requires "weathered and slightly strange", not a smooth mannequin.
2. Texture (M1): replace the single grey grain with wear or tint variation (worn cloth, dust). M1 requires surfaces that read as worn.
3. Check M2 and M5: take an Unreal screenshot with torch light and one other asset in frame, so the two not-checked rules can be scored.
4. Voice (N1, optional): line 19 ("Only if you can spare {amount}. Keep the rest for the road.") could keep a little wheedling, as in the Beggar voice row of section 6.

## Reference comparison
Compared with the written approved references only.
- materials_description.md (tag 4): it asks for a simple, readable structure with "Reserve shine, glow and sparkle for treasure, magic and creatures." The Beggar has no shine, so it matches. It also describes "Edges are crisp and strongly lit"; the preview renders show crisp flat shading, but not the painted, rounded, slightly exaggerated surfaces.
- old_module_blurbs.md, earthsea_passages.md, gdd_identity_passages.md (tags 0 and 6) were not read. The lines were judged against rules N1 to N6 and the identity paragraph only.
- Not viewed, so not compared: eq1_gallery.pdf, typography_refs.pdf, ui_refs.pdf, and the two Mordor sheet PNGs. The visual look-match to the EQ1 paintings and the Mordor sprites is therefore not judged. This was a cost-rule choice, not a finding.

Candidate verdict: accept
Candidate score: 93

Overall score: 93
Verdict: accept
