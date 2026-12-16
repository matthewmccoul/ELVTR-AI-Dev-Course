# Beggar model and animation: asset notes (T001, s004; revised s006, s008, s010)
Version 4 | Task T001 (briefs s004, s006, s008, s010) | Author: development-asset-curator | Status: placeholder open (BEG-MDL-001, BEG-ANM-001); art-direction fit not accepted by the user
Inputs read: pipeline_state/tasks/T001/request.md, decisions.md; work/inputs/style_guide.md; work/inputs/references/split_palette.md; agent_design/3d_viewing/HOW_TO_VIEW_A_3D_MODEL.md; the s009 critic, style and assessment reports.
Evidence labels are given per section. NOT RUN is used for 3D rendering and Unreal import.

## 1. What the user asked for
Townsperson with a model and animation; the Beggar chosen; look for assets first (decisions.md, 2026-12-15).

## 2. Search routes tried (s004)
1. WebSearch: "CC0 low poly medieval villager rigged glb" and "OpenGameArt CC0 humanoid rigged idle". Few CC0 rigged humanoids; no villager in glb.
2. Quaternius: Modular Character Outfits - Fantasy (WebFetch page); no confirmed free download route.
3. Kenney: Animated Characters 1, 2 (Survivors), Protagonists; itch.io Kenney Animated Characters 3; OpenGameArt Kenney page (read with Python, where the fetch tool got 403).
4. itch.io: KayKit Adventurers (WebFetch).
Blocked: opengameart.org content pages returned HTTP 403 to the WebFetch tool (not to Python urllib). A fetch-tool limit, not a host block.

## 3. Shortlist
| Asset | Status | Licence | Why it is not selected |
|---|---|---|---|
| Kenney Animated Characters 1 (downloaded) | PLACEHOLDER (unapproved-free) | CC0, verified from pack License.txt | Zombie and survivor cartoon figures, not a townsperson; FBX only; idle only (no talk, no begging pose); bright cartoon look. Stand-in so work can go on. |
| Quaternius Modular Character Outfits - Fantasy | Lead, not downloaded | CC0 per page | Fantasy outfits; idle not confirmed; free download route not confirmed. |
| KayKit Character Animations (OGA) | Lead, not downloaded | CC0 per search snippet | For KayKit adventurers; no villager; OGA page not fetched. |
| KayKit Adventurers (itch) | Lead, not downloaded | CC0 per page | Dungeon adventurers only; download is a pay-what-you-want page. |
| Kenney Animated Characters 3 (itch) | Lead, not downloaded | CC0 per page | Human and zombie skins, idle; "Name your own price" download. The user must confirm a $0 download is acceptable (no account, no payment). |

