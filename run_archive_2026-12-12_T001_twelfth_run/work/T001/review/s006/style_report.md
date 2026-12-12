Version 0.1 | Task T001, step s006 | Author: development-style-guide | Status: done, verdict revise | Evidence: STATIC (inspection of the atlas PNG, the publisher preview JPG and the written records; nothing rendered or run)

Read check:
- work/T001/review_briefs/s006-style-guide.md: 32 lines
- work/inputs/style_guide.md: 149 lines (v0.1 draft)
- work/inputs/references/information_rules.md: 11 lines (I1 to I7, scored as section 7)
- work/placeholders.csv: 3 lines (header + rows `T001-townsperson-base-01` and `-02`, both status open)
- work/T001/assets/candidate.csv: 3 lines
- work/T001/assets/candidate.md: 105 lines
- work/T001/assets/oga_quaternius_ultimate-space-kit/Astronaut.glb: NOT read (binary, no viewer). Only the Curator's written description of its JSON was read.
- work/T001/assets/oga_quaternius_ultimate-space-kit/Astronaut_atlas.png: image viewed
- work/T001/assets/oga_quaternius_ultimate-space-kit/previews/ultimatespacekit.jpg: image viewed (publisher scene of the whole kit, not a render of this file)
- work/T001/review/s004/style_report.md: 74 lines; work/T001/review/s004/assessment.md: 34 lines
- work/T001/packets/s005-packet.md: 23 lines
- work/T001/briefs/s005-asset-curator.md: NOT READ. The tool refused the path (denied by permission settings). I scored from candidate.md/candidate.csv, which carry the Curator's output. See ISSUES.
- References: work/inputs/references/split_palette.md (64 lines) read. eq1_gallery.pdf and mordor_monsters_sheet.png were NOT re-viewed this round; I use only what I saw in s004, labelled as such. Other references are tagged for text, typography or UI (not needed). Retired-rules file not read (no retired ID cited).

# Style report
Candidate: `work/T001/assets/oga_quaternius_ultimate-space-kit/Astronaut.glb` (Quaternius, Ultimate Space Kit, flamingo-head astronaut), offered as the townsperson base. Type: asset (3D model). Round: 2 (round 1 was the grey mannequin, row `-01`).

What I saw directly: (a) the atlas PNG: a 512 x 512 texture with a few small colour swatches in the top-left (greys, near-black, browns, orange, yellow, green, purple, teal, pink, two reds) on an otherwise empty (white-looking) area; (b) the publisher preview: white and light-grey smooth space suits with grey/black gloves, animal heads (bee, frog, flamingo with a saturated pink head, fox), set among bright orange, pink, green, purple and cyan ships, mechs and planets on black.
What I only read: the GLB contents (43-joint skin, 18 animations including Idle, one material, metallic 0.4, roughness 1.0, base colour factor white), licence, and the Curator's colour percentages. I did not see this file rendered, lit or animated.

