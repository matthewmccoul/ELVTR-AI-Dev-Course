Read check: 08_Final_GDD_Extracted.txt (829 lines); work/lore.md (3 lines); work/T001/content/beggar/identity.md (50); work/T001/content/beggar/beggar_profile.json (82); work/T001/content/beggar/beggar_strings.csv (28); work/T001/content/beggar/beggar_style_row_proposal.md (13); work/T001/content/beggar/notes.md (36); work/T001/assets/beggar/manifest.csv (5); work/T001/assets/beggar/license.csv (11); work/T001/assets/beggar/notes.md (55); work/T001/world/beggar_placement.md (90); work/T001/world/beggar_placement.json (109); work/placeholders.csv (3). Briefs s004-* were not opened (their content is reflected in the files above).

# Critic report

Version 2 (quotes corrected) | Task T001 | Role: development-critic | Status: done | Evidence: STATIC | Brief: work/T001/review_briefs/s005-critic.md

Lore: work/lore.md says "Accepted content only. Empty until the user accepts a package. The GDD is separate." (work/lore.md:3). There is no accepted lore, so nothing can contradict it. All findings are against the GDD.

Checked and found consistent (no finding):
- Role and alignment: "AI NPC, loosely Good; asks for coin; gives rumors" (work/T001/world/beggar_placement.json:15) matches "Asks for coin and can be asked for rumors, chosen at random, such as where" (08_Final_GDD_Extracted.txt:352). The profile (work/T001/content/beggar/beggar_profile.json:9) also carries "gives rumors".
- Full-game dwarf story: identity.md forbids it ("Anything about the makers of the mine or the fate of the dwarves" (work/T001/content/beggar/identity.md:42)). No string mentions dwarves or makers.
- The Mysterious Figure is not mentioned in any string (work/T001/content/beggar/notes.md:12 says the drain rumor was not written).
- Gods stay as blanks `{good_god}`, `{evil_god}`, `{neutral_god}`, consistent with "Their identities are to be developed by the AI" (08_Final_GDD_Extracted.txt:362).
- Strings use no scores, stages or digits.
- Every placeholder in the CSV appears in the profile `placeholders` list.
- Name "Hob Tallow" and ID `npc_beggar` are the same in identity.md, the profile and beggar_placement.json. The CSV has 27 data rows, matching the "27 draft rows" in beggar_placement.md.
- Approval claims: every file is marked PROPOSAL or draft; none claims approval.
- Placeholder rows: BEG-MDL-001 and BEG-ANM-001 read the same in manifest.csv:2-3 and placeholders.csv:2-3 (`unapproved-free`, open). Both say "not a beggar" or equivalent.

## Findings

1. MAJOR: the Beggar sells rumors for coin, and the GDD does not say this.
   - New content: "A rumor costs {coin_amount}. Most are worth it, a few are worth more." (work/T001/content/beggar/beggar_strings.csv:19). Also "He asks for coin and sells rumors." (work/T001/world/beggar_placement.md:6). Also "trades what he hears" (work/T001/content/beggar/identity.md:11). The refusal line "coin offered is not enough or is refused" (work/T001/content/beggar/beggar_strings.csv:13) implies a payment threshold.
   - GDD: "Asks for coin and can be asked for rumors, chosen at random, such as where" (08_Final_GDD_Extracted.txt:352). Contrast "For gold, the seer has a chance to tell the adventurer" (08_Final_GDD_Extracted.txt:367): only the seer is priced.
   - Why: the GDD has the Beggar ask for coin and also be asked for rumors. It does not tie the two together and gives no rumor price or threshold. The content settles it as a priced transaction. The author lists the price as an open question (work/T001/content/beggar/notes.md:10), but the string and spec text state it as fact. It also overlaps the seer's paid role.
   - Mentions checked: GDD lines 352-354 (Beggar), 367 (Seer, "For gold"), 381-382 (NPC dialogue example), the revision-table row that says rumors are "shown through demeanor, dialogue, the beggar, and the seer". None says the Beggar charges for rumors or that coin buys rumors.
   - Context checked: GDD lines 349-356 and 365-369 (Watchers and Town Characters); 379-383 (Assessment Consequences). No provisional marker covers a beggar rumor price. The GDD price TBDs are for the shop, healer and revival only.

