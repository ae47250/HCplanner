# Derived Requirements — Computer Science
Source file: `/home/claude/review/sections/computer-science.txt` (SECTION header: "Computer Science (catalogue pages 83-87)")

**Scope note.** Page 83 of this file carries **Communication** course descriptions (COM 345 through COM 471) that belong to the Communication section; no Communication requirement statement appears here and none is claimed. Page 87 runs on into the **Creative Writing** and **Data Science** narratives; those programs are adjudicated in `creative-writing.md` and `data-science.md`. The Computer Science requirement text itself is on **page 84**.

**Programs found in this section: 3** — Computer Science major (BA), Computer Science major (BS), Computer Science minor.

---

## Program 1

### name
Computer Science

### type
major-BA

### pages
84 (requirement sentence); 84-87 (course descriptions, prerequisites, unit values)

### verbatim
- "Major - Bachelor of Arts: Computer Science courses – 220; 223; 231; 315; 321; 327 or 335; 340 or 345; 461; three additional computer science credits at or above the 200 level, with at least two at or above the 300 level." (p. 84)
- "Cognate course: MAT 243. Comprehensive evaluation (CS 497), with passing grade. Total of 11.5 major courses plus 1 cognate = 12.5 units." (p. 84)
- "CS 112 ... Does not count toward the major or minor." (p. 84)
- "CS 497 Major Comprehensive Evaluation - Prerequisite: 461. 0.50 unit." (p. 87)
- "CS 461 Senior Seminar ... Prerequisite: senior standing; computer science major; and 321." (p. 87)
- "By-pass credit opportunity: Students placed directly into CS 223, and who earn a grade of B or better for the course, will receive credit for CS 220 upon application to the Registrar." (p. 84)
- "Students planning to major in computer science should take both 220 and 223 by the end of their sophomore year." (p. 84)

### requirements

1. `all of: CS 220, CS 223, CS 231, CS 315, CS 321` — unit_value 5 — status **exact**
2. `1 of: CS 327, CS 335` — unit_value 1 — status **external** → in fact **undefined**; CS 335 does not exist in the catalogue (see note 1 and Ambiguity A1). Treated as `ambiguous`.
3. `1 of: CS 340, CS 345` — unit_value 1 — status **exact**
4. `all of: CS 461` — unit_value 1 — status **exact**
5. `3 units from CS at or above the 200 level, excluding courses counted at lines 1-4, with at least 2 units at or above the 300 level` — unit_value 3 — status **ambiguous** (see A2)
6. `all of: CS 497` — unit_value 0.5 — status **exact** (comprehensive evaluation, must be passed)
7. `all of: MAT 243` — unit_value 1 — status **exact** — cognate, counted outside the 11.5

### alternatives

**Line 2 — 2 alternatives as printed:**
- a. CS 327 Advanced Software Development (prereq 321)
- b. **CS 335 — no such course is defined anywhere in the catalogue.** The CS codes the catalogue defines are 112, 160, 220, 223, 229, 231, 233, 260, 263, 307, 315, 320, 321, 323, 325, 326, 327, 328, 340, 345, 357, 360, 362, 370, 408, 409, 461, 471, 497. There is no 335. Recorded as an alternative that **cannot be satisfied**.

**Line 3 — 2 alternatives:**
- a. CS 340 Computer Networks (prereq 223 and 231; "Offered alternate years")
- b. CS 345 Operating Systems (prereq 223 and 231; "Offered alternate years")

**Line 5 ("three additional computer science credits at or above the 200 level, with at least two at or above the 300 level") — fully expanded.**

Eligible at the 200 level (at most one of the three, since two must be 300+):
- CS 229 Data Wrangling and Management
- CS 233 Introduction to Robotics ("Offered alternate years")
- CS 260 Special Topics (`unnamed` — no unit value, no title)
- CS 263 Ethics of Computer Technology
- CS 328 Data Management and Web Services
- whichever of CS 340 / CS 345 was not used at line 3 — **no**: both are 300-level, so they fall in the next list
- whichever of CS 229 / CS 328 the student did not use (they are mutually exclusive: "Not open to students with prior credit in 328" / "Not opent to students with prior credit in 229", pp. 85-86)

Eligible at the 300 level or above (at least two of the three must come from here):
- CS 307 Directed Study (**0.50 unit**)
- CS 320 Topics in Software Development ("May be repeated for credit with permission of the instructor")
- CS 323 Mobile Application Development
- CS 325 Web Application Development
- CS 326 Functional Programming ("Offered alternate years")
- CS 327 Advanced Software Development, if not used at line 2
- CS 328 Data Management and Web Services — 300-level
- CS 340 Computer Networks, if not used at line 3
- CS 345 Operating Systems, if not used at line 3
- CS 357 Internship (`unnamed` unit value)
- CS 360 Special Topics (`unnamed`)
- CS 362 Foundations of Machine Learning
- CS 370 Directed Study (`unnamed` unit value)
- CS 408 + CS 409 Senior Thesis (0.50 + 0.50; "Must complete CS 409 to satisfy major requirement", p. 87)
- CS 471 Senior Thesis

Explicitly **excluded**: CS 112 ("Does not count toward the major or minor", p. 84).
Type `open`: none stated — the catalogue gives no petition clause for CS electives.

**Line 7 (cognate) — 1 alternative only:** MAT 243 Discrete Mathematics I.

### ambiguities

