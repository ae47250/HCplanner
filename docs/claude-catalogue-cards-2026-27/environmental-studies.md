# Derived Requirements — Environmental Studies (catalogue pages 110–111)

Source file: `/home/claude/review/sections/environmental-studies.txt`
Shared frame used: `college-rules.txt` (35 course units, p.7; minor rules, pp.11–12), `core-rules.txt` (Core slot structure, pp.27–29).

**Programs found in this section: 1**
1. Environmental Studies minor

**No major.** The catalogue's list of majors (college-rules.txt, p.9) does not include environmental studies, and this section's only requirement sentence is a minor. The list of minors (college-rules.txt, p.11) does include "environmental studies". The section defines **no major, no certificate and no track.**

**Boundary note.** The page the Environmental Studies requirement sentence sits on, p.110, is shared with the tail of the Environmental Science course descriptions (ENV 201 through ENV 496). Only the "Minor: Six course units..." sentence and the departmental prose belong to Environmental Studies; the ENV course descriptions are the Environmental Science section's and are cited here only where the Environmental Studies minor requires one of those courses (ENV 265).

---

## Program 1

### name
Environmental Studies minor

### type
minor

### pages
110 (requirement sentence, departmental prose); 111 (elective list, petition clause, Core-overlap cap)

### verbatim
- "Minor: Six course units: ENV 265 Global Environmental Change; one from Social Sciences Core - ECO 221, PLS 213, or SOC 231; one from Natural Sciences Core - BIO 161, BIO 165, GEO 167, GEO 168; three electives from at least two different academic divisions from the list below. Elective courses can also include courses from those listed above, but the same course cannot be counted in both the core and elective categories." (p.110)
- "In addition to these courses, students are encouraged to petition SAAC with other courses, including special topics courses, substantially related to environmental studies." (p.111)
- "No more than two elective courses in the minor can also meet the student's Hanover Core or CCRs/ACEs courses." (p.111)
- "ENV 265 Global Environmental Change - ... Partially satisfies the SM Knowledge in the Hanover Core. Satisfies the SL Knowledge in the Hanover Core. Satisfies the S Skills in the Hanover Core. Partially satisfies the SM CCR. Satisfies the SL CCR. Satisfies the S ACE. Fee charged." (p.110)

### requirements
1. `all of: ENV 265` — unit_value 1 — status **exact** (p.110)
2. `1 of: ECO 221, PLS 213, SOC 231` ("Social Sciences Core") — unit_value 1 — status **exact** (p.110)
3. `1 of: BIO 161, BIO 165, GEO 167, GEO 168` ("Natural Sciences Core") — unit_value 1 — status **exact** (p.110)
4. `3 of: ANTH 334, BIO 214, BIO 225, BIO 227, BIO 234, BUSN 328, ECO 337, ECO 224, GEO 222, GEO 235, GEO 240, GEO 335, GEO 337, ENG 179, PHI 214, PHI 264, PLS 321` plus the courses named in lines 2 and 3 not used there, plus any course approved on petition — with filter: the three must come from at least two different academic divisions — unit_value 3 — status **ambiguous** (see A1: "academic divisions" is undefined in this section) and **open** (the petition clause) (pp.110, 111)
5. `all of: <no course counted in both the core and elective categories>` — a non-duplication rule — unit_value 0 — status **exact** (p.110)
6. `all of: <no more than two elective courses may also meet a Hanover Core or CCR/ACE requirement>` — a double-counting cap — unit_value 0 — status **ambiguous** (see A2: does it bind only the three electives, or all six units?) (p.111)

Derived count: 1 + 1 + 1 + 3 = **6 units**.

### alternatives

**Line 2 — Social Sciences Core (closed list of 3). All three, fully expanded:**
1. ECO 221
2. PLS 213
3. SOC 231

(No titles are given for these three anywhere in the assigned sections. ECO 221 is not the same course as ECO 224 "Introduction to Sustainability", which appears only on the elective list, p.111.)

