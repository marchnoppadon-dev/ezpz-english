---
name: ezpz-english
description: How to work on EZPZ English (Thai English-test website + goal-based courses). Use for any task in this repo - adding or fixing test items and lessons, building audio, rebuilding the pages, running QC, or deploying the phase-1 site to ezpzenglish.xyz.
---

# EZPZ English - working guide

EZPZ English is a Thai-language English learning product: free placement / exam-style tests first, then goal-based
courses (TOEIC, civil service ก.พ., TCAS TGAT/A-Level, ครูผู้ช่วย, study abroad / IELTS-style, job English, grammar from zero).
Learners are Thai adults and students. All explanations are in Thai; exam content is in English.

Live site (phase 1 = free tests only): https://ezpzenglish.xyz. One public repo `marchnoppadon-dev/ezpz-english` holds
everything: the source at the root and the built website in `docs/` (GitHub Pages serves `main:/docs`).

Product requirements and every owner decision (phases, pricing model, test rules, design, Google Form ids): `REQUIREMENTS.md`.

## Hard rules (read first)

1. **Never commit or publish personal data.** Tester contacts arrive in a Google Form; exports (`*.csv`) and
   `pilot/replies-*.md` stay local and are git-ignored. Never put names, emails or phone numbers in URLs, code or commits.
2. **Every item is original EZPZ content.** Never copy real ETS / IELTS / ก.พ. / ทปอ. questions. Style-alike only.
3. **Phase 1 ships tests only.** `tools/build_site.py` builds a test-only site (`window.EZPZ_TEST_ONLY`) and must not
   copy course bundles (course.json, gov.json, grammar.json ...). Its assert enforces this; do not weaken it.
4. **Keep the verification files**: `docs/CNAME` and `docs/googlea17995944ffddcd5.html` are written by build_site.py.
   Removing them breaks the custom domain / Google Search Console ownership.
5. After editing items, always run the pipeline + QC below before publishing. QC should report 0 in every category.

## Repo map

| Path | What it is |
|---|---|
| `items/part1..part7/` | TOEIC-style item sets (P1-001.json ...), schema per Part; blueprint prompts in `prompts/` |
| `items/gov, uni, starter, booster, kru, job, abroad, grammar/` | Free tests, mocks and exit tests per course (KP-001, UT-001, AB-003 IELTS mock, GZ-001 ...) |
| `items/patches/*.json` | Post-hoc fixes applied by `tools/apply_patches.py` (rerun after any generator overwrites a set) |
| `course/<course>/` | `syllabus.json`, `README.md`, `lessons/<ID>/` with `sheet.md`, `video-script.md`, `rules.json`, `practice.json`, `minitest.json` (+ `drill.json`) |
| `tools/` | Pipeline scripts (below) |
| `tools/generators/` | The Python scripts that originally wrote lessons and sets (`make_*.py` + `*_common.py`). Re-running one overwrites its output files; then rerun apply_patches |
| `audio/` | Generated TTS clips (edge-tts) per set; rebuilt by `tools/build_audio_*.py` |
| `photos/` | Part 1 photos (generated in Google Flow, 1200x896 jpg) |
| `player/index.html` | **Source** of the lesson/test page app (one HTML file, vanilla JS). Data bundles next to it are generated |
| `mockup/home.html` | **Source** of the homepage (dark animated test-card hero + built-in 15-item adaptive placement test) |
| `mockup/assets/` | Logo (`logo-dark.png`, `logo-light.png`) and E icons |
| `review/index.html` | Source of the tutor review page; `review-items.json` is generated |
| `brand/` | Logo sources and options (3D balloon logo from Google Flow) |
| `club/` | Club game prototype (not in phase 1) |
| `DEPLOY-PHASE1.md` | How the live site is built and pushed |

Generated but committed too (so the repo is complete without running anything): `player/*.json`, `player/audio`,
`player/photos`, `booster-page/`, `abroad-page/`, `grammar-page/`, `review/review-items.json`, `docs/` (the live site).
Rebuild them with the pipeline instead of hand-editing them.

## Course IDs

