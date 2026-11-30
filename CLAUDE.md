# EZPZ English

Use the project skill `.claude/skills/ezpz-english/SKILL.md` for every task here (repo map, pipeline, QC, deploy).
Human handover notes in Thai: `HANDOFF.md`. Owner requirements and decisions: `REQUIREMENTS.md` (follow them; ask the owner before changing any).

- Never commit or publish tester personal data (Google Form CSV exports, `pilot/replies-*.md`).
- All test items are original EZPZ content; never copy real exam questions.
- Phase 1 site = free tests only; `tools/build_site.py` must not ship course data.
- After editing items: apply_patches → export_lesson_player → sync_pages → export_review_data → qc_items (all 0).
- Reply to the owner in Thai.
