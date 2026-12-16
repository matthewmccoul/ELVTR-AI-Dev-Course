# Brief s012-world-designer (T001, box C2)
Owner: development-world-designer. Label: T001-s012-world. Cap: 0.30 USD, about 15,000 tokens. Stop limit: one pass, no revision round.

## Task
Housekeeping on your own files only, from the s011 assessment (`work/T001/review/s011/assessment.md`, "Carries forward" item 1):
1. `work/T001/world/beggar_placement.md`: line ~104 cites identity v0.3; update to the current identity version. Line ~108 says crew wording is "in progress"; mark it done (check `work/T001/content/beggar/identity.md` and `beggar_strings.csv`). Line ~72 calls "I4" a GDD rule; change to "style guide I4".
2. Mirror any matching fields in `work/T001/world/beggar_placement.json` and keep it valid JSON (check with `orchestration/run_check.sh python3 -c ...` one simple command at a time, no chaining).
3. Write `work/T001/world/assembly_note.md`: one page saying what the town assembly of the Beggar consists of (spawn point, interaction trigger, rumor gate, strings and profile files it reads), the split World Designer (placement spec, trigger, location) / Software Engineer (Unreal actor, trigger volume, string-table load, later), and that Unreal assembly is NOT RUN (Software Engineer benched; Unreal build is a later task). Everything labelled PROPOSAL; do not invent mechanics. Do not touch user-decision items (priced rumors, known-set rule, backstory, gods' gender).

## Inputs
GDD sections for the Beggar (Watchers and Town Characters); `work/T001/world/*`, `work/T001/content/beggar/*`.

## Outputs
`work/T001/world/beggar_placement.md`, `work/T001/world/beggar_placement.json`, `work/T001/world/assembly_note.md`.

## Acceptance
Stale lines fixed; JSON parses; evidence labels STATIC; end with STATUS, OUTPUTS, ISSUES.
