# Brief s004 for development-world-designer: where the Beggar stands (task T001)
Version 1 | Task T001 | Author: Producer | Evidence label expected: STATIC (NOT RUN for any Unreal map work)

## Goal
Produce a placement spec for the Beggar (GDD AI NPC, loosely Good) in the one town. Split (PROPOSAL until the user approves): you design where and how the Beggar is placed and used in the town layout; the Software Engineer (a later task, not now) would build and wire it from your data. You hand the Software Engineer the spec and placement data; they hand you built maps and problems.

## Read first
- `pipeline_state/tasks/T001/request.md`: the user's request.
- `pipeline_state/tasks/T001/decisions.md`: the user's decisions (content only; no UI/UX spec).
- `pipeline_state/tasks/T001/failures_recent.md`: recent failure log (empty now).
- `work/inputs/style_guide.md`: style guide (mood of the town).
- `work/inputs/references/` (mordor_dungeon_rooms_sheet.png, materials_description.md, split_palette.md): look and mood references.
- GDD parts named in your role file ("Watchers and Town Characters", "Loot, Resources, and Town Services", "Scope of This Demo").

## Outputs (exact paths)
- `work/T001/world/beggar_placement.md`: town-side placement spec: suggested spot (for example near the shop or town entrance, a PROPOSAL), approach and interaction facing, idle behaviour (stationary, begging stance), a Mermaid diagram of the spot relative to shop, rest, healer, seer and character creation (town layout is not fixed in the GDD: mark everything PROPOSAL), conditions for appearance (always present in town; TBD otherwise), how rumors given by the Beggar relate to dungeon places by stable IDs (no invented rules; raise questions).
- `work/T001/world/beggar_placement.json`: placement data: stable id `npc_beggar`, spot id, facing, animation states needed (idle, talk), links to dialogue string table `work/T001/content/beggar/beggar_strings.csv` (may not exist yet; reference only by path).

## Acceptance criteria
- JSON parses (`python3`, EXECUTED, report command).
- No new mechanics; missing rules go to ISSUES as questions.
- Unreal map building stated `NOT RUN`.

## Dependencies, allowance, stop limit
No upstream dependency. Token allowance about 40,000. Stop limit: one revision round; at the bound stop, preserve work, report a blocker. Spending cap 2.00 USD per run (program-set).

End with STATUS, OUTPUTS, ISSUES.
