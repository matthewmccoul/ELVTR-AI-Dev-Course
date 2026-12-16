Read check: 08_Final_GDD_Extracted.txt (829 lines); work/lore.md (3); work/T001/review/s007/critic_report.md (67); work/T001/review/s007/assessment.md (41); work/T001/content/beggar/identity.md (50); work/T001/content/beggar/beggar_profile.json (85); work/T001/content/beggar/beggar_strings.csv (28); work/T001/content/beggar/notes.md (56); work/T001/content/beggar/rumor_rule_proposal.md (31); work/T001/assets/beggar/manifest.csv (5); work/T001/assets/beggar/notes.md (88); work/T001/world/beggar_placement.md (108); work/T001/world/beggar_placement.json (122); work/placeholders.csv (3); skins_extracted/ listed only (survivorFemaleA.png, survivorMaleB.png, zombieA.png, zombieC.png; not opened). The three s008 role briefs were not opened; their content is reflected in the files above.

# Critic report

Version 1 | Task T001 | Step 9, box CR round 3 | Role: development-critic | Status: done | Evidence: STATIC (inspection only) | Brief: work/T001/review_briefs/s009-critic.md

Lore: "Accepted content only. Empty until the user accepts a package. The GDD is separate." (work/lore.md:3). There is no accepted lore, so nothing can contradict it. All checks are against the GDD.

## Round 2 findings: status
1. Crew toll at the mine mouth: **PARTLY FIXED**. The profile no longer places it: "the crew's extortion of people going in and out of the mine" (work/T001/content/beggar/beggar_profile.json:34). The profile lists it as open: "Where the crew collects its toll is not in the GDD" (work/T001/content/beggar/beggar_profile.json:81). Residue is in finding 1 below.
2. God-opinion lines without conditions: **FIXED, one residue**. Rows 25 to 28 now carry a PROPOSAL condition, for example "PROPOSAL condition: plays only when the Evil god's standing with this adventurer is hostile; context data only, never shown to the player; stage cut-offs TBD" (work/T001/content/beggar/beggar_strings.csv:27). Row 24 names its rule as TBD only (finding 2).
3. Stale records: **PARTLY FIXED**. The old claims are corrected, but new stale claims about a "line 103" appear (finding 3).
4. Colour wording in the asset notes: **FIXED**. The preview passage now reads "a red-skinned survivor (dark hair) in a white shirt with brown trousers" (work/T001/assets/beggar/notes.md:26) and agrees with "the saturated red skin, the cyan-blue shoes and the near-white shirts do not fit" (work/T001/assets/beggar/notes.md:66). The manifest agrees: "pack skins saturated red and salmon-orange, cyan-blue shoes, outside palette P5" (work/T001/assets/beggar/manifest.csv:2). The skin is UNCONFIRMED everywhere and both register rows stay `open` (work/placeholders.csv:2).

## Checked and consistent (no finding)
- Role and alignment: "AI NPC; asks for coin; can be asked for rumors; linked to the Good god by alignment." (work/T001/content/beggar/beggar_profile.json:9) matches "Asks for coin and can be asked for rumors, chosen at random, such as where" (08_Final_GDD_Extracted.txt:352). One of three NPCs; no other NPC is named.
- No rumor price: "Rumors are asked for, never sold: no rumor price is part of this profile." (work/T001/content/beggar/beggar_profile.json:9). The offer line is free: "Want the news from the mine, {player_name}? Ask away. I'll tell you what I've heard and how far to trust it." (work/T001/content/beggar/beggar_strings.csv:19). `{coin_amount}` appears only on coin asks and thanks (strings lines 8, 9, 10, 12). Mentions checked: GDD 352-354; notes.md:10 and :41, placement.md:67 and :84, placement.json:106, rumor_rule_proposal.md:11 and :28. None sets a price.
- Dwarf story: "Anything about the makers of the mine or the fate of the dwarves (full-game story, GDD: "The demo presents only the surface premise")." (work/T001/content/beggar/identity.md:42) is a prohibition. No string mentions dwarves or makers. The backstory is labelled "PROPOSAL, town-level only" (work/T001/content/beggar/identity.md:10).
- God lines: blanks only; the Evil line keeps the GDD's "his" (strings:27; GDD 381-382). Conditions are context data "never shown to the player"; strings show no score, stage or digit.
- Blanks are filled from game state and all are listed in the profile (profile:65-75).
- Name "Hob Tallow" and id `npc_beggar` agree in identity.md, profile and placement.json. "27 draft rows" (work/T001/world/beggar_placement.md:61) matches the 27 data rows.
- Proposals are labelled: "Status: PROPOSAL, for user review" (work/T001/content/beggar/rumor_rule_proposal.md:3). Nothing claims approval or "final". The Seer boundary is a PROPOSAL (rumor_rule_proposal.md:11).
- Placeholder rows are honest and agree with the manifest: "not a beggar, cartoon style" (work/T001/assets/beggar/manifest.csv:2), "idle clip (unverified: not played)" (work/T001/assets/beggar/manifest.csv:3) and "not viewed in any viewer" (work/placeholders.csv:3). The skins folder lists four PNGs, matching the four named in assets/beggar/notes.md:72.
- Hostile Beggar: refusal only (strings:2, :14); no combat invented, raised as a question (notes.md:8).
- Mysterious Figure: no string mentions him (notes.md:12).

