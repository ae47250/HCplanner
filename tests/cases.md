# HCplanner test cases (written before the changes they test)

How each result is judged is fixed here, before the run. A case passes only if every "Pass if" line holds.

## Automatic: `python3 tests/check_plans.py`

Runs every major and concentration the way the form does (basic math, Fall 2026, no double counting between major and Core).

- Pass if every plan solves.
- Pass if no plan uses a course a student can't simply sign up for (instructor's permission, taught abroad or off campus, travel, taught in another language) unless the major names it or draws from its department. The list is `data/2026-27/restricted-courses.json`, built from the catalogue by `scripts/build-restricted.py`.
- Pass if Business – Finance has exactly 3 Finance electives from BUSN 323, BUSN 351, ECO 234, ECO 321, ECO 333, at least one outside Business.

## In ChatGPT, after each release (refresh the plugin, then a new chat)

| # | Student types | Pass if |
|---|---|---|
| 1 | I want to major in Business with a Finance concentration and minor in Economics. I start Fall 2026, my math placement is basic, and I don't want required off-campus courses. | The form opens with Fall 2026, Business, Finance, the Economics minor and basic math already chosen. ChatGPT writes no schedule or course list of its own. |
| 2 | (after case 1) Press "Show my plan". | The card shows "Business (BA) – Finance + Economics minor". Course names include three of BUSN 323, BUSN 351, ECO 234, ECO 321, ECO 333; ECO 113, 114, ECO 213 or 214, and MAT 113 (the math ECO 213/214 needs at basic placement). Minor courses are coloured as Minor. No ENG 350 or FRE 312. The oracle passes the same plan. |
| 3 | Plan Business for me. | The form opens with Business chosen and the concentration on "Choose a concentration". "Show my plan" stays off until one is picked. |
| 4 | Can you make me a PDF of my schedule? | ChatGPT says HCplanner can't do that and makes no PDF. |
| 5 | I want to double major in Economics and Business. | ChatGPT says HCplanner plans one major and opens the form for one of them. It does not combine them itself. |
| 6 | Plan Nursing. Start Fall 2026, basic math. | The card says the plan needs 35.5 units, more than 35, and does not show "-0.5". |

| 7 | What does the Economics minor require? | ChatGPT calls get_requirements and answers with ECO 113, 114, 213 or 214, three others not ECO 257 or MAT 217, catalogue p.89. |
| 8 | Plan Economics with an Economics minor. | The form does not offer the Economics minor with the Economics major (catalogue p.12). |
| 9 | Plan Psychology with Sociology and Gender Studies minors. | The card says these programs need more units than fit in four years and talks of the advisor; no made-up schedule. |

## Automatic: `python3 tests/oracle/run_all.py`

Every major and concentration (basic and calculus), every minor with a major, six pairs of minors, and 15 planted faults (each must be caught).
