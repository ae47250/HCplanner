# HCplanner

Pick one Hanover College major. HCplanner builds the plan that covers the major and
the Hanover Core while leaving the student the **most free courses**.

**Free courses = 35 units − units needed to cover the major and the Hanover Core.**
The gain comes from overlap: choosing Core courses that also count toward the major.

## Layers

1. **Engine** (this repo, deployed on Vercel). Deterministic code, no AI in the math.
   Takes a major, returns the plan and the free-course count, with a source for every rule.
2. **ChatGPT plugin.** A thin conversation front that calls the engine. It holds no
   academic rules of its own, so it cannot disagree with the engine.
3. **Web page** (optional, later) on the same engine.

## Where each piece comes from

| Source | Taken | Not taken |
|---|---|---|
| EconPlanner | Requirement allocation (which course counts for which requirement), term scheduler (adapted; it contains Economics-only rules), ChatGPT plugin connection (MCP route), report/PDF output, the rule that academic policy lives in one sourced folder and is checked by an independent test set | Its 2025-26 draft requirement text for other majors (unstructured, review required) |
| PathFinder (Purdue) | Requirement-tree data shape, separate shared college-wide requirement file, overlap marking (`doubleCountGroup`), source excerpt and checksum on every fact, catalogue-year rule | Transcript parser, CIP/job mapping, RIASEC profiles |
| HC-PF | Data only: 2026-27 program-card requirement lines (required / choice / optional), planning facts (alternate years, prerequisites), the catalogue PDF | AI matching. HC-PF is never edited from here (its rules forbid course-planning logic) |
| New here | The optimizer that maximizes free courses (integer programming, the method used in published degree-planning work such as WPI's degree-evaluation optimization projects) | — |

## Data sources (2026-27 catalogue)

- Hanover Core slots: catalogue, "The Hanover Core Curriculum" summary.
  Knowledge: LA 2 (different disciplines), HS 2 (different disciplines), PP 1, RP 1,
  SM/SL 3 (different disciplines, at least 1 SL), WL 2-course sequence.
  Skills: W1, W2, S, CP, QL, HW. First-Year Seminar 0.5 unit.
- Course-to-Core tags: each course description ("Satisfies / Partially satisfies X in the Hanover Core").
- Major requirements: HC-PF program cards.
- Catalogue text: `data/2026-27/catalogue-2026-27.txt`, made from HC-PF's `public/evidence/catalog.pdf` with `pdftotext -layout`
  (PDF SHA-256 2dbd9518f577807ec34551f25f34f0e1c9d4d9e40e3448ebf5e1a1108eaa92a8; text SHA-256 7747cadb..., the value recorded in core-map.json).
  The build scripts read this text file.
- Courses a student can't simply sign up for (instructor's permission, abroad or off campus, travel, taught in another language):
  `scripts/build-restricted.py` -> `data/2026-27/restricted-courses.json`. The engine never picks one for the Core unless the major names it
  or draws from its department.

## Open rules (do not guess)

- Can a Core **Knowledge** course also count toward the major, or toward two Knowledge areas?
  Not found in the catalogue. Until the Registrar confirms, plans are labelled
  "assumes overlap allowed; confirm with Registrar". Skills overlap is allowed (catalogue).
- Department exceptions (e.g. PSY 217 for ECO 461) are recorded with their source.

## Acceptance test (fixed before building)

- Economics: matches a hand count and EconPlanner.
- Business: matches a hand count, including the HS rule that ECO 113 + ECO 114 fill only one
  HS slot because both are Economics.

## Open rules that change the answer (ask the Registrar)
1. May a course count toward the major AND a Hanover Core Knowledge area? (engine default: yes; `--no-major-knowledge-overlap`)
2. May one course fill two Knowledge areas, e.g. CLA 225 (listed under both LA and HS)? (engine default: no; `--multi-knowledge`). The catalogue lists such courses under both areas and never says either way. Found by a blind reviewer on the History plan; worth +1 to +2 free courses.

## Term scheduler (engine/termsched.py)
Places the optimizer's courses into 12 terms (Fall, Winter, Spring/May x 4 years). Sourced rules: load 4 courses/4 units in Fall and Winter, 1 in Spring/May (EconPlanner policy/rules/terms-load-graduation.json); full-time = at least 3 units (catalogue course-load section); First-Year Seminar in the first Fall. Offering patterns come from the catalogue's own wording (scripts/build-offerings.py -> data/2026-27/offerings.json); department facts the catalogue omits go in offering-overrides.json with a source (ECO 461: Winter, senior).
Limits, stated plainly: real section schedules exist only for Economics (EconPlanner). For other majors "alternate years" courses cannot be pinned to a year; the plan flags them "confirm year". A course with no stated term is assumed to run in Fall or Winter. Placement ordering (100-level first, etc.) is my own heuristic, not a Hanover rule.
Open: ECO 161 is excluded from the Economics electives pending a department ruling.

## Hand corrections (`data/2026-27/slot-overrides.json`)

When the automatic converter cannot read a card line but the card text plainly supports a spec, the spec is written by hand in this file. Each entry names the card line it replaces (the build stops if the card text changes), says why, and shows up in the plan's ADVISOR NOTES as "HAND CORRECTION". Entries that rest on a judgement rather than on printed words are labelled "Judgement" or "OPEN RULE":

