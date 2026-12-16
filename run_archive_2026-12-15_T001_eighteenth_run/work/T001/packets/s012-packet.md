Version 1 | Task T001 step 12 (box C2) | Role: development-producer | Status: done | Inputs read: s011 assessment, World Designer and QA outputs, qa/s012_results.csv | Evidence: STATIC plus EXECUTED (QA Python checks); Unreal NOT RUN

# Review packet: Beggar "Hob Tallow" town assembly and QA

## Result
The Beggar content package (all PROPOSAL until you approve) now has an assembly note and a clean placement spec. No playable build exists. Software Engineer stayed benched and Unreal was not run, so "assembled" here means a written, cross-checked spec.
- World Designer (0.02 USD): fixed the stale placement lines from s011 (identity version, crew wording, "style guide I4"). The JSON matches. New `work/T001/world/assembly_note.md` gives spawn point, interaction trigger, rumor gate, files read, and the World Designer / Software Engineer split.
- Content files: `work/T001/content/beggar/` (identity, profile JSON, 27-row strings CSV, style row, notes, rumor rule proposal).
- Assets: stand-in model and idle clip, `work/T001/assets/beggar/`.

## Test evidence and known limits
QA (0.26 USD): `work/T001/qa/s012_results.csv` (21 rows) and `work/T001/qa/s012_report.md`. 16 PASS, 5 NOT RUN, 0 FAIL.
- EXECUTED (Python): JSON parses and required keys exist; referenced files exist; CSV has 5 columns, unique IDs and all five stages; every blank kind is in the profile; rumor rows carry no price; asset files and licence rows exist and both placeholder rows are open.
- Defect D-01 (low, content or mechanics): no hostile-stage coin ask; the placement has a hostile Beggar refuse. Rule TBD.
- Defect D-02 (low, assets): five animation states (point, refuse, turn away, accept coin, bless) have no asset ID.
- NOT RUN: random rumor choice and "accuracy rises with liking" (rule TBD, Systems Designer); visual and animation check of the stand-ins; Unreal placement and string-table load.
- Still unfixed: Narrative and Systems housekeeping lines (notes.md:61, rumor_rule_proposal.md:6 "party", strings row 7 record). Those roles are not dispatchable in this box.
- Style guide P1 and M3 stay unjudged: no render exists.

## Open placeholders
- `BEG-MDL-001`: `characterMedium.fbx`, a Kenney CC0 generic character. The final asset is a worn medieval beggar, a weathered rigged humanoid, FBX or GLB, CC0 or CC-BY with a record, with talk and begging animations.
- `BEG-ANM-001`: Kenney `idle.fbx`. The final asset is a slow idle (breathing sway) for the real beggar rig, FBX or GLB, CC0 or CC-BY.

## Style reference candidates
- `work/T001/content/beggar/beggar_strings.csv`: stage-based Beggar dialogue and rumor lines (Style Guide scored accept, 100, on a partial check).
- `work/T001/content/beggar/identity.md`: name, voice and backstory.
- `work/T001/content/beggar/beggar_profile.json`: watcher profile.
- `work/T001/world/assembly_note.md`: placement and assembly split.

## Decisions needed
Choose one: Accepted package; Content revision (for example the housekeeping lines or D-02 animation IDs); Implementation defect; Mechanics problem or new design needed (for example rumor rules, hostile Beggar).
1. Placeholders: for BEG-MDL-001 and BEG-ANM-001, approve a real asset, keep the placeholder, or leave it open? Nothing is marked kept without your words naming it.
2. Priced rumors: should a rumor ever cost coin? Currently free. The GDD only says the Beggar asks for coin.
3. Known-set rumor rule and its Seer boundary: approve, change or defer.
4. Backstory (Hob, brother Dell) as lore, and the gods' gender and number.
5. Whether style rules P1, P5 and M3 apply to model textures.
6. Next task: should a later task have the Software Engineer build and render the Beggar in Unreal on your PC?

STATUS: done
OUTPUTS: work/T001/packets/s012-packet.md, work/T001/world/assembly_note.md, work/T001/world/beggar_placement.md, work/T001/world/beggar_placement.json, work/T001/qa/s012_results.csv, work/T001/qa/s012_report.md
ISSUES: see Decisions needed; Narrative and Systems housekeeping is pending; Unreal NOT RUN.