## Rule table
| Rule | Result | Reason (guide source) |
|---|---|---|
| P1 (HARD) | not checked | Guide text: "no pure white (#FFFFFF) or pure black (#000000) anywhere in UI or text." The Curator reports #FFFFFF at "about 89 %" of the atlas, but the atlas I viewed is mostly empty area, so that share may be unused space, not the suit; and the part-to-colour mapping is "NOT RUN". Also the rule's scope names UI and text, not 3D models. I cannot tell whether the suit is #FFFFFF. Need a render or a UV-mapped colour reading of the suit, gloves and boots. Flag: the suit looks white in the preview. |
| P2 | partial | "at most six palette colors besides Bone text": no swatch equals a table colour, so the literal count is zero; but the atlas carries more than six distinct hues (white, greys, orange, yellow, green, purple, teal, pink, red) which breaks the rule's purpose of a restrained colour count. |
| P3 | not checked | Torch amber use cannot be told from the atlas without the part mapping; the atlas orange (#BF6E22) is not the table amber (#E0A040). Need a render. |
| P4 | not checked | The atlas has two red swatches; what they colour (danger or not) is unknown without the mapping. |
| P5 | fail | "no saturated colors outside the table (no neon, no pastel)": the atlas swatches orange, yellow, green, purple, teal, and the flamingo head's pink (seen in the atlas and in the preview) are saturated or pastel and none is in the palette table. |
| T1 to T4 | not checked | No text or type. Category dropped. |
| U1 to U6 | not checked | Not a UI element. Category dropped. |
| M1 | waived (placeholder) | Open row `T001-townsperson-base-02` matches. |
| M2 | waived (placeholder) | Same row. |
| M3 | fail | "no clean polished metal, glass, plastic, concrete or sci-fi panels": the model is a space-suit figure with smooth, clean, white moulded suit panels and (metallic 0.4 material) that read as plastic and sci-fi in the preview. Placeholder status does not waive M3 (section 10). |
| M4 | waived (placeholder) | Same row. The flamingo head and suit also read cute, not weathered; that matters for the final asset. |
| M5 | waived (placeholder) | Same row. |
| A1 | waived (placeholder) | Same row. The file has an Idle and a Walk clip; I did not see them played. |
| A2, A3, A4 | not checked | No floating text, effects or torch flicker in the asset. |
| N1 to N6 | not checked | No game text. candidate.md is a production record, not game text. Category dropped. |
| I1 to I7 | not checked | Nothing in the asset shows enemy values, relationships, hidden features, seer information, god influence or log lines. Category dropped. |

Also against the identity paragraph (section 0, not a numbered rule): "Dislikes ... neon or sci-fi look; bright cartoon palette." The model is explicitly a sci-fi astronaut with an animal head in a cartoon low-poly style. This is not scored as a separate rule; it supports the P5 and M3 results and the "What to change" list.

Placeholder allowances: the candidate's file `work/T001/assets/oga_quaternius_ultimate-space-kit/Astronaut.glb` matches exactly the `file` column of register row `T001-townsperson-base-02`, status `open`, so section 10 applies. Waived: M1, M2, M4, M5, A1. The final asset must meet:
- M1: clothing and skin that read as worn dwarven-mine town materials (cloth, leather, timber, rust-dark metal, dust), not white suit panels.
- M2: shading that looks right under warm torch light against cold dark stone with deep shadow.
- M4: weathered, slightly strange, not cute; a human-type townsperson with wear, not a cartoon animal-headed astronaut.
- M5: the same tint or texture treatment as the other packs in the town and dungeon.
- A1: idle and movement clips that look heavy and deliberate, not floaty or springy.
Allowance ends when the row becomes `replaced` or `kept`. It was applied to no other rule: P1 to P5 and M3 were judged or marked not checked. Row `-01` (the mannequin) is not the candidate this round and is unchanged.

Technical checks (separate; they do not raise the style score): GLB format, 701,328 bytes, 43-joint skin, 18 animations (STATIC, from candidate.md); CC0 wording read from page HTML, deed not fetched; Unreal import not run; not rendered; source host (opengameart.org / quaternius.com) is not one of the GDD's named collections (GDD says "primarily"; the user decides). Not verified by me.

Category scores:
- Dropped (no rule could be checked): Typography (10), UI shape and layout (15), Animation and effects (10; A1 waived, A2 to A4 not checked), Narrative tone and voice (25), Information rules (10).
- Kept: Palette (15) and Materials and environment (15). Kept weight 30, so each is rescaled to 15 x 100 / 30 = 50.
- Palette: rules checked P2 (partial 0.5) and P5 (fail 0); P1, P3, P4 not checked. Points 0.5 of 2. Score 50 x 0.5/2 = 12.50.
- Materials and environment: M1, M2, M4, M5 waived; only M3 checked, fail = 0 of 1. Score 50 x 0/1 = 0.00.
Overall score: 12.5 (12.50 + 0.00). Caution: this rests on three scored rules, so it is a thin basis; and P1 (HARD) is unchecked. Verdict is revise, not reject, only because no HARD failure is shown; if a render shows a #FFFFFF suit, P1 fails and the verdict is reject.

## What to change
1. Model, P5: replace the saturated and pastel swatches (orange, yellow, green, purple, teal, the pink flamingo head) with colours from the guide's table; no colours outside the table (no neon, no pastel).
2. Model, M3: replace the clean white moulded space-suit panels with surfaces that read as worn cloth, leather, timber or rust-dark metal, not clean plastic or sci-fi panels.
3. Model, role fit (section 0 dislikes: "neon or sci-fi look", "bright cartoon palette"): offer a human-type, clothed townsperson, not a space-suit figure with an animal head. The Curator's own lead "Blocky Characters" (Kenney) is not space-themed; it still needs a palette and material pass.
4. Evidence for P1 (HARD): supply a render or part-to-colour reading showing no #FFFFFF or #000000 on the model (the suit base is reported white).
5. Placeholder rows `-01` and `-02`: stay open until a real asset meets "needed_for_final" (clothed, styled, rigged humanoid with idle animation, CC0 or CC-BY, GLB or FBX, Unreal import tested). Then M1, M2, M4, M5 and A1 are scored.

Previous round (s004) points:
- Idle animation missing: fixed in this candidate (Idle clip present; not seen played).
- Colourless model: changed, not fixed in substance: colour now exists but fails P5.
- M3 (clay or toy surface): still open, now a clear fail (clean plastic-like sci-fi suit).
- Palette from the table (item 2): still open, worse (P5 fail).
- Role fit and townsperson styling (item 3): still open; the model is further from the identity paragraph than the mannequin.
- Row `-01` needed_for_final (item 4): still open; row `-02` added with the same needs.
- P1 evidence (item 5): partly answered (atlas swatch list), still open because the part mapping is missing.
- The mannequin is not moot: its row remains open; it is simply not re-offered.

## Reference comparison
Approved reference read this round: split_palette.md. From round one (not re-viewed now): eq1_gallery.pdf and mordor_monsters_sheet.png.
- Clash: split_palette.md says the dungeon is "drab" and characters sit in a vivid "contents" split free to use any hue. That is a seed reference and it points toward permitting vivid character colour, but the guide's P5 (a numbered rule) bars saturated colours outside the table, and the guide's rules are what I score. Even by the reference, the model's saturated pink, purple, teal and the clean white suit have no counterpart: the references' vivid hues are painted, earthy and worn (Endless Quest) or hard-edged creatures (Mordor), not smooth cartoon plastic. The tension between P5 and the split palette is a question for the user (see ISSUES).
- Clash (from s004 viewing): the Endless Quest paintings show tunics, leather, mail and plate with painterly rim light; the astronaut's flat low-poly cartoon look matches none of it.
- The publisher preview (bright ships, purple and cyan planets) is exactly the "neon or sci-fi look / bright cartoon palette" the guide lists as dislikes.
- No approved reference shows a space-suit or low-poly cartoon figure, so nothing matches closely.

Verdict: revise
Overall score: 12.5
