Version 0.1 | Task ID: T001, step s004 | Author: development-style-guide | Status: done, verdict revise | Evidence: STATIC (inspection of files and four preview PNGs; nothing rendered or run)

Read check:
- work/T001/review_briefs/s004-style-guide.md: 27 lines
- work/inputs/style_guide.md: 149 lines (v0.1 draft)
- work/inputs/references/information_rules.md: 11 lines (I1 to I7, scored as section 7)
- work/placeholders.csv: 2 lines (header + one row, status open)
- work/T001/assets/candidate.md: 37 lines
- work/T001/assets/candidate.csv: 2 lines
- work/T001/assets/plewr_3d-rigged-character_download_log.txt: 5 lines
- work/T001/packets/s003-packet.md: 28 lines
- work/T001/assets/plewr_3d-rigged-character_previews/preview1.png, preview2.png, preview3.png, preview4.png: image viewed (all four)
- work/T001/assets/plewr_3d-rigged-character/characterRIGGED.glb: NOT read (binary; not renderable here). Only the Curator's written description of its JSON was read (one mesh "Cube", 15-bone skin, no materials, textures or animations).
- References viewed: work/inputs/references/eq1_gallery.pdf (all 25 pages, in chunks 1-20 and 21-25), mordor_monsters_sheet.png (image viewed), materials_description.md (35 lines), split_palette.md (64 lines). Other approved references are tagged for text, typography or UI and were not needed for a 3D character (not read).
- The retired-rules file was not read (no retired ID cited).

# Style report
Candidate: `work/T001/assets/plewr_3d-rigged-character/characterRIGGED.glb` (plewr, "3D Rigged Character"), offered as the townsperson model. Type: asset (3D model). Round: 1.

What I saw directly (previews 1 to 4): a plain, uniformly light-grey, smooth-shaded, untextured jointed mannequin on a mid-grey viewport background. Block head, rounded torso, thin limbs, mitten hands, blocky feet. Previews 1 and 2 show it standing in an A-pose; 3 and 4 show a T-pose with the bone layout and bounding boxes drawn over it in orange. The orange lines are Blender editor overlays, not the model's colour.
What I only read: the glb contents (no materials, no textures, no animations, 15 bones), the licence, and that the file is the "rigged" upload. I did not see the glb itself, any in-engine lighting, or any animation.

## Rule table
| Rule | Result | Reason |
|---|---|---|
| P1 (HARD) | not checked | No colour values can be read: the glb has no materials (candidate.md) and the previews are Blender viewport shading, so I cannot confirm there is no #FFFFFF or #000000. I saw no pure black or white areas; I measured nothing. Need the model's base colours or an in-engine render. |
| P2 | pass | "at most six palette colors besides Bone text": the model carries no palette colour at all (grey only, seen). Passes by absence, not by use of the palette. |
| P3 | not checked | No Torch amber use is possible on a colourless model. The orange lines in previews 3 and 4 are editor overlays, not part of the asset. |
| P4 | not checked | No Ember red or danger use applies. |
| P5 | pass | "no saturated colors outside the table": the visible model is neutral grey, no neon or pastel (seen in all four previews). |
| T1 to T4 | not checked | The asset has no text or type. Category dropped. |
| U1 to U6 | not checked | Not a UI element. Category dropped. |
| M1 | waived (placeholder) | Open register row matches (see below). |
| M2 | waived (placeholder) | Open register row matches. |
| M3 | partial | "no clean polished metal, glass, plastic, concrete or sci-fi panels": the smooth, even, soft-shaded grey surface seen in the previews reads like a molded toy or clay mannequin rather than stone, metal, timber or cloth. It is not polished metal or glass and it has no sci-fi panels. The surface is only default shading, so the final material is unknown. |
| M4 | waived (placeholder) | Open register row matches. |
| M5 | waived (placeholder) | Open register row matches. |
| A1 | waived (placeholder) | Open register row matches. The file has no animation anyway. |
| A2, A3, A4 | not checked | No floating text, effects or torch flicker in the asset. |
| N1 to N6 | not checked | The asset carries no game text. candidate.md is a production record, not game text, so I did not score it as narrative. Category dropped. |
| I1 to I7 | not checked | Nothing in the asset shows enemy values, relationships, hidden features, seer information, god influence or log lines. Category dropped. |

