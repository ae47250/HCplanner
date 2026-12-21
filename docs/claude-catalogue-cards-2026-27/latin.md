# Derived requirements — Latin (catalogue pages 136–138)

Programs found in this section: **2** (Latin major, Latin minor).

Scope note: the section file also reproduces the Mathematics program text that begins on page 138. Those programs are adjudicated in `mathematics.md`, not here.

Shared-frame constants used below (from the college rules): graduation requires "a minimum of 35 course units, at least 17 of which must be taken at Hanover College" (p. 7); "at least 50 percent of courses in a major area of study must be taken at Hanover College" (p. 10); "At least 7 courses for a major and 3 courses for a minor must be unique" when two programs are combined (p. 12); "Unless otherwise stated, courses listed carry one unit of credit" (p. 54); Directory-wide course conventions: "Directed Study courses (307, 1/2 unit; 370, one unit)" (p. 54).

---

## Program 1

### name
Latin

### type
major-BA

(The catalogue lists "Latin" among the majors on p. 9 and states on p. 10: "If a major listed in the Catalog does not mention a Bachelor of Science option, the default is that the major leads to a Bachelor of Arts degree." The Latin entry mentions no BS option.)

### pages
137 (requirement text); 137–138 (LAT course descriptions)

### verbatim

1. "Major: Four 300-level LAT courses, CLA 100, 225, 252, 401, LAT 471 (culminating experience); LAT 499 with passing grade." — p. 137
2. "Total of 9.5 major courses." — p. 137
3. "Specifically designed for EDU students seeking licensure in IN as a secondary school Latin teacher." — p. 137
4. "Prerequisite: LAT 115." (LAT 116) — p. 137
5. "Prerequisite: LAT 116." (LAT 217) — p. 137
6. "Prerequisite: LAT 217." (LAT 218) — p. 137
7. "Prerequisite: LAT 217. Offered every third year." (LAT 320) — p. 137
8. "Prerequisite: LAT 218." (LAT 321) — p. 137
9. "Prerequisite: LAT / 218." (LAT 324; the prerequisite clause is split by the page break between p. 137 and p. 138) — p. 137–138
10. "Course can be repeated for credit." (LAT 321) — p. 137
11. "Course can be repeated for credit." (LAT 324) — p. 138

### requirements

1. `N units from PREFIX` — **4 units from LAT, 300 level or higher**. unit_value: 4.0. status: **ambiguous** (see Ambiguity A1: LAT 307 Directed Study is a 300-numbered LAT course but carries 0.50 unit, so "four 300-level LAT courses" can be four courses that sum to 3.5 units).
2. `all of: CLA 100, CLA 225, CLA 252, CLA 401`. unit_value: 3.5 (CLA 401 is "0.50 unit", p. 79; the other three are 1 unit by the p. 54 default). status: **external** — courses outside the LAT prefix that the Latin major names directly (the catalogue does not call them cognates), described in the Classical Studies section. [D21] [V-D21]
3. `all of: LAT 471`. unit_value: 1.0. status: exact. This is the named culminating experience.
4. `all of: LAT 499` with a passing grade. unit_value: **1.0 (p. 54 default; no unit stated)**. status: **ambiguous** (see Ambiguity A2). [D21] LAT 499 appears nowhere in the LAT course list on pp. 137–138; no unit value, no description, no prerequisite.

### alternatives

**Requirement 1 — four 300-level LAT courses.** The complete set of 300-level LAT courses printed on pp. 137–138 is:

- LAT 307 Directed Study (p. 137) — 0.50 unit by the p. 54 convention; no description, no prerequisite printed
- LAT 320 Medieval Latin (p. 137) — prerequisite LAT 217; offered every third year
- LAT 321 Latin Poetry (p. 137) — prerequisite LAT 218; repeatable for credit
- LAT 324 Latin Prose (pp. 137–138) — prerequisite LAT 218; repeatable for credit
- LAT 360 Special Topics (p. 138) — no description, no prerequisite printed
- LAT 370 Directed Study (p. 138) — 1 unit by the p. 54 convention

