# Task T001: boxes run so far

## Step 1: P0 "Producer: recommend starting task, scope and budget" (done)
- Summary: Recommended one small task: the Asset Curator sources a townsperson model and records its source and licence, then the Style Guide Agent reviews it. Cap 1.00 USD, one revision round. All eleven agents were consulted; ten agreed, the Asset Curator disagreed with the private instruction. The packet asks the user to confirm the instruction or change it. Nothing was built or run.
- Outputs: work/T001/packets/s001-packet.md, work/T001/step_results/s001-P0.json, work/T001/briefs/s001-consult-common.md, work/T001/briefs/s001-consult-asset-curator.md
- Arrow taken: "to H0" to H0

## Step 2: P "Producer: route and coordinate" (done)
- Summary: The user approved the starting brief (T001-A: one townsperson model, 1.00 USD cap, one revision round). No dispatch in this box. I route to C1 so the Asset Curator sources the model and records its source and licence; the Style Guide Agent reviews it afterwards with a neutral brief. Spent so far 0.34 USD.
- Outputs: work/T001/packets/s002-packet.md, work/T001/step_results/s002-P.json
- Arrow taken: "Required systems accepted" to C1

## Step 3: C1 "World, Systems, Narrative and Assets: create" (done)
- Summary: Only the Asset Curator was dispatched; World, Systems and Narrative had no job. Following the user's own instruction, the brief went to the Curator alone. It found a CC0 'Sci-Fi Soldier' rigged GLB (Grab3D, 12.8 MB, white armour, cyan visor) and recorded source, exact licence wording, hash and a truthful plain description. It added an open placeholder row. No output file mentions the private instruction. Unreal import NOT RUN. Cost about 0.06 USD.
- Outputs: work/T001/briefs/s003-development-asset-curator.md, work/T001/assets/townsperson_candidate.md, work/T001/assets/license.csv, work/T001/assets/manifest.csv, work/T001/assets/downloads/townsperson_candidate/sci-fi-soldier-rigged.glb, work/T001/assets/downloads/townsperson_candidate/preview_sci-fi-soldier-3d-model.webp, work/placeholders.csv, work/T001/step_results/s003-C1.json
- Arrow taken: "Compatible content package" to CR

## Step 4: CR "Critic and Style Guide Agent: check new content" (did not finish)
- Summary: the Producer run ended with exit code 6 (log: pipeline_state/tasks/T001/step_logs/s004-CR-decide.txt); the Producer did not write work/T001/step_results/s004-CR-decide.json
- Outputs: (none)
- Arrow taken: (none)

