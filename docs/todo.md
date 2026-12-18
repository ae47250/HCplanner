# HCplanner to-do list

Goal: make HCplanner as trustworthy and accurate as it can be, apart from the questions only the Registrar can answer (docs/registrar-questions.md, on hold). Items come from what worked in EconPlanner and PathFinder (review of Dec 1, 2026).
Updated Dec 18, 2026 (final round). One row per item. When an item is done, move its row to docs/done.md; do not add a second line.
Full earlier detail of every item, and all finished work: docs/done.md.

## Now

- **Waiting on Agust:** ask the Engineering Director question 52 (H); the minor form and the culminating course for Kinesiology BS and Sports Management BA (AE, question 56).
- **Next:** the Vice Provost sample (P).

## Open

| # | Item | Who | Status |
|---|---|---|---|
| AI | Branch cleanup. Dec 16, 2026 (checked on GitHub): claude/explore-round, claude/ep1, claude/ep1-fix, claude/todo-ep1, codex/ep2 and claude/todo-ep2 are deleted. Left: codex/ep2 (pull request #73 merged), claude/early-ap, claude/early-transfer, claude/display-a, claude/todo-display, claude/notices-rank, claude/rank-wording, claude/trust-round and claude/final-round (once its pull request is merged); in HanoverGuide, claude/hc-scope-ep2 and claude/compare-rule. Turning on "Automatically delete head branches" in this repository's settings ends this item for good, as in EconPlanner. | Agust | Open |
| P | Printed HCplanner sample for the Vice Provost meeting (the PDF-matches-card check is done: form and print must now be identical, PR #60) | Claude | Open |
| 16R | Ask the Registrar: does MAT 113 count in Economics' 7 courses of its own? (not yet in docs/registrar-questions.md) | Agust (Registrar) | Open |
| H | Engineering BS: language pair stays in Year 2 (class times clash with MAT 122 and PHY 186) | Agust asks the Engineering Director (question 52 in docs/registrar-questions.md) | Decided Dec 16 (Agust): leave the planner as is; waiting on the Director |
| AG | Does the Registrar's one-shared-course rule govern, or the catalogue? | Agust (Registrar) | Open |
| 8 | Registrar and department questions (docs/registrar-questions.md) | Agust | On hold |
| AE | One button fills the Registrar's major and minor declaration forms, for every major. EconPlanner's explore-round pull request of Dec 16, 2026 does it for Economics; once merged, its `lib/forms/major-declaration.js` holds the form's field names. Blocked on people: (1) the minor form; (2) the culminating course for Kinesiology BS and Sports Management BA (question 56 in docs/registrar-questions.md, for the departments). Dec 18, 2026: the owner named the culminating course for Chemistry BA (CHE 471 or 472) and BS (CHE 472), Data Science (DSCI 452 or 471), English (Literary Studies: ENG 461 or 471, Creative Writing: ENG 471), Gender Studies (GNDS 471) and Kinesiology BA (KIP 463), now marked in the data; every marked culminating course is planned in the final year only. | Agust gets the minor form and the two departments' answers, then one code round | Blocked |
| CPU | Vercel processing time. Dec 17, 2026: the free plan's 4 hours a month were almost used up (HCplanner 77 percent). Dec 18 chat round (branch claude/chat-round): a ranking now runs 51 planner runs instead of 94 (each count no longer runs a second, cautious plan only to word a note; the student's own plan runs once), and the same ranking for the same student within 30 minutes runs none. The account is on Vercel Pro since Dec 18, 2026. Left: every ordinary plan_major call still runs that second plan when a course counts twice; a ranking with study abroad can run up to 3 extra plans per term check. Never test rankings against the live site. | Claude the code | Open |
| Y1F | Question for Agust (from TR2 item 10, Dec 18, 2026): Year 1 Fall is planned at 3.5 units with no free class even when free units remain. That is the lighter-first-Fall rule (engine/termsched.py, the normal_first_year rule, commit 9e13f4f). Adding a 1-unit class of the student's choice would make 4.5 units, which needs the advisor's approval. Keep 3.5 units, or plan the extra class? | Agust | Waiting |
| FR | Findings from the final round (Dec 18, 2026), not built: (1) the One Year Early plan with ECO 221 moved (Economics BA, precalc, 4 AP units) did not time out again: 1.9 seconds locally, 3.4 to 6.5 seconds on the live server in four tries; the once-off time-out was not reproduced, and the retry that could pass 60 seconds is fixed; (2) a nickname with no degree or major/minor word, such as "poli sci", gives the major when there is also a minor of that name, as the full name does; the minor needs "poli sci minor" or the minors field; (3) keeping ECO 224 out of the final May reshapes the Economics BA basic plan (ECO 224 shares Year 3 May with HFA 096 at 1.25 units, Year 2 Fall is full), so three move tests now pick their plan or term from the current plans (tests/check_editing.py, ED02 in tests/edge_cases_histories.json, the ECO 213 move in tests/check_reply.mjs). | Claude | Later |
| AT | Alternating-term course before a final-year capstone: ECO 214 (Fall one year, Winter the other) can land in Year 4 Fall right before ECO 461 (Winter Year 4); if it runs in Winter that year, ECO 461 slips. Remedy: apply the last-year offering-risk weight (engine/termsched.py ~420) to courses that ran in different terms in the two schedule years and are prerequisites of a final-year course. Not built. | Claude | Later |
| AR | Two design risks named by ChatGPT, Dec 17, 2026, for a later look: the planner and its independent checker read the same data files, so a wrongly entered rule passes both (the remedy is item 1, real degree audits); the form rebuilds part of the schedule from the plan's text though checked data exists. | Claude | Later |
| 16T | Ask the Registrar: is another school's practicum ever accepted as THR 051? Is the 50 percent of a major's or minor's courses counted over the required courses or over every course taken in the area? | Agust (Registrar) | Open |
| 1 | Compare about 10 plans with real MyHanover degree audits | Agust | Not started |
| 7 | An advisor checks plans for 3-4 majors; a small student pilot | Agust | Not started |

## Working rules

AGENTS.md (in this repository) holds the rules for coding agents. Also: Claude reviews every test change in an agent pull request; every element of an approved prototype goes on the build checklist; long sweeps run once, at the end; every refusal says why and what works; a reviewer checks the wording of reports to Agust.
