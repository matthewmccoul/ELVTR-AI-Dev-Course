Version: 1 | Task: T001 | Step: 3 (box P) | Author: Producer | Status: done (routing) | Inputs read: request.md, decisions.md, roster.md, next_engaged/s002-02-NEXT.md, step brief s003-P | Evidence: STATIC

# Routing: the Beggar goes to C1

## Result
The user approved the starting brief ("engage approved brief, no Meshy"). I route to **C1** ("Required systems accepted"): Narrative Designer and Asset Curator work in parallel on the Beggar. No dispatch in this box.

## Binding terms for C1 (from the user's words)
- Townsperson: the Beggar (approved brief; no other NPC named).
- **No Meshy.** The Asset Curator may use only the project's own 3D character pipeline for generation. It must not use Meshy or the user's Meshy account or credits.
- Model is either an acceptable premade model, or a generated model accepted as the real final Beggar. A generated model is NOT a placeholder: no row in `work/placeholders.csv`, no "stand-in" or "temporary" labels. No premade model is acceptable as a placeholder.
- Scope unchanged: identity, lines (5 favor stages), `.glb` with skin and looping idle, previews, manifest and licence CSV. No portrait and no Unreal import (the default "no" stands; the user did not ask for either).
- One revision round; budget 12.89 USD (approved; 0.75 spent before this step). Failed generation is reported, not retried endlessly.
- Outputs under `work/T001/beggar/`.

## Open placeholders
None open. None is to be created for the Beggar's model.

## Test evidence and known limits
Nothing built yet. Later checks: CR (Critic and Style Guide), C2 (QA static only). In-engine playback NOT RUN.

## Decisions needed
None now. The user's reply did not address the portrait or Unreal import, so I treat both as out of scope (default no).
