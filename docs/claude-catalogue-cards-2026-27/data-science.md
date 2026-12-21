# Derived Requirements — Data Science
Source file: `/home/claude/review/sections/data-science.txt` (SECTION header: "Data Science (catalogue pages 87-88)")

**Scope note.** This file opens with the tail of the **Computer Science** course list (CS 408 - CS 497, page 87) and the whole of the **Creative Writing** program (page 87); both are adjudicated in `computer-science.md` and `creative-writing.md` and are not claimed here. The Data Science narrative begins on page 87 and the single requirement sentence is on **page 88**.

**Programs found in this section: 1** — Data Science major. There is **no Data Science minor**: the catalogue's list of minors (pp. 11-12) does not include data science, and no minor sentence appears in this section. There is no BS variant and no track.

---

## Program 1

### name
Data Science

### type
major-BA

Rationale for BA: no BS option is stated, and "If a major listed in the Catalog does not mention a Bachelor of Science option, the default is that the major leads to a Bachelor of Arts degree." (p. 10)

### pages
87-88 (narrative and advising notes); 88 (requirement sentence and DSCI course descriptions)

### verbatim
- "Major: Data Science courses: 110; 452 or 471. Computer Science courses: 220; 223; 229 or 328; 362. Mathematics courses: 121; 122; 217; 224; 327; 337. Elective courses: one of CS 263, CS 315, DSCI 451, MAT 221, or MAT 437. Total of 13 courses." (p. 88)
- "While not required, MAT 243 and CS 315 are recommended." (p. 88)
- "Students are advised to consult with a member of the Data Science faculty to plan a four-year course of study as early as possible, as several of the required courses are only offered every second year." (p. 88)
- "Interested students are advised to begin their program of study in their first year by taking Calculus I (MAT 121) and Introduction to Data Science (DSCI 110). They should also make an expeditious start on the computer science requirements." (p. 88)
- "DSCI 110 Introduction to Data Science ... Prerequisite: MAT 101 or MAT 113 or MAT 121 (or above), or placement at the Ready for Precalculus level (or above). Partially satisfies the SM Knowledge in the Hanover Core. Satisfies the QL Skills in the Hanover Core. Partially satisfies the SM CCR. Satisfies the QL ACE." (p. 88)
- "DSCI 452 TDM Corporate Partners II - Second part of a two-course sequence, withDSCI 451. ... Prerequisite: Permission of instructor." (p. 88)
- "DSCI 451 TDM Corporate Partners I - First part of a two-course sequence, with DSCI 452. ... Interested students should meet with their DSCI advisor well ahead of time to be considered for the course. Prerequisite: Permission of instructor." (p. 88)
- "DSCI 471 Senior Thesis" (p. 88)

### requirements

1. `all of: DSCI 110` — unit_value 1 — status **exact**
2. `1 of: DSCI 452, DSCI 471` — unit_value 1 — status **ambiguous** (see A1) — this is the culminating experience by position and by content, though the catalogue does not label it
3. `all of: CS 220, CS 223` — unit_value 2 — status **exact**
4. `1 of: CS 229, CS 328` — unit_value 1 — status **exact**
5. `all of: CS 362` — unit_value 1 — status **exact**
6. `all of: MAT 121, MAT 122, MAT 217, MAT 224, MAT 327, MAT 337` — unit_value 6 — status **exact**
7. `1 of: CS 263, CS 315, DSCI 451, MAT 221, MAT 437` — unit_value 1 — status **exact**

### alternatives

**Line 2 — 2 alternatives, closed:**
- a. DSCI 452 TDM Corporate Partners II — requires "Permission of instructor" and is "Second part of a two-course sequence, with DSCI 451" (p. 88). See Ambiguity A1.
- b. DSCI 471 Senior Thesis — no stated prerequisite and no description beyond the title; no unit stated, so 1 unit by the p. 54 default. [D09]

**Line 4 — 2 alternatives, mutually exclusive by their own descriptions:**
- a. CS 229 Data Wrangling and Management (prereq CS 220; "Not open to students with prior credit in 328", p. 85)
- b. CS 328 Data Management and Web Services (prereq CS 223; "Not opent to students with prior credit in 229", p. 86)