Because LAT 321 and LAT 324 are each expressly repeatable ("Course can be repeated for credit", pp. 137 and 138), the four 300-level courses need not be four *distinct* course numbers. Fully expanded, the admissible selections are every multiset of size four drawn from {307, 320, 321 (repeatable), 324 (repeatable), 360, 370}. Enumerating the 1-unit-only selections that reach 4.0 units from distinct numbers: {320, 321, 324, 360}, {320, 321, 324, 370}, {320, 321, 360, 370}, {320, 324, 360, 370}, {321, 324, 360, 370}. Enumerating with repeats (1-unit courses only), the admissible 4.0-unit selections additionally include every multiset in which 321 appears 2, 3 or 4 times and/or 324 appears 2, 3 or 4 times, the remaining slots filled from {320, 360, 370}: 321×4; 324×4; 321×3 + one of {320, 324, 360, 370}; 324×3 + one of {320, 321, 360, 370}; 321×2 + 324×2; 321×2 + two distinct from {320, 360, 370} (3 pairs); 321×2 + 324 + one of {320, 360, 370} (3); 324×2 + two distinct from {320, 360, 370} (3); 324×2 + 321 + one of {320, 360, 370} (3). Any selection that includes LAT 307 reaches only 3.5 units and is therefore admissible on a course-count reading but not on a unit reading (Ambiguity A1).
- type `open`: none. The Latin entry contains no petition or "or others" clause.

**Requirement 2 — CLA 100, 225, 252, 401.** No alternatives. The text lists the four as a closed conjunction with no "or".

**Requirement 3 — LAT 471.** No alternatives. Unlike most Hanover majors, the Latin entry offers no "461 or 471" choice.

**Requirement 4 — LAT 499.** No alternatives stated.

### ambiguities

**A1. Does "Four 300-level LAT courses" mean four course registrations or 4.0 units?**

- Reading 1: four registrations, whatever their unit values. On this reading a student may satisfy it with LAT 307 (0.50 unit) + three 1-unit courses = 3.5 units.
- Reading 2: 4.0 units of 300-level LAT work, so LAT 307 can only be half of one slot.
- Judgement: **Reading 2 is correct**, because the catalogue's own total is given in units with a fraction — "Total of 9.5 major courses" (p. 137) — and 9.5 is only reachable if the four 300-level courses contribute exactly 4.0 (4.0 + 3.5 CLA + 1.0 LAT 471 + 1.0 LAT 499 = 9.5) [D21]. Under Reading 1 with LAT 307 included the total would be 9.0, which contradicts the printed total. The deciding words are "Total of 9.5".
- **No open question (checked Dec 21, 2026): the earlier doubt was the card writer's guess, not catalogue text.** LAT 307 is 0.50 unit by the college rule "Directed Study courses (307, 1/2 unit; 370, one unit)" (p.54), and it is literally a 300-level LAT course; the 9.5 total still requires the four 300-level courses to make 4.0 units. [V-Q109] The writer's 9.5 arithmetic also treats CLA 401 as 1 unit, but CLA 401 is 0.50 unit. Evidence: "LAT 307 Directed Study" (p.137, no unit stated); "Four 300-level LAT courses" (p.137); "CLA 401 Seminar for Majors ... 0.50 unit" (p.79) [Q109]

**A2. What unit value does LAT 499 carry, and is it a course?**

- Reading 1: LAT 499 carries 0.5 unit. This is the only value that reconciles the itemised requirements (9.0 units) with "Total of 9.5 major courses" (p. 137).
- Reading 2: LAT 499 carries 0 units (a non-credit comprehensive evaluation requirement), and the 0.5 residual belongs somewhere else — e.g. one of CLA 100/225/252/401 is a 0.5-unit course, or one of the four 300-level courses is LAT 307.
- Reading 3: LAT 499 carries 0.25 unit, by analogy with "MAT 496 Major Comprehensive Evaluation. … 0.25 unit." (p. 141), leaving 0.25 unaccounted for.
- Judgement: **LAT 499 carries 1.0 unit, not 0.5.** CLA 401 is "0.50 unit" (p. 79), so the listed items other than LAT 499 sum to 8.5, and LAT 499 at the p. 54 default of 1 unit gives the printed 9.5. [D21]
- **Department question (checked Dec 21, 2026):** What unit value does LAT 499 carry, and when is it taken? (Listed items sum to 8.5 units because CLA 401 is 0.50 unit, so 9.5 only reconciles if LAT 499 is 1 unit.) Evidence: "LAT 499 with passing grade. Total of 9.5 major courses." (p.137); "CLA 401 ... 0.50 unit" (p.79); "CLA 499 Major Comprehensive Evaluation" (p.79, no unit stated) [Q110]

