Read check: entries #1 to #5 (no earlier entries for T001, so no earlier reports to repeat). Opened all evidence the five entries list: both step logs; the s005, s007 and s009 critic, style and assessment reports; briefs/s005-critic.md and s007-critic.md; the review briefs for s005, s007 and s009 (critic); the CR decide files for s005, s007 and s009. Also opened the files the quotes cite (beggar_profile.json, beggar_strings.csv, identity.md, manifest.csv, rumor_rule_proposal.md, GDD lines 340-389), verify_quotes.py, allowlists.json, the critic role file, the 3D-viewing guide, style guide section 10, assets/beggar/notes.md, message_for_user.md, and run_pipeline.py lines 2316-2324 and 2843-2853. Agent logs were searched, not read in full.
Covers entries #1 to #5.

## Summary
- Five new entries, all from box CR, all program-detected; none is Producer-reported. Two groups: quote-check failures (#1, #3) and the review loop reaching its cap (#2, #4, #5).
- The critic cited files by bare name and ran quotes across line breaks. Two retries fixed the citations for about $0.49.
- Content converged, but P5 (the stand-in model's skin colours) stayed partial in all three rounds, and no role is set up to check it.
- Look first at the loop-cap question. P5 is the only blocker, so another send-back will probably end the same way (inference). The decisions you still owe are not in that question (D).

## Patterns

**A. Critic citations failed the checker (#1, #3). Recurring; design cause.**
- #1: the retry brief lists 10 failures out of 21 quotes. The entry shows 5 and stops mid-quote. Nine of the ten cite a bare file name (`beggar_strings.csv:27`). The checker resolves paths from the project folder (verify_quotes.py lines 21-22), so a bare name cannot match. The tenth (`beggar_profile.json:9`) cannot be re-checked: that file was rewritten in v0.3.
- #3: three bare names (identity.md:10, beggar_strings.csv:27, rumor_rule_proposal.md:11). Two quotes run across a line break but cite one line: "where monsters or items are" (GDD 352 into 353) and "...to let the adventurer pass." (GDD 385 into 386). The retry log shows the critic cutting the second quote to fit line 385.
- Round 3 had no failure. Its critic used full paths on the first run, and its own checker run reported 30 of 30. Its brief says nothing about paths.
- Cost: the two retries were $0.26 and $0.24 (agent logs), $0.49 together, 16% of the $3.00 logged review-box spend over three rounds.
- Likely cause (inference): the critic role file (agent_design/development_candidates/development-critic.md, section 3) shows only the `(path:LINE)` form, uses a root-level file as its example, and does not say paths are project-relative or that `LINE-LINE` exists. The checker also prints each failing quote cut at 60 characters, so a retry cannot see the whole failing text.

**B. The loop cap is P5, which no role can check (#2, #4, #5). Design problem.**
- Content converged. The MAJOR in #2 (Beggar sells rumors) is supported: GDD 352 says he asks for coin and can be asked for rumors, and GDD 367 prices only the seer. It was fixed by round 2. N3 passed in round 2 and the I4 text in round 3. Scores: 84, 87, 88.
- P5 stayed partial in all three rounds. From the files: the FBX names no skin (Curator's byte search, assets notes section 10). The render is "NOT RUN - no viewer" (section 11). The render scripts are in agent_design/3d_viewing/, but no three.js is in the project (Glob found none), /opt/pw-browsers (the guide's Chromium path) does not exist on this machine, the Curator has python3 but no node or npm, and the style guide has no Bash at all. The Curator's role says to judge a model only from preview images (development-asset-curator.md line 32). Style guide section 10 keeps P1 to P5 for placeholders (line 134).
- #4 told C1 to "settle the skin". The Curator could not, and recorded NOT RUN.
- Inference: a render may not settle P5 even if one existed. The Curator's notes say the skin "is set by whoever assigns the material", so the FBX might show no pack skin at all. Then "which skin" is a decision, not a check.
- Round 3's review (critic $0.50, style $0.40) cost $0.90 and left P5 unchanged.

**C. Partly applied fixes and stale line references (not logged; MINOR).**
- The round-2 instruction to make the crew toll consistent was half done. profile:34 changed; identity.md:31 and strings:3 still say "at the mine mouth" (s009 critic, finding 1).
- Notes citing line numbers went stale after edits, in both s007 and s009 (critic finding 3 each time).

**D. Decisions owed to you do not appear in your question (not logged).**
- The round-2 and round-3 assessments list open decisions: priced rumors; the known-set rumor rule and Seer boundary; Hob Tallow as lore; gods' gender; a P1/P5 scope note; the section 8 style row.
- Both decide files have `questions_for_user: []`. The program adds an "Open questions" list only from that field (run_pipeline.py lines 2322-2324), and the loop-cap message has none. The loop-cap message mentions the decisions only as "User decisions stay open." The known-set rule that I4 depends on is not in any question I could see.

**E. Reviewers asked for what they cannot do (not logged).**
- The critic's briefs point to role briefs under work/T001/briefs/, which its allowlist denies (allowlists.json, _deny; the style guide too). All three critic reports say those briefs were not opened.
- The first denied Bash command in each critic log starts with `cd /home/matth/...;`, a prefix the critic's allowlist does not grant. Step logs record only counts (3 in s005, 1 in s007). None is in the failure log.
- The round-3 brief says images "cannot be read". The style reviewer read PNGs in rounds 1 and 3.
- Reports contradict the logs. The s005 v2 report says "I did not run verify_quotes.py", but its retry's final message says it passed all 22. The s007 header says "not run", but its ISSUES says 38 of 38.

## Insights
- Most of this is rules and tooling, not reasoning (inference). The first critic runs in rounds 1 and 2 made the same citation error. The retries fixed it. Round 3 did not need one.
- The loop has no exit for "no role can run this check". Such an item becomes another send-back, and then the cap asks you. That gap explains #4 and #5.
- Only you can accept P5 or approve a render route, and the question you were shown does not list the decisions (D). Style guide section 10 keeps colour checks for placeholders, which is why one placeholder blocks the whole item.
- The program logs failures, not passes. Reports claim passes (22, 38, 30) that the log cannot show, and their labels contradict each other. The logs are the reliable record.

## Proposed fixes (ranked by entries each would have prevented)
1. **Critic citation rules.** In agent_design/development_candidates/development-critic.md, section 3 and its example: paths relative to the project folder (show a nested one); a quote that crosses a line cites `(path:LINE-LINE)`; run `python3 -I orchestration/verify_quotes.py <report>` before finishing and fix every FAIL (python3 is already granted). Prevents #1 and #3, except the unverifiable profile:9 quote. Effect: supported by the retries and by round 3; the new wording itself is untested.
2. **P5 for these two placeholders: your decision.** Either accept P5 as a known partial and choose "Reviews pass" (optionally also write a waiver into your work/inputs/style_guide.md section 10, so the record matches), or require a check (fix 3). Prevents #5. The style agent's own reading is that accept would follow once P5 is no longer partial. I do not choose. Effect on the verdict: certain if chosen; the product effect is untested.
3. **Make P5 checkable (untested).** (a) Recolour all four CC0 skin PNGs into palette colours, so the FBX's skin no longer matters. The Curator has python3; its notes rule this out only because the skin is unknown. Or (b) make a render possible: install three.js next to the scripts (needs npm, which no crew role has, or a copied lib/ folder), supply Chromium, and decide whether the Curator may run python3 that launches node (the guide's section 2 calls that the owner's policy). The Style Guide can read the PNGs. Prevents #5 only if a render settles P5.
4. **Put open decisions in the question channel.** The Producer's decide step should fill `questions_for_user` with them, so the message shows them (run_pipeline.py lines 2322-2324). Prevents none of the five; closes D. The mechanism is certain; the effect in use is untested.
5. **Route un-runnable checks to you at the first send-back.** When the failing item needs a tool no role has, the assessment should say so and ask, not send it to C1. Would not alone have prevented #4, because I4 was also partial. Untested.
6. **Log completeness (program).** List every failed quote in the entry; print whole quotes, not 60 characters; log checker passes with their output. Prevents none; makes #1 complete and lets later claims be checked.
7. **Brief and permission fixes.** Take role-brief reads out of the review briefs (or copy the needed lines in); tell reviewers not to start Bash commands with `cd` (or allow it); correct "images cannot be read" in the round-3 brief. Prevents none. Untested.
8. **No line-number cross-references in notes.** Refer to section names instead. Prevents none of the five; would have removed the stale-record findings in C. Untested.

## Gaps
- No checker output is saved. #1's list comes from the retry brief, and the entry stops at five of ten.
- The step-log files hold the first runs (their costs match) and only the end of each final message; s007's starts mid-word. The retries overwrote the first-run reports, so the first-run text of beggar_profile.json:9 and identity.md:10 cannot be seen. Those files have since changed. I checked quotes against the current files and the retry replacement lists.
- Tool outputs are not in the JSON logs. The 22, 38 and 30 counts come from the critics' own messages. No failure entry exists for those runs, but I could not see the checker output.
- My searches showed only the first denied command per log, so the full denial lists are unseen.
- Costs are logged critic and style-guide runs only. Content, Curator and Producer runs are not in my evidence, so the loop's full cost is unknown.
- I did not read round 1's user-facing message, so I cannot say what you were asked then.
- I have no shell, so I could not run ls. I confirmed this report with Glob and by reading it back. I ran no script.
- I did not open the FBX or the skin PNGs. The colour findings are the style agent's, and "the FBX names no skin" is the Curator's byte search, which I did not repeat.
