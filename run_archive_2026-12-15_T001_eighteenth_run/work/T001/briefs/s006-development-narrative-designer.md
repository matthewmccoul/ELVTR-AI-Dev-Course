# Brief s006 for development-narrative-designer: Beggar fixes after review (task T001, revision round 1)
Version 1 | Task T001 step 6 (box C1) | Author: Producer | Evidence label expected: STATIC, EXECUTED for parse checks

## Goal
Revise the Beggar content (user request: "Make a townsperson. it should have dialog, a model, animation, a name, a simple backstory related to the game, etc."; user chose the Beggar) to fix the review findings. Edit the existing files in place. Do not add new characters or mechanics.

## Read first (each path is required reading)
- `pipeline_state/tasks/T001/failures_recent.md`: recent failure log (reviewer quote check failed once; not about your files).
- `work/T001/review/s005/critic_report.md`: Critic findings (one MAJOR, three MINOR), with line quotes.
- `work/T001/review/s005/style_report.md`: Style Guide findings (84, revise).
- `work/T001/review/s005/assessment.md`: Producer's prioritized change list (your items are 1, 3, 5, 6, 7).
- `pipeline_state/tasks/T001/decisions.md`: user's decisions.
- `work/inputs/style_guide.md`, and your own earlier files in `work/T001/content/beggar/`.

## Changes, in priority order
1. MAJOR: remove the rumor price as fact. The GDD says only that the Beggar "asks for coin" and "can be asked for rumors". Reword `beggar_strings.csv` line 19 (rumor price) and line 13 (refusal implying a payment threshold) and `identity.md` line 11 so coin is only something he asks for; rumors are asked for, never sold. Do not use `{coin_amount}` for a rumor price. Priced rumors, if wanted, go into `notes.md` as a PROPOSAL for the user only.
2. N3: split the three backstory sentences in `identity.md` line 11 that run over about 20 words.
3. Optional: make god references pronoun-neutral, except "his" for the Evil god (that is the GDD's own example). Or mark the other pronouns PROPOSAL in notes.md.
4. Optional: reword "gods who speak too loudly in the street" (identity.md:28, profile line 38) as a figure of speech, e.g. "preachers who shout about the gods". Make "wet stairs" and any crew toll at a "gate" generic or provisional; tie any toll to the GDD's bandits extorting people "going in and out of the mine".
5. Update `notes.md`: mark open question 5 (rumor price) as "removed from text; user decision if wanted"; keep the others. Item-rumor blanks (I4) rule is written by the Systems Designer; do not decide it yourself.

## Outputs (exact paths, edited in place)
`work/T001/content/beggar/identity.md`, `beggar_profile.json`, `beggar_strings.csv`, `notes.md` (all under `work/T001/content/beggar/`). `beggar_style_row_proposal.md` only if it repeats the price.

## Acceptance criteria
- No text states or implies the Beggar charges for rumors. GDD TBDs stay TBD. No invented numbers or mechanics.
- JSON parses and CSV parses (unique string_ids, 5 columns, all status `draft`), checked with `python3 -I` (EXECUTED; report the command).
- At least 15 lines still cover all five stages and the rumor kinds and god-opinion lines.

## Allowance and stop limit
About 30,000 tokens. One revision round; at the bound stop, preserve work, report a blocker. Cap 2.00 USD per run (program-set).

End with STATUS, OUTPUTS, ISSUES.