**A3. Does "Four 300-level LAT courses" permit the same course twice?**

- Reading 1: yes — LAT 321 and LAT 324 each say "Course can be repeated for credit" (pp. 137, 138), and nothing in the major text forbids it.
- Reading 2: no — "Four 300-level LAT courses" implies four different courses.
- Judgement: **Reading 1 is the literal reading and I judge it correct**, because the repeatability sentences are printed in the course descriptions of courses that are themselves the only reliably-offered 300-level LAT content courses (320 is offered every third year). The words that decide it are "Course can be repeated for credit", which would have no function in a department whose only 300-level requirement forbade repeats.
- **Registrar question, the catalogue reads two ways (checked Dec 21, 2026):** Reading 1: a repeat of LAT 321 or 324 earns new credit and counts as another of the four. Reading 2: the college repeat rule caps all attempts at one unit, so it counts once. Evidence: LAT 321: "Course can be repeated for credit." (p.137); LAT 324: "Course can be repeated for credit." (p.138); "A maximum of one course unit will be used for all attempts" (p.15) [Q111]

**A4. Are CLA 100, 225, 252 and 401 counted inside the 9.5 total or outside it?**

- Reading 1: inside. 4.0 (300-level LAT) + 3.5 (CLA, with CLA 401 at 0.50) + 1.0 (471) + 1.0 (499) = 9.5, matching the printed total. [D21]
- Reading 2: outside, as the Mathematics entry does on the next page ("Total of 11.25 major courses, plus 1 cognate = 12.25", p. 138).
- Judgement: **Reading 1**. The Latin entry does not use the word "cognate" at all and its total is only reachable with the CLA courses included. The deciding evidence is the arithmetic plus the contrast with the explicit "plus 1 cognate" phrasing used one page later.
- **Settled by the catalogue (checked Dec 21, 2026):** The CLA courses are listed in the Major line itself, so they are major courses and count in the major GPA. Evidence: "Major: Four 300-level LAT courses, CLA 100, 225, 252, 401, LAT 471 (culminating experience)" (p.137); "minimum grade point average of 2.0 in their major courses" (p.8) [Q112]

### expected_planner_output

**Exact set of course units required, counted**

| # | Requirement | Units |
|---|---|---|
| 1 | Four 300-level LAT courses | 4.00 |
| 2 | CLA 100 | 1.00 |
| 3 | CLA 225 | 1.00 |
| 4 | CLA 252 | 1.00 |
| 5 | CLA 401 | 0.50 (p. 79) [D21] |
| 6 | LAT 471 (culminating experience) | 1.00 |
| 7 | LAT 499 (passing grade) | 1.00 (p. 54 default) [D21] |
| | **Total** | **9.50** |

**catalogue_total**: "Total of 9.5 major courses." (p. 137)

**derived_total**: 9.50 (4.0 + 1.0 + 1.0 + 1.0 + 0.5 + 1.0 + 1.0). Without LAT 499 the lines sum to 8.50. [D21]

**total_matches**: Yes. CLA 401 is 0.50 unit (p. 79) and LAT 499 is 1 unit by the p. 54 default, so the lines sum to the printed 9.5. [D21]

**cognates** (required courses outside the LAT prefix):
- CLA 100 (p. 137) — unit value not printed in this section
- CLA 225 (p. 137) — unit value not printed in this section
- CLA 252 (p. 137) — unit value not printed in this section; note the Medieval-Renaissance entry on p. 141 calls this course "CLA/HIS 252", i.e. it is cross-listed with History
- CLA 401 (p. 137) — 0.50 unit (p. 79) [D21]