**A1 — "327 or 335" names a course that does not exist.**
- Reading 1: **CS 335 is a typographical error.** The plausible intended codes are CS 325 Web Application Development (digit transposition) or CS 328 Data Management and Web Services. CS 325 is the better candidate because the BS major pairs "**323 or 325**" (p. 84) as a parallel choice and lists 327 separately, suggesting the BA was meant to offer a web/mobile alternative to 327.
- Reading 2: CS 335 is a real course that was dropped from the catalogue's course list but left in the requirement sentence.
- Reading 3: read the clause as satisfied by CS 327 alone, treating "or 335" as inert.
- **Judged correct: Reading 3 for planning purposes, Reading 1 as the likely drafting history.** The decisive consideration is that no student can enrol in a course the catalogue does not list, so on the catalogue as written the requirement reduces to **CS 327**. The words that decide it are the absence of any "CS 335" entry in the course list on pp. 84-87.
- **Department question (checked Dec 21, 2026):** Does a course CS 335 exist or will it be offered, or is '327 or 335' a misprint? (Until answered, CS 327 satisfies the line either way.) Evidence: "327 or 335" (p.84); the CS course list runs CS 327, CS 328, CS 340 with no CS 335 (pp.86-87). [Q001]

**A2 — "three additional computer science credits ... with at least two at or above the 300 level": credits or courses?**
- Reading 1: three course **units**. The word used is "credits", and the overall total is given in **units** ("= 12.5 units"). Under this reading CS 307 (0.50 unit) counts as half of one of the three, and CS 408 + CS 409 together count as one.
- Reading 2: three **courses** regardless of unit value, matching the sentence's own closing phrase "Total of 11.5 major **courses**".
- **Judged correct: Reading 1.** The decisive words are "**credits**" in the requirement itself and "**= 12.5 units**" in the total. The sentence's use of "courses" for a figure of 11.5 is itself proof that the drafter was adding units, not counting courses — no one completes half a course.
- **Settled by the catalogue (checked Dec 21, 2026):** The three additional credits total three units: 8 named courses + 3 + CS 497 (0.5) = 11.5. Half-unit courses count as half. CS 320 may be repeated for credit. Nothing says CS 307 may be repeated, so the three-times-307 worry has no text behind it. Evidence: "three additional computer science credits at or above the 200 level" (p.84); "Total of 11.5 major courses plus 1 cognate = 12.5 units" (p.84); "CS 307 Directed Study - 0.50 units." (p.85); CS 320 "May be repeated for credit with permission of the instructor." (p.85) [Q002]

**A3 — Does CS 497 fall inside "Computer Science courses" or outside?**
- Reading 1: inside. The arithmetic only closes if it is: 5 + 1 + 1 + 1 + 3 = 11 courses, and 11 + 0.5 = **11.5**, exactly the stated major figure. CS 497 is the only 0.50-unit item that must be taken.
- Reading 2: outside, as a separate graduation hurdle like the senior culminating experience, with the 0.5 coming from somewhere else.
- **Judged correct: Reading 1**, on the arithmetic. The decisive number is "11.5", which is unreachable from the enumerated courses without CS 497.
- **Settled by the catalogue (checked Dec 21, 2026):** CS 497 is inside the 11.5: it is the only 0.5-unit required item, and the arithmetic needs it. Evidence: "Comprehensive evaluation (CS 497), with passing grade. Total of 11.5 major courses" (p.84); "CS 497 Major Comprehensive Evaluation - Prerequisite: 461. 0.50 unit." (p.87) [Q003]

**A4 — Which course is the senior culminating experience?**
- The BA sentence marks nothing as the culminating experience, unlike Economics ("461 (culminating experience)", p. 89) and Engineering ("408-409 or 471 (culminating experience)", p. 99).
- Reading 1: CS 461 Senior Seminar, whose description is the capstone project course and which requires "senior standing; computer science major" (p. 87).
- Reading 2: CS 497 Major Comprehensive Evaluation, the "Comprehensive evaluation ... with passing grade" (p. 84).
- Reading 3: CS 471 / CS 408+409 Senior Thesis.
- **Not settled: DEFENSIBLE-BOTH.** The catalogue does not say which course is the culminating experience (p. 84). Reading 1 (CS 461) is the more likely: 461 is compulsory, p. 8 allows "a specific course", and elsewhere the catalogue lists a culminating course and a comprehensive evaluation as two separate items (Classics: "CLA 471 (culminating experience) ... Comprehensive evaluation (CLA 499)", p.76), so CS 497 reads as the evaluation, not the culminating experience. Reading 2 (CS 497) is not excluded by any words. [D05] [V-D05]
- **Department question (checked Dec 21, 2026):** Which CS course does the degree audit record as the senior culminating experience (461, 497 or 471)? Both 461 and 497 are required, so plans are unchanged. Evidence: The BA list names "461" and "Comprehensive evaluation (CS 497)" with no culminating-experience label (p.84); "A senior thesis, an internship, or a specific course fulfills this requirement, depending on the major." (p.8) [Q004]

### expected_planner_output

**exact set of course units required, counted**

| # | Requirement | Units |
|---|---|---|
| 1 | CS 220, 223, 231, 315, 321 | 5 |
| 2 | CS 327 (printed as "327 or 335"; 335 undefined) | 1 |
| 3 | CS 340 or CS 345 | 1 |
| 4 | CS 461 | 1 |
| 5 | three additional CS credits ≥200, ≥2 of them ≥300 | 3 |
| 6 | CS 497 | 0.5 |
| — | **major subtotal** | **11.5** |
| 7 | cognate: MAT 243 | 1 |
| — | **total** | **12.5** |

**catalogue_total**
"Total of 11.5 major courses plus 1 cognate = 12.5 units." (p. 84)

**derived_total**
11.5 + 1 = 12.5 units.

**total_matches**
**Yes.** 5 + 1 + 1 + 1 + 3 + 0.5 = 11.5; 11.5 + 1 = 12.5. The BA is the only program in this section whose stated total reconciles exactly.

