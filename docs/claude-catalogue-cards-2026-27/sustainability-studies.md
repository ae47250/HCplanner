# Derived Requirements — Sustainability Studies

Source file: `/home/claude/review/sections/sustainability-studies.txt` (SECTION header: "Sustainability Studies (catalogue pages 171-173)").

Shared frame used:
- 35 course units minimum, at least 17 at Hanover, no more than six D-range grades — p.7.
- "The successful completion of a senior culminating experience in the major." — p.8.
- "If a major listed in the Catalog does not mention a Bachelor of Science option, the default is that the major leads to a Bachelor of Arts degree." — p.10.
- "At least 7 courses for a major and 3 courses for a minor must be unique." — p.12.
- "Unless otherwise stated, courses listed carry one unit of credit, equivalent to 4.0 semester hours." — p.54.

Programs found in this section: **1** (Sustainability Studies major). No Sustainability Studies minor, certificate or named track is defined.

Section-file overlap, resolved before claiming: this file opens with the Sports Management requirement text and all five SMGT course descriptions (p.171) and closes with the Theatre major/minor requirement text and the first THR course descriptions (p.173). Those are page-overlap artifacts and are claimed in `sports-management.md` and `theatre.md` respectively. Only Sustainability Studies is claimed here.

---

## Program 1

### name
Sustainability Studies

### type
major-BA

### pages
171–173 (faculty line on p.171; program prose and the requirement sentence on p.172; the elective list spans pp.172–173 and the 300-level sequence list is on p.173)

### verbatim
- "Major: BIO 161 or BIO 165; ECO 224; ENV 265; GEO 235; SJ 161; one of MAT 217, PLS 239, PSY 217 or BIO 462; SUST457 or SUST471 (Culminating Experience), and four electives from at least two different disciplines from the electives list below." — p.172
- "One of those electives must be a 300-level course (each of which has prerequisites; see below) from the sequences list." — p.172
- "Total of 12-15 units." — p.172
- "Due to the number of courses needing prerequisites, students are strongly encouraged to examine course descriptions and choices and speak with Sustainability faculty when planning a course of study." — p.172
- "Students can double major in Sustainability Studies and an Environmental Science track as long as they complete at least seven uniquely different, full credit courses (not including the culminating experience) in both majors, and the courses do not overlap with a concentration of electives within the Sustainability Studies major" — p.172
- "In addition to these courses, students are encouraged to petition SAAC with other courses, including special topics courses and semester abroad courses from international universities, that are substantially related to sustainability." — p.173
- "300-level sequences:" followed by "BIO 185, BIO 231, BIO 312 Conservation Biology" / "BIO 185, BIO 231, BIO 315 Ecology" / "ECO 113 or 114, ECO 337. Economic Development" / "GEO 16X, GEO 334 Geomorphology" / "PLS 1XX (except PLS 160), PLS 321 Natural Resources Policy" / "PLS 1XX (except PLS 160), PLS 359 Social Movements" / "SOC 164, SOC 338 Social Class and Inequality" — p.173

### requirements