Unlike Mathematics (p. 138), the Latin entry does not label these as cognates and appears to count them inside the 9.5 total.

**core_overlap** (only where the catalogue states it)
- LAT 115: "Partially satisfies the WL Knowledge in the Hanover Core. Partially satisfies WL CCR." (p. 137) — also listed under "5. World Languages and Cultures (WL)" (p. 41)
- LAT 116: "Partially satisfies the WL Knowledge in the Hanover Core. Partially satisfies WL CCR." (p. 137) — also listed under WL (p. 41)
- LAT 217: "Partially satisfies the WL Knowledge in the Hanover Core. fPartially satisfies WL CCR." (p. 137; the stray "f" is in the catalogue) — also listed under WL (p. 41)
- LAT 218: "Partially satisfies the WL Knowledge in the Hanover Core. Satisfies the W2 Skills in the Hanover Core. Partially satisfies the WL CCR. Satisfies the W2 ACE." (p. 137) — also listed under WL (p. 41) and under "Writing 2 (W2)" (p. 47)
- LAT 320: "Partially satisfies the WL Knowledge in the Hanover Core. Partially satisfies WL CCR." (p. 137) — also listed under WL (p. 41)
- LAT 321: "Partially satisfies the WL Knowledge in the Hanover Core. Partially satisfies WL CCR." (p. 137) — also listed under WL (p. 41)
- LAT 324: "Partially satisfies the WL Knowledge in the Hanover Core. Partially satisfies WL CCR." (p. 138) — also listed under WL (p. 41)
- **None of the four required CLA courses, LAT 471 or LAT 499 carries any stated Core designation in this section.**

Consequence a planner must show: the Hanover Core WL requirement is "a 2-course sequence (2 units)" (p. 28) and specifically "2-unit sequence in the same language" (p. 40). Every 300-level LAT course "partially satisfies" WL, so the four 300-level courses can cover WL in full. The W2 Skills slot is reachable only through LAT 218, which the major does **not** require.

**free_electives**: 35 − 9.50 = **25.50**, stated as an **upper bound**. It is an upper bound for two reasons: (a) the prerequisite chain in the blocking conditions below forces up to 4 additional LAT units (115, 116, 217, 218) that are not inside the 9.5; (b) whether LAT courses double-count toward the WL Core slot is not resolved by the catalogue for the major as a whole. A student entering at LAT 115 faces 9.50 + 4.00 = 13.50 units and therefore 35 − 13.50 = **21.50** free electives — the realistic lower bound.

**blocking_conditions**
- LAT 116 requires LAT 115 (p. 137).
- LAT 217 requires LAT 116 (p. 137).
- LAT 218 requires LAT 217 (p. 137).
- LAT 320 requires LAT 217 (p. 137).
- LAT 321 requires LAT 218 (p. 137).
- LAT 324 requires LAT 218 (pp. 137–138).
- **Net effect**: every 300-level LAT content course sits behind LAT 217 at minimum, and 321/324 behind LAT 218. A student with no prior Latin must take LAT 115 → 116 → 217 → 218 (4 units, none of them inside the major total) before most of requirement 1 is reachable. That is a four-term chain; combined with "offered every third year" for LAT 320 it constrains when the plan works, not merely what it contains.
- LAT 320 "Offered every third year" (p. 137) — alternate-cycle offering; a student cannot assume it is available in any given year.
- CLA 100, 225, 252, 401 prerequisites: not printed in this section — unresolved.
- Senior-year rule: "All majors must, during their senior year, complete a senior culminating experience" (p. 10), which here is LAT 471.
- GPA rules: "Students must earn a minimum grade point average of 2.0 in their major courses, including all courses in the department of the major, and any required cognate courses" (p. 10); "No more than two courses in which a student has earned a grade in the D range may be counted toward the fulfillment of a major" (p. 10).
- Residency: "At least 50 percent of courses in a major area of study must be taken at Hanover College" (p. 10).
- Declaration deadline: "The first major must be declared no later than the Friday before Winter Term Break of the sophomore year" (p. 10).
- LAT 499 "with passing grade" (p. 137) — a pass condition, not merely a registration.