**Line 3 — Natural Sciences Core (closed list of 4). All four:**
1. BIO 161
2. BIO 165
3. GEO 167
4. GEO 168

(No titles given in the assigned sections. Note GEO 167 and GEO 168 are the two courses that evidence the "GEO 16X" family used throughout the Environmental Science section, p.109.)

**Line 4 — three electives. The printed list, all 17 entries with the catalogue's own titles (p.111):**
1. ANTH 334. International Development
2. BIO 214. Tropical Biology
3. BIO 225. Entomology
4. BIO 227. Herpetology
5. BIO 234. Plant Taxonomy
6. BUSN 328. Managing a Not-for-Profit Organization
7. ECO 337. Economic Development
8. ECO 224. Introduction to Sustainability
9. GEO 222. Fundamentals of Geospatial Science
10. GEO 235. Earth Processes & Human Interaction
11. GEO 240. Field Studies in Historical Geology
12. GEO 335. Geomorphology
13. GEO 337. Geological Field Methods
14. ENG 179. Water
15. PHI 214. Animal Philosophy
16. PHI 264. Environmental Philosophy
17. PLS 321. Natural Resources Policy

**Additional elective sources stated by the catalogue:**
18. Any of the line-2 courses not used for line 2 — ECO 221, PLS 213, SOC 231 — per "Elective courses can also include courses from those listed above" (p.110)
19. Any of the line-3 courses not used for line 3 — BIO 161, BIO 165, GEO 167, GEO 168 — same clause (p.110)
20. ENV 265 itself — admitted by the literal words "courses from those listed above", though it can never actually be free, since line 1 always consumes it (see A3)
21. Type `open`: "students are encouraged to petition SAAC with other courses, including special topics courses, substantially related to environmental studies." (p.111) — an explicitly open-ended alternative, unbounded in membership, decided by the Student Academic Assistance Committee.

**Division composition for line 4.** The catalogue requires "at least two different academic divisions" but never names the divisions or assigns the 17 courses to them (pp.110–111). What the text does supply is its own two-way split in lines 2 and 3 — "Social Sciences Core" and "Natural Sciences Core" — and the departmental prose naming the lenses "public policy, economics, ethics, the humanities, and the arts" (p.110). The best-supported grouping of the printed electives, marked as an **inference**:
- Natural Sciences–prefixed: BIO 214, BIO 225, BIO 227, BIO 234, GEO 222, GEO 235, GEO 240, GEO 335, GEO 337 (9 of 17)
- Social Sciences–prefixed: ANTH 334, ECO 337, ECO 224, PLS 321 (4 of 17)
- Humanities-prefixed: ENG 179, PHI 214, PHI 264 (3 of 17)
- Business: BUSN 328 (1 of 17) — division unassignable from the catalogue text
A planner must **not** present this grouping as the catalogue's. The division assignment is the single piece of information a planner needs here and does not have.

### ambiguities

**A1 — What is an "academic division", and which division is each elective in?**

Reading 1: The college's formal divisional structure (Natural Sciences / Social Sciences / Humanities / Fine Arts, or similar), applied by prefix.

Reading 2: The catalogue's own two named groupings in this very sentence — "Social Sciences Core" and "Natural Sciences Core" — extended to the electives, giving a two-division scheme in which humanities courses (ENG 179, PHI 214, PHI 264) and BUSN 328 are unplaced.

Reading 3: The lenses named in the departmental prose — "public policy, economics, ethics, the humanities, and the arts" (p.110).

Judgement: **Reading 1 is correct, and it is not resolvable from this section.** The phrase is "at least two different academic divisions" (p.110) — "academic divisions" is a term of art for the college's organisational units, not for the two core lists in the same sentence (which the catalogue calls "Core", not divisions) and not for the prose lenses (which it calls lenses). Reading 2 fails because it leaves four of seventeen electives unplaceable, which would make the requirement unenforceable for a student choosing ENG 179 + PHI 264 + PHI 214. Reading 3 fails because the prose is a description of the field, not a classification scheme.