- Latin BA: "Four 300-level LAT courses"; LAT 320, 321 and 324 are the only regular ones (LAT 307, 360, 370 are Directed Study / Special Topics). Modelled as LAT 321 and LAT 324 twice each (both "can be repeated for credit"), which avoids LAT 320 ("Offered every third year"); LAT 320 can replace any one (OPEN RULE: do repeats count? ask the Registrar).
- German BA / German Studies BA, Spanish BA: the catalogue totals only add up if the pooled lines are separate from the named courses; modelled that way (Judgement).
- Sustainability BA: SUST 457 / 471 have no catalogue entry; modelled as one course of an assumed 1 unit.
- Geology BA / BS: the field course counts as one of the four additional courses (the card's own reading, from the 8.25 total), so three more are needed.
- Nursing BS: all seven NUR courses required (the card marks the line "required"; the 15-unit total checks). The 8.75 Ivy Tech ASN units are NOT modelled, so its free-course figure is an overestimate.

## Fixes after the "is it any good" review (Nov 2026)

- Headline: a major with unmodelled lines now says "AT MOST" with a WARNING above the table (API and ChatGPT tool too).
- Nursing: the 8.75 Ivy Tech ASN units are counted (free figure 3.5, was 12.25); no term plan (own pathway).
- French BA: the "8 French courses" line is now modelled (judgement; total 9 fits).
- Prerequisites: "ANTH 162 or a sociology gateway course" plans ANTH 162 (same unit cost); "a 100-level Political Science course" accepts any full-unit PLS 100-level course. Recorded as "PREREQUISITE ASSUMED".
- Term plan: EDU 221 is placed in Year 1 (catalogue: entry course; apply by Oct 1 of sophomore year); a course with one prerequisite now follows it closely (language 115 then 116).
- Card notes that say a printed course has no catalogue entry (e.g. MAT 213, HIS 227) now appear as CARD NOTE in the advisor notes.
- Advisor note texts use the web-tool setting names (major_knowledge_overlap = false) instead of command-line flags.

## Fixes after the second "is it any good" review (Nov 2026)
- Courses that are in a Core list but have no 2026-27 catalogue entry (37) are never chosen unless the major names them; when a major names one, the plan says so (NO CATALOGUE ENTRY).
- Prerequisites printed without a colon ("Prerequisite CHE 341.") are now read (13 more courses, e.g. CHE 344, CHE 225, BIO 214, GER 322, MAT 243); MAT 212's garbled paragraph is handled by hand.
- Chemistry BS research line: one CHE 309 (0.50 unit) is planned, which also satisfies CHE 409's prerequisite.
- Language majors: advisor notes now say the Core language may be met by the major's own language (open rule) and that the plan assumes a student who places at the major's first course.
- Secondary Education: headline and plan say a second (teaching) major is required and not included.
- Known limits, not fixed: EDU 403 is placed a term before student teaching (catalogue says it runs alongside); CS 220/223 are not forced into Years 1-2 (catalogue recommendation); alternate-year courses may share a term; every Fall and Winter is filled to 4 units, so a plan has no slack.

## Fixes after the third "is it any good" review (Nov 2026)
- Courses whose description says "Does not count toward the major" (12, in data/2026-27/not-for-major.json, built by scripts/build-not-for-major.py) are never used to fill an open department slot (GER 201, ARTD 307 were being chosen).
- Art and Design: "3 additional art electives" is now three full-unit ARTD courses (hand correction); free courses 15.25 -> 12.75, matching the catalogue's 12.5 major courses.
- Any course in a plan without a 2026-27 catalogue entry now gets a NO CATALOGUE ENTRY note (PHY 499, GER 457, ARTD 471 ...). The Physics catalogue lists 3 cognates but counts 2 ("10.5 + 2 = 12.5"): unresolved, ask the Registrar.
- PHY 408 and 409 (two halves of one thesis) are planned in separate terms.
- The term-plan heading says Core courses shown are one example choice; the Education Program note appears only for education majors; the tool headline repeats that the number assumes major courses may also count toward Core Knowledge areas.
- Not fixed: ECO 113/114 "recommended by sophomore year" and CS 220/223 recommendations are not forced; stacked alternate-year courses (Anthropology) are flagged one by one only; Music, English, Anthropology still have unmodelled "N other courses" lines (headline says AT MOST).

## Fixes after the Finance failure (Nov 29, 2026)
- A live chat asked for Business with a Finance concentration and got a no-concentration plan. Cause: the chat could pass only the major, and the form pre-selected "Business (no track)". Now the chat passes the concentration, start year and math level the student said, and the form has no concentration pre-selected; "Show my plan" stays off until one is chosen.
- Instructions to ChatGPT now start with what HCplanner cannot do and forbid writing plans, course lists or PDFs by hand (OpenAI: keep the key points in the first 512 characters).
- Core choices: no course needing permission, taught abroad, involving travel or taught in another language (ENG 350 in Florence was in 10 of 68 plans, FRE 312 in 35); among equal-cost courses the engine now prefers lower-level ones. Free-course numbers unchanged for all 68 plans.
- The card lists course names, and a plan over 35 units (Nursing, 35.5) says so in words instead of "-0.5 of 35".
- Solver versions fixed (requirements.txt) so the server picks the same courses as the tests.
- Tests: `python3 tests/check_plans.py` (every plan) and `tests/cases.md` (cases to replay in ChatGPT after each release).

## Term-plan timing rules (Nov 29, 2026)
- A 100-level World Language sequence is placed in Years 1-2 (hard), preferably the first course in Year 1 Fall and the second in Year 1 Winter (owner rule).
- A Core Health and Fitness activity course (HFA) goes in Year 3 (owner rule).
- A W1 course in the first Fall where possible (catalogue line 1974); 100-level Core courses preferably in Years 1-2 (catalogue line 2589).
- The form asks about years of one language in high school; 2 years adds a placement-test note, 3 or more says the student starts at 116 or above (catalogue, French, German and Spanish sections).
- The 2026-27 catalogue sets no year deadline for the language requirement (searched; Nov 29, 2026).

## Independent oracle (tests/oracle/)
`tests/oracle/check_plan.py` re-checks a finished plan from the data files alone, without importing the engine: every major and minor requirement, the Core, units, prerequisites and their order, catalogue term limits, term loads, the seminar, standing, the owner's timing rules and restricted courses. `tests/oracle/run_all.py` runs every major and concentration (basic and calculus placement) and also plants known faults to prove the oracle catches them. GitHub runs both test files on every push (`.github/workflows/plan-checks.yml`). Modelled on EconPlanner's Independent Oracle: if the engine and the oracle disagree, settle it from the catalogue, never by bending one to match the other.

## Minors, placeholders and the requirements map (Nov 29, 2026)
- Minors: `scripts/build-minors.py` writes `data/2026-27/minors/*.json` for all 46 minors the catalogue prints, each with its catalogue sentence copied word for word and its page. A plan can add up to two minors. Catalogue rules applied: at least 3 courses of each minor used for no other program, each minor's own overlap limit (e.g. Asian Studies, Gender Studies, Greek, Latin), no minor in the major's discipline (p.11-12). Minor courses follow the same no-double-counting-with-the-Core setting as the major.
- Unnamed courses ("three others drawn from the list below" with no list printed, "four courses approved by the department") are planned as placeholder items such as INS 901, so the free-course number is not too high. Hand additions for majors' unmodelled lines: `data/2026-27/major-additions.json` (each names the card line it covers).
- Units: catalogue entries with a standalone "0.25 unit." sentence (applied music, ensembles, THR 051, COM 049) now read 0.25, not 1; a part-unit course cannot fill a Core Knowledge course on its own; "N units from" lines count units.
- If the programs need more than fits in four years, the plan says so instead of failing.
- `tests/check_totals.py` compares each major's planned size with the catalogue total (results/totals-check.json); `scripts/build-requirements-map.py` writes `data/2026-27/requirements-map.json` and the readable `docs/requirements-map.md` (every requirement, catalogue page, and whether it is counted, approximated, unnamed or not counted). The `get_requirements` tool answers requirement questions from it.
- The server runs the independent oracle on every plan before returning it; a plan it rejects is not shown (the student gets an error with the checker's reasons). GitHub Actions cannot run on this account until its billing or spending limit is fixed; run `python3 tests/check_plans.py` and `python3 tests/oracle/run_all.py` locally meanwhile.

## Fixes after the product review (Nov 29, 2026)
- Course pairs the catalogue forbids ("Not open to students with prior credit in ...", "cannot receive credit for both") are never planned together; "open only to first-year students" goes in Year 1; "may not be taken after" order is kept (`scripts/build-exclusions.py` -> `data/2026-27/exclusions.json`; pairs where one course is a required step to the other, like MAT 101 -> 113, are dropped).
- Courses that open other planned courses go early (BUSN 211, PSY 111); 100-level math finishes by Year 2; PSY 220 by Year 2 (catalogue).
- A choice uses a real, on-campus course when one exists, rather than a course with no catalogue entry (SPA 227) or one taught abroad (FRE 227, BIO 214); if that makes the plan impossible, it plans again with them allowed and flags them. Special topics and similar courses are never auto-chosen. Options open to everyone are preferred over ones needing permission or a GPA.
- The default lets a major course also count for the Core. `--no-major-knowledge-overlap` turns this off for a cautious reading; the Registrar has not confirmed which reading applies. When the cautious reading does not fit, the card also shows the result if overlap is allowed; no negative free number is shown.
- Music: applied lessons and ensembles counted (4 units at the catalogue minimum) and the audition noted. Elementary Education's second version is shown as "No teaching licence (a minor is required)"; choosing a minor meets that line.
- Second product review fixes: a minor that overlaps too much gets extra courses from its own department (catalogue p.12, "sufficient extra coursework") instead of failing; each minor's overlap limit exempts the major's required courses only where its sentence says "Except for ..." (Creative Writing and Gender Studies do not); Biology and Chemistry minors are refused with the Biochemistry major (p.65); BIO 161 is not used to fill a Core area unless a program names it (p.66); one intro statistics course is preferred over two; when 4 units a term do not fit, the plan tries heavier terms (up to 5.25 with the advisor's approval, p.14) and says so; when Spring/May terms cannot all be filled within 35 units, the plan goes slightly past 35 and says so; majors that still need a minor say so.
- Scheduling fixes (Nov 30, 2026), rules in `data/2026-27/order-rules.json`:
  - EDU 403 goes in the same term as student teaching (catalogue: "done in conjunction with student teaching"); its 0.5 unit sits on top of the 4-unit term and the plan asks the Education Department to confirm. 300-level Education courses come before student teaching (catalogue Decision Point 2). Student teaching is preferred in the final Winter (planner judgement). The no-licence track, which lists EDU 403 but has no student teaching, gets an "ask Education" note.
  - Music applied lessons and ensembles are split into 0.25-unit terms, one per Fall/Winter term from Year 1, instead of one-unit lumps.
  - A major's own 100-level courses go in Years 1-2 (catalogue: 100/200-level courses are for first-year students and sophomores), e.g. Theatre THR 114 and THR 121.
  - FRE 320 comes before the advanced French literature courses (FRE 320's catalogue entry); a language course taught in the language and numbered 220+ comes after the intermediate course (planner judgement).
  - "Or concurrent enrollment in X" prerequisites allow the same term (7 courses, e.g. PHY 186 with MAT 122).
  - Language placement with a language minor checked (French + German minor, Psychology + German minor, History + Spanish minor): Year 1 Fall then Winter; no change needed.
  - Checker: 188 plans clean; 21 of 21 planted faults caught (4 new: EDU 403 term, methods after student teaching, two lesson terms together, a lesson term missing).
- Even term loads (Nov 30, 2026, owner request; method follows the Balanced Academic Curriculum Problem, CSPLib prob030):
  - Rule, written before the run and checked by the oracle: Years 2-4 Fall/Winter totals (lessons, HFA and free units included) at most 1 unit apart; Year 1 never the heaviest term after excluding FY 101 from this balance comparison only (owner approved December 11, 2026); FY 101 still counts fully toward actual term loads, graduation and tuition; senior comprehensive exams in the final Winter (2026-27 calendar: Feb 13 and Mar 13).
  - Year 1 Fall aims at 3.5 units (First-Year Seminar plus three courses) when that does not push an intro course past Year 2. 31 Fall/Winter units over 8 terms leave no room to lighten both Year 1 terms.
  - 100-level courses stay in Years 1-2 (catalogue: juniors and seniors take 100-level courses only when needed or with permission); where a heavy major forces one later, the plan says so.
  - Music: the separate "one course credit" item was a double count and is removed (the unit comes from the lessons, catalogue "A total of one unit may be applied toward the major"); major-area lessons every Fall/Winter term through the senior recital; ensemble and minor-area lessons in back-to-back terms; the card shows each term's lessons as one item.
  - Exam units worked out from program totals: CLA 499 = 1 (CLA 401 prints 0.50 unit, so the Language and Literature total 9.5 leaves 1 for CLA 499; the earlier 0.5 was wrong), GEO 496 = 0.25, ENV 496 = 0.25 (`data/2026-27/unit-overrides.json`); EDU 499, MUS 499, THR 499 counted as 1 unit and flagged for the Registrar.
  - Before -> after, all 66 plans with a term plan: largest Years 2-4 spread 1.5 -> 1.0 units; plans failing the rule 14 -> 0 (10 uneven, 5 with the exam outside Winter); Year 1 Fall at 3.5 units in 45 plans.
- Independent check of the requirement data (Nov 30, 2026). Two outside readers copied every major, minor, track and
  the Core straight from the catalogue, without seeing our files: five fresh Claude agents reading the repo PDF
  (results/independent-check/p*.json, core.json; instructions INSTRUCTIONS.md) and GPT reading the same PDF through its
  public copy hc-pf.vercel.app/evidence/catalog.pdf (results/independent-check/gpt/). The comparison scripts are in the
  same folder (compare.py, three.py). Corrections made where the catalogue wording settles it:
  - Psychology BS: the fourth cognate pair option ("two of KIP 215, 322, 330, HMS 324", p.156) was missing.
  - Elementary K-6 licensure: EDU 213 Elementary Math Concepts added (p.93 prints it as "MAT 213").
  - Secondary 5-12 and P-12 licensure: EDU 499 added (p.91: certification requires "... 461 and EDU 499"); P-12 also
    gets EDU 312 (p.92: "otherwise is the same as the Secondary Education certification requirements").
  - Engineering Science: at least four of the five Engineering units at the 300 level (p.99: four of the six elective
    units), so the rule holds whatever science elective is picked.
  The oracle now also checks that a plan carries the major's unnamed courses ("four other appropriate courses").
- One planted fault per oracle rule: tests/oracle/faults_per_rule.py plants 66 faults, one for each message the oracle
  can raise, and each must be caught by its own rule. Result: 66 of 66, every message exercised.
- Open questions for the Registrar are collected in `docs/registrar-questions.md` (rolling list; on hold, not sent).
- Three gaps closed (Nov 30, 2026):
  - Repeated courses: a course a program requires more than once (THR 051 four times, PHY 301 twice, LAT 321 twice;
    the Theatre minor's THR 051 twice) is planned once per time, each in its own term, with the course's own units,
    term limits, standing and prerequisites ("THR 051 (2/4)"). The extra units now sit in real terms. The oracle
    checks every time is present, in different terms, and meets the course's rules.
  - Environmental Science: the Geochemistry and Geophysics tracks may end with ENV 408-409 (catalogue p.109); ENV 409
    follows ENV 408. A line added in `major-additions.json` can now replace a card line for its tracks (`replaces`).
  - Teaching Diverse Learners (catalogue pp.91-93), as versions of the Education majors: Elementary K-6 licensure with
    the Mild Interventions licence (EDU 458 Integrated Student Teaching in place of EDU 456), K-6 licensure or no
    licence with the six Teaching Diverse Learners courses in place of the minor, and Secondary 5-12 or P-12 with the
    Mild Interventions dual licence (EDU 458 in place of EDU 455 or 459). The Social Justice Leadership certificate is
    not planned: it needs acceptance into the program, and two of its four required courses (SJ 402, 403) have no
    catalogue listing (Registrar question 24).
  - Timing sentences the readers missed: PHY 301, MAT 461 ("Open to junior and senior ...") and PHI 351 ("May be taken
    junior or senior year") go in Year 3 or later; ENV 201 by Year 2; ENV 401 in the senior year
    (`offering-overrides.json`, fields `standing` and `by_year`).
  - Checks: run_all 198 plans clean, 24 of 24 faults; faults_per_rule 72 of 72, every oracle message exercised;
    check_plans all passed.
- Social Justice Leadership certificate (Nov 30, 2026, owner request): an optional choice under the minors in the form
  (`--certificate=`; data in `data/2026-27/certificates/`, catalogue pp.163-166). It does not take a minor slot, and
  the minor-only rules (three courses of its own, overlap limits) do not apply. Lines: SJ 161, 257, 402, 403; two units
  from the Defining Social Problems list and two from the Addressing Social Problems list, not both from one department.
  SJ 402 and 403 have no listing (shown as printed, flagged); SJ 412 is offered as the SJ-prefix elective. A blind
  reviewer checked the file against the catalogue: both elective lists match exactly; its points on the cross-listed
  SOC/THS 235-236, page numbers and two notes were fixed. Acceptance, co-curricular work and the paid internship
  are in the notes. The oracle checks the certificate's lines, and now also that no minor or certificate course counts
  for the Core when the plan says no double counting. Tests: 202 plans clean; 78 of 78 planted faults caught.
- GPT review and judges (Nov 30, 2026): today's data (certificate, Education versions, Environmental Science, repeated
  courses, timing rules) went to GPT, which raised 47 findings (results/gpt-review-2026-11-30/gpt-review.md). The
  builder answered each with evidence (planner-response.md); five independent judges weighed both sides against the
  catalogue, the code and real plans (rulings.md): critic upheld 24, defence upheld 14, split 11. Fixed from the rulings:
  - Hand-added notes now print in every plan (before, entries without "covers" lost them, so the PSY 244 and literacy
    notes never reached a student); version-only notes (track_notes).
  - Secondary licensure versions require PSY 244 (p.92); version labels name the teaching subjects (p.93); the plan
    lists which 33X methods course fits which subject; literacy-endorsement and EDU 252/255 order questions print in
    the Mild Interventions versions; Education checkpoints (Decision Points, Praxis, GPA, background check) print in
    every Education plan; MAT 339 note for Mathematics (p.138).
  - Elementary: the no-licence version is renamed "No teaching licence (a minor is required)" (its card name read like
    a licensure version); HIS 227 back in the history list; admission flagged for EDU 308/310; chosen minors must be
    confirmed as approved; the no-licence Teaching Diverse Learners route is marked unconfirmed; the minor warning no
    longer shows on the Teaching Diverse Learners versions.
  - Environmental Science: the field course is a condition on courses already chosen ("condition_only"; engine and
    oracle), since the track totals leave no room for a separate course; ENV 496 = 0.25 unit (7.25 total). All three
    geology tracks now match the catalogue totals exactly and show one more free course (Environmental Geology 9.75 ->
    11.5 under the cautious reading). CHE 351 back as printed, C- grade in the label, physics note, 16X note.
  - Latin: LAT 321 and LAT 324 twice each instead of forcing LAT 320 (offered every third year); same units.
  - THR 051 production condition; MAT 461 out of the Mathematics minor's open line; page references fixed.
  - Certificate: visible card and ChatGPT warnings (acceptance, workshops, internship, courses with no description);
    SJ 161 preferred before the other SJ courses; notes cite p.12 on shared courses.
  - Open questions 30-35 added to docs/registrar-questions.md, and each also prints in the affected plans.
  - Checks: 202 plans clean; 24/24 and 79/79 planted faults caught; check_plans passed; totals check and requirements
    map rebuilt.
- Title-only courses (Nov 30, 2026): the catalogue prints 113 courses with a number and title only (Special Topics,
  Directed Study, Senior Thesis, Internship). scripts/build-catalogue-courses.py now keeps them (1 unit; Directed Study
  307 = 0.5, p.54), so a major that names one (GEO 471, CLA 471, GNDS 471, ARTD 471) no longer gets a false "NO
  CATALOGUE ENTRY" warning. They stay out of automatic choices (engine rule unchanged), and the oracle now checks
  that no Special Topics, Directed/Independent Study, internship, thesis or practicum course is planned unless a
  program names it. Tests: 202 plans clean; 24/24 and 80/80 planted faults caught.

## Totals test (Dec 1, 2026)
- `python3 tests/check_totals.py <HC-PF cards folder>` now FAILS on any difference between a plan's major units and the
  catalogue's printed total unless `data/2026-27/totals-notes.json` explains that exact amount with its catalogue reason.
  It also fails when a major has no total and is not listed as having none. Result on Dec 1: 73 majors/tracks, 18
  explained differences, 0 unexplained, PASS.
- Found and fixed: CLA 499 was 0.5 unit; it is 1 (see above). Totals added by hand for Classical Studies and History;
  Engineering BS marked as having no printed total (the card had picked up the Engineering Core's "Total of 10").
- Open (Registrar questions 36-37): Business TDM can total 12.5 with ENGR 101; Classics Archaeology and History's list
  adds to 10.5, not the printed 11.5.

## GPT full review of the requirements map (Dec 1, 2026)
- Six blind ChatGPT reviews (all 119 program entries, with the cited catalogue pages); 361 findings triaged against
  the code; judge on 5 disputed readings. Record and fixes: `results/gpt-review-2026-12-01/README.md`.
- Engine: minor notes now print; `min_at_level` accepts `"with": [line ids]` to count another line's course
  (Engineering Science "four of the six elective units"). Oracle checks the same.

## Structured catalogue (Dec 1, 2026)
- `data/2026-27/catalogue-2026-27.json` (pages > blocks with ids like `p142-b002`, positions, table cells) and
  `catalogue-2026-27.md` (same text, a heading and link per PDF page). Built from the same PDF (sha 2dbd9518...).
  Checked against the pdftotext copy: 104,671 words, the only differences are hyphens the plain text drops at line
  ends. `tests/check_quotes.py` now reads the JSON and records the block id where each quote is found.
- Use the .md file when giving the catalogue to GPT or a judge: page headings make citations unambiguous.

## GPT read-only audit of commit 5c4bc6b (Dec 1, 2026)
Checked each finding against the current code; fixed and covered by a planted fault each (88 faults, all caught):
- Seven courses of the major must be used by no minor (p.12), in planner and checker.
- A chosen minor's unchecked lines now make the free count "at most" (API `minor_lines_not_modelled`).
- Environmental Science minor: no science course from a natural-science major's own department (p.109; judgement on "focus", printed).
- Major-only courses (`data/2026-27/majors-only.json`): BIO 462, COM 461, CS 461, ENGR 401, MAT 461, PHI 351.
- Prerequisites: COM 463 needs COM 342/345/351; CHE 409 needs CHE 309 (0.5 unit); BCH 412 needs four earlier CHE and four BIO;
  ENGR/ENV/PHY 409 after 408; "Senior major standing" (THR 471) now read as senior standing.
- Order and deadlines (`order-rules.json`): International Studies ECO 114 before ECO 333/337 and ANTH 162 before the area course;
  Psychology's PSY 231/233/234/244/247 by the end of Year 3.
- German majors: GER 222, 243, 322, 343 (taught in English) no longer count as courses in German.
Kept as a planner choice: ECO 113/114 by Year 2 and PSY 220 by Year 2 are planning targets (the catalogue recommends them).
Not done: the Music ensemble route for the Core LA area (an extra option, not an error).

## Input sweep and screen-agreement test (Dec 1, 2026)
- `python3 tests/sweep.py` runs 1,467 combinations through the live-site path (planner, then the independent checker):
  every major and version x 3 math levels x Core-overlap setting x 2 entry years; every minor with 8 majors; the
  certificate with every major; 150 random mixes of two minors, certificate, entry year 2026-2030, language. Result:
  1,454 pass, 13 refused as they should be (a minor in the major's own discipline), 0 fail. `results/sweep.jsonl`.
- The first run found 6 failures, now fixed:
  - Chemistry BA/BS with the Physics minor had no plan: CHE 311/312 name PHY 185 only, and every 300-level physics
    course needs PHY 186 (185 and 186 cannot both be taken). PHY 186 now also satisfies CHE 311/312 (judgement;
    Registrar question 41).
  - 5 heavy combinations (two minors) whose course set fits no four-year schedule were refused as "checker rejects";
    they now come back as a plan that says no four-year schedule fits (`no_schedule_fit`), as the form already showed.
- `node tests/check_parity.mjs` checks that the local planner, the live ChatGPT tool and the ChatGPT form show the
  same plan, free-course number, "at most" wording, courses and advisor notes (12 samples). The first run found the
  live site placing courses in different terms than the local copy for 2 samples (equal solutions, solver ties);
  both solvers now run single-threaded and to the exact best, so the same inputs give the same plan everywhere.
- To-do list: `docs/todo.md`.

## Students who have already started (Dec 1, 2026)
- Inputs (API `/api/plan`, the ChatGPT tool `plan_major`, and the form): `completed` (Hanover course codes done or in
  progress; AP, dual or transfer credit only as the Hanover course it was accepted as; a repeated course such as THR 051,
  or a term of lessons or ensemble such as MUS 901, is listed once per time done), `transfer_units` (other accepted
  credit, 0-18 units) and `next_year` + `next_term` (the next term to plan). `entry_year` now runs 2022-2030; a start
  before Fall 2026 needs a next term in 2026-27 or later.
- What the plan does: completed courses count wherever they fit best and are never planned again; nothing is placed
  before the next term; "by Year N" rules whose window has already closed are not dropped silently: the course is
  planned anyway with a "LATE:" note. Notes also list completed courses that count only toward the 35 units and
  completed courses taken without the listed prerequisite. The free-course number for a started student counts only
  the choices still open.
- Catalogue year: the catalogue (p.1) says the Core and degree requirements are those of the year the student first
  enrolled, and the major's are those in effect when it was declared. HCplanner has only the 2026-27 catalogue, so a
  student who entered before Fall 2026 gets a "CATALOGUE YEAR" note saying so.
- Tests: `python3 tests/check_students.py` (20 fictional students in `tests/students.json`, each with its expected
  result written before the feature was built: all pass). The sweep adds 146 students who followed the planner's own
  plan for one or two years and then plan again (every major and version): the second plan must exist, pass the
  checker and still fit a schedule. The sweep is now 1,613 combinations: 1,598 pass, 13 correctly refused, 2 skipped
  (Nursing has its own sequence, so no Year 1 to follow), 0 fail. Planted faults now 92 (four new: a course in a past
  term, a completed course planned again, a completed course missing from the course list, an excused deadline that
  was not late), all caught; every checker message is exercised.
- What the follow-the-plan students found, fixed: (1) a done course was planned again (rule for dropping done
  courses was wrong); (2) a repeated course done once was reported "placed twice" by the checker; (3) a music student
  could not record lesson terms already taken, so the rest never fit; (4) the "fits in four years" room check ignored
  the terms already past. Found but not a defect: a student who lists only required courses and leaves out
  electives has too few units counted; the no-schedule note now says to add them.
- The screen-agreement test then found Nursing's plan cut off before its advisor notes (a crash in the new
  catalogue-year note, only for majors with no term plan; the API still returned the partial plan). Fixed, and the
  API now refuses any plan the planner did not finish, so the sweep and parity tests catch such a crash.
- FEW COURSES ENTERED: when a started student enters at least 2 units fewer than the normal load so far (4 in each
  past Fall and Winter; Spring/May left out because it is optional), the plan says so at the top and asks whether
  courses are missing. The 2-unit margin is a judgement. Tested: S21 (2 courses at Year 2 Winter) gets it; S22 (12
  units) and all 144 follow-the-plan students do not.
- Blind "is it any good" review (Dec 1; reviewer saw only the code and the question). Fixed, each with a student in
  tests/students.json that fails on the old code and passes now: a student who passed Calculus I was told to take
  precalculus (S23); a course from an older catalogue refused the whole plan (now counted as general credit with a
  note, S24, S13 changed accordingly); travel and prerequisite warnings for courses already finished (S25). Also fixed
  without a student: the "if the Registrar allows" number ignored completed courses; an empty term plan now says why
  under its heading; an engine crash is no longer reported as "no way to finish with these courses".
- Not covered: deciding which AP or transfer credit Hanover accepts (the Registrar decides; enter the result), grades,
  and the student's own catalogue year (see above).

## Transfer students, course order and wording (Dec 1, 2026, after the blind review)
- Transfer inputs: `hanover_start` (the fall of the first Hanover term; it sets the catalogue year, while `entry_year`
  still sets the dates), `transfer_core` (Core area codes the Registrar accepted transfer credit for, one per unit;
  the plan schedules nothing more for an area filled this way) and `transfer_courses` (which completed courses were
  taken elsewhere). With them the plan warns "AT LEAST HALF AT HANOVER" when more than half of the courses counted
  toward a major or minor were taken elsewhere (catalogue PDF p.8 and p.11). Students T1-T6 in tests/students.json.
- Students planning from Year 2 or later (most of their remaining Core falls in Years 3-4) get 200/300-level Core choices where one of the same cost exists
  (catalogue, Enrollment in 100-level courses, PDF p.15). Student S26: previously ENG 186 and THR 125 in Year 3, now
  ARTH 213 and MUS 231. Across 72 students who followed the plan for two years: 2 such placements before, 0 after.
- Major courses that open later major courses are pulled earlier. Measure (rule written before the change): a major
  course placed in the term right before the Year 4 course that needs it. Across all majors, first-year and
  follow-the-plan students: 85 before, 26 after (the rest are fixed sequences such as a senior capstone).
- Insider wording removed from what students see: Core codes in notes now carry their names, engine flags, internal
  ids and file paths are gone, and the course table has a legend. `python3 tests/check_wording.py` fails if any return.

## Registrar schedule: terms, class times and labs (Dec 1, 2026)
Source: the Registrar's 2025-26 and 2026-27 course schedules (CSV), supplied by the faculty advisor, who confirmed 2026-27 is
final. `scripts/build-schedule.py` turns them into `data/2026-27/schedule.json` (no instructor names).
- **2026-27 (hard rules, owner rule "known times and offerings MUST be used"):** a course is planned only in a term the schedule
  lists it in; a course not on the schedule is not planned in 2026-27; each planned course gets one section, and a lab course one
  lab section with the matching letter (lecture A, lab A1), so that no two classes meet at the same time. The term plan prints
  the sections under each 2026-27 term. A student whose terms left are all in 2026-27 is told which needed courses the schedule
  does not offer. Exception: a comprehensive exam missing from the schedule is still planned (the catalogue calendar dates it).
- **Later years (estimates, flagged in the notes):** a course is expected in the terms it ran in 2025-26 and 2026-27; an
  "alternate years" course seen in only one of those years is expected two years later; class times are not checked.
- **Labs:** 94 courses have lab sections; the lab is part of the course (no extra unit). The plan names the lab for 2026-27 and
  says "register for one lab section that goes with your lecture section" for later years.
- **Final-year students (every term left in 2026-27):** course choice itself respects the schedule: only courses offered in the
  terms left, a prerequisite offered in an earlier term, room in each kind of term, and no two single-term courses that clash at every
  section. When nothing fits, the student is told which course and why (for example "ECO 461: its prerequisite ECO 214 does not run
  in an earlier term left").
- **Owner decisions after the blind review (Dec 1, 2026):** a course on neither schedule is avoided even when that costs a free
  elective (cost measured: Psychology BA and BS lose 0.25 unit; the other 71 major plans are unchanged); a major that requires
  CHE 161 gets it in Year 1 where it fits; a course seen in only one of the two schedules is expected every other year (estimate);
  a lab section goes with its own lecture letter first.
- **Checks:** the oracle re-checks the term, section, lab and clash rules from the schedule; 8 planted faults cover them;
  students C1-C5 test a first-year, two seniors stopped by the schedule (with the reason), a senior who now gets a plan, and a lab course.

## Dec 3, 2026: term placement, low math placement, two majors

Owner decisions are in `data/2026-27/rulings.md` (Dec 3 rows). What changed in the code:

- **May-only courses** (`engine/optimize.py`): each course that runs only in Spring/May must claim its own usable May term, so the chooser cannot pick more of them than there are May terms.
- **Estimates beat pacing** (`engine/termsched.py`): a term a course has never run in, and the off year of an every-other-year course, now cost more than uneven pacing; every 100-level course prefers Years 1-2.
- **Second look** (top of `engine/optimize.py`): the planner runs once and, if the plan has warnings, tries a few variants (fewer 100-level free choices; free choices that ran in one schedule year) and keeps one only if it has the same free units and fewer warnings. Each variant has 12 seconds, all variants 25.
- **Low math placement**: below calculus, no Math, Computer Science, Physics, Chemistry, Data Science, calculus-based, statistics or logic course as a free Core pick; a HEAVY TERMS note when calculus shares a term with two other required math or science courses.
- **Two majors** (`--major2`, `--track2`; form v24): a second Bachelor of Arts major is planned with the minors' machinery, with 7 courses of its own in place of 3. Rules that refuse a pair are in `data/2026-27/double-majors.json`. An extra course (when the two majors overlap too much, catalogue p.12) comes only from the program's own department(s): a slot's declared department, the department of a course in a required slot, or a department every option of a choice slot is in (a cross-listed course such as ENG/COM 251 is in both) (Education Studies must take PSY 244 or PSY 247, so Psychology counts). One option among several departments does not count (Dec 7 2026 fix: Economics' statistics slot offers ECO 257, MAT 217 or PSY 217, so PSY 111 is no longer picked as its extra course). The independent checker has its own second-major rules and seven planted faults for them. `python3 tests/sweep.py --only-double` runs 277 pairs.
- **Nursing 1+2+1** (`data/2026-27/pathways.json`): Year 1 and Year 4 at Hanover are placed term by term inside the chooser (so Core choices follow the terms); Years 2-3 are one Ivy Tech block; courses that do not fit are listed, not hidden. The checker has its own pathway rules and eleven planted faults for them.

## Career Advisor print door

A separate card opens the finished career guide for browser Print / Save as PDF.
Give ChatGPT `/api/career-mcp`; the print page is `/career-print`. Rebuild with `npm run build:career`.
It shares no code or state with HCplanner’s server; the tool only validates and returns the guide without storing, logging or forwarding it. The print page receives it only after `#`.
A firewall rule for `/api/mcp` does not cover `/api/career-mcp`; its rate limit uses `career-mcp`.

In ChatGPT (set up December 15, 2026) the Career Advisor is two plugins. Students use "Econ Seniors Career Advisor" (renamed from "Seniors: Economics Career Advisor v-2.0 migr"; https://chatgpt.com/plugins/plugin_c9c1dc2908c48191bb51b38e6aeab320): the skill (also renamed "Econ Seniors Career Advisor"), 3 example prompts (a full student profile that skips the questions, a data-and-Excel student, "What do you do?") and the print app attached. "Career Advisor PRINT SERVER" (https://chatgpt.com/plugins/plugin_asdk_app_6b1eba3614348191aaedb26eaece81ba, formerly "Seniors: Economics Career Advisor") holds only the print app; keep it, because deleting it would likely delete the app. Edit the skill only in "Econ Seniors Career Advisor". The skill copy was checked file by file (5 files, same SHA-256) against release 1.0.4 before that plugin's skill was removed.

The economics guide ("what economics adds to your major") works the same way: give ChatGPT `/api/econ-mcp`; the print page is `/econ-print`; its rate limit uses `econ-mcp`. `npm run build:career` rebuilds it too. See `docs/econ-guide.md`.