### notes_for_reviewer

1. **LAT 499 does not exist in the course list.** pp. 137–138 list LAT 115, 116, 217, 218, 307, 320, 321, 324, 360, 370 — and nothing numbered 499. The major nonetheless requires "LAT 499 with passing grade" (p. 137). A planner that validates course codes against the catalogue's own course list will reject a required course. Compare MUS 499 (p. 144) and MAT 496 (p. 141), which *are* listed; MAT 496 carries 0.25 unit and MUS 499 carries no stated unit. With no unit stated, LAT 499 is 1 unit by the p. 54 default, which is what the 9.5 total needs. [D21]
2. **The 9.5 total silently excludes the 4-unit language sequence.** A planner that reports "9.5 units" to a student who has never taken Latin understates the real cost by 4 units, because LAT 321 and LAT 324 require LAT 218, which requires 217, which requires 116, which requires 115. The major text never mentions 115–218.
3. **The minor's exclusion clause appears to contradict the college rule against same-discipline minors.** The minor says "With the exception of courses specifically required for a student's major, no other Latin course may be counted both toward this minor and toward the student's major itself" (p. 137). But p. 12 states "A student may not elect a minor in the discipline in which he or she is majoring." If "the student's major" means the Latin major, the clause describes a combination p. 12 forbids. The sensible reading is that it addresses a student majoring in a *neighbouring* discipline (Classical Studies, Education) whose major requires Latin courses — but the catalogue does not say so.
4. **CLA 252 is cross-listed.** p. 141 writes it as "CLA/HIS 252". A planner that treats CLA 252 and HIS 252 as different courses will either double-count it or fail to match a transcript that records the HIS side.
5. **Secondary-licensure framing is not a declarable track.** "Specifically designed for EDU students seeking licensure in IN as a secondary school Latin teacher" (p. 137) describes the whole major, not a concentration within it. There is no second Latin major variant; the Latin major *is* the licensure-shaped major. A planner must not offer a "general Latin" alternative, and should flag that non-licensure students get a major built around four CLA courses they may not want.
6. **No 461 option.** Most Hanover majors in neighbouring entries offer "461 or 471 (culminating experience)". Latin offers LAT 471 only (p. 137), and there is no LAT 461 in the course list. A planner that generalises the "461 or 471" pattern across departments will offer a course that does not exist.
7. **LAT 307 and LAT 370 have no printed description, prerequisite or unit value in this section.** Their unit values come only from the general convention on p. 54 ("307, 1/2 unit; 370, one unit"). LAT 360 Special Topics likewise has no printed unit value and falls back to the p. 54 default of one unit.
8. **CCR/ACE designations apply to a different cohort.** Every LAT designation is printed twice, once as "Hanover Core" and once as "CCR"/"ACE". p. 53 states that CCRs and ACEs "still apply to current students who entered the College prior to Fall 2026", and that their full course lists are *not in the catalogue* ("see www.hanover.edu/academics/registrar"). A planner must not treat the two designations as interchangeable: the CCR scheme includes a "Health and Fitness Applied (AF): 2 activity classes" requirement (p. 53) that the Hanover Core does not, and the Hanover Core includes Health and Wellness (HW) and First-Year Seminar (FY, .5 unit, p. 27) that the CCR scheme does not.

---

## Program 2

### name
Latin minor

### type
minor

### pages
137

### verbatim

1. "Minor: Any four courses in Latin beyond LAT 115 or its equivalent." — p. 137
2. "With the exception of courses specifically required for a student's major, no other Latin course may be counted both toward this minor and toward the student's major itself." — p. 137
3. "Total of 4 minor courses." — p. 137

### requirements

1. `N units from PREFIX` — **4 units from LAT, excluding LAT 115**, i.e. any LAT course numbered above 115 (or satisfying 115 by equivalent). unit_value: 4.0. status: **ambiguous** (see Ambiguity B1 on "beyond", and B2 on courses vs units).
2. Exclusivity condition: a LAT course used for this minor may not also be used for the student's major unless that course is "specifically required for a student's major". unit_value: 0 (a constraint, not a unit). status: **ambiguous** (see Ambiguity B3) and **external** — determining which courses are "specifically required" for another major requires reading that other major's text.

