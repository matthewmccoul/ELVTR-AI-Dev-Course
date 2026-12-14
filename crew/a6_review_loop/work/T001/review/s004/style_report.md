Version 1 | Task T001 (s004-style-guide) | Role: development-style-guide | Status: done | Evidence: STATIC (inspection; the preview image was viewed; no 3D render was run)

Read check:
- work/T001/review_briefs/s004-style-guide.md (20 lines)
- work/inputs/style_guide.md (149 lines; v0.1 draft)
- work/inputs/references/information_rules.md (11 lines; rules I1 to I7 of section 7)
- work/inputs/references/materials_description.md (35 lines; read as the approved reference for section 4)
- work/placeholders.csv (2 lines; TP-001 is open and its `file` column names tinyspaceman.zip)
- work/T001/assets/townsperson/notes.md (21 lines), manifest.csv (2 lines), license.csv (2 lines), preview.md (20 lines)
- work/T001/assets/townsperson/files/oga_low_poly_spaceman/tinyspaceman_preview.png (image viewed)
- work/T001/step_results/s003-C1.json (18 lines)
- NOT read: work/T001/briefs/s003-asset-curator.md. The permission settings denied the read. It is a process brief, not content, so no rule depends on it.
- NOT opened: the six OBJ/MTL/PNG variants and tinyspaceman.zip. No viewer was available to me, and no rendered PNGs of the model exist. The style judgement rests on the preview PNG, which shows one pose, and on the text files.

# Style report
Candidate: townsperson character model TP-001, "Low Poly Spaceman" (OpenGameArt, AdamsGameArt). Type: asset (3D character model). Round 1.

Dropped categories (no rule checked):
- Typography, UI shape and layout, and Narrative tone and voice. The candidate has no UI, no text shown to the player and no dialogue. The text files are process notes, not game text.
- Animation and effects. A1 is waived and the pack has no animation or effects, so A2 to A4 cannot be checked.
- Information rules. The model shows no HP, no relationship data and no hidden features, so I1 to I7 do not apply and are not checked.

## Rule table
| Rule | Result | Reason |
|---|---|---|
| P1 (HARD) | not checked | It covers UI and text. The preview shows white parts (mouth, shirt detail) but I cannot measure pixel values, and the texture was not opened. I need the texture's pixel values to check for #FFFFFF or #000000 in the texture. |
| P2 | not checked | It is a per-screen rule, and no screen exists yet. |
| P3 | not checked | There is no UI selection or highlight in the candidate. |
| P4 | not checked | There is no danger, hostility or damage use in the candidate. |
| P5 | fail | The preview shows saturated green, blue and red sword rods. It also shows pastel pink cheeks, an orange-tan jacket, and a red and white mouth. None of these are in the palette table. The rule says "no saturated colors outside the table (no neon, no pastel)". |
| M1 | waived (placeholder) | TP-001 is open. |
| M2 | waived (placeholder) | TP-001 is open. |
| M3 | fail | The character is a spaceman with "laser swords". The page text and tags say "space", "lightsaber", "laser", "starwars". The look is smooth, flat-shaded, plastic-like voxel on a clean grey studio floor. M3 forbids "plastic ... or sci-fi panels", and the identity paragraph lists "neon or sci-fi look" as an anti-reference. |
| M4 | waived (placeholder) | TP-001 is open. |
| M5 | waived (placeholder) | TP-001 is open. |
| A1 | waived (placeholder) | TP-001 is open. |
| A2 to A4 | not checked | The pack has no effects or floating text. |
| T1 to T4, U1 to U6, N1 to N6, I1 to I7 | not checked | They do not apply to a model asset. |

Technical checks (reported apart; they do not change the score; STATIC):
- Format is OBJ + MTL + PNG. There is no GLB or FBX and no rig. The register's `needed_for_final` asks for "rigged humanoid townsperson character model; CC0 or CC-BY; FBX or GLB". The current pack does not meet that, which is allowed while it is a placeholder.
- Naming: the folder and the TP-001 IDs are consistent across the manifest, the licence file and the register.
- Licence: CC0 is stated on the page only, and the zip has no licence file (license.csv, "open questions").
- Unreal import was not tested. Polygon count and scale were not checked.

