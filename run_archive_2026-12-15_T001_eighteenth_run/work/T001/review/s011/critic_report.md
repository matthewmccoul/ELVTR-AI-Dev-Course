Read check: 08_Final_GDD_Extracted.txt (829 lines; read in full via the session context, lines 74-79, 352-354 re-read); work/lore.md (3); work/T001/review/s009/critic_report.md (63); work/T001/review/s009/assessment.md (40); work/T001/content/beggar/identity.md (50); work/T001/content/beggar/beggar_strings.csv (28); work/T001/content/beggar/notes.md (64); work/T001/content/beggar/rumor_rule_proposal.md (33); work/T001/assets/beggar/manifest.csv (5); work/T001/assets/beggar/license.csv (11); work/T001/assets/beggar/notes.md (86); work/T001/world/beggar_placement.md (116); work/placeholders.csv (3). Not opened: the four s010 role briefs, beggar_profile.json, beggar_placement.json, skins_extracted PNGs (not in the review's file list or not needed; the JSON files are not named in the brief).

# Critic report

Version 1 | Task T001-s011-critic | Role: development-critic | Status: done | Step 11, box CR (round 4) | Evidence: STATIC (inspection only; quotes copied by hand) | Brief: work/T001/review_briefs/s011-critic.md

Lore: "Accepted content only. Empty until the user accepts a package. The GDD is separate." (work/lore.md:3). There is no accepted lore, so nothing can contradict it. All checks are against the GDD.

## Round 3 findings: status
1. "Mine mouth" crew placement: **FIXED** (one soft residue, finding 1 below). identity.md now reads "The crew (faction; where they collect is an open question, not stated here)" (work/T001/content/beggar/identity.md:31) and the backstory says "Hob has begged at the mine mouth ever since. The bandit crew extorts people going in and out of the mine." (work/T001/content/beggar/identity.md:11): "mine mouth" is now Hob's spot only, and the crew sentence has no "there". The greeting reads "Oh, it's you, {player_name}. Keep your purse shut today. The crew's counting heads." (work/T001/content/beggar/beggar_strings.csv:3), with no location. It now matches the World spec: "Whether any toll is collected at the town walkway or the mine mouth is an open question, not a fact" (work/T001/world/beggar_placement.md:22).
2. Row 24 without a condition: **FIXED**. "PROPOSAL condition: plays only when the Good god's or the Evil god's standing with this adventurer is not neutral" (work/T001/content/beggar/beggar_strings.csv:24). The text now names "a god": "Folk say a god has been looking your way. Or maybe it was {evil_god}. Gods are hard to read." (work/T001/content/beggar/beggar_strings.csv:24). It states no Good-god standing, and the condition is marked as context data only, never shown to the player.
3. Stale "line 103" and line 107 records: **PARTLY FIXED**.
   - The "line 103" claim is fixed in both places. rumor_rule_proposal.md now says "reworded without a line number" (work/T001/content/beggar/rumor_rule_proposal.md:33). notes.md says "line 103 is now a section heading" (work/T001/content/beggar/notes.md:50), which is true (work/T001/world/beggar_placement.md:103).
   - The old placement line 107 list (item-rumor lines, god-line conditions) is corrected: "Done in v0.3 (checked STATIC in `beggar_strings.csv`, v0.4 check)" (work/T001/world/beggar_placement.md:107).
   - New stale text remains (finding 2).

## Checked and consistent (no finding)
- Role and alignment: GDD "Beggar (AI NPC, loosely Good): Asks for coin and can be asked for rumors, chosen at random, such as where" (08_Final_GDD_Extracted.txt:352); identity.md:8 repeats it. One of three NPCs; no second NPC is named. Mysterious Figure: no string names him (notes.md:12).
- No rumor price. The offer line is free: "Want the news from the mine, {player_name}? Ask away. I'll tell you what I've heard and how far to trust it." (work/T001/content/beggar/beggar_strings.csv:19). `{coin_amount}` appears only on coin asks and thanks (strings lines 8, 9, 10, 12). Mentions checked: GDD 352-354; strings 7-13, 19; notes.md:10 and :41; rumor_rule_proposal.md:10 and :28; placement.md:67 and :84. None sets a price.
- Rumor accuracy with liking: the vague and plain forms exist for monster, item and god rumors (strings 20-25), and the GDD says "helpful the more the beggar likes the adventurer" (08_Final_GDD_Extracted.txt:354). Which form plays at which stage is TBD and labelled so (notes.md:7; rumor_rule_proposal.md:21).
- Dwarf story: "Anything about the makers of the mine or the fate of the dwarves" (work/T001/content/beggar/identity.md:42) is a prohibition, citing GDD "The demo presents only the" (08_Final_GDD_Extracted.txt:78). No string mentions dwarves or makers. The backstory is labelled "PROPOSAL, town-level only" (work/T001/content/beggar/identity.md:10) and says only that the shaft "broke into the old workings below", which fits the premise.
- God lines: GDD example "They say ____ checks for you under his bed at night." (08_Final_GDD_Extracted.txt:382) is matched in row 27, with `his` kept for the Evil god only. Rows 24-28 carry PROPOSAL conditions that are context data, "never shown to the player"; no string shows a score, stage or digit. Blanks `{good_god}`, `{evil_god}`, `{neutral_god}` leave god identities TBD.
- Blanks come from game state (`{player_name}`, `{coin_amount}`, `{monster_name}`, `{area_name}`, `{area_vague}`, `{item_name}`, god blanks), in line with the GDD's rule that the game fills the blanks. 27 data rows; "27 draft rows" (work/T001/world/beggar_placement.md:61) matches.
- Name "Hob Tallow" is the same in identity.md:6, placement and notes. Backstory (brother Dell) is a PROPOSAL, awaiting user approval (identity.md:3). Nothing claims approval or "final".
- Proposals labelled: "Status: PROPOSAL, for user review" (work/T001/content/beggar/rumor_rule_proposal.md:3). Seer boundary is item 6 of that PROPOSAL.
- Hostile Beggar: refusal only (strings 2, 14); no combat invented; raised as an open question (notes.md:8).
- Assets: manifest.csv, license.csv, assets notes.md and placeholders.csv agree on the file (characterMedium.fbx, idle.fbx), on CC0 and on "open" status. Manifest: "not a beggar, cartoon style" (work/T001/assets/beggar/manifest.csv:2); "idle clip (unverified: not played)" (work/T001/assets/beggar/manifest.csv:3); register: "not viewed in any viewer" (work/placeholders.csv:3). The grey-skin description (manifest:2, license.csv row 6, notes.md:74 and :80) is the same everywhere. The Preview.png description ("red-skinned survivor") describes the pack image, not the shipped FBX, and is labelled so (assets notes.md:26, :32). Licence rows 2-7 are CC0 with the same source, zip hash and date, and license.csv row 1 matches the manifest's file list. The four skin PNGs have no manifest rows, because none is used (notes.md:71).

## Findings (all MINOR; no BLOCKING or MAJOR)

1. MINOR: coin ask still ties the crew to the way in.
   - Content: "Coin for my corner, {player_name}. Spare some now, before the crew makes you pay on the way in." (work/T001/content/beggar/beggar_strings.csv:7).
   - GDD / sibling file: "the bandits have taken to extorting people going in and out of the" (08_Final_GDD_Extracted.txt:364) and "where they collect is an open question, not stated here" (work/T001/content/beggar/identity.md:31).
   - Why: the GDD says extortion happens to people going in and out, so "on the way in" does not contradict it and does not name a place. The line is the one the placement file still lists as "Critic finding 1" residue (work/T001/world/beggar_placement.md:108). Previous round judged it safe; I agree. Noted only so the Producer can close the record.
   - Mentions checked: strings 3, 7, 15; identity.md:11, :28, :31; placement.md:22, :83, :108. None puts the crew at a place.
   - Context checked: identity.md:3 and placement.md:3 mark the text PROPOSAL.

2. MINOR: placement record and Narrative/Systems notes are stale again.
   - Content: "In progress, not a done fact: the Narrative Designer is removing the "mine mouth" crew wording (step 10)." and "are not confirmed as finished" (work/T001/world/beggar_placement.md:108). identity.md v0.4 has now removed it (finding 1 of the round 3 status, above). Also: "The remaining stale list in `beggar_placement.md` line 107 and `rumor_rule_proposal.md` line 30 belong to the World and Systems Designers and were not edited here." (work/T001/content/beggar/notes.md:61) and "remaining stale revision-record lines are for the World Designer to update (Owner: World Designer)" (work/T001/content/beggar/rumor_rule_proposal.md:30). Both stale lists were fixed afterwards (placement.md:107; rumor_rule_proposal.md:33).
   - Also: "consistent with identity.md v0.3" (work/T001/world/beggar_placement.md:104) while identity.md is now version 0.4 (work/T001/content/beggar/identity.md:3).
   - Why: records describe work as open that is done. Not a GDD contradiction. Each is dated by its own revision record, so it reads as history, not as a false current claim, but a reader of line 108 would think the crew wording is unfinished.
   - Mentions checked: notes.md:50, :59-61; rumor_rule_proposal.md:30, :33; placement.md:104-108, :113-115.

3. MINOR: a project rule is attributed to the GDD.
   - Content: "(GDD information rule I4; Narrative notes item 4)" (work/T001/world/beggar_placement.md:72). The same file later says "(style guide I4)" (work/T001/world/beggar_placement.md:80).
   - GDD: no rule named "I4" or "information rule" appears anywhere in the GDD (search of "I4" and "information rule" in 08_Final_GDD_Extracted.txt returned 0 matches). The nearest GDD line is "Hidden features stay concealed until found." in Player Feedback.
   - Why: line 72 says the GDD contains a rule it does not name; the rule belongs to the project's style guide. The two lines of the same file disagree. Mentions checked: identity.md:44-47; notes.md:9; rumor_rule_proposal.md:3, :7; placement.md:72, :80.

4. MINOR: assets notes claim a P5 pass; the Producer asked for no pass claim without a render.
   - Content: "P5 (no saturated colours outside the table) passes for this file, on a measured palette check." (work/T001/assets/beggar/notes.md:75) and "P5 pass for this file" (work/T001/assets/beggar/manifest.csv:2). The same notes say the render is "NOT RUN - no viewer" (work/T001/assets/beggar/notes.md:68) and ask for a re-score: "The Style Guide should re-score P5 for the stand-in as shipped (section 12)." (work/T001/assets/beggar/notes.md:85).
   - Instruction: "Do not claim a pass without a render." (work/T001/review/s009/assessment.md:24).
   - Why: this is not a GDD or lore contradiction, so it is MINOR. The wording is hedged (measured palette, no render, Style Guide re-score pending) and both register rows stay `open` (work/placeholders.csv:2, :3). The pass is the curator's own claim, not a reviewer's score.
   - Mentions checked: manifest.csv:2; assets notes.md:68, :75, :85; placeholders.csv:2-3. The manifest's "measured s010" is not independently verifiable here (no log file, notes.md:68).

5. MINOR: the rumor proposal uses party wording for the demo.
   - Content: "items the party has seen in the open" (work/T001/content/beggar/rumor_rule_proposal.md:6).
   - GDD: "party-following and persistent-order systems are future full-game goals, not part of the single-adventurer demo" (08_Final_GDD_Extracted.txt:74).
   - Why: the demo has one active adventurer; map discovery is shared by all characters of a world, so the sentence's intent fits, but "party" is full-game wording. The rule is a PROPOSAL (rumor_rule_proposal.md:3). Mentions checked: rumor_rule_proposal.md:6-8; GDD "Shared world state" (Death and Persistent World State). Context: nothing resolves the word choice.

## Questions for the user (not findings; unchanged)
- Whether the Beggar may charge for rumors (text has no price).
- Whether the known-set rumor rule and its Seer boundary are wanted (rule 1 limits rumors to what the player already knows, which may make them less "helpful" than GDD line 354 suggests).
- Whether the backstory (Hob Tallow, brother Dell, claim owners) becomes lore.
- Gods' gender and number (TBD).

## Verdict
Verdict: CONSISTENT. No BLOCKING or MAJOR findings and no lore to contradict. Round 3: items 1 and 2 fixed, item 3 partly fixed (the "line 103" claim is gone; new stale text in finding 2). Five MINOR items for routing. Accept from the critic's side; this is not an approval for the user.

STATUS: done
OUTPUTS: work/T001/review/s011/critic_report.md
ISSUES:
- Five MINOR items (strings row 7 residue, stale placement and notes records, "GDD I4" attribution, P5 "pass" wording, "party" wording).
- User decisions still open: priced rumors, rumor rule and Seer boundary, backstory as lore, gods' gender.
- Quotes copied by hand; run orchestration/verify_quotes.py. Several quotes join text from one line only.
