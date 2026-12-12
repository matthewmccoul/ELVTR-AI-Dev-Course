Version 0.1 | Task T001, step s004 (box CR, decide) | Author: development-producer | Status: done | Evidence: STATIC (read of both reports; nothing run)

Reports read in full:
- `work/T001/review/s004/critic_report.md` (verdict CONSISTENT)
- `work/T001/review/s004/style_report.md` (verdict revise)

Subject: candidate `work/T001/assets/plewr_3d-rigged-character/characterRIGGED.glb`, a plain grey rigged mannequin offered for open placeholder row `T001-townsperson-base-01`.

## What each reviewer found
- **Critic:** no blocking or major findings. Three minor open questions: (1) "townsperson" maps to no GDD character, and the Mysterious Figure is not a humanoid body anyway; (2) itch.io is not Humble Bundle or Bundlefoundry, but the GDD says "primarily", so it is no contradiction; (3) CC0 is verified by label only (disclosed). The Critic could not read the s003 brief and lore is empty, so it checked against the GDD only.
- **Style Guide Agent:** verdict revise, score 75 on a thin basis (three scored rules). The model has no clothing, face, colour or material. P2 and P5 pass by absence. M3 is partial (reads as clay or toy). P1 (HARD) could not be checked. M1, M2, M4, M5 and A1 are waived because the placeholder row is open. It contrasts the model with the approved references, which show clothed, coloured, characterful figures.

## Overlap and conflict
- Overlap: both say the model is a plain, unstyled grey mannequin, is not a finished townsperson, and has no claim of approval. Both call the licence and import checks incomplete.
- Conflict: Critic accepts it as an open placeholder; Style says revise. This is mostly a difference in question, not a real dispute. The Critic checks GDD fit; Style checks style and lists what a final asset needs. The Style demands 1, 3 and 4 restate the register's own `needed_for_final` for the row, which a placeholder is allowed not to meet yet.
- The Critic's role question (finding 1) supports Style item 3: the intended role is undefined.

## How this round's conflicts are handled
The two reports are not in competition, and neither takes priority over the other on facts. The program's arrow is fixed (a review found problems). I read the Style items as a requirement list for the final asset, not as a failure of the placeholder. The Critic's questions on role and source are for the user, not for the content team to settle. Nothing here is approved or decided by me.

## What the content team must change, in priority order
1. **Asset Curator:** if the content goes back to you, find a candidate that meets the row's `needed_for_final`: a clothed, styled, rigged humanoid with a face and wear, an idle animation, CC0 or CC-BY, GLB or FBX. Palette must come from the guide's table (no pure white or black). Materials must read as cloth, leather, timber or rust-dark metal, not clean plastic. Alternatively, report that the mannequin stays only as a placeholder candidate for the user to decide; do not mark anything kept or replaced.
2. **Asset Curator:** supply base-colour values or an in-engine render so P1 (HARD) can be checked. Record what the licence page and CC0 text say, or state that they were not fetched.
3. **Asset Curator, with the user:** state which GDD role the model is for (shopkeeper, beggar, background townsperson, other). This is a question for the user in the next packet, not a Curator decision.
4. **Records:** note that itch.io is outside the GDD's named sources (the GDD says "primarily"), for the user to accept.
5. Do not change the register row status. Only the user's reply naming the asset can set `kept`.

## Carries forward
- The Critic's three minor points, as open questions for the user.
- Style's caution that the 75 score is not a measure of fit for a finished townsperson.

STATUS: done
OUTPUTS: work/T001/review/s004/assessment.md
ISSUES: (user) which GDD role the townsperson is for; whether itch.io is an acceptable source; whether to keep the mannequin as a placeholder or seek a styled model.