| Course | Folder | Lesson IDs | Page route |
|---|---|---|---|
| TOEIC Foundation | `toeic-foundation` | L01-L24 (L24 = Full Mock 200) | `#map`, `#l01` |
| EZPZ Starter (before Foundation) | `toeic-starter` | S01-S12 | `#starter` |
| TOEIC Booster 550→750+ | `toeic-booster` | B01-B16 | `#booster` |
| ภาษาอังกฤษสอบราชการ (ก.พ.) | `gov-english` | G01-G12 | `#gov` |
| TGAT1 + A-Level | `uni-english` | U01-U16 | `#uni` |
| ครูผู้ช่วย วิชาเอกอังกฤษ | `kru-english` | K01-K10 | `#kru` |
| Job Ready English | `job-english` | J01-J08 | `#job` |
| ไปเรียนต่อ (IELTS-style) | `abroad-english` | A01-A12 (A12 = IELTS Full Mock AB-003) | `#abroad` |
| Grammar Zero (tenses from zero) | `grammar-zero` | Z01-Z20 (Z20 = exit test GZ-001) | `#grammar` |

Free test routes: `#short` (TOEIC 40), `#kp` (ก.พ. 25), `#tgat`, `#alevel`, `#krutest`, `#abroadtest`; test-only site adds `#mock200`.

## Pipeline (run from the repo root, Python 3.12, `-X utf8` on Windows)

```
python -X utf8 tools/apply_patches.py          # apply items/patches to every set
python -X utf8 tools/export_lesson_player.py   # build player/*.json bundles + copy audio/photos
python -X utf8 tools/sync_pages.py             # copy player code into booster-page / abroad-page / grammar-page
python -X utf8 tools/export_review_data.py     # review/review-items.json (every item, all courses)
python -X utf8 tools/qc_items.py               # QC: DUP PAS OPT LONG ECHO NOTE KEYS BLANK CLUB -> all should be 0
```
QC writes `review/qc-report.md`. Validate a TOEIC set against its blueprint with `tools/validate_set.py`.

Audio: `pip install edge-tts`, then e.g. `python tools/build_audio_part2.py items/part2/P2-004.json`
(`--force` to rebuild). Clips are cached; edge-tts sometimes returns empty files - the scripts delete them and you rerun.

Preview locally: `python -m http.server 8765 --directory player` (lesson page), `--directory mockup` (homepage),
`--directory docs` (the deploy build).

## Item conventions

- Sentence item: `stem` with exactly one `______`, `options` A-D, `key`, `rationale_th`, `distractor_notes_th`
  (a Thai reason for **every** wrong option - QC NOTE checks this), `trick_th` + `trick_level` (solve / narrow / meaning / strategy),
  `difficulty_level` 1-9, `cefr`.
- Balance answer keys inside a set (QC KEYS); never let the key be much longer than the distractors (QC LONG);
  the key must not repeat a stem word that no distractor repeats (QC ECHO).
- IELTS mock AB-003 also uses `format: gap` (typed answers, `answers` list of accepted forms) and `format: match`
  (shared letter box); groups carry `tasks` for the real IELTS layout.
- Thai writing: plain, short sentences; explain *why* each wrong option is wrong; show a fast trick.

## Adding or changing a lesson

1. Edit (or generate) files in `course/<course>/lessons/<ID>/` and the lesson entry in `syllabus.json`.
   Grammar Zero pattern: `tools/generators/gz_common.py` + `make_gz_w*.py` (rows = right answer + 3 wrong answers with reasons; key letter rotates).
2. Run the pipeline + QC. Fix every QC line.
3. Preview the page, then republish / redeploy.

## Deploying the live site (phase 1)

```
python -X utf8 tools/build_site.py          # writes docs/
git pull --rebase && git add -A && git commit -m "..." && git push
```
GitHub Pages rebuilds in 1-2 minutes. DNS is at Namecheap (4 GitHub A records on `@`, CNAME `www`, Google TXT).
GitHub may commit to `main` itself (e.g. the CNAME file when the custom domain is changed), so always pull first.
The repo is public: everything in it (courses, answer keys) is readable by anyone. Never commit tester data.

## Images (Google Flow)

Photos and the logo were made in Google Flow (Nano Banana model, 4:3, x4). Write one English prompt per photo;
Flow is weak at lettering on signs. Convert results to 1200x896 jpg in `photos/`. `tools/logo_cutout.py` makes
transparent PNGs from white-background renders.

## Status (2026-11-30)

- Live: phase-1 site with 8 free tests, new 3D balloon logo, Google Search Console verified + sitemap.
- Built but not open: 9 courses, 130 lessons, ~3,600 items.
- Next: tester pilot (30-50 people, `pilot/pilot-kit.md`), privacy/PDPA page, lesson videos (scripts ready),
  tutor review of items, membership/login/payment for phase 2, move hosting to Cloudflare Pages before selling.
