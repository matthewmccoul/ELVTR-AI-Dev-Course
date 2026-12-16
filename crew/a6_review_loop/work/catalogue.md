# Content catalogue

Accepted packages, newest last. Entries are never removed.

## T001: Beggar (Hobb Teague), townsperson package
- Accepted: 2026-12-16, by the user's reply "engage accepted package" (after step 9, box C2).
- Version: v1 (identity v0.2).
- Files, all under `work/T001/beggar/`:
  - `identity.md`: name, backstory, values, voice, knowledge limits, physical description.
  - `lines.csv`: 20 dialogue lines (5 stages x 4 contexts; fields {amount} and {rumor}).
  - `beggar.glb`: generated model by project script, 13-joint rig, one 2.0 s "idle" animation, embedded texture (`beggar_texture.png`). Not a placeholder; the user ruled the generated model is the real one. Meshy not used.
  - `previews/` (front, side, threequarter, back, idle_frames), `manifest.csv`, `licence.csv`, `asset_notes.md`, `narrative_notes.md`, `make_beggar.py`, `render_preview.py`.
- Evidence: QA `work/T001/qa/s009_qa_report.md` (lines, GLB and placeholder checks passed; Unreal playback NOT RUN).
- Known open items carried forward (not blocking acceptance as given): manifest.csv defect D1 (two unquoted commas, 8 fields for 6 columns; Asset Curator to fix); only a standing idle exists (no seated idle, crutch walk, turn or sit-down); no Unreal import or portrait; Critic B1 to B4 and Style M1, M4, M2, M5 optional items (`work/T001/review/s008/assessment.md`); how the Beggar learns of events is still unsettled (GDD open item).
- Style references: none added (the user's reply named no files).