- **Department question (checked Dec 21, 2026):** Which academic division is each of the 17 Environmental Studies electives in (in particular: are ENG and PHI different divisions, and where does BUSN 328 sit)? Evidence: p.110: "three electives from at least two different academic divisions from the list below"; the term "academic division" is defined nowhere else in the catalogue (pp.7-27 or sections) [Q059]

**A2 — Does the Core double-counting cap bind only the three electives, or all six units?**

Reading 1: Only the three electives. The words are "No more than two elective courses in the minor can also meet the student's Hanover Core or CCRs/ACEs courses." (p.111) — "elective courses" is the catalogue's own name for the line-4 block, used in contrast with "the core and elective categories" (p.110).

Reading 2: All six, with "elective" loosely meaning "course in the minor".

Judgement: **Reading 1 is correct.** The deciding word is "elective", which p.110 uses as a defined category standing against "core": "the same course cannot be counted in both the core and elective categories." Under Reading 1 the cap bites hard: of the three electives, at most two may carry Core/CCR/ACE value, so **at least one of the three must be a course with no Core value**, while ENV 265 and the two core-list courses may freely double-count. Under Reading 2 the minor would be nearly unbuildable, since ENV 265 alone carries SL + S + partial SM (p.110) and the Natural Sciences Core options are themselves Core courses.

- **Registrar question, the catalogue reads two ways (checked Dec 21, 2026):** Reading A: the cap counts electives the student actually uses for Core/CCR/ACE. Reading B: it counts any elective able to meet one, so at least one elective must carry no Core value. CCR/ACE-only courses count under both ("or"). Evidence: p.111: "No more than two elective courses in the minor can also meet the student's Hanover Core or CCRs/ACEs courses." [Q060]

**A3 — Can ENV 265 be one of the three electives?**

Reading 1: No in practice. "Elective courses can also include courses from those listed above, but the same course cannot be counted in both the core and elective categories." (p.110) — ENV 265 is listed above, so it is nominally admissible as an elective, but line 1 requires it unconditionally, so it is always consumed by the core category and can never be free for the elective category.

Reading 2: "those listed above" refers only to the two bracketed core lists (Social Sciences Core, Natural Sciences Core), not to ENV 265, which stands alone before them.

Judgement: **Both readings produce the same plan**, so this is ambiguous in wording but inert in effect: ENV 265 can never occupy an elective slot either way. Reading 1 is the more literal (ENV 265 is indeed "listed above"); Reading 2 is the more sensible drafting intent. Nothing for a registrar to confirm, but a planner must ensure ENV 265 is never offered twice.

**A4 — "Six course units" versus the enumeration: is the total a cap or a floor?**

Reading 1: Exact. "Minor: Six course units:" opens the sentence and the enumeration sums to exactly six (1 + 1 + 1 + 3).

Reading 2: A floor, given the petition clause invites more courses.

Judgement: **Reading 1 is correct.** The total is stated first, as a declaration of the minor's size, and the enumeration closes on it exactly. The petition clause (p.111) widens *which* courses may fill the three elective slots, not *how many* slots there are. Note this section states the total **before** the list, unlike English, French and Film Studies, which state it after ("Total of 5 courses."). Nothing for a registrar to confirm.

### expected_planner_output

