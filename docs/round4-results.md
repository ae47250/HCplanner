# Round 4 results — draft PR #60

Work is on `codex/round4`; main and production are unchanged. The 49-major and combinatorial runs have been reconciled; the original move sweep stopped at its four-hour job limit, incomplete and with three failures. This is not a release approval.

## Plans (A)

Linux sample: [run 49725208797](https://github.com/ae47250/HCplanner/actions/runs/49725208797), after focused engine repairs at `ab29b4c`. Baseline: `8d71283`. Spread means the largest annual total of major/minor units minus the smallest. Free units are unchanged in all 12 cases; no new 100-level course appears in Years 3–4.

| Case | Spread before → after | Free units before → after | Linux seconds |
|---|---:|---:|---:|
| Economics | 0 → 0 | 13.75 → 13.75 | 2.144 |
| Psychology BA | 1.5 → 1.5 | 15.75 → 15.75 | 1.045 |
| Economics + Business | 1 → 1 | 6.75 → 6.75 | 12.326 |
| Economics + Business + Art History minor | 3 → 0 | 4.75 → 4.75 | 2.371 |
| Psychology + Sociology + Statistics minor | 5 → 2 | 1.25 → 1.25 | 3.386 |
| English + History | 4 → 1 | 7.25 → 7.25 | 1.151 |
| Mathematics + Computer Science (calc) | 4 → 1.75 | 1.5 → 1.5 | 1.238 |
| Biology + Chemistry (precalc) | 5 → 1 | 3.25 → 3.25 | 1.214 |
| Political Science + International Studies + Spanish minor | 4 → 2 | 0.25 → 0.25 | 3.117 |
| Economics + Mathematics and Statistics minors (calc) | 3 → 1 | 7.25 → 7.25 | 1.262 |
| History + Philosophy + Classics minor | 4 → 1 | 5.25 → 5.25 | 1.285 |
| Communication + Business + Journalism minor | 2 → 0 | 4.25 → 4.25 | 1.218 |

Explore follows the owner’s decision: a lighter first year takes priority over the spread target. Larger spreads and the Biology-minor Year 3 dip have advisor notes.

| Psychology case | Year 1 Balanced → Explore | Free units, both |
|---|---:|---:|
| BA + Business minor | 4 → 3 | 9.75 |
| BS + Business minor | 5 → 4 | 6.75 |
| BA + Biology minor | 3 → 2 | 11.75 |

The five slowest Linux sample requests:

| Request | Seconds | Outcome |
|---|---:|---|
| Economics + Business | 12.326 | Checked plan |
| AD-1 | 8.982 | Specific search-limit response; no timetable |
| Psychology + Sociology + Statistics minor | 3.386 | Checked plan |
| AD-2 | 3.221 | Checked plan |
| Political Science + International Studies + Spanish minor | 3.117 | Checked plan |

FY03 now passes: a Winter Year 1 transfer arrival waives FY 101. Fall remains the default. The API, MCP tool and form carry the arrival term.

The 50-unit pair returns this exact text, now also visible directly in the form’s schedule panel before the advisor notes. The Explore card correctly says there is no Balanced timetable to compare, rather than incorrectly blaming the starting year:

> (none: no four-year placement satisfies the load limits: these courses need 50 units in the 12 terms left, but at most 46.5 units fit even with approved overloads, including permitted additional courses. Choose one major or fewer minors, or ask your advisor about summer courses or a later graduation term.)

Eligible filler pools for programs without their own department: Asian Studies 92, Film Studies 115, Race and Ethnic Studies 273, World Religions 163. Restricted, admission, permission, field-experience and teaching-methods courses are excluded; offerings in both schedule years are preferred. These are eligible pool sizes, not claims that every plan needs a filler.

Catalogue limits: 20 relevant program paragraphs audited; **zero programs gained a new requirement rule**, because the model and independent checker already enforce the modelled limits. Two International Studies rules remain unverifiable: major two-of-four focus courses at 300 level (catalogue lines 6669–6670), minor one-of-three approved courses at 300 level (6674–6675). Their unnamed course placeholders have no approved course pool. Requirements stay unchanged; both cases are recorded in `tests/catalogue_disagreements.json`.

Classics minor: the audited seven-course plan contains five minor courses plus LAT 115/116 preparation for LAT 217; catalogue lines 3729–3732 exclude those preparatory courses from the five-course count. Recorded as explained, with no requirement change. Education Studies “PSY 11” remains unresolved, citing catalogue line 4675 and totals-notes line 56, Registrar question 13.

**A4 is not complete.** All 12 repeat identically within Linux, but 10 of 12 match Mac: Art History 111/112 and English 246/252 exchange equal-quality Year 2 terms across platforms. Strict sequential tie-breaking was too slow; the bounded tie cost still permits these ties. A different final-ordering approach needs its own speed evaluation.

## Screen and print (B)

- The form and PDF use the same document wrapper, compact lists and sizing; 760px has no horizontal overflow and phones use one column.
- Two- and three-role cards use the legend colours; text contrast passes 4.5:1.
- The title is HC - Planner; fillers say “extra course”; arrival term is Fall/Winter.
- Real output contains the Registrar GPA/declaration notes and the MAT 113 Economics-uniqueness qualification.
- Duplicate legend text and excess note spacing were removed to keep a 32-row schedule on page 1 and avoid a nearly empty final page.

Form URI: `planner-v49`. Final form SHA-256: `572c29b46e8d3a17cbdd5e61d94f94d925e1e0a50c319ae7db527755b4b8adb0`.

## Tests (C)

Microsoft [PICT constrained three-way generation](https://github.com/microsoft/pict/blob/main/doc/pict.md), pinned at `ab76c2548f551fcb46314e58653a1bd1172f3a72`, uses `/o:3 /r:20261215 /t:1`. Every model is checked independently for coverage of all valid triples. All 49 models passed the source-data/expected-answer gate before the long run. This app does not use AI responses in its planner tests, so saved AI-response replays are not applicable.

Per-PR five-major gate, Linux [run 49722737256](https://github.com/ae47250/HCplanner/actions/runs/49722737256):

| Major | Cases | Passed | Known limitations |
|---|---:|---:|---:|
| Economics BA | 64 | 64 | 0 |
| Psychology BA | 68 | 68 | 0 |
| Biology BS | 48 | 48 | 0 |
| Music BA | 67 | 65 | 2 |
| Elementary Education BA | 66 | 65 | 1 |

The 49-major Linux [run 49722881242](https://github.com/ae47250/HCplanner/actions/runs/49722881242) ran once in **86m36s** including setup: **3,026 cases across all 49 majors; 2,968 passed, 3 known limitations, 55 failures**. All 49 models cover all **29,385 valid triples**. The raw result is retained; focused repairs do not turn it into a green full rerun.

Two failures were generator mistakes: Communication’s “junior or senior” wording was parsed as senior-only; Nursing’s fixed sequence prevents exercising its offering rule through moves. The corrected generator tests the explicit fixed-sequence refusal and reports the unavailable move-rule edges. The remaining 53 failures are registered. All 53 were replayed locally; 51 still fail. The two local successes (Art History and Gender Studies combinations) still hit the work limit on Linux, confirmed in the focused run, so both remain listed.

**C1 rule-edge coverage is incomplete.** The following baseline searches found no move violating only the named rule; this does not establish that the rule is inapplicable or that no better test fixture exists. Nursing now records all move-rule edges as blocked by its fixed sequence.

| Missing baseline edge | Majors |
|---|---|
| full-term (35) | art-and-design-ba, art-history-ba, biochemistry-ba, business-ba, chemistry-ba, chemistry-bs, classical-studies-ba, communication-ba, computer-science-ba, data-science-ba, education-studies-ba, engineering-science-ba, english-ba, environmental-science-ba, gender-studies-ba, geology-bs, german-ba, german-studies-ba, health-and-movement-studies-ba, history-ba, international-studies-ba, kinesiology-integrative-physiology-ba, kinesiology-integrative-physiology-bs, latin-ba, medieval-renaissance-studies-ba, nursing-bs, philosophy-ba, physics-ba, political-science-ba, psychology-bs, sociology-ba, spanish-ba, sustainability-studies-ba, theatre-ba, theological-studies-ba |
| prerequisite (15) | anthropology-ba, art-history-ba, education-elementary-ba, education-studies-ba, english-ba, geology-ba, history-ba, international-studies-ba, latin-ba, medieval-renaissance-studies-ba, nursing-bs, philosophy-ba, political-science-ba, theatre-ba, theological-studies-ba |
| standing (9) | economics-ba, health-and-movement-studies-ba, kinesiology-integrative-physiology-ba, kinesiology-integrative-physiology-bs, latin-ba, nursing-bs, sociology-ba, spanish-ba, sustainability-studies-ba |

Original move sweep: [run 49722900091](https://github.com/ae47250/HCplanner/actions/runs/49722900091), `python3 tests/check_editing.py --sweep --departments`, ran **once** on `9f99ee0`. GitHub marked it cancelled after **4h00m17s** (05:01:18–09:01:35 UTC), at the configured four-hour job limit. Its `exhaustive-moves` artifact preserves the partial output. All 43 subject baselines passed, exposing the expected 11,700 moves. Economics completed **516/516 with no failures** in 1,514.77 seconds; the subject sweep logged **4,212/11,700**, with **three failures**. Total: **4,728/12,216 completed, 4,725 passed, 3 failed, 7,488 unverified**. The subject output reaches Education Studies; no final subject summary or full-sweep pass was emitted. It was not restarted.

All three failures use Biochemistry BA, basic math, entry 2026, Balanced:

| Move | Observed failure | Disposition |
|---|---|---|
| BIO 335 → Year 4 Spring | Offering refusal suggests Year 2 Winter; replay returns 504 at the 18-second request budget. | Not done: suggested terms must succeed when replayed. |
| CHE 342 → Year 2 Winter | Prerequisite refusal suggests Year 3 Winter; replay returns the same request-budget error. | Not done: suggested terms must succeed when replayed. |
| THR 115 → Year 4 Fall | Initial request returns 504 at the 18-second request budget. | Not done: a single-major move must finish within the budget. |

These failures are retained as strict sweep failures, not reclassified as passing or skipped by the known-failure registry. The fixed solver-work cap does not prevent this request wall-clock budget from expiring under the sweep workload; the precise performance cause has not been isolated. The response suggests “one major at a time” even though these requests already have one major, so that alternative is inadequate. Repair requires a separate focused scheduling/performance pass; the remaining 7,488 moves have no result from this run.

C2 model scope: the five fixed majors, permitted Economics second-major and Business-minor choices, three math placements, two entry years, earlier move/no earlier move, three representative source course codes per major (first/middle/last), and all 12 terms. The 4,112-triple score applies to this model, not every catalogue course under every possible program combination. The original exhaustive sweep separately covers every course/term move in its baseline plans.

C2 first run: 470 cases, 4,112/4,112 valid triples covered, 435 passed and 35 failed, **24m26s** including setup. Thirty had no baseline timetable; five exposed a generator limitation when its first candidate for an earlier move was immovable. The generator now tries other courses. Only those five cases were rerun: all five pass on Linux [run 49727541245](https://github.com/ae47250/HCplanner/actions/runs/49727541245), 3m including setup. Reconciled result: 440 passed, 30 documented no-timetable limitations; the full run was not repeated.

The single full standard run did **not** pass. Plan checks and independent oracles passed in both Core readings; bundle, wording and concurrency passed. The empty-course crash, Chemistry late-introductory regression, alternative-number wording mismatch and three missing planted faults were repaired; Linux targeted checks confirm those repairs. There are now 155/155 caught faults, 9/9 valid controls and all 138 checker messages exercised. The catalogue check now has 96 programs accounted for and no unreviewed discrepancy. The 17-case local form/API integration test and the added real 50-unit form check pass with a real local server; its first sandboxed run could not connect and was an environment failure.

Remaining strict failure: C3 Economics + Business Finance under the cautious Core reading returns a fixed-work-limit response on Linux (full 9.2s, skipped 8.9s); both should return a checked plan. Main succeeds in a local comparison. This test was not weakened. The existing continuing-student case `entry-2025-continuing` is also degraded: main takes 57s locally, while Round 4 returns a specific search-limit response within the budget; it is recorded as a known failure.

New known-failure entries (all inputs, expected answers and evidence are retained in `tests/known_failures.json`):

- `C1:music-ba:pict-029`, `C1:music-ba:pict-035`: Music + Classical Studies + Communication minor reaches the fixed search/work limit; the 39.75-unit combination is 4.75 units above the degree minimum.
- `C1:education-elementary-ba:add-minor-relation`: a real minor replaces five unspecified minor placeholders and can share Core courses; free units rise 0→1, so this is not a strict addition to a fixed requirement set. The relation test stays strict.
- `entry-2025-continuing`: continuing Economics + Business Finance reaches the fixed-work limit; main takes 57s locally.
- `C2:0021`, `C2:0032`, `C2:0036`, `C2:0062`, `C2:0071`, `C2:0072`, `C2:0079`, `C2:0093`, `C2:0098`, `C2:0100`, `C2:0131`, `C2:0141`, `C2:0146`, `C2:0158`, `C2:0163`, `C2:0202`, `C2:0258`, `C2:0272`, `C2:0326`, `C2:0331`, `C2:0344`, `C2:0358`, `C2:0383`, `C2:0403`, `C2:0406`, `C2:0414`, `C2:0430`, `C2:0434`, `C2:0441`, `C2:0452`: Elementary Education K-6 + Economics + Business minor has no four-year timetable. All six math/entry combinations require 45–45.5 units. A representative case also fails to find a timetable on main. The message still lists several constraints instead of naming the binding one; this wording is unfinished engine work.

Additional C1 entries from the 49-major run (the exact input, response and evidence are in the registry):

- **Search limit (8):** `C1:art-history-ba:pict-012`, `C1:classical-studies-ba:pict-039`, `C1:gender-studies-ba:pict-017`, `C1:health-and-movement-studies-ba:pict-000`, `C1:history-ba:pict-000`, `C1:kinesiology-integrative-physiology-ba:pict-034`, `C1:political-science-ba:pict-032`, `C1:spanish-ba:pict-039`.
- **Refusal attributed to the seven-unique-course rule (26):** `C1:business-ba:pict-001`, `C1:business-ba:pict-003`, `C1:business-ba:pict-005`, `C1:business-ba:pict-008`, `C1:business-ba:pict-009`, `C1:business-ba:pict-021`, `C1:business-ba:pict-034`, `C1:data-science-ba:pict-001`, `C1:data-science-ba:pict-003`, `C1:data-science-ba:pict-005`, `C1:data-science-ba:pict-008`, `C1:data-science-ba:pict-009`, `C1:data-science-ba:pict-021`, `C1:data-science-ba:pict-034`, `C1:education-studies-ba:pict-001`, `C1:education-studies-ba:pict-002`, `C1:education-studies-ba:pict-003`, `C1:education-studies-ba:pict-005`, `C1:education-studies-ba:pict-007`, `C1:education-studies-ba:pict-008`, `C1:education-studies-ba:pict-009`, `C1:education-studies-ba:pict-013`, `C1:education-studies-ba:pict-021`, `C1:education-studies-ba:pict-026`, `C1:education-studies-ba:pict-034`, `C1:education-studies-ba:swap-forward`.
- **Major-order free-unit difference (2):** `C1:classical-studies-ba:swap-relation`, `C1:latin-ba:swap-relation`.
- **Nursing generic refusal (17):** `C1:nursing-bs:pict-001`, `C1:nursing-bs:pict-002`, `C1:nursing-bs:pict-003`, `C1:nursing-bs:pict-004`, `C1:nursing-bs:pict-005`, `C1:nursing-bs:pict-010`, `C1:nursing-bs:pict-011`, `C1:nursing-bs:pict-012`, `C1:nursing-bs:pict-013`, `C1:nursing-bs:pict-014`, `C1:nursing-bs:pict-016`, `C1:nursing-bs:pict-019`, `C1:nursing-bs:pict-020`, `C1:nursing-bs:pict-023`, `C1:nursing-bs:pict-025`, `C1:nursing-bs:pict-026`, `C1:nursing-bs:add-minor`.

Focused Linux [run 49736460361](https://github.com/ae47250/HCplanner/actions/runs/49736460361), **1m28s** including setup: Communication 24 passed (including standing and its suggested-term replay), Nursing 12 passed / 2 known, and the two search replays both known. The Nursing fixed-sequence refusal is correctly checked; its offering edge remains unavailable rather than being counted as tested.

## Test changes and why

| File / line | Change and reason |
|---|---|
| `tests/check_round4.py:1`; `tests/round4_baseline.json:1` | New fixed owner sample, real-output baseline, annual units, free units, repeated schedules, Explore, speed and refusal checks. |
| `tests/check_generated.py:1` | Data-derived C1/C2 models, independent valid-triple coverage, concurrent-prerequisite checks, rule edges, relations, refusal replays and strict known-failure matching. Focused C2 selection and registry-backed C1 combination replay do not change full-run expectations. Standing alternatives are parsed correctly; fixed Nursing sequences receive their own refusal check, with unavailable rule edges explicitly reported. |
| `.github/workflows/plan-checks.yml:1` | Five majors per PR, manual 49-major/C2/original sweep jobs, isolated artifacts and a focused repair job. |
| `tests/check_edge_cases.py:220` | C1/C2 entries checked separately from the unchanged 191 reviewer cases; generated entries require input, expected result and evidence. |
| `tests/check_students.py:28` | Optional case selection for focused repairs; default still runs every student and the failure-injection check. |
| `tests/check_editing.py:157` | Plain-move fixture retains another first-Fall Writing 1 course. Moving the only such course legitimately requires another move; the zero-other-changes assertion stays intact. Main fixture was checked. |
| `tests/check_if_no.py:19` | Added N2, T18, N1a/N1e, certificate and Economics + Finance. Numbers/fit still must match; timing is printed separately, as authorized. |
| `tests/check_presentation.mjs:30` | Exact HTML comparison excludes bundled script spelling; both sizing scripts are executed against the same geometry and must agree. Added role colours, contrast, document wrapper, Winter field, real-output notes/filler checks and direct no-timetable explanation. |
| `tests/check_print.mjs:7` | Shared sizing import, real form at 760px, overflow proof and requested Explore PDF. Focused case selection avoids unrelated largest-pair searches; full mode still tests those pairs. All page/font/content checks retained. |
| `tests/check_reply.mjs:76,279,393` | Approved v48→v49 and form-byte hash changes. Year 1 text now counts major/minor units; the chat-move fixture keeps Explore distinct so the existing subsequent interaction remains possible. The real 50-unit request checks both visible explanations before the advisor notes. |
| `tests/edge_cases_histories.json:767` | Approved FY03 Winter input; no expected result changed. |
| `tests/oracle/check_plan.py:87,345,385,441` | Independent restricted-filler and Winter-waiver checks; interdisciplinary department fallback mirrors source-defined course lists. |
| `tests/oracle/faults_per_rule.py:336,401` | Three new faults exercise restricted fillers and Winter waiver; all prior faults and controls retained. |
| `tests/catalogue_disagreements.json:1` | Evidence for two unverifiable International Studies level limits and the Classics preparatory-course total; no requirement changed. |
| `tests/known_failures.json:1` | FY03 removed after passing; every parked generated case keeps its actual input, expected answer and evidence. |

## Scope, evidence and next action

Nonblank tracked source lines (Python, JavaScript, HTML, CSS, TypeScript and shell; excluding tests/data/results): **6,052 before → 6,121 after**; net +69. No new runtime dependency. PICT was explicitly authorized. Net changes by part, including each part’s tests and workflow: A +79 (136 added / 57 removed), B +49 (103 / 54), C +448 (456 / 8), against the respective +250 / about +40 / +450 budgets. B is nine lines over its approximate budget: the actual no-timetable workflow needed a direct capacity explanation, a correct Explore explanation and integration assertions for both. 119 source/test/workflow lines were removed rather than left unused; generated baseline/registry data are excluded. The diff statistics below include required generated data and bundled files; they are not the source-line budget.

Methods: existing mixed-integer scheduling and [HiGHS fixed-work controls](https://ergo-code.github.io/HiGHS/stable/options/definitions/); PICT’s standard t-way coverage score; existing planted-fault mutation tests; [WCAG 2.2 contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html). The owner’s free-unit and spread benchmarks judge this planner; a generic academic-course benchmark does not encode Hanover’s catalogue/transfer rules.

The three requested PDFs and 760px screenshot are retained under `results/round3-print/`. They come from the actual renderer and real generated plans, with a mocked ChatGPT transport; no live ChatGPT account or production deployment was used. PDF text checks confirm all course codes and choice boxes on page 1 and all 96 catalogue paragraphs unchanged.

Next action: review draft [PR #60](https://github.com/ae47250/HCplanner/pull/60), keeping the unresolved engine items visible; do not release while the documented acceptance failures remain. Undo before merging: close the draft PR; production is unaffected.

Recurring tooling detour (global, not a product defect): `repository-search-large-json-output` is recorded in the friction log at count 6, `AGENTS_CANDIDATE`. Three prior occurrences were 2026-10-17, 2026-10-18 and 2026-11-02; bounded file inventories and selected-field reads recovered each. Proposed instruction: “Before repository-wide content searches, inventory with `rg --files` or use `rg -l`; search verified source paths and keep match output bounded, especially when bundles or generated files exist.” This rule has not been added; owner approval is required.


A second existing global candidate, `gh-api-ansi-job-logs`, reached count 4: EconPlanner 2026-09-29 and 2026-10-18, HCplanner Round 3 2026-12-15, and this Round 4 run. Each recovered with the supported escape-sequence option. Proposed instruction: “For trusted GitHub Actions job-log downloads, use gh api --allow-escape-sequences and inspect only needed excerpts.” No instruction was added; owner approval remains required.

## Final Git diff statistics

`git diff 8d71283 --stat` (includes this report):

```text
 .github/workflows/plan-checks.yml  |  157 +++-
 api/_common.py                     |   32 +-
 api/plan.py                        |    2 +-
 app/api/mcp/route.js               |    9 +-
 app/api/mcp/widget-html.js         |    2 +-
 app/print/print-html.js            |    2 +-
 docs/round4-results.md             |  197 ++++
 docs/todo.md                       |   38 +-
 engine/optimize.py                 |   93 +-
 engine/termsched.py                |   47 +-
 scripts/build-widget.mjs           |    2 +-
 tests/catalogue_disagreements.json |    6 +-
 tests/check_edge_cases.py          |    4 +-
 tests/check_editing.py             |    5 +-
 tests/check_generated.py           |  212 +++++
 tests/check_if_no.py               |   18 +-
 tests/check_presentation.mjs       |   28 +-
 tests/check_print.mjs              |   30 +-
 tests/check_reply.mjs              |   19 +-
 tests/check_round4.py              |   64 ++
 tests/check_students.py            |    1 +
 tests/edge_cases_histories.json    |    1 +
 tests/known_failures.json          | 1758 +++++++++++++++++++++++++++++++++++-
 tests/oracle/check_plan.py         |   10 +
 tests/oracle/faults_per_rule.py    |    3 +
 tests/round4_baseline.json         | 1351 +++++++++++++++++++++++++++
 web/plan-view.js                   |   41 +-
 web/planner-widget.js              |   33 +-
 28 files changed, 4021 insertions(+), 144 deletions(-)
```
