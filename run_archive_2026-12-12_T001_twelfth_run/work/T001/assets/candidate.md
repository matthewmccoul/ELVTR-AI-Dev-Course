# T001 townsperson model candidate

Version 0.1 | Task T001 (step s003, brief v0.2) | Author: development-asset-curator | Status: candidate, unapproved free asset, not accepted (the user approves)
Inputs read: brief `work/T001/briefs/s003-asset-curator.md`; `work/inputs/style_guide.md` (palette and dislikes section); `agent_design/3d_viewing/HOW_TO_VIEW_A_3D_MODEL.md`; `pipeline_state/tasks/T001/failures_recent.md` (no failures); GDD premise and town (loaded context).
Evidence: STATIC (page HTML, the four published preview images read with Read, glb header and JSON read by Python). Rendering: NOT RUN - no viewer (node is outside this agent's tools). Unreal import: NOT RUN.

## 1. What the model is

- Source: plewr, itch.io page "3D Rigged Character", https://plewr.itch.io/3d-rigged-character (price Free; licence label CC0).
- File: `work/T001/assets/plewr_3d-rigged-character/characterRIGGED.glb` (1,016,868 bytes; SHA-256 `c820471054b1956cd3368b3d344fb2a532cc4ef7da6ab2637bcc8146fba5e5dd`). Other files on the page (not downloaded): `character.glb` (182 kB), `character.blend`, `mixamo.fbx`, `rigged.blend`.
- File contents (STATIC, from the glb JSON): glTF 2.0 from Khronos glTF Blender I/O 3.6.28; one mesh named "Cube"; one skin with 15 bones; no materials, no textures, no animations.
- Published previews (`work/T001/assets/plewr_3d-rigged-character_previews/preview1.png` to `preview4.png`, seen): a plain grey, untextured, jointed mannequin with a block head, torso, arms and legs. Preview 3 and 4 show the bone layout. No clothing, face, hair or colour is visible.
- The page describes it only as "Low poly 3D model of a Rigged Character"; it says nothing about medieval, clothing or style.

## 2. Why it is offered as the townsperson

It is the one free, CC0, rigged humanoid file that could be downloaded in this run. It is offered as a neutral base figure that the townsperson could be built from (clothing, colour and an idle animation would still have to be added). It is not a finished townsperson, and it is not yet reviewed against the art direction.

## 3. Fit with the style guide (STATIC reading)

- The style guide dislikes neon, sci-fi looks and bright cartoon palettes. This figure has none of those, but it also has no medieval or town styling, no palette colour and no animation. Art-direction fit is for the user and the reviewers to decide.

## 4. Licence record (summary; full record in `candidate.csv`)

- Licence label on the page: "License type: CC0 (Free)". CC0 permits commercial use and modification; the page gives no separate terms or attribution text. The CC0 deed was not fetched, so the licence is verified by label only.

## 5. Open items

- Rendering: NOT RUN - no viewer available to this agent. Nothing in section 1 about shape beyond the previews was seen.
- Unreal import: untested (Software Engineer).
- Animation: none in the file; an idle must be added or sourced.
- Placeholder: a row was added to `work/placeholders.csv` (kind `unapproved-free`, status `open`).

## 6. Other leads (not downloaded)

- Kenney "Animated Characters 3" (https://kenney.nl/assets/animated-characters-3): licence label "CC0 License" on the page, 8 assets, animated; its tags suggest zombie or survivor characters, not townspeople. The download link was not resolved. Lead only.
- OpenGameArt results from search were CC-BY-SA, Blender-only or paid marketplace items; none was used.

---

# Round 2 candidate (task T001, step s005, brief s005-asset-curator)

Version 0.2 | Task T001, step s005 | Author: development-asset-curator | Status: candidate, unapproved free asset, not accepted (the user decides) | Inputs read: brief `work/T001/briefs/s005-asset-curator.md`; round-one files above; `work/T001/review/s004/assessment.md`; `pipeline_state/tasks/T001/failures_recent.md`; `work/inputs/style_guide.md` (dislikes; P5); `agent_design/3d_viewing/HOW_TO_VIEW_A_3D_MODEL.md`; GDD premise and town (loaded context).
Evidence: STATIC (page HTML read by Python, publisher preview image read with Read, zip listing and GLB JSON read by Python, atlas texture read with Read). Rendering: NOT RUN - no viewer (the viewing method needs node, npm and Chromium, which this role does not have). Unreal import: NOT RUN.

## R2.1 Statement

Offered: `work/T001/assets/oga_quaternius_ultimate-space-kit/Astronaut.glb` (701,328 bytes; SHA-256 `0ff4594de44e0cd3339373f80cc734e69fd139c4457812efe9a761a72c8a541d`).
What it is: a rigged, animated character of a sci-fi space-suit figure from the Quaternius "Ultimate Space Kit" (CC0). Its suit is mainly white, with grey and black parts and black gloves and boots. Its head is an animal: in this file a pink flamingo (mesh name `FernandoTheFlamingo`).
Why it is offered: a free, CC0, rigged, animated humanoid that can serve as the generic townsperson base for this round's brief. The GDD role is not decided here (see R2.4).

## R2.2 Facts about the file (STATIC)

- Format: glTF 2.0 binary (`.glb`), exported by FBX2glTF v0.9.7 from the publisher's FBX.
- Meshes: `Pistol` and `FernandoTheFlamingo` (one primitive each).
- Skin: one skin, 43 joints (Root, Foot.L, Body, Hips, Abdomen, Torso, Neck, Head, arms and fingers).
- Animations (18): Death, Duck, HitReact, Idle, Idle_Gun, Jump, Jump_Idle, Jump_Land, No, Punch, Run, Run_Gun, Run_Gun_Shoot, Walk, Walk_Gun, Wave, Weapon, Yes.
- Material: one material, one 512 x 512 PNG colour atlas, base colour factor white (1, 1, 1, 1), metallic factor 0.4, roughness factor 1.0 (from the glTF JSON). The atlas is extracted to `work/T001/assets/oga_quaternius_ultimate-space-kit/Astronaut_atlas.png` (5,276 bytes).
- Publisher preview (`work/T001/assets/oga_quaternius_ultimate-space-kit/previews/ultimatespacekit.jpg`, 586,087 bytes, read with Read): a scene of several astronauts in white suits with grey and black details and animal heads (bee, frog, flamingo, fox), with bright-coloured ships and mechs. The second preview on the publisher page returned HTTP 404 and was not retrieved.

## R2.3 Base-colour values (item 1)

Measured from the atlas by Python (share of the 512 x 512 atlas pixels):
- `#FFFFFF` white, about 89 % (the suit colour in the bulk of the atlas)
- `#CECECE` light grey, `#5A5A5A` grey, `#3F3F3F` dark grey, `#202124` near-black, `#33322B` dark olive-black (small shares)
- `#BF6E22` orange and `#BD5C20` burnt orange, `#C49C15` yellow, `#4C7C26` green, `#611968` purple, `#2493AA` teal (small swatches; each about 0.1 % to 0.6 %)

Part-to-colour mapping (which swatch covers the suit, gloves, boots, head): NOT RUN - needs UV decoding or a viewer. The palette is therefore a list of swatches, not a per-part reading.

## R2.4 Licence (item 2) and role and source (items 3 and 4)

- Licence wording, read from raw page HTML on 2026-12-12:
  - OpenGameArt page https://opengameart.org/content/ultimate-space-kit-by-quaternius: "License(s): CC0".
  - Publisher page https://quaternius.com/packs/ultimatespacekit.html: "License CC0", linked to https://creativecommons.org/publicdomain/zero/1.0/; and "free to use in personal and commercial projects"; the page gives no attribution request.
- The CC0 deed was not fetched (only its URL appears on the page).
- Downloaded from the OpenGameArt file link (`ultimate_space_kit-glb.zip`, 5,785,836 bytes, SHA-256 `61ee5a5199d1abe419bb15ca580ab047449c3c4500b73962d4be01faa11bf8a0`) without an account. The zip contains no licence text file.
- Source host: the publisher's own site is quaternius.com; the file is hosted on opengameart.org. The GDD says assets come "primarily" from Humble Bundle and Bundlefoundry. Neither host is one of those; the user decides whether this source is acceptable.
- Role: "generic townsperson". Which GDD role this model is for (shopkeeper, beggar, background townsperson, other) is for the user to decide.

## R2.5 Style and fit (for the reviewers and the user)

- The style guide lists "neon or sci-fi look" and "bright cartoon palette" among its dislikes, and P5 bars saturated colours outside the table. This model is a sci-fi space-suit figure and its atlas includes saturated swatches (orange, green, purple, teal, yellow) on a white base. Fit is for the user and the reviewers to decide. No approval is recorded here.

## R2.6 Other files downloaded in this round (not offered)

Kept in the same folder, not offered as the candidate. Each is a free CC0 file from the same zip, with the same licence record:
- `Astronaut-0D54W8yfrA.glb` (733,432 bytes; SHA-256 `9127bc1c51a8b63d2f9c9c119e26824d0811cd113d9a79f6cda65f0787e8a91f`; mesh `FinnTheFrog`).
- `Astronaut-OgeSH89Nmx.glb` (755,356 bytes; SHA-256 `f8ebf47de4c2506a49e6eab0c5333085780d92ef48112345125a91874b67ecff`; mesh `BarbaraTheBee`).
- Atlas PNGs extracted from each GLB: `Astronaut-0D54W8yfrA_atlas.png` and `Astronaut-OgeSH89Nmx_atlas.png` (5,276 bytes each).
Checked by Python: each has one skin with 43 joints, the same 18 animation names and an atlas PNG of the same byte size (5,276); clip lengths differ slightly. Their colour and mesh details beyond this were not checked.

## R2.7 Other leads (not downloaded)

- rcorre "SciFi LowPoly FPS Character" (https://rcorre.itch.io/scifi-fps-character): page says CC-BY-4.0 with no full terms shown; files are .blend only (no glb, gltf or fbx). Not usable as delivered.
- OpenGameArt "Astronaut" (https://opengameart.org/content/astronaut-1): CC0, rigged, but the only file is astronaut.blend. Not usable as delivered.
- Kenney "Blocky Characters" (https://opengameart.org/content/blocky-characters): CC0, 18 skins and 27 animations, FBX, OBJ and glTF; not space-themed. Lead for the user.
- Oricut Studios astronaut (paid), CGTrader astronaut listings (commercial licences): not free CC0; not used.

## R2.8 Open items

- Rendering: NOT RUN - no viewer. Nothing about the look is confirmed beyond the publisher preview and the atlas.
- Unreal import: untested (Software Engineer).
- CC0 deed: not fetched.
- Style fit, GDD role, source acceptability: for the user and reviewers.
- Placeholder: new row `T001-townsperson-base-02` (kind `unapproved-free`, status `open`) added to `work/placeholders.csv`. The round-one row `T001-townsperson-base-01` is unchanged.
