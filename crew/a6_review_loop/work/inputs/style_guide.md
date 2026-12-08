# Delve Deeper: Style Guide (v0.1 draft)

Task A6-001. Rules are written so an evaluator can mark each one pass, partial or fail. Rules marked **HARD** fail the whole candidate when broken, whatever the score.

Source of the values: GDD facts (cited as "GDD") and Producer decisions made on the user's instruction of this session ("Producer decision", revisable by the user at any time). Nothing here has been run against content yet. Hex values and font names are first choices, not tested in Unreal. Font and asset licences must be checked by the Asset Curator before use.

## 0. Identity in one paragraph
Delve Deeper is a dark pulp fantasy dungeon crawl: an old, worn, dwarven mine lit by torches, seen in first person, in the spirit of *Phantasy Star*, *Shining in the Darkness* and *Mordor: The Depths of Dejenol* (GDD). It is gritty and a little wry, never glossy, never gory for its own sake, never modern. "Even in the dark, someone is always watching" (GDD): the game hints at being watched through demeanor and dialogue, not through displays.

Dislikes (anti-references, used to reject candidates): glossy mobile-game UI; neon or sci-fi look; bright cartoon palette; modern slang and quippy humor; splatter-gore grimdark.

This identity is drawn from the GDD. Where the paragraph above is silent or unclear, the GDD's own descriptions decide, starting with the Executive Summary (Player experience, Reference games, High Concept, Premise).

## 1. Palette (P)
| Name | Hex | Use |
|---|---|---|
| Pit black | #14110F | Backgrounds, panel fill behind text |
| Deep umber | #2A211B | Panels, frames |
| Dungeon stone | #4A4540 | Borders, inactive elements, map fog |
| Bone | #D8CBB0 | Body text, icons |
| Torch amber | #E0A040 | Selection, interactive focus, highlights |
| Ember red | #A8381F | Danger, hostility, damage |
| Old gold | #C9A24A | Currency and loot |
| Rot green | #7FA05A | Evil, the Mysterious Figure, poison |
| Arcane teal | #4F8A78 | Magic and spells |

