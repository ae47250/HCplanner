# Round 4 — fix-pass results, draft PR #60

The last fix pass preserves introductory course timing and continuing-student loads, bounds optional pacing work, restores exact screen/print equality, and removes sparse trailing PDF pages. Production is unchanged; [draft PR #60](https://github.com/ae47250/HCplanner/pull/60) records the four final run links and results. Earlier evidence below is labelled separately and is not a substitute for validation of the final commit.

## Last fix pass — what changed

The last pass starts at `f2b9385` and merges main `f10dfbe`. `docs/todo.md` and `docs/done.md` are restored byte-for-byte from that main commit and left to the owner's reviewer. The evidence below this section describes the earlier pass; final acceptance for the last pass is recorded in [PR #60](https://github.com/ae47250/HCplanner/pull/60).

- D6 remains a checked, at-risk plan (36.5 units), but Year 1 now has 3.5 units in Fall and 4 in Winter instead of 4.5 in each. For a fresh four-year plan, normal first-year loads are tried only while keeping introductory program courses in Years 1–2, before first-year overloads; any necessary fallback explains why the selected courses cannot fit that limit. The existing activity/music load exclusions remain intact.
- S21/T3 retain the measured capacity reason, address a single-major student correctly, and say that adding completed courses not yet listed may make the plan fit.
- The new pacing search has a shared fixed 100-node allowance per course selection, using the existing [HiGHS branch-and-bound node limit](https://ergo-code.github.io/HiGHS/stable/options/definitions/#mip_max_nodes). When exhausted, the planner keeps Balanced or Explore and uses its standard placement; it states exactly: “A more even plan was not found in time; this plan uses the standard order for your pace.” The standard fallback also bounds its final, optional pacing objective at 100 nodes and keeps a solver-certified feasible result; catalogue and edit-preservation priorities are already fixed, and the independent checker still checks the full plan. If no feasible result exists at that bound, the established feasibility search continues: a correct plan takes priority. The clock never selects a different plan. Normal load is considered before an overload merely to improve spread.
- The published-section heading appears only when a published section exists; unpublished lab reminders remain. The sections list uses smaller vertical margins and advisor notes use 1.2 line spacing at the same 10pt font size in both screen and print. The unchanged largest-double-1 PDF test now produces six pages on Linux; the last page was visually inspected and has 47 nonempty text lines. The exact form/print HTML comparison is restored, including the sizing script.

## Last fix pass — checks with links

Final print-only Linux checks [49857620188](https://github.com/ae47250/HCplanner/actions/runs/49857620188) pass all eight affected PDF cases, exact presentation equality, the career build and generated-file diff, and the guide test. Returning is three pages (52 nonempty lines on the last); largest-double-1 is six (47 lines). Both last pages were visually inspected. A one-line explanation correction also avoids claiming a two-unit spread constraint when the fallback has disabled it.

Focused Linux checks: [named failures and slow cases](https://github.com/ae47250/HCplanner/actions/runs/49852172449); [existing small Round 4 sample](https://github.com/ae47250/HCplanner/actions/runs/49852192098). Both focused runs passed, including all 12 identical Linux sample repeats. Final PR checks, all-major, C2 and exhaustive runs will each run once on the final commit; their links and complete results belong in PR #60 after the commit is frozen.

Focused Linux code `2e6fb33`: all twelve named cases meet the 20-second target. C2:0323's suggested term also returns a checked plan in 3.738s.

| Case | Result | Linux seconds |
|---|---|---:|
| C1:anthropology-ba:pict-007 | checked timetable | 2.109 |
| C1:french-ba:pict-009 | checked timetable | 2.704 |
| C1:history-ba:pict-026 | checked timetable | 4.004 |
| C1:international-studies-ba:pict-007 | checked timetable | 1.825 |
| C1:music-ba:pict-029 | checked timetable | 9.848 |
| C1:theatre-ba:pict-007 | checked timetable | 3.139 |
| C2:0123 | checked timetable | 4.942 |
| C2:0210 | checked timetable | 5.184 |
| C2:0323 | specific 422 refusal | 4.397 |
| spread-03 | checked timetable | 7.112 |
| AD-1 | checked timetable | 3.120 |
| ED36 | checked move, no other course changed | 6.700 total; 2.821 move |

Local debugging checks passed: D6/R12/S21/T3, ED36, Music returner, exact presentation comparison, largest-double-1 printing, `npm run build:career`, its generated-file diff check, and `node tests/check_econ_guide.mjs`. Mac timings are not acceptance evidence. Chrome and pdftotext were already installed; Python dependencies were installed in the existing `.venv` because system Python is managed, and `npm ci` installed the locked Node dependencies. No dependency was added.

The previous frozen sweep has now completed: **12,216 passed, zero failures**, [run 49789945098](https://github.com/ae47250/HCplanner/actions/runs/49789945098). Economics: 516 in 19m38s; slices 1–4: 2,904 in 2h09m58s, 2,976 in 2h19m57s, 2,832 in 1h30m13s, and 2,988 in 3h13m48s. These are job durations, including setup/shared checks; they do not replace the new final sweep.

S21's actual API output is: “these courses need 19.25 units, but at most 18.25 of them fit in the 8 terms left under their offered terms and course-load limits, even with approved overloads and extra tuition. Ask your advisor about summer courses or a later graduation term. If you have taken courses not listed (electives or other credit), adding them may make it fit.” T3 has the same advice, with 17.25 needed and 16.25 fitting; these are distinct student inputs.

## Last fix pass — Decisions I made

D6's two BA majors are permitted by catalogue p.12 (`catalogue-2026-27.txt:379–394`); their requirements appear on pp.93–94. The existing independent checker verifies both major allocations and unique courses. The original 422 expectation was therefore wrong, and the owner explicitly accepts the at-risk presentation.

Chemistry BS: catalogue p.73 (`catalogue-2026-27.txt:3582–3593`) lists requirements and asks students to plan with their advisors; it does not assign CHE 161 to Year 1. Course descriptions (`:3605–3621`) require CHE 161 → 185 → 221 → 222, which the plan preserves: Year 2 Fall, Year 2 Winter, Year 3 Fall, Year 3 Winter respectively. I did not invent a first-year requirement or change the catalogue data. R12 now forbids the unnecessary heavy-term note and its Chemistry BA suggestion.

The generic optimization benchmark would not measure these product regressions. I retained the established solver and used the owner's exact named inputs, independent catalogue checker and existing Round 4 sample; no new benchmark or scheduling method was invented. Normal-load feasibility and source rules outrank even spread.

The owner explicitly says unreleased `planner-v49` stays v49, overriding the general URI-bump rule. Both generated form files were rebuilt. Form SHA-256: `40314d5297aa3814a39123bc705b67fe054a8583d4ae7197049d740da56e7ab2`.

## Validation correction and process failure

The first final-validation attempt on `79e94ac` started prematurely. Its [standard run](https://github.com/ae47250/HCplanner/actions/runs/49841337391) exposed Theatre introductory courses after Year 2 and C8's extra tuition term; the Linux PDF passed the five-line assertion but still had a sparse seventh page. Those are real regressions/product failures, not stale expectations. The prior frozen Linux checks passed Theatre and C8. Two local Theatre hypotheses about search limits failed and were removed; comparison of the old and new load models identified the first-year cap as the cause. The correction protects introductory timing before attempting a normal first year, and leaves continuing students' load behavior unchanged.

The corrected focused Linux run passes Theatre in both readings, D6/C8, all named slow cases and the unchanged PDF test; visual inspection confirms six pages with 47 text lines on the last. The small sample passes all 12 repeat comparisons and has no timing over 20 seconds. The superseded all-major/sweep runs were stopped to avoid continuing validation of replaced code; partial results are not claimed as full passes. Its C2 run had completed (440 pass, 30 known, no failures). A replacement final validation on the corrected final commit is necessary. This extra validation pass is an execution error in this task and is reported explicitly, not attributed to new owner requirements.

The second attempt on `e8659d7` passed 13 standard jobs but its [Node job failed](https://github.com/ae47250/HCplanner/actions/runs/49854300147): returning had a nearly empty fourth page containing an empty published-section heading and a genuine unpublished lab reminder. The heading is now conditional on actual published sections; the reminder remains. The unchanged print test and all eight affected prints pass in the focused Linux run linked above. Its superseded all-major, C2 and sweep runs were cancelled; none is counted as a final pass. Starting those runs before this print regression was resolved was a second execution error.

## Last fix pass — Not done

No merge, release or deployment is authorized. Production remains unchanged. Final run results and any unresolved cases are reported together in PR #60; no test limit is changed and no failing case is parked.

## Last fix pass — test changes

| File / line | Old value → new value | Reason |
|---|---|---|
| `tests/students.json:956–958` | R12 requires “Heavy terms” / “Chemistry (BA)” → forbids both | No triggering calculus-plus-two-sciences term exists; owner-approved correction. |
| `tests/students.json:1059–1060` | D6 status 422 → 200 and “More than 35 units” note | Two BA majors are permitted; retain the at-risk warning. |
| `tests/check_students.py:47` | Only “no four-year placement” accepted for no timetable → also accept quantified need/fit explanation | S21/T3 have the more specific capacity refusal. |
| `tests/check_edge_cases.py:103` | Requested edits counted as other changed courses → exclude the requested edits | The computed requested-course set was unused by this assertion; every other course remains protected. |
| `tests/check_presentation.mjs:30` | Strip scripts before equality → exact equality | Restore the original strict test; build embeds canonical script bytes. |
| `tests/check_reply.mjs:279` | `572c29b46e8d3a17cbdd5e61d94f94d925e1e0a50c319ae7db527755b4b8adb0` → `40314d5297aa3814a39123bc705b67fe054a8583d4ae7197049d740da56e7ab2` | Rebuilt unreleased v49 form; full new hash above. |
| `tests/check_round4.py:34–44`; `tests/round4_last_pass.json:1` | Only earlier regression fixture → optional exact last-pass inputs; replay multi-edit suggestions correctly | Eleven named cases have non-empty expected outcomes; ED36 uses the existing reviewer test. Require timetables for successful speed cases; C2:0323 retains its specific 422. Existing 45-second failure threshold is unchanged; all measured times are reported against the owner's 20-second target. |
| `.github/workflows/plan-checks.yml:16–51` | No focused last-pass option → named tests plus affected Linux PDFs and their catalogue prerequisite; print-only repairs also run the previously unreached career checks | Avoid unrelated suites while fixing; print runs even if another focused step fails. |
| `tests/check_plans.py:93` | No focused selector → optional `HC_PLAN_ONLY` | Run the existing Theatre assertions in both readings; default still runs every major and no expectation changes. |

## Last fix pass — line counts

Budget: approximately +40 net code lines, excluding data/generated files. Source nonblank lines (excluding tests/data/results): **6,125 → 6,148**. Code/test/workflow changes: **82 added, 37 removed, net +45**, five lines above the approximate +40 budget; the added focused Theatre selector and Linux PDF prerequisite steps allow the discovered regressions to be checked without an unrelated full suite. The complete diff against `f2b9385`, including the requested main merge, is recorded with the final checks in PR #60. Replaced code was deleted.

Undo before release: close the unmerged PR; production is unchanged. The reviewer can inspect D6's first year, S21's capacity explanation and the largest-double PDF on the PR build; no live-site change is claimed.

## Earlier fix-pass evidence

## Named regressions

[Main Linux measurements](https://github.com/ae47250/HCplanner/actions/runs/49786528121) and [repaired Linux checks](https://github.com/ae47250/HCplanner/actions/runs/49788362338): all 93 named-case rows satisfy the focused checks. Repeated inputs are cached and retain their actual measured time. A checked requirement plan with no timetable is labelled separately below. Every named input that has a checked timetable on main has one on this branch within 45 seconds; this is evidence for the tested inputs, not a claim about all possible inputs.

| Case | Main result | Main seconds | Branch result | Branch seconds |
|---|---|---:|---|---:|
| C1:music-ba:pict-029 | checked timetable | 14.048 | checked timetable | 32.036 |
| C1:music-ba:pict-035 | checked timetable | 2.684 | checked timetable | 9.181 |
| C1:education-elementary-ba:add-minor-relation | checked timetable | 2.202 | checked timetable | 2.125 |
| entry-2025-continuing | checked timetable | 57.054 | checked timetable | 36.586 |
| C2:0021 | checked requirements; no timetable | 1.703 | checked requirements; no timetable | 1.753 |
| C2:0032 | checked requirements; no timetable | 1.712 | checked requirements; no timetable | 1.807 |
| C2:0036 | checked requirements; no timetable | 1.703 | checked requirements; no timetable | 1.753 |
| C2:0062 | checked requirements; no timetable | 1.712 | checked requirements; no timetable | 1.807 |
| C2:0071 | checked requirements; no timetable | 1.792 | checked requirements; no timetable | 1.840 |
| C2:0072 | checked requirements; no timetable | 1.751 | checked requirements; no timetable | 1.812 |
| C2:0079 | checked requirements; no timetable | 1.703 | checked requirements; no timetable | 1.753 |
| C2:0093 | checked requirements; no timetable | 1.712 | checked requirements; no timetable | 1.807 |
| C2:0098 | checked requirements; no timetable | 1.703 | checked requirements; no timetable | 1.753 |
| C2:0100 | checked requirements; no timetable | 1.622 | checked requirements; no timetable | 1.709 |
| C2:0131 | checked requirements; no timetable | 1.751 | checked requirements; no timetable | 1.812 |
| C2:0141 | checked requirements; no timetable | 1.622 | checked requirements; no timetable | 1.709 |
| C2:0146 | checked requirements; no timetable | 1.703 | checked requirements; no timetable | 1.753 |
| C2:0158 | checked requirements; no timetable | 1.703 | checked requirements; no timetable | 1.753 |
| C2:0163 | checked requirements; no timetable | 1.792 | checked requirements; no timetable | 1.840 |
| C2:0202 | checked requirements; no timetable | 1.703 | checked requirements; no timetable | 1.753 |
| C2:0258 | checked requirements; no timetable | 1.622 | checked requirements; no timetable | 1.709 |
| C2:0272 | checked requirements; no timetable | 1.703 | checked requirements; no timetable | 1.753 |
| C2:0326 | checked requirements; no timetable | 1.656 | checked requirements; no timetable | 1.736 |
| C2:0331 | checked requirements; no timetable | 1.751 | checked requirements; no timetable | 1.812 |
| C2:0344 | checked requirements; no timetable | 1.656 | checked requirements; no timetable | 1.736 |
| C2:0358 | checked requirements; no timetable | 1.703 | checked requirements; no timetable | 1.753 |
| C2:0383 | checked requirements; no timetable | 1.622 | checked requirements; no timetable | 1.709 |
| C2:0403 | checked requirements; no timetable | 1.751 | checked requirements; no timetable | 1.812 |
| C2:0406 | checked requirements; no timetable | 1.751 | checked requirements; no timetable | 1.812 |
| C2:0414 | checked requirements; no timetable | 1.712 | checked requirements; no timetable | 1.807 |
| C2:0430 | checked requirements; no timetable | 1.712 | checked requirements; no timetable | 1.807 |
| C2:0434 | checked requirements; no timetable | 1.792 | checked requirements; no timetable | 1.840 |
| C2:0441 | checked requirements; no timetable | 1.751 | checked requirements; no timetable | 1.812 |
| C2:0452 | checked requirements; no timetable | 1.751 | checked requirements; no timetable | 1.812 |
| C1:art-history-ba:pict-012 | checked timetable | 3.032 | checked timetable | 1.690 |
| C1:business-ba:pict-001 | 422 refusal | 0.838 | checked timetable | 1.666 |
| C1:business-ba:pict-003 | 422 refusal | 0.852 | checked timetable | 2.481 |
| C1:business-ba:pict-005 | 422 refusal | 0.830 | checked timetable | 1.678 |
| C1:business-ba:pict-008 | 422 refusal | 0.812 | checked timetable | 1.610 |
| C1:business-ba:pict-009 | 422 refusal | 0.869 | checked timetable | 2.139 |
| C1:business-ba:pict-021 | 422 refusal | 0.829 | checked timetable | 4.899 |
| C1:business-ba:pict-034 | 422 refusal | 0.880 | checked timetable | 1.776 |
| C1:classical-studies-ba:pict-039 | checked timetable | 2.907 | checked timetable | 9.285 |
| C1:classical-studies-ba:swap-relation | checked timetable | 1.923 | checked timetable | 2.518 |
| C1:data-science-ba:pict-001 | 422 refusal | 0.822 | checked timetable | 2.904 |
| C1:data-science-ba:pict-003 | 422 refusal | 0.823 | checked timetable | 1.701 |
| C1:data-science-ba:pict-005 | 422 refusal | 0.820 | checked timetable | 1.542 |
| C1:data-science-ba:pict-008 | 422 refusal | 0.820 | checked timetable | 1.559 |
| C1:data-science-ba:pict-009 | 422 refusal | 0.867 | checked timetable | 1.550 |
| C1:data-science-ba:pict-021 | 422 refusal | 0.829 | checked timetable | 1.770 |
| C1:data-science-ba:pict-034 | 422 refusal | 0.847 | checked timetable | 1.796 |
| C1:education-studies-ba:pict-001 | 422 refusal | 0.716 | checked timetable | 3.444 |
| C1:education-studies-ba:pict-002 | 422 refusal | 0.454 | checked timetable | 2.350 |
| C1:education-studies-ba:pict-003 | 422 refusal | 0.737 | checked timetable | 2.031 |
| C1:education-studies-ba:pict-005 | 422 refusal | 0.740 | checked timetable | 3.859 |
| C1:education-studies-ba:pict-007 | 422 refusal | 0.498 | checked timetable | 1.650 |
| C1:education-studies-ba:pict-008 | 422 refusal | 0.745 | checked timetable | 1.853 |
| C1:education-studies-ba:pict-009 | 422 refusal | 0.755 | checked timetable | 2.277 |
| C1:education-studies-ba:pict-013 | 422 refusal | 0.472 | checked timetable | 2.022 |
| C1:education-studies-ba:pict-021 | 422 refusal | 0.725 | checked timetable | 1.567 |
| C1:education-studies-ba:pict-026 | 422 refusal | 0.454 | checked timetable | 4.111 |
| C1:education-studies-ba:pict-034 | 422 refusal | 0.771 | checked requirements; no timetable | 1.398 |
| C1:education-studies-ba:swap-forward | 422 refusal | 0.454 | checked timetable | 2.350 |
| C1:gender-studies-ba:pict-017 | checked timetable | 2.736 | checked timetable | 7.350 |
| C1:health-and-movement-studies-ba:pict-000 | checked timetable | 4.541 | checked timetable | 2.754 |
| C1:history-ba:pict-000 | checked timetable | 4.609 | checked timetable | 4.265 |
| C1:kinesiology-integrative-physiology-ba:pict-034 | checked timetable | 4.544 | checked timetable | 4.292 |
| C1:latin-ba:swap-relation | checked timetable | 2.228 | checked timetable | 2.513 |
| C1:nursing-bs:pict-001 | 422 refusal | 0.755 | 422 refusal | 0.823 |
| C1:nursing-bs:pict-002 | 422 refusal | 1.024 | 422 refusal | 1.143 |
| C1:nursing-bs:pict-003 | 422 refusal | 0.761 | 422 refusal | 0.844 |
| C1:nursing-bs:pict-004 | 422 refusal | 0.725 | 422 refusal | 0.832 |
| C1:nursing-bs:pict-005 | 422 refusal | 1.019 | 422 refusal | 1.130 |
| C1:nursing-bs:pict-010 | 422 refusal | 1.009 | 422 refusal | 1.160 |
| C1:nursing-bs:pict-011 | 422 refusal | 0.770 | 422 refusal | 0.842 |
| C1:nursing-bs:pict-012 | 422 refusal | 1.009 | 422 refusal | 1.135 |
| C1:nursing-bs:pict-013 | 422 refusal | 0.761 | 422 refusal | 0.844 |
| C1:nursing-bs:pict-014 | 422 refusal | 1.011 | 422 refusal | 1.133 |
| C1:nursing-bs:pict-016 | 422 refusal | 0.767 | 422 refusal | 0.845 |
| C1:nursing-bs:pict-019 | 422 refusal | 1.027 | 422 refusal | 1.148 |
| C1:nursing-bs:pict-020 | 422 refusal | 0.980 | 422 refusal | 1.148 |
| C1:nursing-bs:pict-023 | 422 refusal | 0.738 | 422 refusal | 0.832 |
| C1:nursing-bs:pict-025 | 422 refusal | 1.030 | 422 refusal | 1.154 |
| C1:nursing-bs:pict-026 | 422 refusal | 0.740 | 422 refusal | 0.851 |
| C1:nursing-bs:add-minor | 422 refusal | 0.979 | 422 refusal | 1.143 |
| C1:political-science-ba:pict-032 | checked timetable | 2.996 | checked timetable | 7.255 |
| C1:spanish-ba:pict-039 | checked timetable | 2.474 | checked timetable | 3.055 |
| finance-cautious | checked timetable | 0.756 | checked timetable | 2.359 |
| biochemistry-BIO-335 | 422 refusal | 14.972 | 422 refusal | 7.356 |
| biochemistry-CHE-342 | 422 refusal | 15.039 | 422 refusal | 7.324 |
| biochemistry-THR-115 | checked timetable | 13.875 | checked timetable | 6.955 |
| C1:classical-studies-ba:swap-relation-forward | checked timetable | 2.228 | checked timetable | 2.513 |
| C1:latin-ba:swap-relation-forward | checked timetable | 1.923 | checked timetable | 2.518 |

All suggested terms in the three Biochemistry cases were replayed successfully. The timeout message now suggests one major only when two majors were requested; the single-major wording points to advisor review of the remaining sequence, summer courses or later graduation. The 45-second request budget is shared across nested calls; half a second is reserved inside it for returning the result. The one-million-node solver limit replaces 10,000, with one thread and a fixed seed retained.

**A4 is complete under the owner's revised acceptance rule: identical Linux repeats.** All 12 sample repeats match. Mac differences are accepted, and the tiny cross-platform ordering cost was deleted. The continuing-student reviewer case is no longer in the failure registry: Linux main 57.054 seconds, branch 36.586 seconds. Cautious-Core Economics + Business Finance passes in 2.359 seconds.

## Nursing, major order and unique courses

Nursing's 17 cases all conflict with the Health and Movement Studies minor: its required KIP 345 needs KIP 230, while Nursing requires KIP 162. The current catalogue model bars that pair. This is not a pathway refusal. Source: catalogue lines 6739–6744 and 6811–6814, plus the minor's required-course list. The exact response is:

> KIP 345 requires KIP 230. The required courses KIP 162 and KIP 230 conflict: KIP 162 — Not open to students with prior credit in KIP 215 or KIP 230. Choose a different minor or ask the Registrar whether the stated prior-credit restriction permits these courses in the opposite order.

The major-order difference came from allowing extra courses for the second major's seven-unique-course rule but not the first major's; both now use the same rule, and Classical Studies/Latin gives 4.75 free units in either order.

Seven-unique classification: **(a) 0 genuinely impossible combinations; (b) 26 incorrect uniqueness refusals fixed.** Catalogue lines 551–554 expressly allow sufficient extra coursework in each program. There is no example of (a), because none was established. Example of (b): Business + Sports Management + Economics and Communication minors (`C1:business-ba:pict-001`) now has a checked timetable with -0.25 free units. All 26 meet the uniqueness checks; 25 have timetables. Education Studies case `pict-034` still has no four-year timetable for its heavy combination, although its requirements are valid; main refused this input before reaching placement. It is not a newly lost main timetable.

## Elementary Education

All 30 C2 inputs still have no four-year timetable on main and this branch. A maximum-placement calculation using the existing offered-term and course-load rules proves the capacity bound independently of prerequisites and pacing. The exact basic-math message is:

> (none: these courses need 45.5 units, but at most 44.5 of them fit in the 12 terms left under their offered terms and course-load limits, even with approved overloads and extra tuition. Choose fewer programs, or ask your advisor about summer courses or a later graduation term.)

Precalculus/calculus cases need 45 units against the same 44.5-unit maximum. Each registry entry now cites main's result for its exact input. The Elementary Education add-minor relation remains the one justified exception: five unnamed reserved places are replaced by a real minor that shares Core courses, raising free units from 0 to 1; the catalogue p.93 requires a chosen minor of 5–6 courses. This is replacement, not simply adding requirements. The relation test remains strict for every other major.

Only **31 generated cases** remain in `tests/known_failures.json`: these 30 C2 cases and the Elementary Education placeholder relation. No existing reviewer test is listed. Nursing, the two major-order cases, all 26 uniqueness cases and all ten search-limit cases have been removed.

## Fixed sample and timings

[Linux 25-case sample](https://github.com/ae47250/HCplanner/actions/runs/49788370778) passes, including all 12 repeats. All named and sample requests exceeding 20 seconds but finishing within 45 are listed here:

| Case | Seconds |
|---|---:|
| C1:music-ba:pict-029 | 32.036 |
| entry-2025-continuing | 36.586 |
| sample spread-03 | 21.292 |
| sample AD-1 | 28.485 |

| Spread case | Annual spread before → after | Free units before → after | Linux seconds |
|---|---:|---:|---:|
| spread-01: economics-ba | 0 → 0 | 13.75 → 13.75 | 1.987 |
| spread-02: psychology-ba | 1.5 → 1.5 | 15.75 → 15.75 | 1.054 |
| spread-03: economics-ba + business-ba | 1 → 1 | 6.75 → 6.75 | 21.292 |
| spread-04: economics-ba + business-ba | 3 → 0 | 4.75 → 4.75 | 2.263 |
| spread-05: psychology-ba + sociology-ba | 5 → 2 | 1.25 → 1.25 | 4.284 |
| spread-06: english-ba + history-ba | 4 → 1 | 7.25 → 7.25 | 1.281 |
| spread-07: mathematics-ba + computer-science-ba | 4 → 1.75 | 1.5 → 1.5 | 1.236 |
| spread-08: biology-ba + chemistry-ba | 5 → 1 | 3.25 → 3.25 | 1.243 |
| spread-09: political-science-ba + international-studies-ba | 4 → 2 | 0.25 → 0.25 | 3.597 |
| spread-10: economics-ba | 3 → 1 | 7.25 → 7.25 | 1.266 |
| spread-11: history-ba + philosophy-ba | 4 → 1 | 5.25 → 5.25 | 11.576 |
| spread-12: communication-ba + business-ba | 2 → 0 | 4.25 → 4.25 | 1.234 |

| Explore comparison | Year 1 Balanced → Explore | Equal free units |
|---|---:|---:|
| explore-psychology-ba-business-minor-explore | 4 → 3 | 9.75 |
| explore-psychology-bs-business-minor-explore | 5 → 4 | 6.75 |
| explore-psychology-ba-biology-minor-explore | 3 → 2 | 11.75 |

## Final checks and scope

The final standard checks, all 49 majors, C2 and the full original move sweep run once on the final code commit, without `[skip ci]`. The original sweep uses `--only --sweep` for Economics and `--only --departments --subjects=K/4` for four disjoint subject groups (11, 11, 11, 10 subjects). Expected total remains 516 + 11,700 = 12,216 moves; shared editing regression checks still run in every job. Exact run outcomes, durations and any remaining failures with their main comparison are reported in PR #60 and retained in its Actions artifacts. No failing long run will be described as green because a focused replay passes.

The unresolved isolated prerequisite/offering/standing/full-term fixture coverage from the initial Round 4 report is outside this fix pass. Catalogue uncertainties remain unchanged: Education Studies PSY 11 (catalogue line 4675, totals-notes line 56, Registrar question 13), the two International Studies level limits (6669–6670, 6674–6675), and the explained Classics preparatory-course total (3729–3732). No requirement was changed for these uncertainties.

Screen/print code and form v49 are unchanged in this pass; SHA-256 remains `572c29b46e8d3a17cbdd5e61d94f94d925e1e0a50c319ae7db527755b4b8adb0`. The existing form spinner remains in place. Final Node checks exercise the actual form and renderer, while the targeted comparisons above use the real API and independent checker with synthetic inputs; production was not changed.

## Every test change in this pass

| File / line | Old → new, and reason |
|---|---|
| `tests/check_if_no.py:19` | Earlier Round 4 added N2, T18, N1a/N1e, certificate and Economics + Finance; the former speed failure became a printed timing line, explicitly approved in `docs/prompts/round4-codex-prompt.md`. Number and fit assertions remain strict. |
| `tests/catalogue_disagreements.json:19,45,55` | International Studies major/minor changed from “explained” to “unresolved” because unnamed department-approved placeholders cannot establish the 300-level counts; accepted course/total differences and requirements stay unchanged. Added “explained” Classics minor: five minor courses plus LAT 115–116 prerequisites make seven scheduled courses; catalogue lines 3729–3732 exclude those two from the minor requirement. |
| `tests/check_presentation.mjs:30` | Earlier Round 4 removed scripts before comparing HTML; the last fix pass restores exact equality, including scripts, by embedding the same sizing script bytes during both builds. |
| `tests/check_round4.py:32` | No named regression comparison → the 93 source-backed inputs, recorded main results, timetable preservation, 45-second limit, suggested-term replays and single-major timeout wording. |
| `tests/check_round4.py:55` | Failure above 20 seconds → failure above 45 seconds, with 20–45 reported; explicitly approved. Linux repeat comparison remains strict; there is no Mac schedule acceptance check. |
| `tests/check_generated.py:75,85` | Nursing's 17 named inputs expected a checked plan → a 422 refusal naming the KIP 345→230 prerequisite and KIP 162 conflict; source and exact expectations are in `tests/round4_regressions.json`. Every other success expectation remains unchanged. |
| `tests/check_generated.py:87,155` | 20-second failure threshold → 45 seconds, with timings retained; explicitly approved. |
| `tests/check_editing.py:228,328` | Every flag also sampled the other sweep → opt-in `--only` skips the other part; opt-in `--subjects=K/4` selects a disjoint subject slice. The default sample and all assertions are unchanged. |
| `tests/oracle/check_plan.py:337,375,417` | Only second-major/minor extra courses checked → first-major extras also checked for eligibility, exclusive use, seven unique courses and cautious-Core separation. No existing rule removed. |
| `tests/oracle/faults_per_rule.py:322` | Added one deliberately invalid primary-major extra course; all existing planted faults and valid controls retained. |
| `tests/known_failures.json:1` | 87 entries → 31 generated entries; existing reviewer case restored, corrected cases removed, exact main evidence added for every retained C2 case. |
| `tests/round4_regressions.json:1` | New synthetic regression inputs and measured main evidence, including the 17 corrected Nursing expectations. Every case has a non-empty expected result. |
| `.github/workflows/plan-checks.yml:23` | Focused main comparison/repaired-case job; exhaustive sweep becomes five parallel jobs. C2 runs separately from the standard final suite so it is not run twice. Obsolete focused-repair job removed. |

Methods are the established mixed-integer scheduling model and [HiGHS](https://ergo-code.github.io/HiGHS/stable/options/definitions/), the independent catalogue checker, and [PICT constrained three-way coverage](https://github.com/microsoft/pict/blob/main/doc/pict.md). Capacity proof maximizes placeable required units under a relaxation of the existing model, so a shortfall is a genuine bound rather than a guessed cause. No new dependency or runtime framework was added. No AI-response replay applies to these planner tests.

Nonblank tracked source lines (Python, JavaScript, HTML, CSS, TypeScript and shell; excluding tests/data/results): **6,121 → 6,125**, net +4. Code/test/workflow delta: **110 added, 70 removed, net +40**, within the approximately +80-line budget; replaced code was deleted. The final diff below is against fix-pass start `8b48dd8` and includes the required evidence data.

Undo before merging: close the unmerged draft PR; production is unaffected. Next action: review the final results in PR #60 before considering a merge.

```text
 .github/workflows/plan-checks.yml |   29 +-
 api/_common.py                    |   17 +-
 docs/round4-results.md            |  372 +++---
 docs/todo.md                      |    4 +-
 engine/optimize.py                |   54 +-
 engine/termsched.py               |   21 +-
 tests/check_editing.py            |   13 +-
 tests/check_generated.py          |    7 +-
 tests/check_round4.py             |   25 +-
 tests/known_failures.json         | 1254 +------------------
 tests/oracle/check_plan.py        |   13 +-
 tests/oracle/faults_per_rule.py   |    1 +
 tests/round4_regressions.json     | 2443 +++++++++++++++++++++++++++++++++++++
 13 files changed, 2805 insertions(+), 1448 deletions(-)
```

Last-pass diff statistics against `f2b9385` (includes the explicitly requested main merge and reviewer-document restoration):

```text
 .github/workflows/plan-checks.yml     |  29 ++-
 AGENTS.md                             |  65 ++++++
 README.md                             |   2 +
 app/api/mcp/widget-html.js            |   2 +-
 app/print/print-html.js               |   2 +-
 docs/done.md                          | 138 ++++++++++++
 docs/econ-guide.md                    |  41 ++--
 docs/prompts/round4-fixpass-prompt.md |  74 +++++++
 docs/round4-results.md                | 115 +++++++++-
 docs/todo.md                          | 178 ++++-----------
 engine/optimize.py                    |  13 +-
 engine/termsched.py                   |  46 ++--
 scripts/build-widget.mjs              |   6 +-
 tests/check_edge_cases.py             |   2 +-
 tests/check_plans.py                  |   1 +
 tests/check_presentation.mjs          |   2 +-
 tests/check_reply.mjs                 |   2 +-
 tests/check_round4.py                 |   8 +-
 tests/check_students.py               |   2 +-
 tests/round4_last_pass.json           | 406 ++++++++++++++++++++++++++++++++++
 tests/students.json                   |   9 +-
 web/plan-view.js                      |   8 +-
 22 files changed, 962 insertions(+), 189 deletions(-)
```
