# Derived Requirements — Environmental Science (catalogue pages 108–110)

Source file: `/home/claude/review/sections/environmental-science.txt`
Shared frame used: `college-rules.txt` (35 course units, p.7; major rules, p.8; minor rules, pp.11–12), `core-rules.txt` (Core slot structure, pp.27–29).

**Programs found in this section: 5**
1. Environmental Science, B.A. — Environmental Biology track
2. Environmental Science, B.A. — Environmental Geology track
3. Environmental Science, B.A. — Geochemistry track
4. Environmental Science, B.A. — Geophysics track
5. Environmental Science minor

**Program-shell note.** The catalogue defines one Environmental Science major with a forced choice of one of four tracks: "In addition, students must elect one of four tracks: Environmental Biology, Environmental Geology, Geochemistry, or Geophysics." and "Students cannot major in more than one track in the Environmental Science major." (pp.109, 108). The tracks differ in required courses, cognates, culminating-experience eligibility and total units, so each is adjudicated as a separate declarable program. The catalogue names no B.S. option, so by college-rules.txt p.10 all four are B.A.

**Track-name instability (affects matching).** The requirement text on p.109 names the tracks "Environmental Biology, Environmental Geology, Geochemistry, or Geophysics", but the prose on p.108 and the course descriptions on p.110 use "Env Geochemistry", "Env Geophysics", "Env Environmental Biology" and "Environmental Geology track". ENV 408/409 read "Only available to students majoring in Env Geochemistry or Geophysics" (p.110). Treat "Geochemistry" and "Env Geochemistry" as the same track; likewise "Geophysics"/"Env Geophysics".

**Core courses shared by all four tracks (p.109).**
Verbatim: "ENV 201 (must be taken in the freshman or sophomore year); ENV 265; ENV 401 (must be taken in the senior year); and either ENV 408-409*, ENV 457 or ENV 471 (culminating experience), are core courses required of all Environmental Science majors. [* The ENV 408-409 option is only available to majors in the Environmental Geochemistry or Environmental Geophysics tracks.]" (p.109)

Unit values from the course descriptions: ENV 201 = "0.25 unit" (p.110); ENV 401 = "0.25 unit" (p.110); ENV 408 = "0.50 unit" and ENV 409 = "0.50 unit" (p.110); ENV 265 is stated as "A one credit foundation course" (p.108); ENV 457 and ENV 471 carry no stated unit value, so 1.0 each by the catalogue's default. [D14] Sum: 0.25 + 1 + 0.25 + 1 = **2.5 ENV units**, which matches the "2.5 Environmental Science courses" stated in all four track totals (p.109). The ENV 408+409 pairing also sums to 1.0, so the core block is 2.5 on every route.

---

## Program 1

### name
Environmental Science — Environmental Biology track

### type
major-BA / track

### pages
108 (double-major restrictions, focal-science rule); 109 (requirements); 110 (ENV course descriptions and unit values)

### verbatim
- "Environmental Biology Track: BIO 161, 185, 221, 231, and four others from the following list, two of which must be at the 300 level: BIO 214, 225, 227, 234, 235, 312, 313, 314, 315, 316, 317, 332, 333, 335." (p.109)
- "No more than 1 credit of any combination of BIO 308, 309, and 380 can count toward graduation." (p.109)
- "Cognate courses: Chemistry 161 or equivalent and one of GEO 16X, GEO 222, or GEO 235. Total of 8 Biology courses, 2.5 Environmental Science courses, plus 2 cognates = 12.5." (p.109)
- "[* The ENV 408-409 option is only available to majors in the Environmental Geochemistry or Environmental Geophysics tracks.]" (p.109)
- "ENV 201 Environmental Science Seminar - ... Must first be taken by students in the freshman or sophomore year. ... Pass/Fail only. Offered Winter Term only. 0.25 unit." (p.110)
- "ENV 401 Environmental Science Seminar - ... Must be taken in the senior year. Offered Winter Term only. Pass/Fail only. 0.25 unit." (p.110)

### requirements
1. `all of: ENV 201` — unit_value 0.25 — status **exact** (p.109 requirement, p.110 unit value)
2. `all of: ENV 265` — unit_value 1 — status **exact** (p.109)
3. `all of: ENV 401` — unit_value 0.25 — status **exact** (p.109)
4. `1 of: ENV 457, ENV 471` — unit_value 1 — status **external** (p.109; ENV 408-409 explicitly unavailable to this track; ENV 457 "Permission of advisor" and ENV 471 "Prerequisite: Senior standing and consent of the directing professor", p.110)
5. `all of: BIO 161, BIO 185, BIO 221, BIO 231` — unit_value 4 — status **exact** (p.109)
6. `4 of: BIO 214, BIO 225, BIO 227, BIO 234, BIO 235, BIO 312, BIO 313, BIO 314, BIO 315, BIO 316, BIO 317, BIO 332, BIO 333, BIO 335` with filter: at least two of the four must be at the 300 level — unit_value 4 — status **exact** (p.109)
7. `all of: CHE 161` (cognate), with the stated alternative "or equivalent" — unit_value 1 — status **external** (p.109; "or equivalent" requires a departmental determination the catalogue does not resolve)
8. `1 of: GEO 16X, GEO 222, GEO 235` (cognate) — unit_value 1 — status **ambiguous** (see A1 — "GEO 16X" is a wildcard, not a course code) (p.109)
9. `all of: <at most 1.0 credit total from BIO 308, BIO 309, BIO 380 counts toward graduation>` — a cap, not an additive requirement — unit_value 0 — status **exact** (p.109)

Derived count: 0.25 + 1 + 0.25 + 1 + 4 + 4 + 1 + 1 = **12.5 units**.

### alternatives

**Line 4 — culminating experience (closed list of 2 for this track):**
1. ENV 457 Internship — "Off-campus supervised experience in environmental science; must involve active participation in environmental research or related activities. Permission of advisor." (p.110)
2. ENV 471 Senior Thesis — "Prerequisite: Senior standing and consent of the directing professor." (p.110)
3. *Excluded:* ENV 408-409 — "only available to majors in the Environmental Geochemistry or Environmental Geophysics tracks" (p.109), restated at p.110.

**Line 6 — four Biology electives from a closed list of 14, at least two at the 300 level.** The list splits into:
- 200-level options (5): BIO 214, 225, 227, 234, 235
- 300-level options (9): BIO 312, 313, 314, 315, 316, 317, 332, 333, 335

Admissible compositions, fully expanded by level:
1. 2 from the 200-level set + 2 from the 300-level set
2. 1 from the 200-level set + 3 from the 300-level set
3. 0 from the 200-level set + 4 from the 300-level set

Enumerated 200-level pairs for composition 1 (10 pairs): {214,225}, {214,227}, {214,234}, {214,235}, {225,227}, {225,234}, {225,235}, {227,234}, {227,235}, {234,235}.
Enumerated 300-level pairs for composition 1 (36 pairs): {312,313}, {312,314}, {312,315}, {312,316}, {312,317}, {312,332}, {312,333}, {312,335}, {313,314}, {313,315}, {313,316}, {313,317}, {313,332}, {313,333}, {313,335}, {314,315}, {314,316}, {314,317}, {314,332}, {314,333}, {314,335}, {315,316}, {315,317}, {315,332}, {315,333}, {315,335}, {316,317}, {316,332}, {316,333}, {316,335}, {317,332}, {317,333}, {317,335}, {332,333}, {332,335}, {333,335}.
Composition 1 therefore admits 10 × 36 = 360 distinct sets; composition 2 admits 5 × 84 = 420; composition 3 admits 126. Total admissible line-6 sets: **906**. The catalogue closes the list — there is no "or others by petition" clause for this track.

**Line 7 — CHE 161 cognate:**
1. CHE 161
2. Type `open`: "or equivalent" (p.109) — the catalogue states no criterion, no approving body and no list of equivalents.

**Line 8 — second cognate (closed list of 3, one of which is a wildcard):**
1. GEO 16X — any GEO course numbered in the 160s. The assigned sections name GEO 167 and GEO 168 (Environmental Studies minor list, p.110; field-course clauses, p.109), so at minimum GEO 167 and GEO 168 qualify. Type `open`: the full membership of "GEO 16X" is not enumerated anywhere in the assigned sections.
2. GEO 222 Fundamentals of Geospatial Science (title from the Environmental Studies elective list, p.111)
3. GEO 235 Earth Processes & Human Interaction (title from the Environmental Studies elective list, p.111)

**Recommended, not required** (record so a planner does not promote them to requirements): "Environmental Science faculty recommend that students take either MAT 217 or MAT 121 to partially satisfy the SM CCR." and the encouraged list "ANTH 222, 232, 329; Cs 110; HIS 268; MAT 217; PHI 164, 320, 337; PLS 225, 321; SOC 229; and THS 164." (p.109). Type `open` and advisory — "We recommend that Env majors take one or more of the following courses as their scheduling permits."

### ambiguities

**A1 — What is "GEO 16X"?**

Reading 1: A wildcard for any 100-level GEO course in the 160s, i.e. the department's introductory offerings, of which the assigned sections evidence GEO 167 and GEO 168.

Reading 2: A literal course code "GEO 16X" that the planner should match exactly.

- **Settled by the catalogue (checked Dec 21, 2026):** GEO 16X means a 160-level GEO course; the catalogue's GEO 160s are GEO 160 Special Topics, GEO 167 and GEO 168, so GEO 168 is inside it. Evidence: p.109: "one of GEO 16X, GEO 222, or GEO 235"; geology section: "GEO 160 Special Topics", "GEO 167 Our Dynamic Planet", "GEO 168 Exploring the Geo of National Parks" [Q051]

**A2 — Does the ENV core's culminating experience count inside the "2.5 Environmental Science courses"?**

Reading 1: Yes. 0.25 (ENV 201) + 1.0 (ENV 265) + 0.25 (ENV 401) + 1.0 (ENV 457 or 471) = 2.5, matching the stated figure exactly.

