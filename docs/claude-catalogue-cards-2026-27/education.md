# Derived Requirements — Education
Source file: `/home/claude/review/sections/education.txt` (SECTION header: "Education (catalogue pages 90-98)")

**Scope note.** Page 90 of this file carries the tail of the **Economics** course list (ECO 223 - ECO 471), adjudicated in `economics.md`. Page 98 runs on into the **Engineering** narrative, adjudicated in `engineering.md`. The Education requirement text runs from **page 91 to page 94**, and the EDU course descriptions from **page 94 to page 98**.

**Programs found in this section: 9.** The Education section is the only assigned section that defines more than three programs, and it is the only one that mixes degree-bearing majors with non-degree licensure pathways in the same prose. The nine, with the basis on which each is counted a separately-declarable credential:

| # | Program | Type | Basis for counting it |
|---|---|---|---|
| 1 | Elementary Education | major-BA | Own requirement sentence and total (pp. 92-93); on the p. 9 majors list |
| 2 | Elementary Education — K-6 Licensure Certification | certificate | Separate named additional requirements (pp. 91, 93); confers a state licence, not a degree |
| 3 | Secondary Education | major-BA | Own requirement sentence and total (p. 93); on the p. 9 majors list, twice |
| 4 | Secondary Education — 5-12 Licensure Certification | certificate | Separate named additional requirements (pp. 92, 93) |
| 5 | All Grade (P-12) Education Certification | certificate | Separately named and described option (pp. 91, 92, 93) |
| 6 | Teaching Diverse Learners / Mild Interventions | certificate | Separately named program with its own course list (pp. 91, 92); explicitly "not a stand-alone program" |
| 7 | Dual License option in Mild Intervention (P-12) — Secondary Education Certification | track | Own requirement sentence distinct from 3, 4 and 6 (pp. 93-94) |
| 8 | Education Studies | major-BA | Own requirement sentence and total (p. 94) |
| 9 | Education Studies | minor | Own requirement sentence and total (p. 94) |

