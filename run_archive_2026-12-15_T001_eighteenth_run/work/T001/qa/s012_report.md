Version 0.1 | Task T001-s012-qa | Author: development-qa-tester | Status: done | Inputs read: beggar_profile.json, beggar_placement.json, assembly_note.md, beggar_strings.csv, assets/beggar manifest.csv and license.csv, work/placeholders.csv, GDD Watchers and Town Characters | Evidence: EXECUTED for parsing and ls checks (python3 -I inline scripts, ls -laR); STATIC for the rest. Unreal: NOT RUN. I authored none of these files.

# s012 Beggar package integrity check

Result: 14 PASS, 0 FAIL, 7 NOT RUN or unspecified (see `s012_results.csv`).

## Defects
No bugs found. Two small findings, neither a failure:

**D-01 (content / mechanics; low).** Class: design finding.
- Repro: read `beggar_strings.csv` ids ending `_hostile`. There are greet and farewell lines, but no coin-ask or refusal-on-ask line. `beggar_placement.json` `line_to_state_pairs` gives hostile `coin_state: refuse`.
- Expected: GDD says the Beggar asks for coin; hostile behaviour is not specified (profile open question: "whether a hostile Beggar does anything beyond refusing to talk").
- Actual: no hostile coin line, which is consistent with a refusing hostile Beggar. Not a failure; the rule is TBD.
- Route: mechanics (Systems Designer) to decide. Content (Narrative Designer) only if a line is wanted.

**D-02 (process; info).** The state `refuse` has no asset ID. The same goes for point, turn_away, accept_coin and bless. Only BEG-ANM-001 to 003 have IDs. Placement json records this as "needed; no ID yet". Route: Asset Curator, as the Producer decides.

## Check notes
- Placeholders: all 9 blank kinds in the CSV are listed in the profile; none is unused.
- Rumors: 4 placement rumor IDs exist. Rumor rows have no price text. The coin amounts appear only in asks and thanks. The user decision on priced rumors is still open; nothing here pre-empts it.
- Assets: both files exist with the sizes recorded. Licence CC0 is recorded. Both placeholder rows are `open`. Not viewed or played, so the stand-in is not accepted.

## GDD Beggar requirements
| Requirement | Status |
|---|---|
| Asks for coin | Covered by content (4 stage asks, thanks, large thanks, refuse); hostile unspecified |
| Rumors chosen at random | Unspecified: no selection rule in any file (Systems Designer) |
| Rumor accuracy grows with liking | Content has vague/plain forms; the stage rule is TBD, so untestable |
| Standing with gods | Covered by 5 PROPOSAL lines; cut-offs TBD |
| Dialogue reflects relationship | Covered at five stages for greeting and farewell |

Untestable until specified: rumor stage rule, true/false rumors, how the Beggar learns of events, and the interaction radius.

STATUS: done
OUTPUTS: work/T001/qa/s012_results.csv, work/T001/qa/s012_report.md
ISSUES: (1) Systems Designer: rumor random-choice and accuracy rules, hostile Beggar behaviour (D-01). (2) User: whether any rumor may have a price (open). (3) Asset Curator: IDs for the 5 unlisted animation states (D-02). (4) Unreal and visual checks of the placeholders: NOT RUN (Software Engineer or the user, later task).