**Line 7 — 5 alternatives, closed and fully expanded:**
- a. CS 263 Ethics of Computer Technology (prereq: sophomore standing; p. 85)
- b. CS 315 Algorithmic Analysis (prereq: CS 220 and one of MAT 243 or MAT 220; p. 85) — **note: neither MAT 243 nor MAT 220 is required by the Data Science major**, so this option carries a hidden extra course. The catalogue flags MAT 243 as "recommended" (p. 88) for exactly this reason.
- c. DSCI 451 TDM Corporate Partners I (prereq: permission of instructor; p. 88)
- d. MAT 221 (title not given in this section)
- e. MAT 437 (title not given in this section)
- Type `open`: none stated. No petition clause appears for the Data Science major.

**Recommended but NOT required (recorded so a planner does not promote them to requirements):** MAT 243, CS 315 (p. 88).

### ambiguities

**A1 — Choosing DSCI 452 at line 2 appears to force DSCI 451 as well, which would make the major 14 courses, not 13.**
- The text: "452 or 471" (p. 88) as the second Data Science course, and DSCI 452 is described as the "Second part of a two-course sequence, withDSCI 451" (p. 88).
- Reading 1: DSCI 451 is a de facto prerequisite of DSCI 452, and the major is consistent only because **DSCI 451 is also one of the five line-7 electives**. A student taking the 451/452 route spends the elective slot on 451 and still totals 13. This reading makes the elective list's inclusion of DSCI 451 purposeful rather than incidental.
- Reading 2: DSCI 451 is not a prerequisite. The stated prerequisite of DSCI 452 is only "Permission of instructor" (p. 88) — 451 is nowhere listed as a prerequisite. A student could in principle be admitted straight to 452, and 451 remains a free elective choice.
- Reading 3: a student may take 452 *and* a different line-7 elective, taking 451 as a 14th course outside the major.
- **Not settled: DEFENSIBLE-BOTH.** The catalogue states no DSCI 451 prerequisite for DSCI 452, only "Permission of instructor" (p. 88), so Reading 2 is as well supported as Reading 1; "Second part of a two-course sequence" describes the pairing without making 451 a prerequisite. [D08]
- **Registrar question, the catalogue reads two ways (checked Dec 21, 2026):** Reading A: DSCI 452 requires DSCI 451 first, so a 452 student uses the elective slot on 451 (still 13 courses). Reading B: the only stated prerequisite is instructor permission, so 451 is optional. Evidence: DSCI 452 "Second part of a two-course sequence, withDSCI 451." (p.88); DSCI 452 "Prerequisite: Permission of instructor." (p.88); elective list includes "DSCI 451" (p.88) [Q011]

**A2 — Is DSCI 471 the senior culminating experience, and is DSCI 452 an acceptable substitute for it?**
- Graduation requirement 5 (p. 8) demands "a senior culminating experience in the major", and "A senior thesis, an internship, or a specific course fulfills this requirement, depending on the major."
- Reading 1: line 2 **is** the culminating experience — DSCI 471 is a senior thesis, DSCI 452 is a corporate project course, and both fit the three permitted forms.
- Reading 2: the Data Science major has no stated culminating experience at all. Unlike Economics ("461 (culminating experience)", p. 89) and Engineering ("408-409 or 471 (culminating experience)", p. 99), the Data Science sentence applies **no label**, and a planner that infers one is adding text.
- **Judged correct: Reading 1 as the only workable construction**, but with a real gap. The decisive consideration is that no other Data Science course could discharge the requirement and the major would otherwise fail graduation requirement 5 for every student.
- **No open question (checked Dec 21, 2026): the earlier doubt was the card writer's guess, not catalogue text.** The catalogue offers "452 or 471" with no limit, and the college rule allows a specific course or a thesis. No catalogue words suggest that only 471 counts. Evidence: "Data Science courses: 110; 452 or 471." (p.88); "A senior thesis, an internship, or a specific course fulfills this requirement, depending on the major." (p.8) [Q012]

