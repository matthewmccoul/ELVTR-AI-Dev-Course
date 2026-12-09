Version 1 · Task T001-s004-style-guide · Role: development-style-guide · Status: done · Evidence: STATIC (inspection of the preview image and text files; nothing executed) · Inputs read: see Read check.

Read check:
- work/T001/review_briefs/s004-style-guide.md (22 lines)
- work/inputs/style_guide.md (149 lines; v0.1 draft, no RETIRED rules, so retired_rules.md not needed)
- work/inputs/references/information_rules.md (11 lines; rules I1 to I7, scored as section 7)
- work/inputs/references/materials_description.md (35 lines); work/inputs/references/mordor_monsters_sheet.png (image viewed)
- work/placeholders.csv (2 lines)
- work/T001/assets/townsperson_candidate.md (27 lines); license.csv (4 lines); manifest.csv (2 lines)
- work/T001/assets/downloads/townsperson_candidate/preview_sci-fi-soldier-3d-model.webp (image viewed)
- work/T001/step_results/s003-C1.json (16 lines)
- work/T001/assets/downloads/townsperson_candidate/sci-fi-soldier-rigged.glb: NOT opened (binary, per brief)
- work/T001/briefs/s003-development-asset-curator.md: NOT read (the read was refused by the permission settings). It is not needed for style, which is judged from the model and preview.
- Not read, by the cost rule: eq1_gallery.pdf, typography_refs.pdf, ui_refs.pdf, mordor_dungeon_rooms_sheet.png, split_palette.md and the other references. No palette hex or UI comparison was made against them.
- GDD: loaded as project context.

# Style report
Candidate: TOWNSPERSON-CAND-01, "Sci-Fi Soldier" rigged GLB (Grab3D, CC0) with its preview. Type: asset (3D character model). Round: 1.
Appearance judged only from the single preview image: a figure in glossy white armour plates over a black undersuit, bright cyan/teal accent lines, a rounded helmet with a large cyan visor, black gloves and white boots. The GLB itself, its textures and its animations were not viewed.

## Rule table
| Rule | Result | Reason |
|---|---|---|
| P1 (HARD) | not checked | It covers UI and text only. The armour looks near-white in the preview, but exact pixel values and the in-engine materials are not available. |
| P2 | not checked | A screen-level rule; there is no screen. |
| P3 | pass | The model uses no Torch amber. |
| P4 | pass | The model uses no Ember red. |
| P5 | fail | The saturated cyan/teal visor and accent lines are outside the palette table. Arcane teal #4F8A78 is muted and reserved for magic, so the bright cyan does not match it. |
| T1 to T4 | not checked | No text or typeface. Category dropped. |
| U1 to U6 | not checked | No UI element. Category dropped. |
| M1 | waived (placeholder) | See Placeholder allowances. |
| M2 | waived (placeholder) | See Placeholder allowances. |
| M3 | fail | Clean, polished white plastic-like and metal armour panels read as sci-fi panels. M3 bans "clean polished metal, glass, plastic ... or sci-fi panels", and the cyan visor reads as glass. This rule is not waived. |
| M4 | waived (placeholder) | See Placeholder allowances. |
| M5 | waived (placeholder) | See Placeholder allowances. |
| A1 | waived (placeholder) | See Placeholder allowances. Walk and run clips are only stated on the page and were not viewed. |
| A2 to A4 | not checked | No floating text or effects supplied. Category dropped. |
| N1 to N6 | not checked | No in-game text. The candidate notes are process documents, not game text. Category dropped. |
| I1 (HARD) | pass | The model shows no enemy HP or mana. |
| I2 (HARD) | pass | No relationship number, bar or meter is shown. |
| I3 (HARD) | pass | No line states a score or reveals a mechanic. |
| I4 | pass | Nothing in the image gives away a hidden feature. |
| I5 | not checked | No seer content. |
| I6 | not checked | No god content. |
| I7 | not checked | No message log. |

Technical checks (reported separately, not scored): glTF 2.0 binary, 12,766,580 bytes, with SHA-256 recorded in the notes. The file was not opened or validated, and the Unreal import was not run (per townsperson_candidate.md). The licence is CC0 per the page; the full CC0 text and the author name are not recorded (license.csv open questions). A file name such as "sci-fi-soldier-rigged.glb" and the asset_id follow the register consistently.