## Findings (all MINOR; none is BLOCKING or MAJOR)

1. MINOR: the crew is still placed at the mine mouth in Narrative text, while the World spec says its location is an open question.
   - Content: "The crew at the mine mouth (faction)" (work/T001/content/beggar/identity.md:31); "The bandit crew there extorts people going in and out of the mine." (work/T001/content/beggar/identity.md:11), where "there" is the mine mouth; "Keep your purse shut at the mine mouth today. The crew's counting heads." (work/T001/content/beggar/beggar_strings.csv:3).
   - GDD and sibling file: "the bandits have taken to extorting people going in and out of the" (08_Final_GDD_Extracted.txt:364) gives no location. "Whether any toll is collected at the town walkway or the mine mouth is an open question, not a fact" (work/T001/world/beggar_placement.md:22).
   - Why: the files disagree on whether the crew is at the mine mouth. It is flavour, not a GDD contradiction. The coin-ask line is safe: "before the crew makes you pay on the way in" (work/T001/content/beggar/beggar_strings.csv:7).
   - Mentions checked: GDD 364-366 and 385-386; identity.md:11, :28, :31; profile:34, :81; strings:3, :7, :15; placement.md:12, :22, :83, :104. None settles a crew location.
   - Context checked: all of it is PROPOSAL (identity.md:3, placement.md:3), so it stays provisional.

2. MINOR: the vague god rumor carries no condition and states a Good-god standing.
   - Content: "Folk say {good_god} has been looking your way. Or maybe it was {evil_god}. Gods are hard to read." (work/T001/content/beggar/beggar_strings.csv:24).
   - GDD: "if the Evil god truly hates the adventurer, the beggar may say" (08_Final_GDD_Extracted.txt:381): god remarks follow real standing.
   - Why: rows 25-28 have conditions; row 24 can play whatever the standing. It is hedged ("Or maybe it was") and declared TBD, so not a contradiction.
   - Mentions checked: GDD 381-382; strings:24-28; notes.md:55; profile:82. None gives row 24 a condition.
   - Context checked: "Row `beggar_rumor_god_vague` names its rule as TBD" (work/T001/content/beggar/notes.md:55) declares the gap.

3. MINOR: records refer to a "line 103" note and an open Narrative fix list that no longer match the files.
   - Content: "Its line 103 still has an old "not changed here" note (Owner: World Designer)." (work/T001/content/beggar/rumor_rule_proposal.md:30). Same claim in work/T001/content/beggar/notes.md:50. Line 103 of the placement file is now a heading: "## 12. Revision record (v0.3, brief s008)" (work/T001/world/beggar_placement.md:103).
   - Also: "Still owned by the Narrative Designer, not changed here: the crew-toll residue in `beggar_strings.csv` line 7" (work/T001/world/beggar_placement.md:107), followed by the god-line conditions and item-rumor lines 22 and 23. Those strings were changed in v0.3 (conditions at lines 25-28; item lines reworded, notes.md:53), so the list is out of date. Line 106 of the same file says "identity.md v0.3 no longer states a toll location" and sits against identity.md:11 (finding 1).
   - Why: records say something untrue now. Not a GDD contradiction.
   - Mentions checked: notes.md:50, :53, :55; rumor_rule_proposal.md:30-31; placement.md:103-107.

## Questions for the user (not findings)
- Whether the Beggar may charge for rumors (still out of the text).
- Whether the known-set rumor rule and its Seer boundary are wanted.
- Whether the backstory (Hob Tallow, brother Dell) becomes lore.
- Gods' gender and number (TBD).

## Verdict
Verdict: CONSISTENT. No BLOCKING or MAJOR findings and no lore to contradict. Round 2: items 2 and 4 fixed, items 1 and 3 partly fixed (now findings 1 and 3), one residue from item 2 (finding 2). Accept from the critic's side; three MINOR items remain for the Producer to route. This is not an approval for the user.

STATUS: done
OUTPUTS: work/T001/review/s009/critic_report.md
ISSUES:
- Three MINOR items for routing (crew location wording, god-vague row condition, stale records).
- User decisions still open: priced rumors, rumor rule and Seer boundary, backstory as lore, gods' gender.
- Quotes copied by hand (STATIC).