**A3 — Does DSCI 471 carry one unit?**
DSCI 471 has a title and nothing else — no description, no prerequisite, no unit value (p. 88). Other senior theses in the catalogue vary: ENGR 471 is a full unit implied by the engineering core arithmetic, while CS 408/409 and ENGR 408/409 are 0.50 each. No unit is stated, so DSCI 471 carries 1 unit by the p. 54 rule "Unless otherwise stated, courses listed carry one unit of credit", which is also what the "Total of 13 courses" needs. [D09]
- **Department question (checked Dec 21, 2026):** What unit value does DSCI 471 carry? The major total counts courses (13), so the unit value does not change which courses a plan needs. Evidence: "DSCI 471 Senior Thesis" (no description or unit, p.88); "Total of 13 courses." (p.88) [Q013]

### expected_planner_output

**exact set of course units required, counted**

| # | Requirement | Units |
|---|---|---|
| 1 | DSCI 110 | 1 |
| 2 | DSCI 452 or DSCI 471 | 1 |
| 3 | CS 220 + CS 223 | 2 |
| 4 | CS 229 or CS 328 | 1 |
| 5 | CS 362 | 1 |
| 6 | MAT 121, 122, 217, 224, 327, 337 | 6 |
| 7 | one of CS 263, CS 315, DSCI 451, MAT 221, MAT 437 | 1 |
| — | **total** | **13** |

**catalogue_total**
"Total of 13 courses." (p. 88)

**derived_total**
2 + 4 + 6 + 1 = **13 courses**, treating every item as 1.00 unit.

**total_matches**
**Yes, on the face of it**, under Ambiguity A1 Reading 1 or Reading 2 (both give 13). [D08] Under Reading 3 — a student who takes DSCI 452 plus a non-451 elective plus DSCI 451 as a prerequisite — the real requirement is **14 courses** against a stated 13. Arithmetic: 13 + 1 (DSCI 451 as an unavoidable prerequisite not covered by the elective slot) = 14.
A second route to a mismatch: choosing **CS 315** at line 7 requires "one of Mat 243 or Mat 220" (p. 85), neither of which the major requires, giving 13 + 1 = **14 courses**. The catalogue admits this obliquely by calling MAT 243 "recommended" (p. 88).

**cognates**
The catalogue does **not** use the word "cognate" for this major. It presents three course groups — Data Science, Computer Science, Mathematics — and counts all of them inside the 13.
Required from outside the DSCI prefix, listed separately for a planner that reports cognates:
- Computer Science: CS 220, CS 223, one of CS 229/CS 328, CS 362 — **4 units**
- Mathematics: MAT 121, MAT 122, MAT 217, MAT 224, MAT 327, MAT 337 — **6 units**
- Elective, if a non-DSCI option is chosen: CS 263, CS 315, MAT 221 or MAT 437 — **1 unit**
- **Only 2 of the 13 units carry the DSCI prefix** (DSCI 110 and one of 452/471). This is the most out-sourced major in the assigned sections and a planner must not treat "Data Science" as a DSCI-prefix program.

**core_overlap** (only where the catalogue states it)
- DSCI 110 — "Partially satisfies the SM Knowledge in the Hanover Core. Satisfies the QL Skills in the Hanover Core. Partially satisfies the SM CCR. Satisfies the QL ACE." (p. 88); listed under SM (p. 38) and QL (p. 51).
- CS 220 — SM (p. 85; listed p. 38). CS 223 — SM (p. 85; listed p. 38).
- MAT 121 — SM (p. 39) and QL (p. 52). MAT 122 — SM (p. 39) and QL (p. 52). MAT 217 — SM (p. 39) and QL (p. 52).
- CS 263, if chosen at line 7 — PP and W2 (p. 85; listed pp. 37, 46).
- **Not in any Core list:** MAT 224, MAT 327, MAT 337, MAT 221, MAT 437, CS 229, CS 328, CS 362, CS 315, DSCI 451, DSCI 452, DSCI 471.
- **The SM requirement is "3 units in different disciplines; at least 1 course must include a natural-science laboratory or field-study experience (SL)" (p. 38).** The major delivers SM units in only **two** disciplines (DSCI and CS count as separate headings in the Core list, p. 38, plus MAT, so arguably three) and **no SL course at all**. A Data Science major must take at least one SL course entirely outside the major. This is the clearest Core gap in the program.

**free_electives**
35 − 13 = **22 units**, an **upper bound**.
It is an upper bound because DSCI 110 (SM + QL), CS 220/223 (SM) and MAT 121/122/217 (SM + QL) are stated to satisfy Core slots, so Core cost is partly absorbed; but the uncovered Core — LA (2), HS (2), PP (1 unless CS 263), RP (1), WL (2), SL (1), W1, W2 (unless CS 263), S, CP, HW — is roughly 11-12 units and must come out of the 22, leaving on the order of 10 genuinely free units. Double-counting is undetermined in the catalogue text.

