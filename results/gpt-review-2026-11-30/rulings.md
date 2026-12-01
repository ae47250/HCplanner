# Judges' rulings on GPT's 47 findings (Nov 30, 2026)

Process: GPT (critic) reviewed the data in packet.md against the catalogue (gpt-review.md). The builder (defence)
answered each finding with evidence (planner-response.md). Five independent judges (fresh Claude agents, maximum
thinking effort, one per area) read both sides, checked the catalogue (split by PDF page), the code and real plans
themselves, and ruled. They changed no files. Their reports are summarised below, keeping each ruling, its reasons
and its remedy; evidence files are in /tmp/judge-scratch-* (not kept in the repo).

Tally: critic upheld 24, defence upheld 14, split 11, of 49 points (47 findings plus GPT's two extra remarks on the Elementary unit total
and MAT 339). Problems found by the judges that neither side raised are listed at the end of each section.

## 1. Social Justice Leadership certificate (F1-F6)
| Finding | Ruling | Remedy | Seriousness |
|---|---|---|---|
| F1 one-per-department limit blocks two SJ courses | Critic upheld | Reword the labels: SJ-prefix courses are exempt (with SJ 412 the only one, the limit cannot bite); code exemption only if a second SJ elective appears | None |
| F2 SJ 412 in both lists | Split | Keep data; ask the program whether SJ 412 replaces SJ 402/403 or is an elective | None |
| F3 SJ 402/403 shown as ordinary courses | Split | Keep counted; show a visible warning on the card and in the ChatGPT headline when a plan has a course with no catalogue entry; fix out-of-date Registrar question 24 | Moderate now, low once visible |
| F4 HIS 361, SOC 229 | Defence upheld | No change (never chosen in 219 plans); optional "no course description" wording | None |
| F5 non-course requirements | Split | One visible certificate line on the card and in the headline (acceptance, co-curricular workshops, paid internship not in the plan) | Low |
| F6 sharing courses with other programs | Defence upheld as raised | Cite catalogue p.12 (7 unshared major courses, 3 minor) in note 4 and question 28; "certificate courses", not "electives"; OPEN RULE note should name the program each course counts toward | Low |
Key reasons: the elective lists match the printed lists apart from four deliberate, labelled changes. SJ 402/403 are
flagged only in the collapsed fine print; the card shows them as plain certificate chips. Neither side cited p.12,
which requires unshared courses for each program; whether the certificate is "another program" is open (4 of 73
plans would lose an unshared major course under the strict reading).
Missed by both: SOC/THS 235-236 pair counts as Sociology only, against the planner's own cross-listing rule A6 (ask
the program); SJ 161 (the introduction) sometimes placed after other SJ courses (2 of 58 plans) - add a soft order
preference; oracle header cites pp.163-166 for a planner judgement.

## 2. Elementary Education (F7-F15, unit total)
| Finding | Ruling | Remedy | Seriousness |
|---|---|---|---|
| F7 admission | Split | Admission flag for EDU 308 and EDU 310 (their entries have no "Prerequisite:" sentence); add to the gateway note: declare the major only after admission (p.91); a 300-level EDU course in Year 2 Fall needs admission before that term | Low |
| F8 EDU 403 in no-licence versions | Defence upheld | None ("ASK EDUCATION" note already prints); optional "whether and when" | Low |
| F9 HIS 227 | Split | Add HIS 227 back to the history list (the planner keeps a course with no description unused unless needed) | Low |
| F10 "(a minor is required)" labels | Critic upheld | Mention the second-major exception; ask Education about p.91 vs p.93 | Low |
| F11 minor requirement | Split | When a minor is chosen, print "the catalogue requires an approved content-area minor; confirm it with Education"; fix needs_minor so it checks the chosen version; ask which minors are approved | Moderate |
| F12 decision points | Critic upheld | One Education note with Decision Points 1-3, GPA 2.67 / 3.0, interviews, Praxis Core / content / pedagogy exams, background check | Moderate |
| F13 EDU 461 senior status | Defence upheld | None (enforced as Year 4, checked by the oracle) | None |
| F14 no licence + Teaching Diverse Learners | Critic upheld (agreed) | Note on that version and an Education question | Moderate |
| F15 cut-off labels | Defence upheld | Optional | None |
| Unit total "15 + 1 = 16.5" | Critic upheld (arithmetic) | Engine already sums real units; re-run the totals check and the requirements map | Low |
Missed by both (High): the no-licence version's internal name "K-6 licensure without a second major or Teaching
Diverse Learners" reaches the card summary, the plan's MAJOR line, ChatGPT's headline and the requirements lookup;
a request for "K-6 licensure without a second major" returns a list with no student teaching. Rename the version.
Also: needs_minor fires on the Teaching Diverse Learners versions; the defence's "every 300-level course is flagged
for admission" is false (EDU 308, 310).

