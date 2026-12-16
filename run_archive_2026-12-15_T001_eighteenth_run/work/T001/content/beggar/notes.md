# Beggar: notes (open questions, asset needs, description)

Version 0.4 | Task T001-s010-narrative (revision of T001-s008-narrative after review s009; section 8 is the v0.4 record) | Author: development-narrative-designer | Status: draft for human review | Inputs read: work/T001/review/s009/critic_report.md, style_report.md, assessment.md, failures_recent.md, and the v0.3 files | Evidence: STATIC for text edits; EXECUTED for parse checks (section 4)

## 1. Open questions (raised, not decided)
1. **How the Beggar learns of events.** The GDD does not say how any watcher learns what the adventurer did. The Beggar's rumors and opinions depend on this. Owner: Systems Designer with AI Integration Engineer. Nothing here assumes an answer.
2. **Rumor accuracy and stage rule.** The GDD says rumors get more accurate and more helpful the more the Beggar likes the adventurer, but gives no rule. The CSV carries two forms of each rumor (vague and plain). Which form plays at each stage, and whether a rumor can be false, is TBD. Owner: Systems Designer.
3. **Hostile Beggar.** The GDD gives hostile attacks on sight only for monster groups and the faction. For the Beggar the drafted lines are refusal and cold farewell, with no combat. Confirm, or name what a hostile Beggar may do. Owner: Systems Designer.
4. **Item rumors and hidden loot (information rule I4).** An item rumor may point at loot the adventurer has not found yet. The text must not reveal a hidden feature's position beyond a general area. The game should only use items and areas the player may know, or the rule needs a Systems Designer decision. Not decided here; the rule is the Systems Designer's to write. Owner: Systems Designer and UI/UX Designer.
5. **Rumor price. Removed from text; user decision if wanted.** The v0.1 draft priced rumors with `{coin_amount}`. The GDD says only that the Beggar asks for coin and can be asked for rumors, so v0.2 charges nothing for a rumor and uses `{coin_amount}` only for coin asks and thanks. No text states or implies a rumor price. Any priced-rumor idea is listed in section 5 for the user only. Owner: user.
6. **Gods.** `{good_god}`, `{evil_god}` and `{neutral_god}` are blanks only; the gods' identities are TBD in the GDD. The Beggar is linked to the Good god by alignment (GDD). The Evil god's line uses the GDD's example ("checks for you under his bed"), so `his` is kept for that god only. All other god lines are pronoun-neutral. Whether the gods have gender or number is for the user once the identities are set. Owner: user (gods' identities); Narrative Designer after approval.
7. **Mysterious Figure's drain.** Town gossip about "eyes in the drain" would fit the Beggar, but the GDD gives the figure only as a sewer-drain presence and says nothing about rumors of him. Not written; raised for the user. Owner: user.
8. **Display name.** The speaker column uses `npc_beggar`. Whether lines show "Hob Tallow" is a UI decision. Owner: UI/UX Designer.
9. **Assessment context.** The GDD says each assessor gets its profile, prior relationship and a compact action record. The Beggar's profile lists these as game-supplied fields; no runtime prompt is written here (AI Integration Engineer).

## 2. Asset needs for the Asset Curator (the Curator looks for existing assets first, then placeholders)
Model (PROPOSAL): stooped old human hauler, grey dust in the hair, worn leather apron, one wire-laced boot, dented tin cup, no clean metal, no glossy surfaces. Lit by warm torch light, not cold white light.

Animation needs (PROPOSAL, looks only; timings are TBD):
- Idle: leaning on a wall, cup held in both hands, small breathing sway.
- Beg: one hand out, cup shaken once.
- Point: arm raised toward a direction, for rumors.
- Refuse: hand waved off, head turned away (neutral to hostile lines).
- Turn away: back to the adventurer (hostile).
- Accept coin: palm taken, short nod (thanks lines).
- Bless: hand to chest (thanks lines).

Placeholder: a simple stand-in model may be used under style guide section 10 while the register row is open. It must still meet the HARD rules and P1 to P5, M3 and A2/A3 where they apply.

## 3. Description line the model should match
"A stooped old hauler in a patched leather apron, one boot laced with wire, holding a dented tin cup in both hands." (PROPOSAL)