Reading 2: No; the 2.5 is 201 + 265 + 401 + something else, and the culminating experience sits outside.

Judgement: **Reading 1 is correct**, and Reading 2 is arithmetically impossible: 0.25 + 1 + 0.25 = 1.5, leaving a 1.0 gap that only the culminating experience fills. The unit values on p.110 ("0.25 unit" twice, "0.50 unit" twice for 408/409) are what decide it. Cross-check: the double-major rule on p.108 says "at least seven uniquely different, full credit courses (not including the culminating experience)", which shows the catalogue does treat the culminating experience as part of the major while excluding it from a separate uniqueness count — confirming it is inside the major but handled specially. ENV 265's 1.0 unit is stated: "A one credit foundation course, ENV 265" (p.108). [D14]

**A3 — "two of which must be at the 300 level": at least two, or exactly two?**

Reading 1: At least two. A student may take three or four 300-level courses.

Reading 2: Exactly two, with the other two necessarily at the 200 level.

Judgement: **Reading 1 is correct.** The parallel clauses in the other three tracks on the same page read "at least two of which must be at the 300 or 400 level" and "at least one of which must be 300 level" (p.109), showing the catalogue's intent is a floor; the Environmental Biology clause simply drops the words "at least". Reading 2 would also create the odd result that a strong student is penalised for depth. A registrar would have to confirm that the audit treats it as a floor; the wording difference between this track and its three siblings on the same page is a drafting inconsistency worth a written answer.

### expected_planner_output

- **exact set of course units required (counted):** 12.5 units. ENV core 2.5 (ENV 201 @0.25, ENV 265 @1, ENV 401 @0.25, one of ENV 457/471 @1). Biology 8.0 (BIO 161, 185, 221, 231 plus four from the 14-course list, ≥2 at the 300 level). Cognates 2.0 (CHE 161 or equivalent; one of GEO 16X / 222 / 235).
- **catalogue_total:** "Total of 8 Biology courses, 2.5 Environmental Science courses, plus 2 cognates = 12.5." (p.109)
- **derived_total:** 12.5 units
- **total_matches:** **yes.** 8 + 2.5 + 2 = 12.5. The Biology count of 8 is itself verifiable: 4 named + 4 chosen = 8, which also establishes that each of BIO 161, 185, 221, 231 and the 14 list courses is 1.0 unit — the catalogue states no unit value for any BIO course, so the "8 Biology courses = 8.0 units" reading rests on this arithmetic. Flag: **BIO 185's unit value is an inference from the total, not a stated figure.**
- **cognates:** 2.0 units outside the major's own prefixes, counted **on top of** the Biology and ENV blocks: **CHE 161** (or equivalent) and **one of GEO 16X / GEO 222 / GEO 235**. The prefatory rule is "Cognates for each track require the student to take coursework in at least two other natural science disciplines." (p.109) — satisfied here by Chemistry and Geology.
- **core_overlap** (only where the catalogue states it):
  - ENV 265: "Partially satisfies the SM Knowledge in the Hanover Core. Satisfies the SL Knowledge in the Hanover Core. Satisfies the S Skills in the Hanover Core. Partially satisfies the SM CCR. Satisfies the SL CCR. Satisfies the S ACE." (p.110)
  - ENV 201, ENV 401, ENV 408, ENV 409, ENV 457, ENV 471, ENV 496: **no Core attribution stated** (p.110). Both seminars are "Pass/Fail only" (p.110), which independently bars them from Core credit under the college rule that audited and non-graded work cannot satisfy the Core — but note the catalogue does not say so in these sections.
  - No BIO, CHE or GEO course description appears in the assigned sections, so **no Core attribution can be claimed for any of the 8 Biology courses or either cognate.** This is a real gap, not an absence of overlap: BIO 161 and GEO 167/168 are listed as Natural Sciences Core options for the Environmental Studies minor (p.110), which implies they carry SM/SL value the Environmental Science section never states.
  - Recommended-only: "Environmental Science faculty recommend that students take either MAT 217 or MAT 121 to partially satisfy the SM CCR." (p.109) — an SM CCR route **outside** the major.