### alternatives

**Requirement 1 — four courses in Latin beyond LAT 115.** Fully expanded, the complete set of LAT courses on pp. 137–138 other than LAT 115 is:

- LAT 116 Introduction to Classical Latin II — 1.0 unit; prerequisite LAT 115
- LAT 217 Intermediate Latin I — 1.0 unit; prerequisite LAT 116
- LAT 218 Intermediate Latin II — 1.0 unit; prerequisite LAT 217
- LAT 307 Directed Study — 0.50 unit (p. 54 convention)
- LAT 320 Medieval Latin — 1.0 unit; prerequisite LAT 217; offered every third year
- LAT 321 Latin Poetry — 1.0 unit; prerequisite LAT 218; repeatable for credit
- LAT 324 Latin Prose — 1.0 unit; prerequisite LAT 218; repeatable for credit
- LAT 360 Special Topics — 1.0 unit (p. 54 default); no prerequisite printed
- LAT 370 Directed Study — 1.0 unit (p. 54 convention)

Every 4-element selection from this set of nine is admissible on the face of the text, subject to the prerequisite chain. Because LAT 321 and LAT 324 are repeatable ("Course can be repeated for credit", pp. 137, 138), selections with repeats are also admissible on the literal reading.

Enumerating the 126 four-element subsets of a nine-element set is not informative; what is load-bearing is that the text imposes **no floor, no ceiling and no distribution**. There is no requirement that any of the four be at the 200 or 300 level, and no requirement that they be distinct. The minimal-effort path is LAT 116, 217, 218 plus one more — three of which are the ordinary language sequence.

- type `open`: **"or its equivalent"** (p. 137) applied to LAT 115 is an open alternative. The catalogue does not say what counts as equivalent; the credit rules admit Advanced Placement (p. 12), Cambridge International Examinations (p. 13), dual credit (p. 13), International Baccalaureate (p. 13) and transfer credit (pp. 13–14), and By-Pass Credit (p. 12) permits bypassing a prerequisite entirely. None of these is enumerated in the Latin entry.

**Requirement 2 — exclusivity.** The single stated exception is "courses specifically required for a student's major" (p. 137). No list of such courses is given; this is open by construction.

### ambiguities

**B1. What does "beyond LAT 115" mean?**

- Reading 1: numbered higher than 115 — i.e. LAT 116 and above may count, LAT 115 may not.
- Reading 2: taken after LAT 115 has been completed or placed out of — i.e. LAT 115 is a prerequisite to the minor, and the four counted courses come after it.
- Reading 3: beyond the *level* of LAT 115, i.e. only courses above the introductory level, which could be read to exclude LAT 116 as well since both are titled "Introduction to Classical Latin".
- Judgement: **Readings 1 and 2 coincide in practice and I judge them correct together.** The deciding words are "or its equivalent": that phrase attaches to a course a student might have *satisfied elsewhere*, which only makes sense if LAT 115 is a threshold to be cleared, not a course to be counted. Reading 3 fails because LAT 116's own prerequisite is "LAT 115" (p. 137), so the catalogue treats 116 as the next step beyond 115 rather than as part of it.
- **Settled by the catalogue (checked Dec 21, 2026):** Any Latin course numbered beyond LAT 115 counts, LAT 116 included, whatever the student's starting point; the catalogue has no Latin placement rule. Evidence: "Any four courses in Latin beyond LAT 115 or its equivalent." (p.137); LAT 116 "Prerequisite: LAT 115." (p.137) [Q113]

**B2. Four courses or 4.0 units?**

