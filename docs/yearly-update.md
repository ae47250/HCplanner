# Yearly update: when the 2027-28 catalogue comes out

HCplanner reads only the 2026-27 catalogue. Every year the catalogue changes (new courses, new prerequisites, changed
majors and Core lists), so the data must be rebuilt and every hand-made correction re-checked. Do the steps in order;
each ends with a check that must pass before the next.

## 0. Decide first (Agust)
- **Which students get which catalogue.** The catalogue (p.1 in 2026-27) says the Core and degree requirements are those
  of the year a student first enrolled, and the major's are those in effect when it was declared. Choose: (a) switch
  everyone to 2027-28 and keep the CATALOGUE YEAR note, or (b) keep the 2026-27 data for students who entered in Fall
  2026 and plan by entry year. (b) is more accurate and more work.
- **Get the new catalogue PDF** from Hanover and the updated HC-PF program cards (HC-PF repo, `data/hanover-source/cards`).

## 1. New data folder
- Copy `data/2026-27` to `data/2027-28`. Replace the PDF text: `catalogue-2027-28.txt` (text with page breaks kept).
- Point the code at the new folder. Every file that names it:
  `grep -rln "data/2026-27\|2026-27" --include=*.py --include=*.js --include=*.mjs . | grep -v node_modules`
  Check: the same command with `2027-28` lists the same files, and the `2026-27` one lists none (unless you chose (b)).

## 2. Rebuild everything built from the catalogue (scripts/)
Run each `scripts/build-*.py` (each says its inputs on its first lines): catalogue-courses, core-map, cross-listed,
exclusions, not-for-major, offerings, prerequisites, restricted, minors, majors (from the HC-PF cards), then
requirements-map and conflict-list. Check: each prints its counts; compare with last year (a big drop means the
catalogue's layout changed and the script needs fixing, not that courses vanished).

## 2b. New Registrar schedule (every year, also mid-year if it changes)
- Get the next year's course schedule CSV from the Registrar (same columns as `All_depts_2026-2027_registrar.csv`) and
  ask whether it is final. Keep the CSVs outside the repository (they name instructors).
- Run `python3 scripts/build-schedule.py <last year csv> <new year csv>`. It rewrites `schedule.json` (terms both years,
  sections, class times and labs for the new year).
- In `engine/termsched.py` set `KNOWN_AY` to the new year's Fall (2027), and change the "2026-27" wording in the notes,
  in `engine/optimize.py` (the 2026-27-only rule and `_S26`), `api/_common.py`, `tests/oracle/check_plan.py`
  (`ay == 2026`) and `app/api/mcp/route.js`.
- Look again at the rows the builder cannot pair: lab sections whose letter matches no lecture section, and
  comprehensive exams missing from the schedule.
Check: `python3 tests/check_students.py` (C1-C3) and `tests/oracle/faults_per_rule.py` pass.

## 3. Re-check every hand-made correction (the risky part)
These files hold facts the catalogue does not print or gets wrong. Each entry has a source. For every entry, check it
against the new catalogue; delete it if the catalogue now says it, change it if the rule changed, keep it otherwise:
- `prerequisite-overrides.json`, `rulings.md` (department rulings; ask the department if unsure)
- `unit-overrides.json`, `slot-overrides.json`, `major-additions.json`, `major-recommended.json`
- `majors-only.json`, `order-rules.json`, `offering-overrides.json`, `track-renames.json`, `totals-notes.json`
- HAND entries inside `scripts/build-prerequisites.py`
- Hand-written majors in `data/2027-28/majors/` (they replace the auto-converted ones)
- The Registrar question list (`docs/registrar-questions.md` and `data/2026-27/core-conflicts-for-registrar.md`): close the ones the new catalogue answers.
Check: no entry is left unreviewed (mark each with the new year in its note).

## 4. Run all tests
`python3 tests/check_plans.py`, `tests/oracle/run_all.py`, `tests/oracle/faults_per_rule.py`, `tests/check_students.py`,
`tests/check_totals.py <cards dir>`, `tests/check_quotes.py <cards dir>`, `tests/sweep.py`, then after deploying
`node tests/check_parity.mjs`. Check: all pass. Expect `tests/students.json` to need new course codes where courses
were renumbered; change the student, never the expected rule.

## 5. Words that name the year
Search for "2026-27", "Fall 2026" and "2026" in `web/planner-widget.js`, `app/api/mcp/route.js`, `README.md` and the
plan notes in `engine/optimize.py`; update the start-year list in the form; run `npm run build:widget`.
Check: GitHub's "built form matches source" step passes.

## 6. Publish
Commit, push (the live site updates), refresh tools in ChatGPT (Plugins → HCplanner → Settings → Refresh tools), and run
one plan in ChatGPT for a first-year and one for a started student. Check: both show the new catalogue year.
