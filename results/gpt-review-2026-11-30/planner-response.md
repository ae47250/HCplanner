# The planner's response to GPT's 47 findings (written by Claude, the builder of the data)

This is one side of the argument. Every claim below names its evidence: a file and line in the repo
(/home/claude/hcplanner), or a command whose output is quoted. "Agree", "Partly" or "Disagree" is the builder's
position, not a verdict.

Facts about the planner that several answers rely on (verify them yourself):
- P1. The optimizer adds every prerequisite of a chosen course to the plan (engine/optimize.py lines 155-160,
  "--- prerequisites (A7) ---"; the oracle re-checks it, tests/oracle/check_plan.py "prerequisite: ... none is in
  the plan").
- P2. One course fills at most one line of a program (engine/optimize.py line 235, "one course fills at most one
  line of this program"; oracle message "fills two requirement lines").
- P3. Prerequisite pieces the planner cannot check (admission, GPA, permission) are printed in every plan as
  "PREREQUISITE NOT CHECKED: <course> - <condition>. Student must confirm they qualify." (engine/optimize.py
  lines 505-506). Example, Elementary K-6 + Mild Interventions plan (command below): notes 3-13 list admission to
  the EPP for EDU 206, 207, 302, 304, 305, 341; 3.0 Major GPA and permission for EDU 403 and EDU 458; senior
  major status for EDU 461.
  Command: python3 engine/optimize.py data/2026-27/majors-auto/education-elementary-ba.json
  "--track=K-6 licensure + Mild Interventions licence (Teaching Diverse Learners)" --math=basic --entry-year=2026
- P4. Courses with no 2026-27 course description are left out of a choice when enough listed alternatives exist
  (engine/optimize.py, build_slots: "a course with no 2026-27 catalogue entry ... is used only when the line cannot
  be met without it"); if used, the plan says "NO CATALOGUE ENTRY" (line ~500).
- P5. HCplanner plans one major, up to two minors and an optional certificate. It does not plan a second major
  (README; api/_common.py). When a major needs one, the plan says so: Secondary Education prints "WARNING: the
  catalogue requires a second major ... the free-course figure below is an UPPER LIMIT" and the note "SECOND
  MAJOR REQUIRED" (engine/optimize.py); the API sets requires_second_major and the card shows a warning.
- P6. A major line the planner does not model is listed as "MAJOR REQUIREMENT NOT MODELLED" and makes the
  free-course figure an "UPPER LIMIT" ("AT MOST" on the card) (engine/optimize.py; web/planner-widget.js).
- P7. HCplanner makes a suggested plan; it does not certify completion (card text: "take this to your advisor
  before you register"; the ChatGPT instructions say "Say the plan is a suggestion to confirm with an advisor and
  the Registrar").
- P8. Grades are not modelled anywhere in HCplanner.

## Social Justice Leadership certificate (File 1)
F1 Partly agree. The catalogue does allow two SJ-prefix electives. But the only SJ course outside the required four
  is SJ 412 (catalogue course entries p.167: SJ 161, SJ 257, SJ 412), and one course fills one line (P2), so two SJ
  electives in one list are impossible with today's courses; the limit changes no plan. Making SJ an exception is a
  harmless fidelity fix.
F2 Agree it is an interpretation; the label already says "planner reading ... SJ 412 as the SJ-prefix option" and
  note 5 says so. Keep, flagged.
F3 Partly. The plan shows SJ 402/403 as printed and flags them twice: the certificate note "SJ 402 AND SJ 403" and the
  automatic "NO CATALOGUE ENTRY" note (verified: python3 engine/optimize.py data/2026-27/majors-auto/sociology-ba.json
  --certificate=data/2026-27/certificates/social-justice-leadership-certificate.json shows both). Treating them as
  "unresolved" rather than schedulable would remove 2 units from the count and understate the load. Builder prefers
  to keep them counted and flagged.
F4 Disagree in part: P4 already keeps them out unless nothing else fits (with 50+ alternatives, never), and the
  certificate note names them.
F5 Partly: the notes list acceptance, co-curricular work and the internship (certificate notes 1-2, printed as
  "CERTIFICATE ..." advisor notes). HCplanner has no "validation status" (P7). Could add one line on the card.
F6 Agree it is an assumption; note 4 labels it "planner judgement" and docs/registrar-questions.md question 28 asks it.

## Elementary Education (Files 2-3)
F7 Partly: the plan prints "EDU GATEWAY: EDU 221 is placed in Year 1 because ... the application deadline at October 1
  of sophomore year; 300- and 400-level EDU courses need formal admission first" (engine/termsched.py, GATEWAY note)
  and P3 flags admission for EDU 206/207 and every 300-level course. Admission before declaring the major is not stated.
F8 Already handled: plans in a version with EDU 403 but no student teaching print "ASK EDUCATION: the catalogue says
  EDU 403 is done with student teaching ... but this plan has no student teaching ... Ask the Education Department when
  to take it." (engine/termsched.py line ~359). Registrar list question 18 is related.
F9 Agree: HIS 227 has no 2026-27 description (left out, documented in the approximation note); petitions are not
  planned. No change proposed.
F10 Partly: HCplanner cannot plan a second major (P5), so offering that route in the label would mislead. The label
  could say "(a minor is required, or a second major, which HCplanner does not plan)".
F11 Already handled: P6. The K-6 plan prints "WARNING: 1 requirement line(s) of this major are NOT modelled ... UPPER
  LIMIT" and "MAJOR REQUIREMENT NOT MODELLED: Minor ..."; the API sets needs_minor and the card says "This major also
  needs a minor of 5-6 courses". Nothing marks a plan "complete" (P7).
F12 Partly: GPA and permission conditions are flagged per course (P3). Praxis exams, interviews and the three decision
  points are not mentioned in any note. Adding one Education note is cheap.
F13 Already handled: "senior major status" is enforced as Year 4 by the scheduler (engine/termsched.py line 75,
  standing_year special case) and checked by the oracle (tests/oracle/check_plan.py line ~414). The example plan puts
  EDU 461 in Year 4 Fall.
F14 Agree it needs confirmation. Catalogue p.92: "Students may complete the mild interventions courses in place of a
  minor and choose not to become licensed in mild interventions"; p.93 requires a minor "except for students who
  complete a second major or the Teaching Diverse Learners Program". The no-licence Elementary major is a real version
  (card track). Builder's reading: allowed; flag it.
F15 Agree, cosmetic: the converter cuts labels at 48 characters (scripts/build-majors.py label_of). The card shows the
  course names, not these labels. Low priority.

## Secondary Education (Files 4-5)
F16 Agree. The licensure versions should require PSY 244 (catalogue p.92 "including PSY 111, PSY 244"). Today it is
  only an approximation note; the optimizer may pick PSY 247 (it picked PSY 244 for 5-12 in a test, by chance).
  Proposed: in the licensure versions, replace line 63 with PSY 244 (major-additions "replaces").
F17 Agree it is a limitation: HCplanner does not know the content major (P5), so it shows one EDU 33X as an example.
  Units are identical. Proposed: a note "choose the 33X methods course for your teaching subject".
F18 Catalogue error, not a data error. Add to docs/registrar-questions.md.
F19 Already handled: P5 (WARNING + SECOND MAJOR REQUIRED note + requires_second_major on the card).
F20 Out of scope by design (P5). No change.
F21 Partly agree. Catalogue p.93 lists the Secondary Education major, then "For those students wishing to obtain
  certification for 5-12 licensure ... EDU 312 and EDU 455 ... will also be required", so a no-licence major exists in
  the text. The source card (HC-PF) has only licensure versions. Adding a "No teaching licence" version is possible.
F22 Agree it is unresolved; flagged as an approximation and Registrar question 26.
F23 Agree it is unresolved; flagged in the line-66 note and Registrar question 25.
F24 Agree: the certification sentence is on p.92 (catalogue text line 4548 is on PDF page 92; command:
  python3 -c "t=open('data/2026-27/catalogue-2026-27.txt').read().split('\n'); print(sum(l.count('\f') for l in t[:4547])+1)").
  Fix the page references (also the TDL track's EDU 312 label "catalogue p.91").
F25 Same as F7/F12.
F26 Already handled: data/2026-27/order-rules.json same_term lists EDU 403 with EDU 455, 456, 458, 459; enforced by
  engine/termsched.py (with_st) and checked by the oracle ("same term: EDU 403 is not in the same term as student
  teaching"). The secondary dual-licence plan puts EDU 403 and EDU 458 in Year 4 Fall together.
MAT 339 Out of scope (content major not planned, P5).

## Environmental Science (Files 6-7)
F27 Agree it is an approximation; the file says so ("the text also allows something outside the listed courses").
  "Or equivalent" cannot be planned. No change.
F28 Not applicable: BIO 308, 309, 380 are in no Environmental Science list, and research/directed-study courses are
  never auto-chosen (engine/optimize.py GENERIC_TITLE). The planner cannot plan them, so it cannot break the limit.
F29 Builder now agrees (verified). Running the three tracks (python3 engine/optimize.py
  data/2026-27/majors-auto/environmental-science-ba.json --track=<T> --math=basic --no-major-knowledge-overlap
  --no-schedule) gives: Geochemistry GEO 167, 225, 321, 335, 337 = 5 geology courses (catalogue total "4 Geology
  courses"); Geophysics GEO 167, 324, 328, 335, 337 = 5 (catalogue "4 Geology courses"); Environmental Geology
  GEO 167, 235, 225, 321, 324, 328, 335, 337 = 8 (catalogue "7.25 Geology courses" = 7 courses + ENV 496 0.25). The
  separate field-course line (P2) forces one extra course in every geology-based track. Proposed: make the field
  course a condition on the courses already chosen (at least one of GEO 168, 240, 337 among them), so it can overlap.
  Note: in Geochemistry the field options GEO 168 (a 16X course) and GEO 337 (in the "two additional" list) can
  overlap, but GEO 240 is in neither list, so choosing GEO 240 would still add a course.
F30 Agree it is stricter than the catalogue; documented. Widening to any lab BIO course changes no units. Low priority.
F31 Agree the grade is not modelled (P8). Could add the grade to the label. Low.
F32 Partly: CHE 351 has no 2026-27 description. Adding it back is harmless (P4 keeps it unused unless needed) and more
  faithful. Accept.
F33 Agree, no effect on today's lists; accept for fidelity.
F34 Already handled: P1. The Geophysics plan contains PHY 162, PHY 186, PHY 320, PHY 331, MAT 121, MAT 122 (command
  above), and the catalogue's "not open to students with prior credit" pairs are enforced (data/2026-27/exclusions.json,
  engine/optimize.py "EXCL pairs").
F35 Not applicable: one major and one track per plan (P5).
F36 Already constrained: ENV 401 is senior Winter (offering-overrides.json), ENV 457/471 have no stated term so they go
  in Fall or Winter, never the final May; nothing can fall after the final Winter. ENV 409 follows ENV 408.
F37 Agree (see F29); the card note should cite the totals.
F38 Partly: GEO 160 is "Special Topics"; special-topics courses are never auto-chosen by policy (GENERIC_TITLE). The
  note's wording ("the 16X courses with a 2026-27 entry") is inaccurate; reword to "the regular 16X courses".
F39 Agree it is judgement; labelled "planner judgement". Keep.

## Repeated courses (File 8)
F40 Already handled: P2 (THR 114 used for the history line cannot also fill "one other Theatre course").
F41 Partly: THR 051's "permission of instructor" prints as "PREREQUISITE NOT CHECKED" (P3). The production-participation
  condition is not mentioned; add it to the repeated-course note.
F42/F44/F45 Partly agree. Catalogue p.136: "Four 300-level LAT courses". Regular 300-level courses: LAT 320 ("Offered
  every third year", p.137), LAT 321 and LAT 324 (both "can be repeated for credit"). The current data forces LAT 320
  (rare; the plan prints "RARELY OFFERED: LAT 320") plus LAT 321 twice. Builder's view: the units are the same in every
  combination, but forcing the rare course is the worst choice for scheduling. Better: LAT 321 and LAT 324 required,
  plus two more from LAT 320 / a second LAT 321 / a second LAT 324 (the planner can repeat a course; engine/termsched.py
  "repeat"). Simplest change that avoids the rare course: LAT 321 x2 and LAT 324 x2, LAT 320 as an alternative.
F43 Agree the wording is inaccurate: LAT 307 and 370 (Directed Study) and LAT 360 (Special Topics) also have entries;
  they are excluded by policy (GENERIC_TITLE). Reword.

## Timing rules (File 9)
F46 Partly: PHY 301 and PHI 351 are planned only where a program names them (Physics major; Philosophy major), and PHY
  301 (0.25 unit) cannot fill the Physics minor's "five PHY" line (whole-unit filter, engine/optimize.py build_slots
  "units(c) >= 1"). MAT 461 ("Open to junior and senior math majors") could in principle be picked for the Mathematics
  minor's "three MAT courses" line (data/2026-27/minors/mathematics-minor.json slot "three" excludes only MAT 210, 212,
  217, 337). Proposed: exclude MAT 461 there.
F47 Partly: the ENV 201 description starts on p.109 (catalogue text line 5469 is on PDF page 109) and ends on p.110; the
  ENV 401 description is on p.110 (line 5486). Fix ENV 401 to p.110 and ENV 201 to pp.109-110.