**cognates**
- MAT 243 Discrete Mathematics I — 1 unit, stated by the catalogue to be outside the 11.5.
- Note it is also a **prerequisite**: "CS 315 ... Prerequisites: 220 and one of Mat 243 or Mat 220" (p. 85). A student may satisfy CS 315's prerequisite with MAT 220 but still owes MAT 243 as the cognate.
- Hidden mathematics prerequisite: "CS 231 ... Prerequisites: 220; MAT 101, MAT 113, MAT 121 (or above), placement at the Ready for Precalculus level or above, or concurrent enrollment in MAT 101" (p. 85). A placement test or an extra MAT course may be needed and is not in the stated requirements.

**core_overlap** (only where the catalogue states it)
- CS 220 — "Partially satisfies the SM Knowledge in the Hanover Core. Partially satisfies the SM CCR." (p. 85); listed under SM (p. 38).
- CS 223 — "Partially satisfies the SM Knowledge in the Hanover Core. Partially satisfies the SM CCR." (p. 85); listed under SM (p. 38).
- CS 263 (an eligible elective) — "Satisfies the PP Knowledge in the Hanover Core. Satisfies the W2 Skills in the Hanover Core. Satisfies the PP CCR. Satisfies the W2 ACE." (p. 85); listed under PP (p. 37) and W2 (p. 46).
- MAT 243 (cognate) — listed under SM (p. 39).
- SM requires "3 units in different disciplines; at least 1 course must include a natural-science laboratory or field-study experience (SL)" (p. 38). CS 220, CS 223 and MAT 243 are **two** disciplines, not three, and **none is an SL course**. A CS BA student must still take at least one SL course and one further SM discipline outside the major.
- No required BA course satisfies LA, HS, RP, WL, W1, S, CP, QL or HW.

**free_electives**
35 − 12.5 = **22.5 units**, an **upper bound**. CS 220/223 and MAT 243 are stated to partially satisfy SM, so part of the Core cost is absorbed; but the catalogue does not state whether a Core slot filled by a major course is also discharged in the audit, and the SL and second-SM-discipline gaps above must be paid for out of the 22.5.

**blocking_conditions**
- CS 223 prereq 220 (p. 85).
- CS 231 prereq 220 plus a mathematics placement or course (p. 85) — **external** (placement test).
- CS 315 prereq "220 and one of Mat 243 or Mat 220"; "Recommended by end of junior year" (p. 85).
- CS 321 prereq 223 (p. 86).
- CS 327 prereq 321 (p. 86) — and 321 is itself required, so lines 1-2 form a chain 220 → 223 → 321 → 327.
- CS 340 prereq "223 and 231"; CS 345 prereq "223 and 231" (p. 86).
- CS 461 prereq "senior standing; computer science major; and 321" (p. 87) — **external** (declared-major check).
- CS 497 prereq 461 (p. 87) — so 461 and 497 cannot be in the same term unless 497 is taken after; this pushes 497 to the final term.
- **Alternate-year offerings:** CS 233, CS 326, CS 340 and CS 345 are each "Offered alternate years" (pp. 85-86). Line 3 draws from CS 340/345, both alternate-year. A planner must check the offering year or the required choice may be unavailable in a student's senior year.
- CS 362 prereq "CS 220; MAT 101, MAT 113, MAT 121 (or above), placement ...; and one of DSCI 110, PSY 217, MAT 217, MAT 327, or ECO 257" (p. 86) — an elective with a statistics prerequisite outside CS.
- CS 408 prereq "permission of the supervising instructor"; CS 409 prereq "408 and permission" (p. 87) — **external**.
- Timing advice: "should complete (at least) CS 220 during their first year"; "should take both 220 and 223 by the end of their sophomore year" (p. 84) — advisory.
- Degree-level: 2.00 major GPA, max two D-range courses in the major, 50% at Hanover (p. 8).
- Many CS courses carry "Fee charged" (112, 160, 220, 223, 233, 260, 315, 360) — a cost constraint, not a scheduling one.

### notes_for_reviewer

1. **CS 335 does not exist.** The BA requirement offers "327 or 335" (p. 84) and the catalogue defines no CS 335. Any planner that presents 335 as a choice will send a student to a course that cannot be registered. This is the single clearest defect in the section.
2. **CS 112 is explicitly barred** — "Does not count toward the major or minor" (p. 84) — yet it is a 100-level SM course the catalogue recommends to non-majors ("Students seeking a broad introduction to computer science or looking for credit toward the SM CCR should take CS 112", p. 84). A planner must exclude it from both the BA/BS elective pool and the minor.
3. **CS 229 and CS 328 are mutually exclusive** ("Not open to students with prior credit in 328", p. 85; "Not opent to students with prior credit in 229", p. 86). They cannot both count.
4. **Half-unit courses break "courses" counting.** CS 307 (0.50), CS 408 (0.50), CS 409 (0.50) and CS 497 (0.50) all exist. CS 408's description adds a hard pairing rule: "Must complete CS 409 to satisfy major requirement" (p. 87).
5. **CS 357, CS 360, CS 370, CS 160, CS 260 carry no stated unit value.** A planner must not assume 1.00 for them.
6. **CS 320 "May be repeated for credit with permission of the instructor"** (p. 85). The catalogue does not say whether a repeat counts twice toward the three additional credits; Course Regulation B.4 (p. 15) says of repeats generally that "A maximum of one course unit will be used for all attempts", which would bar it.
7. **The by-pass credit rule gives a free unit.** "Students placed directly into CS 223, and who earn a grade of B or better for the course, will receive credit for CS 220 upon application to the Registrar" (p. 84). A planner must model this as reducing the major by 1 unit and must flag the application step. It is consistent with the general By-Pass Credit policy on p. 12.
8. **No senior thesis is required and none is named as the capstone.** Compare Economics (p. 89) and Engineering (p. 99), which both label the culminating experience explicitly. See Ambiguity A4.
9. **Prerequisite "Mat 220" is referenced for CS 315** (p. 85) while "MAT 220" is the cognate alternative in the minor (p. 84). Case differs; same course assumed.

