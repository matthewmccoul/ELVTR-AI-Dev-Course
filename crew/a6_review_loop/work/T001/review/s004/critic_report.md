Read check:
- 08_Final_GDD_Extracted.txt: 829 lines (read in full via project context; asset-rule lines re-read at 566-587 and 646-657)
- work/lore.md: 3 lines (empty of lore: "Accepted content only. Empty until the user accepts a package. The GDD is separate." (work/lore.md:3))
- work/T001/assets/townsperson_notes.md: 25 lines
- work/T001/assets/townsperson_manifest.csv: 3 lines
- work/T001/assets/townsperson_license.csv: 4 lines
- work/T001/assets/townsperson/fetch_space_man.py: 39 lines
- work/T001/assets/townsperson/inspect_glb.py: 32 lines
- work/T001/assets/townsperson/download/fetch_log.txt: 3 lines
- work/T001/assets/townsperson/download/space_man_wh63ab6b_preview.webp: image, viewed
- work/T001/assets/townsperson/download/space_man_wh63ab6b.glb: NOT read (binary, per brief; size 5381988 bytes from directory listing)
- work/placeholders.csv: 2 lines
- work/T001/review_briefs/s004-critic.md: 30 lines
- NOT READ: work/T001/briefs/s003-asset-curator.md. My read was refused ("File is in a directory that is denied by your permission settings"). A later `ls` of the briefs folder was also refused. Neither `request.md` nor `decisions.md` was in my file list.

# Critic report

Version 1 | Task T001-s004-critic | Role: development-critic | Status: done, with the limitation above | Evidence: STATIC (inspection) throughout. Nothing was executed. I did not re-run `inspect_glb.py`, so the structure figures in the notes are unchecked by me.

Lore: `work/lore.md` has no accepted lore, so no lore contradiction can exist. I invented none.

## Findings

### 1. The spacesuit candidate does not fit the GDD setting (flagged as placeholder)
- New content: "the candidate is a spacesuit, not a townsperson" (work/T001/assets/townsperson_notes.md:18). It also says "The candidate departs from the GDD's dark pulp fantasy look in colour and form" (work/T001/assets/townsperson_notes.md:19).
- The preview image (STATIC) shows a realistic white NASA-style spacesuit with a visor, backpack and mission patch.
- GDD: "Genre and category Dark pulp fantasy dungeon crawler RPG" (08_Final_GDD_Extracted.txt:12). Also "High in remote mountains at the edge of the kingdom, far from civilization, a small mining town has accidentally" (08_Final_GDD_Extracted.txt:35). The premise continues with an ancient dwarven mine.
- Severity: MINOR as a labelled placeholder. It would be BLOCKING if used as final content, because a spacesuit contradicts the fantasy and mining-town setting.
- Why: the notes state the mismatch themselves, so nothing is hidden. The placeholder status is flagged in all the records:
  - "Status: lead/placeholder, awaiting human review" (work/T001/assets/townsperson_notes.md:3)
  - "Downloaded free model not yet accepted by reviewers or user" (work/placeholders.csv:2)
  - "placeholder" is the status column of row 2 in townsperson_manifest.csv (:2)
  - "Placeholder register: row T001-townsperson-spaceman-lead (kind unapproved-free, status open)" (work/T001/assets/townsperson_notes.md:20)
- No "approved" or "final" claim was found on the candidate.
- Mentions checked: grep of the GDD for "mining town", "dark pulp", "Asset Curator", "premade", "Meshy", "licen", "CC0" and "attribution" found only lines 12, 35, 570-584, 648, 653-654 and 698. None permits sci-fi content.
- Context checked: notes:19 says "reviewers must decide whether it is used". The GDD has no sci-fi or space-themed exception.

### 2. CC0/CC-BY requirement is not in the GDD (the notes cite it as the "real asset requirement")
- New content: "CC0 or CC-BY; GLB or FBX" (work/T001/assets/townsperson_notes.md:21).
- GDD: "source and" / "license records" (08_Final_GDD_Extracted.txt:583-584). The GDD asks for source and licence records, but names no licence type.
- Severity: MINOR.
- Why: the CC0/CC-BY rule is not in the GDD. It presumably comes from the s003 brief or the request, which I could not read, so I cannot confirm or contradict it. The Producer should confirm that the user stated it. Meanwhile the records do satisfy the GDD's source-and-licence-record requirement: the licence CSV holds source, URL, licence, attribution, commercial use, modification, SHA-256 and date.
- Mentions checked: GDD lines 570-585 and 653-655 (the only mentions of licence or record keeping). None names a licence type.
- Context checked: line 584 is the table row for the Asset Curator's output, with no further licence rule near it.

