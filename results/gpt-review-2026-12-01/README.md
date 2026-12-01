# GPT review of the full requirements map, Dec 1 2026

Six independent ChatGPT chats (Extra High thinking), one per part. Each got only the packet: part of
docs/requirements-map.md plus the exact text of the catalogue pages it cites (data/2026-27/catalogue-2026-27.txt,
verified identical to `pdftotext -layout` of the catalogue PDF, sha 2dbd9518...). No planner framing beyond the
packet's two questions (does it match the catalogue; is it any good for planning).

| Part | Chat |
|---|---|
| 1 | https://chatgpt.com/c/6b0e4792-cae0-83e9-b4f2-32a70635566f |
| 2 | https://chatgpt.com/c/6b0e47b9-d1a0-83e9-bab6-dabb64bc2194 |
| 3 | https://chatgpt.com/c/6b0e47e6-220c-83e9-afe2-027d060be3c5 |
| 4 | https://chatgpt.com/c/6b0e47fc-a084-83ea-a5fa-a4d5fdfe1c07 |
| 5 | https://chatgpt.com/c/6b0e4823-1360-83e9-abfb-9b4bdfdab42d |
| 6 | https://chatgpt.com/c/6b0e4826-05b8-83ea-bc59-7a7f1a3b74cd |

Judging rule (written before reading the answers): a GPT finding is accepted when the catalogue text on the cited
page supports it and the planner's reading does not; findings that turn on wording that allows both readings go to
an independent judge (a fresh agent given the finding, the planner's line, and the catalogue page only), whose ruling
decides; unclear rulings become Registrar questions and stay printed in plans.

## Outcome (Dec 1 2026)

GPT reported 54 + 68 + 76 + 79 + 58 + 26 = 361 numbered findings over 119 program entries. GPT itself labels most as
"enforcement unconfirmed": the map did not show a rule. Each was checked against the planner data and code
(not the map display). Result:

**Fixed in data or code (clear cases)**
- Biology BS: the Geology cognate pair (GEO 16x + a 200/300-level GEO) was missing (1-F26).
- German BA and German Studies BA: GER 201 removed from the extra-course lists; the catalogue says it does not count (3-F47/52).
- Gender Studies BA: HIS 255, SOC 225, SPA 329, SPA 429 added to the list, as in the minor (3-F33).
- DSCI 451 is now a prerequisite of DSCI 452 ("Second part of a two-course sequence") (2-F18).
- Classics minor and Political Science minor: "one at the 300 level" now means exactly 300-level (5-F10, 6-F8).
- Computer Science minor: CS 461 removed (requires being a CS major) (5-F13).
- Environmental Science minor: "no more than two 16X courses" replaces "at most two 100-level" (5-F22).
- Engineering Science BA: four of all six elective units at 300+, counting the Math & Basic Science elective (2-F63; judge: reviewer right).
- Sustainability Studies BA: "two disciplines" now applies to all four electives (4-F60; judge: reviewer right).
- Map display: level limits, single-department lines, repeated courses (LAT 321 x2, PHY 301, THR 051) and split
  lines (Secondary Mild Interventions) now show; wrong card pages for Geology (p.43) and German (p.44) replaced
  by pp.115/118/119.
- Found while checking: minor notes (approximations and not-modelled lines, 12 + 3 minors) never printed in plans; they now print.

**Already handled (no change):** level limits (only_level, min_at_exact_level), one course fills one line,
prerequisites enforced in scheduling (e.g. CHE 472 needs CHE 409; BUSN 351 needs a statistics course other than
PSY 217), Biochemistry blocks Biology and Chemistry minors, the PSY 202 and similar exclusions.

**Judge rulings needing the Registrar (printed in plans):** questions 38 (HMS "any two"), 39 (Art drawing
sequence), 40 (Environmental Studies divisions). Known catalogue conflicts GPT also found are questions 11-13,
24-37 (CS 335, THS 322, GEO 336/334, PSY 11, Physics cognates, Psychology BS total, Classics A&H 11.5, Business TDM).

**Not taken (judgement):** grade, GPA, overload, petition, equivalency and bypass-credit rules (outside the
planner; it plans courses, not transcripts); recommendations ("Recommended: CS 220") are not added to plans.