**blocking_conditions**
- **"several of the required courses are only offered every second year"** (p. 88). The catalogue says this in the narrative but **does not say which courses**. Within the sections assigned here, the alternate-year CS courses are CS 233, CS 326, CS 340 and CS 345 (pp. 85-86) — **none of which is required by this major** — so the alternate-year courses referred to must be MAT or DSCI courses whose offering pattern is not stated in this section. A planner cannot build a four-year plan for this major from the catalogue alone. `external`.
- DSCI 110 prereq "MAT 101 or MAT 113 or MAT 121 (or above), or placement at the Ready for Precalculus level (or above)" (p. 88) — satisfiable by MAT 121, which is required; or by placement. `external` (placement test).
- CS 223 prereq CS 220 (p. 85).
- CS 229 prereq CS 220; CS 328 prereq CS 223 (pp. 85-86).
- CS 362 prereq "CS 220; MAT 101, MAT 113, MAT 121 (or above), placement ...; and one of DSCI 110, PSY 217, MAT 217, MAT 327, or ECO 257" (p. 86) — satisfied inside the major by DSCI 110, MAT 217 or MAT 327.
- DSCI 451 prereq "Permission of instructor" plus "Interested students should meet with their DSCI advisor well ahead of time to be considered for the course" (p. 88) — `external`, and a selective admission, not a registration.
- DSCI 452 prereq "Permission of instructor" (p. 88) — `external`. Both 451 and 452 are Purdue "The Data Mine" placements, so availability depends on an outside institution.
- CS 315, if chosen at line 7, prereq "220 and one of Mat 243 or Mat 220"; "Recommended by end of junior year" (p. 85).
- CS 263, if chosen at line 7, prereq "Sophomore standing" (p. 85).
- Timing advice: MAT 121 and DSCI 110 in the first year; "expeditious start on the computer science requirements" (p. 88) — advisory.
- Degree-level: 2.00 major GPA, max two D-range major courses, 50% of major at Hanover (p. 8); senior culminating experience (p. 8) — see Ambiguity A2.
- Fees: CS 220 and CS 223 both carry "Fee charged" (p. 85).

### notes_for_reviewer

