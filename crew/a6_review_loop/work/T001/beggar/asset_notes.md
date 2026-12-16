# Beggar model (Hobb Teague): asset notes

- Version: v1.1 (revision 1 of the Beggar model, after review round s006)
- Task ID: T001 (brief s007-asset-curator, version 1), step 7, box C1 (revision round 1 of 1)
- Author role: development-asset-curator
- Status: prepared. Final model, pending user approval (the identity and the art direction are not yet approved by the user). Art-direction fit awaits human review.
- Inputs read: work/T001/briefs/s007-asset-curator.md (its [EXCEPTION] note was taken as given; pipeline_state/ was not read); work/T001/review/s006/critic_report.md (items 5, 6, 7); work/T001/review/s006/style_report.md (M1, M4); work/T001/review/s006/assessment.md (items 5 and 6); the s005 files in work/T001/beggar/ (asset_notes.md, manifest.csv, licence.csv, make_beggar.py, run logs); agent_design/3d_viewing/HOW_TO_VIEW_A_3D_MODEL.md (sections 1 to 2; the three.js route was not run, see section 4). The physical description is the one in the s005 notes (the identity file was not re-read in this revision).
- Evidence labels: model generation EXECUTED (work/T001/beggar/run_make.log); preview render and animation checks EXECUTED (work/T001/beggar/run_preview.log); previews VIEWED (Read); Unreal import NOT RUN (out of scope for this role; Software Engineer).
- No Meshy was used (user instruction). Only the project's own generator (make_beggar.py) was used.

## 1. Description used
The identity file (work/T001/beggar/identity.md, Narrative Designer, under revision in parallel; the physical description is unchanged): a thin, stooped, about sixty-year-old beggar, grey stubble and cap, long patched coat in Deep umber with Dungeon stone sleeves, grey linen wrapped on the left shin, pale ash crutch under the right arm, dented tin cup, cloth sack at his side, burn scar on the right hand. The Beggar's identity is a PROPOSAL until the user approves it.

## 2. Premade models searched (none used)
- Search (WebSearch, standard mode): no CC0 rigged low-poly beggar in GLB found.
- Lead 1, "Mudeater" (OpenGameArt; the search snippet states CC0; rigged medieval figure): ships as a .blend. Blender is not installed, so no GLB exists to check. Not opened or downloaded. Lead for the user or Producer.
- Lead 2, "Monk" (OpenGameArt): idle-only rig; the full animated version is on a separate page whose licence was not confirmed; it is a monk, not a beggar. Not opened or downloaded.
- Neither lead is a verified GLB with a verified licence that fits the Beggar, so the model was generated. No purchase was made.

## 3. What was generated
- `make_beggar.py` (standard library) writes `beggar.glb` and `beggar_texture.png`: 1914 vertices, 2768 triangles, 10 primitive parts in 10 materials (see section 5 for the rev 1 additions), one 128x128 grain-and-blotch texture (embedded), 13-joint glTF skin (rigid weight-1 binding per part), inverse bind matrices, and a 2.0 s looping `idle` animation (spine sway, head counter-nod, left-elbow cup shake; the last key equals the first).
- Scale about 1.7 m tall (metres), figure faces +Z.
- Colours: palette values from the style guide where they exist (Deep umber, Dungeon stone, Bone darkened); skin, ash, tin, sack, patch, scar and stubble colours are PROPOSALs.

## 4. Preview checks (what was actually seen)
- Viewer: the three.js route was NOT RUN (needs npm and Playwright; this role runs python3 only). `render_preview.py` (standard library) reads beggar.glb back, applies the skin and the animation, and draws flat-shaded views with a z-buffer. It draws no texture, so the texture and grain are not seen in the previews. Evidence EXECUTED for the render; the look is judged from the images.
- Viewed (Read) after revision 1: `previews/front.png`, `previews/threequarter.png`, `previews/idle_frames.png`. Also written: `previews/side.png`, `previews/back.png` (not viewed in this revision).
- Seen in front.png and threequarter.png (rev 1): the darker coat patches on the torso front; grey stubble on the lower face under the cap; the head sitting a little forward of the shoulders; crutch and sack at the sides; linen on the left shin; boots.
- Not discernible at preview size: the burn scar on the right hand (its shape is about 4 cm; it may show only in a closer view).
- Seen in idle_frames.png (t = 0.0, 0.5, 1.0, 1.5 s): small change between frames. Max vertex displacement 0.0167 m at 0.5 s; 0.0054 m at 1.0 s; 0 m at the 2.0 s loop point (run_preview.log).

## 5. Revision log (revision 1, step s007)

| Item | Change | Evidence |
|---|---|---|
| Critic #5 (label "final") | Manifest purpose and this file now say "final model, pending user approval"; the earlier wording about the model's status is replaced. | STATIC (manifest.csv, asset_notes.md) |
| Critic #7 (licence "checked") | licence.csv now says the premade candidates were "found by search (WebSearch) and not opened, downloaded or used". | STATIC (licence.csv) |
| Critic #6, Style M4 (stoop) | Head, neck and cap offset forward 0.04 m and down 0.02 m (make_beggar.py, STOOP). The skeleton and the torso are not tilted, so the stoop is slight. | EXECUTED (run_make.log); VIEWED (front.png, threequarter.png) |
| Critic #6, Style M1/M4 (patches) | Two darker mended patches on the coat front (new material "patch", PROPOSAL colour). | EXECUTED (run_make.log); VIEWED |
| Critic #6 (burn scar) | Small dark ellipsoid on the right hand (new material "scar", PROPOSAL colour). | EXECUTED; NOT discernible at preview size, so not claimed as seen |
| Identity (stubble) | Grey stubble shell on the lower face (new material "stubble", PROPOSAL colour). | EXECUTED; VIEWED |
| Style M1 (flat grain) | Texture now mixes the grain with 8x8 coarse wear blotches (values 212 to 255). | EXECUTED; the texture is not drawn in the previews, so the effect is not seen |
| Skin and idle | Unchanged: same 13-joint skin, same 2.0 s idle, same loop (0 m at t = 2.0 s). | EXECUTED (run_preview.log) |

Not changed in this revision: the identity (Narrative Designer, in parallel); the portrait (none made); the seated idle and the crutch walk (still not made).

## 6. Known limits (for the Software Engineer and the reviewers)
- Primitive forms: the figure still reads as a simple primitive figure; no sculpted face, no hands with fingers, no cloth folds. The stoop is slight (head and neck only).
- Rigid skinning (one joint per part): joint seams may show when animated; not checked in a real engine.
- Standing idle only. The identity file asks for a seated idle on a crate, a crutch walk, a turn to face the adventurer and a sit-down; only the idle loop is made.
- Texture: grey grain with coarse blotches; colour comes from the material colours. The texture is not drawn by the preview renderer.
- Not tested in Unreal Engine: NOT RUN (out of scope for this role). No import claim is made.
- Validation: the GLB was not checked with an official glTF validator (not available here); its structure was checked only by reading it back in render_preview.py.
- Style fit and identity are not yet judged by the user: the art direction must be reviewed by a human before others build on it.

## 7. Files
- `beggar.glb`, `beggar_texture.png`, `make_beggar.py` (generator), `render_preview.py` (preview), `run_make.log`, `run_preview.log`
- `previews/front.png`, `previews/side.png`, `previews/back.png`, `previews/threequarter.png`, `previews/idle_frames.png`
- `manifest.csv`, `licence.csv`
- No portrait made.