## 3. Secondary Education (F16-F26, MAT 339)
| Finding | Ruling | Remedy | Seriousness |
|---|---|---|---|
| F16 PSY 247 allowed in licensure plans | Critic upheld | PSY 244 only in all four licensure versions; correct Registrar item 17 | High |
| F17 any methods course | Critic upheld | Print the subject-to-course list (332 Art, 333 Language Arts, 334 World Languages, 335 Mathematics, 336 PE & Health, 337 Science, 338 Social Studies); ask Education about Theatre (no methods course); P-12 plans showed EDU 333 in 546 of 552 runs | Moderate |
| F18 EDU 334 description is a misprint | Critic upheld (agreed) | Education question, printed; no data change yet | Low |
| F19 second major | Split | Reword the unmodelled line: required for the major (p.93) and certification (p.92); drop "or minor" | Low |
| F20 route vs subject | Split | Version labels naming the subjects (p.93); fix the 140-character cut of that note; ask about the p.93 vs p.194 lists and Latin | Moderate |
| F21 no no-licence version | Critic upheld | Print that HCplanner plans only licensure versions; ask Education; no new version yet (EDU 403 problem) | Low |
| F22 literacy endorsement | Critic upheld | Make the note print; printed Education question | High |
| F23 dual-licence list omits major courses | Defence upheld | Optional clause; question 25 should cite p.93 | Low |
| F24 page references | Critic upheld (agreed) | Three references p.91 -> p.92 | Low |
| F25 checkpoints | Split | Extend the gateway note with Decision Points, Praxis, interviews, 2.67 GPA, admission before declaring, background check | Moderate |
| F26 EDU 403 with student teaching | Defence upheld | None (enforced and checked) | None |
| MAT 339 | Critic upheld | Printed note in the Mathematics plan and in the Secondary second-major note | Moderate |
Missed by both (High): engine/optimize.py line 41 prints hand-added notes only for entries that also have "covers";
Secondary Education's notes (the PSY 244 rule, the literacy endorsement) never printed, although the defence called
them "flagged". Also: Registrar item 17 said "licensure plans take PSY 244", which was false; PSY 247 appeared in 12
of 1,104 reachable runs (Gender Studies minor), passing the oracle with no warning; Mild Interventions plans put EDU
252/255 after student teaching (ask Education); every open question that affects a student must print in the plan,
since the Registrar list is on hold.

## 4. Environmental Science (F27-F39)
| Finding | Ruling | Remedy | Seriousness |
|---|---|---|---|
| F27 "or equivalent" | Defence upheld | No change | Low |
| F28 BIO 308/309/380 limit | Defence upheld (its code reason corrected) | Optional note | Low |
| F29 separate field-course line | Critic upheld | Field course as a condition on courses already in the plan (engine + oracle + data) | Moderate |
| F30 any lab biology course | Critic upheld | Optional: add lab BIO courses | Low |
| F31 C- grade for ENV 496 | Critic upheld | Add to the label | Low |
| F32 CHE 351 | Critic upheld | Put CHE 351 back | None-low |
| F33 exactly 300-level | Critic upheld | Optional exact-level rule | None |
| F34 physics prerequisite chain | Defence upheld | Add a calculus-physics note to the requirement lines | None (plans), low (lookup) |
| F35 double-major rules | Defence upheld | No change | None |
| F36 culminating timing | Defence upheld | No change | None |
| F37 notes ignore the totals | Critic upheld | Rewrite the notes citing the totals | Moderate |
| F38 GEO 160 | Critic upheld (wording) | Reword the 16X notes | Low |
| F39 ENV 409 after 408 | Defence upheld | No change | None |
Key reasons for F29: the p.109 totals (7.25, 4, 4 Geology courses) equal the listed courses with no room for a
separate field course; the Geology BA total (8.25, p.115) is read the same way in the planner's own data. Plans had
8 / 5 / 5 geology courses; with the fix 7 / 4 / 4, one more free course in each track, schedules found, oracle clean.
Missed by both: ENV 496 is 0.25 unit by the same arithmetic ("7.25" = 7 courses + 0.25), not the assumed 1 unit;
together with F29 the Environmental Geology plan showed 9.75 free courses where the catalogue supports 11.5. The
converter drops title-only catalogue entries (GEO 160, GEO 471, ...), so the Geology BA plan says "NO CATALOGUE
ENTRY: GEO 471" though p.118 lists it.

## 5. Repeated courses and timing (F40-F47)
| Finding | Ruling | Remedy | Seriousness |
|---|---|---|---|
| F40 Theatre minor reuse | Defence upheld | None (stress test passed) | None |
| F41 THR 051 conditions | Split | Add "taking part in an official Theatre Department production" to THR 051's prerequisite entry | Low |
| F42 Latin fixed combination | Critic upheld | LAT 321 x2 + LAT 324 x2 (same 4 units, no every-third-year course); rebuild | Moderate |
| F43 Latin note wording | Critic upheld | Reword note and README (LAT 307, 360, 370 also listed) | Low |
| F44 arbitrary LAT 321 repeat | Critic upheld | Covered by F42; Registrar question | Low |
| F45 forced LAT 320 | Critic upheld | Covered by F42; LAT 320 named as a substitute | Moderate |
| F46 program membership | Split | Exclude MAT 461 from the Mathematics minor's "three others" line | Low |
| F47 ENV page references | Critic upheld | "p.109 (major line) and p.110 (course description)" | Low |
Key reasons for Latin: nine combinations meet "Four 300-level LAT courses"; all cost 4 units and need LAT 218; only
availability differs. LAT 321 x2 + LAT 324 x2 is the only one with no every-third-year course and no course needed
more than twice. A free "any four, repeats allowed" line is not buildable in today's engine.
Missed by both: no Latin question on the Registrar list (do repeats count? may LAT 360/370 count?); the ENV minor note
"the term plan does not enforce these" is out of date; the builder's page formula put the first line of each page on
the page before (it misplaced ENV 201's description).