**Programs that this section describes but does not define requirements for, and which are therefore NOT given entries:** the "approved content area major" that Secondary Education must be paired with (the requirements live in each content department's own section), and the "additional approved liberal arts area" minor that Elementary Education requires.

---

## Program 1

### name
Elementary Education

### type
major-BA

### pages
91 (narrative and admission rules); 92-93 (requirement sentence); 94-98 (EDU course descriptions)

### verbatim
- "Elementary Education Major: Admission to the Educator Preparation Program required. Education courses: 203; 221; 231; 240; 241; 302; 304; 305; 308; 341; 403; 461; PSY 111; PSY 244 or PSY 247; HF 101; HF 105; EDU 172; BIO 165 or BIO 161." (pp. 92-93)
- "Cognate courses: One course from the following: HIS 225, HIS 226, HIS 227, HIS 229, HIS 230, HIS 231, HIS 234, HIS 330, HIS 333, HIS 334, HIS 335, HIS 336, or HIS 337, or other U.S. history courses by petition. Total of 15 units in major plus 1 cognate courses = 16.5 units for the major." (p. 93)
- "Minor in an additional approved liberal arts area is also required (5-6 courses depending on area selected) except for students who complete a second major or the Teaching Diverse Learners Program." (p. 93)
- "The elementary education major focuses on the learner in grades K-6 and requires admission to the Educator Preparation Program before the major can be declared." (p. 91)
- "Students must take EDU 221 (Education & the American Culture) as the gateway course to the program and may take any 100 and 200 level courses with the exception of EDU 206 and EDU 207." (p. 92)
- "Formal admission to the program is required for enrolling in 300 and 400 level courses." (p. 91)

### requirements

1. `all of: EDU 203` — unit_value 0.5 — status **exact**
2. `all of: EDU 221` — unit_value 1 — status **exact** (gateway course)
3. `all of: EDU 231, EDU 240, EDU 241` — unit_value 3 — status **exact**
4. `all of: EDU 302, EDU 304, EDU 305` — unit_value 3 — status **exact**
5. `all of: EDU 308` — unit_value 0.5 — status **exact**
6. `all of: EDU 341` — unit_value 1 — status **exact**
7. `all of: EDU 403` — unit_value 0.5 — status **exact**
8. `all of: EDU 461` — unit_value 1 — status **exact** (senior culminating experience)
9. `all of: EDU 172` — unit_value 1 — status **exact**
10. `all of: PSY 111` — unit_value 1 — status **exact**
11. `1 of: PSY 244, PSY 247` — unit_value 1 — status **exact**
12. `all of: HF 101, HF 105` — unit_value 1.0 (HF 101 ".5 credit", HF 105 "0.50 unit", p. 124) — status **exact** [D10]
13. `1 of: BIO 165, BIO 161` — unit_value 1 — status **exact**
14. `1 of: HIS 225, HIS 226, HIS 229, HIS 230, HIS 231, HIS 234, HIS 330, HIS 333, HIS 334, HIS 335, HIS 336, HIS 337, or other U.S. history course by petition` (the list also prints HIS 227, which has no entry or listing in the History section; until the History department confirms it is offered, a planner should not choose it, but it is not excluded by the catalogue) [G11] [V-G11] — unit_value 1 — status **external** (the petition branch is open-ended) — cognate, counted outside the stated 15
15. `external: admission to the Educator Preparation Program before the major may be declared` — unit_value 0 — status **external**
16. `all of: a declared minor in an approved liberal arts area, 5-6 courses` — unit_value 5-6 — status **ambiguous/external** (see A3)

### alternatives

**Line 11 — 2 alternatives:** PSY 244; PSY 247. (Titles not given in this section.)

**Line 13 — 2 alternatives:** BIO 165 Concepts of Biology; BIO 161 Ecology and Evolution. Note the catalogue writes the pair as "BIO 165 or BIO 161", the less common ordering.

**Line 14 (cognate) — 12 takeable named alternatives plus one open branch, fully expanded:** [G11]
- HIS 225, HIS 226, HIS 229, HIS 230, HIS 231, HIS 234 (200 level). HIS 227 is printed in the list but has no course entry in the History section (which runs 223, 224, 225, 226, 229, 230, 231, 232, 234), so a planner must not offer it. [G11]
- HIS 330, HIS 333, HIS 334, HIS 335, HIS 336, HIS 337 (300 level)
- **Type `open`: "or other U.S. history courses by petition" (p. 93).** Recorded explicitly as an open-ended alternative. Note the list skips HIS 228, HIS 232 and HIS 233 — a planner must not fill the gaps by inference.

**Line 16 — the catalogue names no list.** `unnamed`: "an additional approved liberal arts area" (p. 93) with no enumeration of which areas are approved and no cross-reference to the minor list on pp. 11-12. Three escape routes are named: complete the minor; complete a second major; or complete the Teaching Diverse Learners Program.

### ambiguities

**A1 — The stated total cannot be reached from the listed courses. 15 + 1 ≠ 16.5.**
- The text: "**Total of 15 units in major plus 1 cognate courses = 16.5 units for the major.**" (p. 93)
- Arithmetic from the listed courses, using the unit values the catalogue states: EDU 203 (0.50, p. 94) + EDU 221 (1) + EDU 231 (1) + EDU 240 (1) + EDU 241 (1) + EDU 302 (1) + EDU 304 (1) + EDU 305 (1) + EDU 308 (0.50, p. 96) + EDU 341 (1) + EDU 403 (0.50, p. 98) + EDU 461 (1) + PSY 111 (1) + PSY 244/247 (1) + EDU 172 (1) + BIO 165/161 (1) = **14.5 units**, plus HF 101 and HF 105.
- Reading 1: HF 101 and HF 105 are 0.25 each, giving a major of exactly **15.0** — matching "15 units in major" — and a grand total of **16.0**, not 16.5. The "= 16.5" is then wrong by 0.5. Supporting evidence: the Health and Wellness Core list states "HF 105 Essential Movement for Elementary Children (**Counts as 0.25 credit** toward the AF CCR)" (p. 53).
- Reading 2: HF 101 and HF 105 are 0.50 each, giving a major of **15.5** and a grand total of exactly **16.5** — matching the "= 16.5" and making "15 units in major" wrong by 0.5.
- Reading 3: one of the EDU courses listed without a unit value is in fact 1.5 units, or an item is missing from the list. No evidence for this.
- **Judged: Reading 2 is correct.** HF 101 is ".5 credit" and HF 105 is "0.50 unit" (p. 124), so the lines sum to 10.5 (EDU) + 1 + 1 + 1 + 1 + 0.5 + 0.5 = 15.5, and + 1 cognate = 16.5 exactly, matching the stated total. [D10]
- **Settled by the catalogue (checked Dec 21, 2026):** HF 101 and HF 105 are 0.5 unit each. Summing the listed courses (computed, with courses that show no unit counted as 1) gives 15.5 units + 1 cognate = 16.5, which matches "= 16.5". The "15 units" figure is 0.5 off. The course list a plan needs is the same either way. Evidence: "Total of 15 units in major plus 1 cognate courses = 16.5 units for the major." (p.93); HF 101 "... .5 credit." (p.124); HF 105 "... 0.50 unit." (p.124); EDU 203, 308, 403 each "0.50 unit" (pp.94,96,98) [Q020]

**A2 — Is EDU 461 the senior culminating experience for this major?**
- EDU 461's description: "A comprehensive analysis of advanced reading methods and diagnostic strategies for assessing reading at the elementary level. **Senior culminating experience.** Prerequisite: senior major status." (p. 98)
- Reading 1: yes, and it is well matched — the course is explicitly elementary-focused.
- Reading 2: the label is generic and EDU 499 Major Comprehensive Evaluation (p. 98) is also needed.
- **Judged correct: Reading 1.** The decisive words are "**Senior culminating experience**" in the course's own description. EDU 499 is not in the Elementary Education major list.
- **Settled by the catalogue (checked Dec 21, 2026):** EDU 461 is the senior culminating experience. EDU 499 is not in the Elementary major list. Evidence: EDU 461 "Senior culminating experience. Prerequisite: senior major status." (p.98) [Q021]

**A3 — Is the additional minor part of the major, and does it count toward 35 units?**
- The text: "Minor in an additional approved liberal arts area is also **required** (5-6 courses depending on area selected) except for students who complete a second major or the Teaching Diverse Learners Program." (p. 93)
- Reading 1: the minor is a requirement of the major but is counted outside the 16.5, adding 5-6 units to the student's load.
- Reading 2: it is a requirement for **certification**, not for the major, and a student who takes the major without seeking a licence need not do it. The paragraph sits immediately after the major's total and before the certification paragraph, so its placement is genuinely ambiguous.
- Reading 3: the escape clauses show it is a flexible content-depth requirement that any of three routes satisfies.
- **Judged correct: Reading 1.** The decisive word is "**required**", and the sentence names the major, not certification, as its subject by position. The narrative on p. 91 agrees: "Elementary education candidates must complete either an approved content area minor or complete the mild interventions coursework through the Teaching Diverse Learners Program."
- **Department question (checked Dec 21, 2026):** Which minors count as an "approved liberal arts area" for the Elementary Education major? (The minor is required unless the student has a second major or completes Teaching Diverse Learners.) Evidence: "Minor in an additional approved liberal arts area is also required (5-6 courses depending on area selected)" (p.93); "requires either a minor in a content area or completion of the Mild Interventions program" (p.91) [Q022]

**A4 — "may take any 100 and 200 level courses with the exception of EDU 206 and EDU 207" versus "Formal admission ... required for enrolling in 300 and 400 level courses".**
- Reading 1: before admission a student may take EDU 100- and 200-level courses freely except 206 and 207; after admission, everything. The two sentences are a single consistent rule.
- Reading 2: the exception for 206/207 is redundant, since both courses' own descriptions require "203 and admission to the EPP" (pp. 94-95) anyway.
- **Judged correct: Reading 1**, with Reading 2's observation noted as corroboration. The decisive words are "**with the exception of**".
- **Settled by the catalogue (checked Dec 21, 2026):** Before admission a student may take 100- and 200-level EDU courses except 206 and 207. Courses at the 300 and 400 level, and 206 and 207, need EDU 221 and admission. Evidence: "may take any 100 and 200 level courses with the exception of EDU 206 and EDU 207." (p.92); "All other Educator Preparation Program courses ... require EDU 221 and admittance" (p.92); "Formal admission to the program is required for enrolling in 300 and 400 level courses." (p.91) [Q023]

### expected_planner_output

**exact set of course units required, counted**

| # | Requirement | Units |
|---|---|---|
| 1 | EDU 203 | 0.5 |
| 2 | EDU 221 | 1 |
| 3 | EDU 231, 240, 241 | 3 |
| 4 | EDU 302, 304, 305 | 3 |
| 5 | EDU 308 | 0.5 |
| 6 | EDU 341 | 1 |
| 7 | EDU 403 | 0.5 |
| 8 | EDU 461 | 1 |
| 9 | EDU 172 | 1 |
| 10 | PSY 111 | 1 |
| 11 | PSY 244 or PSY 247 | 1 |
| 12 | HF 101 + HF 105 | 1.0 (0.5 each, p. 124) [D10] |
| 13 | BIO 165 or BIO 161 | 1 |
| — | **major subtotal** | **15.0 or 15.5** |
| 14 | cognate: one U.S. history course | 1 |
| — | **total** | **16.5** [D10] |
| 16 | required additional minor (outside the total) | 5-6 |

**catalogue_total**
"Total of 15 units in major plus 1 cognate courses = 16.5 units for the major." (p. 93)

**derived_total**
**15.5 + 1 = 16.5**: HF 101 and HF 105 are 0.50 each (p. 124). [D10]

**total_matches**
**Yes on the grand total.** The listed courses sum to 15.5 + 1 cognate = 16.5, matching "= 16.5 units" (p. 93); only the printed subtotal "15 units in major" is 0.5 low. [D10]

**cognates**
- One U.S. history course from the 13 named HIS courses, or another by petition — 1 unit, stated to be outside the 15.
- Required from outside the EDU prefix but counted **inside** the 15: PSY 111, PSY 244 or PSY 247, HF 101, HF 105, BIO 165 or BIO 161 — that is **5 of the 18 listed items**. A planner treating all non-EDU courses as cognates will overcount the major.
- Unlisted but required for certification: MAT 212 and MAT 213/EDU 213 (see Program 2).

**core_overlap** (only where the catalogue states it)
- EDU 221 — "Partially satisfies HS Knowledge in the Hanover Core. Satisfies W2 Skills in the Hanover Core. Partially satisfies the HS CCR. Satisfies the W2 ACE." (p. 95); listed under HS (p. 34) and W2 (p. 46)
- EDU 172 — "Partially satisfies the LA Knowledge in the Hanover Core. Partially satisfies the LA CCR.." (p. 94); listed under LA (p. 30)
- EDU 304 — "Satisfies S Skills in the Hanover Core. Satisfies the S ACE." (p. 96); listed under S (p. 44)
- EDU 305 — "Satisfies S Skills in the Hanover Core. Satisfies the S ACE." (p. 96); listed under S (p. 44)
- PSY 111 — listed under HS (p. 36)
- BIO 165 — listed under SL (p. 39); BIO 161 — listed under SL (p. 39) and QL (p. 51)
- HF 105 — listed under HW (p. 53)
- **Not in any Core list:** EDU 203, EDU 231, EDU 240, EDU 241, EDU 302, EDU 308, EDU 341, EDU 403, EDU 461, PSY 244, PSY 247, HF 101
- **Strong Core coverage.** This major is stated to fill, inside its own requirements: one HS unit (EDU 221), a second HS unit (PSY 111) — and HS requires "2 units in **different disciplines**" (p. 29), which EDU 221 and PSY 111 satisfy; one LA unit (EDU 172); W2; S; one SL unit; and HW. The cognate HIS course will normally add the second LA or HS discipline. That leaves LA (1 more unit), PP, RP, WL (2), SM (3, including a second SM discipline — **the major supplies no SM course at all unless MAT 212 is added for certification**), W1, CP and QL.
- **Note the SM gap:** BIO 161/165 are **SL** courses, which count within the SM/SL group, but SM requires 3 units across different disciplines. The major supplies one. MAT 212, required only for certification, is an SM course (p. 39) — so a non-certifying Elementary Education major has a larger Core bill than a certifying one.

**free_electives**
35 − 16.5 = **18.5 units** [D10], and this must be shown as an **upper bound that the required minor immediately consumes**: subtracting the 5-6 course minor leaves **12.5-13.5 units**, against roughly 8-10 units of uncovered Core. Realistically **3-5 genuinely free units**. Flag as an upper bound because (i) [D10] (ii) the minor's 5-6 courses may partly double-count with the major and the Core, and (iii) Core double-counting is undetermined.
**For a student also seeking K-6 certification, add 7 units (Program 2) and the free-elective figure goes negative or near zero — see Program 2.**

**blocking_conditions**
- **"requires admission to the Educator Preparation Program before the major can be declared" (p. 91)** — the major cannot be declared at all until admission. `external`.
- Decision Point 1 (p. 93): "Minimum GPA of 2.67, completion of EDU 221 with level one dispositional feedback, passing DPT 1 TEC interview, passing DPT 1 Clinical Educator interview, and passing scores on the ETS Praxis Core Academic Skills for Educators exams in Reading, Writing, and Mathematics resulting in formal admission". `external` — three interviews and three standardised tests.
- Application window: "Students may apply as early as the winter of their first year with the **deadline being October 1 of their sophomore year**." (p. 91) — a hard date, and it interacts with the college rule that "The first major must be declared no later than the Friday before Winter Term Break of the sophomore year" (p. 8).
- Decision Point 2 (p. 93): "Minimum GPA of **3.0 in the major**, completion of 300 level (methods) courses with level two (80% effectiveness scoring) Final evaluation, successful Decision Point Two Interview ... Passing of all needed Praxis content area licensure exams is required". `external`. **Note this 3.0 major GPA exceeds the college's 2.00 minimum (p. 8).**
- Decision Point 3 (p. 93): student teaching plus an interview plus "Passing scores on the appropriate ETS praxis pedagogy exam". `external`.
- "Formal admission to the program is required for enrolling in 300 and 400 level courses." (p. 91) — EDU 302, 304, 305, 308, 341, 403 and 461 are all gated.
- EDU 302 prereq "Admission to the Program" (p. 96); EDU 304 prereq "admission to the Program" (p. 96); EDU 305 prereq "admission to the program" (p. 96); EDU 308 "Admission to program required" (p. 96); EDU 341 "Prerequisite: Admission to the EPP required" (p. 97).
- EDU 403 prereq "**3.0 Major GPA** and permission of instructor"; "Course work is done in conjunction with student teaching (EDU 455, 456, 458, 459)" (p. 98) — **EDU 403 is a major requirement that must be taken alongside a student-teaching course, and student teaching is only a certification requirement.** A non-certifying Elementary Education major cannot satisfy EDU 403's co-requisite. See note 2.
- EDU 461 prereq "senior major status" (p. 98).
- "Most EDU courses have a clinical field experience component and that requires students to schedule visits to local schools outside of class time ... require a current background check." (p. 91) — `external`.
- One-time software purchase: "All pathways require the one-time purchase of the Experiential Learning Cloud (ELC) student data and assessment software, which is typically purchased during EDU 221" (p. 91) — a cost gate, with financial-aid and emergency-loan routes named.
- Field-experience fees: EDU 302, 304 (implied), 308, 341 and others carry "Fee charged".
- Degree-level: 2.00 major GPA, max two D-range major courses, 50% of major at Hanover (p. 8) — superseded upward by the 3.0 Decision Point 2 requirement.

### notes_for_reviewer

1. **The stated total 16.5 is right; the subtotal "15 units in major" is 0.5 low** (p. 93). With HF 101 and HF 105 at 0.5 each (p. 124) the listed courses sum to 15.5, + 1 cognate = 16.5. [D10]
2. **EDU 403 is required for the major but can only be taken "in conjunction with student teaching (EDU 455, 456, 458, 459)" (p. 98)**, and student teaching is listed only as a certification add-on (pp. 91, 93). A student who completes the Elementary Education major **without** certification therefore has a required course with an unsatisfiable co-requisite. A planner must either treat certification as compulsory in practice or flag EDU 403 as blocked.
3. **"MAT 213 Elementary Math Concepts" (p. 93) does not exist under that prefix.** The catalogue defines "**EDU 213** Elementary Math Concepts ... Prerequisite Mat 212. Does not count towards a major or minor in math." (p. 95). A planner searching for MAT 213 will find nothing.
4. **Three sentences on page 92 give three different accounts of what pre-admission students may take:** (a) "may take any 100 and 200 level courses with the exception of EDU 206 and EDU 207"; (b) "Formal admission to the program is required for enrolling in 300 and 400 level courses" (p. 91); (c) "All other Educator Preparation Program courses, activities and field experiences require EDU 221 and admittance into the Educator Preparation Program." Sentence (c) read literally contradicts (a). A planner needs a single rule.
5. **The HIS cognate list skips numbers** (no 228, 232, 233) and ends with an open petition branch (p. 93). Do not interpolate.
6. **HF 101 and HF 105 are both defined in the Health and Fitness section** (p. 124): HF 101 Lifetime Health and Fitness, ".5 credit"; HF 105 Essential Movement for Elementary Children, "0.50 unit" (counting 0.25 toward the AF CCR). [D10]
7. **The required additional minor is unenumerated** — "an additional approved liberal arts area" (p. 93) with no list. `unnamed`.
8. **EDU 240 Children's Literature is "Recommended for those in elementary education or English majors pursuing secondary education certification" (p. 95)** — it is a *requirement* of this major, not a recommendation; the course description's softer wording should not be allowed to downgrade it.
9. **EDU 440 Advanced Reading Interventions has prerequisite "EDU 340" (p. 98), and EDU 340 does not exist.** The catalogue defines EDU 341 Phonics and Phonological Awareness (p. 97) and EDU 338 (p. 97) but no 340. EDU 440 is not required by any program here, but it is unenterable as printed.
10. **Decision Point 2 imposes a 3.0 major GPA** (p. 93), well above the college's 2.00 (p. 8). Any plan that treats 2.00 as sufficient for an education major is wrong.

---

## Program 2

### name
Elementary Education — K-6 Licensure Certification

### type
certificate

### pages
91, 93

### verbatim
- "Students wishing to pursue this option must complete the requirements for the Elementary Education major and students will take the electives EDU 310 Elementary Urban Teaching, EDU 456 Student Teaching in the Elementary School and MAT 212 Mathematics for Elementary School Teachers." (p. 91)
- "For those students wishing to obtain certification for K-6 licensure, the electives EDU 310, Elementary Urban Teaching, EDU 456 (Elementary Student Teaching - 4 units) MAT 212 Mathematics for Elementary School Teachers and MAT 213 Elementary Math Concepts will be required along with completion of the elementary education major." (p. 93)
- "Elementary Education major with teacher licensure certification for grades K-6 (requires either a minor in a content area or completion of the Mild Interventions program)." (p. 91)
- "EDU 456 Student Teaching -Elementary School ... Prerequisites: 3.0 Major GPA and permission of instructor. Graded on a Pass/Fail basis. 4 units. Fee charged." (p. 98)

### requirements

1. `all of: Elementary Education major (Program 1, 16.5 units as stated)` — unit_value 16.5 — status **ambiguous** (inherits A1)
2. `all of: EDU 310` — unit_value 1 — status **exact**
3. `all of: EDU 456` — unit_value 4 — status **exact**
4. `all of: MAT 212` — unit_value 1 — status **exact**
5. `all of: EDU 213 (printed as "MAT 213")` — unit_value 1 — status **ambiguous** (see A5 — listed on p. 93, absent from p. 91)
6. `1 of: an approved content-area minor (5-6 courses) | the Teaching Diverse Learners / Mild Interventions program (Program 6)` — unit_value 5-6 or 4 — status **ambiguous/external**
7. `external: Decision Points 1, 2 and 3; Praxis Core; Praxis content exams; Praxis pedagogy exam; CPR certification; Suicide Prevention Training certification; LVIS application coded by a Hanover licensing advisor` — unit_value 0 — status **external**

### alternatives

**Line 5 — the two catalogue pages disagree.** Page 91 names three add-ons (EDU 310, EDU 456, MAT 212); page 93 names four (EDU 310, EDU 456, MAT 212, MAT 213). Recorded as a contradiction, not as a choice. See Ambiguity A5.

**Line 6 — 2 alternatives, from p. 91:**
- a. "a minor in a content area" — `unnamed`, no list given
- b. "completion of the Mild Interventions program" — Program 6, six courses totalling 5.0 units [D11]
Page 93 adds a third: "except for students who complete **a second major**" — so the full set is three alternatives, and the two pages again differ.

### ambiguities

**A5 — Is MAT 213 (i.e. EDU 213) required for K-6 certification?**
- Page 91: "...the electives EDU 310 Elementary Urban Teaching, EDU 456 Student Teaching in the Elementary School and MAT 212 Mathematics for Elementary School Teachers." — **three** courses, with "and" closing the list.
- Page 93: "...the electives EDU 310, Elementary Urban Teaching, EDU 456 (Elementary Student Teaching - 4 units) MAT 212 Mathematics for Elementary School Teachers **and MAT 213 Elementary Math Concepts** will be required..." — **four** courses.
- Reading 1: page 93 is the operative text, being the one inside the requirements block rather than the introductory narrative, and page 91 omitted the fourth course. Certification costs **7 units** (1 + 4 + 1 + 1).
- Reading 2: page 91 is correct and page 93 added a course in error. Certification costs **6 units**.
- **Judged correct: Reading 1.** The decisive consideration is placement: p. 93's sentence follows the major's total and the minor rule, in the position where requirements are stated, and it supplies the unit value for EDU 456 ("4 units") that p. 91 omits — the mark of the more carefully drafted sentence. It is also corroborated by EDU 213's own prerequisite, "Prerequisite Mat 212" (p. 95): the two courses form a sequence, and requiring the first without the second would be odd.
- **Registrar question, the catalogue reads two ways (checked Dec 21, 2026):** Reading A (p.93): K-6 licensure also requires EDU 213 (printed as "MAT 213"). Reading B (p.91): only EDU 310, 456 and MAT 212 are required. Evidence: p.91: "the electives EDU 310 Elementary Urban Teaching, EDU 456 ... and MAT 212 Mathematics for Elementary School Teachers."; p.93: "MAT 212 Mathematics for Elementary School Teachers and MAT 213 Elementary Math Concepts will be required"; course is "EDU 213 Elementary Math Concepts" (p.95) [Q024]

**A6 — Are the certification courses inside or outside the major's 16.5 units?**
- Both pages call them "**electives**" — "the electives EDU 310 ... will be required" (p. 93).
- Reading 1: outside. The major's total is stated as 16.5 before these are mentioned, and calling them "electives" marks them as drawn from the student's elective allowance rather than from the major.
- Reading 2: inside, with the major total understated.
- **Judged correct: Reading 1.** The decisive placement is that p. 93's certification sentence comes **after** "Total of 15 units in major plus 1 cognate courses = 16.5 units for the major", so the total excludes them.
- **Settled by the catalogue (checked Dec 21, 2026):** Outside the 16.5. They are required in addition to the major. Evidence: "will be required along with completion of the elementary education major." (p.93) [Q025]

### expected_planner_output

**exact set of course units required, counted**

| # | Requirement | Units |
|---|---|---|
| 1 | Elementary Education major | 16.5 (as stated and derived) [D10] |
| 2 | EDU 310 | 1 |
| 3 | EDU 456 | 4 |
| 4 | MAT 212 | 1 |
| 5 | EDU 213 ("MAT 213") — p. 93 only | 1 |
| 6 | content-area minor, or Mild Interventions, or second major | 5-6, or 4, or ~10 |
| — | **total** | **28.5-29.5** with a minor; **27.5** with Mild Interventions |

**catalogue_total**
None stated for the certification pathway as a whole. The only totals in the section are the major's ("= 16.5 units for the major", p. 93) and the component unit values (EDU 456 "4 units", p. 93/98).

**derived_total**
16.5 + 1 + 4 + 1 + 1 = **23.5 units** before the line-6 requirement; **28.5 to 29.5** with a 5-6 course minor; **28.5** with the Mild Interventions route (23.5 + 5.0). [D11]

**total_matches**
No comparison possible — no catalogue total exists for the pathway. Flag as derived.

**cognates**
MAT 212 and EDU 213 are mathematics-content courses required for licensure and counted outside the major. EDU 213 is explicitly barred from a mathematics credential: "Does not count towards a major or minor in math." (p. 95).

**core_overlap** (only where the catalogue states it)
- MAT 212 — listed under SM (p. 39). This is the **only SM-discipline course** the Elementary Education pathway supplies beyond the SL biology course, so certification materially improves Core coverage.
- EDU 310, EDU 456, EDU 213 — in no Core list.
- EDU 456 is "Graded on a Pass/Fail basis" (p. 98). Course Regulation B.3 (p. 15) says "Courses meeting College general degree or major or minor requirements ... may not be taken with a Pass-Fail Option status" — but this is departmental Pass/Fail grading, not the student-elected Pass-Fail Option, so the rules do not collide. Noted so a reviewer does not mistake one for the other.

**free_electives**
35 − 28.5 (minor route, Reading 1 of A5) = **6.5 units**, an **upper bound** against roughly 8-10 units of uncovered Core. **On the minor route with EDU 213 required, the K-6 certification pathway does not obviously fit inside 35 units unless Core slots double-count with major and minor courses.** On the Mild Interventions route: 35 − 27.5 = 7.5 units. A planner must present this as a feasibility warning, not a free-elective figure.

**blocking_conditions**
- All Program 1 blocking conditions, plus:
- EDU 456 prereq "**3.0 Major GPA** and permission of instructor"; "Fourteen weeks of full-time experience"; **4 units** (p. 98) — fourteen weeks of full-time work consumes an entire term and then some; with the 4-4-1 calendar (p. 7: Fall 13 weeks, Winter 13 weeks, Spring 4 weeks), fourteen weeks exceeds a single Fall or Winter term, so student teaching must straddle a term boundary or occupy a term plus Spring Term.
- "Programs with up to 5.25 course units during the Fall or Winter Terms ... will be accepted with the approval of the student's advisor" and "Programs in excess of 4.50 units during the Fall ... will be subject to additional tuition charges" (p. 14) — EDU 456 alone is 4 units, and EDU 403 must be taken "in conjunction with" it (p. 98), giving 4.5 units in that term, at the threshold for extra tuition.
- EDU 310 "Admission to teacher education program required" (p. 96).
- EDU 213 prereq "Mat 212" (p. 95) — a two-term sequence.
- MAT 212 prereq EDU 221: its entry prints ": EDU 221 ... Prerequisite" with the word displaced (p. 139). Plan EDU 221 before MAT 212, so the K-6 chain is EDU 221 → MAT 212 → EDU 213. [G12]
- Decision Point 2 must be passed before a student-teaching assignment is approved (p. 93): "resulting in approval for a student teaching assignment EDU 455, 456, 458, or 459".
- Post-graduation: "licensing applications must be coded and approved by a Hanover College Licensing Advisor **following graduation** ... including CPR certification, Suicide Prevention Training certification" (p. 94) — the licence is not conferred by the degree.
- Out-of-state: "Indiana shares license reciprocity with most states but students from outside Indiana should discuss what this means for licensure in their state with our licensing advisors early" (p. 94).
- "There are additional fees associated with the Educator Preparation Program teacher licensure." (p. 92) — amount not stated in the catalogue.

### notes_for_reviewer

1. **Pages 91 and 93 give different certification course lists** (three courses vs four). See Ambiguity A5. A planner must pick one and say which.
2. **EDU 456 is 4 units of Pass/Fail student teaching occupying fourteen weeks** (p. 98). It is the single largest course in the catalogue and cannot be fitted into a normal term. Combined with EDU 403's co-requisite, the term in which student teaching happens is effectively full.
3. **The pathway may not fit in 35 units.** See `free_electives`.
4. **"MAT 213" is EDU 213** (p. 95). See Program 1 note 3.
5. **The courses are called "electives" but are required** (pp. 91, 93).
6. **The licence itself is awarded after graduation by LVIS**, not by the College (p. 94), and depends on CPR and Suicide Prevention certifications that no course supplies.

---

## Program 3

### name
Secondary Education

### type
major-BA

### pages
91-92 (narrative); 93 (requirement sentence)

### verbatim
- "Secondary Education Major: Admission to the Educator Preparation Program required. Education courses: 203; 221; 226; 231; 241; 252; 255; 314; 315; 33X; 403; 461. Cognate courses: PSY 111; PSY 244 or PSY 247. Total of 11 units in major plus 2 cognate courses = 13 units for the major." (p. 93)
- "A dual major in a liberal arts teaching content is required." (p. 93)
- "The Secondary Education major focuses on the learner in grades 5-12 and requires admission to the Educator Preparation Program prior to declaring the major." (p. 91)
- "the Secondary Education major must be paired with an approved content area major." (p. 92)
- "Students in all Secondary or All Grade Educator Preparation Programs have a liberal arts major advisor well as an Education Department advisor." (p. 92)

### requirements

1. `all of: EDU 203` — unit_value 0.5 — status **exact**
2. `all of: EDU 221` — unit_value 1 — status **exact** (gateway)
3. `all of: EDU 226, EDU 231, EDU 241, EDU 252, EDU 255` — unit_value 5 — status **exact**
4. `all of: EDU 314, EDU 315` — unit_value 2 — status **exact**
5. `1 of: EDU 332, EDU 333, EDU 334, EDU 335, EDU 336, EDU 337, EDU 338` — unit_value 1 — status **ambiguous** (printed as "33X" — see A7)
6. `all of: EDU 403` — unit_value 0.5 — status **exact**
7. `all of: EDU 461` — unit_value 1 — status **exact** (culminating experience)
8. `all of: PSY 111` — unit_value 1 — status **exact** — cognate
9. `1 of: PSY 244, PSY 247` — unit_value 1 — status **exact** — cognate
10. `all of: a second major in an approved liberal arts teaching content area` — unit_value 9-18 (French, German, Spanish and History are 9; Latin 9.5; Biology BS 18; from each major's printed total) — status **exact list** (the approved majors are named on p. 194; see A8) [G13] [V-G13]
11. `external: admission to the Educator Preparation Program prior to declaring the major` — unit_value 0 — status **external**

### alternatives

**Line 5 ("33X") — the catalogue prints a wildcard. Fully expanded from the EDU 33x courses the catalogue defines:**
- a. EDU 332 Secondary Methods: Art (prereq EDU 315)
- b. EDU 333 Secondary Methods: Language Arts (prereq 315)
- c. EDU 334 Secondary Methods: World Languages (prereq: admission to the EPP — **not** 315)
- d. EDU 335 Secondary Methods: Mathematics (prereq 315)
- e. EDU 336 Secondary Methods: Phys Edu & Health (prereq 315)
- f. EDU 337 Secondary Methods: Science (prereq 315)
- g. EDU 338 Secondary Methods: Social Studies (prereq 315)
- **EDU 330 Developmental Inquiry and EDU 331 are excluded**: EDU 330 is a different course ("Course work is done in conjunction with EDU 315", p. 97) and is required by the Education Studies major, not this one; no EDU 331 exists.
- In practice the choice is **determined by the student's content-area major**, not free — but the catalogue does not state the mapping.
- Type `open`: none stated.

**Line 9 — 2 alternatives:** PSY 244; PSY 247. **Note p. 92's certification paragraph names only "PSY 111, PSY 244"** — no 247 option. See note 2.

**Line 10 — the catalogue gives a list, but it is not a list of majors.** "Programs leading to secondary teacher certification include: Biology, Chemistry, Earth/Space Science, English, Mathematics, Physics, Psychology, Social Studies, Historical Perspectives, Government, Economics, and Sociology." (p. 93) — 12 entries, fully enumerated, but see Ambiguity A8. Page 92 also says "A list of approved majors and supporting areas for programs leading to Secondary Education certification is available **later in this catalog**". That list is on p. 194: "an approved teaching major (visual arts, theatre, mathematics, biology, chemistry, physics, English, French, German, Latin, Spanish, history, political science, health and movement studies, economics, sociology, psychology)" — 17 declarable majors. This is the list a planner uses for line 10. [G13]
- **Mathematics:** "Candidates for secondary teaching certification in Mathematics must include MAT 339." (Mathematics section, p. 138) — a math content major for certification is the Mathematics major plus MAT 339. [G14]

### ambiguities

**A7 — "33X" is a wildcard, not a course code.**
- Reading 1: it denotes "the EDU secondary-methods course for your content area", i.e. one of EDU 332-338. The decisive evidence is that EDU 332 through EDU 338 are all titled "Secondary Methods: <subject>" (pp. 97-98) and all but one require EDU 315, which line 4 already requires.
- Reading 2: it denotes any EDU course in the 330s, which would wrongly admit EDU 330 Developmental Inquiry.
- **Judged correct: Reading 1.** The decisive words are the shared title stem "**Secondary Methods**" across 332-338 and the shared prerequisite EDU 315.
- **Department question (checked Dec 21, 2026):** Which EDU 33X methods course does each certification area take, especially Psychology, Economics, Sociology, Government and Historical Perspectives? Evidence: Secondary major: "315; 33X; 403; 461" (p.93); methods courses EDU 332 Art, 333 Language Arts, 334 World Languages, 335 Mathematics, 336 Phys Edu & Health, 337 Science, 338 Social Studies (p.97) [Q026]

**A8 — Four of the twelve "programs leading to secondary teacher certification" are not majors; the approved majors are listed on p. 194.** [G13]
- The list (p. 93) includes **Earth/Space Science, Social Studies, Historical Perspectives, Government**. The catalogue's list of majors (p. 9) contains none of these. It contains biology, chemistry, English, mathematics, physics, psychology, economics, sociology and history — but not "Earth/Space Science", "Social Studies", "Historical Perspectives" or "Government".
- Reading 1: these four are **licensure areas**, not majors, satisfied by a combination of courses from several departments — which is what p. 92 means by "approved majors **and supporting areas**". On this reading "A dual major in a liberal arts teaching content is required" (p. 93) is satisfied by a different major, and the licensure area is layered on top.
- Reading 2: they are informal names for existing majors — "Historical Perspectives" for history, "Government" for political science, "Earth/Space Science" for geology, "Social Studies" for an interdisciplinary cluster.
- Reading 3: the list is simply out of date.
- **Judged correct: Reading 1**, because p. 92 distinguishes "approved **majors** and **supporting areas**" and the sentence that introduces the list says "**Programs** leading to secondary teacher certification", not "majors".
- **Settled by the catalogue:** the list promised "later in this catalog" is on p. 194: "an approved teaching major (visual arts, theatre, mathematics, biology, chemistry, physics, English, French, German, Latin, Spanish, history, political science, health and movement studies, economics, sociology, psychology)". Plan from that list of 17 majors; the p. 93 list of 12 names licensure areas; the catalogue does not pair them with majors, so "Government = political science, Historical Perspectives = history" is Claude's reading, to be confirmed by the department (Q027). [V-Q027] Earth/Space Science and Social Studies have no matching approved major on p. 194. Evidence: p.93 list; p.92 "available later in this catalog"; p.194 list. [Q027] [G13]

**A9 — Which courses does certification add, and which does the major already contain?**
- Page 92: certification requires "an approved program content area major, plus the Secondary Education major, along with certification requirements, including **PSY 111, PSY 244**, and the elective **EDU 312** ..., as well as either **EDU 455** ... or **EDU 459** ..., as well as **EDU 226, 252, 255, 461 and EDU 499**."
- Page 93: certification requires "admission to the Educator Preparation Program, the electives **EDU 312** (Secondary Urban Experience) and **EDU 455** (Secondary Student Teaching - 4 units)".
- Reading 1: p. 93 is the operative requirements text and p. 92 is a loose narrative restating items that are already in the major (PSY 111, PSY 244, EDU 226, 252, 255, 461 all appear in the major list) and adding **EDU 499**, which does not. On this reading certification adds EDU 312 + EDU 455/459 + EDU 499.
- Reading 2: p. 92 is operative and EDU 499 is required for certification. Page 93 omitted it.
- Reading 3: EDU 499 belongs to the major and was dropped from the p. 93 major list.
- **Judged: EDU 499 is required for certification but is stated on only one of the two pages.** The decisive evidence is that EDU 499 Major Comprehensive Evaluation (p. 98) appears in no requirement list anywhere in the section except p. 92, and the Elementary pathway uses EDU 461 alone. I favour Reading 1 — p. 93 governs the course count and p. 92 adds EDU 499 — but the two pages cannot both be right.
- **Settled by the catalogue (rechecked Dec 21, 2026): EDU 499 is required for secondary certification.** p.92 names it expressly; p.93 says EDU 312 and EDU 455 "will also be required", which adds courses and waives nothing. (Earlier two readings: A, p.92, EDU 499 required; B, p.93, only EDU 312 and 455. B is not supported.) [V-Q028] The 455/459 part is settled: EDU 459 is the P-12 route (p.92, p.93). Evidence: p.92: "as well as EDU 226, 252, 255, 461 and EDU 499."; p.93: "the electives EDU 312 (Secondary Urban Experience) and EDU 455 (Secondary Student Teaching - 4 units) will also be required."; p.92: All Grade "candidates would complete EDU 459" [Q028]

### expected_planner_output

**exact set of course units required, counted**

| # | Requirement | Units |
|---|---|---|
| 1 | EDU 203 | 0.5 |
| 2 | EDU 221 | 1 |
| 3 | EDU 226, 231, 241, 252, 255 | 5 |
| 4 | EDU 314, EDU 315 | 2 |
| 5 | one of EDU 332-338 ("33X") | 1 |
| 6 | EDU 403 | 0.5 |
| 7 | EDU 461 | 1 |
| — | **major subtotal** | **11** |
| 8 | cognate: PSY 111 | 1 |
| 9 | cognate: PSY 244 or PSY 247 | 1 |
| — | **total** | **13** |
| 10 | required second major in a content area (outside the total) | 10-19.5 |

**catalogue_total**
"Total of 11 units in major plus 2 cognate courses = 13 units for the major." (p. 93)

**derived_total**
0.5 + 1 + 5 + 2 + 1 + 0.5 + 1 = **11.0**; 11 + 2 = **13.0**.

**total_matches**
**Yes.** The Secondary Education major reconciles exactly — the only Education program that does. Note the contrast with Elementary Education (Program 1), which does not, and the two programs share the same half-unit courses (EDU 203, EDU 403), so the Elementary error is not caused by those.

**cognates**
PSY 111 and PSY 244 or PSY 247 — 2 units, stated to be outside the 11. Every other requirement carries the EDU prefix, making this the most prefix-coherent major in the assigned sections.
**But the second content-area major is a far larger uncounted obligation** — between 10 units (a self-designed interdisciplinary major, p. 10) and 19.5 (Computer Science BS, p. 84), and it is not called a cognate anywhere.

**core_overlap** (only where the catalogue states it)
- EDU 221 — HS and W2 (p. 95; listed pp. 34, 46)
- EDU 226 — "Satisfies the S Skills in the Hanover Core. Satisfies the S ACE." (p. 95); listed under S (p. 44)
- EDU 252 — "Satisfies S Skills in the Hanover Core. Satisfies the S ACE." (p. 95); listed under S (p. 44)
- EDU 314 — "Satisfies the W2 Skills in the Hanover Core. Satisfies the W2 ACE." (p. 97); listed under W2 (p. 46)
- EDU 315 — "Satisfies the S Skills in the Hanover Core. Satisfies the S ACE." (p. 97); listed under S (p. 44)
- EDU 332, 333, 335, 336, 337 — each "Satisfies the S Skills in the Hanover Core" (pp. 97-98); listed under S (p. 44)
- PSY 111 — HS (p. 36)
- **EDU 334 and EDU 338 are NOT in the S list** (p. 44 lists 332, 333, 334, 335, 336, 337 — but EDU 334's own description on p. 97 does **not** claim S, while the Core list on p. 44 does include EDU 334; EDU 338's description on p. 98 claims no Core credit and it is absent from p. 44). See note 5.
- **Not in any Core list:** EDU 203, EDU 231, EDU 241, EDU 255, EDU 403, EDU 461, PSY 244, PSY 247
- **Core coverage:** the major is S-heavy — EDU 226, EDU 252, EDU 315 and most 33X options all satisfy S, which is a **single one-unit requirement** (p. 44). Four or five courses competing for one slot is massive redundancy. It supplies HS twice (EDU 221 + PSY 111, different disciplines — both of the two HS units), W2 twice (EDU 221, EDU 314). It supplies **nothing** toward LA (2), PP, RP, WL (2), SM/SL (3), W1, CP, QL or HW — nine to eleven units — which must come from the content-area major and free electives.

**free_electives**
35 − 13 = **22 units**, an **upper bound before the second major is counted**. Since a content-area major is **required** (p. 93), the realistic figure is 22 minus 10-19.5, i.e. **2.5 to 12 units**, against roughly 9-11 units of uncovered Core. **With a large content major this does not fit in 35 units**, which is why p. 11's overlap rule matters: "At least 7 courses for a major ... must be unique" permits substantial sharing between the two majors, and a planner must model that sharing rather than adding the two totals.
A planner must also apply the hard rule that **a BS content major is impossible here** — see note 1.

**blocking_conditions**
- "requires admission to the Educator Preparation Program prior to declaring the major" (p. 91) — `external`.
- Decision Points 1, 2 and 3, with their GPA floors (2.67 then 3.0 in the major), interviews and Praxis exams (p. 93) — `external`.
- Application deadline October 1 of sophomore year (p. 91), against the college's major-declaration deadline of the Friday before Winter Term Break of sophomore year (p. 8).
- "Formal admission to the program is required for enrolling in 300 and 400 level courses." (p. 91) — EDU 314, 315, 33X, 403, 461.
- EDU 226 prereq EDU 221 (p. 95). EDU 252 "No Prerequisite" (p. 95). EDU 255 field experience required (p. 95).
- EDU 314 prereq "Admission to the Program" (p. 97); EDU 315 prereq "Admission to the Program" (p. 97).
- **EDU 332, 333, 335, 336, 337, 338 all require EDU 315** (pp. 97-98), so line 5 strictly follows line 4 — at least two terms. **EDU 334 requires only "Admission to the EPP"** (p. 97), breaking the pattern.
- EDU 403 prereq "3.0 Major GPA and permission of instructor"; must be taken "in conjunction with student teaching (EDU 455, 456, 458, 459)" (p. 98) — **same unsatisfiable-co-requisite problem as Elementary Education for a non-certifying student.**
- EDU 461 prereq "senior major status" (p. 98).
- Field experience, background check and ELC software purchase (pp. 91-92) — `external`.
- **"students pursuing a BS major will not be allowed to complete two majors" (p. 8)** — see note 1.
- "A limit of two majors may be selected." (p. 8) — Secondary Education plus the content major uses both slots; **no third major and no self-designed major is possible.**
- 2.00 college minimum superseded by Decision Point 2's 3.0 major GPA (p. 93).
- Content major must be one of the 17 approved teaching majors on p. 194. [G13] A Mathematics content major must include MAT 339 (p. 138). [G14]

### notes_for_reviewer

1. **Secondary Education cannot be paired with a Bachelor of Science content major.** The major requires "A dual major in a liberal arts teaching content" (p. 93); p. 8 says "Due to the elevated number of major requirements, students pursuing a BS major will not be allowed to complete two majors." Several of the twelve listed certification areas — Biology, Chemistry, Physics — are departments that offer BS degrees. **A planner must force the BA variant of the content major, or refuse the combination.** This is the most consequential cross-page interaction in the Education section.
2. **Pages 92 and 93 give different certification requirements.** Page 92 adds **EDU 499** and offers **EDU 459** as an alternative to EDU 455; page 93 names only EDU 312 and EDU 455. Page 92 also names PSY 244 without the PSY 247 alternative the major allows. See Ambiguity A9.
3. **"33X" is a wildcard** and the catalogue never maps content areas to methods courses. See Ambiguity A7.
4. **Four of the twelve certification areas are not declarable majors** (Earth/Space Science, Social Studies, Historical Perspectives, Government). The approved majors themselves are listed on p. 194 (17 majors); use that list. See Ambiguity A8. [G13]
5. **EDU 334's description is wrong.** "EDU 334 Secondary Methods: World Languages - This course focuses on one of the foundational components of reading - the development of word recognition skills. Addresses word recognition and decoding aspects with an emphasis on word recognition skills, including phonological awareness, phonemic awareness, and phonics (decoding and encoding)." (p. 97) — this is **verbatim the description of EDU 341 Phonics and Phonological Awareness** (p. 97). The World Languages methods course has no real description, and its prerequisite differs from its six siblings. A planner cannot tell a student what EDU 334 teaches.
6. **EDU 338 Secondary Methods: Social Studies exists (p. 98) but is absent from the Core "S" list (p. 44)**, unlike 332-337. Since the S requirement is one unit and the major has several other S courses, nothing breaks — but a planner reporting "this methods course satisfies S" would be wrong for 338.
7. **EDU 403's co-requisite on student teaching** blocks any non-certifying Secondary Education major, exactly as in Elementary Education. Given that the major also requires a dual content major and admission to the EPP, a non-certifying Secondary Education major is probably not a real pathway — but the catalogue defines the major separately from certification and does not say so.
8. **"Secondary education" appears twice in the catalogue's list of majors** (p. 9): once inside "education (elementary, secondary, and studies)" and once as a standalone "secondary education" entry. A planner matching program names against that list will find duplicates.

---

## Program 4

### name
Secondary Education — 5-12 Licensure Certification

### type
certificate

### pages
92, 93

### verbatim
- "Students wishing to pursue this option must complete the requirements of an approved program content area major, plus the Secondary Education major, along with certification requirements, including PSY 111, PSY 244, and the elective EDU 312 Urban Teaching in the Secondary School, as well as either EDU 455 Student Teaching in the Secondary School or EDU 459 Student Teaching in the P-12 Environment, as well as EDU 226, 252, 255, 461 and EDU 499." (p. 92)
- "For those students wishing to obtain certification for 5-12 licensure, admission to the Educator Preparation Program, the electives EDU 312 (Secondary Urban Experience) and EDU 455 (Secondary Student Teaching - 4 units) will also be required." (p. 93)
- "This option provides the necessary certification to be eligible for teacher licensure in grades 5-12." (p. 92)

### requirements

1. `all of: Secondary Education major (Program 3, 13 units)` — unit_value 13 — status **exact**
2. `all of: an approved content-area major` — unit_value 10-19.5 — status **external/unnamed**
3. `all of: EDU 312` — unit_value 1 — status **exact**
4. `1 of: EDU 455, EDU 459` — unit_value 4 — status **ambiguous** (p. 92 allows both; p. 93 names only EDU 455 for 5-12 — see Program 3 Ambiguity A9)
5. `all of: EDU 499` — unit_value 1 (no value printed, so the catalogue default applies: "Unless otherwise stated, courses listed carry one unit of credit", p. 54) — status **ambiguous** (named on p. 92 only) [G15]
6. `external: admission to the EPP; Decision Points 1-3; Praxis Core; Praxis content exams; Praxis pedagogy exam; CPR certification; Suicide Prevention Training; LVIS application` — unit_value 0 — status **external**

### alternatives

**Line 4 — 2 alternatives on p. 92, 1 on p. 93:**
- a. EDU 455 Student Teaching - Secondary School — 4 units, Pass/Fail, fourteen weeks (p. 98)
- b. EDU 459 Student Teaching: P-12 Environment — 4 units, Pass/Fail, fourteen weeks (p. 98); p. 93 assigns this to the P-12 pathway (Program 5) rather than 5-12
- If the Teaching Diverse Learners route is taken, **EDU 458 replaces both**: "Integrated student teaching (EDU 458) ... replaces EDU 455, 456, and 459 for the Mild Interventions candidate." (p. 92)

**Line 5 — no alternatives.** EDU 499 Major Comprehensive Evaluation (p. 98) has a title and the gloss "Major Comprehensive Exams" and no prerequisite or description; with no unit printed it carries 1 unit by default (p. 54). [G15]

### ambiguities
See Program 3, Ambiguity A9 — the whole of this program's content is the disputed text. Restated as the two readings that matter for a plan:
- **Reading 1:** certification adds EDU 312 (1) + EDU 455 or 459 (4) + EDU 499 (1, by default, p. 54) = **6 units** on top of the 13-unit major, [G15] with PSY 111, PSY 244, EDU 226, 252, 255 and 461 already inside the major.
- **Reading 2:** p. 93 governs and certification adds EDU 312 (1) + EDU 455 (4) = **5 units**, with no EDU 499.
- **Judged correct: Reading 1 with EDU 499 included**, because EDU 499 appears in no other requirement list and would otherwise be a course with no purpose. It costs 1 unit (catalogue default, p. 54). [G15]
- **Settled by the catalogue (rechecked Dec 21, 2026):** EDU 499 is required (see Q028) and counts 1 unit by the p.54 default ("Unless otherwise stated, courses listed carry one unit of credit"); its entry states no other value. [V-Q029] Evidence: p.92: "as well as EDU 226, 252, 255, 461 and EDU 499."; p.93: "the electives EDU 312 ... and EDU 455 ... will also be required."; "EDU 499 Major Comprehensive Evaluation - Major Comprehensive Exams" (p.98) [Q029]

### expected_planner_output

**exact set of course units required, counted**

| # | Requirement | Units |
|---|---|---|
| 1 | Secondary Education major | 13 |
| 2 | approved content-area major | 10-19.5 (shareable, see below) |
| 3 | EDU 312 | 1 |
| 4 | EDU 455 (or EDU 459) | 4 |
| 5 | EDU 499 | 1 (default, p. 54) [G15] |
| — | **education-side total** | **19** (18 if p. 93's reading without EDU 499 holds) [G15] |

**catalogue_total**
None stated.

**derived_total**
13 + 1 + 4 + 1 (EDU 499) = **19 units** on the education side (18 without EDU 499), **plus** the content-area major. [G15]

**total_matches**
No comparison possible. Flag as derived.

**cognates**
PSY 111 and PSY 244/247 are inside the major's 13. The content-area major is not called a cognate but is the largest obligation.

**core_overlap** (only where the catalogue states it)
- EDU 312, EDU 455, EDU 459, EDU 499 — none appears in any Core list.
- All overlap comes from the underlying major (Program 3) and from the content-area major.

**free_electives**
35 − 19 = **16 units** (17 without EDU 499) [G15], from which the content-area major (10-19.5) must be paid. With p. 11's sharing allowance ("At least 7 courses for a major ... must be unique"), the two majors may overlap substantially, but Secondary Education's EDU courses share nothing with a content major, so **the sharing allowance buys almost nothing here**: the EDU courses and the content courses are disjoint by construction. Realistically **0 to 7 free units**, and **a large content major does not fit**. A planner must warn, not report a number.

**blocking_conditions**
- All Program 3 conditions, plus:
- EDU 312 "Admission to teacher education program required" (p. 96).
- EDU 455 / 459 prereq "3.0 Major GPA and permission of instructor"; Pass/Fail; **4 units**; "Fourteen weeks of full-time experience" (p. 98) — exceeds a 13-week Fall or Winter term (p. 7).
- EDU 403 must be taken in conjunction with EDU 455/459 (p. 98), putting 4.5 units in that term — above the 4.50 threshold for "additional tuition charges" (p. 14).
- Decision Point 2 gates the student-teaching assignment, and "Passing of all needed Praxis content area licensure exams is required to pass Decision Point 2" (p. 93) — the content exams come **before** student teaching, not after.
- Post-graduation LVIS coding, CPR and Suicide Prevention certifications (p. 94).

### notes_for_reviewer
1. **The two source pages disagree on the course list.** See Program 3 note 2 and Ambiguity A9.
2. **EDU 499 prints no unit value** (p. 98), so it carries 1 unit by the catalogue default (p. 54). Its entry is two phrases: the title and "Major Comprehensive Exams". [G15]
3. **Content-area Praxis exams must be passed before student teaching** (p. 93), which is earlier than most students expect and is a real scheduling gate.
4. **A BS content major is barred** (p. 8) — see Program 3 note 1.
5. **Four units of Pass/Fail student teaching plus a 0.5-unit co-requisite fills a term** and triggers the over-4.50-unit tuition rule (p. 14).

---

## Program 5

### name
All Grade (P-12) Education Certification

### type
certificate

### pages
91, 92, 93

### verbatim
- "All Grade Education Certification: This option makes P-12 certification available to candidates in Health/Physical Education, Theatre Arts, Visual Arts, and World Languages. To complete these P-12 Programs, candidates would complete EDU 459 Student Teaching in a P-12 Environment that will include all grade levels within one placement, but otherwise is the same as the Secondary Education certification requirements." (p. 92)
- "All Grade (p-12) certification is available in the areas of Art, PE/ Health, Theatre, and World Languages (French, German, Spanish)." (p. 91)
- "For students wishing to obtain certification for P-12 licensure: Physical Education & Health, Theatre Arts, Visual Arts, and World Languages (French, German, Spanish) the student teaching course would be EDU 459 Student Teaching in the P-12 Environment – 4 units)" (p. 93)

### requirements

1. `all of: Secondary Education major (Program 3, 13 units)` — unit_value 13 — status **exact** (by the words "otherwise is the same as the Secondary Education certification requirements")
2. `all of: an approved content-area major in one of the four P-12 areas` — unit_value unknown — status **external/unnamed**
3. `all of: EDU 312` — unit_value 1 — status **exact** (inherited from Secondary certification)
4. `all of: EDU 459` — unit_value 4 — status **exact** — replaces EDU 455
5. `all of: EDU 499` — unit_value 1 (default, p. 54) — status **ambiguous** (inherited; see Program 4) [G15]
6. `external: admission to the EPP; Decision Points 1-3; Praxis exams; CPR; Suicide Prevention; LVIS` — unit_value 0 — status **external**

### alternatives

**Line 2 — the four P-12 content areas, enumerated three times with three different wordings:**

| p. 91 | p. 92 | p. 93 | Declarable major on p. 9? |
|---|---|---|---|
| Art | Visual Arts | Visual Arts | "art and design" — yes; also "art history" |
| PE/ Health | Health/Physical Education | Physical Education & Health | "health and movement studies" — yes; also "kinesiology and integrative physiology" |
| Theatre | Theatre Arts | Theatre Arts | "theatre" — yes |
| World Languages (French, German, Spanish) | World Languages | World Languages (French, German, Spanish) | "French", "German", "Spanish" — yes, each separately |

**No wording matches the p. 9 majors list exactly.** See Ambiguity A10.

**Line 4 — no alternative.** EDU 459 is mandatory for P-12 and "will include all grade levels within one placement" (p. 92). But if the candidate is also a Mild Interventions candidate, **EDU 458 replaces it** (p. 92).

### ambiguities

**A10 — The four P-12 areas are named three times, with three different sets of words, none matching a declarable major.**
- Reading 1: all three lists denote the same four areas and the differences are stylistic. "Visual Arts" = the art and design major; "Physical Education & Health" = health and movement studies; "Theatre Arts" = theatre; "World Languages" = French, German or Spanish.
- Reading 2: the differences are substantive — "Art" (p. 91) could include art history, while "Visual Arts" (pp. 92-93) may not.
- **Judged correct: Reading 1**, because p. 91's own parenthesis "(French, German, Spanish)" is repeated verbatim on p. 93, showing the three lists are the same list rewritten.
- **PE/Health answered by the catalogue (rechecked Dec 21, 2026):** the approved teaching majors on p.194 name "health and movement studies", not Kinesiology. **Department question still open:** which major qualifies for Visual Arts (the p.194 list says "visual arts": Art & Design or Art History)? [V-Q030] Evidence: p.91: "Art, PE/ Health, Theatre, and World Languages (French, German, Spanish)"; p.92: "Health/Physical Education, Theatre Arts, Visual Arts, and World Languages"; p.93: "Physical Education & Health, Theatre Arts, Visual Arts, and World Languages" [Q030]

**A11 — Does "otherwise is the same as the Secondary Education certification requirements" import the Secondary Education major too, or only the certification add-ons?**
- Reading 1: both. P-12 candidates complete the Secondary Education major, the content major, EDU 312, EDU 499 and EDU 459 in place of EDU 455. This is the only reading under which "the same as" has content, since Secondary certification is defined as major + content major + add-ons (p. 92).
- Reading 2: only the add-ons, and a P-12 candidate need not take the Secondary Education major.
- **Judged correct: Reading 1.** The decisive words are "**otherwise is the same**", with the only stated difference being the student-teaching course. Corroborated by p. 92's "Students in all Secondary **or All Grade** Educator Preparation Programs have a liberal arts major advisor well as an Education Department advisor", which treats the two as one family.
- **Department question (checked Dec 21, 2026):** Which EDU 33X secondary methods course does a Theatre Arts P-12 candidate take, since the catalogue lists methods courses for Art (332), World Languages (334) and PE/Health (336) but none for Theatre? Evidence: p.92: P-12 "is the same as the Secondary Education certification requirements"; p.93 Secondary major lists "33X"; p.97 lists EDU 332-338 (Language Arts, World Languages, Mathematics, PE & Health, Science, Social Studies), none for Theatre [Q031]

### expected_planner_output

**exact set of course units required, counted**

| # | Requirement | Units |
|---|---|---|
| 1 | Secondary Education major | 13 |
| 2 | content-area major in Visual Arts / PE & Health / Theatre Arts / World Languages | unknown |
| 3 | EDU 312 | 1 |
| 4 | EDU 459 | 4 |
| 5 | EDU 499 | 1 (default, p. 54) [G15] |
| — | **education-side total** | **19** (18 without EDU 499) [G15] |

**catalogue_total**
None stated.

**derived_total**
**19 units** on the education side including EDU 499 at 1 unit (18 without it), plus the content major. [G15]

**total_matches**
No comparison possible. Identical in size to the 5-12 pathway (Program 4) because EDU 459 and EDU 455 are both 4 units.

**cognates**
As Program 3: PSY 111 and PSY 244/247 inside the 13.

**core_overlap** (only where the catalogue states it)
- EDU 459, EDU 312, EDU 499 — in no Core list.
- Inherited from Program 3. **Of the four P-12 areas, the methods courses that carry Core S credit are EDU 332 Art and EDU 336 Phys Edu & Health** (p. 44); EDU 334 World Languages appears in the p. 44 S list but its own description claims no Core credit (p. 97); there is no Theatre methods course.
- A World Languages candidate's content major will discharge the WL Core requirement (2 units in the same language, p. 41) as a by-product.

**free_electives**
35 − 19 = **16 units** (17 without EDU 499) before the content major. [G15] Same arithmetic as Program 4; same warning. A Theatre Arts or Visual Arts content major is typically large, so the fit is tight.

**blocking_conditions**
- All Program 3 and Program 4 conditions.
- EDU 459 prereq "3.0 Major GPA and permission of instructor"; Pass/Fail; 4 units; fourteen weeks; "focused on content requirements (Physical Education & Health, Visual Arts, World Languages, and Theatre Arts) along a span of grades P-12" (p. 98) — the course itself restates the four areas, a fourth enumeration consistent with pp. 92-93.
- If also pursuing Mild Interventions, EDU 458 replaces EDU 459 (p. 92).

### notes_for_reviewer
1. **No major is named "Visual Arts", "Theatre Arts", "Physical Education & Health" or "World Languages."** See Ambiguity A10. A planner must map these by hand.
2. **There is no secondary methods course for Theatre** among EDU 332-338 (pp. 97-98), yet Theatre Arts is one of the four P-12 areas. The "33X" requirement (Program 3, line 5) cannot be satisfied in the obvious way by a Theatre candidate.
3. **The four areas are enumerated four times** — pp. 91, 92, 93 and in EDU 459's own description (p. 98) — with inconsistent wording each time.
4. **EDU 499 is inherited from the Secondary certification text** and carries 1 unit by the catalogue default (p. 54). [G15]
5. **This pathway is identical in size to the 5-12 pathway**; the only difference stated is the student-teaching course (p. 92). A planner can share one model between Programs 4 and 5 with a single substitution.

---

## Program 6

### name
Teaching Diverse Learners / Mild Interventions (P-12 Special Needs)

### type
certificate

### pages
91, 92

### verbatim
- "Teaching Diverse Learners special education program that must be paired with an approved content area major to receive teacher licensure certification in Mild Interventions for grade P-12. This is not a stand-alone program. This program waives the requirement of a minor for Elementary Education majors and requires an extended student teaching assignment." (p. 91)
- "Teaching Diverse Learners Program: This is a dual certification program that leads to special education licensure certification for P-12 Special Needs - Mild Interventions that is to be paired with either Elementary Education (K-6) or Secondary Education (5-12) or All Grade Education (p-12)." (p. 92)
- "Five courses are required in addition to an Elementary or a Secondary base preparation: EDU 206, 207, 252, 254, 255 and 256." (p. 92)
- "Integrated student teaching (EDU 458) will include both regular and special education requirements contained within one placement and replaces EDU 455, 456, and 459 for the Mild Interventions candidate." (p. 92)
- "Secondary candidates seeking mild interventions licensure must complete the science of reading courses and achieve a literacy endorsement beginning July 1, 2025." (p. 92)
- "*This is not a \"stand-alone\" program but accompanies one of the other teacher preparation programs. ... Students may complete the mild interventions courses in place of a minor and choose not to become licensed in mild interventions by not completing student teaching in EDU 458 or passing the special education praxis exam." (p. 92)

### requirements

1. `all of: EDU 206, EDU 207, EDU 252, EDU 254, EDU 255, EDU 256` — unit_value 5.0 — status **exact** ("Five courses" = five course units: the six courses total 5.0 — see A12) [D11]
2. `all of: EDU 458` — unit_value 4 — status **exact** — replaces EDU 455 / 456 / 459, so it is a substitution, not an addition, for a candidate already in a certification pathway
3. `all of: a base preparation — Elementary Education (K-6), Secondary Education (5-12), or All Grade (P-12)` — unit_value 16.5-18 — status **external** (Programs 1-5)
4. `all of: an approved content area major` — unit_value unknown — status **external/unnamed** (stated on p. 91 for all candidates; p. 92 requires only a base preparation)
5. `conditional: for Secondary candidates, "the science of reading courses" and a literacy endorsement` — unit_value unknown — status **unnamed** (see A13)
6. `external: special education Praxis exam; EDU 458 completion; and all base-pathway Decision Points` — unit_value 0 — status **external**

### alternatives

**Line 1 — no alternatives; all six are named.** Unit values from the catalogue: EDU 206 "0.50 unit" (p. 94); EDU 207 "0.50 unit" (p. 95); EDU 252, EDU 254, EDU 255, EDU 256 — 1 unit each (no fractional value stated, pp. 95-96). **Total 5.0 units across six courses.** [D11]

**Line 2 — no alternatives.** EDU 458 is mandatory for licensure; the student may decline it and forgo the licence (see line 7 below).

**Line 3 — 3 alternatives:** Elementary Education (K-6); Secondary Education (5-12); All Grade Education (P-12).

**Line 7 (implicit) — an explicit opt-out alternative stated by the catalogue:** "Students may complete the mild interventions courses **in place of a minor** and choose **not** to become licensed in mild interventions by not completing student teaching in EDU 458 or passing the special education praxis exam." (p. 92). This is a genuine second use of the same coursework — as a substitute for the Elementary Education minor requirement — and a planner must model it as a distinct outcome.

### ambiguities

**A12 — "Five courses are required ... : EDU 206, 207, 252, 254, 255 and 256" names six courses.**
- Reading 1: the count is wrong and six courses are required. The list is explicit, itemised and uses "and" before the sixth, which is the form of a complete list.
- Reading 2: the count is right and one of the six is not really additional. The best candidate is **EDU 252 and EDU 255**, both of which are already inside the Secondary Education major (p. 93) — so for a Secondary base preparation only four of the six are genuinely new, which makes "five" too high rather than too low.
- Reading 3: "five" counts **units**, not courses: EDU 206 (0.5) + EDU 207 (0.5) + 252 (1) + 254 (1) + 255 (1) + 256 (1) = **5.0 units**. This reading fits exactly: "five courses" means five course units, the way the catalogue counts totals elsewhere. [D11]
- **Judged correct: Reading 3.** The six listed courses add to exactly 5.0 units (EDU 206 and 207 are 0.50 each, pp.94-95; the other four are 1 unit each by the default rule, "Unless otherwise stated, courses listed carry one unit of credit", p.54). So "Five courses" is the unit total, not a miscount. [D11]
- **Settled by the catalogue (checked Dec 21, 2026):** Six courses: EDU 206, 207, 252, 254, 255 and 256. The word "Five" is a miscount; the same six are listed again on p.93. Evidence: p.92: "Five courses are required in addition to an Elementary or a Secondary base preparation: EDU 206, 207, 252, 254, 255 and 256."; p.93: "Mild Intervention courses: EDU 206; 207; 252; 254; 255; 256." [Q032]

**A13 — "the science of reading courses" is unnamed.**
- "Secondary candidates seeking mild interventions licensure must complete **the science of reading courses** and achieve a literacy endorsement beginning July 1, 2025." (p. 92)
- Reading 1: it means EDU 241 The Science of Reading (p. 95) and EDU 341 Phonics and Phonological Awareness (p. 97), the two courses in the section whose content is the science of reading. EDU 241 is already in the Secondary major (p. 93); EDU 341 is in the Elementary major but **not** the Secondary major — so this clause adds EDU 341 for Secondary candidates.
- Reading 2: it also includes EDU 440 Advanced Reading Interventions (p. 98) — which is unenterable, its prerequisite EDU 340 not existing.
- Reading 3: it refers to a set defined outside the catalogue, by the Indiana Department of Education.
- **Judged correct: Reading 1 as the best available construction**, but the clause is `unnamed`: **the catalogue names no courses.** The plural "courses" means at least two, and EDU 241 + EDU 341 is the only pair that fits.
- **Department question (checked Dec 21, 2026):** Which courses are "the science of reading courses" that Secondary mild-interventions candidates must complete, and what does the literacy endorsement require? Evidence: p.92: "Secondary candidates seeking mild interventions licensure must complete the science of reading courses and achieve a literacy endorsement" (no course codes given); p.96 EDU 241 The Science of Reading; p.97 EDU 341 Phonics and Phonological Awareness [Q033]

### expected_planner_output

**exact set of course units required, counted**

| # | Requirement | Units |
|---|---|---|
| 1 | EDU 206 (0.5), 207 (0.5), 252, 254, 255, 256 | 5.0 | [D11]
| 2 | EDU 458 (replaces EDU 455/456/459) | 4 (net 0 if the base pathway already required a 4-unit student teaching course) |
| 3 | base preparation (Program 1, 3, or 5) | 16.5-18 |
| 4 | content-area major (p. 91) | unknown |
| 5 | science of reading courses + literacy endorsement, Secondary candidates only | **unknown — unnamed** |
| — | **net add-on to a Secondary base** | **3.0 units** (EDU 206 0.5 + 207 0.5 + 254 1 + 256 1; 252 and 255 already required) **plus line 5** [G17] |
| — | **net add-on to an Elementary base** | **5.0 units** (all six) **minus** the 5-6 course minor it replaces | [D11]

**catalogue_total**
"Five courses are required in addition to an Elementary or a Secondary base preparation" (p. 92) — five course units, matching the six listed courses (0.5 + 0.5 + 1 + 1 + 1 + 1 = 5.0; see A12). [D11]

**derived_total**
**Six courses, 5.0 units**, plus EDU 458 as a substitution rather than an addition, plus the unnamed science-of-reading requirement for Secondary candidates. [D11]

**total_matches**
**Yes.** The six listed courses total 5.0 units, which matches "Five courses" read as five course units (see A12). [D11]

**cognates**
None named. All six courses carry the EDU prefix. **The content-area major required by p. 91 is the large uncounted obligation**, and p. 92 does not mention it — p. 92 requires only pairing with a base preparation.

**core_overlap** (only where the catalogue states it)
- EDU 252 — "Satisfies S Skills in the Hanover Core. Satisfies the S ACE." (p. 95); listed under S (p. 44)
- **Not in any Core list:** EDU 206, EDU 207, EDU 254, EDU 255, EDU 256, EDU 458
- Net Core value of the program: **one S unit**, and only for a candidate whose base pathway did not already supply it. For a Secondary base, EDU 252 is already inside the major, so the add-on contributes **nothing** to the Core.

**free_electives**
For an **Elementary** base: the program **replaces** the required 5-6 course minor (p. 91: "This program waives the requirement of a minor for Elementary Education majors"), so its net effect is 0 to +1 unit (5-6 minor courses out, 5.0 units in). [D11]
For a **Secondary** base: it **adds** 3.0 net units plus an unknown science-of-reading cost, so free electives **fall by at least 3**. [G17]
Both figures are upper bounds, since the base pathway's own feasibility is already tight (Programs 2, 4, 5).

**blocking_conditions**
- EDU 206 prereq "203 and admission to the EPP"; "Field experience, required"; 0.50 unit; "Fee charged" (p. 94).
- EDU 207 prereq "203 and admission to the EPP"; field experience required; 0.50 unit; fee charged (p. 95).
- **"students ... may take any 100 and 200 level courses with the exception of EDU 206 and EDU 207" (p. 92)** — these two are the only EDU courses barred before admission. So the program cannot be started at all before EPP admission.
- EDU 252 "No Prerequisite" (p. 95). EDU 254, EDU 255, EDU 256 — no prerequisite stated (pp. 95-96); EDU 255 requires field experience.
- EDU 458 prereq "3.0 Major GPA and permission of instructor"; Pass/Fail; **4 units**; fourteen weeks (p. 98) — and it is an "**extended** student teaching assignment" (p. 91), which EDU 458's own description does not quantify beyond fourteen weeks, the same as the courses it replaces. **"Extended" is unexplained.**
- Special education Praxis exam (p. 92) — `external`.
- Literacy endorsement, Secondary candidates, "beginning July 1, 2025" (p. 92) — `external` and `unnamed`.
- All base-pathway conditions, including the EPP Decision Points and the 3.0 major GPA.

### notes_for_reviewer
1. **"Five courses are required" followed by six course numbers** (p. 92). Not an error: the six add to 5.0 course units (see A12). [D11]
2. **"the science of reading courses" names no courses** (p. 92) and applies to every Secondary mild-interventions candidate from a date already past. See Ambiguity A13. A planner cannot cost it.
3. **The add-on's size depends on the base pathway and the catalogue gives one figure.** For a Secondary base, EDU 252 and EDU 255 are already in the major; for an Elementary base, neither is. A planner must compute the net, not add six courses blindly.
4. **"an extended student teaching assignment" (p. 91) is unquantified.** EDU 458 is fourteen weeks and 4 units, identical to EDU 455/456/459 (p. 98), so nothing in the course descriptions is "extended". Either EDU 458's description or p. 91 is wrong.
5. **The program has a non-licensure use**: completing the coursework in place of an Elementary Education minor without taking EDU 458 or the Praxis exam (p. 92). This is a genuine, catalogue-stated alternative outcome and a planner should offer it to Elementary majors as a cheaper route than a 5-6 course minor.
6. **Page 91 requires a content-area major for all candidates; page 92 requires only a base preparation.** For an Elementary candidate, p. 92's reading means no content major is needed — which is the whole point of the minor waiver. The two pages conflict.
7. **EDU 206 and EDU 207 are the only two courses the catalogue bars before EPP admission** (p. 92), making this program impossible to sample.

---

## Program 7

### name
Dual License option in Mild Intervention (P-12) — Secondary Education Certification

### type
track

### pages
93-94

### verbatim
- "Dual License option in Mild Intervention (P-12). Secondary Education Certification: Admission to the Educator Preparation Program required. Education courses: 203; 221; 231; 314; 315; 33X; PSY 111; PSY 244 plus Mild Intervention courses: EDU 206; 207; 252; 254; 255; 256. The elective EDU 458 (Integrated Student Teaching) will also be required." (pp. 93-94)

### requirements

1. `all of: EDU 203` — unit_value 0.5 — status **exact**
2. `all of: EDU 221, EDU 231` — unit_value 2 — status **exact**
3. `all of: EDU 314, EDU 315` — unit_value 2 — status **exact**
4. `1 of: EDU 332, EDU 333, EDU 334, EDU 335, EDU 336, EDU 337, EDU 338` — unit_value 1 — status **ambiguous** (the "33X" wildcard again; see Program 3 Ambiguity A7)
5. `all of: PSY 111` — unit_value 1 — status **exact**
6. `all of: PSY 244` — unit_value 1 — status **exact** — **note: no PSY 247 alternative here, unlike the Secondary Education major (p. 93)**
7. `all of: EDU 206, EDU 207, EDU 252, EDU 254, EDU 255, EDU 256` — unit_value 5.0 — status **exact** [D11]
8. `all of: EDU 458` — unit_value 4 — status **exact**
9. `all of: an approved content-area major` — unit_value unknown — status **external** (implied by "Secondary Education Certification"; not restated here)
10. `external: admission to the EPP; Decision Points 1-3; Praxis content and special education exams; literacy endorsement` — unit_value 0 — status **external**

**No total is stated.**

### alternatives

**Line 4 — 7 alternatives**, as in Program 3 line 5.
**Line 6 — none.** PSY 244 only.
**All other lines — no alternatives.**

### ambiguities

**A14 — Does this list REPLACE the Secondary Education major's list, or sit on top of it?**
- This program's list is: 203, 221, 231, 314, 315, 33X, PSY 111, PSY 244, plus the six Mild Intervention courses, plus EDU 458.
- The Secondary Education major's list (p. 93) is: 203, 221, 226, 231, 241, 252, 255, 314, 315, 33X, 403, 461, plus PSY 111 and PSY 244/247.
- **The Dual License list omits EDU 226, EDU 241, EDU 403 and EDU 461** — including EDU 461, which is the senior culminating experience, and EDU 403, which the Secondary major requires.
- Reading 1: this list **replaces** the Secondary major's list. It is headed "Education courses:" in exactly the same form as the major sentences and ends with its own additional-elective clause, which is the format of a complete, self-contained requirement statement. On this reading a Dual License candidate takes 11.5 units of EDU/PSY plus EDU 458.
- Reading 2: it is an **addendum** to the Secondary Education major, naming only the courses relevant to the dual licence and assuming the major's full list. On this reading EDU 226, 241, 403 and 461 are still required, and the real total is the major's 13 plus the Mild Intervention courses.
- Reading 3: it is a **third, independent pathway** — neither the Secondary major nor an addendum — and a student on it earns a licence without the Secondary Education major.
- **Judged correct: Reading 2 (additive).** The p. 92 sentence "Five courses are required in addition to an Elementary or a Secondary base preparation" and "This is not a 'stand-alone' program but accompanies one of the other teacher preparation programs" (p. 92) put the Mild Intervention courses on top of the full Secondary major. Reading 1 would also leave the pathway with no senior culminating experience, which p. 8 makes compulsory. [D12]
- **Settled by the catalogue (rechecked Dec 21, 2026): Reading B.** The text describes courses added to a base preparation and nowhere waives the base courses the shorter list omits. (Earlier two readings: Reading A: the Dual License list is the full Secondary requirement (no EDU 226, 241, 403, 461), not supported. Reading B:) [V-Q034] the six Mild Intervention courses are added on top of a full Secondary base preparation, so 226, 241, 403, 461 stay required. Evidence: p.93: "Dual License option ... Education courses: 203; 221; 231; 314; 315; 33X; PSY 111; PSY 244 plus Mild Intervention courses"; p.92: "Five courses are required in addition to an Elementary or a Secondary base preparation"; p.92: "This is not a 'stand-alone' program but accompanies one of the other teacher preparation programs." [Q034]

**A15 — Why does this list require PSY 244 with no PSY 247 alternative?**
- The Secondary Education major allows "PSY 244 **or** PSY 247" (p. 93); the Elementary major allows "PSY 244 or PSY 247" (p. 92); the Education Studies major allows "PSY 244 or PSY 247" (p. 94). **Only this pathway names PSY 244 alone**, as does p. 92's secondary certification paragraph.
- Reading 1: PSY 244 specifically is required for mild-interventions licensure, probably because it is the developmental or exceptional-learner course.
- Reading 2: the "or PSY 247" was dropped by accident, as it was on p. 92.
- **Judged: unresolvable from the text.** Two of the five places that name PSY 244 omit the alternative. `ambiguous`.
- **No open question (checked Dec 21, 2026): the earlier doubt was the card writer's guess, not catalogue text.** The text names PSY 244 alone, in both the certification paragraph and the Dual License list; the doubt rests only on the writer suspecting an accidental omission of PSY 247. Plan: PSY 244. Evidence: p.93: "Education courses: 203; 221; 231; 314; 315; 33X; PSY 111; PSY 244 plus Mild Intervention courses"; p.92: "certification requirements, including PSY 111, PSY 244" [Q035]

### expected_planner_output

**exact set of course units required, counted** (table shows Ambiguity A14 Reading 1; the supported Reading 2 adds the rows below it) [D12]

| # | Requirement | Units |
|---|---|---|
| 1 | EDU 203 | 0.5 |
| 2 | EDU 221, EDU 231 | 2 |
| 3 | EDU 314, EDU 315 | 2 |
| 4 | one of EDU 332-338 | 1 |
| 5 | PSY 111 | 1 |
| 6 | PSY 244 | 1 |
| 7 | EDU 206 (0.5), 207 (0.5), 252, 254, 255, 256 | 5.0 [G16] |
| 8 | EDU 458 | 4 |
| — | **total** | **16.5** [G16] |
| 9 | content-area major (outside) | unknown |

Under Reading 2 (addendum to the Secondary major, the supported reading), add EDU 226 (1), EDU 241 (1), EDU 403 (0.5) and EDU 461 (1) = **19.5 units**. [D12] [G16]

**catalogue_total**
**None stated.** Like the Engineering BS, this program gives no total.

**derived_total**
**19.5 units** under Reading 2 (supported); 16.5 units under Reading 1. [D12] [G16]

**total_matches**
No comparison possible. **The 3.0-unit spread between the two readings is the largest unresolved quantity in the Education section.**

**cognates**
PSY 111 and PSY 244 — 2 units, not labelled cognates here (unlike the Secondary major sentence, which separates them under "Cognate courses:"). In this sentence they are run together with the EDU courses under "Education courses:", which is itself a drafting inconsistency.

**core_overlap** (only where the catalogue states it)
- EDU 221 — HS and W2 (p. 95; listed pp. 34, 46)
- EDU 252 — S (p. 95; listed p. 44)
- EDU 314 — W2 (p. 97; listed p. 46)
- EDU 315 — S (p. 97; listed p. 44)
- EDU 332, 333, 335, 336, 337 — S (pp. 97-98; listed p. 44)
- PSY 111 — HS (p. 36)
- **Not in any Core list:** EDU 203, EDU 231, EDU 206, EDU 207, EDU 254, EDU 255, EDU 256, EDU 458, PSY 244
- Under Reading 1 the pathway supplies both HS units (EDU 221 + PSY 111), W2, and S — and **nothing** toward LA (2), PP, RP, WL (2), SM/SL (3), W1, CP, QL or HW: about eleven units, to be met by the content major and electives.

**free_electives**
35 − 19.5 = **15.5 units** under Reading 2 (supported); 18.5 under Reading 1. [D12] [G16] Both are **upper bounds before the content-area major**, which is required and unquantified. With a typical 11-13 unit content major, free electives fall to **2.5-7.5 units** [G16] against roughly eleven units of uncovered Core. **Likely does not fit in 35 units** without Core double-counting.

**blocking_conditions**
- Admission to the EPP required (p. 93).
- EDU 206 and EDU 207 both require EDU 203 and EPP admission, and are the two courses barred before admission (pp. 92, 94-95).
- EDU 314 and EDU 315 require admission to the Program (p. 97); EDU 332/333/335/336/337/338 require EDU 315 (pp. 97-98).
- EDU 458 prereq "3.0 Major GPA and permission of instructor"; Pass/Fail; 4 units; fourteen weeks (p. 98).
- **If Reading 2 is right, EDU 403 must be taken in conjunction with EDU 458** (p. 98), adding 0.5 units to the student-teaching term and triggering the over-4.50-unit tuition rule (p. 14).
- "Secondary candidates seeking mild interventions licensure must complete the science of reading courses and achieve a literacy endorsement beginning July 1, 2025." (p. 92) — applies to this pathway and is `unnamed`.
- Decision Points 1-3, including the 3.0 major GPA and all Praxis exams (p. 93).
- Two-major limit (p. 8) and the BS prohibition (p. 8) apply via the content-area major.

### notes_for_reviewer
1. **This list supplements the Secondary Education major's list** ("in addition to ... a Secondary base preparation", p. 92), so EDU 226, EDU 241, EDU 403 and EDU 461 — 3.0 units, including the **senior culminating experience** — stay required. See Ambiguity A14. [D12]
2. **Under Reading 1 the pathway would have no culminating experience**, which graduation requirement 5 (p. 8) makes compulsory; this agrees with the p. 92 wording that the additive Reading 2 is right. [D12]
3. **Under Reading 1 the pathway drops EDU 241 The Science of Reading**, the course a secondary mild-interventions candidate most plainly needs for the literacy endorsement (p. 92). Internal tension.
4. **PSY 247 is not offered as an alternative here** but is everywhere else. See Ambiguity A15.
5. **No total is stated.** Compare every major in the section except the Engineering BS.
6. **"33X" appears again** without a content-area mapping (Program 3, Ambiguity A7).
7. **The program's name conflates two things**: "Dual License option in Mild Intervention (P-12)" and "Secondary Education Certification" are printed as one heading with a full stop between them (p. 93). A planner must not treat them as two separate programs, nor assume the heading is a complete program name.

---

## Program 8

### name
Education Studies

### type
major-BA

### pages
94

### verbatim
- "Education Studies. The Education Studies Major is an interdisciplinary major designed for those who would like to apply educational theory in a manner outside the K-12 classroom setting. This major provides a background in education paired with concentrated coursework in social justice, learning or policy." (p. 94)
- "This major and/or minor in Educational Studies does not lead to certification and/or obtaining a K-12 teaching credential. Admittance to the Education program is not required." (p. 94)
- "Major: Education courses: 221; 231; 252; 330; 461. Must Select one of the Three Themes:" (p. 94)
- "Social Justice: EDU 240; SOC 164; SOC 228; SOC 318.*" (p. 94)
- "Learning: EDU 240; EDU 226; PSY 162; PSY 231, PSY 233, or PSY 347*" (p. 94)
- "Policy: EDU 254; PLS 161; PLS 213; one additional PLS course at the 200 level or above.*" (p. 94)
- "*We encourage students to petition SAAC with other courses that relate to these themes." (p. 94)
- "Cognate courses: PSY 11; PSY 244 or PSY 247. Total of 11 units." (p. 94)
- "The introductory courses parallel the elementary education and secondary education majors so students can have flexibility between the certification and educational studies pathways up to the time of admission into the program." (p. 94)

### requirements

1. `all of: EDU 221, EDU 231, EDU 252, EDU 330, EDU 461` — unit_value 5 — status **exact**
2. `sequence (choose 1): EDU 240+SOC 164+SOC 228+SOC 318 | EDU 240+EDU 226+PSY 162+(PSY 231 or PSY 233 or PSY 347) | EDU 254+PLS 161+PLS 213+(one additional PLS course at the 200 level or above)` — unit_value 4 — status **exact**, with an attached `open` petition branch
3. `all of: PSY 111 (printed as "PSY 11")` — unit_value 1 — status **ambiguous** (see A16) — cognate
4. `1 of: PSY 244, PSY 247` — unit_value 1 — status **exact** — cognate

### alternatives

**Line 2 — three themes, fully expanded. Each is a fixed set of four units.**

**Theme A — Social Justice (4 units, no internal choice):**
- EDU 240 Children's Literature
- SOC 164 Introduction to Sociology
- SOC 228 (title not given in this section)
- SOC 318 Race and Ethnic Relations

**Theme B — Learning (4 units, one internal choice of 3):**
- EDU 240 Children's Literature
- EDU 226 Educational Technology
- PSY 162 Neuropsychology
- one of: PSY 231 | PSY 233 | PSY 347 — **3 alternatives**, fully expanded

**Theme C — Policy (4 units, one open-ended internal choice):**
- EDU 254 Special Education Law & Policy
- PLS 161 Democracy
- PLS 213 (title not given in this section)
- **`unnamed`: "one additional PLS course at the 200 level or above"** — the catalogue names no PLS courses, so a planner cannot enumerate this. At least PLS 213 is excluded, being already required.

**Total distinct ways to satisfy line 2 as printed: 1 (Theme A) + 3 (Theme B) + N (Theme C, where N is the number of PLS courses at 200+ other than PLS 213).**

**Open alternative attached to all three themes:** "*We encourage students to petition SAAC with other courses that relate to these themes." (p. 94) — type **`open`**, status **external**. The asterisk is attached to all three theme lines. This is the only explicitly open-ended requirement in the Education section besides the Elementary Education history cognate.

**Line 4 — 2 alternatives:** PSY 244; PSY 247.

### ambiguities

**A16 — "PSY 11" is not a course code.**
- The text: "Cognate courses: **PSY 11**; PSY 244 or PSY 247." (p. 94)
- Reading 1: PSY 111 Basic Principles of Psychology, the course required as a cognate by both the Elementary (p. 92) and Secondary (p. 93) majors and the Education Studies **minor** on the very same page (p. 94: "PSY 111"). A dropped digit.
- Reading 2: a genuine PSY 11 course.
- **Judged correct: Reading 1.** The decisive evidence is the minor's requirement sentence six lines below on the same page, which writes "**PSY 111**", and the fact that all Hanover course codes in the catalogue are three digits.
- **Settled by the catalogue (checked Dec 21, 2026):** "PSY 11" is a dropped digit for PSY 111 (no PSY 11 exists; the minor on the same page writes PSY 111; the stated 11-unit total needs two cognates). Evidence: p.94: "Cognate courses: PSY 11; PSY 244 or PSY 247. Total of 11 units."; p.94: "Minor: EDU 221; EDU 231; EDU 252; PSY 111; PSY 244; and SOC 164." [Q036]

**A17 — Does the petition branch expand the themes or replace courses within them?**
- "*We encourage students to petition SAAC with other courses that relate to these themes." (p. 94)
- Reading 1: a student may petition to substitute a course within a theme — e.g. a different sociology course for SOC 228.
- Reading 2: a student may petition to add a fourth theme or to build their own.
- Reading 3: the sentence is advisory encouragement with no force; the themes are closed.
- **Judged correct: Reading 1.** The decisive words are "other courses **that relate to these themes**" — the themes are presupposed and the substitution is within them.
- **Department question (checked Dec 21, 2026):** How often does SAAC approve petitions to substitute other courses within an Education Studies theme, and can more than one course in a theme be replaced? Evidence: p.94: "*We encourage students to petition SAAC with other courses that relate to these themes." [Q037]

**A18 — Is EDU 461 an appropriate culminating experience for this major?**
- EDU 461's description: "A comprehensive analysis of advanced reading methods and diagnostic strategies for assessing reading at the elementary level. Senior culminating experience. Prerequisite: senior major status." (p. 98)
- Reading 1: yes — it is the department's one capstone course and all three education majors use it.
- Reading 2: the description is written for Elementary Education and is a poor fit for a major whose stated purpose is "to apply educational theory in a manner **outside the K-12 classroom setting**" (p. 94). A student on the Policy theme would be writing about elementary reading diagnosis.
- **Judged correct: Reading 1 on the text** — EDU 461 is listed in the major and labels itself the culminating experience. But Reading 2 identifies a real mismatch between a required course's content and the major's stated purpose, and a planner should surface it rather than hide it.
- **Settled by the catalogue (checked Dec 21, 2026):** EDU 461 is the required capstone of the Education Studies major; the catalogue offers no alternative. The content mismatch is the writer's opinion, not a catalogue ambiguity. Evidence: p.94: "Major: Education courses: 221; 231; 252; 330; 461."; p.98: EDU 461 "Senior culminating experience. Prerequisite: senior major status." [Q038]

### expected_planner_output

**exact set of course units required, counted**

| # | Requirement | Units |
|---|---|---|
| 1 | EDU 221, 231, 252, 330, 461 | 5 |
| 2 | one theme (Social Justice, Learning or Policy) | 4 |
| — | **major subtotal** | **9** |
| 3 | cognate: PSY 111 | 1 |
| 4 | cognate: PSY 244 or PSY 247 | 1 |
| — | **total** | **11** |

**catalogue_total**
"Total of 11 units." (p. 94)

**derived_total**
5 + 4 + 2 = **11 units**.

**total_matches**
**Yes.** Education Studies reconciles exactly, provided every listed course is 1.00 unit — and none of the five core EDU courses (221, 231, 252, 330, 461) has a fractional value, unlike the Elementary and Secondary majors, which both include EDU 203 (0.5) and EDU 403 (0.5). **This is the only Education major with no half-unit courses, which is probably why its arithmetic works.**

**cognates**
PSY 111 (printed "PSY 11") and PSY 244 or PSY 247 — 2 units, stated as cognates.
Required from outside the EDU prefix but counted **inside** the 9: the whole of the chosen theme except EDU 240/EDU 226/EDU 254 — that is, 3 of the 4 theme units for Themes A and C, and 2 of 4 for Theme B. **Theme A and Theme C are 75% non-EDU.**

**core_overlap** (only where the catalogue states it)
- EDU 221 — HS and W2 (p. 95; listed pp. 34, 46)
- EDU 252 — S (p. 95; listed p. 44)
- EDU 226 (Theme B) — S (p. 95; listed p. 44)
- PSY 111 — HS (p. 36)
- SOC 164 (Theme A) — listed under HS (p. 36)
- SOC 318 (Theme A) — listed under CP (p. 50)
- PLS 161 (Theme C) — listed under HS (p. 36)
- PSY 162 (Theme B) — listed under SL (p. 40)
- **Not in any Core list:** EDU 231, EDU 240, EDU 330, EDU 461, EDU 254, SOC 228, PLS 213, PSY 231, PSY 233, PSY 347, PSY 244, PSY 247
- **Theme choice changes Core coverage materially:**
  - Theme A adds HS (SOC 164) and **CP** (SOC 318) — CP is otherwise uncovered by any Education program.
  - Theme B adds S (EDU 226, redundant with EDU 252) and **SL** (PSY 162) — the only SL course any Education Studies theme supplies.
  - Theme C adds HS (PLS 161) and nothing else stated.
  - **HS requires "2 units in different disciplines" (p. 29).** EDU 221 and PSY 111 already supply two disciplines, so the theme's HS course is redundant.
- Uncovered after Theme A: LA (2), PP, RP, WL (2), SM/SL (3), W1, QL, HW — about 11 units. After Theme B: the same, less one SL. After Theme C: the same plus CP.

**free_electives**
35 − 11 = **24 units**, an **upper bound**, and the largest free-elective allowance of any program in the assigned sections apart from the minors. Against it sits roughly 10-11 units of uncovered Core, leaving about **13-14 genuinely free units**. This is a genuinely spacious major — and **it requires no second major and no minor**, unlike Elementary and Secondary Education.
Flagged as an upper bound because Core double-counting is undetermined and Theme C's fourth PLS course is unenumerated.

**blocking_conditions**
- **"Admittance to the Education program is not required." (p. 94)** — the one Education program with no EPP admission gate, no Decision Points, no Praxis exams and no 3.0 GPA floor. The college's ordinary 2.00 major GPA applies (p. 8).
- EDU 226 (Theme B) prereq EDU 221 (p. 95) — satisfied inside the major.
- **EDU 330 prereq "EDU 221 and permission of instructor"; "Course work is done in conjunction with EDU 315."** (p. 97) — **EDU 315 is not required by this major.** EDU 315 in turn requires "Admission to the Program" (p. 97), which this major explicitly does not require. **A required course has a co-requisite that the major does not provide and that is gated behind an admission this major does not demand.** See note 1.
- EDU 461 prereq "senior major status" (p. 98).
- EDU 254 (Theme C) — no prerequisite stated (p. 95).
- Theme C's "one additional PLS course at the 200 level or above" — prerequisites unknown, PLS courses not defined in this section. `external`.
- SAAC petition route for theme substitutions (p. 94) — `external`.
- Field experience and background check apply to EDU courses generally (p. 91); EDU 330 requires "Field work" (p. 97).
- Two-major limit (p. 8); 50% of major at Hanover (p. 8).

### notes_for_reviewer
1. **EDU 330 is required by this major and must be taken "in conjunction with EDU 315" (p. 97), which this major does not require and which is gated behind EPP admission that this major explicitly does not require** ("Admittance to the Education program is not required", p. 94). **This is a structural contradiction: a required course cannot be taken.** It is the same class of defect as EDU 403's student-teaching co-requisite in the Elementary and Secondary majors, but worse, because here the gating course is not even an option. A planner must flag EDU 330 as blocked pending clarification.
2. **"PSY 11" is a typo for PSY 111** (p. 94), confirmed by the minor sentence on the same page. See Ambiguity A16.
3. **Theme C's fourth course is unenumerated** — "one additional PLS course at the 200 level or above" (p. 94) with no PLS course list in this section. `unnamed`.
4. **The petition clause is genuinely open** (p. 94) and must be recorded as an `open` alternative, not collapsed into the named lists.
5. **EDU 461's description does not match this major's purpose** (p. 98 vs p. 94). See Ambiguity A18. EDU 471 Senior Thesis exists (p. 98) and is listed in no program at all.
6. **"Education Studies" and "Educational Studies" are both used on page 94** — "The Education Studies Major" and "This major and/or minor in **Educational** Studies". A planner matching program names will miss one form.
7. **Neither "education studies" nor "educational studies" is on the catalogue's list of minors (pp. 11-12)**, yet a minor is defined on p. 94. See Program 9 note 1.
8. **"Education (elementary, secondary, and studies)" on the majors list (p. 9)** is the only place the Education Studies major appears in the catalogue's front matter, bundled into one parenthetical with two other majors.
9. **Theme choice has large Core consequences** — only Theme A supplies CP, only Theme B supplies SL. The catalogue presents the themes as equivalent and says nothing about this.

---

## Program 9

### name
Education Studies

### type
minor

### pages
94

### verbatim
- "Minor: EDU 221; EDU 231; EDU 252; PSY 111; PSY 244; and SOC 164. Total of 6 minor courses" (p. 94)
- "A minor in educational studies is also available consisting of a cluster of Education coursework that could provide a background in educational theory to support major coursework." (p. 94)
- "This major and/or minor in Educational Studies does not lead to certification and/or obtaining a K-12 teaching credential. Admittance to the Education program is not required." (p. 94)

### requirements

1. `all of: EDU 221, EDU 231, EDU 252` — unit_value 3 — status **exact**
2. `all of: PSY 111` — unit_value 1 — status **exact**
3. `all of: PSY 244` — unit_value 1 — status **exact** — **no PSY 247 alternative, unlike the major on the same page**
4. `all of: SOC 164` — unit_value 1 — status **exact**

### alternatives
**None.** This is the only program in the six assigned sections with **no alternatives of any kind** — six named courses, no choices, no substitutions, no petition clause. Type `open`: none.

### ambiguities

**A19 — The minor requires PSY 244 with no PSY 247 alternative, while the major one paragraph above allows either.**
- Reading 1: deliberate. The minor is a fixed six-course cluster and the drafters chose one psychology course.
- Reading 2: an omission, as in Program 7 and on p. 92.
- **Judged: unresolvable.** The decisive observation is that **three of the five places naming PSY 244 offer PSY 247 as an alternative and two do not** (p. 92's certification paragraph, p. 93-94's Dual License list, and this minor are the exceptions — in fact two of three exceptions). There is no pattern that explains which.
- **No open question (checked Dec 21, 2026): the earlier doubt was the card writer's guess, not catalogue text.** The minor sentence names PSY 244 alone; nothing in it offers PSY 247. The doubt is the writer suspecting an omission by comparison with the major. Plan: PSY 244. Evidence: p.94: "Minor: EDU 221; EDU 231; EDU 252; PSY 111; PSY 244; and SOC 164. Total of 6 minor courses" [Q039]

**A20 — Is the minor described as "a cluster of Education coursework" when half of it is not Education coursework?**
- The narrative says the minor consists "of a cluster of Education coursework" (p. 94); the requirement sentence names three EDU courses, two PSY courses and one SOC course.
- Reading 1: "Education coursework" means coursework about education, regardless of prefix.
- Reading 2: the narrative is loose and the requirement sentence governs.
- **Judged correct: Reading 2** for planning — the requirement sentence is explicit. Reading 1 is recorded because a planner that filters by EDU prefix will show the minor as half-complete when it is three courses short.
- **Settled by the catalogue (checked Dec 21, 2026):** The requirement sentence governs: EDU 221, 231, 252, PSY 111, PSY 244, SOC 164. The narrative word "Education coursework" does not change it. Evidence: p.94: "Minor: EDU 221; EDU 231; EDU 252; PSY 111; PSY 244; and SOC 164. Total of 6 minor courses"; p.94: "consisting of a cluster of Education coursework" [Q040]

### expected_planner_output

**exact set of course units required, counted**

| # | Requirement | Units |
|---|---|---|
| 1 | EDU 221, EDU 231, EDU 252 | 3 |
| 2 | PSY 111 | 1 |
| 3 | PSY 244 | 1 |
| 4 | SOC 164 | 1 |
| — | **total** | **6** |

**catalogue_total**
"Total of 6 minor courses" (p. 94) — note the sentence ends without a full stop.

**derived_total**
**6 units**, six courses, all 1.00 unit (none of the six has a fractional value stated).

**total_matches**
**Yes.** Exact.

**cognates**
None labelled. But **three of the six courses are outside the EDU prefix** (PSY 111, PSY 244, SOC 164) and the minor is not called interdisciplinary. The college's minor GPA rule — "including all courses in the department of the minor and any required cognate courses" (p. 12) — has no clear application: there is no single department of the minor, and the three non-EDU courses are not called cognates.

**core_overlap** (only where the catalogue states it)
- EDU 221 — "Partially satisfies HS Knowledge in the Hanover Core. Satisfies W2 Skills in the Hanover Core." (p. 95); listed under HS (p. 34) and W2 (p. 46)
- EDU 252 — "Satisfies S Skills in the Hanover Core. Satisfies the S ACE." (p. 95); listed under S (p. 44)
- PSY 111 — listed under HS (p. 36)
- SOC 164 — listed under HS (p. 36)
- **Not in any Core list:** EDU 231, PSY 244
- **Core yield is unusually high for a six-course minor:** it fills both HS units (EDU 221 and PSY 111 or SOC 164 — three HS courses across three different disciplines, so the "different disciplines" condition on p. 29 is comfortably met and one HS course is redundant), W2, and S. That is **four Core slots from six courses**.

**free_electives**
35 − 6 = **29 units**, an **upper bound**, and in practice higher than that because four of the six courses are stated to satisfy Core slots. For a student who needed HS, W2 and S anyway, the **marginal** cost of this minor is as low as two units (EDU 231 and PSY 244). This is the cheapest program in the six assigned sections.

**blocking_conditions**
- **"Admittance to the Education program is not required." (p. 94)** — no EPP gate.
- EDU 221 is the gateway course (p. 95) and carries "A one-time data and assessment software purchase required for students planning to pursue an education major or certification" and "Field experience required" (p. 95). **For a minor that leads to no certification, the software purchase is stated to apply only to students "planning to pursue an education major or certification"**, so a minor may be exempt — but p. 91 says "**All pathways** require the one-time purchase of the Experiential Learning Cloud (ELC) student data and assessment software". The two sentences conflict for a minor. `external`.
- EDU 252 "No Prerequisite" (p. 95). EDU 231 — no prerequisite stated (p. 95).
- Field experience and background check (p. 91) apply to EDU 221 and potentially EDU 231.
- "A student may not elect a minor in the discipline in which he or she is majoring." (p. 12) — **bars Elementary Education, Secondary Education and Education Studies majors**, which is significant because the Elementary Education major **requires** an additional minor (p. 93) and this is the one minor it cannot use.
- Minimum 2.00 GPA in the minor (p. 12); 50% at Hanover (p. 11); declared before graduation (p. 12).
- Overlap: "At least ... 3 courses for a minor must be unique" (p. 11) — with six courses, at most 3 may be shared. **A Secondary Education major shares EDU 221, EDU 231, EDU 252 and PSY 111 and PSY 244 — five of six — so the combination is blocked**, but it is blocked anyway by the same-discipline rule.

### notes_for_reviewer
1. **"Educational studies" is not on the catalogue's list of minors (pp. 11-12).** That list has 44 entries and includes neither "education" nor "education studies" nor "educational studies", yet p. 94 defines the minor and the narrative says "A minor in educational studies is also available". **A planner driven by the pp. 11-12 list will not offer this minor; one driven by p. 94 will offer a minor the front matter does not recognise.** The same gap exists for data science (no minor on pp. 11-12, none defined) and engineering (no minor on pp. 11-12, none defined and explicitly refused at p. 99) — but those are consistent. **Education studies is the only case where the two parts of the catalogue disagree.**
2. **The minor is 50% non-EDU courses** but is described as "a cluster of Education coursework" (p. 94). See Ambiguity A20.
3. **No PSY 247 alternative** (p. 94), unlike the major on the same page. See Ambiguity A19.
4. **The minor GPA rule has no department to attach to** — the same problem as the Creative Writing minor (see `creative-writing.md` note 7).
5. **An Elementary Education major cannot use this minor** to satisfy its required "additional approved liberal arts area" minor (p. 93), because "A student may not elect a minor in the discipline in which he or she is majoring" (p. 12). Worth stating explicitly, since the course overlap would otherwise make it the obvious cheap choice.
6. **The requirement sentence ends without a full stop** (p. 94): "Total of 6 minor courses". Cosmetic; flagged for string matching.
7. **This minor is the cheapest Core-efficient program in the assigned sections** — four Core slots from six courses — and a planner should surface that, since nothing in the catalogue points it out.

---

## Section-level notes for the reviewer

1. **Three of the nine Education programs state no total** (Programs 2, 4, 5, 6 and 7 — five, in fact, state no unit total; only Programs 1, 3, 8 and 9 do). Of the four that state one, all reconcile on the grand total; **Program 1's subtotal "15 units in major" is 0.5 low** (the courses sum to 15.5, + 1 = 16.5). [D10]
2. **Three distinct course codes are cited that do not exist:** "MAT 213" (p. 93; the course is EDU 213, p. 95), "EDU 340" (p. 98, as EDU 440's prerequisite), and "PSY 11" (p. 94; the course is PSY 111). A fourth, "33X" (pp. 93, 94), is a deliberate wildcard rather than an error.
3. **EDU 471 Senior Thesis (p. 98) is listed in no program's requirements.** It exists with a title and nothing else.
4. **EDU 338, EDU 440, EDU 457 and EDU 499 are likewise absent from every requirement list except, for EDU 499, p. 92's certification paragraph** — and EDU 338 is one of the seven courses the "33X" wildcard must denote.
5. **EDU 403's co-requisite on student teaching (p. 98) blocks any Education major who does not pursue certification**, and EDU 330's co-requisite on EDU 315 (p. 97) blocks every Education Studies major. Two of the three Education majors therefore contain a required course that cannot be taken as the catalogue stands. This is the single most important class of defect for a course planner in this section, because it is invisible to any check that reads only the requirement sentences.
6. **The Decision Point system imposes a 3.0 major GPA (p. 93), above the college's 2.00 (p. 8)**, plus three interviews and at least three Praxis exams, none of which is a course. Any planner that models only courses will understate what an education student must do.
7. **Fourteen-week student-teaching courses worth 4 units (EDU 455, 456, 458, 459, p. 98) do not fit a 13-week Fall or Winter term (p. 7)**, and paired with EDU 403 they put 4.5 units in one term, above the 4.50 threshold at which "additional tuition charges" apply (p. 14).

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| BIO 161 | This class is open only to first-year students. | 1 unit (default, p.54) | 66 |
| BIO 165 | Not open to students with prior credit in Bio 161 or equivalent. | 1 unit (default, p.54) | 66 |
| ECO 223 | Prerequisites: Eco 113 or Eco 114 or Eco 161. | 1 unit (default, p.54) | 89 |
| ECO 471 | Prerequisites: 213, 214, and 321. | 1 unit (default, p.54) | 90 |
| EDU 100 | no course entry in the 2026-27 catalogue | | |
| EDU 172 | none printed | 1 unit (default, p.54) | 94 |
| EDU 203 | none printed | 0.50 unit (stated) | 94 |
| EDU 206 | Prerequisites: 203 and admission to the EPP. 0.50 unit. | 0.50 unit (stated) | 94 |
| EDU 207 | Prerequisites: 203 and admission to the EPP. 0.50 unit. | 0.50 unit (stated) | 94 |
| EDU 213 | Prerequisite Mat 212. | 1 unit (default, p.54) | 95 |
| EDU 221 | none printed | 1 unit (default, p.54) | 95 |
| EDU 226 | Prerequisite: EDU 221. | 1 unit (default, p.54) | 95 |
| EDU 231 | none printed | 1 unit (default, p.54) | 95 |
| EDU 240 | none printed | 1 unit (default, p.54) | 95 |
| EDU 241 | none printed | 1 unit (default, p.54) | 95 |
| EDU 252 | No Prerequisite. | 1 unit (default, p.54) | 95 |
| EDU 254 | none printed | 1 unit (default, p.54) | 95 |
| EDU 255 | none printed | 1 unit (default, p.54) | 95 |
| EDU 256 | none printed | 1 unit (default, p.54) | 95 |
| EDU 302 | Prerequisite: Admission to the Program. | 1 unit (default, p.54) | 96 |
| EDU 304 | Prerequisite: admission to the Program. | 1 unit (default, p.54) | 96 |
| EDU 305 | Prerequisite: admission to the program. | 1 unit (default, p.54) | 96 |
| EDU 308 | none printed | 0.50 unit (stated) | 96 |
| EDU 310 | none printed | 1 unit (default, p.54) | 96 |
| EDU 312 | none printed | 1 unit (default, p.54) | 96 |
| EDU 314 | Prerequisite: Admission to the Program. | 1 unit (default, p.54) | 96 |
| EDU 315 | Prerequisite: Admission to the Program. | 1 unit (default, p.54) | 96 |
| EDU 330 | Clinical field experiences in the local schools will be designed to provide students with a broad overview of the educational system exploring and comparing the educational context at the elementary, junior high or high school levels. Prerequisite: EDU 221 and permission of instructor. | 1 unit (default, p.54) | 97 |
| EDU 331 | no course entry in the 2026-27 catalogue | | |
| EDU 332 | Prerequisite: EDU 315. | 1 unit (default, p.54) | 97 |
| EDU 333 | Prerequisite: 315. | 1 unit (default, p.54) | 97 |
| EDU 334 | Prerequisite: Admission to the EPP required. | 1 unit (default, p.54) | 97 |
| EDU 335 | Prerequisite: 315. | 1 unit (default, p.54) | 97 |
| EDU 336 | Prerequisite: 315. | 1 unit (default, p.54) | 97 |
| EDU 337 | Prerequisite: 315. | 1 unit (default, p.54) | 97 |
| EDU 338 | Prerequisite: 315. | 1 unit (default, p.54) | 97 |
| EDU 340 | no course entry in the 2026-27 catalogue | | |
| EDU 341 | Prerequisite: Admission to the EPP required. | 1 unit (default, p.54) | 97 |
| EDU 403 | Prerequisites: 3.0 Major GPA and permission of instructor. 0.50 unit. | 0.50 unit (stated) | 98 |
| EDU 440 | Prerequisite: EDU 340. | 1 unit (default, p.54) | 98 |
| EDU 455 | Prerequisites: 3.0 Major GPA and permission of instructor. | 4 unit (stated) | 98 |
| EDU 456 | Prerequisites: 3.0 Major GPA and permission of instructor. | 4 unit (stated) | 98 |
| EDU 457 | none printed | 1 unit (default, p.54) | 98 |
| EDU 458 | Prerequisites: 3.0 Major GPA and permission of instructor. | 4 unit (stated) | 98 |
| EDU 459 | Prerequisites: 3.0 Major GPA and permission of instructor. | 4 unit (stated) | 98 |
| EDU 461 | Prerequisite: senior major status. | 1 unit (default, p.54) | 98 |
| EDU 471 | none printed | 1 unit (default, p.54) | 98 |
| EDU 499 | none printed | 1 unit (default, p.54) | 98 |
| HF 101 | none printed | 1 unit (default, p.54) | 124 |
| HF 105 | none printed | 0.50 unit (stated) | 124 |
| HIS 225 | Offered alternate years. | 1 unit (default, p.54) | 127 |
| HIS 226 | Offered alternate Spring Terms. | 1 unit (default, p.54) | 127 |
| HIS 227 | no course entry in the 2026-27 catalogue | | |
| HIS 228 | no course entry in the 2026-27 catalogue | | |
| HIS 229 | none printed | 1 unit (default, p.54) | 128 |
| HIS 230 | Offered alternate years. | 1 unit (default, p.54) | 128 |
| HIS 231 | Offered alternate years. | 1 unit (default, p.54) | 128 |
| HIS 232 | May be repeated for credit with the permission of the instructor. | 1 unit (default, p.54) | 128 |
| HIS 233 | no course entry in the 2026-27 catalogue | | |
| HIS 234 | May be repeated for credit with permission of instructor. | 1 unit (default, p.54) | 128 |
| HIS 330 | May be repeated for credit with permission of instructor. Offered alternate years. | 1 unit (default, p.54) | 130 |
| HIS 333 | Offered alternate years. | 1 unit (default, p.54) | 130 |
| HIS 334 | Offered alternate years. | 1 unit (default, p.54) | 130 |
| HIS 335 | Offered alternate years. | 1 unit (default, p.54) | 130 |
| HIS 336 | Offered alternate years. | 1 unit (default, p.54) | 130 |
| HIS 337 | Offered alternate years. | 1 unit (default, p.54) | 130 |
| MAT 212 | Prerequisite Partially satisfies the SM Knowledge in the Hanover Core. | 1 unit (default, p.54) | 139 |
| MAT 213 | no course entry in the 2026-27 catalogue | | |
| MAT 339 | Prerequisite: 121. | 1 unit (default, p.54) | 140 |
| PLS 161 | none printed | 1 unit (default, p.54) | 153 |
| PLS 213 | Prerequisite: a 100-level Political Science course except Pls 160. | 1 unit (default, p.54) | 154 |
| PSY 111 | none printed | 1 unit (default, p.54) | 157 |
| PSY 162 | Prerequisite: Any one of PSY111, BIO161, BIO165, KIP161 or permission of instructor. | 1 unit (default, p.54) | 157 |
| PSY 231 | Prerequisite: 111. | 1 unit (default, p.54) | 157 |
| PSY 233 | Addresses societal expectations for women and men, empirical research that supports or fails to support common beliefs about differences between the sexes, and the relationship between gender and many traditional issues in psychology (e.g., parenting, achievement and romantic relationships.) Prerequisite: Psy 111 or GndS 111. | 1 unit (default, p.54) | 158 |
| PSY 244 | Prerequisite: 111. | 1 unit (default, p.54) | 158 |
| PSY 247 | Prerequisite: 111. Not open to students with prior credit in PSY 244, PSY 202 or PSY 346. | 1 unit (default, p.54) | 158 |
| PSY 347 | Prerequisite: PSY 220 or other research methods course. | 1 unit (default, p.54) | 159 |
| SOC 164 | none printed | 1 unit (default, p.54) | 161 |
| SOC 228 | Prerequisite: SOC 164 or GNDS 111. | 1 unit (default, p.54) | 161 |
| SOC 318 | Prerequisite: Either SOC 164 or ANTH 162. | 1 unit (default, p.54) | 162 |
