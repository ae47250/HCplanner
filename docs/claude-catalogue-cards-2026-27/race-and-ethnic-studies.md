# Derived requirements — Race and Ethnic Studies (catalogue pages 160-161)

Source: `/home/claude/review/sections/race-and-ethnic-studies.txt`. Page numbers are taken from the nearest
preceding `[[CATALOG PAGE n]]` marker in that file.

**Programs found in this section: 1** (Race and Ethnic Studies minor).

**No major exists.** The college's list of majors (pages 9-10) does not include race and ethnic studies; the list
of minors (pages 11-12) does: *"race and ethnic studies"* (p.12). The section text itself says only
*"The Race and Ethnic Studies minor is an interdisciplinary minor..."* (p.160) and defines one set of
requirements. No track, concentration or certificate is defined.

Text that also appears in this section file but belongs to a neighbouring section:
- PSY 471 (page 160) — tail of the Psychology listing; claimed in `psychology.md`.
- The Sociology heading, major and minor requirement text and SOC 160-237 descriptions (pages 161-162) —
  claimed in `sociology.md`, not here.

---

## Program 1

### name
Race and Ethnic Studies

### type
minor

### pages
160-161

### verbatim
- p.160: *"Minor: This interdisciplinary minor requires 5 of the following courses. At least four of the five courses must be at the 200-level or above, with no more than two courses in any single discipline."*
- p.160: *"We encourage students to petition SAAC with other courses, including special topics courses substantially related to race and ethnic studies."*

### requirements
1. `5 of: ANTH 238, ANTH 242, ANTH 311, ANTH 316, ANTH 424, ECO 223, EDU 230, ENG 325, FRE 161, HIS 223,
   HIS 325, HIS 349, HIS 361, HIS 365, PLS 219, SOC 318, SOC 327, SOC 348, SPA 219, SPA 231, SPA 439, THR 217,
   THS 228` — unit_value 5.0 (assumed 1.0 each) — status **ambiguous**
2. `4 of: <the five chosen courses, at the 200 level or above>` — a filter on line 1, not an extra slot:
   at most one of the five may be below the 200 level — unit_value 0.0 (no additional units) — status **exact**
3. `<no more than 2 of the five from any single discipline>` — a filter on line 1 — unit_value 0.0 —
   status **ambiguous** (the catalogue does not define "discipline")
4. `<petition SAAC for additional courses>` — unit_value 0.0 — status **external / open**

Derived: 5 courses, consistent with *"requires 5 of the following courses"* (p.160).

### alternatives

**Line 1 — the closed list, fully enumerated (23 courses), grouped by prefix with the count per prefix, since
line 3 caps each at two:**

*Anthropology — 5 options (max 2 may count):*
1. ANTH 238 Middle East: Peoples and Cultures (p.160)
2. ANTH 242 Northern and Western Africa: Peoples and Cultures (p.160)
3. ANTH 311 The World of Islam (p.160)
4. ANTH 316 Comparative Spiritual Traditions (p.160)
5. ANTH 424 Theory in Anthropology (p.160)

*Economics — 1 option:*
6. ECO 223 Economics of Poverty and Discrimination (p.160)

*Education — 1 option:*
7. EDU 230 Instruction for Diverse Learners (p.160)

*English — 1 option:*
8. ENG 325 African American Literature (p.160)

*French — 1 option, and the only course on the list below the 200 level:*
9. FRE 161 Francophone Multiculturalism (p.160)

*History — 5 options (max 2 may count):*
10. HIS 223 American Immigration History (p.160) — printed as *"HIS 223. American Immigration History"*
11. HIS 325 The Holocaust (p.160)
12. HIS 349 Nazi Germany (p.160)
13. HIS 361 Genocide (p.160)
14. HIS 365 History of the Middle East (p.160)

*Political Science — 1 option:*
15. PLS 219 Middle Eastern Politics (p.160)