- Reading 1: four registrations. LAT 307 (0.50 unit) would then be a full slot and the minor could be completed with 3.5 units.
- Reading 2: 4.0 units.
- Judgement: **Reading 1 is the literal reading; Reading 2 is the defensible one, and I cannot resolve it from the text.** The words "Any four courses in Latin" and "Total of 4 minor courses" (p. 137) both count *courses*, not units, and unlike the major there is no fractional total to force a unit reading. This is a genuine ambiguity, and it bites: a student using LAT 307 plus three 1-unit courses completes "four courses" at 3.5 units.
- **Registrar question, the catalogue reads two ways (rechecked Dec 21, 2026):** LAT 307 is 0.50 unit by the college rule "Directed Study courses (307, 1/2 unit ...)" (p.54), so the worry stands: Reading A, LAT 307 fills one of the "four courses" (3.5 units); Reading B, the minor needs 4.0 units. [V-Q114] Evidence: "Any four courses in Latin beyond LAT 115" ... "Total of 4 minor courses." (p.137); "LAT 307 Directed Study" (p.137, no unit stated) [Q114]

**B3. Whose major does the exclusivity clause govern?**

- Reading 1: a student majoring in Latin. Then the clause is dead letter, because p. 12 says "A student may not elect a minor in the discipline in which he or she is majoring."
- Reading 2: a student majoring in another discipline whose major requires Latin courses — Classical Studies, or the secondary-education Latin licensure path. Then "courses specifically required for a student's major" are the Latin courses that major names, and those alone may double-count.
- Judgement: **Reading 2 is correct.** The deciding words are "the exception of courses specifically required for a student's major": a Latin major's Latin courses are *all* specifically required, so under Reading 1 the exception would swallow the rule and the sentence would say nothing. Reading 2 gives the sentence work to do.
- **Settled by the catalogue (checked Dec 21, 2026):** The clause applies to whatever the student's major is: Latin courses that major names may double-count, no other Latin course may. The college 3-unique rule applies on top. Evidence: "With the exception of courses specifically required for a student's major, no other Latin course may be counted both toward this minor and toward the student's major itself." (p.137); "3 courses for a minor must be unique" (p.12) [Q115]

### expected_planner_output

**Exact set of course units required, counted**

| # | Requirement | Units |
|---|---|---|
| 1 | Four LAT courses above LAT 115 | 4.00 |
| | **Total** | **4.00** |

**catalogue_total**: "Total of 4 minor courses." (p. 137)

**derived_total**: 4.00 (reading "courses" as 1.0 unit each per p. 54).

**total_matches**: Yes on a unit reading. On a strict course-count reading the floor could be as low as 3.50 units (three 1-unit courses + LAT 307), in which case the catalogue's "4 minor courses" is satisfied at 3.50 units — a 0.50-unit gap between the stated count and the units actually consumed. This is Ambiguity B2, and a planner must pick one and say which.

**cognates**: **None.** Every counted course carries the LAT prefix. Note the contrast with the Latin major, which is half CLA courses.

**core_overlap** (only where the catalogue states it)
- LAT 116, 217, 320, 321, 324: each "Partially satisfies the WL Knowledge in the Hanover Core" and "Partially satisfies WL CCR" (pp. 137–138).
- LAT 218: additionally "Satisfies the W2 Skills in the Hanover Core" and "Satisfies the W2 ACE" (p. 137).
- LAT 307, 360, 370: **no Core designation printed.**
- The Hanover Core WL slot requires a "2-unit sequence in the same language" (p. 40). Any two of the designated LAT courses can cover it, so the 4-unit minor can absorb the entire WL Core requirement and still leave 2 units. A minor that includes LAT 218 additionally clears the W2 Skills slot.

**free_electives**: 35 − 4.00 = **31.00**, stated as an **upper bound**. It is an upper bound because (a) a student with no prior Latin must also take LAT 115 (1 unit), which the minor does not count, giving 35 − 5.00 = 30.00; and (b) whether the WL double-count is realised depends on which four courses are chosen.