- **free_electives:** 35 − 12.5 = **22.5**, stated as an **upper bound** (Core double-counting undetermined by the section text; ENV 265 alone is stated to carry SL + S + partial SM, which reduces the Core's separate demand).
- **blocking_conditions:**
  - ENV 201: "must be taken in the freshman or sophomore year" (p.109) and "Offered Winter Term only" (p.110) — so there are at most two chances to take it, Winter of year 1 and Winter of year 2. A student declaring the major in the second half of sophomore year (the college deadline is "the Friday before Winter Term Break of the sophomore year", college-rules.txt p.8) may already have missed both.
  - ENV 401: "must be taken in the senior year" (p.109) and "Offered Winter Term only" (p.110) — one chance only.
  - ENV 457: "Permission of advisor." (p.110)
  - ENV 471: "Prerequisite: Senior standing and consent of the directing professor." (p.110)
  - Double-major bar: "students cannot double major in Biology, Biochemistry, Geology, Chemistry or Physics and a correlated Environmental Science track" (p.108). For this track the correlated discipline is Biology, so **Biology + Environmental Biology is barred**; the catalogue's own counter-example confirms a non-correlated pairing is allowed: "a student could double major in Chemistry and the Env Environmental Biology track" (p.108). Biochemistry's status against this track is not stated and is genuinely open (see notes).
  - "Students cannot major in more than one track in the Environmental Science major." (p.108)
  - Sustainability Studies pairing: "at least seven uniquely different, full credit courses (not including the culminating experience) in both majors, and the courses do not overlap with a concentration of electives within the Sustainability Studies major (e.g., a student cannot major in Environmental Biology and also use a concentration of electives from the Biology major within their Sustainability Studies major)" (p.108) — this names Environmental Biology explicitly.
  - Shared frame: 2.0 GPA in the major including "any required cognate courses"; at most two D-range courses counted toward the major; 50% of major courses at Hanover (college-rules.txt, p.8).
  - Fee: ENV 265 "Fee charged." (p.110).
  - BIO 161 "is open only to first-year students" (p.66): a student who has not taken BIO 161 in the first year cannot start this track's Biology block. BIO 185 "Prerequisite: BIO 161." (p.66); BIO 221 "Prerequisites: BIO 185. Prerequisite/co-requisite: CHE 161 or equivalent." (p.66); BIO 231 "Prerequisite: BIO 185." (p.67). So the chain is BIO 161 (first year) → BIO 185 → BIO 221 / BIO 231. [G20]

### notes_for_reviewer
- **ENV 201 and ENV 401 are Pass/Fail only** (p.110). Under college-rules.txt p.15, "Courses meeting College general degree or major or minor requirements ... may not be taken with a Pass-Fail Option status." These two courses are required major courses that are *mandatorily* Pass/Fail. Either they are exempt from that rule as departmentally graded P/F (not the student-elected "Pass-Fail Option"), or there is a conflict. The more defensible reading is that the p.15 rule governs the student-elected option only, and that mandatory departmental P/F grading is different — but a planner that warns students off them, or that feeds them into the major-GPA calculation, will be wrong. **Remedy: confirm with the registrar whether ENV 201/401 enter the 2.0 major-GPA computation at all.** They cannot, if they carry no letter grade.
- **BIO 308, 309 and 380 appear only in a cap, never in a requirement.** "No more than 1 credit of any combination of BIO 308, 309, and 380 can count toward graduation." (p.109) — none of the three is on the line-6 list, so the cap governs *graduation*, not the major. A planner must not treat them as electives for this track, and must not treat the cap as a track rule.
- **"Chemistry 161 or equivalent" is the only "or equivalent" in the whole Environmental Science section.** The three sibling tracks write bare codes (e.g. Environmental Geology: "Cognate courses: CHE 161"). Whether the equivalence latitude extends to the other tracks is unstated. Do not generalise it.
- **Biochemistry's position is asymmetric.** The bar lists "Biology, Biochemistry, Geology, Chemistry or Physics" as the disciplines that can collide (p.108), but the worked examples cover only Chemistry/Geochemistry, Geology/Geochemistry and Chemistry/Environmental Biology. Whether Biochemistry + Environmental Biology is "correlated" is a judgement the catalogue leaves to the department.
- **Unit values of all 8 Biology courses and both cognates are nowhere stated.** They are derived from the catalogue's own total (8 + 2.5 + 2 = 12.5). If any BIO course on the line-6 list is a fractional-credit course — as ENV 201/401 are, and as BIO 185 might be by analogy with CHE 185 and PHY 185/186 in the sibling tracks — the stated total is wrong. **This is the arithmetic a reviewer should check against the Biology section, which was not in scope here.**
- **The track's name differs across pages** ("Environmental Biology Track" p.109; "Env Environmental Biology track" p.108). String matching will fail.
- **No field-course requirement in this track.** The other three tracks each require "at least one field course (GEO 168, GEO 240, or GEO 337)" or similar (p.109). Environmental Biology does not. Do not transfer the rule.

---

## Program 2

### name
Environmental Science — Environmental Geology track

### type
major-BA / track

### pages
108 (double-major restrictions); 109 (requirements); 110 (ENV course descriptions, ENV 496)

### verbatim
- "Environmental Geology Track: One of a Geo16x course; 235; five others from the following list, at least two of which must be at the 300 or 400 level: GEO 222, 225, 240, 263, 324, 321, 328, 335, and 337." (p.109)
- "Students must complete at least one field course (GEO 168, GEO 337, or GEO 240)." (p.109)
- "Cognate courses: CHE 161; either BIO 161, 165, or any college-level, laboratory-based Biology course. Comprehensive evaluation (496) with a grade of C-or better. Total of 7.25 Geology courses, 2.5 Environmental Science courses, plus 2 cognates = 11.75." (p.109)
- "ENV 496 Major Comprehensive Evaluation - Major Comprehensive Evaluation, only required in the Environmental Geology track." (p.110)

### requirements
1. `all of: ENV 201` — unit_value 0.25 — status **exact** (pp.109, 110)
2. `all of: ENV 265` — unit_value 1 — status **exact** (p.109)
3. `all of: ENV 401` — unit_value 0.25 — status **exact** (pp.109, 110)
4. `1 of: ENV 457, ENV 471` — unit_value 1 — status **external** (p.109; ENV 408-409 excluded from this track)
5. `1 of: <a GEO 16X course>` — unit_value 1 — status **ambiguous** (wildcard family, see A1 above) (p.109)
6. `all of: GEO 235` — unit_value 1 — status **exact** (p.109)
7. `5 of: GEO 222, GEO 225, GEO 240, GEO 263, GEO 321, GEO 324, GEO 328, GEO 335, GEO 337` with filter: at least two of the five at the 300 or 400 level — unit_value 5 — status **exact** (p.109)
8. `1 of: GEO 168, GEO 240, GEO 337` (field-course requirement — satisfiable by lines 5 or 7, not necessarily an additional course) — unit_value 0 additional — status **ambiguous** (see B1) (p.109)
9. `all of: CHE 161` (cognate) — unit_value 1 — status **exact** (p.109)
10. `1 of: BIO 161, BIO 165, <any college-level, laboratory-based Biology course>` (cognate) — unit_value 1 — status **open / external** (p.109)
11. `all of: ENV 496` with a grade of C- or better — unit_value 0.25 (derived, see B2) — status **ambiguous** (unit value nowhere stated) (pp.109, 110)

Derived count: 0.25 + 1 + 0.25 + 1 + 1 + 1 + 5 + 0 + 1 + 1 + 0.25 = **11.75 units**.

### alternatives

**Line 4 — culminating experience (closed list of 2):** ENV 457; ENV 471. ENV 408-409 excluded — "only available to majors in the Environmental Geochemistry or Environmental Geophysics tracks" (p.109).

**Line 5 — GEO 16X:** GEO 167, GEO 168 (both evidenced in the assigned sections, pp.110–111); type `open` — the family's full membership is not enumerated.

**Line 7 — five Geology electives from a closed list of 9, at least two at the 300/400 level.** Note the catalogue prints the list out of numeric order ("324, 321"). Level split:
- 200-level options (4): GEO 222, 225, 240, 263
- 300-level options (5): GEO 321, 324, 328, 335, 337
- 400-level options: none appear on the list, so "300 or 400 level" is effectively "300 level" here.

Admissible compositions:
1. 4 from the 200-level set + ... impossible: only 4 exist, leaving 1 from the 300-level set — that is 1 at the 300 level, below the floor of 2. **Not admissible.**
2. 3 from the 200-level set + 2 from the 300-level set — admissible
3. 2 from the 200-level set + 3 from the 300-level set — admissible
4. 1 from the 200-level set + 4 from the 300-level set — admissible
5. 0 from the 200-level set + 5 from the 300-level set — admissible (exactly one set: {321, 324, 328, 335, 337})

Enumerated: composition 2 admits 4 × 10 = 40 sets; composition 3 admits 6 × 10 = 60; composition 4 admits 4 × 5 = 20; composition 5 admits 1. **Total admissible line-7 sets: 121.** No petition clause for this track.

**Line 8 — field course (closed list of 3), and how it is reachable:**
1. GEO 168 — reachable **only** as the line-5 GEO 16X choice (168 is not on the line-7 list)
2. GEO 240 — reachable as one of the line-7 five (240 is on the list)
3. GEO 337 — reachable as one of the line-7 five (337 is on the list, at the 300 level)

So the field requirement in this track is always absorbed by an existing slot and never adds a unit. This is the only one of the three field-course tracks where **all three** named field courses are reachable from within the track's own slots.

**Line 10 — Biology cognate:**
1. BIO 161 — "open only to first-year students" (p.66) [G20]
2. BIO 165 — "Not open to students with prior credit in Bio 161 or equivalent" (p.66) [G20]
3. Type `open`: "any college-level, laboratory-based Biology course" (p.109) — unbounded, and includes transfer work subject to college-rules.txt pp.13–14.

**Line 11 — comprehensive evaluation:** ENV 496, no alternative, with a grade floor: "with a grade of C-or better" (p.109).

### ambiguities

**B1 — Does the field-course requirement add a course or constrain the existing choices?**

Reading 1: It constrains. GEO 168 can be the GEO 16X choice (line 5); GEO 240 and GEO 337 are both on the line-7 list. Every route is absorbed, so the requirement adds 0 units.

Reading 2: It adds a sixth-plus Geology course on top.

Judgement: **Reading 1 is correct.** The decisive evidence is arithmetic: the catalogue states "Total of 7.25 Geology courses" (p.109), and lines 5 + 6 + 7 already sum to 7 Geology units. Reading 2 would make the Geology count 8 and the grand total 12.75, contradicting the stated "= 11.75". A registrar would have to confirm that a student whose GEO 16X choice is GEO 167 (not 168) is required to take GEO 240 or GEO 337 among the five — which the text implies but does not spell out.

**B2 — Is the 0.25 in "7.25 Geology courses" the comprehensive evaluation, and is the comprehensive a GEO course or an ENV course?**

Reading 1: The 0.25 is ENV 496, carrying 0.25 unit, and the catalogue has mis-filed it in the Geology column; the correct breakdown is 7 Geology + 2.75 Environmental Science + 2 cognates = 11.75.

Reading 2: The 0.25 is a GEO 496 comprehensive, a Geology course, giving 7.25 Geology + 2.5 ENV + 2 cognates = 11.75.

Reading 3: The 0.25 belongs to some fractional Geology course on the list (e.g. a 0.25-unit field or seminar course), and 496 carries no units at all.

Judgement: **Reading 1 is correct.** Two things decide it. First, the catalogue defines exactly one 496: "ENV 496 Major Comprehensive Evaluation ... only required in the Environmental Geology track." (p.110) — an ENV code, and its stated scope is precisely this track, so the bare "(496)" on p.109 is that course. Second, the grand total is the same under Readings 1 and 2 (both reach 11.75), which means the only thing at stake is the column label — and the column label on p.109 contradicts the course's own prefix on p.110. Reading 3 fails because no fractional GEO course is evidenced anywhere.

- **Settled by the catalogue (checked Dec 21, 2026):** ENV 496 is required in this track, and the stated totals imply 0.25 unit (its own entry states no unit, so the p.54 one-unit default would otherwise apply; the department should confirm) [V-Q052] (16X + 235 + five others = 7 Geology; ENV is 2.5; 7.25 + 2.5 + 2 = 11.75). Which column it sits in does not change the plan. Evidence: p.109: "Comprehensive evaluation (496) with a grade of C- or better. Total of 7.25 Geology courses, 2.5 Environmental Science courses, plus 2 cognates = 11.75."; p.110: "ENV 496 Major Comprehensive Evaluation ... only required in the Environmental Geology track." [Q052]

**B3 — Does "at least two of which must be at the 300 or 400 level" make the all-200-level route impossible?**

Reading 1: Yes — there are only four 200-level options (222, 225, 240, 263), so five courses must include at least one 300-level course anyway, and the floor of two bites.

Reading 2: The clause is advisory.

Judgement: **Reading 1 is correct** and the clause is binding, not advisory: "at least two of which must be" (p.109) is mandatory language. Worth recording because it rules out the otherwise-tempting set {222, 225, 240, 263, +one 300-level}, which satisfies the count but not the level floor. A planner validating only the count will pass that invalid set. Nothing for a registrar to confirm.

### expected_planner_output

- **exact set of course units required (counted):** 11.75 units. ENV core 2.5 (201 @0.25, 265 @1, 401 @0.25, one of 457/471 @1). ENV 496 comprehensive @0.25 (derived). Geology 7.0 (one GEO 16X; GEO 235; five from the nine-course list with ≥2 at the 300 level; field-course rule absorbed). Cognates 2.0 (CHE 161; one of BIO 161 / BIO 165 / any college-level laboratory-based Biology course).
- **catalogue_total:** "Total of 7.25 Geology courses, 2.5 Environmental Science courses, plus 2 cognates = 11.75." (p.109)
- **derived_total:** 11.75 units
- **total_matches:** **yes on the grand total, no on the column breakdown.** Arithmetic: Geology as listed = 1 (GEO 16X) + 1 (GEO 235) + 5 (electives) = 7.00, not 7.25. The missing 0.25 is ENV 496, whose own description carries the ENV prefix (p.110). Correct breakdown: 7.00 Geology + 2.75 Environmental Science + 2.00 cognates = 11.75. **Named discrepancy: the catalogue attributes the 0.25-unit comprehensive evaluation to the Geology column rather than the Environmental Science column.** The grand total is unaffected; a planner that groups requirements by prefix will show 7.00 under Geology and must not be flagged as wrong against the catalogue's 7.25.
- **cognates:** 2.0 units, counted on top: **CHE 161** and **one of BIO 161 / BIO 165 / any college-level, laboratory-based Biology course**. Satisfies "coursework in at least two other natural science disciplines" (p.109) via Chemistry and Biology.
- **core_overlap** (only where stated): ENV 265 only — "Partially satisfies the SM Knowledge in the Hanover Core. Satisfies the SL Knowledge in the Hanover Core. Satisfies the S Skills in the Hanover Core. Partially satisfies the SM CCR. Satisfies the SL CCR. Satisfies the S ACE." (p.110). ENV 201, 401, 496, 457, 471 carry no stated attribution (p.110). No GEO, CHE or BIO description is in the assigned sections, so **no Core attribution can be claimed for the 7 Geology units or the 2 cognates** — an evidence gap, not a finding of zero overlap. Outside the major: "Environmental Science faculty recommend that students take either MAT 217 or MAT 121 to partially satisfy the SM CCR." (p.109).
- **free_electives:** 35 − 11.75 = **23.25**, **upper bound** (Core double-counting undetermined).
- **blocking_conditions:**
  - ENV 201 freshman-or-sophomore year, Winter Term only (pp.109, 110) — at most two opportunities.
  - ENV 401 senior year, Winter Term only (pp.109, 110) — one opportunity.
  - ENV 496 must be passed "with a grade of C-or better" (p.109) — a grade floor stricter than the college's D-range allowance for major courses (college-rules.txt, p.8). This is the only stated grade floor on a single course in the Environmental Science section.
  - ENV 457 "Permission of advisor"; ENV 471 "Prerequisite: Senior standing and consent of the directing professor" (p.110).
  - Biology cognate: BIO 161 "is open only to first-year students" (p.66), so a student past the first year must use BIO 165 or another laboratory Biology course; BIO 165 is "Not open to students with prior credit in Bio 161 or equivalent" (p.66); BIO 185 "Prerequisite: BIO 161." (p.66). [G20]
  - Double-major bar: Geology is the correlated discipline — the catalogue's own example is "a student cannot double major in ... Geology and the Env Geochemistry track" (p.108), and by the same logic Geology + Environmental Geology is barred. Note the catalogue's examples both concern **Geochemistry**, never Environmental Geology, so the bar on Geology + Environmental Geology is inferred from the general rule, not stated.
  - "Students cannot major in more than one track in the Environmental Science major." (p.108)
  - Sustainability Studies double-major rule: seven uniquely different full-credit courses, culminating experience excluded (p.108). Note "full credit" — ENV 201, ENV 401 and ENV 496 are fractional and so cannot count toward the seven.
  - Field-course scheduling: GEO 240 is "Field Studies in Historical Geology" and GEO 337 "Geological Field Methods" (titles from p.111); no term or frequency is stated anywhere in the assigned sections.
  - Shared frame: 2.0 major GPA including cognates; ≤2 D-range courses in the major; 50% at Hanover (college-rules.txt, p.8).

### notes_for_reviewer
- **The 7.25 / 7.00 column mismatch is the headline defect in this track.** A planner grouping by prefix will never reach 7.25 Geology units from the listed Geology courses. The grand total still works, but any validation rule written as "Geology units == 7.25" will fail every correct plan.
- **ENV 496's unit value is not stated anywhere.** 0.25 is back-solved from the catalogue's own total. If it is 0, the track total is 11.5, not 11.75.
- **"Comprehensive evaluation (496)" is printed inside the cognate sentence** (p.109), immediately after "either BIO 161, 165, or any college-level, laboratory-based Biology course." A parser splitting on sentence boundaries may attach the comprehensive to the Biology cognate, or count it as one of the "2 cognates". It is neither — the "2 cognates" are CHE 161 and the Biology course.
- **GEO 263 appears nowhere else in the assigned sections** — no title, no description, no level confirmation beyond its number. It is the only line-7 option with no corroborating text.
- **The line-7 list is printed out of order** ("GEO 222, 225, 240, 263, 324, 321, 328, 335, and 337", p.109). Harmless to a set parser, but a reviewer should confirm no course was dropped in transcription.
- **"any college-level, laboratory-based Biology course"** (p.109) is an open-ended cognate with no approving body named. Combined with the transfer-credit rules (college-rules.txt, pp.13–14, requiring a grade of C or better and Registrar approval), this is the most discretionary requirement in the section.
- **This is the only track with a comprehensive evaluation.** ENV 496's description — "only required in the Environmental Geology track" (p.110) — is the catalogue's own guard against spreading it to the siblings. A planner must not add it to Geochemistry or Geophysics despite their Geology content.

---

## Program 3

### name
Environmental Science — Geochemistry track (also printed "Env Geochemistry", "Environmental Geochemistry")

### type
major-BA / track

### pages
108 (double-major restrictions); 109 (requirements); 110 (ENV course descriptions, ENV 408/409 eligibility)

### verbatim
- "Geochemistry Track: CHE 161, 185, 221, 222, 225, and one additional course from either CHE 311, 324, 325, 341, or 351; a Geo16X course, 225 and two additional courses from the following list, at least one of which must be 300 level: GEO 235, 321, 328, 335, or 337." (p.109)
- "Students must complete at least one field course (GEO 168, GEO 240, or GEO 337)." (p.109)
- "Total of 6.0 Chemistry courses, 4 Geology courses, and 2.5 Environmental Science courses = 12.5." (p.109)
- "ENV 408 Senior Thesis - Only available to students majoring in Env Geochemistry or Geophysics; combined with ENV 409. 0.50 unit." (p.110)
- "ENV 409 Senior Thesis - Only available to students majoring in Env Geochemistry or Geophysics; combined with ENV 408. 0.50 unit." (p.110)

### requirements
1. `all of: ENV 201` — unit_value 0.25 — status **exact** (pp.109, 110)
2. `all of: ENV 265` — unit_value 1 — status **exact** (p.109)
3. `all of: ENV 401` — unit_value 0.25 — status **exact** (pp.109, 110)
4. `sequence (choose 1): ENV 408+ENV 409 | ENV 457 | ENV 471` — unit_value 1 (408 @0.50 + 409 @0.50 = 1.00) — status **external** (p.109; 408/409 permitted in this track, p.110)
5. `all of: CHE 161, CHE 185, CHE 221, CHE 222, CHE 225` — unit_value 5 — status **exact** (p.109)
6. `1 of: CHE 311, CHE 324, CHE 325, CHE 341, CHE 351` — unit_value 1 — status **exact** (p.109)
7. `1 of: <a GEO 16X course>` — unit_value 1 — status **ambiguous** (wildcard family, A1) (p.109)
8. `all of: GEO 225` — unit_value 1 — status **ambiguous** (see C1 — the bare "225" follows "a Geo16X course", and CHE 225 is separately required) (p.109)
9. `2 of: GEO 235, GEO 321, GEO 328, GEO 335, GEO 337` with filter: at least one at the 300 level — unit_value 2 — status **exact** (p.109)
10. `1 of: GEO 168, GEO 240, GEO 337` (field course) — unit_value 0 or 1 additional — status **ambiguous** (see C2) (p.109)

Derived count: 0.25 + 1 + 0.25 + 1 + 5 + 1 + 1 + 1 + 2 + 0 = **12.5 units**.

### alternatives

**Line 4 — culminating experience (3 routes, one of which is an ordered pair):**
1. ENV 408 + ENV 409 (0.50 + 0.50 = 1.00) — "combined with ENV 409" / "combined with ENV 408" (p.110). Available here because the track is Geochemistry.
2. ENV 457 Internship (1.00) — "Permission of advisor." (p.110)
3. ENV 471 Senior Thesis (1.00) — "Prerequisite: Senior standing and consent of the directing professor." (p.110)

**Line 6 — advanced Chemistry (closed list of 5):** CHE 311; CHE 324; CHE 325; CHE 341; CHE 351. (p.109)

**Line 7 — GEO 16X:** GEO 167, GEO 168 evidenced (pp.110–111); type `open` — family not enumerated.

**Line 9 — two Geology electives from a closed list of 5, at least one at the 300 level.** Level split: 200-level option (1): GEO 235. 300-level options (4): GEO 321, 328, 335, 337.
All 10 pairs, with admissibility:
1. {235, 321} — admissible (one 300-level)
2. {235, 328} — admissible
3. {235, 335} — admissible
4. {235, 337} — admissible
5. {321, 328} — admissible (two 300-level)
6. {321, 335} — admissible
7. {321, 337} — admissible
8. {328, 335} — admissible
9. {328, 337} — admissible
10. {335, 337} — admissible
All 10 are admissible: because only one 200-level option exists, any pair necessarily contains at least one 300-level course. **The "at least one of which must be 300 level" clause is inert in this track.**

**Line 10 — field course (closed list of 3), and reachability:**
1. GEO 168 — reachable only as the line-7 GEO 16X choice
2. GEO 337 — reachable as one of the two line-9 electives
3. GEO 240 — **not reachable from any slot in this track.** GEO 240 appears on no list here. A student electing GEO 240 to satisfy the field requirement would take it as an extra course beyond the 12.5.

### ambiguities

**C1 — Does the bare "225" after "a Geo16X course" mean GEO 225 or a second CHE 225?**

Reading 1: GEO 225. The clause reads "a Geo16X course, 225 and two additional courses from the following list" (p.109) — the bare number sits inside the Geology clause, after the prefix GEO has been established by "a Geo16X course", and the catalogue uses bare numbers after an established prefix throughout (e.g. Environmental Geology: "One of a Geo16x course; 235; five others"; French: "not including 115, 116, or 222").

Reading 2: CHE 225 repeated, i.e. a transcription slip.

Judgement: **Reading 1 is correct**, and the arithmetic proves it. The stated totals are "6.0 Chemistry courses, 4 Geology courses" (p.109). The Chemistry clause already yields exactly 6 (CHE 161, 185, 221, 222, 225 = 5, plus one advanced = 6), so a second CHE 225 would make 7 and break the stated figure. The Geology clause must yield 4: GEO 16X (1) + 225 (1) + two additional (2) = 4. ✔ Reading 2 gives Geology 3 and Chemistry 7, contradicting both stated figures. A registrar would have to confirm that GEO 225 exists and is 1.0 unit — **GEO 225 appears nowhere else in the assigned sections except the Environmental Geology elective list (p.109), where it is also bare of title.**

**C2 — Is the field-course requirement reachable without an extra course?**

Reading 1: Yes, by two of the three routes. GEO 168 may be the GEO 16X choice (line 7), or GEO 337 may be one of the two line-9 electives. GEO 240 is unreachable and would add a unit.

Reading 2: It is an independent requirement adding a unit in all cases.

- **Settled by the catalogue (checked Dec 21, 2026):** The field course must be GEO 168, 240 or 337. GEO 240 is not on the elective list, so choosing it adds a course beyond the stated total; GEO 168 (as the 16X) or GEO 337 (as an elective) fits inside it. Evidence: p.109: "two additional courses from the following list, at least one of which must be 300 level: GEO 235, 321, 328, 335, or 337. Students must complete at least one field course (GEO 168, GEO 240, or GEO 337)." [Q053]

**C3 — Does this track have cognates?**

Reading 1: No cognate line is printed, and the stated total "6.0 Chemistry courses, 4 Geology courses, and 2.5 Environmental Science courses = 12.5" (p.109) contains no "plus N cognates" term, unlike the other three tracks.

Reading 2: The prefatory rule "Cognates for each track require the student to take coursework in at least two other natural science disciplines." (p.109) applies to every track, so cognates must exist.

Judgement: **Reading 1 is correct as to units, Reading 2 as to intent.** The deciding words are the track's own total, which closes at 12.5 with three named columns and no cognate term — the catalogue's other three tracks all write "plus N cognates" explicitly. The prefatory rule is nonetheless satisfied here without extra courses: the track already spans Chemistry and Geology, which are "at least two other natural science disciplines" relative to Environmental Science. A registrar would have to confirm that no unprinted cognate (e.g. a mathematics course, as Geophysics requires MAT 121) is enforced on Geochemistry majors.

### expected_planner_output

- **exact set of course units required (counted):** 12.5 units. ENV core 2.5 (201 @0.25, 265 @1, 401 @0.25, culminating @1 via 408+409 or 457 or 471). Chemistry 6.0 (CHE 161, 185, 221, 222, 225 + one of CHE 311/324/325/341/351). Geology 4.0 (one GEO 16X; GEO 225; two of GEO 235/321/328/335/337 with ≥1 at the 300 level). Field-course rule absorbed if GEO 168 or GEO 337 is used; **+1.0 if GEO 240 is elected instead**.
- **catalogue_total:** "Total of 6.0 Chemistry courses, 4 Geology courses, and 2.5 Environmental Science courses = 12.5." (p.109)
- **derived_total:** 12.5 units (13.5 on the GEO 240 route)
- **total_matches:** **yes** on the default route: 6.0 + 4.0 + 2.5 = 12.5. The breakdown also resolves the bare "225" to GEO 225 (see C1). **Discrepancy to name:** the catalogue writes "6.0 Chemistry courses" with a decimal while writing "4 Geology courses" and "8 Biology courses" as integers; the "6.0" is consistent with six 1.0-unit courses, so CHE 185 must be a full unit — but no CHE unit value is stated anywhere in the assigned sections, so this is an inference from the total. A second discrepancy: electing GEO 240 for the field requirement yields 13.5, which the stated total does not accommodate.
- **cognates:** **none stated.** This is the only one of the four tracks with no cognate line and no "plus N cognates" term in its total (p.109). A planner must not carry CHE 161 / BIO 161 cognates across from the sibling tracks — here CHE 161 is a *major* requirement, not a cognate. Courses outside the ENV prefix that are nonetheless required: all 6 Chemistry and all 4 Geology units.
- **core_overlap** (only where stated): ENV 265 only (p.110, attributions as quoted above). ENV 201, 401, 408, 409, 457, 471 carry none (p.110). No CHE or GEO description is in the assigned sections, so no Core attribution can be claimed for the 10 non-ENV units. Outside the major: MAT 217 or MAT 121 recommended "to partially satisfy the SM CCR" (p.109).
- **free_electives:** 35 − 12.5 = **22.5**, **upper bound** (Core double-counting undetermined). On the GEO 240 route: 35 − 13.5 = 21.5.
- **blocking_conditions:**
  - ENV 201 freshman-or-sophomore year, Winter Term only (pp.109, 110).
  - ENV 401 senior year, Winter Term only (pp.109, 110).
  - ENV 408 and ENV 409 are a bound pair — "combined with ENV 409" / "combined with ENV 408" (p.110) — so a student choosing this route must fit both halves into the senior year; the catalogue does not say whether they may run in the same term. Note college-rules.txt p.15: "A student may enroll in two Senior Thesis courses during the same term only with the permission of the Student Academic Assistance Committee." — ENV 408 and ENV 409 are both titled "Senior Thesis", so taking them concurrently needs SAAC permission.
  - ENV 457 "Permission of advisor"; ENV 471 "Senior standing and consent of the directing professor" (p.110).
  - Double-major bar, stated by worked example twice for this track: "a student cannot double major in Chemistry and the Env Geochemistry track or in Geology and the Env Geochemistry track" (p.108). So **Chemistry + Geochemistry and Geology + Geochemistry are both barred.**
  - "Students cannot major in more than one track in the Environmental Science major." (p.108)
  - Sustainability Studies pairing: seven uniquely different **full credit** courses, culminating experience excluded (p.108) — ENV 201 and ENV 401 are fractional and cannot count toward the seven; neither can ENV 408 or 409 individually.
  - Chemistry sequencing (CHE 161 → 185 → 221 → 222 → 225 → advanced) is **not stated anywhere in the assigned sections**; a planner cannot order the six-course Chemistry block from this catalogue text, and a six-course single-discipline block with unknown prerequisites is the greatest scheduling risk in the Environmental Science section.
  - Shared frame: 2.0 major GPA; ≤2 D-range courses in the major; 50% at Hanover (college-rules.txt, p.8).

### notes_for_reviewer
- **The bare "225" is the single most likely place for a planner to produce a wrong answer in this section.** Read as CHE 225 it duplicates a course already required and breaks both stated column totals; read as GEO 225 both totals reconcile. A requirements map that resolves it to CHE 225 will under-count Geology by one and over-count Chemistry by one while still reaching 12.5 — an error that passes a total-only check.
- **GEO 240 is an unreachable field-course option in this track.** The field rule names GEO 168, GEO 240 and GEO 337 (p.109), but GEO 240 appears on none of the track's own lists, so electing it costs an extra unit and breaks the stated total. The same defect appears in the Geophysics track. Only Environmental Geology makes all three reachable.
- **The "at least one of which must be 300 level" clause is inert** here (only one 200-level option exists among the five), so a planner need not enforce it — but it must still enforce the analogous, *binding* clauses in Environmental Biology and Environmental Geology.
- **ENV 408 + ENV 409 are two half-unit Senior Thesis courses** (p.110). Taken in one term they trigger the SAAC-permission rule (college-rules.txt, p.15). The catalogue never says whether the pair spans two terms.
- **No cognate line, but the prefatory text asserts every track has cognates** (p.109). Either Geochemistry is an unstated exception or a cognate line was dropped in drafting. The totals support the former.
- **CHE 185 and the "6.0" decimal.** Every other track's single-discipline count is an integer. The "6.0" may hint that a component is fractional (CHE 185, by analogy with PHY 185/186 in Geophysics and BIO 185 in Environmental Biology, all of which are the "185" slot). If CHE 185 is 0.5 unit, the Chemistry block is 5.5 and the total is 12.0, not 12.5. **This is the second arithmetic question a reviewer should check against the Chemistry section, which was not in scope here.**
- **Track naming:** "Geochemistry Track" (p.109), "Env Geochemistry" (pp.108, 110), "Environmental Geochemistry" (p.109 footnote). Three spellings for one program.

---

## Program 4

### name
Environmental Science — Geophysics track (also printed "Env Geophysics", "Environmental Geophysics")

### type
major-BA / track

### pages
108 (double-major restrictions); 109 (requirements); 110 (ENV course descriptions, ENV 408/409 eligibility)

### verbatim
- "Geophysics Track: PHY 161 or 162; PHY 185 or 186; PHY 320; PHY 331; one of AST 166, PHY 332, PHY 341; a GEO 16X course; GEO 324; and two additional courses from the following list, at least one of which must be 300 level: GEO 328, 335 or337." (p.109)
- "Students must complete at least one field course (GEO 168, GEO 240, or GEO 337)" (p.109)
- "Cognate courses: MAT 121 Total of 5 Physics courses, 4 Geology courses, and 2.5 Environmental Science courses, plus 1 cognate = 12.5." (p.109)
- "ENV 408 Senior Thesis - Only available to students majoring in Env Geochemistry or Geophysics; combined with ENV 409. 0.50 unit." (p.110)

### requirements
1. `all of: ENV 201` — unit_value 0.25 — status **exact** (pp.109, 110)
2. `all of: ENV 265` — unit_value 1 — status **exact** (p.109)
3. `all of: ENV 401` — unit_value 0.25 — status **exact** (pp.109, 110)
4. `sequence (choose 1): ENV 408+ENV 409 | ENV 457 | ENV 471` — unit_value 1 — status **external** (p.109; 408/409 permitted in this track, p.110)
5. `1 of: PHY 161, PHY 162` — unit_value 1 — status **exact** (p.109)
6. `1 of: PHY 185, PHY 186` — unit_value 1 — status **exact** (p.109)
7. `all of: PHY 320, PHY 331` — unit_value 2 — status **exact** (p.109)
8. `1 of: AST 166, PHY 332, PHY 341` — unit_value 1 — status **ambiguous** (see D1 — AST 166 is not a Physics course but is counted in the "5 Physics courses") (p.109)
9. `1 of: <a GEO 16X course>` — unit_value 1 — status **ambiguous** (wildcard family, A1) (p.109)
10. `all of: GEO 324` — unit_value 1 — status **exact** (p.109)
11. `2 of: GEO 328, GEO 335, GEO 337` with filter: at least one at the 300 level — unit_value 2 — status **exact** (p.109)
12. `1 of: GEO 168, GEO 240, GEO 337` (field course) — unit_value 0 or 1 additional — status **ambiguous** (see D2) (p.109)
13. `all of: MAT 121` (cognate) — unit_value 1 — status **exact** (p.109)

Derived count: 0.25 + 1 + 0.25 + 1 + 1 + 1 + 2 + 1 + 1 + 1 + 2 + 0 + 1 = **12.5 units**.

### alternatives

**Line 4 — culminating experience (3 routes):** ENV 408 + ENV 409 (0.50 + 0.50); ENV 457; ENV 471. (pp.109, 110)

**Line 5 — introductory Physics (closed list of 2):** PHY 161; PHY 162.

**Line 6 — second Physics (closed list of 2):** PHY 185; PHY 186.

**Line 8 — the fifth "Physics" course (closed list of 3):**
1. AST 166 — an Astronomy-prefixed course
2. PHY 332
3. PHY 341

**Line 9 — GEO 16X:** GEO 167, GEO 168 evidenced (pp.110–111); type `open`.

**Line 11 — two Geology electives from a closed list of 3, at least one at the 300 level.** All three options (328, 335, 337) are at the 300 level, so every pair satisfies the level floor and **the clause is inert in this track.** All 3 pairs:
1. {GEO 328, GEO 335}
2. {GEO 328, GEO 337}
3. {GEO 335, GEO 337}

**Line 12 — field course (closed list of 3), and reachability:**
1. GEO 168 — reachable only as the line-9 GEO 16X choice
2. GEO 337 — reachable as one of the two line-11 electives (pairs 2 and 3 above)
3. GEO 240 — **not reachable from any slot in this track**; electing it adds a unit beyond the stated 12.5.

Consequence a planner must enforce: because line 11 offers only {328, 335, 337}, a Geophysics student whose GEO 16X choice is not GEO 168 **must** include GEO 337 in the pair — which eliminates pair 1 ({328, 335}). So of the 3 nominal pairs, only 2 are available to such a student.

**Line 13 — cognate:** MAT 121, no alternative stated. (Contrast the advisory note on the same page: "Environmental Science faculty recommend that students take either MAT 217 or MAT 121 to partially satisfy the SM CCR." (p.109) — MAT 217 is **not** an alternative to the MAT 121 cognate here.)

### ambiguities

**D1 — Is AST 166 one of the "5 Physics courses"?**

Reading 1: Yes by count, no by prefix. The catalogue's own total is "5 Physics courses" (p.109), and the track lists exactly five course slots before the Geology clause: PHY 161/162, PHY 185/186, PHY 320, PHY 331, and one of {AST 166, PHY 332, PHY 341}. If a student elects AST 166, one of the "5 Physics courses" is an Astronomy course.

Reading 2: AST 166 sits outside the five and is an unlisted sixth course or a cognate.

- **Settled by the catalogue (checked Dec 21, 2026):** AST 166 is a listed course in the track, so when chosen it is a major course and counts in the major GPA like any other. Evidence: p.109: "one of AST 166, PHY 332, PHY 341"; p.8: "Students must earn a minimum grade point average of 2.0 in their major courses, including all courses in the department of the major" [Q054]

**D2 — Is the field-course requirement reachable without an extra course?**

Reading 1: Yes, but only via GEO 168 (as the GEO 16X) or GEO 337 (as a line-11 elective). GEO 240 is unreachable.

Reading 2: It adds a unit in all cases.

- **Settled by the catalogue (checked Dec 21, 2026):** Same rule as Geochemistry: GEO 240 is not on the elective list, so it adds a course; a student who does not take GEO 168 as the 16X (and skips 240) must take GEO 337 as one elective. Evidence: p.109: "two additional courses from the following list, at least one of which must be 300 level: GEO 328, 335 or337. Students must complete at least one field course (GEO 168, GEO 240, or GEO 337)" [Q055]

**D3 — Does "PHY 185 or 186" imply these are full units?**

Reading 1: Each is 1.0 unit, because the stated Physics count is the integer 5 and the five slots must sum to 5.0.

Reading 2: The "185/186" slot is a fractional laboratory course, as ENV 201/401 are fractional.

Judgement: **Reading 1 is correct for the stated total to hold**; "Total of 5 Physics courses" (p.109) is written as an integer and the grand total of 12.5 closes only if all five are 1.0. But **no PHY unit value is stated anywhere in the assigned sections**, so this is an inference from arithmetic, not a reading of the text. A registrar or the Physics section must confirm the unit value of PHY 185 and PHY 186. The same question arises for BIO 185 (Environmental Biology) and CHE 185 (Geochemistry) — the catalogue's "185" slot recurs in three tracks and its unit value is never printed.

### expected_planner_output

- **exact set of course units required (counted):** 12.5 units. ENV core 2.5 (201 @0.25, 265 @1, 401 @0.25, culminating @1 via 408+409 or 457 or 471). Physics 5.0 (one of PHY 161/162; one of PHY 185/186; PHY 320; PHY 331; one of AST 166 / PHY 332 / PHY 341). Geology 4.0 (one GEO 16X; GEO 324; two of GEO 328/335/337). Cognate 1.0 (MAT 121). Field-course rule absorbed via GEO 168 or GEO 337; **+1.0 if GEO 240 is elected**.
- **catalogue_total:** "Total of 5 Physics courses, 4 Geology courses, and 2.5 Environmental Science courses, plus 1 cognate = 12.5." (p.109)
- **derived_total:** 12.5 units (13.5 on the GEO 240 route)
- **total_matches:** **yes** on the default route: 5 + 4 + 2.5 + 1 = 12.5. **Discrepancies to name:** (a) the "5 Physics courses" column includes AST 166 whenever that option is elected, so the column label is wrong for that student — the honest breakdown is "4 Physics + 1 Astronomy"; (b) the GEO 240 field-course route yields 13.5, outside the stated total; (c) the whole Physics column rests on unprinted unit values (see D3).
- **cognates:** **1.0 unit — MAT 121** (p.109), counted on top. This is the only track whose cognate lies outside the natural sciences in the narrow sense; note the prefatory rule asks for "coursework in at least two other natural science disciplines" (p.109), satisfied here by Geology and — depending on D1 — Astronomy, with Mathematics as the named cognate. Whether Mathematics counts as a "natural science discipline" for that rule is not stated.
- **core_overlap** (only where stated): ENV 265 only (p.110, as quoted above). ENV 201, 401, 408, 409, 457, 471 carry none (p.110). No PHY, AST, GEO or MAT description is in the assigned sections, so no Core attribution can be claimed for the 10 non-ENV units. Note the advisory on p.109 recommends MAT 217 **or** MAT 121 "to partially satisfy the SM CCR" — since MAT 121 is already a required cognate here, a Geophysics student gets that partial SM CCR inside the major, which the catalogue implies but does not state.
- **free_electives:** 35 − 12.5 = **22.5**, **upper bound** (Core double-counting undetermined). On the GEO 240 route: 21.5.
- **blocking_conditions:**
  - ENV 201 freshman-or-sophomore year, Winter Term only (pp.109, 110).
  - ENV 401 senior year, Winter Term only (pp.109, 110).
  - ENV 408/409 bound pair, each 0.50 unit (p.110); concurrent enrolment in two Senior Thesis courses needs SAAC permission (college-rules.txt, p.15).
  - ENV 457 "Permission of advisor"; ENV 471 "Senior standing and consent of the directing professor" (p.110).
  - **Field-course interaction (the binding scheduling rule in this track):** a student whose GEO 16X is not GEO 168 must take GEO 337 as one of only two Geology electives.
  - Double-major bar: Physics is the correlated discipline — "students cannot double major in Biology, Biochemistry, Geology, Chemistry or Physics and a correlated Environmental Science track" (p.108). Geology is also heavily represented (4 units). The catalogue's worked examples do not cover Geophysics, so **Physics + Geophysics and Geology + Geophysics are inferred bars, not stated ones.**
  - "Students cannot major in more than one track in the Environmental Science major." (p.108)
  - Sustainability Studies pairing: seven uniquely different full-credit courses, culminating experience excluded (p.108).
  - PHY sequencing (161/162 → 185/186 → 320 → 331 → 332/341) and MAT 121 placement are **not stated anywhere in the assigned sections.**
  - Shared frame: 2.0 major GPA including the MAT 121 cognate; ≤2 D-range courses; 50% at Hanover (college-rules.txt, p.8).

### notes_for_reviewer
- **"5 Physics courses" can contain an Astronomy course.** A planner validating "five PHY-prefixed units" will reject a correct plan built on AST 166. Conversely, a planner that silently relabels AST 166 as Physics will mis-report the student's discipline distribution.
- **"GEO 328, 335 or337" is printed without a space** (p.109) — "or337". A parser splitting on whitespace will produce the token "or337" and drop GEO 337, which is also the field-course lifeline for this track. This is the most consequential typographical defect in the Environmental Science section.
- **GEO 240 is an unreachable field-course option**, exactly as in Geochemistry. The field rule and the elective lists were evidently drafted independently.
- **Only two of the three nominal Geology-elective pairs are actually available** to a student who does not take GEO 168 as their 16X, because GEO 337 becomes compulsory. The catalogue never says this; it emerges from intersecting two of its rules.
- **MAT 121 is a required cognate but MAT 217 is only a recommendation** (p.109). The two sentences sit four lines apart and are easy to conflate: MAT 217 does **not** substitute for the MAT 121 cognate.
- **The unit values of PHY 161, 162, 185, 186, 320, 331, 332, 341, AST 166, GEO 324, GEO 328, GEO 335, GEO 337 and MAT 121 are stated nowhere in the assigned sections.** The entire 12.5 reconciles only if all fourteen are 1.0. A reviewer with the Physics, Geology and Mathematics sections should check the "185/186" slot first.
- **Track naming:** "Geophysics Track" (p.109), "Env Geophysics" (p.110), "Environmental Geophysics" (p.109 footnote), and the ENV 408/409 descriptions read "Env Geochemistry or Geophysics" (p.110) — dropping "Env" from the second name, which a strict matcher could read as the bare Physics-department Geophysics rather than this track.

---

## Program 5

### name
Environmental Science minor

### type
minor

### pages
109 (requirements); 110 (ENV course descriptions and unit values)

### verbatim
- "Minor: ENV 201(must first be taken in the freshman or sophomore year); ENV 265; ENV 401 (must be taken in the senior year). In consultation with an environmental Science Minor faculty member, take at least four other courses in the natural sciences; no more than two 16X courses from the natural science disciplines may be counted toward the minor. Students interested in the Environmental Science Minor who are majoring in a natural science discipline must focus coursework for the minor in natural science disciplines other than the major discipline. Total of 5.5 courses." (p.109)
- "ENV 401 Environmental Science Seminar - An interdisciplinary seminar that will serve as the culminating experience for seniors as they complete the Environmental Science Minor or Major." (p.110)

### requirements
1. `all of: ENV 201` — unit_value 0.25 — status **exact** (pp.109, 110)
2. `all of: ENV 265` — unit_value 1 — status **exact** (p.109)
3. `all of: ENV 401` — unit_value 0.25 — status **exact** (pp.109, 110)
4. `4 of: <courses in the natural sciences>` — unit_value 4 — status **unnamed** (the catalogue names a category, not courses) and **external** ("In consultation with an environmental Science Minor faculty member") (p.109)
5. `all of: <at most two 16X courses from the natural science disciplines count toward the minor>` — a cap — unit_value 0 — status **exact** (p.109)
6. `all of: <if majoring in a natural science discipline, the minor's coursework must be in natural science disciplines other than the major discipline>` — a filter on line 4 — unit_value 0 — status **external** (p.109)

Derived count: 0.25 + 1 + 0.25 + 4 = **5.5 units**.

### alternatives

**Line 4 — "at least four other courses in the natural sciences". Type `open`.** The catalogue names **no courses** for this requirement in the Environmental Science section. It does not define "the natural sciences" either. The only enumeration anywhere nearby is the neighbouring Environmental Studies minor's "Natural Sciences Core - BIO 161, BIO 165, GEO 167, GEO 168" (p.110), which belongs to a different program and must **not** be imported as the definition here.

Indirect evidence of which disciplines count, drawn from this section only: the four tracks require courses with the prefixes BIO, CHE, GEO, PHY and AST, and the double-major prose names "Biology, Biochemistry, Geology, Chemistry or Physics" as the natural-science disciplines (p.108). That is the best-supported reading of the category, and it is an inference, not a list.

**Line 5 — the 16X cap.** "no more than two 16X courses from the natural science disciplines may be counted toward the minor" (p.109). The 16X families are not enumerated; evidenced members across the assigned sections are GEO 167, GEO 168 (pp.110–111), BIO 161 and BIO 165 (in the 160s, so 16X), and AST 166 (p.109). [D15] Type `open`.

**No culminating-experience alternative.** Unlike the major, the minor's culminating experience is ENV 401 itself — "the culminating experience for seniors as they complete the Environmental Science Minor or Major" (p.110). ENV 457, ENV 471 and ENV 408-409 are **not** required of minors, and the minor's requirement sentence does not list them.

### ambiguities

**E1 — Does the minor require a culminating experience beyond ENV 401?**

Reading 1: No. The requirement sentence lists only ENV 201, ENV 265, ENV 401 plus four natural-science courses, and ENV 401's own description says it "will serve as the culminating experience for seniors as they complete the Environmental Science Minor or Major" (p.110).

Reading 2: Yes, by analogy with the major, which adds "either ENV 408-409, ENV 457 or ENV 471 (culminating experience)" on top of the same three ENV courses (p.109).

Judgement: **Reading 1 is correct**, decided twice over. First by arithmetic: 0.25 + 1 + 0.25 + 4 = 5.5, exactly the stated "Total of 5.5 courses" (p.109); adding a 1.0-unit culminating experience would give 6.5. Second by the words "the culminating experience for seniors as they complete the Environmental Science Minor or Major" (p.110), which names the minor explicitly. Nothing for a registrar to confirm; flagged because the major's core block is otherwise identical and invites the wrong inference.

**E2 — "at least four other courses": is the minor 5.5 units or open-ended above it?**

Reading 1: Exactly four, because the stated total is 5.5 and four is what closes it.

Reading 2: Four is a floor and a student may count more natural-science courses toward the minor.

- **Registrar question, the catalogue reads two ways (checked Dec 21, 2026):** Reading A: exactly four natural-science courses (total 5.5). Reading B: four is a floor and extra courses may count. Matters only for the 3-unique-courses check of a student with two programs; the minimum plan is the same. Evidence: p.109: "take at least four other courses in the natural sciences"; p.109: "Total of 5.5 courses."; p.12: "3 courses for a minor must be unique" [Q056]

**E3 — What counts as "the natural sciences", and does Environmental Science itself count?**

Reading 1: The four courses must be in disciplines other than ENV — the word "other" in "at least four other courses in the natural sciences" means other than the three ENV courses just named, and in practice the ENV prefix offers only ENV 260, 307, 360, 370 (Special Topics and Directed Study, pp.109–110) besides those three.

Reading 2: "other" means merely "additional", and further ENV courses qualify.

- **Department question (checked Dec 21, 2026):** May ENV special-topics or directed-study courses (ENV 260, 307, 360, 370) count as natural-science courses for the Environmental Science minor? Evidence: p.109: "take at least four other courses in the natural sciences"; p.109-110 list ENV 260, 360 Special Topics and ENV 307, 370 Directed Study with no statement either way [Q057]

**E4 — Who is bound by the "other than the major discipline" rule, and how far does it reach?**

Reading 1: Only students majoring in a natural science discipline are bound; such a student's four courses must come from natural-science disciplines other than their own major's.

Reading 2: It also bars, say, a Biology major from counting any Biology course, including ones already counted toward the major — i.e. it is a no-double-count rule.

- **Department question (checked Dec 21, 2026):** Which majors count as "a natural science discipline" for the Environmental Science minor rule (e.g. is Psychology, Kinesiology or Mathematics one)? Evidence: p.109: "Students ... who are majoring in a natural science discipline must focus coursework for the minor in natural science disciplines other than the major discipline." (set not defined; p.108 names Biology, Biochemistry, Geology, Chemistry, Physics only in the double-major rule) [Q058]

### expected_planner_output

- **exact set of course units required (counted):** 5.5 units. Named: ENV 201 (0.25), ENV 265 (1.0), ENV 401 (0.25) = 1.5. Unnamed: four natural-science courses (4.0), chosen in consultation with an Environmental Science Minor faculty member, capped at two 16X courses, and — for natural-science majors — drawn from disciplines other than the major's.
- **catalogue_total:** "Total of 5.5 courses." (p.109)
- **derived_total:** 5.5 units
- **total_matches:** yes (0.25 + 1 + 0.25 + 4 = 5.5)
- **cognates:** none as such; the four natural-science courses are by definition outside the ENV prefix (on Reading E3-1) but the catalogue calls them requirements, not cognates. The minor's cognate column is empty — contrast three of the four major tracks, which state cognates explicitly.
- **core_overlap** (only where stated): ENV 265 — "Partially satisfies the SM Knowledge in the Hanover Core. Satisfies the SL Knowledge in the Hanover Core. Satisfies the S Skills in the Hanover Core. Partially satisfies the SM CCR. Satisfies the SL CCR. Satisfies the S ACE." (p.110). ENV 201 and ENV 401 carry no stated attribution and are "Pass/Fail only" (p.110). The four unnamed courses have no determinable Core value, since they are not named. **A planner cannot compute Core overlap for 4 of the 5.5 units of this minor.**
  - No cap on Core double-counting is stated for this minor. The neighbouring Environmental Studies minor does state one — "No more than two elective courses in the minor can also meet the student's Hanover Core or CCRs/ACEs courses." (p.111) — and it must **not** be transferred here.
- **free_electives:** 35 − 5.5 = **29.5**, **upper bound** (Core double-counting undetermined; ENV 265 alone is stated to carry SL + S + partial SM).
- **blocking_conditions:**
  - ENV 201 "must first be taken in the freshman or sophomore year" (p.109) and "Offered Winter Term only" (p.110) — two opportunities at most, and the word "first" implies the course may be retaken later (it is "May also be taken by students not enrolled in the Environmental Science Minor or Major", p.110).
  - ENV 401 "must be taken in the senior year" (p.109), "Offered Winter Term only", "Pass/Fail only" (p.110) — one opportunity, in a single term of a single year.
  - "In consultation with an environmental Science Minor faculty member" (p.109) — the four-course selection requires a named faculty consultation the catalogue does not otherwise specify.
  - "A student may not elect a minor in the discipline in which he or she is majoring." (college-rules.txt, p.12) — an Environmental Science major cannot add this minor; combined with the p.109 restriction, a Biology major may hold it but must avoid Biology in the four.
  - "At least 50 percent of courses in a minor area of study must be taken at Hanover College" (college-rules.txt, p.11).
  - "A minimum cumulative grade-point average of 2.00 in the minor, including all courses in the department of the minor and any required cognate courses" (college-rules.txt, p.12) — unresolvable against two mandatorily Pass/Fail courses.
  - "At least ... 3 courses for a minor must be unique." (college-rules.txt, p.12) — with only four named-category courses available to share, and 1.5 units locked in fractional ENV seminars, this is tight for a natural-science major.
  - ENV 265 "Fee charged." (p.110).

### notes_for_reviewer
- **Four of the minor's 5.5 units are unnamed.** "at least four other courses in the natural sciences" (p.109) is the single largest unnamed requirement in the assigned sections. A planner cannot validate a plan against it, cannot compute Core overlap for it, and cannot sequence it. The honest planner output is a named-faculty-consultation prompt, not a course list.
- **The 16X cap refers to a family the catalogue never enumerates** (p.109), and the same wildcard construction appears five times in this section in four different spellings ("GEO 16X", "Geo16X", "Geo16x", "16X courses"). Any string matcher will miss at least one.
- **1.5 of the 5.5 units are Pass/Fail-only courses** (ENV 201, ENV 401, p.110) against a minor that requires a 2.00 GPA "including all courses in the department of the minor" (college-rules.txt, p.12). Either P/F units are excluded from that computation or the rule cannot be applied as written. **Remedy: confirm with the registrar whether P/F units are excluded from the minor GPA; if they are, state so in the planner rather than showing a GPA that cannot be computed.**
- **The minor's culminating experience is ENV 401, not a thesis or internship** (p.110). A planner that copies the major's core block will add a spurious 1.0-unit culminating requirement and report 6.5 units.
- **The "other than the major discipline" rule has no stated list of natural science disciplines** (p.109). Combined with the undefined category in line 4, two of this minor's six requirement lines rest on an undefined term.
- **A student may take ENV 201 without declaring** — "May also be taken by students not enrolled in the Environmental Science Minor or Major" (p.110) — so the freshman/sophomore timing rule can be satisfied by a student who declares the minor later. The word "first" in "must first be taken in the freshman or sophomore year" (p.109) is doing real work and should not be dropped.
- **Cross-program interaction worth checking:** the Environmental Studies minor (p.110) also requires ENV 265. A student holding both minors would share that unit, leaving only 4.5 and 5 units respectively against the 3-unique rule (college-rules.txt, p.12) — workable, but the two minors are adjacent in the catalogue and easily confused.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| ANTH 222 | Prerequisite: ANTH 162 or a sociology gateway course. Identical to SOC 222. | 1 unit (default, p.54) | 55 |
| AST 166 | none printed | 1 unit (default, p.54) | 64 |
| BIO 161 | This class is open only to first-year students. | 1 unit (default, p.54) | 66 |
| BIO 165 | Not open to students with prior credit in Bio 161 or equivalent. | 1 unit (default, p.54) | 66 |
| BIO 185 | Prerequisite: BIO 161. | 1 unit (default, p.54) | 66 |
| BIO 214 | The course will include not only an exploration of animal and plant diversity, but also immerse students in the cultural aspects of Belizean living, particularly as it relates to societal views and preservation of biological diversity Prerequisite BIO 221. | 1 unit (default, p.54) | 66 |
| BIO 221 | Prerequisites: BIO 185. Prerequisite/co-requisite: CHE 161 or equivalent. | 1 unit (default, p.54) | 66 |
| BIO 225 | Prerequisite: BIO 161 or BIO165. | 1 unit (default, p.54) | 66 |
| BIO 227 | Prerequisite: BIO 161. | 1 unit (default, p.54) | 67 |
| BIO 231 | Prerequisite: BIO 185. | 1 unit (default, p.54) | 67 |
| BIO 234 | Prerequisite: BIO 161. | 1 unit (default, p.54) | 67 |
| BIO 235 | Prerequisite: BIO 185. | 1 unit (default, p.54) | 67 |
| BIO 308 | Prerequisite: permission of directing professor. | 0.25 unit (stated) | 67 |
| BIO 309 | Prerequisite: permission of directing professor. | 0.50 unit (stated) | 67 |
| BIO 312 | Prerequisite: 231. | 1 unit (default, p.54) | 67 |
| BIO 313 | Prerequisite: BIO 231. | 1 unit (default, p.54) | 67 |
| BIO 314 | Prerequisite: BIO 221. | 1 unit (default, p.54) | 67 |
| BIO 315 | Prerequisite: BIO 231. | 1 unit (default, p.54) | 67 |
| BIO 316 | Prerequisite: BIO 231. | 1 unit (default, p.54) | 67 |
| BIO 317 | Prerequisite: BIO 231. Offered alternate years. | 1 unit (default, p.54) | 67 |
| BIO 332 | Prerequisite: BIO 231. | 1 unit (default, p.54) | 68 |
| BIO 333 | Prerequisite: 221. Not open to students with prior credit in BIO 223. | 1 unit (default, p.54) | 68 |
| BIO 335 | Prerequisites: BIO 221 or BIO 231. | 1 unit (default, p.54) | 68 |
| BIO 380 | Prerequisite: Permission of directing professor. | 1 unit (default, p.54) | 68 |
| CHE 161 | none printed | 1 unit (default, p.54) | 73 |
| CHE 185 | Prerequisite: 161. | 1 unit (default, p.54) | 73 |
| CHE 221 | Prerequisite: Che 185. | 1 unit (default, p.54) | 74 |
| CHE 222 | Prerequisite: Che 221. | 1 unit (default, p.54) | 74 |
| CHE 225 | Prerequisite CHE 185. | 1 unit (default, p.54) | 74 |
| CHE 311 | Prerequisites: CHE 185, PHY 185, MAT 121. Offered alternate years. | 1 unit (default, p.54) | 74 |
| CHE 324 | Prerequisite: CHE 222. | 1 unit (default, p.54) | 75 |
| CHE 325 | Prerequisite: 225. | 1 unit (default, p.54) | 75 |
| CHE 341 | Prerequisites: CHE 222 and BIO 185. | 1 unit (default, p.54) | 75 |
| CHE 351 | no course entry in the 2026-27 catalogue | | |
| ENV 201 | Must first be taken by students in the freshman or sophomore year. Offered Winter Term only. 0.25 unit. | 0.25 unit (stated) | 110 |
| ENV 260 | none printed | 1 unit (default, p.54) | 109 |
| ENV 265 | none printed | 1 unit (default, p.54) | 110 |
| ENV 307 | none printed | 0.5 unit (Directed Study 307, p.54) | 110 |
| ENV 401 | Must be taken in the senior year. Offered Winter Term only. | 0.25 unit (stated) | 110 |
| ENV 408 | none printed | 0.50 unit (stated) | 110 |
| ENV 409 | none printed | 0.50 unit (stated) | 110 |
| ENV 457 | Permission of advisor. | 1 unit (default, p.54) | 110 |
| ENV 471 | Prerequisite: Senior standing and consent of the directing professor. | 1 unit (default, p.54) | 110 |
| ENV 496 | none printed | 1 unit (default, p.54) | 110 |
| GEO 160 | none printed | 1 unit (default, p.54) | 116 |
| GEO 167 | Not open to students with prior credit in a 16X course. | 1 unit (default, p.54) | 116 |
| GEO 168 | Prerequisite: permission of the instructor. Not open to students with prior credit in a Geo16X course. Offered Spring Term alternate years. | 1 unit (default, p.54) | 116 |
| GEO 222 | Not open to students with credit in GEO 221. | 1 unit (default, p.54) | 116 |
| GEO 225 | Prerequisite: a 16X course. Not open to students with credit in GEO 224. Offered Fall Term alternate years. | 1 unit (default, p.54) | 116 |
| GEO 235 | Not open to students with prior credit in GEO 236. | 1 unit (default, p.54) | 116 |
| GEO 240 | Prerequisite: Permission of instructor. Not open to students with credit in GEO 239. Offered May Term of alternate years. | 1 unit (default, p.54) | 116 |
| GEO 263 | Not open to students with credit in GEO 262. | 1 unit (default, p.54) | 117 |
| GEO 321 | Prerequisite: a Geo 16X course. Not open to students with credit in GEO 327. Offered Winter Term alternate years. | 1 unit (default, p.54) | 117 |
| GEO 324 | Prerequisite: a 16X course. Not open to students with credit in GEO 323. Offered Winter Term alternate years. | 1 unit (default, p.54) | 117 |
| GEO 328 | Prerequisite: a Geo 16X course and permission of the instructor. Offered Fall Term. | 1 unit (default, p.54) | 117 |
| GEO 335 | Prerequisite: a 16X course. Not open to students with credit in GEO 334. Offered Fall Term alternate years. | 1 unit (default, p.54) | 117 |
| GEO 337 | This course is taught at various field locations during Spring Term and emphasizes application of field-based geological methods, including mapping of rock units and structures, section measuring, GPS data collection and navigation, and wilderness safety. Prerequisites: a 16X course and permission of instructor. Not open to students with credit in GEO 237. Offered Spring Term alternate years. | 1 unit (default, p.54) | 117 |
| GEO 496 | none printed | 1 unit (default, p.54) | 118 |
| HIS 268 | Offered alternate years. | 1 unit (default, p.54) | 130 |
| MAT 121 | Prerequisite: MAT 113, or placement at the Ready for Calculus level. | 1 unit (default, p.54) | 139 |
| MAT 217 | none printed | 1 unit (default, p.54) | 139 |
| PHI 164 | none printed | 1 unit (default, p.54) | 148 |
| PHY 161 | Prerequisite: MAT 101, MAT 113, MAT 121 (or above), placement at the Ready for Precalculus level or above, or concurrent enrollment in MAT 101. Not open to students with prior credit in Phy 162 or equivalent. | 1 unit (default, p.54) | 151 |
| PHY 162 | Prerequisite: MAT121 (or above) or concurrent enrollment in MAT 121. Not open to students with prior credit in Phy 161 or equivalent. | 1 unit (default, p.54) | 151 |
| PHY 185 | Prerequisite: 161 or 162. Not open to students with prior credit in Phy 186 or equivalent. | 1 unit (default, p.54) | 151 |
| PHY 186 | Prerequisites: 161 or 162; Not open to students with prior credit in PHY 185 or equivalent. | 1 unit (default, p.54) | 152 |
| PHY 320 | Prerequisite: 186. | 1 unit (default, p.54) | 152 |
| PHY 331 | Prerequisites: 162 and MAT 122. | 1 unit (default, p.54) | 152 |
| PHY 332 | Prerequisite: 186. | 1 unit (default, p.54) | 152 |
| PHY 341 | Prerequisite: PHY 225. Offered alternate years. | 1 unit (default, p.54) | 153 |
| PLS 225 | none printed | 1 unit (default, p.54) | 154 |
| SOC 229 | no course entry in the 2026-27 catalogue | | |
| THS 164 | none printed | 1 unit (default, p.54) | 178 |