## 4. Preview evidence (STATIC)
- Kenney Animated Characters 1, Preview.png (viewed with Read): four figures standing: two grey zombies, a red-skinned survivor (dark hair) in a white shirt with brown trousers, and a lighter-skinned survivor with brown hair. Dirt and grime spots; rounded, chunky, bright cartoon proportions.
- Kenney Animated Characters 1, Sample.png (viewed): the same four rigs posed; labels "Rigged models", "3 Animations", "4 Skins".
- No 3D render of the FBX: NOT RUN - no viewer (the viewer needs node and three.js; the curator's allowance is python3 only).
- Unreal import: NOT RUN (not tested). Not claimed.

## 5. Style check (STATIC, from the preview images; section 12 updates the skin finding)
- The pack's PNG skins lean to the bright cartoon palette the style guide dislikes. For the file as shipped, see section 12.
- M3: no polished metal or plastic seen in the textures; fine.
- Placeholder allowances (M1, M2, M4, M5, A1) apply while the rows are open.
- Narrative tone and voice: not judged here (the Narrative Designer owns the lines).

## 6. What a final asset needs (for the register)
- A worn, ragged townsperson beggar: rigged humanoid, weathered not cartoon, in the style guide palette; one look shared with the other town and dungeon assets (M5).
- Animations: idle (slow breathing sway), talk, begging stance (hand held out). None found in any lead so far (BEG-ANM-002, BEG-ANM-003 are `needed`).
- Licence CC0 or CC-BY with attribution recorded; file FBX or GLB.

## 7. Placeholder register
- `work/placeholders.csv`: BEG-MDL-001 (model) and BEG-ANM-001 (idle), both `unapproved-free`, status `open`, resolution empty. Nothing is set to replaced or kept.
- Talk and begging-stance animations have no file, so no register row; they are listed in manifest.csv as `needed`.

## 8. Downloads (see license.csv for size, SHA-256, URL and date)
- Folder: files/kenney_animated_characters_1/ (one zip; at s004 five files were extracted with Python zipfile after checking that every name stays inside the folder: License.txt, Preview.png, Sample.png, Model/characterMedium.fbx, Animations/idle.fbx; at s008 the four skin PNGs were extracted to skins_extracted/).
- Nothing was run, imported or executed from the download.
- Not downloaded: any file that needed an account, a payment, a donation or accepted terms.

## 9. Not done (budget, tools)
- No Blender or audio editor: no FBX to GLB conversion; no animation editing.
- No Meshy (user's account): not used.
- Humble Bundle and Bundlefoundry collections: not searched (the user's own accounts). The user would need to point to a pack.

## 10. Round 1 (s006): record fixes (STATIC)
1. Idle clip wording: the manifest reads "idle clip (unverified: not played)". The loop's quality is unknown; the breathing sway is a requirement for the final asset only.
2. Skin of the stand-in: at round 1 the FBX was thought to name no skin. Superseded by section 12, which parsed the file.

## 11. Round 2 (s008): skin check and record reconciliation (STATIC, with Python zipfile)
1. The four skin PNGs were extracted to files/kenney_animated_characters_1/skins_extracted/ (survivorFemaleA.png, survivorMaleB.png, zombieA.png, zombieC.png). Covered by license.csv row 1 (CC0). No licence fact changed.
2. Viewed in round 2 (Read): survivorFemaleA.png (flat saturated red skin, dark hair) and survivorMaleB.png (salmon-orange skin, brown hair, blue-tinted shirt areas).
3. Render: NOT RUN - no viewer.
4. Result at round 2: P5 partial; no recolour, no replacement.
5. Records were aligned to one colour description (now the section 12 wording).

## 12. Round 3 (s010): P5 settled for the stand-in as shipped
Evidence: EXECUTED for the parse (python3 -I, run from stdin on the FBX; stdout only, no log file was written, so no log path exists); STATIC for the interpretation; render NOT RUN - no viewer.

1. What the FBX contains (EXECUTED, Model/characterMedium.fbx, 167212 bytes, binary FBX version 7400, 1878 nodes parsed):
   - No texture or video node, and no image file name or PNG signature anywhere in the file. So none of the four pack PNGs is referenced by the file as shipped.
   - One material, named `skin`. Its DiffuseColor is (0.8, 0.8, 0.8).
   - The mesh's colour layer holds one RGBA value (1, 1, 1, 1).
   - Effective flat colour as shipped: 0.8 x 1.0 = neutral grey, about #CCCCCC (saturation 0, measured).
2. Result: the skin is settled for the file as shipped. The stand-in is a flat neutral grey, not one of the four pack skins. P5 (no saturated colours outside the table) passes for this file, on a measured palette check. This does not look at the model, so the render is still NOT RUN.
3. Caveat: a pack PNG (red, salmon-orange, grey-blue, cyan-blue) must not be assigned to this model. If one is, P5 fails again. The recolour route (b) was not needed; the replacement route (c) was not started, because the brief's order stopped at (a).
4. Expected, not tested (STATIC reasoning): in an engine the stand-in will look like untextured grey unless a texture is assigned. Unreal import is NOT RUN.
5. Idle clip (idle.fbx): not checked in this round; BEG-ANM-001 stays open.
6. Records: manifest.csv (BEG-MDL-001), this file and license.csv row 6 (corrected fact: the FBX names no texture; the skin question is answered) now use one colour description:
   "As shipped: flat neutral grey, about #CCCCCC (FBX material `skin`, no texture, measured). The pack's PNG skins are not used by the file; if one is assigned, it is saturated red, salmon-orange or grey-blue with cyan-blue shoes, outside P5."
7. placeholders.csv: unchanged in this round. BEG-MDL-001 and BEG-ANM-001 stay `open`, resolution empty.

ISSUES (for the Producer):
- Render and Unreal import: NOT RUN (no viewer; not in the curator's allowance). Owner: Producer or Software Engineer.
- The Style Guide should re-score P5 for the stand-in as shipped (section 12).
- Talk and begging animations missing (BEG-ANM-002, BEG-ANM-003, needed). The final asset must meet the allowances in the style report.
