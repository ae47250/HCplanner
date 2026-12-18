# HCplanner to-do list

Goal: make HCplanner as trustworthy and accurate as it can be, apart from the questions only the Registrar can answer (docs/registrar-questions.md, on hold). Items come from what worked in EconPlanner and PathFinder (review of Dec 1, 2026).
Updated Dec 18, 2026. One row per item. When an item is done, move its row to docs/done.md; do not add a second line.
Full earlier detail of every item, and all finished work: docs/done.md.

## Now

- **Released Dec 16, 2026:** Round 4 (PR #60, form v49) and the last small round (PR #67, form v50: Registrar line moved to the end of the chat reply, "Change your choices" clears the chat's old plan, thin outline on the economics guide). Both checked live; ChatGPT tools refreshed.
- **Waiting on Agust:** ask the Engineering Director question 52 (H); the minor form and 8 culminating courses (AE).
- **Dec 16, 2026, evening:** the explore-round pull request is merged (#69). Vercel now builds only `main` (`vercel.json`, PR #74): work branches get no preview build, because previews used up the 100-a-day free limit. A branch made before PR #74 (codex/ep2) keeps getting previews until it is updated from `main`.
- **Released Dec 17, 2026:** PR #78 (form v53: AP credit no longer blocks the one-year-early plan), PR #79 (form v54: transfer students may graduate early) and PR #80 (form v59: one-line plan choices, four-line plan header with minors at the major's size, form in titled groups with round buttons, one certificate checkbox, study abroad in Year 3 Fall or Winter only with Winter keeping that May free, plain-word notices with a guard test). Each checked live in the planner and on the Guide page; ChatGPT tools refreshed.
- **Released Dec 17, 2026, afternoon:** PR #82 (form v60: plain notices for refused moves and swaps, with a close button, plan kept; chat values understood as a student says them; compare_programs ranks every minor, second major or other major, items RM and NC) and HanoverGuide PR #28 (the Guide chat uses that ranking). Checked live in the planner and in the Guide chat; ChatGPT tools refreshed. Vercel firewall rule "HCplanner rankings cap" (10 rankings a minute per source) published.
- **Next:** the Vice Provost sample (P).

## Open

| # | Item | Who | Status |
|---|---|---|---|
| AI | Branch cleanup. Dec 16, 2026 (checked on GitHub): claude/explore-round, claude/ep1, claude/ep1-fix, claude/todo-ep1, codex/ep2 and claude/todo-ep2 are deleted. Left: codex/ep2 (pull request #73 merged), claude/early-ap, claude/early-transfer, claude/display-a, claude/todo-display, claude/notices-rank, claude/rank-wording and claude/trust-round; in HanoverGuide, claude/hc-scope-ep2 and claude/compare-rule. Turning on "Automatically delete head branches" in this repository's settings ends this item for good, as in EconPlanner. | Agust | Open |
| P | Printed HCplanner sample for the Vice Provost meeting (the PDF-matches-card check is done: form and print must now be identical, PR #60) | Claude | Open |
| 16R | Ask the Registrar: does MAT 113 count in Economics' 7 courses of its own? (not yet in docs/registrar-questions.md) | Agust (Registrar) | Open |
| H | Engineering BS: language pair stays in Year 2 (class times clash with MAT 122 and PHY 186) | Agust asks the Engineering Director (question 52 in docs/registrar-questions.md) | Decided Dec 16 (Agust): leave the planner as is; waiting on the Director |
| AG | Does the Registrar's one-shared-course rule govern, or the catalogue? | Agust (Registrar) | Open |
| 8 | Registrar and department questions (docs/registrar-questions.md) | Agust | On hold |
| AE | One button fills the Registrar's major and minor declaration forms, for every major. EconPlanner's explore-round pull request of Dec 16, 2026 does it for Economics; once merged, its `lib/forms/major-declaration.js` holds the form's field names. Blocked on people: (1) the minor form; (2) the culminating course for 8 majors. The form has a printed Culminating Experience line, and the 2026-27 data marks that course for 41 of 51 majors. Communication's is named in the catalogue (COM 461 or 463) but not marked in its tracks. For Chemistry BA and BS, Data Science, English, Gender Studies, Kinesiology BA and BS and Sports Management the catalogue's requirement sentence does not say which course it is. | Agust gets the minor form and names those culminating courses, then one code round | Blocked |
| LV | Three older problems found on the live planner Dec 17, 2026, not fixed yet: (1) a made-up completed course such as "ZZZ 999" lowers the free-course count instead of being refused; (2) the confirmation text after a swap is garbled; (3) swapping in a course that is already in the plan succeeds with an empty message. | Claude | To do |
| CPU | Vercel processing time. Dec 17, 2026: the free plan's 4 hours a month were almost used up (HCplanner 77 percent). Dec 18 chat round (branch claude/chat-round): a ranking now runs 51 planner runs instead of 94 (each count no longer runs a second, cautious plan only to word a note; the student's own plan runs once), and the same ranking for the same student within 30 minutes runs none. Left: every ordinary plan_major call still runs that second plan when a course counts twice; a ranking with study abroad can run up to 3 extra plans per term check; Agust decides on Vercel Pro. Never test rankings against the live site. | Agust decides on Vercel Pro; Claude the code | Open |
| TR2 | Found by reviewers in the Dec 17 trust round, not built: (1) Business 305 entered twice counts once, no message; (2) one form test would not notice a deleted button; (3) the extra-tuition note is hard to read and gives no dollar figure (catalogue p.208: $5,137 per extra unit); (4) the plan's own term rows still read "= 5 of 4"; (5) a mid-year transfer can be told "no four-year schedule fits" only because of the Year 1-2 language rule; (6) a student exactly at 18 transferred units is not told there is no slack; (7) "Next registration" names Fall even when the plan starts in Winter; (8) small wording: "the student" in the catalogue-year note, "(owner rule)", "Declare minors" with no minor; (9) rankings do not pass on the half-at-Hanover option. | Claude | To do |
| AR | Two design risks named by ChatGPT, Dec 17, 2026, for a later look: the planner and its independent checker read the same data files, so a wrongly entered rule passes both (the remedy is item 1, real degree audits); the form rebuilds part of the schedule from the plan's text though checked data exists. | Claude | Later |
| 16T | Ask the Registrar: is another school's practicum ever accepted as THR 051? Is the 50 percent of a major's or minor's courses counted over the required courses or over every course taken in the area? | Agust (Registrar) | Open |
| 1 | Compare about 10 plans with real MyHanover degree audits | Agust | Not started |
| 7 | An advisor checks plans for 3-4 majors; a small student pilot | Agust | Not started |

## Working rules

AGENTS.md (in this repository) holds the rules for coding agents. Also: Claude reviews every test change in an agent pull request; every element of an approved prototype goes on the build checklist; long sweeps run once, at the end; every refusal says why and what works; a reviewer checks the wording of reports to Agust.
