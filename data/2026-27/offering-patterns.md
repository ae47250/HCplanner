# Offering patterns in the two Registrar schedules

Source: the 2025-26 and 2026-27 Registrar schedules (`data/2026-27/schedules.json`), 676 courses on at least one of them.
Counted Dec 4, 2026 by `/tmp/pat/patterns.py` (the same counting is in `tests/check_plans.py`, check 8).
F = Fall, W = Winter, M = Spring/May.

## How each pattern is planned

Year 1 (2026-27) always follows the final 2026-27 schedule exactly: term and class time. The rules below are for 2027-28 and later.

| Pattern | Courses | How the plan places it in later years | If the plan has to break it |
|---|---|---|---|
| Same terms both years (F 87, W 90, M 18, FW 65, FM 6, FWM 5) | 271 | Only in the terms it ran (a strong preference that gives way only when nothing else fits) | Note "Term is an estimate" naming the course and term |
| Ran in only one of the two years (2025-26: 175, 2026-27: 155) | 330 | Every other year, in the year it is expected, and in the terms it ran | Note "Ran in only one of the last two years ... not the expected year" |
| Overlapping terms (for example FW then F) | 48 | Any term it ran in either year | "Term is an estimate" |
| Different terms each year (for example W then F) | 27 | Any term it ran in either year; which one comes next is unknown | "Term is an estimate" |
| Two courses of one department that ran in opposite terms both years and swapped (8 pairs, below) | 13 | Never in the same term | None: it is never broken |
| On neither schedule | (not counted here) | The catalogue's stated term if any, otherwise Fall or Winter, and only when nothing else fits | Note "Not on the last two schedules" |
| Catalogue states a term ("Offered Winter Term only") | | The catalogue term, always | None: it is never broken |

The 8 opposite-term pairs: ECO 213 / ECO 214, ENG 246 / ENG 252, HIS 167 / HIS 260, HIS 167 / HIS 334, KIP 323 / KIP 360,
KIP 360 / KIP 461, PSY 244 / PSY 334, PSY 244 / PSY 346.

Catalogue and schedule disagree on two courses; the plan follows the catalogue: BUSN 328 (catalogue: Spring Term; ran Winter
2025-26; Registrar question 49) and PSY 462 (catalogue: Winter of senior year; also ran Fall 2025-26).

## Full count

| Courses | 2025-26 | 2026-27 |
|---|---|---|
| 90 | W | W |
| 87 | F | F |
| 71 | W | not offered |
| 65 | FW | FW |
| 59 | F | not offered |
| 57 | not offered | F |
| 54 | not offered | W |
| 37 | not offered | M |
| 25 | M | not offered |
| 20 | FW | F |
| 18 | M | M |
| 14 | W | F |
| 11 | FW | not offered |
| 9 | FW | W |
| 6 | FM | FM |
| 6 | not offered | FW |
| 5 | FWM | FWM |
| 5 | F | W |
| 5 | M | W |
| 5 | WM | not offered |
| 3 | FWM | not offered |
| 3 | FM | M |
| 3 | M | FM |
| 2 | F | FW |
| 2 | FM | F |
| 2 | FM | WM |
| 2 | FWM | F |
| 2 | W | M |
| 2 | W | FW |
| 1 | FM | not offered |
| 1 | FM | W |
| 1 | FWM | FW |
| 1 | FWM | W |
| 1 | W | WM |
| 1 | not offered | WM |

## Result in the 149 test plans (Dec 4, 2026)

3,444 course placements checked. Every placement in a later year follows its pattern, except 39, and each of those 39 carries a note:
38 courses in the year they may not run (most are senior courses in Year 4, such as NUR 311-316 and ARTD 402, which ran only in
2026-27) and 1 course in a term it never ran (SPA 331 in Fall, in English with Spanish). No May-only course is placed in Fall or
Winter, no course that never ran in May is placed in May, and no opposite-term pair shares a term.
