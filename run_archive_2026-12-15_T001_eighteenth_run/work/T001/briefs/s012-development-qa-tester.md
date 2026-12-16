# Brief s012-qa-tester (T001, box C2)
Owner: development-qa-tester. Label: T001-s012-qa. Cap: 0.60 USD, about 40,000 tokens. Stop limit: one pass; report defects, do not fix content.

## Task
Static and scripted integrity check of the Beggar content package (no Unreal here; Unreal NOT RUN). Run after the World Designer's s012 housekeeping (`work/T001/world/`). Check, one simple command at a time (use `orchestration/run_check.sh python3 ...` or python3 directly; no chaining):
1. `work/T001/content/beggar/beggar_profile.json` and `work/T001/world/beggar_placement.json` parse as JSON; required keys present; ids and file paths referenced actually exist.
2. `work/T001/content/beggar/beggar_strings.csv`: parses, consistent column count, no empty IDs, unique IDs, every `{blank}` placeholder is of a kind named in the profile or notes, relationship stages cover hostile/threatening/neutral/friendly/allied (GDD bands 0-19, 20-39, 40-59, 60-79, 80-100).
3. Cross-check: strings or profile gating that placement/assembly note refers to exists; no priced rumor lines (user decision open); rumor lines are free.
4. `work/T001/assets/beggar/manifest.csv`, `license.csv`, and `work/placeholders.csv` rows BEG-MDL-001 and BEG-ANM-001: files exist (ls), rows open, licence recorded.
5. Report which GDD Beggar requirements (asks for coin; rumors chosen at random; rumors accuracy grows with liking; standing with gods; dialogue reflects relationship) are covered by content, and which are unspecified.

## Outputs
`work/T001/qa/s012_results.csv` (test id, check, result PASS/FAIL/NOT RUN, evidence label, note) and `work/T001/qa/s012_report.md` (defects with repro steps and routing: implementation / content / mechanics). Label every item STATIC, SIMULATED or EXECUTED (with command); do not upgrade.

## Acceptance
Every check above has a row. End with STATUS, OUTPUTS, ISSUES.
