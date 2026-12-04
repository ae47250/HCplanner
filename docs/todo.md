# HCplanner to-do list

Goal: make HCplanner as trustworthy and accurate as it can be, apart from the questions only the Registrar can answer
(`docs/registrar-questions.md`, on hold). Items come from what worked in EconPlanner and PathFinder (review of Dec 1, 2026).
Replace a line's status when it changes; do not add a second line below it.

| # | Item | Why it matters | Who | Status |
|---|---|---|---|---|
| 1 | Compare HCplanner with Hanover's own degree audit (MyHanover What-If) for 4-6 majors, de-identified | The Registrar's audit is the closest thing to a right answer; it may settle some Registrar questions without asking (PathFinder `docs/PURDUE_OFFICIAL_AUDIT_INTAKE.md`) | Agust supplies audits (needs his MyHanover access; student records do not pass through Claude); Claude compares and fixes | Maybe; not started |
| 2 | Add the real 2026-27 class schedule as evidence of when courses are offered | Terms now come only from catalogue wording such as "offered every other year" (EconPlanner `policy/schedules/`) | Agust sends the schedule; Claude builds it in | Done Dec 1, 2026: 2026-27 terms, sections, class times and labs are hard rules (final schedule); later years use the 2025-26 and 2026-27 terms as estimates |
| 3 | Plan for students who have already started: completed courses, AP/transfer credit, standing | Most advising is for current students; HCplanner plans only for a new first-year student (EconPlanner's 50 fictional test students) | Claude | Done Dec 1: completed courses, other credit, next term, entry years 2022-2030 with a catalogue-year note; 20 fictional students pass; sweep adds 146 follow-the-plan students, 0 fail (see README) |
| 4 | Run thousands of input combinations through the independent checker | 202 fixed plans were checked; many combinations never were (EconPlanner `tests/economics-properties.test.js`) | Claude | Done Dec 1: `tests/sweep.py`, 1,467 combinations, 1,454 pass, 13 correctly refused (minor in the major's own discipline), 0 fail. First run found 6 failures, fixed (see README) |
| 5 | Check that engine, live site and the ChatGPT tool show the same plan, numbers and notes | Nothing tested that every screen agrees (EconPlanner report-consistency test) | Claude | Done Dec 1: `tests/check_parity.mjs`, 12 samples; first run found live and local plans differing (solver ties), fixed |
| 6 | Yearly catalogue update checklist and reminder (2027-28 catalogue) | HCplanner covers 2026-27 only; nothing says when it goes stale (PathFinder May 20 rollover) | Claude | Done Dec 1: docs/yearly-update.md (steps in order, each with a check) |
| 7 | Advisor review: an advisor checks real plans for 3-4 majors before the Provost sees it | No human expert has reviewed plans yet | Agust | Not started |
| 8 | Registrar and department questions (48: 41 Registrar, 6 department, 1 answered) | Rules the catalogue leaves unclear; each prints in the plans it affects | Agust decides when | On hold |
| 9 | Nursing (1+2+1 with Ivy Tech): show the pathway as blocks instead of "No term plan" | A Nursing student gets a course list but no picture of the four years; the Hanover-side courses in the plan (21.75 units) are more than two normal Hanover years hold (18), and the plan does not say so | Claude; the Nursing director should still confirm the Year 1 order | Done Dec 4 (Agust: build it, with Year 1 labelled a suggested order) |
| 10 | Double majors: a second major on the form (two BA majors; BS waits for Registrar question 22) | Secondary Education students must pair Education with a teaching-subject major; today that major is left out and the free-elective number is too high | Claude | Done Dec 3 (Agust chose this after the Dec 1 finish line): form v24, `--major2`, checker rules, 277 pairs in the sweep |


Finish line (Dec 1, 2026, agreed with Agust): after items 3 and 6 and one blind "is it any good" review, no new features. Only defects found in the advisor trial (item 7) or the review get fixed.

Dec 1 (later): Agust chose to build the two items the blind review left open (transfer students; course order and wording). Done; see README "Transfer students, course order and wording".
