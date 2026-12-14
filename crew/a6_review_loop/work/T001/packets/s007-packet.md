Version 1 | Task T001 | Step s007 (box C1, third pass) | Role: development-producer | Status: blocked | Inputs read: request.md, decisions.md, history.md, failures_recent.md, work/T001/review/s006/assessment.md, work/T001/briefs/s005-asset-curator.md | Evidence: STATIC

# Review packet: townsperson, third C1 pass

## Result
No dispatch was made in this box. The approved revision bound for this task is 1 round, and it was used in s005. The s006 review (`work/T001/review/s006/assessment.md`) sent the work back with the same candidate (TP-001) and the same findings. Running the Curator again would go past the user-approved bound, so I stopped, as my rules require. All earlier work is preserved untouched under `work/T001/assets/townsperson/`.

## What a further round would ask of the Asset Curator (PROPOSAL, not started)
1. Download a muted medieval-fantasy townsperson (candidate lead TP-002: System G6, Modular RPG Characters, CC0) and give it its own open register row. Known obstacle: the pack is .7z/.blend and the Curator has only python3.
2. Report a rigged FBX/GLB, or state the format blocker plainly.
3. Supply pixel values or a render so P1 can be checked.
4. Quote the third field of the TP-001 manifest row (7 fields vs 6 headers) and correct the evidence labels in notes.md.
5. Keep TP-001 `open`.
Suggested bound: 1 more round, cap 0.50 USD, Haiku, about 60,000 tokens (about 0.01 USD at Haiku prices up to 100,000 tokens; 0.05 USD at the higher tier). Budget remaining: 8.82 - 2.87 = about 5.95 USD, well within the approved total.

## Test evidence and known limits
- STATIC only. No new files were produced or checked in this box.
- Last verdicts: Critic CONSISTENT (minor findings); Style Guide revise (P5 and M3 fail, P1 unchecked).
- The Curator cannot open .7z or .blend files; a usable replacement may be unreachable with the current tools.
- Unreal import is untested; no agent has an Unreal tool.

## Open placeholders
- `TP-001` (unapproved-free), `work/T001/assets/townsperson/files/oga_low_poly_spaceman/tinyspaceman.zip`. It is a placeholder because it is the only free candidate downloaded so far and it is a static, unrigged model. The final asset needs a rigged humanoid townsperson, CC0 or CC-BY, FBX or GLB, in a muted dark-fantasy style.

## Decisions needed
1. Extend the revision bound by one round for the Curator to pursue TP-002 or another lead? (yes / no)
2. If the .7z/.blend format stays a blocker: accept a different source, supply a converted file in `work/inputs/`, or stop with the placeholder?
3. TP-001: approve a real asset, keep the placeholder, or leave it open? (Left open unless you name it and say keep.)
4. Should 3D-character rules be added to the style guide (raised by the Style Guide earlier)?

STATUS: blocked
OUTPUTS: work/T001/packets/s007-packet.md, work/T001/step_results/s007-C1.json
ISSUES: Revision bound reached; needs the user to extend or stop. The Curator's tooling cannot open .7z/.blend (owner: user, for a tool or file).