---

## Program 2

### name
Computer Science

### type
major-BS

### pages
84 (requirement sentence); 84-87 (course descriptions)

### verbatim
- "Major - Bachelor of Science: Computer Science courses – 220; 223; 229 or 328; 231; 315; 321; 323 or 325; 327; 340; 345; 461; one additional computer science credit at or above the 200 level." (p. 84)
- "Cognate courses: MAT 121; MAT 122; MAT 243; two of MAT 224, MAT 320, MAT 327, MAT 343; and one pair from the following: BIO 161 and 185; CHE 161 and 185; One of GEO 161, 162, 163; and one of GEO 224, 323, 327, 328, 334; One of BIO 165, 185, KIP 161; and KIP 215; PHY 162 and 186; PSY 162 and 164." (p. 84)
- "Comprehensive evaluation (CS 497), with passing grade. Total of 12.5 major courses plus 7 cognates = 19.5 units.." (p. 84)
- "Students planning to major in ENGR need to start their coursework in computer science with CS 220, not CS 112." (p. 84)

### requirements

1. `all of: CS 220, CS 223, CS 231, CS 315, CS 321, CS 327, CS 340, CS 345, CS 461` — unit_value 9 — status **exact**
2. `1 of: CS 229, CS 328` — unit_value 1 — status **exact**
3. `1 of: CS 323, CS 325` — unit_value 1 — status **exact**
4. `1 unit from CS at or above the 200 level, excluding courses counted at lines 1-3` — unit_value 1 — status **exact**
5. `all of: CS 497` — unit_value 0.5 — status **exact**
6. `all of: MAT 121, MAT 122, MAT 243` — unit_value 3 — status **exact** — cognate
7. `2 of: MAT 224, MAT 320, MAT 327, MAT 343` — unit_value 2 — status **exact** — cognate
8. `sequence (choose 1): BIO 161+BIO 185 | CHE 161+CHE 185 | GEO(161|162|163)+GEO(224|323|327|328|334) | BIO 165 or BIO 185 or KIP 161, +KIP 215 | PHY 162+PHY 186 | PSY 162+PSY 164` — unit_value 2 — status **ambiguous** (see A5) — cognate

### alternatives

**Line 2 — 2 alternatives (mutually exclusive by their own descriptions):**
- a. CS 229 Data Wrangling and Management (prereq 220)
- b. CS 328 Data Management and Web Services (prereq 223)

**Line 3 — 2 alternatives:**
- a. CS 323 Mobile Application Development (prereq 223)
- b. CS 325 Web Application Development (prereq 223)

**Line 4 ("one additional computer science credit at or above the 200 level") — fully expanded. The BS already consumes 220, 223, 231, 315, 321, 327, 340, 345, 461 plus one of 229/328 and one of 323/325, so what remains is:**
- CS 233 Introduction to Robotics ("Offered alternate years")
- CS 260 Special Topics (`unnamed`)
- CS 263 Ethics of Computer Technology
- CS 307 Directed Study (0.50 unit — insufficient alone for a 1-unit line)
- CS 320 Topics in Software Development
- CS 326 Functional Programming ("Offered alternate years")
- whichever of CS 229 / CS 328 was **not** used at line 2 — **barred**: each is "Not open to students with prior credit in" the other (pp. 85-86). So this pair contributes nothing here.
- whichever of CS 323 / CS 325 was not used at line 3
- CS 357 Internship (`unnamed`)
- CS 360 Special Topics (`unnamed`)
- CS 362 Foundations of Machine Learning
- CS 370 Directed Study (`unnamed`)
- CS 408 + CS 409 Senior Thesis (0.50 + 0.50)
- CS 471 Senior Thesis
- Excluded: CS 112 (p. 84).
- Type `open`: none stated.

**Line 7 — 4 named options, choose 2. All six ordered pairs are permitted:**
MAT 224+320, 224+327, 224+343, 320+327, 320+343, 327+343. (Course titles are not given in this section.)

**Line 8 — the "one pair" list. Enumerated exactly as printed, six options; options c and d are each a two-stage choice and are expanded in full:**
- a. BIO 161 **and** BIO 185 — 1 combination
- b. CHE 161 **and** CHE 185 — 1 combination
- c. one of GEO 161, 162, 163 **and** one of GEO 224, 323, 327, 328, 334 — **15 combinations**: 161+224, 161+323, 161+327, 161+328, 161+334, 162+224, 162+323, 162+327, 162+328, 162+334, 163+224, 163+323, 163+327, 163+328, 163+334
- d. one of BIO 165, BIO 185, KIP 161 **and** KIP 215 — **3 combinations**: 165+KIP 215, 185+KIP 215, KIP 161+KIP 215
- e. PHY 162 **and** PHY 186 — 1 combination
- f. PSY 162 **and** PSY 164 — 1 combination

**Total distinct ways to satisfy line 8: 22.** Type `open`: none stated.

### ambiguities