- **P1 (HARD):** no pure white (#FFFFFF) or pure black (#000000) anywhere in UI or text.
- P2: each screen uses at most six palette colors besides Bone text.
- P3: Torch amber is only for selection, focus and highlight, never for decoration.
- P4: Ember red appears only for danger, hostility or damage.
- P5: no saturated colors outside the table (no neon, no pastel).

## 2. Typography (T)
- Display: IM Fell English SC (open licence, to be confirmed). Body and UI: Alegreya Sans (open licence, to be confirmed).
- **T1 (HARD):** at most two typefaces in the game: the two above.
- T2: display face only for titles and headers of 24 px or more; body text at least 16 px at 1080p.
- T3: no all-caps body text; all caps only in short labels (about 3 words or fewer).
- T4: text is Bone on Pit black or Deep umber, with enough contrast to read at 1080p.

## 3. UI shape and layout (U)
Elements listed in the GDD: HUD (name, HP, mana, hotbar, inventory, stats), creature names and portraits, general condition and demeanor, minimap with fog of war, message log, dialogue boxes, menus, floating text, selection and targeting.
- U1: panels are Deep umber with a 2 px Dungeon stone border; corners square or chamfered, corner radius 4 px or less.
- U2: the selected target or control gets a 2 px Torch amber outline; nothing else uses that outline.
- U3: no gloss, glow, bevel highlights or gradient fills on controls; flat with subtle grain is allowed.
- U4: icons are single-color silhouettes in Bone or the relevant palette color, no outlines in black.
- U5: message log uses at most four text colors (Bone, Ember red, Old gold, Arcane teal).
- U6: each panel has the minimum text needed; flagged when a panel shows more than about 40 words outside the dialogue box or manual.

## 4. Materials, textures and environment (M)
- M1: surfaces read as worn dwarven stonework: cut stone, rust-dark metal, timber, tallow and torch light, moss, bone, dust.
- M2: lighting is warm torch light against cold, dark stone, with deep shadow.
- M3: no clean polished metal, glass, plastic, concrete or sci-fi panels.
- M4: monsters and props are weathered and slightly strange (GDD: "countless strange creatures"), not cute.
- M5: assets from different packs share one look through a common filter, tint or texture treatment; a candidate that visibly clashes fails this rule.

## 5. Animation and effects (A)
Combat is real-time and timer-driven (GDD); numeric timings are TBD in the GDD, so these are looks, not rules about timing.
- A1: movement and attacks look heavy and deliberate, not floaty or springy.
- A2: floating text ("hit", "miss") rises a short distance and fades in under about one second, in Bone, Ember red or Old gold.
- A3: effects use palette colors; no rainbow, bloom-heavy or neon particle effects.
- A4: torch flicker is subtle (low amplitude), never a strobe.

## 6. Narrative tone and voice (N)
- N1: dark pulp: terse, concrete, a little wry. Describe things with specific physical detail rather than adjectives.
- N2: no modern slang, no meta jokes, no references to the real world.
- N3: sentences under about 20 words; an NPC line under about 30 words.
- N4: exclamation marks only for shouted or threatening lines (the bandit boss, monsters).
- N5: lines with blanks keep them in the form `{item}`, `{price}`, `{target}`; the game fills them from state (GDD).
- N6: violence is stated plainly and briefly, not dwelt on.

### Character voices (from the GDD's descriptions; gods are TBD)
| Character | Voice rules |
|---|---|
| Shopkeeper (loosely Neutral) | Practical, transactional, politely oily; talks in prices and condition of goods; warmer when the player sells low, buys high or sells rare items. |
| Beggar (loosely Good) | Wheedling and folksy; asks for coin; passes rumors as "they say..."; rumors get plainer and more accurate the more he likes the adventurer. |
| Mysterious Figure (loosely Evil) | Clipped, cryptic; glowing eyes behind a drain, lanky green arms; asks for tasks and never says why; usually gives no reward, "there is still much work to be done". |
| The bandits (faction) | Blunt, greedy, jovial menace but not murderous; respond to gifts; the boss names a toll when threatening and lets the player pass when allied. |
| Gods (Good, Neutral, Evil) | TBD: identities go to the Narrative Designer (GDD). The evaluator skips voice checks for gods until a profile exists and says so. |
| Monsters (three types) | Voice profiles and negotiation lines are written by the Narrative Designer (GDD); style rules N1 to N6 apply in the meantime. |

## 7. Information rules (I)
What the player is allowed to see, read or learn. "Hidden information is the point" (GDD). These apply to UI, dialogue, descriptions and assets alike.

The rules themselves are in the reference file `work/inputs/references/information_rules.md` (tagged 7 in section 8). That file is part of this guide: its rule IDs (I1 to I7), its HARD marks and the permanence of its IDs work exactly as if the rules were written here, and every one of them is checked and scored. Read it whenever you check this section.

## 8. Approved references (grows over time)
Real examples that the Style Guide Agent compares new content with, besides the rules above. Until a row exists, it scores against the rules and the identity paragraph only. Types: UI, dialogue, asset, and narrative (tone and voice examples).

Two kinds of rows, told apart by the Source column:
- `seed`: the user's own picks. The user adds, changes and removes these (put the file in `work/inputs/references/` and add a row). No agent touches a seed row, and seeds never count toward the cap below.
- `accepted <task>`: added by the Producer at box K, after the user accepts a package. A row is added only for a file the user's own reply named, and only if the package's style review scored 90 or more with the verdict accept. The program checks all of this and refuses the rest. Each type (UI, dialogue, asset, narrative) keeps the newest 10 accepted rows; adding an 11th drops the oldest accepted row of that type (its file stays on disk).

| Date | Type | Path | What it demonstrates | Source | Tags |
|---|---|---|---|---|---|
| 2026-12-07 | seed | work/inputs/references/old_module_blurbs.md | Old sword-and-sorcery module back-cover copy, 1976-1996: terse hooks, named dread, direct address to the adventurer | seed | 6 |
| 2026-12-07 | seed | work/inputs/references/earthsea_passages.md | Le Guin, Earthsea trilogy: plain, declarative prose that holds back until a late payoff; freedom and power defined by their cost | seed | 6 |
| 2026-12-07 | seed | work/inputs/references/eq1_gallery.pdf | The look: TSR-era classic D&D painting, 1982-87 Endless Quest covers; American imaginative-realism fantasy illustration in the Frazetta line (Howard Pyle and N.C. Wyeth before him). Painters: Larry Elmore (#1-5, 11, 15, 30), Jeff Easley (#6, 14, 22, 27, 29, 32, 36), Clyde Caldwell (#13, 16, 21, 23, 33, 34), Keith Parkinson (#10, 28), Ben Otero (#18, 35) | seed | 0, 1, 2, 4 |
| 2026-12-07 | seed | work/inputs/references/typography_refs.pdf | Typography reference: Players Handbook, Basic Set and Monster Manual covers | seed | 2 |
| 2026-12-07 | seed | work/inputs/references/gdd_identity_passages.md | GDD passages copied word for word: Player experience, Reference games, High Concept, Premise | seed | 0 |
| 2026-12-07 | seed | work/inputs/references/ui_refs.pdf | UI reference: seven first-person dungeon crawler screenshots | seed | 3 |
| 2026-12-07 | seed | work/inputs/references/mordor_monsters_sheet.png | Mordor 1.1 shareware: monster sprite sheet | seed | 0, 1, 4 |
| 2026-12-07 | seed | work/inputs/references/mordor_dungeon_rooms_sheet.png | Mordor 1.1 shareware: dungeon view sheet | seed | 0, 1, 4 |
| 2026-12-07 | seed | work/inputs/references/earthsea_magic_quotes.md | Quotes from A Wizard of Earthsea describing magic being done | seed | 5 |
| 2026-12-07 | seed | work/inputs/references/mordor_top20_visual_effects.md | Mordor 1.1 shareware help file: top 20 visual spell effect descriptions | seed | 5, 6 |
| 2026-12-08 | seed | work/inputs/references/dnd35_top20_vivid_spells.md | D&D 3.5 SRD: top 20 vivid spell descriptions | seed | 5, 6 |
| 2026-12-08 | seed | work/inputs/references/split_palette.md | Split palette: drab dungeon, vivid contents (hex codes and reasoning, measured from the other palette references) | seed | 1 |
| 2026-12-08 | seed | work/inputs/references/typography_description.md | Typography description: what the type references show, in words | seed | 2 |
| 2026-12-08 | seed | work/inputs/references/ui_description.md | UI description: what the UI screenshots show, in words | seed | 3 |
| 2026-12-08 | seed | work/inputs/references/materials_description.md | Materials, textures and environment description: what the image references show, in words | seed | 4 |
| 2026-12-08 | seed | work/inputs/references/information_rules.md | Information rules I1 to I7: what the player may see, read or learn (rules text, moved out of section 7) | seed | 7 |

## 9. Scoring and verdicts
The Style Guide Agent scores with these values; how a score is worked out is in its role file. The weights and the threshold are Producer decisions, revisable by the user at any time.

| Category | Weight | Rules |
|---|---|---|
| Palette | 15 | P1 to P5 |
| Typography | 10 | T1 to T4 |
| UI shape and layout | 15 | U1 to U6 |
| Materials and environment | 15 | M1 to M5 |
| Animation and effects | 10 | A1 to A4 |
| Narrative tone and voice | 25 | N1 to N6 |
| Information rules | 10 | I1 to I7 |

Verdict rules:
- `reject` if any HARD rule fails.
- `accept` if the overall score is 80 or more and no HARD rule fails.
- `revise` otherwise.

## 10. Placeholder assets (temporary allowance)
Added on the user's instruction, 2026-12-08. This is not a scored category and has no weight in section 9; it changes how sections 1 to 6 apply to some assets.
- A placeholder is an asset that is an `open` row of the register `work/placeholders.csv`: a simple model the Asset Curator made itself, a stand-in for a missing asset, or a free asset that has not been accepted yet. Only the register decides; an asset that is not an open row gets no allowance.
- Waived for a placeholder: M1 (worn dwarven stonework surfaces), M2 (warm torch light), M4 (weathered, slightly strange), M5 (one look across packs) and A1 (heavy, deliberate movement). The Style Guide Agent marks them `waived (placeholder)`, leaves them out of the scoring (as with `not checked`), and lists them under `Placeholder allowances:` with what the final asset must meet.
- Still judged for a placeholder: every HARD rule and every other rule that applies to it (including P1 to P5, M3, A2 and A3 where they apply). A placeholder that breaks a HARD rule is rejected like any other asset.
- Temporary: the allowance lasts only while the row is `open`. When the row becomes `replaced` (a real asset took its place) or `kept` (the user chose, in their own words, to keep it as final), the asset is scored against all rules.
- A placeholder is never added to the approved references in section 8; the program refuses it.
- The register is how placeholders are tracked: the program prints the open ones in every brief and at the end of every message to the user, and a packet to the user must list them until each is replaced or kept.

## Changing this guide
The evaluator and other agents never change this file. They may propose a change in their report's ISSUES; the user decides. The one exception is the `accepted` rows of section 8, which the Producer adds at box K under the rules stated there.

Until v1.0 this guide is a draft: rules may be added, cut, reworded, moved or renumbered freely, and the user reviews them as we go.

From v1.0, rule IDs are permanent. A rule's ID is never renumbered, reused or moved to another category, so references to it in other files never break.
- To retire a rule, the user decides, then the Producer moves the rule's full text to `work/inputs/retired_rules.md` (with the date, the reason, and the ID of any rule that replaces it) and leaves its place here as one line: `**P3 (RETIRED):** see work/inputs/retired_rules.md`.
- A new rule takes the next unused number in its category. Gaps in the numbering are normal.
- The Style Guide Agent skips every RETIRED rule: it is not scored and does not count as a rule checked. It reads the retired rules file only when something it is checking cites a retired ID.

From v1.0, section numbers are permanent too. A section's number is never changed, reused or given to another section, so references to it, such as the Tags in section 8, never break. A new section takes the next unused number. A retired section keeps its number and heading, marked (RETIRED).