*Sociology — 3 options (max 2 may count):*
16. SOC 318 Race and Ethnic Relations (p.160)
17. SOC 327 Sociology of Children and Youth (p.160) — **no catalogue description exists; see note 1**
18. SOC 348 Race, Gender, Sexuality (p.160)

*Spanish — 3 options (max 2 may count):*
19. SPA 219 Intermediate Spanish II: "Hispanics" in the U.S. (p.160)
20. SPA 231 Spanish American Culture and Civilization (p.160)
21. SPA 439 Clash of Cultures (p.160)

*Theatre — 1 option:*
22. THR 217 Contemporary Playwrights of Color (p.160)

*Theological Studies — 1 option:*
23. THS 228 Race, Ethnicity, and Religion (p.161) — printed as *"THS 228. Race, Ethnicity, and Religion."*
    **This item falls after the `[[CATALOG PAGE 161]]` marker, so it cites page 161, not 160.**

**Line 4 — the open alternative (type `open`):**
24. *"other courses, including special topics courses substantially related to race and ethnic studies"*, by
    petition to SAAC (p.160). The catalogue records this open-endedness explicitly. It is unbounded: no list, no
    cap on how many of the five may come this way, and no criterion beyond *"substantially related"*. SAAC is the
    Student Academic Assistance Committee (named as such on p.11: *"The faculty advisory committee members and
    the Student Academic Assistance Committee must approve any variance in coursework"*), but the Race and Ethnic
    Studies text does not expand the acronym.

**Counting the closed list by level:** 1 course below the 200 level (FRE 161); 22 at the 200 level or above.
Because only one 100-level course exists on the list, line 2's *"at least four of the five... at the 200-level or
above"* is binding only in the single case where a student elects FRE 161 — it can never force a second
exclusion.

### ambiguities

**Ambiguity 1 — what counts as a "single discipline" (line 3)?**
- Reading A: one course prefix = one discipline. ANTH, ECO, EDU, ENG, FRE, HIS, PLS, SOC, SPA, THR, THS are
  eleven disciplines, so the cap bites only on ANTH (5 options), HIS (5), SOC (3) and SPA (3).
- Reading B: one academic department or field = one discipline, so FRE and SPA might both be "modern languages
  and culture", and SOC and ANTH might both be "sociology and anthropology" — Hanover's own Core lists print
  *"Modern Languages and Culture / ML 161"* as a separate heading from *"French"* and *"Spanish"* (p.50), and
  print ANTH and SOC under separate headings (pp.48, 50), which cuts against Reading B.
- Reading C: THR (Theatre) and THS (Theological Studies) might be conflated by a reader or a parser, since the
  prefixes differ by one letter — they are plainly different disciplines, but the two courses sit adjacent in the
  printed list (pp.160-161).
- **Judged correct: Reading A.** The decisive evidence is the catalogue's own use of discipline headings in the
  Hanover Core lists, where *"Anthropology"*, *"Sociology"*, *"French"*, *"Spanish"* and *"Modern Languages and
  Culture"* are each a separate heading (pp.29-53). A prefix-per-discipline rule reproduces those headings
  exactly. Reading B would make the cap much tighter — a student with SPA 219 + SPA 231 could not add FRE 161 —
  and nothing in the text supports it.
- A registrar would have to confirm whether SPA and FRE, or SOC and ANTH, count as one discipline. Under Reading
  B a plan of SPA 219, SPA 231, FRE 161, SOC 318, SOC 348 is invalid; under Reading A it is valid apart from the
  level rule. Since the Core requires *"2 units in different disciplines"* for LA and HS (pp.29, 33) without
  defining discipline either, the same gap affects the Core.

**Ambiguity 2 — "5 of the following courses": courses or units.**
- Reading A: five registrations, whatever their unit value.
- Reading B: five units.
- **Judged correct: Reading A**, on the words *"requires 5 of the following courses"* (p.160). But unlike every
  other program in my six sections, **this one cannot be checked**: all 23 courses live in departments outside
  this section, so the catalogue pages I have state no unit value for any of them. If any is a 0.50-unit course,
  the minor is under five units and I cannot tell from here.
- A registrar would have to confirm the unit value of all 23 courses. A planner reading the whole catalogue can
  resolve this; a planner built section by section cannot.

**Ambiguity 3 — how many of the five may come by petition (line 4)?**
- Reading A: any number, up to all five. The sentence places no cap.
- Reading B: petitions are exceptional and supplement the list, so the majority must come from it.
- **Judged correct: Reading A on the text, which states no limit.** The deciding words are *"We encourage
  students to petition SAAC with other courses"* (p.160) — encouragement, with no numeric bound. But a minor
  built wholly of petitioned courses is clearly not intended, and p.11 frames SAAC approval as covering
  *"any variance in coursework"*, i.e. exceptions.
- A registrar would have to confirm whether a cap exists, and whether the level rule and the two-per-discipline
  rule apply to petitioned courses as well. The catalogue does not say they do.

**Ambiguity 4 — does the two-per-discipline cap apply to the five counted courses or to all courses taken?**
- Reading A: to the five counted toward the minor.
- Reading B: to the student's whole record in those fields.
- **Judged correct: Reading A**, on the words *"no more than two courses in any single discipline"* read with
  *"requires 5 of the following courses"* in the same sentence (p.160) — the subject throughout is the five.

### expected_planner_output

**Exact set of course units required (5 slots):**
| # | Requirement | Units |
|---|---|---|
| 1-5 | 5 courses from the 23-course list (or by SAAC petition), **at most one below the 200 level**, **at most two per discipline** | 5.0 (assumed) |
| | **Total** | **5.0** |

- **catalogue_total**: *"This interdisciplinary minor requires 5 of the following courses."* (p.160) — the
  catalogue states a course count, not a unit total, and gives no "Total of N minor courses" line of the kind
  every departmental program in these sections carries.
- **derived_total**: 5.0 units / 5 course slots, **assuming each of the 23 courses is 1.00 unit** — an assumption
  this section cannot verify (see ambiguity 2)
- **total_matches**: Yes on the course count. The unit total is **unverifiable from this section**, because no
  unit value is printed for any of the 23 courses here.
- **cognates**: **Every course is outside the program's own prefix.** There is no "RES" prefix and no RES course
  exists. All five courses are, in the usual sense, cognates: ANTH, ECO, EDU, ENG, FRE, HIS, PLS, SOC, SPA, THR
  and THS. A planner's cognate logic must not treat this as an anomaly or try to find in-prefix courses.
- **core_overlap** (only where the catalogue states it — the Race and Ethnic Studies pages state nothing, so
  these come from the neighbouring sections I was given, and only for the two courses whose descriptions appear
  in my files):
  - PLS 219 Middle Eastern Politics — *"Partially satisfies the HS Knowledge in the Hanover Core. Satisfies the
    W2 Skills in the Hanover Core. Satisfies the CP Skills in the Hanover Core. Partially satisfies the HS CCR.
    Satisfies the W2 ACE. Satisfies the CP ACE."* (p.154)
  - SOC 318 Race & Ethnic Relations — *"Satisfies CP Skills in the Hanover Core. Satisfies CP ACE."* (p.162)
  - SOC 348 Race, Gender and Sexuality — *"Satisfies CP Skills in the Hanover Core. Satisfies the CP ACE."*
    (p.162)
  - SOC 327 — **no description exists anywhere in the department listing**; the Hanover Core Cultural
    Perspectives list does name *"SOC 327 Sociology of Children and Youth"* (p.50)
  - ANTH 238, ANTH 242, ECO 223, EDU 230, ENG 325, FRE 161, HIS 223/325/349/361/365, SPA 219/231/439, THR 217,
    THS 228, ANTH 311, ANTH 316, ANTH 424 — their descriptions are on pages outside my assigned sections, so I
    state nothing about them. **A planner must not assume this minor delivers CP** — though it is the obvious
    expectation, the catalogue states it only course by course.
  - Because no course is required by name, the minor **guarantees no Core slot whatsoever**.
- **free_electives**: 35 − 5 = **30 units**, an **upper bound**.
- **blocking_conditions**:
  - **Prerequisites are not stated on these pages for 20 of the 23 courses.** The three I can see from my own
    sections: PLS 219 requires *"a 100-level Political Science course except Pls 160"* (p.154); SOC 318 requires
    *"Either SOC 164 or ANTH 162"* (p.162); SOC 348 requires *"SOC 164"* (p.162). So at least three of the 23
    options carry gateway courses that are **not** themselves on the list and do **not** count toward the minor —
    a student electing SOC 318 and SOC 348 must also take SOC 164 (or ANTH 162 for 318) at no credit toward the
    minor.
  - SAAC petition (p.160) — `external`, outcome unknowable in advance, timing unstated.
  - ANTH 424 is a 400-level course; ANTH 311 and 316 are 300-level. Their prerequisites and year-standing rules
    are outside this section but a planner must assume they exist.
  - College rules: *"A student may not elect a minor in the discipline in which he or she is majoring"* (p.12) —
    which for an interdisciplinary minor with no discipline of its own is itself unclear; see note 4.
    *"A minor must be formally declared prior to the student's graduation."* (p.12); 2.00 minimum GPA
    *"including all courses in the department of the minor and any required cognate courses"* (p.12) — again
    undefined for a minor with no department; 50 percent of minor courses at Hanover (p.11); at least 3 unique
    courses if combined with another program (p.12).

### notes_for_reviewer
1. **SOC 327 Sociology of Children and Youth has no catalogue description.** It is listed as an option for this
   minor (p.160) and appears in the Hanover Core Cultural Perspectives list (p.50), but it does **not** appear in
   the Sociology department's course listing (pp.161-163), which runs SOC 160, 164, 216, 217, 228, 231, 235, 236,
   237, 238, 241, 260, 307, 309, 318, 319, 320, 328, 330, 333, 334, 336, 338, 348, 357, 360, 370, 457, 461, 471 —
   no 327. A planner that validates course codes against the department listings will reject a course the minor
   explicitly offers; a planner that does not validate will offer a course with no known prerequisite, unit value
   or term. **This is the finding I would most want checked in this section.** The same applies to SOC 222, SOC
   223 and SOC 259, which appear in Core lists (pp.32, 36, 50) and not in the department listing — see
   `sociology.md`.
2. **Three of the four course titles I can cross-check do not match between pages.** The minor list prints
   *"SOC 318: Race and Ethnic Relations"*, *"SOC 348: Race, Gender, Sexuality"* and *"ENG 325: African American
   Literature"* (p.160); the department and Core pages print *"SOC 318 Race & Ethnic Relations"* (p.162),
   *"SOC 348 Race, Gender and Sexuality"* (p.162) and *"ENG 325 African-American Literature"* (p.31). A planner
   matching on title rather than code will treat these as different courses.
3. **The punctuation of the list is inconsistent and will break a parser**: twenty-one entries use
   *"PREFIX nnn: Title"*, but *"HIS 223. American Immigration History"* and *"THS 228. Race, Ethnicity, and
   Religion."* use a full stop (pp.160-161). THS 228 is also the only entry separated from the rest by a page
   break.
4. **The college's minor rules do not fit an interdisciplinary minor.** p.12 forbids *"a minor in the discipline
   in which he or she is majoring"* and computes the minor GPA *"including all courses in the department of the
   minor"*. Race and Ethnic Studies has no department and no discipline of its own. Open questions a planner
   cannot answer: may a sociology major take this minor (three of the 23 options are SOC courses)? Which courses
   enter the minor GPA — only the five counted, or every course in all eleven departments? The catalogue is
   silent.
5. **The level rule is almost inert.** *"At least four of the five courses must be at the 200-level or above"*
   (p.160) can only ever exclude a second 100-level course, and FRE 161 is the only 100-level course on the list.
   It is not wrong, but a planner should not present it as a meaningful constraint — the real constraint is the
   two-per-discipline cap.
6. **The two-per-discipline cap forces at least three disciplines.** With a maximum of two per discipline, five
   courses need three or more prefixes. A planner must enforce this as a combinatorial rule, not as a per-course
   filter.
7. **The petition clause is genuinely open-ended and must be shown as such** (p.160). A planner that presents
   only the 23 listed courses is under-reporting what the catalogue permits; one that silently accepts arbitrary
   courses is over-reporting. The correct behaviour is to show the 23 and state that SAAC may approve others,
   naming p.160.
8. **Dependency on courses whose gateways do not count.** SOC 318 and SOC 348 both require SOC 164 (p.162), which
   is not on the minor's list. A student planning a five-course minor around sociology courses therefore needs
   six courses. The catalogue nowhere warns of this, and the same is likely true of the ANTH, SPA and HIS options
   whose prerequisites I cannot see from this section.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| ANTH 162 | none printed | 1 unit (default, p.54) | 55 |
| ANTH 238 | Prerequisite: Anth 162 or a Soc gateway course. Offered alternate years. | 1 unit (default, p.54) | 55 |
| ANTH 242 | Prerequisite: Anth 162 or a Soc gateway course. Offered alternate years. | 1 unit (default, p.54) | 55 |
| ANTH 311 | Prerequisite: Anth 162 or a Soc gateway course. Offered alternate years. | 1 unit (default, p.54) | 56 |
| ANTH 316 | Prerequisite: Anth 162 or a Soc gateway course. Offered alternate years. | 1 unit (default, p.54) | 56 |
| ANTH 424 | Prerequisites: 162 and one additional anthropology course. Offered alternate years. | 1 unit (default, p.54) | 57 |
| ECO 223 | Prerequisites: Eco 113 or Eco 114 or Eco 161. | 1 unit (default, p.54) | 89 |
| EDU 230 | no course entry in the 2026-27 catalogue | | |
| ENG 325 | Offered alternate years. | 1 unit (default, p.54) | 106 |
| FRE 161 | none printed | 1 unit (default, p.54) | 112 |
| HIS 223 | Offered alternate years. | 1 unit (default, p.54) | 127 |
| HIS 325 | no course entry in the 2026-27 catalogue | | |
| HIS 349 | Offered alternate years. | 1 unit (default, p.54) | 131 |
| HIS 361 | no course entry in the 2026-27 catalogue | | |
| HIS 365 | Offered alternate years. | 1 unit (default, p.54) | 132 |
| PLS 219 | Prerequisite: a 100-level Political Science course except Pls 160. | 1 unit (default, p.54) | 154 |
| PSY 471 | none printed | 1 unit (default, p.54) | 160 |
| SOC 160 | none printed | 1 unit (default, p.54) | 161 |
| SOC 164 | none printed | 1 unit (default, p.54) | 161 |
| SOC 222 | no course entry in the 2026-27 catalogue | | |
| SOC 259 | no course entry in the 2026-27 catalogue | | |
| SOC 318 | Prerequisite: Either SOC 164 or ANTH 162. | 1 unit (default, p.54) | 162 |
| SOC 327 | no course entry in the 2026-27 catalogue | | |
| SOC 348 | Prerequisites: SOC 164. | 1 unit (default, p.54) | 162 |
| SPA 219 | Prerequisite: SPA 217 or placement into 219. Not open to students with prior credit in SPA 227 or 228. | 1 unit (default, p.54) | 168 |
| SPA 231 | Prerequisite: SPA 227 or 228 or permission of instructor. | 1 unit (default, p.54) | 169 |
| SPA 439 | no course entry in the 2026-27 catalogue | | |
| THR 217 | none printed | 1 unit (default, p.54) | 174 |
| THS 228 | none printed | 1 unit (default, p.54) | 179 |
