# HCplanner to-do list

Goal: make HCplanner as trustworthy and accurate as it can be, apart from the questions only the Registrar can answer (docs/registrar-questions.md, on hold). Items come from what worked in EconPlanner and PathFinder (review of Dec 1, 2026).
Updated Dec 16, 2026. One row per item. When an item is done, move its row to docs/done.md; do not add a second line.
Full earlier detail of every item, and all finished work: docs/done.md.

## Now

- **Released Dec 16, 2026:** Round 4 (PR #60, form v49) and the last small round (PR #67, form v50: Registrar line moved to the end of the chat reply, "Change your choices" clears the chat's old plan, thin outline on the economics guide). Both checked live; ChatGPT tools refreshed.
- **Waiting on Agust:** merge the explore-round pull request; ask the Engineering Director question 52 (H); the minor form and 8 culminating courses (AE).
- **Next:** two code rounds, EP1 (regular checks) then EP2 (long sweep, once). Open besides: Vice Provost sample PDF (Claude), Registrar and Director questions, people checks.

## Open

| # | Item | Who | Status |
|---|---|---|---|
| AI | Branch cleanup: after the explore-round pull request merges, delete branch claude/explore-round. Every other branch was deleted by Dec 16, 2026 (checked on GitHub). Turning on "Automatically delete head branches" in this repository's settings ends this item for good, as in EconPlanner. | Agust | Open |
| P | Printed HCplanner sample for the Vice Provost meeting (the PDF-matches-card check is done: form and print must now be identical, PR #60) | Claude | Open |
| 16R | Ask the Registrar: does MAT 113 count in Economics' 7 courses of its own? (not yet in docs/registrar-questions.md) | Agust (Registrar) | Open |
| H | Engineering BS: language pair stays in Year 2 (class times clash with MAT 122 and PHY 186) | Agust asks the Engineering Director (question 52 in docs/registrar-questions.md) | Decided Dec 16 (Agust): leave the planner as is; waiting on the Director |
| AG | Does the Registrar's one-shared-course rule govern, or the catalogue? | Agust (Registrar) | Open |
| 8 | Registrar and department questions (docs/registrar-questions.md) | Agust | On hold |
| AE | One button fills the Registrar's major and minor declaration forms, for every major. EconPlanner's explore-round pull request of Dec 16, 2026 does it for Economics; once merged, its `lib/forms/major-declaration.js` holds the form's field names. Blocked on people: (1) the minor form; (2) the culminating course for 8 majors. The form has a printed Culminating Experience line, and the 2026-27 data marks that course for 41 of 51 majors. Communication's is named in the catalogue (COM 461 or 463) but not marked in its tracks. For Chemistry BA and BS, Data Science, English, Gender Studies, Kinesiology BA and BS and Sports Management the catalogue's requirement sentence does not say which course it is. | Agust gets the minor form and names those culminating courses, then one code round | Blocked |
| EP1 | Bundle 1, regular checks only (nothing here changes how plans are built). Owner rule, Dec 16, 2026: EconPlanner is a subset of HCplanner and the two behave the same. (a) Course facts: who teaches a course and when it meets, a lookup like EconPlanner's `course_info`, from the Registrar schedule files already in this repo. (b) A printed date on the print view. Copy EconPlanner's behaviour and wording. The chat rules (alternatives one plan at a time, no picks, say what changed) are in the explore-round pull requests of Dec 16 and need no further work once those merge. Do this before the Vice Provost sample (P). | Claude or Codex, one round | To do |
| EP2 | Bundle 2, long sweep run once (both change how plans are built): study abroad in a chosen term and early graduation, for every major, as EconPlanner does them for Economics. | Claude or Codex, one round | To do, after the Vice Provost sample unless the owner wants it shown there |
| 1 | Compare about 10 plans with real MyHanover degree audits | Agust | Not started |
| 7 | An advisor checks plans for 3-4 majors; a small student pilot | Agust | Not started |

## Working rules

AGENTS.md (in this repository) holds the rules for coding agents. Also: Claude reviews every test change in an agent pull request; every element of an approved prototype goes on the build checklist; long sweeps run once, at the end; every refusal says why and what works; a reviewer checks the wording of reports to Agust.