1. **The DSCI 451/452 sequencing question decides whether this major is 13 or 14 courses.** See Ambiguity A1. It is the highest-value thing for a registrar to settle, because the catalogue's own total depends on it.
2. **MAT 243 is "recommended", not required** (p. 88) — but it is the prerequisite route into CS 315, which is itself both a listed elective and a second "recommended" course. A planner that promotes either to a requirement is wrong; a planner that offers CS 315 as an elective without surfacing its MAT prerequisite is also wrong.
3. **CS 229 and CS 328 cannot both count** (pp. 85-86). The choice at line 4 also determines the prerequisite chain: CS 229 needs only CS 220, while CS 328 needs CS 223.
4. **Only two of thirteen units are DSCI courses.** A planner keyed on prefix will badly misreport progress.
5. **No SL course is required**, yet the degree requires one (p. 38). Flag this on every Data Science plan.
6. **DSCI 471 has no description or prerequisite** (p. 88); with no unit stated it carries 1 unit by the p. 54 default. See Ambiguity A3. [D09]
7. **No Data Science minor exists.** The minor list on pp. 11-12 omits data science, and a "statistics" minor is listed there instead (p. 12) — defined in the Mathematics section, not here. A student asking for a "data science minor" must be told the catalogue has none and pointed at statistics or computer science.
8. **The Computer Science minor is open to a Data Science major.** The minor is CS 220, CS 223 plus three more CS units at 200 level or above (p. 84); p. 12 requires "At least ... 3 courses for a minor must be unique". The DS major shares CS 220 and 223, and the other three can be CS 231, 315, 321 or similar, which the major does not use. [D07]
9. **"Total of 13 courses"** is stated in courses, not units (p. 88), and every item is assumed 1.00. Two of the thirteen (DSCI 452, DSCI 471) state no unit, so each is 1 unit by the p. 54 default. [D09]
10. **The narrative lists five professional skills** ("Writing computer code...", "Being curious and creative problem solvers", "Being effective collaborators", "Facing down challenges", "Communicating results in writing, in visuals, and in spoken form", pp. 87-88). These are aspirational programme outcomes, not requirements, and are tied to **no** course or assessment in the catalogue. A planner should not surface them as outcomes it can verify.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| CS 220 | none printed | 1 unit (default, p.54) | 85 |
| CS 223 | Prerequisites: 220. | 1 unit (default, p.54) | 85 |
| CS 229 | Not open to students with prior credit in 328. Prerequisite: 220. | 1 unit (default, p.54) | 85 |
| CS 231 | Prerequisites: 220; | 1 unit (default, p.54) | 85 |
| CS 233 | Prerequisite: 223. Offered alternate years. | 1 unit (default, p.54) | 85 |
| CS 263 | Prerequisite: Sophomore standing. Identical to ENGR 263 and PHI 263. | 1 unit (default, p.54) | 85 |
| CS 315 | Recommended by end of junior year. Prerequisites: 220 and one of Mat 243 or Mat 220. | 1 unit (default, p.54) | 85 |
| CS 326 | Prerequisite: CS 223. Offered alternate years. | 1 unit (default, p.54) | 86 |
| CS 328 | Not opent to students with prior credit in 229. | 1 unit (default, p.54) | 86 |
| CS 340 | Prerequisite: 223 and 231. Offered alternate years. | 1 unit (default, p.54) | 86 |
| CS 345 | Prerequisite: 223 and 231. Offered alternate years. | 1 unit (default, p.54) | 86 |
| CS 362 | Prerequisites: CS 220; | 1 unit (default, p.54) | 86 |
| CS 408 | Prerequisite: permission of the supervising instructor. 0.50 unit. | 0.50 unit (stated) | 87 |
| CS 497 | Prerequisite: 461. 0.50 unit. | 0.50 unit (stated) | 87 |
| DSCI 110 | Prerequisite: MAT 101 or MAT 113 or MAT 121 (or above), or placement at the Ready for Precalculus level (or above). | 1 unit (default, p.54) | 88 |
| DSCI 451 | Prerequisite: Permission of instructor. | 1 unit (default, p.54) | 88 |
| DSCI 452 | Prerequisite: Permission of instructor. | 1 unit (default, p.54) | 88 |
| DSCI 471 | none printed | 1 unit (default, p.54) | 88 |
| ECO 257 | Prerequisite: 113 or 114. | 1 unit (default, p.54) | 90 |
| ENGR 408 | none printed | 0.50 unit (stated) | 102 |
| ENGR 471 | none printed | 1 unit (default, p.54) | 103 |
| MAT 101 | Not open to students with prior credit in MAT113 or MAT121 or above. | 0.50 unit (stated) | 139 |
| MAT 113 | Prerequisite: MAT 101, placement at the Ready for Precalculus level, or concurrent enrollment in MAT 101. | 1 unit (default, p.54) | 139 |
| MAT 121 | Prerequisite: MAT 113, or placement at the Ready for Calculus level. | 1 unit (default, p.54) | 139 |
| MAT 122 | Prerequisite: 121 or equivalent college course, or placement via departmental placement test. | 1 unit (default, p.54) | 139 |
| MAT 217 | none printed | 1 unit (default, p.54) | 139 |
| MAT 220 | none printed | 1 unit (default, p.54) | 139 |
| MAT 221 | Prerequisite: 122 or equivalent. | 1 unit (default, p.54) | 140 |
| MAT 224 | Prerequisite: 121. | 1 unit (default, p.54) | 140 |
| MAT 243 | Prerequisite MAT 101 MAT 113, MAT 121 (or above), or placement at the Ready for Precalculus level or above, or concurrent enrollment in MAT 101. | 1 unit (default, p.54) | 140 |
| MAT 327 | Prerequisite: 122. | 1 unit (default, p.54) | 140 |
| MAT 337 | Prerequisite: MAT 217 or MAT 327. | 1 unit (default, p.54) | 140 |
| MAT 437 | Prerequisite: 327. Offered on demand. | 1 unit (default, p.54) | 141 |
| PSY 217 | none printed | 1 unit (default, p.54) | 157 |