Placeholder allowances: the candidate's file `work/T001/assets/plewr_3d-rigged-character/characterRIGGED.glb` matches exactly the `file` column of the register row `T001-townsperson-base-01`, and that row's status is `open`, so section 10 applies. Waived: M1, M2, M4, M5, A1. What the final asset must meet to pass each:
- M1: clothing and skin that read as worn dwarven-mine town materials (cloth, leather, timber, rust-dark metal, dust), not smooth grey.
- M2: shading that looks right under warm torch light against cold dark stone with deep shadow.
- M4: weathered, slightly strange, not cute; a styled townsperson with wear and a face, not a toy.
- M5: the same tint or texture treatment as the other packs in the town and dungeon.
- A1: an idle (and later movement) animation that looks heavy and deliberate, not floaty or springy.
The allowance ends when the row becomes `replaced` or `kept`. I applied it to no other rule: P1 to P5 and M3 were still judged or marked not checked.

Technical checks (separate; they do not raise the style score): format GLB, size 1,016,868 bytes, CC0 label only (deed not fetched), Unreal import not run, no animation, no materials. These come from candidate.md/candidate.csv (read, not verified by me).

Category scores:
- Dropped as not applicable (no rule could be checked): Typography (10), UI shape and layout (15), Animation and effects (10; A1 waived, A2 to A4 not applicable), Narrative tone and voice (25), Information rules (10).
- Kept: Palette (15) and Materials and environment (15). Total kept weight 30, so each is rescaled to 15 x 100 / 30 = 50.
- Palette: rules checked P2, P5 (P1, P3, P4 not checked). Points 1 + 1 = 2 of 2. Score 50 x 2/2 = 50.00. Both passes are by absence of colour.
- Materials and environment: M1, M2, M4, M5 waived; only M3 checked, partial = 0.5 of 1. Score 50 x 0.5/1 = 25.00.
Overall score: 75 (50 + 25). Caution: this rests on three scored rules, because the asset is a colourless base figure. It is a thin basis and should not be read as a measure of how well a finished townsperson would match.

## What to change
1. Model, M3 (and placeholder waivers M1, M4): replace the smooth grey surface with materials that read as worn cloth, leather, timber or rust-dark metal, not clean plastic or clay.
2. Model, P1 to P5 (palette): give the figure colours drawn from the guide's table (for example Bone, Deep umber, Dungeon stone, Old gold for trim), no pure white or black, no colours outside the table.
3. Model, role fit (identity paragraph, "gritty and a little wry, never glossy"; GDD premise of a mining town): supply a clothed, styled townsperson with a face and some wear. The current figure has no clothing, face, hair or colour, so it does not look like a townsperson of this game.
4. Placeholder row `T001-townsperson-base-01`: the register's own "needed_for_final" (clothed, styled, rigged humanoid with idle animation, CC0 or CC-BY, GLB or FBX, Unreal import tested) must be met; then M1, M2, M4, M5 and A1 are scored.
5. Re-submit with an in-engine render or base-colour values so P1 (HARD) can be checked.

## Reference comparison
Approved references used: eq1_gallery.pdf (all 25 covers seen), mordor_monsters_sheet.png (seen), materials_description.md and split_palette.md (read).
- Clash: the Endless Quest paintings show characters in tunics, capes, leather, chain mail and plate, with strong rim highlights and full-strength colour (for example #1, #3, #33). split_palette.md says characters belong to the vivid "contents" split. The mannequin has no clothing, no colour and no highlights, so it matches none of these.
- Clash: Mordor monsters are hard-edged, strongly coloured figures with character; the mannequin is neutral and featureless.
- No clash: nothing neon, sci-fi or bright-cartoon appears in the previews (the guide's dislikes). The rounded, simplified shapes lean toy-like, which sits uneasily with the "weathered, not cute" direction (M4, waived while the row is open).
- No approved reference shows a neutral base figure, so there is nothing it matches closely.

Verdict: revise