**A5 — Is the GEO option one pair or two separate requirements, and is the whole clause six options or seven?**
- The printed clause is: "one pair from the following: BIO 161 and 185; CHE 161 and 185; One of GEO 161, 162, 163; and one of GEO 224, 323, 327, 328, 334; One of BIO 165, 185, KIP 161; and KIP 215; PHY 162 and 186; PSY 162 and 164." The semicolons are inconsistent: within the GEO option and within the BIO/KIP option a **semicolon** separates the two halves of what must be a single pair, which is the same punctuation that separates one option from the next.
- Reading 1 (adopted): **six options**, as listed above. The semicolon before "and one of GEO 224..." is a mis-punctuation; the word "**and**" ties the halves together, and the clause demands "one **pair**", i.e. two courses.
- Reading 2: **eight options**, taking every semicolon as a separator, so that "One of GEO 161, 162, 163" is a complete option on its own — which would make it a single course, not a pair, contradicting "one pair".
- Reading 3: the GEO and BIO/KIP entries are each a *two-pair* requirement (four courses), which would break the stated 7-cognate total.
- **Judged correct: Reading 1.** The decisive words are "**one pair**" and the conjunction "**and**" inside each of the two long options. Reading 2 produces options of one course, and Reading 3 produces 8 or 9 cognates against the stated 7.
- **Settled by the catalogue (checked Dec 21, 2026):** Six two-course options; each GEO and BIO/KIP entry is one pair. The cognate count confirms it: MAT 121, 122, 243 + two MAT + one pair = 7. Only one pair is chosen, so BIO 185 cannot be used twice. Evidence: "one pair from the following: ... One of GEO 161, 162, 163; and one of GEO 224, 323, 327, 328, 334" (p.84); "Total of 12.5 major courses plus 7 cognates = 19.5 units" (p.84) [Q005]

**A6 — "Total of 12.5 major courses" counts CS 497, which is not inside the "Computer Science courses –" list.**
- Reading 1: CS 497 is included, as in the BA. 9 + 1 + 1 + 1 = 12 courses + 0.5 = 12.5. Confirmed by arithmetic.
- Reading 2: the 12.5 includes a different half-unit.
- **Judged correct: Reading 1**, on the arithmetic, identical to BA Ambiguity A3.

**A7 — Does GEO 163 exist?**
No. The Geology section (pp. 115–117) has no GEO 163 entry, and also no GEO 161, 162, 224, 323, 327 or 334 entries; of the printed GEO codes only GEO 328 is described. The Geology section's current numbers are GEO 167/168 (16X), GEO 225 (not open to holders of 224), GEO 321 (of 327), GEO 324 (of 323) and GEO 335 (of 334). [D06]

### expected_planner_output

**exact set of course units required, counted**

| # | Requirement | Units |
|---|---|---|
| 1 | CS 220, 223, 231, 315, 321, 327, 340, 345, 461 | 9 |
| 2 | CS 229 or CS 328 | 1 |
| 3 | CS 323 or CS 325 | 1 |
| 4 | one additional CS credit ≥200 | 1 |
| 5 | CS 497 | 0.5 |
| — | **major subtotal** | **12.5** |
| 6 | cognate: MAT 121, MAT 122, MAT 243 | 3 |
| 7 | cognate: two of MAT 224/320/327/343 | 2 |
| 8 | cognate: one science pair | 2 |
| — | **cognate subtotal** | **7** |
| — | **total** | **19.5** |

**catalogue_total**
"Total of 12.5 major courses plus 7 cognates = 19.5 units.." (p. 84)

**derived_total**
12.5 + 7 = 19.5 units.

**total_matches**
**Yes.** The BS reconciles exactly.

**cognates**
Seven units, all outside the 12.5: MAT 121, MAT 122, MAT 243, two of {MAT 224, MAT 320, MAT 327, MAT 343}, and one two-course science pair from the 22 combinations listed above.
Additional unlisted cognate exposure: CS 231's mathematics-placement prerequisite (p. 85) is satisfied by MAT 121, which is already a cognate, so the BS — unlike the BA — has no hidden mathematics gap.

**core_overlap** (only where the catalogue states it)
- CS 220, CS 223 — SM (p. 85; listed p. 38).
- MAT 121 — SM (p. 39) and QL (p. 52). MAT 122 — SM (p. 39) and QL (p. 52). MAT 243 — SM (p. 39).
- CS 263, if chosen at line 4 — PP and W2 (p. 85; listed pp. 37, 46).
- Science-pair options that carry stated Core credit: BIO 161 — SL (p. 39) and QL (p. 51); BIO 185 — SL (p. 39) and QL (p. 51); BIO 165 — SL (p. 39); CHE 161 — SL (p. 39); GEO 161 — SL (p. 39); GEO 162 — SL (p. 39); KIP 161 — SL (p. 39); PHY 162 — SL (p. 40) and QL (p. 52); PHY 186 — SL (p. 40) and QL (p. 52); PSY 162 — SL (p. 40); PSY 164 — SL (p. 40).
- **Consequence:** every science-pair option except the GEO pairing contains at least one SL course, so the BS normally discharges the SM requirement's SL condition inside the major. A student choosing the GEO pair must take GEO 161 or 162 (both SL) as the first half; **GEO 163 is in no Core list**, so GEO 163 + a 300-level GEO leaves the SL slot unfilled.
- Not stated to satisfy: MAT 224, MAT 320, MAT 327, MAT 343, CHE 185, KIP 215, GEO 163, GEO 224/323/327/328/334 — none appears in any Core list.

**free_electives**
35 − 19.5 = **15.5 units**, an **upper bound**. The BS covers SM in full (three disciplines: CS, MAT, plus the science pair, with an SL under most options) but nothing toward LA (2), HS (2), PP (1 unless CS 263 is the line-4 elective), RP (1), WL (2), W1, W2 (unless CS 263), S, CP, HW. On the face of it the uncovered Core is roughly 10-11 units, leaving about 4.5-5.5 genuinely free units out of the 15.5.

