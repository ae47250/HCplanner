# Round 4 — fix-pass results, draft PR #60

Production is unchanged. This pass starts at `8b48dd8`; the Linux main comparison is `f7ba541` (its only change from the previous main baseline is the owner's fix-pass prompt). The focused repaired code is `5da2236`. Final release status and the four final-run links/results are maintained in [PR #60](https://github.com/ae47250/HCplanner/pull/60); the older incomplete sweep is not counted as this pass's validation.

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
