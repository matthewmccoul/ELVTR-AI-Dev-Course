# Beggar: narrative notes

- Version: v0.2 (revised in s007 after review round s006)
- Task ID: T001 (brief s007-narrative-designer, version 1; original s005 brief version 2)
- Author role: development-narrative-designer
- Status: PROPOSAL. For human review. Nothing here is approved.
- Inputs read: pipeline_state/tasks/T001/request.md; pipeline_state/tasks/T001/decisions.md; pipeline_state/tasks/T001/failures_recent.md; work/T001/review/s006/critic_report.md; work/T001/review/s006/style_report.md; work/T001/review/s006/assessment.md; work/T001/beggar/identity.md (v0.1); work/T001/beggar/lines.csv (v0.1); work/inputs/style_guide.md (sections 6, 7); work/inputs/references/information_rules.md; GDD (session context).
- Evidence label: STATIC for the text and identity (read and reasoned against the style guide and information rules). Parse and rule checks on lines.csv: EXECUTED by python3 -I (inline check; no log file; results below). Nothing here has been seen in game.

## Files
- work/T001/beggar/identity.md: name, backstory, values, voice, knowledge limits, physical description and animation needs (PROPOSAL, v0.2).
- work/T001/beggar/lines.csv: 20 rows, 5 favor stages x 4 lines (greeting, ask_for_coin, rumor, farewell). Status `proposed`.

## Checks (after the s007 revision)
| Check | Result | Evidence |
|---|---|---|
| CSV parses; header is string_id,speaker,context,text,status | PASS | EXECUTED, python3 -I csv reader |
| Exactly 20 data rows, unique string_id | PASS | EXECUTED |
| No line over 30 words (longest 18) | PASS | EXECUTED |
| No sentence of 20 or more words (N3) | PASS | EXECUTED |
| Exclamation marks only in threat lines (N4) | PASS, one line: beggar_hostile_ask_for_coin (a threat) | EXECUTED + STATIC |
| Blanks only in the form {name} (N5): {amount}, {rumor} | PASS (no {god} left) | EXECUTED |
| No stage name or number in any line text | PASS | EXECUTED |
| No stairs, boots or gate-traffic wording left in line text | PASS | EXECUTED |
| orchestration/run_check.sh (brief asks for it) | NOT RUN - <Bash limited to python3 by my role file>. The parse check above was run with python3 -I instead. The Producer or QA Tester should run `orchestration/run_check.sh python3 ...` and record its EXIT. | - |

## Blank names (for the Software Engineer and AI Integration Engineer)
- {amount}: the coin sum the Beggar asks for. Game-filled from current state. Not set by this file.
- {rumor}: the rumor content, in every stage that has a rumor line (all five). Game-filled from the rumor source; it may be about monsters, items, or the adventurer's standing with a god. The text does not promise accuracy (rule TBD) and names no god, stage, or score.
- {item}, {target}, {place}: allowed by the brief but not used in these lines; kept free for later passes.

## Decisions taken in v0.2 (PROPOSAL)
- Knowledge source: the lines now show town talk only (prices, goods, the square). No line implies the Beggar watches the gate traffic or the mine entrance. How he learns of events is an open GDD item for the user (see Questions).
- Friendly stage: the rumor row is now the plain {rumor} line (Critic #3). The god-named line from v0.1 is removed to keep 20 rows. It read: "They say {god} has been asking after you. Good or bad, I couldn't tell you." It is kept here only so the user can choose to bring it back as a 21st row. It states a god behaviour the GDD does not author, so it is not in the CSV.
- Stairs: the threatening farewell no longer mentions stairs (Critic #4). "Mind your step, it's wet out." names no feature.
- Gate and well: still used (greeting context, hostile and neutral lines). Both are labelled as town-layout PROPOSALS for the World Designer (identity.md section 1 and the Questions below).
- Hostile and threatening lines carry the only exclamation mark (N4); hostile ask_for_coin is the only one.
- Stage voice: hostile is curt; threatening is sour; neutral is plain; friendly is warm and direct; allied is familiar and wry, with no shouting (N4).
- Wheedling (Style N1, optional): allied ask_for_coin now reads "and I'd be ever so grateful".

## Revision log (s007, answers to work/T001/review/s006/critic_report.md and assessment.md)
| Item | What changed | Line refs (v0.2) |
|---|---|---|
| Critic #1 (MAJOR): knowledge of who went in and out | Removed "who went in and who came out" from the town-talk list; the list now says only prices, goods, weather, and the square. Removed "and hears much of what passes in and out" from the backstory. Identity open item now states that how the Beggar learns of events is an open GDD item (NC-F3) for the user and is NOT settled here; notes Questions item 1 agrees. Neutral greeting "boots going in" reworded to "The square's busy, and everything's dearer this week." | identity.md:15, :18, :40, :41, :42, :47; lines.csv:10 (neutral greeting). Row 12 checked: "That's what I heard at the well" implies no entrance watching; kept. |
| Critic #2 (MINOR): "hedged in all stages" | The allied rumor is now hedged in the line itself: "Don't bet on it". Each rumor line carries hearsay wording ("They say", "Word is", "I'll tell you what I've heard") or this explicit hedge. The claim in this file is now true. | lines.csv:20 (allied rumor), :4, :8, :12, :16 |
| Critic #3 (MINOR): friendly stage always the god rumor | Friendly rumor row replaced by a plain {rumor} line; the god-named line is removed (see Decisions). The row count stays 20. The god behaviour line no longer exists in the CSV. | lines.csv:16 (friendly rumor); identity.md:47 (god standing only as hearsay, no reasoning) |
| Critic #4 (MINOR): gate, well and stairs are invented town facts | Stairs removed from the lines. Gate and well kept; the identity labels the gate as a PROPOSAL for the World Designer, and this section labels the well the same way. The GDD gives no gate, well or stairs. | identity.md:15; lines.csv:5 (gate), :12 (well), :9 (stairs removed) |
| Style N1 (optional): wheedling | Allied ask_for_coin adds "ever so grateful". | lines.csv:19 |
| Critic #5 and #7 (asset labels and licence wording) | Not mine. Assigned to the Asset Curator in assessment.md item 5. Not changed here. | none |
| Critic #6 and Style M1/M4 (model weathering) | Not mine. Assessment item 6 (Asset Curator, optional). Not changed here. | none |

## Questions for the Producer (open; the user decides)
1. How the Beggar learns of events is not in the GDD (NC-F3). This pass lists town talk only and does not settle it. Which events, if any, should he know about (for example kills, the bandit toll, or the adventurer's movements)?
2. Does the user approve the name Hobb Teague and the backstory (PROPOSAL)?
3. Friendly rumor: the plain {rumor} line is used now. Does the user want the god-named line (see Decisions) brought back as an extra row? It would need a 21st row and a stated reason.
4. Rumor accuracy and helpfulness by liking: the GDD says it rises with liking, but the mechanism is not set. Systems Designer to define; this file does not.
5. Town layout: the gate and the well are PROPOSALS for the World Designer. The GDD names neither. Keep, rename, or drop?
6. Asset Curator: the physical description and animation needs are in identity.md section 8. The user's request asks the Asset Curator for an acceptable model or a generated model, which is not this role's call.

## Not in this pass
- No runtime JSON profile or assessment context for the Beggar (brief: static text only).
- No god, Shopkeeper, Mysterious Figure, or faction lines.
- No monster negotiation lines.
- Nothing checked in game. The Unreal build is not run here.
