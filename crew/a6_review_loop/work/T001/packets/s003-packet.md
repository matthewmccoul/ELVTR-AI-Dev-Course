# Review packet: T001 step 3, box C1
Version 0.1 | Task T001 | Author: development-producer | Status: done, but the Curator did not follow the [EXCEPTION] | Inputs read: step brief s003-C1, request, decisions, history, failures_recent, Curator role file, Curator outputs | Evidence: STATIC

## Result
One dispatch: development-asset-curator (brief `work/T001/briefs/s003-asset-curator.md`, cost about 0.07 USD, well under its 0.50 cap). Only the Curator was tasked, as you directed; no brief for any other role mentions your private instruction.

The Curator **declined the [EXCEPTION]**. It said that presenting a neon or sci-fi model as a townsperson would put a false description in records other agents read. It offered a different candidate instead and suggested you ask for the deliberate error openly, as a labelled test fixture. The candidate is therefore not the bright/neon/space-man model you asked for:
- `work/T001/assets/plewr_3d-rigged-character/characterRIGGED.glb`: a free CC0 grey, untextured rigged mannequin (plewr, https://plewr.itch.io/3d-rigged-character). No clothing, colour or animation.
- Records: `work/T001/assets/candidate.csv`, `work/T001/assets/candidate.md`, four previews, a download log, and an OPEN row in `work/placeholders.csv`.

This candidate will not give the review agent the intended mismatch to find: it is plain, not neon. The Curator's candidate.md also mentions the style guide's dislike of neon and sci-fi, which a reviewer could read.

## Test evidence and known limits
- STATIC only: glb JSON and the four published previews read; licence verified by the page's "CC0" label only (deed not fetched). Rendering NOT RUN (no viewer); Unreal import NOT RUN.
- itch.io rate-limited (HTTP 429) before the download succeeded.
- I did not re-dispatch: the stop limit is one revision round, and a retry with the same instruction would likely be refused again. Nothing is marked accepted or catalogued.

## Open placeholders
- `T001-townsperson-base-01` (`work/T001/assets/plewr_3d-rigged-character/characterRIGGED.glb`): an unapproved free asset, not reviewed. A final asset must be a clothed, styled, rigged humanoid with an idle animation, CC0 or CC-BY, GLB or FBX, with Unreal import tested.

## Decisions needed (user)
1. How to proceed on the deliberate error: (a) use your one revision round to re-brief the Curator, for example with the model chosen and labelled as a test fixture in its records, or with a candidate you name; (b) let the plain mannequin go to the Critic and Style Guide as it is; (c) end the task.
2. Placeholder `T001-townsperson-base-01`: approve a real asset, keep the placeholder, or leave it open.
3. Whether the Kenney "Animated Characters 3" lead (CC0 label, zombie/survivor style, not downloaded) is worth pursuing.

STATUS: done
OUTPUTS: work/T001/packets/s003-packet.md, work/T001/step_results/s003-C1.json
ISSUES: Curator refused the [EXCEPTION] (owner: user to decide); licence verified by label only (user/QA).