**blocking_conditions**
- All BA prerequisite chains apply, plus: CS 327 prereq 321 (p. 86); CS 323 and CS 325 prereq 223 (p. 86); CS 328 prereq 223 (p. 86); CS 229 prereq 220 (p. 85).
- **CS 340 and CS 345 are BOTH required and both "Offered alternate years"** (p. 86). If they are offered in the same alternate year, they must be taken together; if in opposite years, the pair spans two academic years and both depend on CS 231. This is the most severe scheduling constraint in the section and the catalogue does not say which years.
- CS 461 prereq "senior standing; computer science major; and 321" (p. 87); CS 497 prereq 461 (p. 87).
- "Due to the elevated number of major requirements, students pursuing a BS major will not be allowed to complete two majors." (p. 8) — **a BS CS student cannot double-major at all.**
- Dual BA/BS degrees require Provost approval and cap total units at 52.5 (p. 8) — **external**.
- Degree-level: 2.00 major GPA including cognates, max two D-range major courses, 50% at Hanover (p. 8).

### notes_for_reviewer

1. **The BS forbids a second major** (p. 8). A planner offering CS-BS plus any other major is wrong, and this matters most for Secondary Education, whose own major text says "A dual major in a liberal arts teaching content is required" (p. 93) — so **CS BS plus Secondary Education is impossible**, even though Computer Science is not on the secondary-certification list anyway.
2. **CS 229 / CS 328 cannot both count** (pp. 85-86), which removes the obvious candidate for the single line-4 elective.
3. **CS 307 (0.50 unit) cannot by itself satisfy line 4**, which asks for "one additional computer science credit".
4. **GEO 163 does not exist**: the Geology section (pp. 115–117) has no GEO 163, and no GEO 161, 162, 224, 323, 327 or 334 either; only GEO 328 of the printed codes is described. The printed GEO pair codes are stale and the current equivalents are GEO 167/168, 225, 321, 324 and 335 (p. 116–117). See A7. [D06]
5. **The BS and BA share the CS 112 exclusion** (p. 84).
6. **"Total of 12.5 major courses plus 7 cognates = 19.5 units.." ends with a double period** (p. 84) — cosmetic, flagged only so a reviewer matching strings is not surprised.
7. **The note about ENGR students starting with CS 220** (p. 84) is advice to a different major and should not be attached to a CS plan; it is relevant to the Engineering core, which requires CS 220 (p. 99).

---

## Program 3

### name
Computer Science

### type
minor

### pages
84

### verbatim
- "Minor: Computer Science courses—220; 223; three additional computer science units at the 200 level or above, one of which may be replaced by one of the following: GEO 221, MAT 220, MAT 243. Total of 5 minor courses." (p. 84)
- "CS 112 ... Does not count toward the major or minor." (p. 84)

### requirements

1. `all of: CS 220, CS 223` — unit_value 2 — status **exact**
2. `3 units from CS at the 200 level or above, excluding CS 220 and CS 223` — unit_value 3 — status **exact**
3. `substitution: 1 of the 3 units at line 2 may instead be 1 of: GEO 221, MAT 220, MAT 243` — unit_value 0 (replacement, not addition) — status **exact**

### alternatives

**Line 2 — fully expanded. Every CS course at 200 or above except 220 and 223 and except CS 112:**
- 200-level: CS 229, CS 233 ("Offered alternate years"), CS 260 (`unnamed`), CS 263
- 300-level: CS 307 (0.50 unit), CS 315, CS 320, CS 321, CS 323, CS 325, CS 326 ("Offered alternate years"), CS 327, CS 328, CS 340 ("Offered alternate years"), CS 345 ("Offered alternate years"), CS 357 (`unnamed`), CS 360 (`unnamed`), CS 362, CS 370 (`unnamed`)
- 400-level: CS 408 (0.50), CS 409 (0.50), CS 461, CS 471, CS 497 (0.50)
- Mutual exclusion: CS 229 and CS 328 cannot both count (pp. 85-86).
- Barred: CS 112 (p. 84).

**Line 3 — 3 substitution alternatives, closed:**
- a. GEO 221 Introduction to Geographic Information Science
- b. MAT 220 Logic, Sets and Relations
- c. MAT 243 Discrete Mathematics I
- Type `open`: none stated.

### ambiguities

**A8 — "three additional computer science units at the 200 level or above": does the 300-level condition from the BA carry over?**
- Reading 1: no. The minor sentence says only "200 level or above", with no 300-level floor. All three may be 200-level.
- Reading 2: by parallel with the BA's "with at least two at or above the 300 level".
- **Judged correct: Reading 1.** The BA sentence states the 300-level condition and the minor sentence does not; a condition stated in one place and omitted in another is a difference.
- **Settled by the catalogue (checked Dec 21, 2026):** No 300-level floor in the minor. All three may be at the 200 level. Evidence: Minor: "three additional computer science units at the 200 level or above" (p.84); the floor appears only in the BA: "with at least two at or above the 300 level" (p.84) [Q006]

**A9 — Can CS 461 or CS 497 count toward the minor?**
- CS 461's prerequisite is "senior standing; **computer science major**; and 321" (p. 87). A minor is by definition not a major, and "A student may not elect a minor in the discipline in which he or she is majoring" (p. 12). So CS 461 — and therefore CS 497, whose prerequisite is 461 — is **structurally unreachable for a minor**, even though both are CS courses at the 200 level or above.
- Reading 1: they are formally eligible but practically barred by the enrolment restriction.
- Reading 2: the "computer science major" prerequisite is enforced as stated and they are simply ineligible.
- **Judged correct: Reading 2 for planning.** The decisive words are "**computer science major**" in the CS 461 prerequisite.
- **Settled by the catalogue (checked Dec 21, 2026):** CS 461 requires being a CS major, and a minor cannot be in the major's discipline, so CS 461 and CS 497 (prereq 461) are not available to minors. Evidence: CS 461 "Prerequisite: senior standing; computer science major; and 321." (p.87); "CS 497 ... Prerequisite: 461." (p.87); "A student may not elect a minor in the discipline in which he or she is majoring." (p.12) [Q007]

### expected_planner_output