- **exact set of course units required (counted):** 6 units. Fixed: ENV 265 (1). Choice-constrained: 1 of {ECO 221, PLS 213, SOC 231} (1); 1 of {BIO 161, BIO 165, GEO 167, GEO 168} (1). Open: 3 electives (3) from the 17-course list, plus unused core-list courses, plus anything SAAC approves on petition, spanning at least two academic divisions, with at most two of the three carrying Core/CCR/ACE value.
- **catalogue_total:** "Minor: Six course units:" (p.110). The section states no closing "Total of..." line.
- **derived_total:** 6.0 units
- **total_matches:** yes (1 + 1 + 1 + 3 = 6). Note this is the only program in the assigned sections whose total is stated as an opening declaration rather than a closing tally; a planner parsing for a trailing "Total of N" string will find none here and must not report the total as missing.
- **cognates:** **none as a separate category — but every one of the six units sits outside the minor's own prefix except ENV 265.** The minor has no home prefix of its own (there is no ENVS code): it is built entirely from ANTH, BIO, BUSN, ECO, ENG, ENV, GEO, PHI, PLS and SOC courses. The catalogue does not call any of them cognates and does not count any of them outside the six. Practical consequence for college-rules.txt p.12 ("A minimum cumulative grade-point average of 2.00 in the minor, including all courses in the department of the minor and any required cognate courses"): the phrase "the department of the minor" has no referent here.
- **core_overlap** (only where the catalogue states it):
  - ENV 265: "Partially satisfies the SM Knowledge in the Hanover Core. Satisfies the SL Knowledge in the Hanover Core. Satisfies the S Skills in the Hanover Core. Partially satisfies the SM CCR. Satisfies the SL CCR. Satisfies the S ACE." (p.110) — so the minor's one fixed course delivers SL Knowledge, the S skill, and partial SM, plus the SL CCR and S ACE.
  - ENG 179 Water (elective 14): "Partially satisfies the LA Knowledge in the Hanover Core. Satisfies the W1 Skills in the Hanover Core. Partially satisfies LA CCR. Satisfies W1 ACE." (English section, p.105) — **the only elective on the list whose Core attribution is stated anywhere in the assigned sections.**
  - All other 16 printed electives and all 7 core-list options: **no Core attribution available**, because ANTH, BIO, BUSN, ECO, GEO, PHI, PLS and SOC course descriptions are not in the assigned sections. A planner cannot enforce the p.111 double-counting cap without that data.
  - Stated cap: "No more than two elective courses in the minor can also meet the student's Hanover Core or CCRs/ACEs courses." (p.111)
- **free_electives:** 35 − 6 = **29**, stated as an **upper bound**. Unusually for these sections, the bound is partly *tightened by the catalogue itself*: the p.111 cap forces at least one of the three electives to be a course the student cannot also count toward the Core, so at least one of the six units is genuinely additive rather than shared. A planner should show 29 as the upper bound and note that the true figure is lower by at least one unit's worth of Core demand.
- **blocking_conditions:**
  - ENV 265 "Fee charged." (p.110). No prerequisite is stated for it.
  - Petition route: SAAC approval is required for any course not on the printed lists (p.111) — an external gate with no stated criteria, timeline or appeal.
  - Prerequisites and exclusions from each course's own entry (other departments' pages) [G37]:
    - Core options: ECO 221 needs ECO 113, 114 or 161 (p.89); PLS 213 needs a 100-level PLS course other than PLS 160 (p.154); SOC 231 needs SOC 164 (p.161). BIO 161 is "open only to first-year students"; BIO 165 is not open after BIO 161 (p.66); GEO 167 and GEO 168 are not open after any 16X course, and GEO 168 needs instructor permission and runs Spring Term in alternate years (p.116). [G37]
    - Electives: BIO 214 needs BIO 221 (p.66); BIO 225 needs BIO 161 or 165 (p.66); BIO 227 and BIO 234 need BIO 161 (p.67); GEO 335 needs a 16X course, Fall Term alternate years (p.117); GEO 337 needs a 16X course and instructor permission, Spring Term alternate years (p.117); GEO 240 needs instructor permission, May Term alternate years (p.116); GEO 222 is not open after GEO 221 and GEO 235 not after GEO 236 (p.116); ECO 337 needs ECO 113 or 114 (p.90); PLS 321 needs a 100-level PLS course other than 160, alternate years (p.155); ANTH 334 needs ANTH 162 or a SOC gateway course, alternate years (p.57); BUSN 328 Spring Term (p.71). ECO 224, ENG 179, PHI 214 and PHI 264 print no prerequisite. [G37]
    - Consequence: a GEO 16X core choice also opens GEO 335 and 337; a student past the first year without BIO 161 cannot use BIO 161, 227 or 234. [G37]
  - "A student may not elect a minor in the discipline in which he or she is majoring." (college-rules.txt, p.12) — since the minor has no single discipline, the rule's application is unclear; environmental studies is not on the list of majors (college-rules.txt, p.9), so no major collides with it by name.
  - "At least 50 percent of courses in a minor area of study must be taken at Hanover College" (college-rules.txt, p.11) — at most 3 of the 6 may be transfer work.
  - "A minimum cumulative grade-point average of 2.00 in the minor" (college-rules.txt, p.12).
  - "At least ... 3 courses for a minor must be unique." (college-rules.txt, p.12) — this is the binding constraint for the two pairings the catalogue makes easy: a student also holding the Environmental Science minor shares ENV 265 and potentially GEO 167/168; a student with a Biology or Geology major shares up to five of the six.
  - GEO 240 "Field Studies in Historical Geology" and GEO 337 "Geological Field Methods" (p.111) are field courses with no stated term or frequency.

