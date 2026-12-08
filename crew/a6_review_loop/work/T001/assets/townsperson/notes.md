# Townsperson model: asset notes

- Version: 1
- Task: T001-s004 (brief work/T001/briefs/s004-asset-curator.md)
- Author role: development-asset-curator
- Status: placeholder (one free model downloaded, not yet accepted by reviewers; not converted)
- Inputs read: work/T001/briefs/s004-asset-curator.md; pipeline_state/tasks/T001/request.md; work/inputs/style_guide.md (reference only); GDD parts from CLAUDE.md; work/placeholders.csv (did not exist; created)
- Evidence labels: STATIC (page read, zip listing, preview image read); EXECUTED (downloads run with python3 inline, sizes and hashes printed in the session; no log file written)

## Named townsperson model
- Asset ID: T001-townsperson-01
- Source: OpenGameArt.org, "Low Poly Spaceman", author AdamsGameArt. https://opengameart.org/content/low-poly-spaceman
- Licence: page label "License(s): CC0" (see work/T001/assets/townsperson/licenses.csv)
- File: work/T001/assets/townsperson/candidate_oga_tinyspaceman/tinyspaceman.zip
- Size: 616065 bytes
- SHA-256: 884ace6b14d3bde91aff63148e0e8b5aa822e0ab2f8eed3f94beb5a8aab78c08
- Downloaded: 2026-12-08, with python3 (urllib), from https://opengameart.org/sites/default/files/tinyspaceman.zip
- Preview: work/T001/assets/townsperson/candidate_oga_tinyspaceman/tinyspaceman.png (577900 bytes, SHA-256 8dc0db6e46d57e77a63662b7bd3cdcfae9995bf14fde02b8be43c0baa0008da7), downloaded from the same page. STATIC.

## What the preview visibly shows (STATIC, preview image only)
- A small voxel-style humanoid, chibi proportions, with a brown blocky hair mass, a white-and-red mouth, pink cheeks, an orange jacket, a black-and-white chest panel, dark trousers and brown boots.
- Three lightsabers beside it: green, blue and red, with grey hilts.
- Colours are bright and saturated. They are not glowing or neon-effect; no cyberpunk setting is shown.
- Sci-fi cue: the lightsabers and the spacesuit-like chest panel. The preview does not show a spacesuit helmet.
- Not checked: the OBJ geometry, the textures inside the zip, rigging (page says not rigged), animation (none), scale, and how it looks in Unreal.

## Zip contents (STATIC, zipfile listing; not extracted)
- tinySpaceMan.png (texture), tinySpaceMan-0 to -5: each an .obj, .mtl and .png set (the -0 set is the largest, about 35 KB OBJ). Which set is intended is not stated on the page.
- __MACOSX metadata entries (not used).
- testzip: no errors.

## Search record
- WebSearch: free CC0 low-poly sci-fi astronaut or spaceman models (glTF); neon or cyberpunk humanoid spaceman (CC0, OpenGameArt or itch.io).
- Quaternius Sci-Fi Essentials Kit (quaternius.com): CC0; formats FBX, OBJ, Blend, glTF; contains robot enemies, guns, props; no humanoid spaceman named. Lead only; Pro and Source tiers are Patreon-paid; standard download link not resolved to a file. Not downloaded.
- Quaternius Ultimate Space Kit: CC0 label; animated characters and mechs; humanoid not confirmed. Lead only; download link not resolved. Not downloaded.
- itch.io "Astronaut low poly" (mariusmopar): page label CC0; files Astronaut01.blend and .fbx; not rigged; pay-what-you-want, download goes via a purchase page. Lead only: a purchase-type flow was not used. Not downloaded.
- OpenGameArt "astronaut 1": CC0 per search snippet; rigged, low-poly, run animation; file is .blend. Lead only. Not downloaded (the page could not be read by the fetch tool; Python read of the spaceman page worked).
- CGTrader and itch.io results with GLB files were royalty-free or paid, not CC0: not used.

## Why this candidate
- It is the only free download found with a licence that allows commercial use and modification, a humanoid, and a sci-fi spaceman look. It is bright. Its look is not neon.

## Limits and open items
- Format: OBJ/MTL/PNG, not GLB or FBX. Conversion needs Blender or another DCC tool, which is not installed here (NOT RUN - program missing). Owner: user's computer.
- No model was opened in a 3D viewer (NOT RUN - no viewer). Preview-only judgement.
- Unreal import: NOT RUN (Unreal not installed).
- No rig, no idle animation. A placeholder for final needs: rigged humanoid townsperson, GLB or FBX, looping idle, CC0 or CC-BY recorded.
- Style judgement is for the reviewers. The register row is open: work/placeholders.csv (T001-townsperson-01).
- No stand-in or generated GLB was made, because a downloadable free candidate was found.
