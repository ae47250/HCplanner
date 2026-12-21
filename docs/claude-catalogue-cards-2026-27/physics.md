# Derived requirements — Physics (catalogue pages 151-153)

Source: `/home/claude/review/sections/physics.txt`. Page numbers are taken from the nearest preceding
`[[CATALOG PAGE n]]` marker in that file.

**Programs found in this section: 2** (Physics major-BA, Physics minor).

Text that also appears in this section file but belongs to a neighbouring section:
- PHI 457 and PHI 471 course lines (page 151) — tail of the Philosophy listing; claimed in `philosophy.md`.
- The Political Science heading, major and minor requirement text and PLS 118-162 descriptions (page 153) —
  claimed in `political-science.md`, not here.

---

## Program 1

### name
Physics

### type
major-BA

(No Bachelor of Science option is mentioned anywhere in the Physics entry. College rule, page 10: *"If a major
listed in the Catalog does not mention a Bachelor of Science option, the default is that the major leads to a
Bachelor of Arts degree."* This is worth a reviewer's attention — see note 1.)

### pages
151 (requirement text), 151-153 (course descriptions)

### verbatim
- p.151: *"Major: Physics courses: — 162; 186; 225; 245; 320; 331; 332; 340; 432; two terms of 301; either 408-409 or 471 (culminating experience)."*
- p.151: *"Cognate courses: MAT 121; MAT 122; PHY 499 (written and oral)"*
- p.151: *"Total of 10.5 major units plus 2 cognates = 12.5 units"*
- p.151: *"Highly recommended: CS 220."*
- p.151: *"By-pass credit opportunities: Students who are placed directly into 185 (algebra-based General Physics II), and who receive a grade B or above therein, will receive credit for 161, General Physics I, upon request. Students who are placed directly into 186 (calculus-based Introductory Electromagnetism), and who receive a grade B or above therein, will receive credit for 162, Introductory Mechanics, upon request."*
- p.152 (PHY 301): *"Open to junior and senior majors and minors in physics. May be repeated for credit. 0.25 unit."*
- p.153 (PHY 408): *"A two-semester equivalent of 471. 0.50 unit."*
- p.153 (PHY 409): *"A two-semester equivalent of 471. 0.50 unit."*

### requirements
1. `all of: PHY 162, PHY 186, PHY 225, PHY 245, PHY 320, PHY 331, PHY 332, PHY 340, PHY 432` —
   unit_value 9.0 (1.0 each) — status **exact**
2. `2 of: PHY 301` (two terms of the same repeatable seminar) — unit_value 0.5 (0.25 × 2, p.152) —
   status **exact**
3. `sequence (choose 1): PHY 408+PHY 409 | PHY 471` (culminating experience) — unit_value 1.0 either way
   (408 and 409 are 0.50 each, p.153; 471's unit is not stated but p.153 calls 408 and 409 *"A two-semester
   equivalent of 471"*, which fixes 471 at 1.00) — status **exact**
4. `all of: MAT 121, MAT 122` (cognates) — unit_value 2.0 — status **exact**
5. `all of: PHY 499` (cognate, written and oral) — unit_value 0.0 — status **unnamed / external**
   (no PHY 499 appears anywhere in the course listing; the catalogue names it but describes nothing)

Nothing in the major is elective. There is no "choose N others" slot of any kind.

### alternatives

**Line 3 — culminating experience (2 alternatives, fully enumerated):**
1. `PHY 408 + PHY 409` — Senior Thesis taken over two terms, 0.50 unit each (p.153). Ordered: the catalogue
   writes *"408-409"*, implying 408 then 409.
2. `PHY 471` — Senior Thesis, single course (p.153), no stated prerequisite.

**Line 1 — PHY 162 may also be obtained by by-pass credit (1 alternative route, type `external`):**
- Place directly into PHY 186, earn B or above, and request credit for PHY 162 (p.151). The catalogue makes this
  *"upon request"* and conditional on placement, neither of which it resolves.
- Note the parallel 185→161 by-pass is irrelevant to the major, because PHY 161 is not a major requirement.

**Line 5 — PHY 499**: the only alternative the catalogue offers is the parenthetical *"(written and oral)"*.
There is no course description, no unit value, no prerequisite and no term. Type: `unnamed`.

**No other alternatives exist.** Lines 1, 2 and 4 are closed and fully determined. PHY 161, 185, 226, 260, 307,
341, 357, 360, 370 and 457 appear in the catalogue listing but satisfy no major requirement.

### ambiguities

Only one line carries a defensible second reading.

**Ambiguity 1 — what PHY 499 is and whether it consumes units (line 5).**
- Reading A: PHY 499 is a zero-unit comprehensive examination or thesis defence, registered but not credited.
- Reading B: PHY 499 is a credit-bearing course of 1.00 unit, and the stated total is wrong.
- Reading C: PHY 499 is not a course at all but a notation for the written and oral components of the senior
  experience, satisfied by PHY 408-409 or PHY 471.
- **Judged correct: Reading A.** The arithmetic decides it. The catalogue says *"Total of 10.5 major units plus
  2 cognates = 12.5 units"* (p.151), and three cognates are listed. 10.5 + 2.0 = 12.5 only if PHY 499 contributes
  zero. Reading B would give 13.5, contradicting the printed total; Reading C would leave the catalogue listing a
  cognate that is not a course.
- A registrar would have to confirm that PHY 499 exists as a registrable zero-unit requirement, when it is taken,
  and what "written and oral" means in practice. A planner cannot schedule it from the catalogue.

**Not an ambiguity, recorded to prevent one:** *"two terms of 301"* (p.151) is unambiguous — PHY 301 says
*"May be repeated for credit. 0.25 unit"* (p.152), so two registrations give 0.50 unit, which is exactly the
0.5 the stated 10.5 total needs.

### expected_planner_output

**Exact set of course units required (12 registrations, 12.5 units):**
| # | Requirement | Units |
|---|---|---|
| 1 | PHY 162 Introductory Mechanics | 1.0 |
| 2 | PHY 186 Introductory Electromagnetism | 1.0 |
| 3 | PHY 225 Modern Physics | 1.0 |
| 4 | PHY 245 Mathematical Methods | 1.0 |
| 5 | PHY 320 Fluids and Thermal Physics | 1.0 |
| 6 | PHY 331 Classical Mechanics | 1.0 |
| 7 | PHY 332 Electromagnetic Theory | 1.0 |
| 8 | PHY 340 Optics | 1.0 |
| 9 | PHY 432 Quantum Mechanics | 1.0 |
| 10 | PHY 301 Physics Seminar (term 1) | 0.25 |
| 11 | PHY 301 Physics Seminar (term 2) | 0.25 |
| 12 | PHY 408 + PHY 409 **or** PHY 471 (culminating) | 1.0 |
| | **Physics subtotal** | **10.5** |
| C1 | MAT 121 (cognate) | 1.0 |
| C2 | MAT 122 (cognate) | 1.0 |
| C3 | PHY 499, written and oral (cognate) | 0.0 |
| | **Total** | **12.5** |

- **catalogue_total**: *"Total of 10.5 major units plus 2 cognates = 12.5 units"* (p.151)
- **derived_total**: 10.5 physics units + 2.0 cognate units + 0.0 for PHY 499 = **12.5 units**
- **total_matches**: **Yes**, and this is the only program in my six sections where the catalogue's own
  arithmetic is both stated in units and internally consistent. The arithmetic only closes if PHY 499 is zero
  units — see ambiguity 1 — and if the culminating experience is counted as 1.0 (408 + 409 = 0.5 + 0.5).
- **cognates** (required from outside the PHY prefix, listed separately because the catalogue counts them
  separately):
  - MAT 121 — 1.0 unit
  - MAT 122 — 1.0 unit
  - PHY 499 is *labelled* a cognate on p.151 but carries the PHY prefix. It is not an outside-prefix course.
    A planner that groups "cognates" by prefix will mis-sort it.
  - CS 220 is *"Highly recommended"* (p.151) and is **not** a requirement.
- **core_overlap** (only where the catalogue states it):
  - PHY 162 — *"Partially satisfies the SM Knowledge in the Hanover Core. Satisfies the SL Knowledge in the
    Hanover Core. Satisfies the QL Skills in the Hanover Core. Partially satisifes the SM CCR. Satisfies the SL
    CCR. Satisfies the QL ACE."* (p.151) [sic, "satisifes"]
  - PHY 186 — identical designations: partial SM, SL, QL Skills, partial SM CCR, SL CCR, QL ACE (p.152)
  - PHY 225, 245, 301, 320, 331, 332, 340, 408, 409, 432, 471 — **no Core designation stated**
  - MAT 121, MAT 122 — the Mathematics pages are outside this section; no designation is stated here
  - So the major guarantees: SL Knowledge, QL Skills/QL ACE, and partial SM. It does **not** guarantee the third
    SM unit in a different discipline, and does not deliver W1, W2, S, CP, HW, LA, HS, RP or WL.
- **free_electives**: 35 − 12.5 = **22.5 units**, an **upper bound**. The Hanover Core still needs LA 2, HS 2,
  PP 1, RP 1, WL 2, the third SM unit in a different discipline, W1, W2, S, CP, HW and the 0.5-unit First-Year
  Seminar out of those 22.5 unless something double-counts. This is the tightest plan of the six sections.
- **blocking_conditions** (each with its page):
  - PHY 162 prereq: *"MAT121 (or above) or concurrent enrollment in MAT 121"*; *"Not open to students with prior
    credit in Phy 161 or equivalent."* (p.151)
  - PHY 186 prereq: *"161 or 162; Mat 122 (or above) or concurrent enrollment in Mat 122"*; *"Not open to
    students with prior credit in PHY 185 or equivalent."* (p.152)
  - PHY 225 prereq 186 (p.152); PHY 320 prereq 186 (p.152); PHY 332 prereq 186 (p.152); PHY 340 prereq 186
    (p.152)
  - PHY 245 prereq MAT 122 (p.152)
  - PHY 331 prereq *"162 and MAT 122"* (p.152)
  - PHY 432 prereq 225 (p.153) — so MAT 121 → MAT 122 → 186 → 225 → 432 is a four-deep chain; 432 cannot be
    reached before the fifth term of physics.
  - PHY 301: *"Open to junior and senior majors and minors in physics."* (p.152) — year-standing rule; both
    required terms must fall in the junior or senior year.
  - PHY 341 *"Offered alternate years"* (p.153) — not required, but the only W2 course in the department.
  - Fees charged: PHY 161, 162, 185, 186 (pp.151-152), PHY 341 (p.153).
  - College rules: 2.00 minimum GPA in the major *"including all courses in the department of the major, and any
    required cognate courses"* (p.8) — this pulls MAT 121 and MAT 122 into the major GPA; no more than two
    D-range grades counted toward the major (p.8); 50 percent of major courses at Hanover (p.8); major declared
    by the Friday before Winter Term Break of sophomore year (p.8).
  - College rule, p.8: *"Due to the elevated number of major requirements, students pursuing a BS major will not
    be allowed to complete two majors."* Physics is a BA by default, so this restriction does **not** apply to it
    — see note 1.

### notes_for_reviewer
1. **Physics is a BA, not a BS, and that is probably the single most consequential fact in this section.** The
   Physics entry never mentions a Bachelor of Science (p.151), so the p.10 default makes it a BA. Two
   consequences a planner must get right: a Physics student *may* complete two majors (the two-major ban on p.8
   applies only to BS majors), and a Physics student does not inherit the BS language about *"more focus on the
   discipline and the natural sciences"* (p.8). Compare Psychology, which names both degrees explicitly. If the
   department in fact awards a BS, the catalogue does not say so, and a planner built from the catalogue will be
   wrong about dual majors.
2. **PHY 499 cannot be scheduled.** It is a named requirement with no description, no unit, no term and no
   prerequisite (p.151). Any planner must surface it as an unresolved item rather than silently drop it; dropping
   it still produces the correct 12.5 total, which is exactly why it is easy to lose.
3. **PHY 499 is filed under "Cognate courses" but is a PHY course.** A planner that defines cognates as
   "required courses outside the program's own prefix" will either mis-file it or discard it.
4. **The major has zero elective slots.** Every one of the twelve registrations is named. A planner offering
   "physics electives" is inventing them. Conversely, nine of the department's courses (PHY 161, 185, 226, 260,
   307, 341, 357, 360, 370, 457) count toward **nothing** in the major.
5. **The by-pass credit is a trap for unit totals.** A student who places into 186 and earns a B gets credit for
   162 *"upon request"* (p.151). Whether that credit also counts as one of the 10.5 major units, and whether the
   student then has 12.5 units or 11.5 units of actual coursework, is not stated. The college-level by-pass rule
   (p.12) adds: *"Students may be awarded credit for one, but no more than one, of the bypassed prerequisite
   course(s)."*
6. **PHY 226 is the department's only HS course and counts toward neither program.** p.152: *"Partially satisfies
   the HS Knowledge in the Hanover Core. Partially satisfies the HS CCR."* It is not in the major list, and the
   minor explicitly excludes it (*"Any five other than Phy 226"*, p.151). The Hanover Core list on p.36 names it
   as *"PHY 226 From Ancient Thought to Modern Science"* while the department prints it as *"PHY 226 Ancient
   Thought to Modern Science"* (p.152) — a title mismatch between two catalogue pages that a string-matching
   planner will treat as two different courses.
7. **PHY 341 Advanced Physics Laboratory is the department's only W2 course and is not required** (p.153). A
   physics major must find W2 somewhere else, and 341 is *"Offered alternate years"*, so even electing it is
   constrained.
8. **PHY 471's unit value is never printed.** It is inferred at 1.00 only from PHY 408/409 being *"A two-semester
   equivalent of 471"* (p.153). If 471 were 0.50, the major would be 10.0 units and the printed total wrong.
9. **Typographical defects that break string matching**: p.152 *"astrophysics, and osmology"* (cosmology);
   p.152 *"interference, nd diffraction"*; pp.151-152 *"Partially satisifes the SM CCR"* (three times);
   p.153 *"requir- ing"*, *"methodolo- gies"*-style hyphen breaks in PHY 341 and PHY 340 (*"wave mo- tion"*).

---

## Program 2

### name
Physics

### type
minor

### pages
151 (requirement text), 151-153 (course descriptions)

### verbatim
- p.151: *"Minor: Physics courses – Any five other than Phy 226; Mat 121; Mat 122. Total of 7 minor courses"*

### requirements
1. `5 units from PHY` with filter: PHY 226 excluded — unit_value 5.0 (assumed 1.0 each) — status **ambiguous**
   (fractional-unit courses in the pool)
2. `all of: MAT 121, MAT 122` (cognates) — unit_value 2.0 — status **exact**

### alternatives

**Line 1 — "Any five other than Phy 226".** Fully enumerated from the PHY listing, pages 151-153:
1. PHY 161 General Physics I (p.151) — fee charged
2. PHY 162 Introductory Mechanics (p.151) — fee charged
3. PHY 185 General Physics II (pp.151-152) — fee charged
4. PHY 186 Introductory Electromagnetism (p.152) — fee charged
5. PHY 225 Modern Physics (p.152)
6. PHY 245 Mathematical Methods (p.152)
7. PHY 260 Special Topics (p.152)
8. PHY 301 Physics Seminar (p.152) — **0.25 unit**, repeatable, juniors and seniors only
9. PHY 307 Directed Study (p.152) — **0.50 unit**
10. PHY 320 Fluids and Thermal Physics (p.152)
11. PHY 331 Classical Mechanics (p.152)
12. PHY 332 Electromagnetic Theory (p.152)
13. PHY 340 Optics (p.152)
14. PHY 341 Advanced Physics Laboratory (p.153) — alternate years, fee charged
15. PHY 357 Internship (p.153)
16. PHY 360 Special Topics (p.153)
17. PHY 370 Directed Study (p.153)
18. PHY 408 Senior Thesis (p.153) — **0.50 unit**
19. PHY 409 Senior Thesis (p.153) — **0.50 unit**
20. PHY 432 Quantum Mechanics (p.153)
21. PHY 457 Internship (p.153)
22. PHY 471 Senior Thesis (p.153)

Excluded: PHY 226 only. PHY 499 is not offered as a minor option (and has no description at all).

**Line 2** is closed: MAT 121 and MAT 122, no alternatives, no "or above" language (contrast PHY 162's prereq,
which does say *"MAT121 (or above)"*, p.151).

Mirroring the major, PHY 161 and PHY 162 can each be obtained by by-pass credit (185→161, 186→162, B or above,
upon request, p.151) — type `external`.

No `open` / petition language appears.

### ambiguities

**Ambiguity 1 — does the semicolon list three exclusions or two additions?**
- Reading A: *"Any five other than Phy 226; Mat 121; Mat 122"* means "any five PHY courses, excluding PHY 226,
  MAT 121 and MAT 122" — i.e. the minor is five courses and MAT is barred.
- Reading B: it means "any five PHY courses other than PHY 226, **plus** MAT 121 and MAT 122" — i.e. the minor is
  seven courses.
- **Judged correct: Reading B, decisively.** The deciding words are *"Total of 7 minor courses"* (p.151).
  5 + 2 = 7; Reading A gives 5. Reading A is also incoherent, since MAT 121 and MAT 122 are not physics courses
  and would not need excluding. The same semicolon-as-conjunction style appears in the major line
  (*"Cognate courses: MAT 121; MAT 122; PHY 499"*, p.151).
- A registrar would only need to confirm that MAT 121/122 taken years earlier, or by AP/transfer credit, count
  toward the seven.

**Ambiguity 2 — five courses or five units.**
- Reading A: five registrations. PHY 301 (0.25) or PHY 307/408/409 (0.50) each count as one, so a minor could be
  7 courses totalling as little as 2.0 + 1.25 = **3.25 units** (five × PHY 301 is barred only by 301 being one
  course repeated — see below), or realistically 6.0-6.5 units.
- Reading B: five units of physics, so fractional courses must be combined.
- **Judged correct: Reading A**, on the words *"Total of 7 minor courses"* — courses, not units. But note the
  Physics department is the one department in my six sections that elsewhere counts in **units**
  (*"Total of 10.5 major units"*, p.151). Using "courses" for the minor and "units" for the major on the same
  page is itself the ambiguity.
- A registrar would have to confirm the floor: can PHY 301 (0.25 unit), repeated, supply more than one of the
  five? *"May be repeated for credit"* (p.152) says yes in principle, which would let a student minor in physics
  with 1.25 units of physics plus 2 units of mathematics. That cannot be the intent, and the catalogue does not
  forbid it.

**Ambiguity 3 — may a non-major take PHY 301 at all?** p.152 says *"Open to junior and senior majors and minors
in physics"*, so declared minors qualify; a student who has not yet declared does not. Recorded as a scheduling
gate rather than a true ambiguity.

### expected_planner_output

**Exact set of course units required (7 registrations):**
| # | Requirement | Units |
|---|---|---|
| 1-5 | 5 PHY courses, PHY 226 excluded | 5.0 (nominal) |
| 6 | MAT 121 | 1.0 |
| 7 | MAT 122 | 1.0 |
| | **Total** | **7.0** |

- **catalogue_total**: *"Total of 7 minor courses"* (p.151)
- **derived_total**: 7.0 units if all five physics choices are 1.00-unit courses; as little as **3.25 units** if
  the five include PHY 301 twice and PHY 307/408/409 (see ambiguity 2)
- **total_matches**: the **course count** matches exactly (5 + 2 = 7). The **unit** total matches only under the
  nominal reading. Arithmetic of the worst case: PHY 301 (0.25) + PHY 301 (0.25) + PHY 307 (0.50) + PHY 408
  (0.50) + PHY 409 (0.50) = 2.00 physics units, + MAT 121 + MAT 122 = **4.00 units** across 7 registrations,
  against a nominal 7.00. Named discrepancy: **the minor's five physics "courses" are not five physics units,
  and the catalogue states no floor.**
- **cognates**: MAT 121 (1.0) and MAT 122 (1.0). The catalogue does not use the word "cognate" for the minor, but
  these are the two required courses outside the PHY prefix, and p.12 pulls *"any required cognate courses"* into
  the minor GPA.
- **core_overlap** (only where stated): whichever of PHY 161, 162, 185, 186 the student elects carries
  *"Partially satisfies the SM Knowledge... Satisfies the SL Knowledge... Satisfies the QL Skills... Partially
  satisifes the SM CCR. Satisfies the SL CCR. Satisfies the QL ACE."* (pp.151-152). PHY 341, if elected,
  *"Satisfies the W2 Skills in the Hanover Core. Satisfies the W2 ACE."* (p.153). Every other PHY course in the
  pool, and MAT 121/122 as printed here, carry no stated designation. Because no physics course is *required* by
  name, the minor guarantees **no** Core slot.
- **free_electives**: 35 − 7 = **28 units**, an **upper bound**.
- **blocking_conditions**:
  - All prerequisites listed under the major apply to whichever courses are elected: 186 needs 161-or-162 and
    MAT 122 (p.152); 225, 320, 332, 340 need 186 (p.152); 245 needs MAT 122 (p.152); 331 needs 162 and MAT 122
    (p.152); 432 needs 225 (p.153); 341 needs PHY 225 (p.153).
  - PHY 301: juniors and seniors only, and only declared majors/minors (p.152).
  - PHY 341: *"Offered alternate years"* (p.153).
  - Mutual exclusions: PHY 161 is *"Not open to students with prior credit in Phy 162 or equivalent"* (p.151);
    PHY 162 is *"Not open to students with prior credit in Phy 161 or equivalent"* (p.151); PHY 185 is *"Not open
    to students with prior credit in Phy 186 or equivalent"* (pp.151-152); PHY 186 is *"Not open to students with
    prior credit in PHY 185 or equivalent"* (p.152). So at most one of {161, 162} and one of {185, 186} can ever
    count — the pool of 22 is effectively 20 for any one student.
  - PHY 161 prereq includes a placement test: *"placement at the Ready for Precalculus level or above"* (p.151) —
    `external`.
  - College rules: no minor in the discipline of the major (p.12); 2.00 minimum GPA in the minor including
    cognates (p.12); 50 percent of minor courses at Hanover (p.11); 3 unique courses if combined with another
    program (p.12).

### notes_for_reviewer
1. **The minor's unit floor is undefined and the gap is large** — 7 registrations can be as little as 4.00 units
   (see expected_planner_output). This is the one finding in this section I would most want checked, because a
   planner that reports "7 units" to a student is reporting a number the catalogue does not guarantee.
2. **The four introductory courses are pairwise mutually exclusive** (pp.151-152). A planner that offers all of
   161, 162, 185 and 186 as independent minor options will let a student build an impossible plan.
3. **PHY 226 is excluded from the minor by name** (p.151) and is also absent from the major. It is the only PHY
   course carrying HS credit (p.152). A planner must not let it count toward either program while still letting it
   count toward the Core.
4. **The minor requires MAT 121 and MAT 122 with no "or above" escape**, even though PHY 162's own prerequisite
   accepts *"MAT121 (or above)"* (p.151). A student who placed past MAT 121 into a higher course appears to still
   owe MAT 121 for the minor. The catalogue does not resolve this; the AP/transfer rules on pp.12-14 might.
5. **PHY 301 is repeatable, which interacts badly with "any five"** (p.152). Nothing in the minor text caps how
   many of the five may be the same repeated 0.25-unit seminar.
6. **PHY 471, 408 and 409 are not excluded from the minor**, unlike the Sociology minor which excludes SOC 461
   and 471 by name (p.161). A minor could therefore consist partly of senior thesis credit, which has no stated
   purpose outside a major.
7. See major notes 6 and 9 — the PHY 226 title mismatch between p.36 and p.152, and the typographical defects,
   affect this program's course pool too.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| CS 220 | none printed | 1 unit (default, p.54) | 85 |
| MAT 121 | Prerequisite: MAT 113, or placement at the Ready for Calculus level. | 1 unit (default, p.54) | 139 |
| MAT 122 | Prerequisite: 121 or equivalent college course, or placement via departmental placement test. | 1 unit (default, p.54) | 139 |
| PHI 457 | none printed | 1 unit (default, p.54) | 151 |
| PHI 471 | Prerequisite: Consent of instructor. | 1 unit (default, p.54) | 151 |
| PHY 161 | Prerequisite: MAT 101, MAT 113, MAT 121 (or above), placement at the Ready for Precalculus level or above, or concurrent enrollment in MAT 101. Not open to students with prior credit in Phy 162 or equivalent. | 1 unit (default, p.54) | 151 |
| PHY 162 | Prerequisite: MAT121 (or above) or concurrent enrollment in MAT 121. Not open to students with prior credit in Phy 161 or equivalent. | 1 unit (default, p.54) | 151 |
| PHY 185 | Prerequisite: 161 or 162. Not open to students with prior credit in Phy 186 or equivalent. | 1 unit (default, p.54) | 151 |
| PHY 186 | Prerequisites: 161 or 162; Not open to students with prior credit in PHY 185 or equivalent. | 1 unit (default, p.54) | 152 |
| PHY 225 | Prerequisite: 186. | 1 unit (default, p.54) | 152 |
| PHY 226 | none printed | 1 unit (default, p.54) | 152 |
| PHY 245 | Prerequisite: MAT 122. | 1 unit (default, p.54) | 152 |
| PHY 260 | none printed | 1 unit (default, p.54) | 152 |
| PHY 301 | Open to junior and senior majors and minors in physics. May be repeated for credit. 0.25 unit. | 0.25 unit (stated) | 152 |
| PHY 307 | none printed | 0.50 unit (stated) | 152 |
| PHY 320 | Prerequisite: 186. | 1 unit (default, p.54) | 152 |
| PHY 331 | Prerequisites: 162 and MAT 122. | 1 unit (default, p.54) | 152 |
| PHY 332 | Prerequisite: 186. | 1 unit (default, p.54) | 152 |
| PHY 340 | Prerequisite:186. | 1 unit (default, p.54) | 152 |
| PHY 341 | Prerequisite: PHY 225. Offered alternate years. | 1 unit (default, p.54) | 153 |
| PHY 357 | none printed | 1 unit (default, p.54) | 153 |
| PHY 360 | none printed | 1 unit (default, p.54) | 153 |
| PHY 370 | none printed | 1 unit (Directed Study 370, p.54) | 153 |
| PHY 408 | none printed | 0.50 unit (stated) | 153 |
| PHY 409 | none printed | 0.50 unit (stated) | 153 |
| PHY 432 | Prerequisite: 225. | 1 unit (default, p.54) | 153 |
| PHY 457 | none printed | 1 unit (default, p.54) | 153 |
| PHY 471 | none printed | 1 unit (default, p.54) | 153 |
| PHY 499 | no course entry in the 2026-27 catalogue | | |
| PLS 118 | none printed | 1 unit (default, p.54) | 153 |
| SOC 461 | Prerequisites: SOC 164, 320, 330, and senior major status. | 1 unit (default, p.54) | 163 |