### notes_for_reviewer
- **The "two different academic divisions" rule is unevaluable from the catalogue.** The divisions are never named and the 17 electives are never assigned to them (pp.110–111). This is the only requirement in the assigned sections that a planner cannot even approximate without outside data. **Remedy: the planner must obtain the registrar's division table for these 17 courses; until then it should present the three electives as a selection the advisor must approve, not as a validated requirement.**
- **The elective list is printed out of numeric order within ECO** ("ECO 337. Economic Development" before "ECO 224. Introduction to Sustainability", p.111) and out of alphabetical order overall (ENG 179 appears after the GEO block). A reviewer should confirm no entry was dropped.
- **ECO 221 (core) and ECO 224 (elective) are different courses** and sit in different categories (p.110 vs p.111). ECO 221 has no title in the catalogue text; ECO 224 is "Introduction to Sustainability". Confusing them would let a student satisfy the Social Sciences Core with a course that is only an elective.
- **Five of the Environmental Studies electives are also Environmental Science track courses:** GEO 222 and GEO 235 (Environmental Biology cognate options, p.109), GEO 235, GEO 240, GEO 335, GEO 337 (Environmental Geology electives, p.109), BIO 214, 225, 227, 234 (Environmental Biology electives, p.109). A student holding both the Environmental Studies minor and an Environmental Science track major will hit the 3-unique-courses rule fast. The catalogue addresses double majors with Sustainability Studies at length (p.108) but says nothing about the Environmental Science / Environmental Studies minor pairing.
- **ENG 179 Water is the one elective whose Core value is on the record** (English section, p.105: LA partial, W1, LA CCR partial, W1 ACE). Under the p.111 cap it is therefore the elective most likely to consume one of the two permitted Core-bearing slots — and a planner that knows only ENG 179's Core value and nothing about the other 16 will systematically steer students away from it, which is the opposite of what the data supports.
- **BUSN 328 "Managing a Not-for-Profit Organization" is the one elective with no plausible environmental content on its face** (p.111) and the one whose division is least guessable. Flag for the department.
- **The petition clause is addressed to students, not to the planner** — "students are encouraged to petition SAAC" (p.111). A planner must present it as an action the student takes, with SAAC named, and must not list petitioned courses as if pre-approved.
- **This minor requires ENV 265, which carries a fee** (p.110). It is the only fee-bearing required course in the assigned sections apart from FY 101 (p.112) and the Engineering courses on p.103.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| ANTH 162 | none printed | 1 unit (default, p.54) | 55 |
| ANTH 334 | Prerequisite: Anth 162 or a Soc gateway course. Offered alternate years. | 1 unit (default, p.54) | 57 |
| BIO 161 | This class is open only to first-year students. | 1 unit (default, p.54) | 66 |
| BIO 165 | Not open to students with prior credit in Bio 161 or equivalent. | 1 unit (default, p.54) | 66 |
| BIO 214 | The course will include not only an exploration of animal and plant diversity, but also immerse students in the cultural aspects of Belizean living, particularly as it relates to societal views and preservation of biological diversity Prerequisite BIO 221. | 1 unit (default, p.54) | 66 |
| BIO 221 | Prerequisites: BIO 185. Prerequisite/co-requisite: CHE 161 or equivalent. | 1 unit (default, p.54) | 66 |
| BIO 225 | Prerequisite: BIO 161 or BIO165. | 1 unit (default, p.54) | 66 |
| BIO 227 | Prerequisite: BIO 161. | 1 unit (default, p.54) | 67 |
| BIO 234 | Prerequisite: BIO 161. | 1 unit (default, p.54) | 67 |
| BUSN 328 | This course is open to all students. Offered in Spring Term. | 1 unit (default, p.54) | 71 |
| ECO 113 | none printed | 1 unit (default, p.54) | 89 |
| ECO 221 | Prerequisite: 113, 114, or 161. | 1 unit (default, p.54) | 89 |
| ECO 224 | none printed | 1 unit (default, p.54) | 90 |
| ECO 337 | Prerequisite: 113 or 114. | 1 unit (default, p.54) | 90 |
| ENG 179 | none printed | 1 unit (default, p.54) | 104 |
| ENV 201 | Must first be taken by students in the freshman or sophomore year. Offered Winter Term only. 0.25 unit. | 0.25 unit (stated) | 110 |
| ENV 265 | none printed | 1 unit (default, p.54) | 110 |
| ENV 496 | none printed | 1 unit (default, p.54) | 110 |
| FY 101 | Must be taken in the first semester after matriculation. This requirement will be waived for college- level transfer students who successfully completed (C- or above) a minimum of one fulltime term of classes after high school graduation. | 0.50 unit (stated) | 112 |
| GEO 167 | Not open to students with prior credit in a 16X course. | 1 unit (default, p.54) | 116 |
| GEO 168 | Prerequisite: permission of the instructor. Not open to students with prior credit in a Geo16X course. Offered Spring Term alternate years. | 1 unit (default, p.54) | 116 |
| GEO 221 | no course entry in the 2026-27 catalogue | | |
| GEO 222 | Not open to students with credit in GEO 221. | 1 unit (default, p.54) | 116 |
| GEO 235 | Not open to students with prior credit in GEO 236. | 1 unit (default, p.54) | 116 |
| GEO 236 | no course entry in the 2026-27 catalogue | | |
| GEO 240 | Prerequisite: Permission of instructor. Not open to students with credit in GEO 239. Offered May Term of alternate years. | 1 unit (default, p.54) | 116 |
| GEO 335 | Prerequisite: a 16X course. Not open to students with credit in GEO 334. Offered Fall Term alternate years. | 1 unit (default, p.54) | 117 |
| GEO 337 | This course is taught at various field locations during Spring Term and emphasizes application of field-based geological methods, including mapping of rock units and structures, section measuring, GPS data collection and navigation, and wilderness safety. Prerequisites: a 16X course and permission of instructor. Not open to students with credit in GEO 237. Offered Spring Term alternate years. | 1 unit (default, p.54) | 117 |
| PHI 214 | none printed | 1 unit (default, p.54) | 149 |
| PHI 264 | none printed | 1 unit (default, p.54) | 150 |
| PLS 160 | none printed | 1 unit (default, p.54) | 153 |
| PLS 213 | Prerequisite: a 100-level Political Science course except Pls 160. | 1 unit (default, p.54) | 154 |
| PLS 321 | Prerequisite: any 100-level Political Science course except 160. Offered in alternate years. | 1 unit (default, p.54) | 155 |
| SOC 164 | none printed | 1 unit (default, p.54) | 161 |
| SOC 231 | Prerequisite: SOC 164. | 1 unit (default, p.54) | 161 |