**exact set of course units required, counted**

| # | Requirement | Units |
|---|---|---|
| 1 | CS 220 + CS 223 | 2 |
| 2 | three additional CS units ≥200 | 3 |
| 3 | (one of the three may be GEO 221, MAT 220 or MAT 243 instead) | — |
| — | **total** | **5** |

**catalogue_total**
"Total of 5 minor courses." (p. 84)

**derived_total**
5.

**total_matches**
Yes in units as long as no half-unit course is used. CS 307, CS 408, CS 409 and CS 497 are each 0.50 unit and are formally within "200 level or above"; using one leaves 4.5 units against 5 stated courses. The minor sentence says "**units**", so a strict reading requires three full units and a planner should refuse half-unit substitutes.

**cognates**
None required. GEO 221, MAT 220 and MAT 243 are **optional substitutes**, not cognates, and the catalogue counts them inside the 5.
Hidden prerequisite exposure: CS 231 (an eligible elective) needs a mathematics placement or MAT 101/113/121 (p. 85); CS 315 needs MAT 243 or MAT 220 (p. 85); CS 362 needs a statistics course (p. 86). A minor choosing those electives may incur unlisted mathematics.

**core_overlap** (only where the catalogue states it)
- CS 220, CS 223 — SM (p. 85; listed p. 38). Both required, so the minor delivers one SM discipline.
- CS 263, if chosen — PP and W2 (p. 85; listed pp. 37, 46).
- GEO 221, if substituted — QL (p. 52).
- MAT 220, if substituted — SM (p. 39). MAT 243, if substituted — SM (p. 39). Both are the same discipline (MAT), so neither adds a second SM *discipline* beyond CS.

**free_electives**
35 − 5 = **30 units**, an **upper bound** (Core double-counting undetermined; CS 220/223 absorb part of SM).

**blocking_conditions**
- CS 223 prereq 220 (p. 85) — the two required courses are sequential; the minor cannot be compressed into one term.
- Elective prerequisites as above; most 300-level CS courses require 223, and CS 327 requires 321 which requires 223.
- Alternate-year offerings: CS 233, 326, 340, 345 (pp. 85-86).
- "A student may not elect a minor in the discipline in which he or she is majoring." (p. 12) — bars CS majors; also relevant to Data Science and Engineering students, who take CS 220/223 anyway (see note 2).
- Minimum 2.00 GPA in the minor including cognates (p. 12); 50% at Hanover (p. 11); minor must be declared before graduation (p. 12).
- Overlap: "At least ... 3 courses for a minor must be unique" (p. 12) — with 5 courses, at most 2 may be shared with another program. [D07]

### notes_for_reviewer

