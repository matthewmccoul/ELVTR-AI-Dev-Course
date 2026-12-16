Version 1 | Task T001 | Step 7 (box CR, round 2, decide) | Role: development-producer | Status: done | Evidence: STATIC (read both reports; nothing run)

Reports read:
- work/T001/review/s007/critic_report.md (development-critic, verdict CONSISTENT)
- work/T001/review/s007/style_report.md (development-style-guide, verdict revise, score 87, no HARD fail)

## What each found
**Critic.** All round 1 findings are fixed or partly fixed: the priced rumor is gone, the god pronouns are fixed, and the manifest no longer overstates the idle clip. No BLOCKING or MAJOR findings. There is no accepted lore, so only the GDD was checked. Four MINOR items remain:
1. A crew toll "at the mine mouth" is still in identity.md:31 and beggar_profile.json:34. beggar_placement.md:22 says that toll is not in the GDD.
2. The god-opinion lines (beggar_strings.csv:25 and :27) have no condition for when they may play.
3. Stale records: notes.md:48, rumor_rule_proposal.md:30 and beggar_placement.md:103 describe the old state of the files.
4. assets/beggar/notes.md describes the stand-in's colours two ways (lines 26 and 66).

**Style Guide.** The text rules pass (N1 to N6, I1 to I3 and I6). Two rules are partial, which is why the verdict is revise:
- I4: strings.csv lines 22-23 could point at hidden loot ("stashed"). They are safe only if the known-set rumor rule is approved and built. That rule is a PROPOSAL in rumor_rule_proposal.md.
- P5: the stand-in model's skin is unconfirmed, and the preview showed saturated red and cyan outside the palette.
It also lists the stale notes as housekeeping.

## Overlap and conflict
There is no real conflict. The verdicts differ only because the Style Guide holds new content to the guide strictly (I4 and P5 partial), while the Critic checks the GDD only. They overlap on the stale records (Critic 3, Style item 3) and on the open colour wording and skin (Critic 4, Style P5). The Critic's item 2 (god-line conditions) is the same concern as I4's reliance on a selection rule. Neither reviewer asks for a change the other forbids.

## Handling
- Fix everything the team can fix without a user decision. Items that need the user stay PROPOSAL and are listed as open questions, not forced.
- Priority between reviewers: the Style Guide's I4 and P5 first, because they decide the verdict. The Critic's items are cheap text fixes and go in the same pass.
- Both can be met together: reword lines 22-23 so they name only items the player has seen. That satisfies I4 without waiting for the rule's approval, and it keeps the rule as a proposal.

## What the content team must change, in priority order
1. **Narrative Designer (I4).** Reword beggar_strings.csv lines 22-23 to name only items the player has seen. Drop "stashed" from line 22. Keep the rumor-rule proposal as a PROPOSAL, not approved.
2. **Asset Curator (P5, Critic 4).** Confirm which skin the stand-in uses (the FBX names no texture). Recolour it to palette colours, or pick a replacement, or record the check that settles it. Reconcile the two colour descriptions in assets/beggar/notes.md and manifest.csv. Keep BEG-MDL-001 and BEG-ANM-001 `open`. If no render can be made, say so and leave P5 partial. Do not claim a pass.
3. **Narrative Designer and World Designer (Critic 1).** Make the toll consistent. Either reduce the "toll at the mine mouth" in identity.md:31 and beggar_profile.json:34 to the GDD's extortion of people going in and out, or keep the toll in the placement question list. Both files must say the same thing.
4. **Narrative Designer (Critic 2).** Add a condition to the god-opinion lines in beggar_strings.csv (lines 25 and 27). Each line should state which god standing allows it, as context data only, with no score or stage shown to the player. Do not invent the stage rule, which stays TBD.
5. **Narrative Designer and World Designer (housekeeping).** Update notes.md:48, rumor_rule_proposal.md:30 and beggar_placement.md:103 to match the current files.

## Not for the content team (carry to the user)
- Whether rumors may be priced (still unresolved; keep out of the text).
- Whether the known-set rumor rule, with its Seer boundary, is wanted.
- Whether the backstory (Hob Tallow, brother Dell) becomes lore.
- The gods' gender and number (TBD).
- The style row proposal.
- A scope note in the style guide for how P rules apply to model textures (a Style Guide proposal).
