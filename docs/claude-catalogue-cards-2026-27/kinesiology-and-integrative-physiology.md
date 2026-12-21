# Derived Requirements — Kinesiology and Integrative Physiology

Source file: `/home/claude/review/sections/kinesiology-and-integrative-physiology.txt` (catalogue pages 134–136).
Shared frame read: `/home/claude/review/college-rules.txt` (pages 7–17), `/home/claude/review/core-rules.txt` (pages 27–54).

**Programs found in this section: 3** — Kinesiology and Integrative Physiology major (BA), Kinesiology and Integrative Physiology major (BS), Kinesiology and Integrative Physiology minor.

Not programs: the KIP course list (pp. 134–136) is a course inventory. The catalogue names no track or concentration within either degree. The section file's leading page-134 block (the Journalism minor text) belongs to the Journalism section and is adjudicated there, not here; the trailing "Latin / Faculty: Baechle, O'Neill, Pittenger" line belongs to the Latin section and defines nothing.

Textual note carried through every entry below: the catalogue prints the cognate headers as "<Cognate courses:" (p. 134, twice). The leading "<" is a stray character in the catalogue text, not part of a requirement.

---

## Program 1

### name
Kinesiology and Integrative Physiology — Bachelor of Arts

### type
major-BA

### pages
134 (requirement text); 135–136 (prerequisites of required courses); 8–9 (degree and culminating-experience rules)

### verbatim
1. "Major - Bachelor of Arts: KIP 161; 215; 225; 230; 326; 327; 463; and two additional units at or above the 300-level in either KIP or HMS." (p. 134)
2. "Cognate courses: choose three of the following courses BIO 161; BIO 185; CHE 161; CHE 185; and MAT 217 or PSY 217." (p. 134)
3. "Total of 9 units in the major plus 3 cognate units = 12 units." (p. 134)
4. "Prerequisite: Bio 165, 185 or KIP 161." (p. 135, under KIP 215)
5. "Prerequisite: BIO 165, 185 or KIP 161." (p. 135, under KIP 230)
6. "Prerequisite: KIP 215." (p. 135, under KIP 326 Biomechanics)
7. "Prerequisite: KIP 230." (p. 135, under KIP 327 Physiology of Exercise)
8. "All majors must, during their senior year, complete a senior culminating experience, which requires the integration or application of knowledge gained in courses related to the major." (p. 8)

### requirements
1. `all of: KIP 161, KIP 215, KIP 225, KIP 230, KIP 326, KIP 327, KIP 463` — unit_value 7 — status **exact** (the catalogue writes bare numbers after "KIP 161"; the prefix carries — see Ambiguity A)
2. `2 units from KIP or HMS at or above the 300-level` — unit_value 2 — status **ambiguous** (see Ambiguity B)
3. `3 of: BIO 161, BIO 185, CHE 161, CHE 185, (MAT 217 or PSY 217)` — cognate — unit_value 3 — status **exact** on the selection rule, **ambiguous** on whether the "MAT 217 or PSY 217" pair counts as one item of the list of five (see Ambiguity C)

### alternatives
**Line 1** — no alternatives. All seven are required outright: KIP 161, 215, 225, 230, 326, 327, 463.

**Line 2 — "two additional units at or above the 300-level in either KIP or HMS", fully expanded.** The 300-and-above courses the catalogue lists in these two prefixes are:
- KIP: 307 (0.50 unit, p. 135), 322, 323, 324, 326, 327, 328, 330, 331, 345, 355, 356, 357, 360, 370, 462, 463, 471 (pp. 135–136)
- HMS: 307 (0.50 unit, p. 125), 324, 325, 357, 360, 370, 457, 461, 471 (p. 125)
- Excluded in practice because already required at line 1: KIP 326, KIP 327, KIP 463 (otherwise the stated total of 9 major units cannot be reached).
- Type `open`: KIP 360 / HMS 360 Special Topics and KIP 370 / HMS 370 Directed Study carry no fixed content, and p. 54 states that "any department may offer Special Topics courses (260 and 360) … and Directed Study courses (307, 1/2 unit; 370, one unit)" — so this category cannot be closed from the catalogue.
- Note the word used is **units**, not courses, so two 0.50-unit directed studies (KIP 307 + HMS 307) would be *one* unit, not two — see expected_planner_output.

**Line 3 — "choose three of the following", fully expanded. All 16 admissible sets:**
- (3a) BIO 161 + BIO 185 + CHE 161
- (3b) BIO 161 + BIO 185 + CHE 185
- (3c) BIO 161 + CHE 161 + CHE 185
- (3d) BIO 185 + CHE 161 + CHE 185
- (3e) BIO 161 + BIO 185 + MAT 217
- (3f) BIO 161 + BIO 185 + PSY 217
- (3g) BIO 161 + CHE 161 + MAT 217
- (3h) BIO 161 + CHE 161 + PSY 217
- (3i) BIO 161 + CHE 185 + MAT 217
- (3j) BIO 161 + CHE 185 + PSY 217
- (3k) BIO 185 + CHE 161 + MAT 217
- (3l) BIO 185 + CHE 161 + PSY 217
- (3m) BIO 185 + CHE 185 + MAT 217
- (3n) BIO 185 + CHE 185 + PSY 217
- (3o) CHE 161 + CHE 185 + MAT 217
- (3p) CHE 161 + CHE 185 + PSY 217
- (Sets (3a)–(3d) are the four that take no statistics course; (3e)–(3p) are the twelve that do.)