1. **The CS minor is largely pre-paid by the Data Science major and the Engineering BS.** Data Science requires CS 220, 223, one of 229/328, and 362 (p. 88) — four of the five minor courses. Engineering BS allows "CS 223, CS 231, CS 315, CS 340, CS 345, CS 362" as major units and requires CS 220 in the core (p. 99). The p. 12 uniqueness rule — "At least ... 3 courses for a minor must be unique" — does **not** block the CS minor for a Data Science major: the minor shares CS 220 and 223, and its other three courses can be CS 231, 315, 321 or other 200-level-plus CS courses the major does not use, giving three unique courses. It does mean the DS major cannot count 229/328 or 362 toward the minor as well. [D07]
2. **CS 461 and CS 497 are unreachable for a minor** (CS 461 requires "computer science major", p. 87). See Ambiguity A9.
3. **CS 112 is barred** (p. 84) — the one CS course a non-major would most naturally take first.
4. **GEO 221 as a substitute has no CS content** and is the only non-mathematics substitute. Its Core value (QL, p. 52) may make it attractive for reasons unrelated to the minor.
5. The minor sentence counts in "**units**" but totals in "**courses**" (p. 84) — the same courses/units slippage as the majors.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| BIO 161 | This class is open only to first-year students. | 1 unit (default, p.54) | 66 |
| BIO 165 | Not open to students with prior credit in Bio 161 or equivalent. | 1 unit (default, p.54) | 66 |
| BIO 185 | Prerequisite: BIO 161. | 1 unit (default, p.54) | 66 |
| CHE 161 | none printed | 1 unit (default, p.54) | 73 |
| CHE 185 | Prerequisite: 161. | 1 unit (default, p.54) | 73 |
| COM 345 | Prerequisite 049, 101, 242, 243, or permission of the instructor. | 1 unit (default, p.54) | 83 |
| COM 471 | none printed | 1 unit (default, p.54) | 83 |
| CS 112 | Not open to students with prior credit in 220 or the equivalent. | 1 unit (default, p.54) | 84 |
| CS 160 | none printed | 1 unit (default, p.54) | 84 |
| CS 220 | none printed | 1 unit (default, p.54) | 85 |
| CS 223 | Prerequisites: 220. | 1 unit (default, p.54) | 85 |
| CS 229 | Not open to students with prior credit in 328. Prerequisite: 220. | 1 unit (default, p.54) | 85 |
| CS 231 | Prerequisites: 220; | 1 unit (default, p.54) | 85 |
| CS 233 | Prerequisite: 223. Offered alternate years. | 1 unit (default, p.54) | 85 |
| CS 260 | none printed | 1 unit (default, p.54) | 85 |
| CS 263 | Prerequisite: Sophomore standing. Identical to ENGR 263 and PHI 263. | 1 unit (default, p.54) | 85 |
| CS 307 | none printed | 0.50 unit (stated) | 85 |
| CS 315 | Recommended by end of junior year. Prerequisites: 220 and one of Mat 243 or Mat 220. | 1 unit (default, p.54) | 85 |
| CS 320 | Prerequisite: CS 223. May be repeated for credit with permission of the instructor. | 1 unit (default, p.54) | 85 |
| CS 321 | Prerequisite: 223. | 1 unit (default, p.54) | 86 |
| CS 323 | Prerequisite: 223. | 1 unit (default, p.54) | 86 |
| CS 325 | Prerequisite: 223. | 1 unit (default, p.54) | 86 |
| CS 326 | Prerequisite: CS 223. Offered alternate years. | 1 unit (default, p.54) | 86 |
| CS 327 | Prerequisite: 321. | 1 unit (default, p.54) | 86 |
| CS 328 | Not opent to students with prior credit in 229. | 1 unit (default, p.54) | 86 |
| CS 335 | no course entry in the 2026-27 catalogue | | |
| CS 340 | Prerequisite: 223 and 231. Offered alternate years. | 1 unit (default, p.54) | 86 |
| CS 345 | Prerequisite: 223 and 231. Offered alternate years. | 1 unit (default, p.54) | 86 |
| CS 357 | none printed | 1 unit (default, p.54) | 86 |
| CS 360 | none printed | 1 unit (default, p.54) | 86 |
| CS 362 | Prerequisites: CS 220; | 1 unit (default, p.54) | 86 |
| CS 370 | none printed | 1 unit (Directed Study 370, p.54) | 86 |
| CS 408 | Prerequisite: permission of the supervising instructor. 0.50 unit. | 0.50 unit (stated) | 87 |
| CS 409 | Prerequisite: 408 and permission of the supervising instructor. 0.50 unit. | 0.50 unit (stated) | 87 |
| CS 461 | Prerequisite: senior standing; computer science major; and 321. | 1 unit (default, p.54) | 87 |
| CS 471 | none printed | 1 unit (default, p.54) | 87 |
| CS 497 | Prerequisite: 461. 0.50 unit. | 0.50 unit (stated) | 87 |
| DSCI 110 | Prerequisite: MAT 101 or MAT 113 or MAT 121 (or above), or placement at the Ready for Precalculus level (or above). | 1 unit (default, p.54) | 88 |
| ECO 257 | Prerequisite: 113 or 114. | 1 unit (default, p.54) | 90 |
| GEO 161 | no course entry in the 2026-27 catalogue | | |
| GEO 162 | no course entry in the 2026-27 catalogue | | |
| GEO 163 | no course entry in the 2026-27 catalogue | | |
| GEO 167 | Not open to students with prior credit in a 16X course. | 1 unit (default, p.54) | 116 |
| GEO 221 | no course entry in the 2026-27 catalogue | | |
| GEO 224 | no course entry in the 2026-27 catalogue | | |
| GEO 225 | Prerequisite: a 16X course. Not open to students with credit in GEO 224. Offered Fall Term alternate years. | 1 unit (default, p.54) | 116 |
| GEO 321 | Prerequisite: a Geo 16X course. Not open to students with credit in GEO 327. Offered Winter Term alternate years. | 1 unit (default, p.54) | 117 |
| GEO 324 | Prerequisite: a 16X course. Not open to students with credit in GEO 323. Offered Winter Term alternate years. | 1 unit (default, p.54) | 117 |
| GEO 328 | Prerequisite: a Geo 16X course and permission of the instructor. Offered Fall Term. | 1 unit (default, p.54) | 117 |
| GEO 335 | Prerequisite: a 16X course. Not open to students with credit in GEO 334. Offered Fall Term alternate years. | 1 unit (default, p.54) | 117 |
| KIP 161 | none printed | 1 unit (default, p.54) | 134 |
| KIP 215 | Not recommended for first-year students. Prerequisite: Bio 165, 185 or KIP 161. | 1 unit (default, p.54) | 134 |
| MAT 101 | Not open to students with prior credit in MAT113 or MAT121 or above. | 0.50 unit (stated) | 139 |
| MAT 113 | Prerequisite: MAT 101, placement at the Ready for Precalculus level, or concurrent enrollment in MAT 101. | 1 unit (default, p.54) | 139 |
| MAT 121 | Prerequisite: MAT 113, or placement at the Ready for Calculus level. | 1 unit (default, p.54) | 139 |
| MAT 122 | Prerequisite: 121 or equivalent college course, or placement via departmental placement test. | 1 unit (default, p.54) | 139 |
| MAT 217 | none printed | 1 unit (default, p.54) | 139 |
| MAT 220 | none printed | 1 unit (default, p.54) | 139 |
| MAT 224 | Prerequisite: 121. | 1 unit (default, p.54) | 140 |
| MAT 243 | Prerequisite MAT 101 MAT 113, MAT 121 (or above), or placement at the Ready for Precalculus level or above, or concurrent enrollment in MAT 101. | 1 unit (default, p.54) | 140 |
| MAT 320 | Prerequisite: Mat 243 or 220. | 1 unit (default, p.54) | 140 |
| MAT 327 | Prerequisite: 122. | 1 unit (default, p.54) | 140 |
| MAT 343 | Prerequisite: 243 or 220. | 1 unit (default, p.54) | 140 |
| PHY 162 | Prerequisite: MAT121 (or above) or concurrent enrollment in MAT 121. Not open to students with prior credit in Phy 161 or equivalent. | 1 unit (default, p.54) | 151 |
| PHY 186 | Prerequisites: 161 or 162; Not open to students with prior credit in PHY 185 or equivalent. | 1 unit (default, p.54) | 152 |
| PSY 162 | Prerequisite: Any one of PSY111, BIO161, BIO165, KIP161 or permission of instructor. | 1 unit (default, p.54) | 157 |
| PSY 164 | Prerequisites: any one of PSY111, BIO161, BIO165, KIP161 or permission of instructor. | 1 unit (default, p.54) | 157 |
| PSY 217 | none printed | 1 unit (default, p.54) | 157 |