Placeholder allowances: asset TP-001 (open, unapproved-free). The final replacement must meet each waived rule:
- M1: surfaces read as worn dwarven stonework (cut stone, rust-dark metal, timber, tallow, moss, bone, dust). For a townsperson, this means worn cloth, leather and timber, not clean flat colour blocks.
- M2: it must hold up under warm torch light against cold dark stone with deep shadow. Skin and cloth tones need to read well in that lighting.
- M4: weathered and slightly strange, not cute. Chibi proportions and a wide grin do not meet this.
- M5: it must share one look with the other packs through a common filter, tint or texture treatment.
- A1: movement must look heavy and deliberate, not floaty or springy. The pack has no animation, so a rig and animations are needed.

The allowance does NOT cover P5 or M3. They are scored above.

## Category scores
Kept categories: Palette (15) and Materials and environment (15). The total weight is 30, so each is rescaled to 50.
- Palette: P5 fail = 0 of 1 point, so 50 x 0/1 = 0.
- Materials and environment: M3 fail = 0 of 1 point (M1, M2, M4 and M5 waived), so 50 x 0/1 = 0.

Overall score: 0 (see the final line of the file for the pipeline value). The score rests on only two rules, because most rules do not apply to a model. No HARD rule is known to be broken, since P1 could not be checked.

## What to change
This asset is a placeholder, so it can stay open for the pipeline. The final replacement must meet the following, in order:
1. Townsperson model, M3: no "plastic ... or sci-fi panels" and no sci-fi theme. Use a medieval-fantasy town figure in worn cloth, leather or timber, with no laser swords or spacewear.
2. Townsperson model, P5: no "saturated colors outside the table (no neon, no pastel)". Remove the green, blue and red glow-rods, the pink cheeks and the bright orange. Use palette tones or muted, weathered ones.
3. Final asset, P1 (HARD): confirm the textures contain no pure #FFFFFF or #000000. Please supply the texture values or a render for this check.
4. Final asset, M1, M2, M4, M5, A1: see the Placeholder allowances above. Also supply a rig and animation (FBX or GLB) as the register requires.
5. Keep the TP-001 register row `open` until a real asset replaces it. The program refuses to add a placeholder to the approved references.

## Reference comparison
Compared with the approved seed `work/inputs/references/materials_description.md`, which describes stone, earth, bone, wood and metal, hard-edged and crisp, "Rounded and a little exaggerated, not photographic". The candidate's flat blocky voxel shading with a clean grey floor matches none of that world. Its cute chibi look and saturated rods clash with "drab dungeon, vivid contents" and with the painted-fantasy seeds (eq1_gallery.pdf, mordor_monsters_sheet.png). I did not open those two files, so this part rests on the descriptions only. The painted Mordor and Endless Quest sources use rich colour only for treasure and magic, which does not extend to props like sword rods on a townsperson.

Candidate score: 0
Candidate verdict: revise

Overall score: 0
Verdict: revise

STATUS: done
OUTPUTS: work/T001/review/s004/style_report.md
ISSUES:
- The brief's acceptance criterion for `accept` is not met. P5 and M3 are not covered by the section 10 allowance, which waives only M1, M2, M4, M5 and A1. The verdict is `revise`. The score is 0 because only two rules apply, and a placeholder's allowance does not remove them.
- The score is a weak signal. With so few applicable rules, the 0 is not a measure of the asset's overall style. A style-guide change for 3D character assets (for example, rules for silhouette or texture treatment) is for the user to decide. I changed nothing.
- P1 (HARD) is not checked. Someone needs to supply texture pixel values or a render. The six OBJ variants and the texture were not opened.
- The page's tags name "starwars" and "star wars" lightsabers. This is not a style matter, but the Critic or the user may want to look at it.
- I could not read the s003 brief (the permission settings denied it) or run `ls` (no shell). The write above is the only output; its success is confirmed only by the tool's reply, not by `ls`.
- Question for the Producer: TP-001 is open in the register, and s003-C1.json already asks the user whether to approve a real asset, keep it as a placeholder, or leave it open. Nothing in this report answers that.
