Read check:
- brief: work/T001/review_briefs/s004-style-guide.md (25 lines)
- work/inputs/style_guide.md (150 lines; v0.1 draft)
- work/inputs/references/information_rules.md (12 lines; rules I1 to I7, section 7)
- work/placeholders.csv (2 lines; one open row)
- work/T001/assets/townsperson_notes.md (26 lines)
- work/T001/assets/townsperson_manifest.csv (4 lines)
- work/T001/assets/townsperson_license.csv (4 lines)
- work/T001/assets/townsperson/download/space_man_wh63ab6b_preview.webp (image viewed)
- work/T001/briefs/s003-asset-curator.md: NOT READ. The permission settings denied access to that directory. What was asked is taken from townsperson_notes.md and the register row (a rigged humanoid townsperson with idle animation, CC0 or CC-BY, GLB or FBX).
- The .glb was not opened (binary, per brief). Its structure (1 mesh, 9,798 triangles, no rig, no animation) is quoted from the Curator's notes, which labelled it EXECUTED. I did not re-run it.
- Section 8 reference files were not opened. The Mordor sheets, the EQ1 gallery and the materials description are the relevant asset references, so the comparison below rests on the guide's own text.

# Style report
Version 1 | Task T001 | Role: development-style-guide | Step s004 | Round 1 | Status: done
Candidate: "Space Man" townsperson model (BrainMesh / Sloyd, CC BY 4.0), asset ID T001-townsperson-spaceman-lead. Type: asset (3D character model, static).
Evidence: STATIC. I inspected the preview image and the text files. Nothing was run, and I never saw the model in 3D or in Unreal.

## What the preview shows
A standing figure in a glossy white and light-grey NASA-style spacesuit with a black reflective glass visor, a white backpack, chest-mounted boxes, red stripes at the knees and arms, blue and red cuffs and a round mission patch. The surfaces are clean and smooth.

## Rule table
| Rule | Result | Reason |
|---|---|---|
| P1 (HARD) | not checked | P1 covers UI and text. This is a model, and I measured no pixel values. The suit reads near-white, so someone should measure the albedo in the engine. |
| P2 | not checked | There is no screen to count colors on. |
| P3 | pass | No Torch amber is used (section 1). |
| P4 | fail | The red stripes and cuffs are decoration on the suit, not danger, hostility or damage (section 1, P4). |
| P5 | partial | The accent blue is not in the palette table, and the white/grey body is far from the palette's warm earth tones. Nothing is neon (section 1, P5). |
| T1 to T4 | not applicable | No text or typography in a model. |
| U1 to U6 | not applicable | Not a UI element. |
| M1 | waived (placeholder) | Section 10. |
| M2 | waived (placeholder) | Section 10. |
| M3 | fail | The visor is glass and the suit is clean polished plastic and sci-fi panels, all banned by M3 (section 4). Section 10 does not waive M3. |
| M4 | waived (placeholder) | Section 10. |
| M5 | waived (placeholder) | Section 10. |
| A1 | waived (placeholder) | Section 10. |
| A2, A3, A4 | not checked | The model has no animation or effects (notes: 0 animations). |
| N1 to N6 | not applicable | No in-game text. The notes file is a process document, not game text. |
| I1 to I7 | not checked | A static model has no information content to judge, so these rules were not scored. |

Technical findings (reported separately, not scored): no rig and no animation, against the register's need for a rigged humanoid with an idle animation. The size is 5.38 MB and the triangle count is 9,798. The format is GLB, which is acceptable. Unreal import is untested. The license is CC BY 4.0, and attribution must be carried in the credits. The source page's license claim was read STATIC by the Curator and is not independently verified.

Anti-references (section 0): it is a plain miss on "neon or sci-fi look" and "never modern". A spacesuit contradicts the identity paragraph (dark pulp fantasy, a dwarven mine) and the GDD's Premise. The Curator's notes say the same.

Placeholder allowances: Asset T001-townsperson-spaceman-lead (register row status `open`; file path matches the candidate's .glb). The waived rules and what the final asset must meet:
- M1: surfaces read as worn dwarven stonework: cut stone, rust-dark metal, timber, tallow, moss, bone, dust. For a townsperson that means cloth, leather and timber, weathered.
- M2: it must sit well under warm torch light against cold dark stone with deep shadow, with materials that take that lighting.
- M4: it must look weathered and slightly strange, not cute and not clean.
- M5: it must share the common filter, tint or texture treatment with the other packs.
- A1: its idle animation (and later movement) must look heavy and deliberate, not floaty or springy.
Not waived, and failed here: M3 and P4, plus P5 in part. The final asset must have no glass, polished metal, plastic or sci-fi panels, and red only for danger.

Category scores (the guide's section 9 weights):
- Palette (weight 15): rules checked P3, P4, P5 = 1 + 0 + 0.5 = 1.5 of 3 = 0.50. Score = 15 x 100/30 x 0.50 = 25.0.
- Materials and environment (weight 15): the only rule checked is M3 (fail) = 0 of 1. Score = 0.
- Dropped as not applicable or with no rule checked: Typography, UI shape and layout, Animation and effects, Narrative tone and voice, Information rules. The kept weights total 30, so each kept category is rescaled by 100/30.

Overall score: 25 (calculated 25.0 + 0.0). This is the candidate's own score.

## What to change
1. Replace the model. M3 (section 4): it needs no clean polished metal, glass, plastic or sci-fi panels. That means a fantasy townsperson in cloth, leather and timber, in worn, matte materials. The current model cannot be fixed by retexturing alone, because the form is a spacesuit.
2. Recolor or replace the red stripes and blue cuffs. P4 (section 1): Ember red (#A8381F) only for danger, hostility or damage. P5: stay within the palette table, with no saturated colors outside it, and give the model a palette that is drab and earthy against the dwarven mine.
3. Measure the albedo. P1 (HARD): no pure white (#FFFFFF) or pure black (#000000). Check this on the textures; the white suit and black visor are the risk.
4. For the final asset only: add a rig and an idle animation, and meet the waived rules M1, M2, M4, M5, A1 (see Placeholder allowances). Check the license and keep the CC BY credit.

## Reference comparison
Approved references exist in section 8, but I did not open the asset references (Mordor monster and dungeon sheets, the EQ1 gallery, materials_description). Against what the guide says of them, a clean white sci-fi figure clashes with the "worn, painterly TSR-era fantasy" look. I make no specific comparison.

Verdict rules applied (section 9): no HARD rule failed, but the score is under 80, so `revise`. The ruling on placeholder use: I would not accept this as the townsperson placeholder. It is a plain stand-in, and section 10 would normally allow that, but it also fails M3 and P4, and those are not waived. It only suits a throwaway blockout, and the user alone decides on that. A fantasy-themed free model is the better lead.

Verdict: revise
Overall score: 25

STATUS: done
OUTPUTS: work/T001/review/s004/style_report.md
ISSUES:
- The permission settings denied me read access to work/T001/briefs/s003-asset-curator.md, so I did not see the original ask.
- Candidate is a sci-fi spacesuit: the guide's anti-references and M3 fail. Producer should find a fantasy-themed replacement; the user decides whether to keep it as a blockout.
- P1 (HARD) could not be measured from a preview; I did not run a check on the texture.
- The guide has no explicit rule saying which categories apply to 3D models. I treated T, U, N and I as not applicable, which is my judgment. Propose clarifying this in the guide; the user decides.
- The score of 25 depends on which categories are dropped. With so few rules checked, the arithmetic is coarse.