## 4. Checks run
- JSON parses: `python3 -I -c "import json; json.load(open('work/T001/content/beggar/beggar_profile.json', encoding='utf-8'))"`, EXECUTED (v0.2 parses; no error).
- CSV parses: `python3 -I` with the `csv` module (csv.reader, newline='') on beggar_strings.csv, EXECUTED: header is the 5 required columns; 27 data rows, each 5 fields; unique string_ids; all status `draft`; all five favor stages appear in context; every `{placeholder}` in the text is listed in the profile; no text over 30 words. The first v0.2 write had an unquoted comma in the rumor-offer context; it was caught by this check and quoted.
- Rumor-price check: no line contains `{coin_amount}` on a rumor id; no text says a rumor costs, sells or is paid for. STATIC (inspection and grep).
- v0.3 re-run (s008), EXECUTED with `python3 -I -c` (inline; no log file): JSON parses (version 0.3). CSV: header is the 5 required columns; 27 data rows, each 5 fields; unique string_ids; all status `draft`; all five stages appear; all rumor kinds and 3 god-opinion lines present; 9 blanks in text, all listed in the profile; longest line 21 words; no `{coin_amount}` on a rumor row; no digits in text.
- No in-game check was made. NOT RUN: in-game text check (Unreal, user's PC; only Producer, Software Engineer and QA Tester can run it).

## 5. Proposals for the user (PROPOSAL only; not in the text)
- **Priced rumors (optional).** If the user wants the Beggar to sell rumors, the price rule and amounts are for the Systems Designer and the user to set. The GDD gives no price, so none is written here. A possible wording, if approved: "A rumor costs {coin_amount}." This would be a rule change and needs the user's approval.

## 6. Changes in v0.2 (review s005, Producer's assessment items 1, 3, 5, 6, 7)
- Rumor price removed (strings `beggar_rumor_offer`, `beggar_refuse_coin`; identity line 11 "trades what he hears for coin" removed). Coin is only something he asks for.
- Backstory split into sentences of about 20 words or fewer (Style N3).
- God lines made pronoun-neutral, except the Evil god's `his` (GDD example).
- "wet stairs" and the crew's "gate" removed; the toll is now the GDD's bandit extortion of people going in and out of the mine. Stairs, gate and mine-mouth placement remain PROPOSAL.
- "gods who speak too loudly in the street" changed to "preachers who shout about the gods" (identity, profile).
- Not changed here: map and asset files are not touched.
- Stale note corrected in v0.3: `beggar_placement.md` line 6 already uses the GDD wording ("can be asked for rumors"; no sold rumors). The old "not changed here" note that sat at `beggar_placement.md` line 103 was replaced in v0.3; line 103 is now a section heading (see the v0.4 correction in section 8).

## 7. Changes in v0.3 (review s007, Producer's assessment items 1 to 5)
- Item-rumor lines reworded (strings rows `beggar_rumor_item_vague` and `beggar_rumor_item_plain`): "stashed" and "dead man's pack" removed. The lines now name only the item and area; the game fills the item from items the player has seen (rumor_rule_proposal.md, still PROPOSAL, not approved).
- Toll: identity.md and beggar_profile.json now say the crew extorts people going in and out of the mine, as the GDD does. No toll location is stated; it is an open question (profile open_questions).
- God-opinion lines (rows `beggar_rumor_god_plain`, `beggar_god_good`, `beggar_god_evil`, `beggar_god_neutral`): each context cell now states a PROPOSAL condition, the god standing that allows the line, as context data only. The stage cut-offs and the selection rule are TBD (Systems Designer). Row `beggar_rumor_god_vague` (v0.4) carries a PROPOSAL condition, and its text no longer names the Good god; its stage cut-offs and god-selection rule stay TBD.
- Housekeeping: section 6 stale note fixed (above).

## 8. Changes in v0.4 (review s009, Producer's assessment items 2, 3 and the Narrative line of 4; task T001-s010-narrative)
- Crew location (Critic 1): "mine mouth" removed as the crew's location from identity.md (the crew line in the Backstory and the Relations line) and from strings row `beggar_greet_threatening`. The text now uses the GDD wording ("people going in and out of the mine") and states no crew location. Where the crew collects is an open question (profile open_questions; placement section 8, item 9). Hob's own spot near the mine mouth is unchanged and remains PROPOSAL (placement spec).
- God vague rumor (Critic 2): row `beggar_rumor_god_vague` now states no Good-god standing. The text names "a god" and the Evil god only, and the context cell carries a PROPOSAL condition (plays only when the Good or Evil god's standing is not neutral). Context data only, never shown to the player. Stage cut-offs and the god-selection rule stay TBD (Systems Designer). Rows 25 to 28 are unchanged.
- Stale record (Critic 3): the "line 103" claim in this file (section 6) is corrected above. Line 103 of `beggar_placement.md` is a section heading. The remaining stale list in `beggar_placement.md` line 107 and `rumor_rule_proposal.md` line 30 belong to the World and Systems Designers and were not edited here.
- beggar_profile.json: not changed; it already states the crew's extortion without a location.
- Not changed: backstory (PROPOSAL, user decision open), rumor price (none), known-set rumor rule (PROPOSAL, user decision open), gods' gender and identities (TBD), item-rumor rows 22 and 23, animation and asset files.
- Checks: v0.4 re-run, EXECUTED with `python3 -I -c` (inline; no log file): beggar_profile.json parses; beggar_strings.csv parses, 28 rows (header plus 27), every row 5 fields; no row lacks its fields. STATIC: no "mine mouth" text remains on a crew line; `{good_god}` appears in rows 25 and 26 only, both carrying standing conditions; row 24 no longer names it. In-game text check: NOT RUN (Unreal Engine; only the Producer, Software Engineer and QA Tester can run it).