### ambiguities

**Ambiguity A — bare course numbers after the first.**
- Reading 1: "KIP 161; 215; 225; 230; 326; 327; 463" means KIP 161, KIP 215, KIP 225, KIP 230, KIP 326, KIP 327, KIP 463.
- Reading 2: the numbers after the first are prefix-free.
- **I judge Reading 1 correct.** The deciding evidence is that the catalogue describes a course at every one of those numbers under the KIP heading — KIP 215, 225, 230, 326, 327, 463 all appear on pp. 135–136 — and the minor on the same page uses the same shorthand ("Minor: KIP 161; 215; 230; 327", p. 134). Reading 2 leaves "215" undefined. Nothing for a registrar to confirm; recorded because a literal parser will emit prefix-less codes.

**Ambiguity B — line 2, "two additional units at or above the 300-level in either KIP or HMS".**
- Reading 1: two units may be drawn from KIP, from HMS, or one from each — "either … or" is inclusive here.
- Reading 2: "either KIP or HMS" forces both units into the same prefix.
- **No open question (checked Dec 21, 2026): the earlier doubt was the card writer's guess, not catalogue text.** "In either KIP or HMS" names the allowed prefixes; no words require both units to share one prefix. Evidence: "two additional units at or above the 300-level in either KIP or HMS" (p.134) [Q103]
- **Second open question:** whether KIP 462, KIP 471 or HMS 457/461/471 may fill line 2. All are at or above the 300 level in those prefixes and so qualify literally, but KIP 471 states "Prerequisite: KIP 462 and senior major status" (p. 136) and KIP 462 is not required in the BA — so a BA student reaching for KIP 471 must add KIP 462 as well. See notes.

**Ambiguity C — line 3, how many items the cognate list has.**
- Reading 1: the list has five items — BIO 161, BIO 185, CHE 161, CHE 185, and "MAT 217 or PSY 217" as a single item — so "choose three" picks three of five, and at most one statistics course can be counted.
- Reading 2: the list has six items (MAT 217 and PSY 217 separately), so a student could count both MAT 217 and PSY 217 toward the three.
- **Settled by the catalogue (checked Dec 21, 2026):** MAT 217 and PSY 217 are one choice; only one of them counts toward the three cognates. Evidence: "choose three of the following courses BIO 161; BIO 185; CHE 161; CHE 185; and MAT 217 or PSY 217." (p.134) [Q104]

**Ambiguity D — which course is the BA's senior culminating experience.**
- Reading 1: KIP 463 Capstone Seminar is it.
- Reading 2: KIP 471 Senior Thesis is it, and 463 is an ordinary requirement.
- Reading 3: the BA has none specified and the student must arrange one.
- **Answered (rechecked Dec 21, 2026):** KIP 463 "Capstone Seminar" (p.136) is the BA culminating experience; the owner named it on Dec 18, 2026 (docs/todo.md, row AE). The BA list itself does not mark it. Earlier question: Which course is the KIP Bachelor of Arts senior culminating experience (KIP 463 or another)? [V-Q105] Evidence: BA line has no marker: "KIP 161; 215; 225; 230; 326; 327; 463; and two additional units" (p.134); "A senior thesis, an internship, or a specific course fulfills this requirement, depending on the major." (p.8) [Q105]

### expected_planner_output

**Exact set of course units required, counted:**
- 7 units: KIP 161, KIP 215, KIP 225, KIP 230, KIP 326, KIP 327, KIP 463
- 2 units: 300-level-or-above KIP/HMS, not already counted
- 3 units (cognate): three of BIO 161, BIO 185, CHE 161, CHE 185, (MAT 217 or PSY 217)
= **12 units**

**catalogue_total**: "Total of 9 units in the major plus 3 cognate units = 12 units." (p. 134)

**derived_total**: 7 + 2 = 9 units in the major; + 3 cognate units = **12 units**.

**total_matches**: **Yes.** 7 + 2 = 9 ✓ and 9 + 3 = 12 ✓. Note that this major is the one in the whole assigned set that states its total in **units** rather than courses, which removes the course-vs-unit gap that affects HMS and History — but only if line 2 is enforced as two *units* and not two *courses*. If a planner lets two 0.50-unit directed studies (KIP 307 + HMS 307, pp. 135, 125) fill line 2, the derived total becomes 8 + 3 = 11 units, one short of the stated 12. That is the only route to a mismatch.

**cognates**: stated explicitly by the catalogue and **counted outside the 9 major units**, then added in to reach 12:
- BIO 161, BIO 185, CHE 161, CHE 185 (choose from), and MAT 217 **or** PSY 217 — exactly three of these five slots.
- All are outside the KIP prefix. The catalogue's phrasing — "9 units in the major **plus** 3 cognate units" (p. 134) — means a planner must display them as a separate block, not folded into the major list. They are, however, inside the major GPA: "all courses in the department of the major, and any required cognate courses" (p. 8).

