# Biochemistry — derived requirements (catalogue pages 64-65)

Source file: `/home/claude/review/sections/biochemistry.txt`. All page citations are the nearest preceding `[[CATALOG PAGE n]]` marker.

**Programs found in this section: 2** (Biochemistry major-BA, Biochemistry minor).

Scope note: the section file for Biochemistry begins mid-page on p.64 and therefore also carries the tail of Art History (ARTH 457, ARTH 471), the whole Asian Studies minor, and the Astronomy course descriptions, and runs on into the opening of Biology on p.65. Those programs belong to neighbouring sections and are **not** adjudicated here; see `notes_for_reviewer` for what a reviewer should confirm is covered elsewhere.

---

## Program 1: Biochemistry, Bachelor of Arts

### name and type
- `name`: Biochemistry
- `type`: major-BA
- `pages`: 64-65 (prose p.64; requirement text p.65)

Degree-variant note: the catalogue states no Bachelor of Science option for biochemistry. College rules, p.10: "If a major listed in the Catalog does not mention a Bachelor of Science option, the default is that the major leads to a Bachelor of Arts degree." Hence a single BA program, not two.

### verbatim
- p.65: "Major: Chemistry courses: CHE 161; 185; 221; 222; 341; 342; one elective from: 225, 311, or 324; and one additional elective at the 300 level, excluding 308, 309, and 372."
- p.65: "Biology courses: BIO 161; 185; 221; one elective from: 314 or 336; and an additional elective from 223, 235, 313, 314, 326, 332, 333, 334, 335, or 336."
- p.65: "Culminating Experience: BCH 412."
- p.65: "Cognate courses: MAT 121; PHY 161 or 162; PHY 185 or 186."
- p.65: "Total of 14 major courses, plus 3 cognates = 17."
- p.65: "Students majoring or minoring in Chemistry or Biology may not also major in Biochemistry."
- p.65 (BCH 412 description): "Prerequisite: Four courses each in Chemistry and Biology, and senior standing."

### requirements

1. `all of: CHE 161, CHE 185, CHE 221, CHE 222, CHE 341, CHE 342` — `unit_value`: 6 — `status`: exact (p.65)
2. `1 of: CHE 225, CHE 311, CHE 324` — `unit_value`: 1 — `status`: exact (p.65)
3. `1 units from CHE` with filter: 300 level, excluding CHE 308, CHE 309, CHE 372, and excluding any course already counted under lines 1-2 — `unit_value`: 1 — `status`: ambiguous (see Ambiguity A) (p.65)
4. `all of: BIO 161, BIO 185, BIO 221` — `unit_value`: 3 — `status`: exact (p.65)
5. `1 of: BIO 314, BIO 336` — `unit_value`: 1 — `status`: exact (p.65)
6. `1 of: BIO 223, BIO 235, BIO 313, BIO 314, BIO 326, BIO 332, BIO 333, BIO 334, BIO 335, BIO 336` — must be a course distinct from the one chosen at line 5 — `unit_value`: 1 — `status`: ambiguous (see Ambiguity B) (p.65)
7. `all of: BCH 412` (culminating experience) — `unit_value`: 1 — `status`: external (prerequisite "Four courses each in Chemistry and Biology, and senior standing" is satisfied automatically by lines 1-6, but senior standing is a timing gate, p.65)
8. `all of: MAT 121` (cognate) — `unit_value`: 1 — `status`: exact (p.65)
9. `1 of: PHY 161, PHY 162` (cognate) — `unit_value`: 1 — `status`: exact (p.65)
10. `1 of: PHY 185, PHY 186` (cognate) — `unit_value`: 1 — `status`: exact (p.65)
11. Exclusion rule, not a course: a student who majors **or minors** in Chemistry, or who majors or minors in Biology, may not major in Biochemistry — `unit_value`: 0 — `status`: exact (p.65)

### alternatives
Every alternative, fully expanded.