**blocking_conditions**
- Threshold: LAT 115 "or its equivalent" (p. 137) must be cleared before the four counted courses — an external condition when satisfied by placement, AP, IB, CIE, dual or transfer credit.
- Prerequisite chain: LAT 116 ← 115; LAT 217 ← 116; LAT 218 ← 217; LAT 320 ← 217; LAT 321 ← 218; LAT 324 ← 218 (pp. 137–138). Four courses above 115 that include any of 320/321/324 therefore require a sequence spanning at least three terms.
- LAT 320 "Offered every third year" (p. 137).
- "At least 50 percent of courses in a minor area of study must be taken at Hanover College" (p. 11) — with only four courses, at most two may transfer.
- "A minimum cumulative grade-point average of 2.00 in the minor, including all courses in the department of the minor and any required cognate courses must be achieved in order for the minor to be designated officially" (p. 12). Note this counts *all* LAT courses on the transcript, not just the four counted.
- "A student may not elect a minor in the discipline in which he or she is majoring" (p. 12) — bars the Latin major from this minor.
- "At least … 3 courses for a minor must be unique" when combined with another program (p. 12). With a 4-course minor, only one course may overlap another program.
- "A minor must be formally declared prior to the student's graduation" (p. 12).

### notes_for_reviewer

1. **This is the loosest minor in the section: no level floor, no distribution, no capstone.** Four courses above LAT 115, nothing more. A planner can satisfy it with LAT 116, 217, 218 and one 300-level course — i.e. the ordinary language sequence plus one. Reviewers should check whether that is the department's intent or an omission, because the Mathematics minor one page later does impose a level floor ("three others at the 200 level or above", p. 138).
2. **The 0.50-unit trap.** LAT 307 is a 300-numbered LAT course carrying 0.50 unit by the p. 54 convention. It qualifies as "a course in Latin beyond LAT 115" on the face of the text. A planner counting registrations will mark the minor complete at 3.50 units.
3. **The exclusivity clause names no majors and provides no list.** "Courses specifically required for a student's major" (p. 137) cannot be evaluated without reading every other major's requirement text. A planner must treat this as unresolvable from the Latin entry and defer to the stricter, mechanically checkable college rule on p. 12 ("At least … 3 courses for a minor must be unique").
4. **Repeatability interacts badly with a 4-course minor.** LAT 321 and LAT 324 are each repeatable for credit (pp. 137, 138). On the literal text, LAT 116 + 217 + 321 + 321 is a complete Latin minor. Reviewers should check whether the department intends repeats to count.
5. **No culminating experience and no comprehensive evaluation**, consistent with minors generally; LAT 471 and LAT 499 belong to the major only.
6. **Same CCR/ACE cohort caveat as the major** — see note 8 under Program 1.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| CLA 100 | Offered alternate years. | 1 unit (default, p.54) | 76 |
| CLA 225 | Identical to ARTH225. | 1 unit (default, p.54) | 77 |
| CLA 252 | Identical to His 252. Offered alternate years. | 1 unit (default, p.54) | 78 |
| CLA 401 | none printed | 0.50 unit (stated) | 79 |
| CLA 499 | none printed | 1 unit (default, p.54) | 79 |
| HIS 252 | Identical to CLA 252. Offered alternate years. | 1 unit (default, p.54) | 129 |
| LAT 115 | none printed | 1 unit (default, p.54) | 137 |
| LAT 116 | Prerequisite: LAT 115. | 1 unit (default, p.54) | 137 |
| LAT 217 | Prerequisite: LAT 116. | 1 unit (default, p.54) | 137 |
| LAT 218 | Prerequisite: LAT 217. | 1 unit (default, p.54) | 137 |
| LAT 307 | none printed | 0.5 unit (Directed Study 307, p.54) | 137 |
| LAT 320 | Prerequisite: LAT 217. Offered every third year. | 1 unit (default, p.54) | 137 |
| LAT 321 | Course can be repeated for credit. Prerequisite: LAT 218. | 1 unit (default, p.54) | 137 |
| LAT 324 | Prerequisite: LAT 218. Course can be repeated for credit. | 1 unit (default, p.54) | 137 |
| LAT 360 | none printed | 1 unit (default, p.54) | 138 |
| LAT 370 | none printed | 1 unit (Directed Study 370, p.54) | 138 |
| LAT 461 | no course entry in the 2026-27 catalogue | | |
| LAT 471 | no course entry in the 2026-27 catalogue | | |
| LAT 499 | no course entry in the 2026-27 catalogue | | |
| MAT 496 | none printed | 0.25 unit (stated) | 141 |
| MUS 499 | none printed | 1 unit (default, p.54) | 144 |
