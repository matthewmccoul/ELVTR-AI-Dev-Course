# Townsperson model: candidate notes

Version 1 | Task T001 (brief s003-asset-curator) | Author: development-asset-curator | Status: lead/placeholder, awaiting human review | Inputs read: s003 brief, pipeline_state/tasks/T001/request.md and decisions.md, 03 AI Architecture, 04 Technical Strategy, Player Feedback, 01 Executive Summary, Coordination and Human Review | Evidence: labelled per item below

## Candidate 1 (recommended for review): "Space Man" by BrainMesh, Sloyd, CC BY 4.0
- Source page: https://www.sloyd.ai/free-3d-models/model/space-man-wh63ab6b
- Licence: CC BY 4.0. Page states free for commercial use and modification with credit. Credit line: "Space Man" by BrainMesh, generated with Sloyd, licensed under CC BY 4.0. (STATIC)
- No account needed to download. (STATIC)
- Downloaded to `work/T001/assets/townsperson/download/space_man_wh63ab6b.glb` (5,381,988 bytes; SHA-256 in the license CSV). (EXECUTED: download script `fetch_space_man.py`, log in `download/fetch_log.txt`)
- Structure (EXECUTED, `inspect_glb.py`): glTF 2.0; 1 mesh; 1 material; 1 texture; 9,798 triangles; 0 skins (no rig); 0 animations.
- Visual evidence (STATIC, one preview image downloaded and viewed: `download/space_man_wh63ab6b_preview.webp`): a single standing figure in a white and light-grey realistic spacesuit with a dark visor, red and blue accents, a backpack and a round mission-style patch. Not bright, neon or cyberpunk in colour; no townsperson clothing.
- Not seen: the model in a 3D viewer, its textures in detail, or any Unreal import. Unreal import: untested. No viewer is on this machine: NOT RUN - no viewer.

## Lead 2 (not usable yet): OpenGameArt "astronaut 1" by Teh_Bucket
- https://opengameart.org/content/astronaut-1. Search snippet describes a CC0, rigged, low-poly astronaut with a run animation (.blend). The page returned HTTP 403, so licence and files are unverified. Not downloaded.

## Known limits
- Fit to the townsperson role: the candidate is a spacesuit, not a townsperson. Colour is not neon. It has no rig and no animation, so a rigged idle animation would be needed later.
- Style fit to the art direction is not assessed here, per the brief. The candidate departs from the GDD's dark pulp fantasy look in colour and form; reviewers must decide whether it is used.
- Placeholder register: row T001-townsperson-spaceman-lead (kind unapproved-free, status open) in `work/placeholders.csv`.
- Real asset requirement: rigged humanoid with idle animation; CC0 or CC-BY; GLB or FBX.

## Other sources not used
- Search results on CGTrader are paid or royalty-free listings, not CC0; out of scope.
- Thola "Sci-fi lowpoly character" (itch.io) ships a GLB under CC-BY 4.0 with animations, per search snippet only; not opened. Lead for the next round.
