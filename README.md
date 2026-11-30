# EZPZ English: TOEIC-style Item Bank

Production kit for writing original TOEIC-style items. Nothing here is copied from ETS material.

```
prompts/
  _system.md        Rules for every Part: style, distractor codes, difficulty scale, JSON schema
  part1.md … part7.md   Per-Part spec + output format (fill in {{placeholders}})
items/
  part1/P1-001.json Trial set: 6 Part 1 items (photos in photos/)
  part1/P1-002.json Practice bank: 4 more Part 1 items (photos in photos/)
  part2/P2-001.json Trial set: 25 Part 2 items
  part3/P3-001.json Trial set: 13 conversations / 39 Part 3 items (2 three-speaker, 3 with graphics)
  part4/P4-001.json Trial set: 10 talks / 30 Part 4 items (3 with graphics)
  part5/P5-001.json Trial set: 30 Part 5 items
  part6/P6-001.json Trial set: 4 texts / 16 Part 6 items
  part7/P7-001.json Trial set: 15 sets / 54 Part 7 items (10 single, 2 double, 3 triple)
audio/
  part1/ … part4/   exam track, practice tracks, manifest.json per set (generated)
photos/
  <item_id>.jpg       Part 1 photos (Google Flow, 1200x896), batch-01-prompts.md = prompts + checks
review/
  index.html, review-items.json   the review page (published as an artifact) and its data
course/toeic-foundation/
  README.md          course design (Thai): 24 lessons, video vs sheet, placement -> path rules
  syllabus.json      lesson data for the app
  lessons/L01/       course intro: video-script, sheet (no items)
  lessons/L02/       Part 1 people lesson: video-script, sheet, drill.json (20), practice (10), minitest (6); photos from batch-02
  lessons/L04/       Part 1 objects/scenes: video-script, sheet, drill (20), practice (10), minitest (6); photos from batch-03
  lessons/L05/       tenses: video-script, sheet, rules.json (T1-T6), practice (14), minitest (10)
  lessons/L06/       office vocabulary: video-script, sheet (45 words), rules.json, drill (20), practice (14), minitest (10)
  lessons/L07/       Part 2 Wh- questions: video-script, sheet, drill (20), practice (12), minitest (10)
  lessons/L08/       subject-verb agreement + pronouns: video-script, sheet, rules.json (G1-G5), practice (14), minitest (10)
  lessons/L09/       Part 2 sound-alike / repeated-word traps: video-script, sheet, drill (20), practice (12), minitest (10)
  lessons/L10/       Part 2 Yes/No, choice, requests, statements: video-script, sheet, drill (20), practice (12), minitest (10)
  lessons/L11/       prepositions + conjunctions: video-script, sheet, rules.json (C1-C5), practice (14), minitest (10)
  lessons/L12/       HR / finance / purchasing vocabulary: video-script, sheet, rules.json (V1-V5), drill (20), practice (14), minitest (10)
  lessons/L03/       full sample lesson: video-script.md, sheet.md, practice.json (14), minitest.json (10)
player/
  index.html         lesson player prototype (artifact): course map + built lessons; data from export_lesson_player.py
mockup/
  home.html          homepage mockup + 15-item adaptive placement test (placement-items.json, audio/)
tools/
  validate_set.py       Checks a set against the blueprint (schema, key balance, type mix, difficulty mix, Part rules)
  audio_common.py       Voice map + TTS + ffmpeg assembly shared by the audio builders
  build_audio_part1.py  Part 1 audio (statements; 5 s gap)
  build_audio_part2.py  Part 2 audio
  export_review_data.py Flattens every set into review/review-items.json for the review page
  build_audio_part3.py  Part 3 audio (multi-speaker; graphic questions get a 12 s gap, others 8 s)
  build_audio_part4.py  Part 4 audio (single speaker; same gaps as Part 3)
  export_placement_pool.py  Item pool + audio for the homepage placement test
  build_audio_drill.py  Lesson drill audio (normal + 0.8x) -> audio/course/<set_id>/
  export_lesson_player.py  Bundles built lessons into player/ (course.json + photos + audio); re-run after lesson edits
  draft_replies.py      Personal Thai reply (result + study plan + path link) per tester from the form CSV -> pilot/replies-<date>.md (keep local: has contacts)
  summarize_responses.py  Pilot report from the trial Google Form CSV (item gaps vs author level, goals, ratings)
  course_path.py        Placement result -> course pick + per-lesson status (core / focus / test_out)
```

Audio: `python tools/build_audio_part3.py items/part3/P3-001.json` (needs `pip install edge-tts` and ffmpeg).
edge-tts is for prototypes only; switch to Azure Speech (same voice names) before selling.

## How to generate a set with AI
1. Send `prompts/_system.md` as the system prompt.
2. Send the Part prompt as the user message, with every `{{placeholder}}` filled in.
3. Save the JSON output under `items/partN/`.
4. Run the validator, then have a person review the set (QA checklist in `_system.md`).

```
python tools/validate_set.py items/part5/P5-001.json
```

## Item lifecycle
`draft` → `reviewed` (editor + native check) → `pilot` (shown in practice mode, not scored) → `active` (member timed sets) → `retired_free` (after ~6 months, moved to the free untimed pool)

Legal: say "TOEIC-style" only, never use the logo, and always include
"TOEIC is a registered trademark of ETS. EZPZ is not affiliated with ETS."