1. `1 of: BIO 161, BIO 165` — unit_value 1 — status **exact**. (p.172)
2. `all of: ECO 224, ENV 265, GEO 235, SJ 161` — unit_value 4 — status **external**. (p.172) Marked external, not exact, because SJ 161 carries "Prerequisite: permission of instructor" (p.167, Social Justice section) — the catalogue does not resolve who gets in. ECO 224 and ENV 265 print no prerequisite (pp.90, 110). GEO 235 is "Not open to students with prior credit in GEO 236" (p.116). [G33]
3. `1 of: MAT 217, PLS 239, PSY 217, BIO 462` — unit_value 1 — status **exact**. (p.172) The catalogue gives this list no category name; by its membership it is a quantitative-methods/statistics requirement, but the catalogue does not say so.
4. `1 of: SUST 457, SUST 471` — unit_value 1 — status **unnamed**. (p.172) Designated "(Culminating Experience)". Marked unnamed because the SUST prefix has **no course descriptions anywhere in this section** — neither SUST 457 nor SUST 471 is described, so their content, prerequisites, unit value and availability are unstated. (By p.54 any department may offer 471 Senior Thesis; 457 follows the catalogue's internship numbering, but this section never says so for SUST.)
5. `4 of: <electives list, from at least two different disciplines>` — unit_value 4 — status **ambiguous**. (pp.172–173) Closed list of 22 courses plus an open SAAC petition. The discipline-spread condition is what makes this ambiguous — see `ambiguities` reading set A.
6. `1 of: BIO 312, BIO 315, ECO 337, GEO 334, PLS 321, PLS 359, SOC 338` — unit_value 0 (a constraint on line 5, not an additional unit) — status **ambiguous**. (pp.172–173) "One of those electives must be a 300-level course... from the sequences list." The seven 300-level endpoints of the sequence list are the closed set, but the Geology endpoint is printed "GEO 334" (sequences) and "GEO 336" (electives), while the Geology section describes GEO 335 Geomorphology; the catalogue states no substitution, so GEO 335 as the endpoint is Claude's reading, for the department to confirm. [V-D25] The Geology section's Geomorphology is GEO 335 (p.117, "Not open to students with credit in GEO 334"); neither printed number 334 nor 336 is a current course — see `ambiguities` reading set B. [D25]
7. `all of: <prerequisite courses of the chosen 300-level sequence>` — unit_value 1 or 2 depending on sequence chosen — status **external**. (p.173) The sequence list names 1 or 2 prerequisite courses ahead of each 300-level endpoint; two of them are wildcards ("GEO 16X", "PLS 1XX (except PLS 160)") that the catalogue does not resolve to specific course numbers in this section.

Sum of unit values for lines 1–6: **11**. With line 7: **12 or 13**.

### alternatives

**Line 1 — introductory biology (choose 1 of 2):**
1. BIO 161 — "open only to first-year students" (p.66) [G33]
2. BIO 165 — "Not open to students with prior credit in Bio 161 or equivalent" (p.66) [G33]

**Line 2 — ECO 224, ENV 265, GEO 235, SJ 161:** no alternatives. All four required outright.

**Line 3 — quantitative methods (choose 1 of 4):**
1. MAT 217
2. PLS 239
3. PSY 217
4. BIO 462 — "Prerequisite: Biology major and senior standing." (p.68), so open only to students who are also Biology majors [G33]

**Line 4 — culminating experience (choose 1 of 2):**
1. SUST 457
2. SUST 471

**Line 5 — electives (choose 4 from the following 22, spanning at least two disciplines):**
1. ARTD 224 Design Thinking and Problem Solving (p.172)
2. BIO 225 Entomology (p.172)
3. BIO 227 Herpetology (p.172)
4. BIO 234 Plant Taxonomy (p.172)
5. BIO 312 Conservation Biology (p.172)
6. BIO 315 Ecology (p.172)
7. ECO 221 Environmental Economics (p.172)
8. ECO 337 Economic Development (p.172)
9. GEO 222 Fundamentals of Geospatial Science (p.172)
10. GEO 336 Geomorphology (p.172) — the live course is GEO 335 (p.117) [D25]
11. HIS 225 The History of the American Midwest (p.172)
12. INS 161 Modern Africa (p.172)
13. PLS 213 Introduction to Public Policy (p.172)
14. PLS 321 Natural Resources Policy (p.172)
15. PLS 359 Social Movements (p.172)
16. SOC 217 Social Problems (p.173) — **title mismatch:** the Sociology listing's SOC 217 is "Deviance and Social Control", "Prerequisites: SOC 164." (p.161). Whether that course is the "Social Problems" elective meant here is a department question; a planner should show the code with both titles and the SOC 164 prerequisite. [G32]
17. SOC 231 Sociology of Food (p.173)
18. SOC 235 / THS 235 Confronting Addiction in Indiana (p.173) — cross-listed, written as "SOC 235/THS 235"
19. SOC 236 / THS 236 Social Justice in the Internet Age (p.173) — cross-listed, written as "SOC236/THS 236"
20. SOC 238 Society and Social Movements (p.173) — written as "SOC238"
21. SOC 338 Social Class and Inequality (p.173)
22. THS 237 Religion, Ethics and the Earth (p.173)

Plus, type `open`:
23. **open** — "students are encouraged to petition SAAC with other courses, including special topics courses and semester abroad courses from international universities, that are substantially related to sustainability" (p.173). The elective list is therefore not closed in practice. Recorded explicitly as an open-ended alternative. The catalogue gives no cap on how many of the four electives may come by petition.

Disciplines represented on the closed list, for the "at least two different disciplines" test: ARTD (1 course), BIO (5), ECO (2), GEO (2), HIS (1), INS (1), PLS (3), SOC (6, two of them cross-listed with THS), THS (1, plus the two cross-listings). Nine or ten prefixes depending on how the cross-listings are read.

**Line 6 — the 300-level sequence endpoint (choose 1 of 7 sequences):**
1. BIO 312 Conservation Biology, via BIO 185 → BIO 231 → BIO 312
2. BIO 315 Ecology, via BIO 185 → BIO 231 → BIO 315
3. ECO 337 Economic Development, via (ECO 113 **or** ECO 114) → ECO 337
4. GEO 334 Geomorphology, via GEO 16X → GEO 334 (the live course is GEO 335, p.117) [D25]
5. PLS 321 Natural Resources Policy, via PLS 1XX (any 100-level PLS **except** PLS 160) → PLS 321
6. PLS 359 Social Movements, via PLS 1XX (any 100-level PLS **except** PLS 160) → PLS 359
7. SOC 338 Social Class and Inequality, via SOC 164 → SOC 338

**Line 7 — prerequisite courses, fully expanded by sequence:**
- Sequence 1: BIO 185 **and** BIO 231 (2 units)
- Sequence 2: BIO 185 **and** BIO 231 (2 units)
- Sequence 3: ECO 113 **or** ECO 114 (1 unit; two alternatives)
- Sequence 4: GEO 16X (1 unit; **open** — "16X" is a wildcard the catalogue does not expand in this section; any 160-series GEO course appears to qualify)
- Sequence 5: PLS 1XX except PLS 160 (1 unit; **open** — any 100-level PLS course other than PLS 160; the catalogue does not list which these are)
- Sequence 6: PLS 1XX except PLS 160 (1 unit; **open**, same set as sequence 5)
- Sequence 7: SOC 164 (1 unit, no alternative)

### ambiguities

**Reading set A — line 5, "four electives from at least two different disciplines from the electives list below" (p.172).**

- *Reading A1:* the four electives must come from the listed courses, and among those four at least two distinct disciplines must be represented (i.e. a student may not take all four from BIO).
- *Reading A2:* the four electives must be drawn from at least two of the disciplines **as the list groups them**, where the cross-listed entries SOC 235/THS 235 and SOC 236/THS 236 each count as either discipline at the student's election — so a student could take SOC 217 and SOC 235/THS 235 and claim SOC + THS from two courses that are both, in the schedule, sociology.
- *Reading A3:* "at least two different disciplines" modifies the electives **list**, not the student's choice — i.e. it merely describes that the list below spans several disciplines, and imposes nothing on the student.

**Which I judge correct: A1.** The words that decide it are "four electives **from at least two different disciplines from** the electives list below" — the phrase sits inside the requirement sentence between the number of electives and the source list, in a sentence whose other clauses are all student obligations ("Major: ...; and four electives..."). A3 is defeated because the sentence is a list of what the student must do, not a description of the list. A2 is a sub-case of A1 and cannot be ruled out by the text — it is the loophole a cross-listing creates, and the catalogue says nothing about which prefix a cross-listed course counts as.

**What a registrar would have to confirm:** (i) whether SOC 235/THS 235 and SOC 236/THS 236 may be counted as THS for the discipline-spread test when taken under the SOC number; (ii) whether a course admitted by SAAC petition (alternative 23) counts as its own discipline for the spread test; (iii) whether "discipline" means course prefix or academic department — ARTD and GEO, for example, each belong to departments that also carry other prefixes.

**Reading set B — line 6, the 300-level sequence endpoint, and the GEO 334 / GEO 336 conflict.**

The electives list says "GEO 336. Geomorphology" (p.172). The sequences list says "GEO 16X, GEO 334 Geomorphology" (p.173). Same course title, two different numbers, two pages apart.

- *Reading B1:* GEO 336 is the real course number and "GEO 334" on p.173 is a typographical error; a student takes GEO 16X then GEO 336, and that satisfies both line 5 and line 6.
- *Reading B2:* GEO 334 is the real number and "GEO 336" on p.172 is the error.
- *Reading B3:* both exist as distinct courses, in which case GEO 334 satisfies line 6 but is **not** on the electives list, so taking it would satisfy the 300-level condition with a course that does not count as one of the four electives — making the requirement self-defeating.

**Which I judge correct: B1 or B2 (a single course, mis-numbered on one of the two pages) — and I cannot choose between them from this section's text.** The words that decide that it is one course, not two, are the identical title "Geomorphology" on both pages, and the structure of the sequence list, whose every other row ends in a course that **is** on the electives list (BIO 312 ✓, BIO 315 ✓, ECO 337 ✓, PLS 321 ✓, PLS 359 ✓, SOC 338 ✓). GEO is the sole row whose endpoint does not match the electives list, which points to a typo rather than to a deliberate design. B3 is defeated by that pattern: on B3 the GEO row alone would be structurally different from the other six. The Geology section settles the number: Geomorphology is "GEO 335 ... Prerequisite: a 16X course. Not open to students with credit in GEO 334" (p.117), so both printed numbers are stale and the planner uses GEO 335. [D25]

**Nothing for a registrar to confirm on the number:** a planner schedules GEO 335 (p.117) for both line 5 and line 6; GEO 334 cannot be scheduled. [D25]

**Reading set C — line 6, whether the sequence prerequisites count toward the major total.**

- *Reading C1:* the prerequisite courses (BIO 185, BIO 231, ECO 113/114, GEO 16X, PLS 1XX, SOC 164) are extra units the student must take but which are **not** major requirements; they explain why the catalogue's stated total is a range rather than a number.
- *Reading C2:* the prerequisite courses count toward the major.

**Which I judge correct: C1, as the explanation of the range; but the catalogue does not actually say so.** The words that point to it are "Total of 12-15 units" (p.172) set against a requirement sentence that names only 11 units, and the parenthetical "(each of which has prerequisites; see below)" (p.172), which exists precisely to warn that the 300-level choice drags extra courses behind it. Note that BIO 185, BIO 231 and SOC 164 are **not** on the electives list, so on C2 they would have to be counted as something the requirement sentence never mentions. See the arithmetic under `total_matches` — neither reading closes the gap to 15.

**What a registrar would have to confirm:** whether the sequence prerequisites are counted inside the major for the 2.0 major-GPA rule and the "at least 50 percent at Hanover" rule (p.8), and what produces the upper figure of 15.

### expected_planner_output

**Exact set of course units required, counted:**

Fixed core (7 units):
| # | Requirement | Units |
|---|---|---|
| 1 | BIO 161 **or** BIO 165 | 1 |
| 2 | ECO 224 | 1 |
| 3 | ENV 265 | 1 |
| 4 | GEO 235 | 1 |
| 5 | SJ 161 | 1 |
| 6 | MAT 217 **or** PLS 239 **or** PSY 217 **or** BIO 462 | 1 |
| 7 | SUST 457 **or** SUST 471 (Culminating Experience) | 1 |

Electives (4 units):
| # | Requirement | Units |
|---|---|---|
| 8–11 | four electives from the 22-course list, spanning at least two disciplines, **one of which must be a 300-level endpoint of a sequence** (BIO 312, BIO 315, ECO 337, GEO 335 [printed 334/336; D25], PLS 321 or PLS 359, SOC 338) | 4 |

Sequence prerequisites (1–2 units, implied not listed):
| # | Requirement | Units |
|---|---|---|
| 12 (–13) | the prerequisites of the chosen sequence: BIO 185 + BIO 231 (2) **or** ECO 113/114 (1) **or** GEO 16X (1) **or** PLS 1XX≠160 (1) **or** SOC 164 (1) | 1–2 |

**catalogue_total:** "Total of 12-15 units." (p.172)

**derived_total:** **11 units** from the requirement sentence alone (7 fixed + 4 electives). **12 or 13 units** once the implied sequence prerequisites are added (11 + 1 for the ECO, GEO, PLS or SOC sequences; 11 + 2 for either BIO sequence).

**total_matches:** **No.** Arithmetic, shown:
- Requirement sentence: 1 (BIO) + 1 (ECO 224) + 1 (ENV 265) + 1 (GEO 235) + 1 (SJ 161) + 1 (quantitative) + 1 (SUST culminating) + 4 (electives) = **11**.
- Minimum with prerequisites: 11 + 1 = **12** → matches the bottom of the stated range.
- Maximum with prerequisites: 11 + 2 = **13** → **two units short of the stated top of 15**.

**Named discrepancies:**
1. The requirement sentence as written sums to 11, which is **below** the catalogue's own stated minimum of 12. The gap closes only by counting a sequence prerequisite that the requirement sentence never lists.
2. The top of the stated range, **15 units, cannot be reached from anything printed in this section.** The largest prerequisite burden the sequence list imposes is two courses (BIO 185 + BIO 231), giving 13. Reaching 14 or 15 requires prerequisites of courses whose descriptions are not in this section — candidates are BIO 462 (a 400-level course, the quantitative option most likely to carry a chain), ECO 224, ENV 265, GEO 235, or an elective with its own prerequisite. The catalogue's warning "Due to the number of courses needing prerequisites" (p.172) is consistent with that, but the section provides nothing to verify it. **A planner cannot derive 15 and must not present it as a figure it can audit.**

**cognates:** This major has **no courses in its own prefix at all** except the culminating experience. Every required unit other than SUST 457/471 is from another department:
- BIO (BIO 161 or 165; possibly BIO 462; electives BIO 225/227/234/312/315; sequence prereqs BIO 185, BIO 231)
- ECO (ECO 224 required; electives ECO 221, ECO 337; sequence prereq ECO 113 or 114)
- ENV (ENV 265 required)
- GEO (GEO 235 required; electives GEO 222, GEO 336; sequence prereq GEO 16X)
- SJ (SJ 161 required)
- MAT or PLS or PSY (quantitative option)
- ARTD, HIS, INS, PLS, SOC, THS (electives)

The catalogue does **not** count these outside the major total — "Total of 12-15 units" is plainly the whole program. So the cognates are inside the total, not additional to it. The practical consequence is that the 2.0 major-GPA rule, which covers "all courses in the department of the major, and any required cognate courses" (p.8), reaches across eight or more departments for this major, and the "at least 50 percent of courses in a major area of study must be taken at Hanover College" rule (p.8) applies to a course set that is almost entirely other departments' courses.

**core_overlap:** **None stated in this section.** No course description for ECO 224, ENV 265, GEO 235, SUST 457, SUST 471 or any elective appears here, so no Hanover Core / CCR / ACE claim can be made from this section's text. Two cross-references are available from neighbouring assigned sections and are recorded only as such, not as this section's statements:
- SJ 161 "Satisfies the S ACE" (p.167, Social Justice section) and is listed under Speaking (S) in the Hanover Core course lists (p.45). So the required SJ 161 very likely carries the Speaking requirement — but note the inconsistency flagged in `social-justice.md`.
- THS 237 (elective 22) "Satisfies the RP Knowledge in the Hanover Core. Satisfies the RP CCR." (p.180, Theological Studies section).
- SOC 235/THS 235 and SOC 236/THS 236 (electives 18–19) carry **no** Core designation in their THS descriptions (p.180).

**free_electives:** 35 − 12 = **23 units** at best; 35 − 13 = **22 units** if the student takes a BIO sequence. Flagged as an **upper bound**, and a soft one: the true figure depends on (a) which sequence is chosen, (b) the unresolved 14–15 unit question above, and (c) how much Core the major absorbs, which this section does not state at all. **A planner should report "22–23, before Hanover Core" and should not reduce it to a single number.** If the catalogue's own 15-unit figure is right, free electives fall to 20.

**blocking_conditions:**
1. "Due to the number of courses needing prerequisites, students are strongly encouraged to examine course descriptions and choices and speak with Sustainability faculty when planning a course of study." (p.172) — the catalogue itself warns that this major's sequencing is the binding constraint.
2. The chosen 300-level sequence imposes a **two- or three-term chain**: BIO 185 → BIO 231 → BIO 312/315 is three courses deep and cannot be compressed; ECO 113/114 → ECO 337, GEO 16X → GEO 335 (printed 334/336) [D25], PLS 1XX → PLS 321/359 and SOC 164 → SOC 338 are each two deep. (p.173) A plan that places the 300-level elective before its prerequisites is invalid.
3. SJ 161 "Prerequisite: permission of instructor" (p.167). A required course of this major is gated by instructor consent, which the catalogue does not resolve.
4. SUST 457 / SUST 471: no prerequisite stated because no description exists. If SUST 471 follows the catalogue's general rule for Senior Thesis courses (p.54) and the pattern of every other 471 in the assigned sections, it will require senior standing — but this section does not say so, and a planner must not assert it.
5. Double-major constraint with Environmental Science: "at least seven uniquely different, full credit courses (not including the culminating experience) in both majors, and the courses do not overlap with a concentration of electives within the Sustainability Studies major (e.g., a student cannot use a concentration of electives from the Biology major within their Sustainability Studies major and major in the Environmental Biology track)" (p.172). Note this is **stricter** than the college rule at p.12 ("At least 7 courses for a major... must be unique"), because it excludes the culminating experience from the count and additionally bars elective concentrations from overlapping.
6. College-level: 2.0 minimum GPA in the major including required cognates, no more than two D-range grades counted toward the major, at least 50 percent of major courses taken at Hanover (p.8).
7. No alternate-year offering is stated in this section, but the courses' own entries add limits (pp.66-68, 89, 116-117, 127, 154-156, 161-162): HIS 225 and PLS 321 alternate years; PLS 359 alternate Fall Terms; GEO 335 Fall Term alternate years. [G33]
8. Limits on required and option courses, from their own entries: BIO 161 "is open only to first-year students" (p.66); BIO 165 is "Not open to students with prior credit in Bio 161 or equivalent" (p.66); BIO 462 "Prerequisite: Biology major and senior standing." (p.68), so a student who is not a Biology major cannot use it at line 3; GEO 235 is "Not open to students with prior credit in GEO 236" (p.116). [G33]
9. Elective prerequisites, from their own entries: BIO 225 needs BIO 161 or BIO 165; BIO 227 and BIO 234 need BIO 161 (pp.66-67); ECO 221 needs ECO 113, 114 or 161 (p.89); PLS 213 needs a 100-level PLS course other than PLS 160 (p.154); SOC 217, SOC 231 and SOC 238 need SOC 164 (pp.161-162); SOC 235/236 need sophomore standing (p.161). [G33]

### notes_for_reviewer

- **Department question (checked Dec 21, 2026):** Can students declare the Sustainability Studies major in 2026-27? It is missing from the p.9 list of majors. Evidence: 'Majors are offered in:' list (p.9) has no sustainability studies; 'The Sustainability Studies major is an interdisciplinary program' (p.172) [Q143]
2. **The 15-unit upper total is not derivable.** See `total_matches`. The arithmetic tops out at 13. A planner that promises a student "12 to 15 units" cannot show them which 15.
3. **GEO 334 vs GEO 336.** The same course, "Geomorphology", is numbered 336 in the electives list (p.172) and 334 in the sequences list (p.173). Both pages are stale: the Geology section numbers it GEO 335 (p.117). A planner must map both printed numbers to GEO 335. [D25]
4. **The SUST prefix has no courses in the catalogue section.** SUST 457 and SUST 471 are required (one of the two) and described nowhere. A planner cannot show the student a prerequisite, a term, or even a unit value for its own culminating experience. The requirement sentence also writes them without a space — "SUST457 or SUST471" — which a code parser will mis-tokenise.
5. **Two wildcard course codes that no planner can expand from this section:** "GEO 16X" and "PLS 1XX (except PLS 160)" (p.173). A planner must either enumerate these from elsewhere in the catalogue or present them to the student as an unresolved choice. Note the exclusion is specific — PLS 160 (a Special Topics number, per p.54) does not count.
6. **Cross-listed electives can be double-counted or mis-attributed.** SOC 235/THS 235 and SOC 236/THS 236 appear once each as a single elective, but under two prefixes. Combined with the "at least two different disciplines" test (ambiguity A) and the uniqueness rule at p.12, a planner that treats SOC 235 and THS 235 as two courses will both overstate elective progress and wrongly satisfy the discipline-spread test.
7. **The electives list is open, not closed.** "students are encouraged to petition SAAC with other courses, including special topics courses and semester abroad courses from international universities" (p.173). A planner that treats the 22-course list as exhaustive will tell a student their study-abroad sustainability course cannot count, which the catalogue does not say.
8. **Inconsistent code formatting throughout the lists**, which will break naive parsing: "SOC236/THS 236", "SOC238", "SUST457", "SOC 235/THS 235", and course numbers followed by a period rather than a space ("BIO 225. Entomology"). A planner's extraction must be tolerant of all of these.
9. **BS variant:** none mentioned, so BA by default (p.10). Also note this is an interdisciplinary major with no home prefix — the self-designed interdisciplinary major rules at pp.10–11 do **not** apply to it, since it is a catalogued major, not a student proposal; a planner should not route students into the Curriculum Committee proposal process for it.
10. **A student could satisfy line 3 and line 5 with overlapping intent but not overlapping courses.** BIO 462 is an option for the quantitative requirement (line 3) and is not on the electives list, so choosing it does not consume an elective. Conversely PLS 239 (line 3) is not on the electives list either, but PLS 213/321/359 are — a planner must not let PLS 239 double as an elective.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| ARTD 224 | none printed | 1 unit (default, p.54) | 59 |
| BIO 161 | This class is open only to first-year students. | 1 unit (default, p.54) | 66 |
| BIO 165 | Not open to students with prior credit in Bio 161 or equivalent. | 1 unit (default, p.54) | 66 |
| BIO 185 | Prerequisite: BIO 161. | 1 unit (default, p.54) | 66 |
| BIO 225 | Prerequisite: BIO 161 or BIO165. | 1 unit (default, p.54) | 66 |
| BIO 227 | Prerequisite: BIO 161. | 1 unit (default, p.54) | 67 |
| BIO 231 | Prerequisite: BIO 185. | 1 unit (default, p.54) | 67 |
| BIO 234 | Prerequisite: BIO 161. | 1 unit (default, p.54) | 67 |
| BIO 312 | Prerequisite: 231. | 1 unit (default, p.54) | 67 |
| BIO 315 | Prerequisite: BIO 231. | 1 unit (default, p.54) | 67 |
| BIO 462 | Prerequisite: Biology major and senior standing. | 1 unit (default, p.54) | 68 |
| ECO 113 | none printed | 1 unit (default, p.54) | 89 |
| ECO 114 | none printed | 1 unit (default, p.54) | 89 |
| ECO 221 | Prerequisite: 113, 114, or 161. | 1 unit (default, p.54) | 89 |
| ECO 224 | none printed | 1 unit (default, p.54) | 90 |
| ECO 337 | Prerequisite: 113 or 114. | 1 unit (default, p.54) | 90 |
| ENV 265 | none printed | 1 unit (default, p.54) | 110 |
| GEO 222 | Not open to students with credit in GEO 221. | 1 unit (default, p.54) | 116 |
| GEO 235 | Not open to students with prior credit in GEO 236. | 1 unit (default, p.54) | 116 |
| GEO 236 | no course entry in the 2026-27 catalogue | | |
| GEO 334 | no course entry in the 2026-27 catalogue | | |
| GEO 335 | Prerequisite: a 16X course. Not open to students with credit in GEO 334. Offered Fall Term alternate years. | 1 unit (default, p.54) | 117 |
| GEO 336 | no course entry in the 2026-27 catalogue | | |
| HIS 225 | Offered alternate years. | 1 unit (default, p.54) | 127 |
| INS 161 | none printed | 1 unit (default, p.54) | 133 |
| MAT 217 | none printed | 1 unit (default, p.54) | 139 |
| PLS 160 | none printed | 1 unit (default, p.54) | 153 |
| PLS 213 | Prerequisite: a 100-level Political Science course except Pls 160. | 1 unit (default, p.54) | 154 |
| PLS 239 | none printed | 1 unit (default, p.54) | 155 |
| PLS 321 | Prerequisite: any 100-level Political Science course except 160. Offered in alternate years. | 1 unit (default, p.54) | 155 |
| PLS 359 | Prerequisites: a 100-level Political Science course except Pls 160 or a sociology gateway course. Identical to SOC 359. Alternate Fall Terms. | 1 unit (default, p.54) | 156 |
| PSY 217 | none printed | 1 unit (default, p.54) | 157 |
| SJ 161 | Prerequisite: permission of instructor. | 1 unit (default, p.54) | 167 |
| SOC 164 | none printed | 1 unit (default, p.54) | 161 |
| SOC 217 | Prerequisites: SOC 164. | 1 unit (default, p.54) | 161 |
| SOC 231 | Prerequisite: SOC 164. | 1 unit (default, p.54) | 161 |
| SOC 235 | Prerequisite: Sophomore standing. Identical to THS 235. | 1 unit (default, p.54) | 161 |
| SOC 236 | Prerequisite: Sophomore standing. Identical to THS 236. | 1 unit (default, p.54) | 161 |
| SOC 238 | Pre-requisite: SOC 164. | 1 unit (default, p.54) | 162 |
| SOC 338 | Prerequisites: SOC 164. | 1 unit (default, p.54) | 162 |
| THS 235 | Prerequisite: Sophomore standing. Identical to SOC 235. | 1 unit (default, p.54) | 180 |
| THS 236 | Prerequisite: Sophomore standing. Identical to SOC 236. | 1 unit (default, p.54) | 180 |
| THS 237 | none printed | 1 unit (default, p.54) | 180 |