2. MINOR: the three gods get fixed pronouns, although their identities are TBD.
   - New content: "They say {evil_god} checks for you under his bed at night, {player_name}. Don't ask me how they know." (work/T001/content/beggar/beggar_strings.csv:27). Also "{neutral_god} keeps its own counsel." is the start of the Neutral god line (work/T001/content/beggar/beggar_strings.csv:28). Also "As for {good_god}, don't count on them to speak for you." (work/T001/content/beggar/beggar_strings.csv:25).
   - GDD: "Their identities are to be developed by the AI" (08_Final_GDD_Extracted.txt:362). The evil god's "his" follows the GDD example "They say ____ checks for you under his bed at night." (08_Final_GDD_Extracted.txt:382).
   - Why: "his" comes from the GDD; "its" for the Neutral god and "them" for the Good god are new and differ from each other. work/T001/content/beggar/notes.md:11 flags only the Evil god's "his".
   - Mentions checked: GDD lines 362 (gods' identities), 381-382. Nothing settles gender or number for the gods.

3. MINOR: the manifest describes the stand-in model and idle clip more firmly than the licence record supports.
   - New content: "Beggar idle (breathing sway); PLACEHOLDER: Kenney CC0 idle clip for the stand-in rig" (work/T001/assets/beggar/manifest.csv:3). Also "PLACEHOLDER stand-in: Kenney CC0 survivor-type rigged model (not a beggar, cartoon style)" (work/T001/assets/beggar/manifest.csv:2).
   - Conflicting record: the licence record says "not verified" for which skin PNG the FBX uses (work/T001/assets/beggar/license.csv:6), and "not played" for the idle clip (work/T001/assets/beggar/license.csv:7). The placeholder row says "not viewed in any viewer" (work/placeholders.csv:3), so that file is honest.
   - Why: the manifest calls the clip "breathing sway", but no source says it was seen. Only the manifest overstates; the manifest does mark both rows `placeholder`.
   - Mentions checked: manifest.csv:2-3, license.csv:6-7, placeholders.csv:2-3, work/T001/assets/beggar/notes.md:28 and :29 (NOT RUN lines). None says the clip sways.

4. MINOR: strings imply dungeon and crew details that no source states.
   - New content: "Mind the wet stairs down, {player_name}. The dark there doesn't forgive." (work/T001/content/beggar/beggar_strings.csv:16). Also "Coin for my corner, {player_name}. Pay it here, or pay the crew at the gate." (work/T001/content/beggar/beggar_strings.csv:7). Also "The crew's counting heads." (work/T001/content/beggar/beggar_strings.csv:3).
   - GDD: "The bandit boss guards the descent and starts at threatening, demanding a toll" (08_Final_GDD_Extracted.txt:385). The bandits "have taken to extorting people going in and out of the" mine (08_Final_GDD_Extracted.txt:364).
   - Why: "wet stairs" is a dungeon layout fact not in the GDD. The GDD puts the toll at the boss's descent; line 7 puts a crew toll at a gate, and has the Beggar collecting coin as if for the crew. This is flavour, and not yet settled.
   - Mentions checked: GDD lines 364-366 (bandits extort people going in and out), 385-386 (boss toll). No line puts a toll at a town gate or describes the stairs.
   - Context checked: work/T001/world/beggar_placement.md labels the mine gate path and mine mouth PROPOSAL, so the gate is provisional. This keeps the finding MINOR.

## Backstory note (no finding)
identity.md:11 invents surface town history (shaft crew, claim owners, a brother, "the fall"). It adds only town-level events, says nothing about the makers, and is labelled PROPOSAL (work/T001/content/beggar/identity.md:3). It is not a contradiction. The user decides whether to accept it as lore.

## Verdict
Verdict: CONTRADICTIONS (one MAJOR finding, number 1: the Beggar's paid rumors are not in the GDD). No BLOCKING findings, and no lore exists to contradict.

STATUS: needs-revision
OUTPUTS: work/T001/review/s005/critic_report.md
ISSUES:
- Question for the Producer to put to the user: should the Beggar charge coin for rumors? The GDD says he asks for coin and can be asked for rumors, and says nothing more. Only the seer is priced.
- Pronouns and gender for the three gods remain undecided because the identities are TBD.
- I did not run orchestration/verify_quotes.py; quotes were corrected by hand against grep output (STATIC).