Placeholder allowances: the file matches register row TOWNSPERSON-CAND-01 (status open). Waived rules and what the final asset must meet:
- M1: surfaces read as worn dwarven stonework: cut stone, rust-dark metal, timber, tallow, moss, bone, dust. For a townsperson this means worn cloth, leather, rough metal and dust, not clean armour plates.
- M2: lighting and materials sit under warm torch light against cold, dark stone with deep shadow. Materials must not be baked with bright studio highlights.
- M4: weathered and slightly strange, not cute or sleek.
- M5: it shares one look with the other packs through a common filter, tint or texture treatment, and must not visibly clash.
- A1: movement and attacks look heavy and deliberate, not floaty or springy.
- M3, P3 to P5 and the I rules stay judged. The final asset must have no polished plastic, glass or sci-fi panels, and no saturated colors outside the palette table.
- The register's own needed_for_final says: rigged humanoid townsperson; CC0 or CC-BY; GLB or FBX.

## Category scores
Dropped, because they do not apply to a 3D model: Typography (10), UI shape and layout (15), Animation and effects (10; A1 is waived and A2 to A4 do not apply), Narrative tone and voice (25). Kept weights: Palette 15 + Materials 15 + Information 10 = 40, so each is rescaled by 100/40 = 2.5.
- Palette: P3 pass, P4 pass, P5 fail = 2/3 = 0.667. Weight 15 × 2.5 = 37.5. Score 37.5 × 0.667 = 25.0. The cyan accents break P5.
- Materials and environment: only M3 is checked, and it fails = 0/1. Weight 37.5. Score 0.
- Information rules: I1 to I4 pass = 4/4. Weight 10 × 2.5 = 25. Score 25.0. Nothing hidden is shown.
- Typography, UI, Animation, Narrative: dropped (no rules checked).

Candidate score: 50
Candidate verdict: revise

Verdict basis (section 9): no HARD rule fails and the score is under 80, so `revise`, not `reject`. The anti-reference "neon or sci-fi look" in section 0 is a plain miss here. The model is only tolerable as a stand-in while the row is open. P1 is not checked, so it is open whether a HARD fail would apply once the material is seen in engine.

## What to change
1. Whole model (M3, P5): do not accept this model as the final townsperson. A replacement must not have polished plastic, glass or sci-fi panels, and must not use saturated colors outside the palette table, such as bright cyan.
2. Replacement materials (M1, M4): the final model should read as worn dwarven-mine town stock: worn cloth and leather, rust-dark metal, timber, dust, "weathered and slightly strange", not cute.
3. Replacement tint (M2, M5): it must be tinted or textured so it sits with the other packs in warm torch light against cold dark stone.
4. Replacement animation (A1): heavy, deliberate movement (the walk clip should not look floaty or springy).
5. Replacement colors (P1): no pure white (#FFFFFF) or pure black (#000000) in any UI or text that shows with it, such as a portrait. Confirm material values in engine.
6. Register: keep TOWNSPERSON-CAND-01 open until a replacement is chosen. A user decision in their own words is required to mark it `kept`; I record no approval.
7. Check the final asset's file: record the author and the full CC0 text (license.csv open questions) and open the GLB in a viewer.

## Reference comparison
Approved references exist (section 8, all seeds). The ones used are those listed below. The text references were read; the image references below were viewed in part only.
- mordor_monsters_sheet.png (viewed) and materials_description.md (read): the Mordor monsters are hand-painted, hard-edged, flat pictures with glowing edges only for ghosts and magic. The candidate clashes: it is a smooth, clean, photoreal-style render of a futuristic suit on a white background, with no painted or weathered quality.
- materials_description.md: it says to "reserve shine, glow and sparkle for treasure, magic and creatures" and to keep to "stone, earth, bone, wood, metal". The candidate's shine and glow are on a figure's whole armour, so it clashes.
- Match: the Endless Quest vocabulary includes "plate armor ... with hard, bright highlights", so armour is not alien to the references. The candidate's sci-fi form and cyan are not.
- Not compared: eq1_gallery.pdf, typography_refs.pdf, ui_refs.pdf, the dungeon rooms sheet and split_palette.md were not read (cost rule), so no palette-hex comparison from them is claimed.

Overall score: 50
Verdict: revise

STATUS: done
OUTPUTS: work/T001/review/s004/style_report.md
ISSUES:
- The brief's s003-development-asset-curator.md could not be read (permission denied). Style results do not depend on it.
- The GLB was not opened. The model's real textures, materials and animation (rule A1 is waived anyway) were not seen, so P1 and the in-engine look are unverified. The score uses the single preview image only.
- Question for the Producer/user: is the section 10 allowance meant to cover a candidate this far from the guide's identity? M3 and P5 still failed because they are not waived. Whether the user wants it kept as a stop-gap is their decision.
- Proposed guide note for the user (not applied): state whether P1 applies to 3D model materials or only to UI and text. As written it covers "UI or text" only.
