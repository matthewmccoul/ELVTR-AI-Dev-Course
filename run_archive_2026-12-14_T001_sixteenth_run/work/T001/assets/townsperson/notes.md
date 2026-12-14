Version 1 | Task T001 (s003-asset-curator) | Author: development-asset-curator | Status: placeholder, awaiting review | Inputs read: request.md, decisions.md, failures_recent.md, s003 brief, role file, HOW_TO_VIEW_A_3D_MODEL.md, style_guide.md | Evidence: EXECUTED (python3 downloads and zip listing; output shown inline, no log file) and STATIC (page and preview read)

## Asset TP-001: Low Poly Spaceman (OpenGameArt)

- Source URL: https://opengameart.org/content/low-poly-spaceman
- Author on page: AdamsGameArt (page posted 2020-10-30)
- Downloaded: 2026-12-14, with Python urllib, no account
- Download URL: https://opengameart.org/sites/default/files/tinyspaceman.zip
- Folder: work/T001/assets/townsperson/files/oga_low_poly_spaceman/

| File | Size (bytes) | SHA-256 |
|---|---|---|
| tinyspaceman.zip (downloaded archive) | 616065 | 884ace6b14d3bde91aff63148e0e8b5aa822e0ab2f8eed3f94beb5a8aab78c08 |
| tinyspaceman_preview.png (page preview image) | 577900 | 8dc0db6e46d57e77a63662b7bd3cdcfae9995bf14fde02b8be43c0baa0008da7 |

- Archive check: python3 zipfile testzip returned no error. Entries: six OBJ variants (tinySpaceMan-0 to -5, each with .mtl and .png), one texture tinySpaceMan.png, and macOS metadata (__MACOSX/ entries), which were not extracted.
- Extracted with zipfile into the same folder (no paths in entry names): tinySpaceMan-0..5.obj, .mtl, .png and tinySpaceMan.png. Evidence: EXECUTED.
- Preview image: work/T001/assets/townsperson/files/oga_low_poly_spaceman/tinyspaceman_preview.png (seen with Read; see preview.md, STATIC).
- Licence: CC0. Record: work/T001/assets/townsperson/license.csv.
- Format: OBJ + MTL + PNG. No GLB, FBX or rig file in the pack.
- Import into Unreal: not tested (no Unreal here). 3D render: NOT RUN - no viewer.

## Second pass (task T001, step s005, Asset Curator) - STATIC / search results

Outcome: NO replacement model selected or downloaded in this pass. TP-001 stays open. No new placeholder row (no file exists). See ISSUES in the final reply.

Leads checked (none selected):
- TP-002 lead: "Modular RPG Characters", author System G6, https://opengameart.org/content/modular-rpg-characters. Page text (STATIC, read with python3 urllib, 2026-12-14): "License(s): CC0"; tags include medieval, medieval dark fantasy, merchant, blacksmith, innkeeper, rigged, animated; "Pack of 2 modular characters (male and female)", "2-3k tris and textures 512x512 - 1024x1024 png", "rigged and have various animations (around 45 animation each)", "Each are packed in separate blend files", Blender 2.79b. Files: modular_rpg_characters.7z (16.6 Mb), modular_rpg_characters_ik_rig_for_animating.7z (1.2 Mb). Blocker: .7z cannot be opened with python3 alone, the models are .blend (no Blender here), and no GLB or FBX is listed. Not downloaded; licence not verified inside the archive.
- Quaternius "LowPoly RPG Characters" (opengameart.org/content/lowpoly-rpg-characters): search snippet only (page not read). Snippet says CC0 and tags wizard, warrior, rogue, monk, ranger: adventurer types, not townsfolk. Not usable as a townsperson without reskin. Not verified.
- Quaternius "LowPoly Animated Knight": search snippet only (page not read). Snippet says CC0, tags FBX and BLEND, idle, walk, run and other animations. A knight, not a townsperson. Not verified.
- Kenney "Animated Characters 1" (kenney.nl/assets/animated-characters-1): search results say CC0 and an aggregator describes the Kenney style as "blocky and cheerful". The kenney.nl page returned no readable text to Python, so the licence and formats are NOT verified. Style fit doubtful: the style guide lists "bright cartoon palette" as an anti-reference.
- CGTrader "stylized medieval villager": marketplace listing (search snippet, FBX and .gmb). No CC0 or CC-BY licence found. Not usable.

Not done in this pass: no download, no unpacking, no model rendered, no texture pixel values read (P1 NOT CHECKED), no Unreal import test.