**core_overlap** (catalogue-stated only):
- KIP 161 — "Satisfies the SL CCR and partially satisfies the SM CCR" (p. 134); listed under "SL courses" in the Hanover Core (p. 39).
- KIP 327 — "Satisfies W2 ACE." (p. 135); listed under Writing 2 (W2) in the Hanover Core (p. 47).
- Cognate courses as listed in the Core: BIO 161 and CHE 161 under "SL courses" (p. 39); MAT 217 and PSY 217 under "SM courses" (p. 39). BIO 185 is listed under SL (p. 39). CHE 185 is **not** in the Core's SL or SM lists (pp. 39–40) — a planner must not assume it carries a Core designation.
- Nothing is stated for KIP 215, 225, 230, 326 or 463.
- A student choosing cognate set (3a) BIO 161 + BIO 185 + CHE 161 would hold three SL courses, but the Core requires "3 units, different disciplines, at least 1 SL" (p. 28) — two of those three are the same discipline (Biology), so the set does not clear the Core's distribution by itself. A planner must check the discipline rule, not just the count.

**free_electives**: 35 − 12 = **23 units**, an **upper bound**. The catalogue states no general rule permitting or prohibiting double-counting between the Core and a major; it says only that Skills courses are mostly fulfilled "in conjunction with Knowledge courses or their major requirements" (p. 28). Two required courses (KIP 161, KIP 327) and up to three cognates carry stated Core designations, so some of the Core load is absorbed — but the Core's 2 LA units, 2 HS units, PP, RP, 2 WL units, HW and the remaining SM/SL unit (pp. 28–29) fall almost entirely on the 23. True free electives are materially fewer than 23.

**blocking_conditions**:
- KIP 215 — "Not recommended for first-year students. Prerequisite: Bio 165, 185 or KIP 161." (p. 135). Satisfied by the major's own KIP 161, so the chain opens with 161.
- KIP 230 — "Prerequisite: BIO 165, 185 or KIP 161." (p. 135). Same.
- KIP 326 Biomechanics — "Prerequisite: KIP 215." (p. 135). Forces 161 → 215 → 326, a three-term chain.
- KIP 327 Physiology of Exercise — "Prerequisite: KIP 230." (p. 135). Forces 161 → 230 → 327.
- KIP 322 — "Prerequisite: KIP 215." (p. 135); KIP 323, 324, 328 — each "Prerequisite: KIP 230" (p. 135); KIP 345 — "Prerequisite: KIP 230." (p. 136). All bear on line 2.
- KIP 330 — "Prerequisite: Junior or Senior standing." (p. 135). A year-standing rule on a line-2 option.
- KIP 355 — "Prerequisite: Permission of instructor." (p. 136); KIP 356 — "Prerequisite: Permission from instructor." (p. 136); KIP 357 — "Prerequisite: Consent of the Department." (p. 136). Each is `external` on a line-2 option.
- KIP 471 — "Prerequisite: KIP 462 and senior major status." (p. 136). A BA student cannot use KIP 471 for line 2 without also taking KIP 462, which the BA does not require.
- KIP 462 — "Prerequisites: KIP 327; MAT 217 or PSY 217." (p. 136). If a BA student wants KIP 462 for line 2, the cognate choice must include the statistics slot — i.e. sets (3a)–(3d) foreclose it.
- KIP 323 Medical Terminology is "Online." (p. 135) — a modality note a planner should surface.
- Senior-year timing — "All majors must, during their senior year, complete a senior culminating experience" (p. 8), read with Ambiguity D.
- Degree rules — "a minimum of 35 course units, at least 17 of which must be taken at Hanover College" (p. 7); "At least 50 percent of courses in a major area of study must be taken at Hanover College"; "No more than two courses in which a student has earned a grade in the D range may be counted toward the fulfillment of a major"; "a minimum grade point average of 2.0 in their major courses, including all courses in the department of the major, and any required cognate courses" (p. 8).
- Two-program overlap — "At least 7 courses for a major and 3 courses for a minor must be unique" (p. 12).
- The catalogue states no alternate-year offering for any KIP course.