**Line 2 — CHE elective from a closed list (3 alternatives):**
1. CHE 225 Analytical Chemistry
2. CHE 311 Phys. Chem: Chemical Thermodynamics
3. CHE 324 Inorganic Chemistry: Structure

**Line 3 — additional CHE elective at the 300 level (open list, bounded by exclusions).** The biochemistry section states no closed list. Chemistry's own course list (pp.73-75) gives these 300-level CHE courses; the ones still available after the stated exclusions and after lines 1-2 are consumed are:
1. CHE 311 (if not already used at line 2)
2. CHE 312 Phys. Chemistry: Quantum Chemistry
3. CHE 314 Computational Chemistry
4. CHE 323 Inorganic Chemistry: Reactivity
5. CHE 324 (if not already used at line 2)
6. CHE 325 Instrumental Analysis
7. CHE 344 Neuropharmacology
8. CHE 345 Medicinal Chemistry
9. CHE 357 Internship (not excluded by this major's text — see Ambiguity A)
10. CHE 360 Special Topics (not excluded by this major's text)
11. CHE 370 Directed Study (not excluded by this major's text)
12. `open` — the catalogue excludes only 308, 309 and 372, so any other 300-level CHE course the department offers, including future Special Topics offerings, qualifies. Recorded as type `open`.
   - Excluded explicitly: CHE 308, CHE 309, CHE 372.

**Line 5 — BIO elective (2 alternatives):**
1. BIO 314 Molecular Biology
2. BIO 336 Cell Biology

**Line 6 — additional BIO elective (10 listed alternatives):**
1. BIO 223 General Microbiology
2. BIO 235 Comparative Anatomy & Physiology
3. BIO 313 Plant Anatomy and Physiology
4. BIO 314 Molecular Biology
5. BIO 326 Developmental Biology
6. BIO 332 Evolution
7. BIO 333 Microbiology
8. BIO 334 Virology
9. BIO 335 Principles of Systematics
10. BIO 336 Cell Biology
   - No `open` element: this is a closed list.

**Line 9 — physics I (2 alternatives):** PHY 161 General Physics I; PHY 162 Introductory Mechanics.

**Line 10 — physics II (2 alternatives):** PHY 185 General Physics II; PHY 186 Introductory Electromagnetism.

Combined physics alternatives, fully expanded (4 combinations): PHY 161+185; PHY 161+186; PHY 162+185; PHY 162+186. The catalogue does **not** require the two to come from the same sequence; the two "or" clauses are independent. But choosing PHY 186 closes the ordinary route to CHE 311 and CHE 312: both require PHY 185 (p.74), and PHY 185 is "Not open to students with prior credit in Phy 186 or equivalent" (p.151). A student who may want CHE 311 (line 2) or CHE 311/312 (line 3) must take PHY 185, not PHY 186. [G01]

### ambiguities

**Ambiguity A — line 3, "one additional elective at the 300 level, excluding 308, 309, and 372" (p.65).**
- Reading 1: "additional 300-level elective" means any CHE course numbered 300-399 except 308, 309, 372. On this reading CHE 357 (Internship), CHE 360 (Special Topics) and CHE 370 (Directed Study) all count.
- Reading 2: the exclusion list is meant to exclude non-classroom credit generally, and the parallel Chemistry-major wording — p.73, "two additional electives at the 300-level not including 307, 308, 309, or 357" — shows the department's real intent is to bar directed study, directed research and internships. On this reading CHE 357 and CHE 307 are barred here too.
- **Judgement: Reading 1 is correct as written.** The deciding words are "excluding 308, 309, and 372" — the biochemistry text names a different and shorter exclusion set than the chemistry text does, and it names 372 (a course the chemistry exclusion set omits) while omitting 307 and 357 (courses the chemistry set names). That is not a transcription of the chemistry rule; it is a different rule, and a planner that silently imports the chemistry exclusions would reject a course the biochemistry text permits.
- A registrar would have to confirm: whether CHE 307/357 are accepted as the "additional 300-level elective" for biochemistry, and whether the omission of 307 and 357 from this list is intentional.

**Ambiguity B — line 6, overlap between the two BIO elective lists (p.65).**
- Reading 1: BIO 314 and BIO 336 appear in both the line-5 list and the line-6 list, so a student could satisfy line 5 with BIO 314 and line 6 with BIO 336 (or the reverse) — two courses, both requirements met.
- Reading 2: one course can satisfy both lines, so a student taking BIO 336 alone has met both — giving a 13-course major.
- **Judgement: Reading 1 is correct.** The deciding words are "and an **additional** elective from..." — "additional" means added to what precedes, and the stated arithmetic "Total of 14 major courses" only reaches 14 if lines 5 and 6 are two separate courses. Reading 2 produces 13 and contradicts the catalogue's own total.
- A registrar would have to confirm nothing here; the total settles it. But a planner must enforce distinctness between lines 5 and 6, and likewise between lines 2 and 3.

**Ambiguity C — scope of the dual-program bar, line 11 (p.65).**
- Reading 1: "Students majoring or minoring in Chemistry or Biology may not also major in Biochemistry" bars four combinations — chem major, chem minor, bio major, bio minor.
- Reading 2: "majoring or minoring in Chemistry, or majoring in Biology" — i.e. "minoring" attaches only to Chemistry.
- **Judgement: Reading 1.** The deciding words are the shared object "in Chemistry or Biology": both participles govern both disciplines. Reading 2 would require a comma or a repeated preposition that the sentence does not have.
- A registrar would have to confirm whether the bar is enforced at declaration time or at graduation audit, since a student can declare a biochemistry major before declaring a biology minor.

### expected_planner_output

- **Exact set of course units required, counted: 17.**
  - CHE 161, CHE 185, CHE 221, CHE 222, CHE 341, CHE 342 (6)
  - one of CHE 225 / 311 / 324 (1)
  - one additional 300-level CHE, excluding 308/309/372 (1)
  - BIO 161, BIO 185, BIO 221 (3)
  - one of BIO 314 / 336 (1)
  - one additional BIO from the ten-course list, distinct from the above (1)
  - BCH 412 (1)
  - MAT 121 (1)
  - one of PHY 161 / 162 (1)
  - one of PHY 185 / 186 (1)
- `catalogue_total`: "Total of 14 major courses, plus 3 cognates = 17." (p.65)
- `derived_total`: 14 major + 3 cognates = 17 units
- `total_matches`: **yes.** 6+1+1+3+1+1+1 = 14 major; 1+1+1 = 3 cognates; 17 total.
- `cognates` (required from outside the program's own prefix, and counted separately by the catalogue): MAT 121; PHY 161 or 162; PHY 185 or 186 — 3 units. Note that in substance the entire major sits outside the BCH prefix: 8 CHE units and 6 BIO units are counted by the catalogue as "major courses" even though only BCH 412 carries the BCH prefix. A planner keyed on prefix will mis-sort this major.
- `core_overlap` (only where the catalogue says so):
  - CHE 161 — "Partially satisfies SM Knowledge in the Hanover Core. Satisfies SL Knowledge in the Hanover Core. Partially satisfies the SM CCR. Satisfies the SL CCR." (p.73); also listed under SM/SL, p.39.
  - BIO 161 — "Partially satisfies SM Knowledge... Satisfies SL Knowledge... Satisfies QL Skills... Partially satisfies the SM CCR. Satisfies the SL CCR. Satisfies the QL ACE." (p.66); listed under SM/SL p.39 and QL p.51.
  - BIO 185 — same four designations as BIO 161 (p.66); listed under SM/SL p.39 and QL p.51.
  - MAT 121 — listed under SM/SL, p.39, and under QL, p.52.
  - PHY 161, PHY 162, PHY 185, PHY 186 — listed under SM/SL, p.40, and under QL, p.52.
  - If BIO 223 is chosen at line 6 — SM/SL, p.39.
  - If BIO 314 or BIO 335 is chosen — W2, p.46. If CHE 314 or CHE 323 is chosen at line 3 — "Satisfies W2 Skills in the Hanover Core" (pp.74-75) and W2 list, p.46. If CHE 344 is chosen — "Satisfies CP Skills in the Hanover Core" (p.74) and CP list, p.49.
  - The SM/SL slot requires "3 units in different disciplines, at least 1 SL" (p.38). BIO 161 and BIO 185 are one discipline, so the major supplies at most BIO + CHE + MAT/PHY = the full three disciplines. No PP, RP, LA, HS, WL, W1, S or HW slot is satisfied by any required course in this major.
- `free_electives`: **35 − 17 = 18**, stated as an **upper bound**. Every Hanover Core slot the major does not satisfy — LA (2), HS (2), PP (1), RP (1), WL (2), W1 (1), S (1), HW (1), plus the 0.5-unit First-Year Seminar (p.27) — consumes further units unless satisfied by a course that also counts elsewhere, so the realistic figure is substantially below 18. Double-counting with Core is undetermined from the catalogue text.
- `blocking_conditions`:
  - BCH 412: "Prerequisite: Four courses each in Chemistry and Biology, and senior standing." (p.65) — senior-year only.
  - CHE 185 prereq CHE 161 (p.73); CHE 221 prereq CHE 185 (p.74); CHE 222 prereq CHE 221 (p.74); CHE 341 prereqs CHE 222 **and BIO 185** (p.75); CHE 342 prereq CHE 341 (p.75). This is a five-term serial chain: 161 → 185 → 221 → 222 → 341 → 342, six terms deep. With two long terms a year, a student starting CHE 161 later than the fall of the sophomore year cannot finish CHE 342 before senior spring, and cannot finish it at all if CHE 341/342 are not offered every year.
  - BIO 185 prereq BIO 161 (p.66); BIO 221 prereq BIO 185, with CHE 161 as prerequisite **or co-requisite** (p.66).
  - BIO 161 "is open only to first-year students" (p.66) — a hard year-standing gate at the head of the biology chain. A student who declares biochemistry as a sophomore cannot enrol in BIO 161.
  - CHE 311 "Prerequisites: CHE 185, PHY 185, MAT 121... Offered alternate years." (p.74) — if chosen at line 2 or 3, both cognates must precede it and the year must match. CHE 312 same (p.74). PHY 185 is "Not open to students with prior credit in Phy 186" (p.151), so a student who takes PHY 186 for line 10 cannot then take PHY 185 and is shut out of CHE 311 and CHE 312. [G01]
  - CHE 225 prereq CHE 185 (p.74); CHE 324 prereq CHE 222 (p.75); CHE 325 prereq CHE 225 (p.75); CHE 344 prereq CHE 341 (p.74); CHE 345 prereq CHE 222 (p.75).
  - BIO 223 prereq "CHEM 161 and one of BIO 185 or KIP 161" (p.66) and "Not open to students with prior credit in BIO 333" (p.66). BIO 333 prereq BIO 221 and "Not open to students with prior credit in BIO 223" (p.68). These two are mutually exclusive in both directions.
  - BIO 313 prereq BIO 231 (p.67) and BIO 332 prereq BIO 231 (p.68) — BIO 231 is **not** required by this major, so choosing either at line 6 adds an unlisted 18th unit.
  - BIO 335 prereq "BIO 221 or BIO 231" (p.68) — satisfied by the major.
  - BIO 314, 326, 334, 336 prereq BIO 221 (pp.67-68); BIO 235 prereq BIO 185 (p.67).
  - College-wide: 2.0 minimum GPA "in their major courses, including all courses in the department of the major, and any required cognate courses"; no more than two D-range grades counted toward a major; at least 50 percent of major courses taken at Hanover (p.8).
  - Majors must be declared "no later than the Friday before Winter Term Break of the sophomore year" (p.8) — which collides with the BIO 161 first-year-only rule above.

### notes_for_reviewer

1. **The BIO 161 first-year-only rule is a trap that will make a planner give a wrong answer.** BIO 161 is required, and its description says "This class is open only to first-year students" (p.66), yet the college allows the major to be declared as late as the sophomore Winter Term Break (p.8). A planner that accepts a sophomore or junior declaring biochemistry and then schedules BIO 161 is producing an unexecutable plan. The catalogue does not state an exception, a petition route, or a substitute.
2. **CHE 372 is excluded by this major but is not described anywhere in the Chemistry section.** The exclusion names "308, 309, and 372" (p.65), but the Chemistry course list (pp.73-75) has no CHE 372. It does exist: "CHE 372 Communication in Chemistry" appears in the W2 Writing list on p.46. A planner built only from the Chemistry section's course descriptions will not know CHE 372 exists, and a planner built from the Core lists will not know it is barred from this major.
3. **The exclusion lists for the 300-level CHE elective differ between the biochemistry major (308, 309, 372 — p.65) and the chemistry major (307, 308, 309, 357 — p.73).** See Ambiguity A. Either this is intentional or one of the two is a drafting error; the catalogue gives no way to tell. A planner must not share one exclusion set between the two majors.
4. **Prefix mis-sorting.** Only one required course (BCH 412) carries the BCH prefix. Everything else is CHE, BIO, MAT or PHY. Any planner that counts "units in the major prefix" will report 1 of 14 and may refuse to certify the major.
5. **BIO 314 and BIO 336 appear in both biology elective lines** (p.65). Distinctness must be enforced or the planner will certify a 13-unit major as complete. The same applies to CHE 225/311/324 appearing at line 2 and the open 300-level slot at line 3.
6. **The dual-program bar is unusually broad** (p.65): it blocks a biochemistry major for anyone *minoring* in chemistry or biology, not just majoring. A planner that only checks declared majors will miss it. Note also the interaction with the college's uniqueness rule (p.12): "At least 7 courses for a major and 3 courses for a minor must be unique" — biochemistry shares 8 CHE and 6 BIO units with those two departments, so the bar and the uniqueness rule point the same way.
7. **Coverage check for the reviewer:** this section file also contains, as page-boundary spillover, the Asian Studies minor requirement text ("At least five course units... Total of 5 courses", p.64), the tail of the Art History major (ARTH 457, ARTH 471, p.64), the Astronomy course descriptions AST 165 and AST 166 (p.64, no declarable program stated), and the opening of the Biology major (p.65). Confirm that the Asian Studies minor is adjudicated in the asian-studies section and the Biology major in the biology section, so neither falls between the two files. Astronomy as given here has **no declarable program**: only two course descriptions appear, no major or minor requirement text, and "astronomy" appears in neither the majors list (pp.9-10) nor the minors list (pp.11-12).

---

## Program 2: Biochemistry minor

### name and type
- `name`: Biochemistry
- `type`: minor
- `pages`: 65

### verbatim
- p.65: "Minor: CHE 225; CHE 341; CHE 342; BIO 221; BIO 336; and one of BIO 314 or BIO 333."
- p.65: "Except for courses specifically required for the student's major, no more than one of these courses may be counted toward this minor and either a major or another minor."
- p.65: "Total of 6 minor courses."
- p.65: "Students interested in minoring in biochemistry are encouraged to major in biology or chemistry."

### requirements

1. `all of: CHE 225, CHE 341, CHE 342, BIO 221, BIO 336` — `unit_value`: 5 — `status`: exact (p.65)
2. `1 of: BIO 314, BIO 333` — `unit_value`: 1 — `status`: exact (p.65)
3. Double-counting cap, not a course: outside courses "specifically required for the student's major", at most one of these six may also count toward a major or another minor — `unit_value`: 0 — `status`: ambiguous (see Ambiguity D) (p.65)

### alternatives
**Line 2 (2 alternatives):**
1. BIO 314 Molecular Biology
2. BIO 333 Microbiology

No other requirement in this minor admits an alternative. No `open` element anywhere in this minor.

### ambiguities

**Ambiguity D — line 3, the double-counting cap (p.65).**
- Reading 1: the cap is a *ceiling on overlap* — of the six minor courses, at most one may do double duty with a major or another minor, except that courses "specifically required for the student's major" are exempt from the count and may overlap freely.
- Reading 2: the clause is self-cancelling for the students it is addressed to. The same paragraph says students minoring in biochemistry "are encouraged to major in biology or chemistry" (p.65). A chemistry major is already specifically required to take CHE 225, and a biology major specifically required to take BIO 221 — so for exactly the students the department recommends, most of the overlap falls into the exemption and the "no more than one" cap bites on almost nothing.
- **Judgement: Reading 1 is the rule as written, and Reading 2 is the correct description of its effect.** The deciding words are "Except for courses specifically required for the student's major" — an explicit carve-out, not a qualifier. The two readings do not conflict about what to compute; they conflict about whether the cap constrains anyone. A planner should implement Reading 1 and should expect the cap to be near-vacuous for chemistry and biology majors.
- A registrar would have to confirm: whether "specifically required for the student's major" means named-by-code in the major text (so CHE 225, a *choice* within the biochemistry and chemistry majors, may or may not qualify), or any course the major compels. This matters directly: CHE 225 is required outright by the chemistry major and minor (p.73) but is only one of three options in the biochemistry major (p.65).
- Note also the college-wide floor this cap sits on: p.12, "At least 7 courses for a major and 3 courses for a minor must be unique."

### expected_planner_output

- **Exact set of course units required, counted: 6.** CHE 225, CHE 341, CHE 342, BIO 221, BIO 336, and one of BIO 314 / BIO 333.
- `catalogue_total`: "Total of 6 minor courses." (p.65)
- `derived_total`: 5 + 1 = 6 units
- `total_matches`: **yes.**
- `cognates`: none stated. The catalogue names no cognate for this minor. **But** the six courses carry prerequisites that compel six further units the minor text does not mention — see `blocking_conditions`.
- `core_overlap` (only where the catalogue says so):
  - If BIO 314 is chosen — "Satisfies W2 Skills in the Hanover Core. Satisfies the W2 ACE." (p.67); W2 list, p.46.
  - CHE 225, CHE 341, CHE 342, BIO 221, BIO 336 and BIO 333 carry no stated Core designation in their descriptions (pp.66-68, 74-75) and appear in no Core list.
  - So at most one of the six units (BIO 314) can be made to serve a Core slot, and only the W2 slot.
- `free_electives`: **35 − 6 = 29**, stated as an **upper bound**, and in practice much lower: the prerequisite chain below forces at least 6 additional units (see below), bringing the realistic figure to 35 − 12 = 23 before any Core course is counted. Double-counting with Core is undetermined.
- `blocking_conditions`:
  - CHE 341 "Prerequisites: CHE 222 and BIO 185." (p.75) — CHE 222 prereq CHE 221 (p.74), CHE 221 prereq CHE 185 (p.74), CHE 185 prereq CHE 161 (p.73), BIO 185 prereq BIO 161 (p.66). The minor therefore silently compels **CHE 161, CHE 185, CHE 221, CHE 222, BIO 161, BIO 185 — six unlisted units.** The real cost of this 6-unit minor is 12 units.
  - BIO 161 "is open only to first-year students" (p.66) — the same first-year-only gate as the major, reached through BIO 185 → BIO 221 and through CHE 341's BIO 185 prerequisite. A student who decides on this minor after the first year cannot reach BIO 185 by the stated route.
  - CHE 342 prereq CHE 341 (p.75) — one term after 341.
  - CHE 225 prereq CHE 185 (p.74).
  - BIO 221 prereqs BIO 185, with CHE 161 prerequisite or co-requisite (p.66).
  - BIO 336 prereq BIO 221 (p.68); BIO 314 prereq BIO 221 (p.67); BIO 333 prereq BIO 221 (p.68).
  - BIO 333 "Not open to students with prior credit in BIO 223" (p.68) — bars the line-2 choice for a student who took BIO 223 earlier.
  - College-wide: minimum 2.00 cumulative GPA in the minor, "including all courses in the department of the minor and any required cognate courses"; at least 50 percent of minor courses at Hanover; "A student may not elect a minor in the discipline in which he or she is majoring" (p.12).

### notes_for_reviewer

1. **The stated 6-course total understates the minor by six units.** CHE 341's prerequisites (CHE 222 and BIO 185, p.75) pull in a six-course chain that the minor text never mentions. A planner that shows a student "6 courses to a biochemistry minor" is wrong by a factor of two. This is the single most consequential finding in the section.
2. **The same first-year-only gate on BIO 161 (p.66) blocks this minor as well**, by a longer route than in the major. A planner should refuse to offer this minor to anyone who has not taken BIO 161 or an equivalent, rather than offering it and failing later.
3. **BIO 223 / BIO 333 mutual exclusion** (pp.66, 68) narrows line 2 to BIO 314 for any student who took BIO 223 — common for pre-health and nursing students, for whom BIO 223 "is designed" (p.66).
4. **The department's own advice conflicts with the college's minor rule.** The catalogue says students minoring in biochemistry "are encouraged to major in biology or chemistry" (p.65), while p.12 says "A student may not elect a minor in the discipline in which he or she is majoring." These do not formally collide — biochemistry is a distinct discipline from both — but the overlap is so heavy (CHE 225/341/342 are 3 of the chemistry minor's 6 courses; BIO 221/336/314 are biology courses) that the p.12 uniqueness floor of 3 unique minor courses will bind. A planner must check uniqueness, not just completion.
5. **The biochemistry minor and the biochemistry major cannot be held together** and the catalogue never says so directly; it follows from p.12's bar on minoring in one's own major discipline. Worth an explicit rule in any planner.
6. **CHE 225 is the only course in the minor that is also only an *option* (not a requirement) in the major** (p.65). Any rule the planner writes about "specifically required for the student's major" must handle that asymmetry — see Ambiguity D.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| ARTH 457 | none printed | 1 unit (default, p.54) | 64 |
| ARTH 471 | none printed | 1 unit (default, p.54) | 64 |
| AST 165 | none printed | 1 unit (default, p.54) | 64 |
| AST 166 | none printed | 1 unit (default, p.54) | 64 |
| BIO 161 | This class is open only to first-year students. | 1 unit (default, p.54) | 66 |
| BIO 185 | Prerequisite: BIO 161. | 1 unit (default, p.54) | 66 |
| BIO 221 | Prerequisites: BIO 185. Prerequisite/co-requisite: CHE 161 or equivalent. | 1 unit (default, p.54) | 66 |
| BIO 223 | Prerequisite: CHEM 161 and one of BIO 185 or KIP 161. Not open to students with prior credit in BIO 333. | 1 unit (default, p.54) | 66 |
| BIO 231 | Prerequisite: BIO 185. | 1 unit (default, p.54) | 67 |
| BIO 235 | Prerequisite: BIO 185. | 1 unit (default, p.54) | 67 |
| BIO 313 | Prerequisite: BIO 231. | 1 unit (default, p.54) | 67 |
| BIO 314 | Prerequisite: BIO 221. | 1 unit (default, p.54) | 67 |
| BIO 326 | Prerequisite: BIO 221. | 1 unit (default, p.54) | 68 |
| BIO 332 | Prerequisite: BIO 231. | 1 unit (default, p.54) | 68 |
| BIO 333 | Prerequisite: 221. Not open to students with prior credit in BIO 223. | 1 unit (default, p.54) | 68 |
| BIO 334 | Prerequisite: BIO 221. | 1 unit (default, p.54) | 68 |
| BIO 335 | Prerequisites: BIO 221 or BIO 231. | 1 unit (default, p.54) | 68 |
| BIO 336 | Prerequisite: BIO 221. | 1 unit (default, p.54) | 68 |
| CHE 161 | none printed | 1 unit (default, p.54) | 73 |
| CHE 185 | Prerequisite: 161. | 1 unit (default, p.54) | 73 |
| CHE 221 | Prerequisite: Che 185. | 1 unit (default, p.54) | 74 |
| CHE 222 | Prerequisite: Che 221. | 1 unit (default, p.54) | 74 |
| CHE 225 | Prerequisite CHE 185. | 1 unit (default, p.54) | 74 |
| CHE 307 | none printed | 0.50 unit (stated) | 74 |
| CHE 308 | Prerequisite: permission of directing professor. This course may be repeated for credit. 0.25 unit. | 0.25 unit (stated) | 74 |
| CHE 309 | Prerequisite: permission of directing professor. This course may be repeated for credit. 0.50 unit. | 0.50 unit (stated) | 74 |
| CHE 311 | Prerequisites: CHE 185, PHY 185, MAT 121. Offered alternate years. | 1 unit (default, p.54) | 74 |
| CHE 312 | Prerequisites: CHE 185, PHY 185, MAT 121. Offered alternate years. | 1 unit (default, p.54) | 74 |
| CHE 314 | Prerequisite: CHE 222. | 1 unit (default, p.54) | 74 |
| CHE 323 | Prerequisite: CHE 222. | 1 unit (default, p.54) | 74 |
| CHE 324 | Prerequisite: CHE 222. | 1 unit (default, p.54) | 75 |
| CHE 325 | Prerequisite: 225. | 1 unit (default, p.54) | 75 |
| CHE 341 | Prerequisites: CHE 222 and BIO 185. | 1 unit (default, p.54) | 75 |
| CHE 342 | Prerequisite: 341. | 1 unit (default, p.54) | 75 |
| CHE 344 | Prerequisite CHE 341. | 1 unit (default, p.54) | 75 |
| CHE 345 | Prerequisite: CHE 222. | 1 unit (default, p.54) | 75 |
| CHE 357 | Prerequisite: Permission of the instructor. | 1 unit (default, p.54) | 75 |
| CHE 360 | none printed | 1 unit (default, p.54) | 75 |
| CHE 370 | none printed | 1 unit (Directed Study 370, p.54) | 75 |
| CHE 372 | no course entry in the 2026-27 catalogue | | |
| KIP 161 | none printed | 1 unit (default, p.54) | 134 |
| MAT 121 | Prerequisite: MAT 113, or placement at the Ready for Calculus level. | 1 unit (default, p.54) | 139 |
| PHY 161 | Prerequisite: MAT 101, MAT 113, MAT 121 (or above), placement at the Ready for Precalculus level or above, or concurrent enrollment in MAT 101. Not open to students with prior credit in Phy 162 or equivalent. | 1 unit (default, p.54) | 151 |
| PHY 162 | Prerequisite: MAT121 (or above) or concurrent enrollment in MAT 121. Not open to students with prior credit in Phy 161 or equivalent. | 1 unit (default, p.54) | 151 |
| PHY 185 | Prerequisite: 161 or 162. Not open to students with prior credit in Phy 186 or equivalent. | 1 unit (default, p.54) | 151 |
| PHY 186 | Prerequisites: 161 or 162; Not open to students with prior credit in PHY 185 or equivalent. | 1 unit (default, p.54) | 152 |
