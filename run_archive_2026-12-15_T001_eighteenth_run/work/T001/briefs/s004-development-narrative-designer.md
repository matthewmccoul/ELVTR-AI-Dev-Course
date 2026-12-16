# Brief s004 for development-narrative-designer: the Beggar (task T001)
Version 1 | Task T001 | Author: Producer | Evidence label expected: STATIC / EXECUTED for validation runs

## Goal (the user's words, request.md): "Make a townsperson. it should have dialog, a model, animation, a name, a simple backstory related to the game, etc."
The user chose the Beggar (GDD AI NPC, loosely Good). User notes (decisions.md): write whatever similar content the beggar needs; no UI/UX spec; look for assets first (that is the Asset Curator's job, not yours).

## Read first
- `pipeline_state/tasks/T001/request.md`: the user's request.
- `pipeline_state/tasks/T001/decisions.md`: the user's decisions.
- `pipeline_state/tasks/T001/failures_recent.md`: recent failure log (empty now).
- `work/inputs/style_guide.md`: the style guide; dialogue and voice must fit it.
- `work/inputs/references/` (gdd_identity_passages.md, information_rules.md, old_module_blurbs.md, earthsea_passages.md, ui_description.md as tone and information-rule guides).
- `work/inputs/retired_rules.md`: retired rules; do not use them.
- `work/lore.md`: accepted lore (empty); the GDD is your only canon.
- GDD parts named in your role file (Beggar line under "Watchers and Town Characters"; "Assessment Consequences"; favor stages).

## Outputs (exact paths)
1. `work/T001/content/beggar/identity.md`: name, short backstory tied to the demo premise (remote mining town, newcomers arriving; no full-game reveals), voice notes, values, likes/dislikes in text, 1 short description line.
2. `work/T001/content/beggar/beggar_profile.json`: watcher profile per your role file (id `npc_beggar`, kind npc, alignment loosely Good, values, voice, likes/dislikes as text without numbers, allowed knowledge, forbidden revelations).
3. `work/T001/content/beggar/beggar_strings.csv`: columns string_id, speaker, context, text, status. At least 15 lines covering all five favor stages (hostile, threatening, neutral, friendly, allied), asking for coin, thanks, farewell, and at least 3 rumor kinds (monster location, item location, standing with the gods) where rumor lines get more accurate and helpful at higher stages, plus at least 2 lines reflecting a god's opinion (GDD example style, blank for god name). Use only `{placeholders}` for game-state values; no hard-coded prices, numbers or names of items. Status column: `draft`.
4. `work/T001/content/beggar/beggar_style_row_proposal.md`: a proposed style-guide row for the Beggar (PROPOSAL for the user to apply; do not edit style_guide.md).
5. `work/T001/content/beggar/notes.md`: open questions (for example how the beggar learns of events is unspecified in the GDD: raise, do not invent), idle/talk animation needs for the Asset Curator, and a description line the model should match (appearance suggestions, PROPOSAL).

## Acceptance criteria
- JSON parses; CSV parses with consistent columns and unique string_ids (check with `python3`, EXECUTED, report the command).
- Every placeholder appears as `{name}`; no mechanics, numbers, formulas or thresholds invented; GDD TBDs stay TBD.
- Names the gods only as `{good_god}`, `{neutral_god}`, `{evil_god}` style blanks (identities are TBD).
- No contradiction of the GDD premise; demo-surface lore only.

## Dependencies, allowance, stop limit
None upstream. Token allowance about 40,000. Stop limit: one revision round; at the bound stop, preserve work, report a blocker. Spending cap 2.00 USD per run (program-set).

End with STATUS, OUTPUTS, ISSUES.