### 3. Source is an AI-generation site, not a source the GDD lists
- New content: "generated with Sloyd, licensed under CC BY 4.0." (work/T001/assets/townsperson_notes.md:7)
- GDD: "from Humble Bundle and Bundlefoundry. The Asset Curator checks style, compatibility," (08_Final_GDD_Extracted.txt:654). Also "Primarily premade models, materials, animations, music, sound, and suitable plugins" (08_Final_GDD_Extracted.txt:653).
- Severity: MINOR.
- Why: "Primarily" means other sources are allowed, so this is not a contradiction. It does fall outside the named sources, and it is AI-generated content. That is a sourcing choice for human approval and is already flagged as unapproved. The notes also stay in role: they leave style to others ("Style fit to the art direction is not assessed here, per the brief." (work/T001/assets/townsperson_notes.md:19)).
- Context checked: the Meshy line (08_Final_GDD_Extracted.txt:648) covers AI-assisted assets only as "occasional asset creation".

### 4. Licence claims are consistent, with one attribution gap and one column oddity
- New content: "Page states free for commercial use and modification with credit." (work/T001/assets/townsperson_notes.md:7). The CSV says "provided you credit the creator." (work/T001/assets/townsperson_license.csv:2). The verification basis is "STATIC (licence text read on page via WebFetch 2026-12-09)" (work/T001/assets/townsperson_license.csv:2).
- No GDD line conflicts. CC BY 4.0 does require credit, and the records give a credit line. Nothing says where in-game credit would appear. That is for the Producer and Software Engineer if the asset is ever promoted.
- Severity: MINOR.
- Column oddity: the `verified` column holds a free-text "STATIC (...)" value on row 2 and "no" on row 4. This is a formatting inconsistency, not a contradiction.
- Mentions checked: GDD grep for "attribution" and "licen" (only line 584).

### 5. Notes' claims against the files I could check
- Size and hash: notes:9 says "5,381,988 bytes". The directory listing shows 5381988 bytes. fetch_log.txt:2 and townsperson_license.csv:2 both give 2efcc2938d9fe8024d4651a368afbd0c08d0d7becc995842628f586b022bf31f. The preview size, 41282, also matches.
- Preview description: the notes describe "a single standing figure in a white and light-grey realistic spacesuit with a dark visor, red and blue accents, a backpack and a round mission-style patch" (work/T001/assets/townsperson_notes.md:11). The image I viewed matches.
- Not verified by me: the structure figures "9,798 triangles; 0 skins (no rig); 0 animations." (work/T001/assets/townsperson_notes.md:10). The .glb was not read, per the brief.
- The notes admit limits: "Unreal import: untested." (work/T001/assets/townsperson_notes.md:12). The Unreal-ready requirement ("Unreal-ready" (08_Final_GDD_Extracted.txt:578)) is therefore not met yet, and no claim says otherwise.
- The scripts only download and parse JSON, and the header says "Nothing is unpacked or executed." (work/T001/assets/townsperson/fetch_space_man.py:4). No contradiction found.
- The second lead, astronaut 1, is correctly marked unverified: "The page returned HTTP 403, so licence and files are unverified." (work/T001/assets/townsperson_notes.md:16). Its row in townsperson_manifest.csv (:3) has status "lead", not "placeholder". The records are consistent.

## Checks done and what they found
- Facts against GDD: setting only (finding 1).
- GDD unknowns settled as decided: none found. The notes decide nothing about art direction ("reviewers must decide whether it is used").
- Forbidden reveals: not applicable, since there are no character profiles.
- Names, numbers, stages and speakers: not applicable.
- "Approved" or "final" claims: none.
- Lore: none exists.

## Verdict
Verdict: CONSISTENT
- There are no BLOCKING or MAJOR findings. The material is consistent with the GDD only as a clearly flagged placeholder.
- Recommendation: accept the content as a placeholder only (placeholders.csv row stays open). Do not accept it as final townsperson art. As final content it would contradict the GDD setting (finding 1).
- Style fit is left to the Style Guide Agent, as the brief says.

STATUS: done
OUTPUTS: work/T001/review/s004/critic_report.md
ISSUES:
- I could not read work/T001/briefs/s003-asset-curator.md or the request and decisions files, because of permission denials. The CC0/CC-BY and "neon" requirements cited in the notes are therefore not checked against their source. The Producer should check them.
- Question for the user, via the Producer: is CC0/CC-BY the stated licence rule, given the GDD names none?
- Question for the user, via the Producer: is an AI-generated source such as Sloyd acceptable?
- The .glb structure claims were not re-checked by me.