### notes_for_reviewer
1. **The BA's culminating experience is never named** (p. 134). Every other major in the assigned set marks it in the requirement line. Since p. 8 makes it a graduation condition, a planner that silently assumes KIP 463 may certify a degree the registrar would not. See Ambiguity D.
2. **BIO 165 vs BIO 161.** KIP 215 and KIP 230 accept "Bio 165, 185 or KIP 161" (p. 135) — **BIO 165**, which is *not* one of the five cognate options (the options are BIO 161 and BIO 185, p. 134). A planner must not treat the cognate BIO 161 as the prerequisite-satisfying course; the prerequisite here is satisfied by the major's own KIP 161, by BIO 165, or by BIO 185. BIO 161 appears in the cognate list but **not** in the KIP 215/230 prerequisite list. This is an easy and consequential confusion.
3. **CHE 185 has no stated Core designation** (absent from the Core's SM and SL lists, pp. 39–40) while BIO 161, BIO 185 and CHE 161 do. Cognate choice therefore changes how much Core a student clears, and a planner should show that.
4. **Line 2 is stated in units, line 1 and the totals in units too** — but the HMS major on p. 125 and the minors are stated in *courses*. A planner handling both prefixes must not apply one accounting rule to both.
5. **KIP 326, 327 and 463 cannot be double-counted into line 2.** The catalogue does not say so; the stated total of 9 is the only evidence.
6. **A BA student cannot reach KIP 471 Senior Thesis without adding KIP 462** (p. 136), which is not a BA requirement — an extra unit beyond the stated 12 for any student wanting a thesis.
7. **Cognates sit outside the 9 but inside the major GPA** (p. 8). A planner that shows cognates as "electives" will mis-state both the total and the GPA basis.
8. **Overlap with Health and Movement Studies is heavy** in both directions; see note 7 of the HMS entry. Under p. 12's uniqueness rule a KIP major plus an HMS minor is not generally buildable.

---

## Program 2

### name
Kinesiology and Integrative Physiology — Bachelor of Science

### type
major-BS

### pages
134 (requirement text); 135–136 (prerequisites); 8 (BS rules and culminating experience)

### verbatim
1. "Major - Bachelor of Science: KIP 161; 215; 225; 230; 326; 327; 462; and three additional units at or above the 300-level in either KIP or HMS." (p. 134)
2. "Cognate courses: BIO 161; BIO 185; CHE 161; CHE 185; MAT 217 or PSY 217; either CHE 221 and 222 or PHY 161 and 185." (p. 134)
3. "Total of 10 major courses, plus 7 cognates = 17 units." (p. 134)
4. "Prerequisites: KIP 327; MAT 217 or PSY 217." (p. 136, under KIP 462 Research Methods and Data Analysis)
5. "Bachelor of Science majors require more focus on the discipline and the natural sciences in general, while adhering to the college's general degree requirements." (p. 8)
6. "Due to the elevated number of major requirements, students pursuing a BS major will not be allowed to complete two majors." (p. 8)

### requirements
1. `all of: KIP 161, KIP 215, KIP 225, KIP 230, KIP 326, KIP 327, KIP 462` — unit_value 7 — status **exact**
2. `3 units from KIP or HMS at or above the 300-level` — unit_value 3 — status **ambiguous** (same two questions as BA Ambiguity B)
3. `all of: BIO 161, BIO 185, CHE 161, CHE 185` — cognate — unit_value 4 — status **exact**
4. `1 of: MAT 217, PSY 217` — cognate — unit_value 1 — status **exact**
5. `sequence (choose 1): CHE 221+CHE 222 | PHY 161+PHY 185` — cognate — unit_value 2 — status **exact**

### alternatives
**Line 1** — none; all seven required outright.

**Line 2 — three units at or above the 300 level in KIP or HMS, fully expanded.** Same candidate pool as the BA's line 2:
- KIP: 307 (0.50 unit), 322, 323, 324, 328, 330, 331, 345, 355, 356, 357, 360, 370, 463, 471 (pp. 135–136) — KIP 326, 327 and 462 are excluded because line 1 already consumes them.
- HMS: 307 (0.50 unit), 324, 325, 357, 360, 370, 457, 461, 471 (p. 125).
- Type `open`: KIP/HMS 360 Special Topics and KIP/HMS 370 Directed Study are open-content by design (p. 54).
- KIP 471 is reachable here, unlike in the BA, because its prerequisite KIP 462 is required at line 1: "Prerequisite: KIP 462 and senior major status." (p. 136).

**Line 4 — fully expanded:**
- (4a) MAT 217 Applied Statistics
- (4b) PSY 217 Statistical Analysis

**Line 5 — fully expanded:**
- (5a) CHE 221 **+** CHE 222
- (5b) PHY 161 General Physics I **+** PHY 185 General Physics II

**Full cognate combinations, fully expanded — all 4:**
- BIO 161 + BIO 185 + CHE 161 + CHE 185 + MAT 217 + CHE 221 + CHE 222
- BIO 161 + BIO 185 + CHE 161 + CHE 185 + MAT 217 + PHY 161 + PHY 185
- BIO 161 + BIO 185 + CHE 161 + CHE 185 + PSY 217 + CHE 221 + CHE 222
- BIO 161 + BIO 185 + CHE 161 + CHE 185 + PSY 217 + PHY 161 + PHY 185

### ambiguities

**Ambiguity E — "Total of 10 major courses, plus 7 cognates = 17 units" mixes its units of account.**
- Reading 1: the major side is counted in courses (10) and the whole in units (17), with the two treated as equal because every course is assumed to be one unit.
- Reading 2: the major side is 10 units, and "courses" is loose wording — which is how the BA line on the same page is written ("9 units in the major").
- **Settled by the catalogue (checked Dec 21, 2026):** Line 2 is counted in units, so a 0.50-unit KIP 307 supplies half of one of the three units. Evidence: "three additional units at or above the 300-level in either KIP or HMS" (p.134); "KIP 307 Directed Study - 0.50 unit." (p.135) [Q106]

**Ambiguity F — line 2, prefix and reuse.** Identical to Ambiguity B of the BA: whether the three units may be split across KIP and HMS, and which 300-level courses are foreclosed by line 1. Same adjudication: a split is allowed ("additional units … in either KIP or HMS"), and KIP 326/327/462 are foreclosed because otherwise the stated 10 cannot be reached.

**Ambiguity G — which course is the BS's culminating experience.**
- Reading 1: KIP 462 Research Methods and Data Analysis.
- Reading 2: KIP 471 Senior Thesis, taken under line 2.
- **Department question (checked Dec 21, 2026):** Which course is the KIP Bachelor of Science senior culminating experience (KIP 462, KIP 471 or another)? Evidence: BS line has no marker: "KIP 161; 215; 225; 230; 326; 327; 462; and three additional units" (p.134); "A senior thesis, an internship, or a specific course fulfills this requirement, depending on the major." (p.8) [Q107]

### expected_planner_output

**Exact set of course units required, counted:**
- 7 units: KIP 161, KIP 215, KIP 225, KIP 230, KIP 326, KIP 327, KIP 462
- 3 units: 300-level-or-above KIP/HMS, not already counted
- 4 units (cognate): BIO 161, BIO 185, CHE 161, CHE 185
- 1 unit (cognate): MAT 217 **or** PSY 217
- 2 units (cognate): CHE 221 + CHE 222 **or** PHY 161 + PHY 185
= **17 units**

**catalogue_total**: "Total of 10 major courses, plus 7 cognates = 17 units." (p. 134)

**derived_total**: 7 + 3 = 10 in the major; cognates 4 + 1 + 2 = 7; total **17 units**.

**total_matches**: **Yes.** 7 + 3 = 10 ✓; 4 + 1 + 2 = 7 ✓; 10 + 7 = 17 ✓. The only route to a mismatch is 0.50-unit directed studies inside line 2 (see Ambiguity E), which would give 9.5 or 9.0 major units against a claimed 10.

**cognates**: seven units, all outside the KIP prefix, counted **outside** the 10 major units and added in to reach 17:
- BIO 161, BIO 185, CHE 161, CHE 185 (all four required — note the BS does **not** offer the BA's choose-three)
- MAT 217 **or** PSY 217
- CHE 221 + CHE 222 **or** PHY 161 + PHY 185
Inside the major GPA per p. 8 ("any required cognate courses").

**core_overlap** (catalogue-stated only):
- KIP 161 — "Satisfies the SL CCR and partially satisfies the SM CCR" (p. 134); listed under SL in the Core (p. 39).
- KIP 327 — "Satisfies W2 ACE." (p. 135); listed under W2 in the Core (p. 47).
- Cognates appearing in the Core's own lists: BIO 161, BIO 185 and CHE 161 under "SL courses" (p. 39); MAT 217 and PSY 217 under "SM courses" (p. 39); PHY 161 and PHY 185 under "SL courses" (p. 40). CHE 185, CHE 221 and CHE 222 do **not** appear in the Core's SM or SL lists (pp. 39–40).
- Because the Core requires "3 units, different disciplines, at least 1 SL" (p. 28), and the BS cognates deliver SL units in Biology, Chemistry and (on the PHY branch) Physics plus an SM unit in Mathematics or Psychology, the BS cognate block very likely clears the whole SM/SL Knowledge area — but the catalogue states this only course-by-course, never as a block, and a planner must present it course-by-course.

**free_electives**: 35 − 17 = **18 units**, an **upper bound** for the same reason as the BA, though the bound is tighter here: this major's cognates clear more of the Core than any other program in the assigned set. Even so, LA (2 units), HS (2 units), PP, RP, WL (2 units) and HW (p. 28) have no stated overlap with any BS requirement, which is at least 9 units of the remaining 18 committed to the Core. A realistic free-elective figure for a BS student is single digits.

**blocking_conditions**:
- The full BA prerequisite chain applies unchanged: KIP 215 and KIP 230 need "Bio 165, 185 or KIP 161" (p. 135); KIP 326 needs KIP 215 (p. 135); KIP 327 needs KIP 230 (p. 135).
- KIP 462 — "Prerequisites: KIP 327; MAT 217 or PSY 217." (p. 136). This chains KIP 161 → KIP 230 → KIP 327 → KIP 462, a **four-term minimum chain**, and it makes the statistics cognate a prerequisite rather than a free choice of timing. A planner must schedule MAT 217 or PSY 217 no later than the term before KIP 462.
- KIP 471 — "Prerequisite: KIP 462 and senior major status." (p. 136). Reachable only after the four-term chain, i.e. not before the senior year.
- KIP 330 — "Prerequisite: Junior or Senior standing." (p. 135); KIP 355/356 permission of instructor, KIP 357 "Consent of the Department" (p. 136) — all `external` on line 2.
- KIP 323 is "Online." (p. 135).
- "Due to the elevated number of major requirements, students pursuing a BS major will not be allowed to complete two majors." (p. 8) — a hard structural block a planner must enforce before letting a BS student add a second major.
- Dual BA/BS degrees — "Students wishing to pursue dual degrees … must be admitted to both programs and complete all requirements for both degree programs… The maximum number of total units earned cannot exceed the federal financial aid restriction of 150% or 52.5 units… Declaration of dual degrees must have approval from the Provost and Vice President for Academic Affairs" (p. 8). `external`.
- All other degree-level rules as listed for the BA (pp. 7–8, 12).
- The catalogue states no alternate-year offering for any KIP course; CHE 221/222 and PHY 161/185 offering patterns are not in the text read here.
- Cognate conditions from the other departments' own entries [G23]:
  - BIO 161 "This class is open only to first-year students." (p. 66), and BIO 185 "Prerequisite: BIO 161." (p. 66) — both are required BS cognates, so BIO 161 must be taken in the first year and before BIO 185. [G23]
  - CHE 185 "Prerequisite: 161."; CHE 221 "Prerequisite: Che 185."; CHE 222 "Prerequisite: Che 221." (pp. 73-74) — the CHE route is a four-term chain 161 → 185 → 221 → 222. [G23]
  - PHY 161 "Prerequisite: MAT 101, MAT 113, MAT 121 (or above), placement at the Ready for Precalculus level or above, or concurrent enrollment in MAT 101." and "Not open to students with prior credit in Phy 162" (p. 151). PHY 185 "Prerequisite: 161 or 162" and "Not open to students with prior credit in Phy 186" (p. 151) — a student who took PHY 162 or PHY 186 cannot take the PHY 161 + 185 pair. [G23]
  - MAT 217 and PSY 217 print no prerequisite (pp. 139, 157). [G23]

### notes_for_reviewer
1. **The BS and BA differ in exactly three places** and a planner that models them as one program with a flag will get all three wrong: the capstone course (462 vs 463), the number of 300-level units (3 vs 2), and the cognate block (7 fixed-plus-choices vs choose-three). Note especially that the BS requires **all four** of BIO 161, BIO 185, CHE 161, CHE 185, where the BA requires any three of a five-item list.
2. **KIP 462's prerequisite makes a cognate into a gatekeeper.** "Prerequisites: KIP 327; MAT 217 or PSY 217" (p. 136) means the statistics cognate must be scheduled early. A planner that treats cognates as "take them any time" will produce a plan that cannot run.
3. **The culminating experience is unnamed for the BS as well** (p. 134). See Ambiguity G. The BS case is sharper than the BA's: KIP 462 carries no senior-standing condition, yet p. 8 requires the culminating experience "during their senior year".
4. **"10 major courses" versus "9 units in the major" in consecutive sentences** (p. 134) is an internal inconsistency of accounting within one department's own block. The totals still sum, but only if "courses" is read as "units".
5. **The BS forecloses a second major** (p. 8) — a rule that lives in the college rules, not in the KIP section, and that a section-by-section planner will miss.
6. **The cognates' own catalogue entries set real limits** (listed under blocking_conditions): BIO 161 is first-year only and precedes BIO 185; PHY 161 needs math readiness (MAT 101/113/121 or placement, or MAT 101 concurrently); PHY 161 and 185 are barred after PHY 162 and 186 respectively; the CHE route is a four-term chain. [G23]

---

## Program 3

### name
Kinesiology and Integrative Physiology

### type
minor

### pages
134 (requirement text); 11–12 (minor rules); 135–136 (prerequisites)

### verbatim
1. "Minor: KIP 161; 215; 230; 327; and one unit at or above the 200-level." (p. 134)
2. "A student may not elect a minor in the discipline in which he or she is majoring." (p. 12)
3. "At least 50 percent of courses in a minor area of study must be taken at Hanover College." (p. 11)

### requirements
1. `all of: KIP 161, KIP 215, KIP 230, KIP 327` — unit_value 4 — status **exact**
2. `1 unit at or above the 200-level` — unit_value 1 — status **ambiguous** (the catalogue states no prefix — see Ambiguity H)

### alternatives
**Line 1** — none.

**Line 2 — fully expanded under the KIP-only reading (see Ambiguity H).** KIP courses numbered 200 and above, excluding those consumed by line 1: KIP 215 and KIP 230 are consumed; the remainder are KIP 225, 260, 307 (0.50 unit), 322, 323, 324, 326, 328, 330, 331, 345, 355, 356, 357, 360, 370, 462, 463, 471 (pp. 135–136).
- Type `open`: KIP 260 and KIP 360 Special Topics and KIP 307/370 Directed Study are open-content (p. 54: "any department may offer Special Topics courses (260 and 360) … and Directed Study courses").
**Under the KIP-or-HMS reading**, add HMS 231, 260, 307 (0.50 unit), 324, 325, 357, 360, 370, 457, 461, 471 (p. 125).
**Under the any-prefix reading**, the category is unbounded and cannot be enumerated — record as type `open`.

### ambiguities

**Ambiguity H — line 2, "one unit at or above the 200-level" with no prefix stated.**
- Reading 1: one KIP unit at 200 or above.
- Reading 2: one KIP **or HMS** unit at 200 or above, matching the two majors' "in either KIP or HMS" phrasing (p. 134).
- Reading 3: any course in the college at 200 or above.
- **I judge Reading 1 correct.** Two things decide it. First, every other item in the same sentence is a KIP course and the sentence opens "Minor: KIP 161; 215; 230; 327" (p. 134) — the prefix set in force is KIP. Second, and more telling, both majors on the same page say "in either KIP or HMS" **explicitly** when they mean the pair (p. 134, twice); the minor's omission of that phrase, in a sentence written by the same department on the same page, is the strongest available evidence that the pair is not intended here. Reading 3 would make the minor satisfiable with a course having no connection to the discipline, which conflicts with p. 12's requirement of "a minimum cumulative grade-point average of 2.00 in the minor, including all courses in the department of the minor".
- **Registrar question, the catalogue reads two ways (checked Dec 21, 2026):** Reading 1: the fifth minor unit must be KIP (the bare numbers in the line carry the KIP prefix). Reading 2: any unit at 200 or above (or KIP/HMS) qualifies, since no prefix is stated. Department must say which. Evidence: "Minor: KIP 161; 215; 230; 327; and one unit at or above the 200-level." (p.134); compare majors: "at or above the 300-level in either KIP or HMS" (p.134) [Q108]
- **Also open:** whether a 0.50-unit course (KIP 307, p. 135) can satisfy a requirement stated as "one **unit**". Here the catalogue's wording favours a clean answer — it says unit, so KIP 307 alone would be half a requirement. A planner should enforce the unit, not the course.

### expected_planner_output

**Exact set of course units required, counted:**
- 4 units: KIP 161, KIP 215, KIP 230, KIP 327
- 1 unit: one KIP course at or above the 200 level, not already counted
= **5 units**

**catalogue_total**: none. The catalogue states no total for this minor — unlike the HMS minor ("Total of 6 minor courses.", p. 125), the Journalism minor ("Total of five courses.", p. 134) and the International Studies minor ("Total of 5, 6, or 7 minor courses.", p. 133), all of which are on pages 133–134. The KIP minor sentence simply ends: "and one unit at or above the 200-level." (p. 134)

**derived_total**: **5 units** (4 + 1).

**total_matches**: **Cannot be checked.** There is no catalogue total to check against. This is a gap, not an agreement: a planner showing "5 of 5 complete" for this minor is asserting a total the catalogue never states. Flag it as derived.

**cognates**: none. Every course is KIP-prefixed under the adjudicated reading of line 2; under Reading 2 or 3 of Ambiguity H a non-KIP course could enter, which is a further reason the prefix question matters.

**core_overlap** (catalogue-stated only):
- KIP 161 — "Satisfies the SL CCR and partially satisfies the SM CCR" (p. 134); listed under SL in the Core (p. 39).
- KIP 327 — "Satisfies W2 ACE." (p. 135); listed under W2 in the Core (p. 47).
- Nothing stated for KIP 215 or KIP 230.

**free_electives**: 35 − 5 = **30 units**, an **upper bound**, and a figure a planner should present only alongside the student's major, since "Each student must complete at least one major" (p. 8) and a minor is optional (p. 11). Two of the five courses carry stated Core designations (KIP 161 → SL, KIP 327 → W2), so this minor clears at most 2 units of Core.

**blocking_conditions**:
- KIP 215 — "Not recommended for first-year students. Prerequisite: Bio 165, 185 or KIP 161." (p. 135)
- KIP 230 — "Prerequisite: BIO 165, 185 or KIP 161." (p. 135)
- KIP 327 — "Prerequisite: KIP 230." (p. 135). The minor therefore has a built-in three-term chain: KIP 161 → KIP 230 → KIP 327. A student declaring this minor late cannot finish it in two terms.
- Line-2 options with their own gates: KIP 322 needs KIP 215; KIP 323, 324, 328 need KIP 230; KIP 326 needs KIP 215 (p. 135); KIP 345 needs KIP 230 (p. 136); KIP 330 needs "Junior or Senior standing" (p. 135); KIP 355/356 need instructor permission and KIP 357 "Consent of the Department" (p. 136); KIP 462 needs "KIP 327; MAT 217 or PSY 217" and KIP 471 needs "KIP 462 and senior major status" (p. 136) — the last two pull in cognates or standing the minor does not otherwise require.
- Minor rules — "A minor must be formally declared prior to the student's graduation"; "A minimum cumulative grade-point average of 2.00 in the minor, including all courses in the department of the minor and any required cognate courses"; "A student may not elect a minor in the discipline in which he or she is majoring" (p. 12); "At least 50 percent of courses in a minor area of study must be taken at Hanover College" (p. 11).
- Overlap — "At least 3 courses for a minor must be unique" (p. 12). Four of this minor's five courses (KIP 161, 215, 230, 327) are also HMS-major courses under the 215+230 branch (p. 125), so an HMS major declaring this minor would have at most 1 unique course and fails the rule outright.
- No alternate-year offering is stated for any KIP course.

### notes_for_reviewer
1. **The prefix of the fifth requirement is missing** (p. 134). This is the section's second-most consequential finding after the HMS 162/186 problem: the satisfying set for line 2 is undetermined, and the two majors' contrasting "in either KIP or HMS" wording on the same page is the only evidence available.
2. **No total is stated** (p. 134), the only program in the assigned set without one that is not an obvious omission — three neighbouring programs on pp. 133–134 all state totals. A planner must label its "5" as derived.
3. **The minor cannot be combined with the HMS major** under p. 12's 3-unique-courses rule; see blocking_conditions. It also cannot be held by a KIP major (p. 12).
4. **"One unit" is stated in units**, so a 0.50-unit KIP 307 does not satisfy it alone (p. 135).
5. **The three-term prerequisite chain 161 → 230 → 327 is invisible in the requirement sentence** and will defeat any planner that treats a 5-course minor as late-declarable.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| BIO 161 | This class is open only to first-year students. | 1 unit (default, p.54) | 66 |
| BIO 165 | Not open to students with prior credit in Bio 161 or equivalent. | 1 unit (default, p.54) | 66 |
| BIO 185 | Prerequisite: BIO 161. | 1 unit (default, p.54) | 66 |
| CHE 161 | none printed | 1 unit (default, p.54) | 73 |
| CHE 185 | Prerequisite: 161. | 1 unit (default, p.54) | 73 |
| CHE 221 | Prerequisite: Che 185. | 1 unit (default, p.54) | 74 |
| CHE 222 | Prerequisite: Che 221. | 1 unit (default, p.54) | 74 |
| HMS 162 | no course entry in the 2026-27 catalogue | | |
| HMS 231 | none printed | 1 unit (default, p.54) | 125 |
| HMS 307 | none printed | 0.50 unit (stated) | 125 |
| HMS 360 | none printed | 1 unit (default, p.54) | 125 |
| HMS 370 | none printed | 1 unit (Directed Study 370, p.54) | 125 |
| HMS 457 | none printed | 1 unit (default, p.54) | 125 |
| KIP 161 | none printed | 1 unit (default, p.54) | 134 |
| KIP 215 | Not recommended for first-year students. Prerequisite: Bio 165, 185 or KIP 161. | 1 unit (default, p.54) | 134 |
| KIP 225 | none printed | 1 unit (default, p.54) | 135 |
| KIP 230 | Prerequisite: BIO 165, 185 or KIP 161. | 1 unit (default, p.54) | 135 |
| KIP 260 | none printed | 1 unit (default, p.54) | 135 |
| KIP 307 | none printed | 0.50 unit (stated) | 135 |
| KIP 322 | Prerequisite: KIP 215. | 1 unit (default, p.54) | 135 |
| KIP 323 | Prerequisite: KIP 230. | 1 unit (default, p.54) | 135 |
| KIP 326 | Prerequisite: KIP 215. | 1 unit (default, p.54) | 135 |
| KIP 327 | Prerequisite: KIP 230. | 1 unit (default, p.54) | 135 |
| KIP 330 | Prerequisite: Junior or Senior standing. | 1 unit (default, p.54) | 135 |
| KIP 345 | Prerequisite: KIP 230. | 1 unit (default, p.54) | 136 |
| KIP 355 | Prerequisite: Permission of instructor. | 1 unit (default, p.54) | 136 |
| KIP 356 | Prerequisite: Permission from instructor. | 1 unit (default, p.54) | 136 |
| KIP 357 | Prerequisite: Consent of the Department. | 1 unit (default, p.54) | 136 |
| KIP 360 | none printed | 1 unit (default, p.54) | 136 |
| KIP 370 | none printed | 1 unit (Directed Study 370, p.54) | 136 |
| KIP 462 | Prerequisites: KIP 327; | 1 unit (default, p.54) | 136 |
| KIP 463 | none printed | 1 unit (default, p.54) | 136 |
| KIP 471 | Prerequisite: KIP 462 and senior major status. | 1 unit (default, p.54) | 136 |
| MAT 101 | Not open to students with prior credit in MAT113 or MAT121 or above. | 0.50 unit (stated) | 139 |
| MAT 113 | Prerequisite: MAT 101, placement at the Ready for Precalculus level, or concurrent enrollment in MAT 101. | 1 unit (default, p.54) | 139 |
| MAT 121 | Prerequisite: MAT 113, or placement at the Ready for Calculus level. | 1 unit (default, p.54) | 139 |
| MAT 217 | none printed | 1 unit (default, p.54) | 139 |
| PHY 161 | Prerequisite: MAT 101, MAT 113, MAT 121 (or above), placement at the Ready for Precalculus level or above, or concurrent enrollment in MAT 101. Not open to students with prior credit in Phy 162 or equivalent. | 1 unit (default, p.54) | 151 |
| PHY 162 | Prerequisite: MAT121 (or above) or concurrent enrollment in MAT 121. Not open to students with prior credit in Phy 161 or equivalent. | 1 unit (default, p.54) | 151 |
| PHY 185 | Prerequisite: 161 or 162. Not open to students with prior credit in Phy 186 or equivalent. | 1 unit (default, p.54) | 151 |
| PHY 186 | Prerequisites: 161 or 162; Not open to students with prior credit in PHY 185 or equivalent. | 1 unit (default, p.54) | 152 |
| PSY 217 | none printed | 1 unit (default, p.54) | 157 |
