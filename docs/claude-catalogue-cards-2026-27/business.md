# Business — derived requirements (catalogue pages 68-73)

Source file: `/home/claude/review/sections/business.txt`. All page citations are the nearest preceding `[[CATALOG PAGE n]]` marker.

**Programs found in this section: 8** — seven separately-named major tracks (Business; Analytics; Finance; International Business; Management; Marketing; Technology & Design Management) and one minor. An eighth candidate, the "accounting pathway", is named but carries no requirement text: see the final entry.

Scope note: the section file opens mid-page on p.68 with the tail of the Biology course list and closes on p.73 with the opening of Chemistry. Neither is adjudicated here.

### Shared facts used throughout

**The seven-item common spine.** Six of the seven tracks share an identical opening. Stated once here and referenced below as `SPINE`:
- `all of: BUSN 211, BUSN 215, BUSN 325, BUSN 327, BUSN 411` — 5 units
- `1 of: BUSN 335, BUSN 352` — 1 unit
- `1 of: BUSN 357, BUSN 323, BUSN 326, BUSN 329, BUSN 351` — 1 unit (the catalogue writes this as "357 or one of 323, 326, 329, or 351")
- `all of: ECO 113, ECO 114` — 2 units
- `1 of: MAT 217, MAT 327, ECO 257, PSY 217` — 1 unit (the statistics slot)
Total `SPINE` = 10 units. The Marketing track departs from it (requires both 335 and 352) and the Analytics track departs from it (drops MAT 327 from the statistics slot). Both departures are flagged in their own entries.

**The BUSN course inventory (pp.69-72).** 211 Management Concepts (p.69); 212 Ethics and Commerce (p.70); 215 Business Law and Ethics (p.70); 216 Introduction to Sports Management (p.70); 225 Patents and Intellectual Property (p.70); 257 Micro-Internship, 0.50 unit (p.70); 260 Special Topics (p.70); 305 Student-Managed Investment Fund, 0.50 unit (p.70); 307 Directed Study (p.70); 319 Organizational Communication (p.70); 320 Sports Marketing (p.70); 321 Marketing and Promotions (p.71); 322 Professional Selling (p.71); 323 Investments (p.71); 325 Financial Accounting (p.71); 326 Managerial Accounting (p.71); 327 Financial Management (p.71); 328 Managing Not-for-Profit Org. (p.71); 329 Personal Financial Management (p.71); 331 Human Resource Management (p.71); 332 Facilities Management (p.72); 333 Entrepreneurship (p.72); 335 Strategic Marketing Management (p.72); 351 Business Analytics (p.72); 352 Marketing and Promotions (p.72); 357 Project-Based Internship (p.72); 360 Special Topics (p.72); 370 Directed Study (p.72); 411 Business Strategy (p.72).

**`BUSN_ELECTIVE_POOL`** — the pool for any line reading "one additional BUSN elective" / "one additional business program elective". Every member, from the inventory above, minus courses already consumed by the track in question, and minus BUSN 257, which "Does not count toward the major or minor" (p.70): 212, 216, 225, 260, 305 (0.50 unit — "A full unit is required to fulfill a Business Program elective requirement", p.70, so two enrolments), 307 (0.50 unit, p.54; "A full unit is required to fulfill a Business Program elective requirement", p.70, so BUSN 307 alone does not fill the elective) [G06], 319, 320, 321, 322, 323, 326, 328, 329, 331, 332, 333, 335, 351, 352, 357, 360, 370, plus `open` (Special Topics 260/360 content varies by year, p.54).

---

## Program 1: Business (general track)

### name and type
- `name`: Business
- `type`: major-BA (the catalogue states no BS option; by p.10, "If a major listed in the Catalog does not mention a Bachelor of Science option, the default is that the major leads to a Bachelor of Arts degree")
- `pages`: 68-73 (requirement text p.69)

### verbatim
- p.69: "Business. 211; 215; 325; 327; 335 or 352; 357 or one of 323, 326, 329, or 351; 411; one additional BUSN elective; ECO 113; ECO 114; one of MAT 217, MAT 327, ECO 257, or PSY 217. Total of 11 units."
- p.68-69: "The major offers concentrations in finance, marketing, management, analytics, technology & design, and international business."
- p.69: "Business Majors meeting the program's GPA requirement (3.0 career GPA by the end of the fall term of the junior year) are eligible to complete a paid, project-based internship."

### requirements

1. `all of: BUSN 211, BUSN 215, BUSN 325, BUSN 327, BUSN 411` — `unit_value`: 5 — `status`: exact (p.69)
2. `1 of: BUSN 335, BUSN 352` — `unit_value`: 1 — `status`: exact (p.69)
3. `1 of: BUSN 357, BUSN 323, BUSN 326, BUSN 329, BUSN 351` — `unit_value`: 1 — `status`: external if BUSN 357 is chosen (GPA gate, see Ambiguity A); exact otherwise (p.69)
4. `1 units from BUSN` — one additional BUSN elective, any course in `BUSN_ELECTIVE_POOL` not already counted — `unit_value`: 1 — `status`: ambiguous (see Ambiguity B) (p.69)
5. `all of: ECO 113, ECO 114` — `unit_value`: 2 — `status`: exact (p.69)
6. `1 of: MAT 217, MAT 327, ECO 257, PSY 217` — `unit_value`: 1 — `status`: exact (p.69)

### alternatives

**Line 2 (2 alternatives):** BUSN 335 Strategic Marketing Management; BUSN 352 Marketing and Promotions.

**Line 3 (5 alternatives, fully expanded):**
1. BUSN 357 Project-Based Internship
2. BUSN 323 Investments
3. BUSN 326 Managerial Accounting
4. BUSN 329 Personal Financial Management
5. BUSN 351 Business Analytics

**Line 4 (every member of `BUSN_ELECTIVE_POOL`, fully expanded):** BUSN 212, 216, 225, 260, 305 (two 0.50-unit enrolments), 307 (0.50 unit, p.54; "A full unit is required to fulfill a Business Program elective requirement", p.70, so BUSN 307 alone does not fill the elective) [G06], 319, 320, 321, 322, 323, 326, 328, 329, 331, 332, 333, 351, 352, 357, 360, 370; plus whichever of 335/352 was not used at line 2; plus whichever of 323/326/329/351/357 were not used at line 3; plus `open` (Special Topics offerings vary, p.54). **Barred: BUSN 257** — "Does not count toward the major or minor" (p.70).

**Line 6 (4 alternatives):** MAT 217 Applied Statistics; MAT 327; ECO 257; PSY 217.

### ambiguities

**Ambiguity A — the internship GPA threshold is stated twice, with two different numbers (pp.69, 72).**
- Reading 1: the gate is 3.0. The program prose says "Business Majors meeting the program's GPA requirement (3.0 career GPA by the end of the fall term of the junior year) are eligible to complete a paid, project-based internship" (p.69).
- Reading 2: the gate is 2.50. BUSN 357's own description says "Prerequisite: 2.50 GPA or higher career GPA at the end of the fall term of a Business Scholar's junior year" (p.72).
- **Judgement: the two statements are not reconcilable as written, and a planner must not pick one silently.** The most defensible synthesis is that 2.50 is the prerequisite for *enrolling* in BUSN 357 and 3.0 is the threshold for the *paid* internship — the deciding words are "are eligible to complete a **paid**, project-based internship" (p.69), which qualifies the 3.0 figure to paid placements, where the course prerequisite (p.72) is unqualified. On that reading both are true and neither is wrong. But the catalogue never says the internship comes in paid and unpaid forms, so this is an inference, not a reading of the text.
- A registrar would have to confirm: whether a student with a career GPA between 2.50 and 2.99 at the end of junior fall may enrol in BUSN 357 at all. This matters for every one of the seven tracks, because BUSN 357 is in line 3 of all of them and is *required outright* in the Sports and Media track.

**Ambiguity B — line 4, what "one additional BUSN elective" excludes (p.69).**
- Reading 1: any BUSN course not already counted toward this major, including 0.50-unit and directed-study courses, subject only to the explicit bar on BUSN 257 (p.70).
- Reading 2: "elective" means a regular upper-level classroom course, excluding directed study (307, 370) and internship (357) by convention, as the science departments spell out explicitly in their own major texts (e.g. Chemistry, p.73: "not including 307, 308, 309, or 357").
- **Judgement: Reading 1 is correct as written.** The deciding words are the single explicit exclusion the Business Program chose to write — BUSN 257's "Does not count toward the major or minor" (p.70). The program knows how to bar a course from the major and did so once. No other bar appears. A planner should not import the chemistry convention. But a 0.50-unit course cannot fill the elective by itself: "A full unit is required to fulfill a Business Program elective requirement" (p.70), and BUSN 307 is a 1/2-unit Directed Study (p.54), so BUSN 307 alone is short of the elective. [G06]
- A registrar would have to confirm: whether BUSN 370 (one unit) is accepted as the additional elective (BUSN 307 at 0.50 unit cannot be, by itself [G06]), and whether BUSN 305 may be double-enrolled to make the required full unit (p.70 says "A full unit is required to fulfill a Business Program elective requirement" and "May be repeated once for credit", which together permit exactly one full unit from 305).

**Ambiguity C — whether the general Business track is a separate declarable program from the six concentrations (pp.68-69).**
- Reading 1: seven declarable programs. The prose says "The major offers concentrations in finance, marketing, management, analytics, technology & design, and international business" (pp.68-69) and the requirement block is headed "Major Tracks:" with seven named, separately-costed lists (p.69).
- Reading 2: one major with six optional concentrations layered on it, so a student declares "Business" and then adds a concentration.
- **Judgement: Reading 1 for planning purposes.** The deciding words are "Major Tracks:" followed by seven complete requirement lists each ending in its own "Total of N units" — each list is self-contained and the totals differ (11 vs 13). A concentration that changed only a label would not restate the whole major. But note the prose uses "concentrations" and the requirement block uses "tracks" for the same six things, and the first list is headed simply "Business."
- A registrar would have to confirm what appears on the transcript and the degree audit: "Business" with a concentration noted, or "Business: Finance" as the program name. This determines whether a planner shows one program or seven.

### expected_planner_output

- **Exact set of course units required, counted: 11.** BUSN 211, 215, 325, 327, 411; one of 335/352; one of 357/323/326/329/351; one additional BUSN elective; ECO 113; ECO 114; one statistics course.
- `catalogue_total`: "Total of 11 units." (p.69)
- `derived_total`: 5 + 1 + 1 + 1 + 2 + 1 = 11 units.
- `total_matches`: **yes.**
- `cognates`: the catalogue does not use the word "cognate" for this major, but three required units sit outside the BUSN prefix and must be listed separately: **ECO 113, ECO 114, and the statistics course** (MAT 217 / MAT 327 / ECO 257 / PSY 217). That is 3 of 11 units, or 4 if the statistics slot and one of ECO 113/114 are counted together. Unlike the science majors the catalogue folds these into the stated total rather than adding them on top — "Total of 11 units" already includes them. A planner must not add them again.
- `core_overlap` (only where the catalogue says so):
  - ECO 113 and ECO 114 — both appear in the HS Knowledge list, p.34.
  - MAT 217 — SM/SL list p.39 and QL list p.52. MAT 327, ECO 257 and PSY 217 appear in no Core list and have no description in this section.
  - If BUSN 212 is taken as the additional elective — "Satisfies PP Knowledge in the Hanover Core. Satisfies PP CCR." (p.70); PP list, p.36.
  - If BUSN 225 is taken — "Satisfies W2 Skills in the Hanover Core. Satisfies the W2 ACE." (p.70); W2 list, p.46.
  - **BUSN 211, 215, 325, 327, 335, 352, 351, 411 carry no Core designation of any kind** (pp.69-72) and appear in no Core list. The core of this major does no Core work at all.
  - So the general track closes out, at most: HS (both units, via ECO 113 + ECO 114 — but note the HS slot requires "2 units in different disciplines" (p.33) and both are ECO, so **only one counts**), one SM/SL unit and QL (via MAT 217), and optionally PP or W2 via the elective.
- `free_electives`: **35 − 11 = 24**, stated as an **upper bound**. Because the major satisfies so few Core slots — realistically one HS unit, one SM/SL unit and QL — the remaining Core load is heavy: LA (2), HS (1 more, different discipline), PP (1), RP (1), SM/SL (2 more, different disciplines, at least 1 SL), WL (2), W1 (1), W2 (1), S (1), CP (1), HW (1), plus the 0.5-unit First-Year Seminar (p.27) — up to 14.5 further units. Realistic free electives: **about 9.5**. Double-counting with Core is undetermined from the catalogue text.
- `blocking_conditions`:
  - BUSN 211 "Prerequisite: Sophomore standing or above." (p.69) — the major's first course cannot be taken in the first year, which compresses everything downstream into three years.
  - BUSN 215 "Prerequisite: Sophomore standing or above." (p.70).
  - BUSN 325 prereq BUSN 211 (p.71); BUSN 327 prereq BUSN 325 (p.71); **BUSN 411 "Prerequisite: BUSN 327 and senior standing" (p.72)**. Chain: 211 (sophomore+) → 325 → 327 → 411 (senior). Four terms minimum, and the first cannot start before sophomore year — so a student who has not taken BUSN 211 by the fall of the sophomore year is already at risk.
  - BUSN 335 prereq BUSN 211 (p.72); BUSN 352 prereq "COM 212 or BUSN 211" (p.72).
  - BUSN 326 prereq BUSN 325 (p.71). BUSN 351 prereq "One course in statistics (MAT 217, MAT 327, or ECO 257)" (p.72) — note PSY 217 is omitted from 351's prerequisite list although it is accepted at line 6; a student who satisfies line 6 with PSY 217 cannot then take BUSN 351 at line 3.
  - BUSN 357 — GPA gate, see Ambiguity A; stated as 2.50 at p.72 and 3.0 at p.69, measured "at the end of the fall term of... junior year", i.e. the internship can only be taken in the winter or spring of junior year or later.
  - BUSN 328 "Offered in Spring Term." (p.71) — the only stated term restriction.
  - BUSN 352 "Not open to students with credit in BUSN 321." (p.72) — and BUSN 321 and BUSN 352 have word-for-word identical course descriptions (pp.71, 72).
  - BUSN 320 prereq BUSN 211 (p.70-71); BUSN 321 prereq BUSN 211 (p.71); BUSN 322 prereq BUSN 211 (p.71); BUSN 332 prereq BUSN 211 (p.72); BUSN 333 prereq BUSN 211 (p.72); BUSN 216 prereq BUSN 211 (p.70).
  - No culminating experience is labelled as such anywhere in the Business section. BUSN 411 is described as "An integrated capstone course" (p.72) and is the only candidate. College rule, p.8: "All majors must, during their senior year, complete a senior culminating experience." A planner should treat BUSN 411 as the culminating experience and flag that the catalogue never says so in the Business section.
  - College-wide: 2.0 minimum GPA in major courses including cognates; no more than two D-range grades counted toward the major; at least 50 percent of major courses at Hanover (p.8).

### notes_for_reviewer

1. **The internship GPA is 2.50 in one place and 3.0 in another** (pp.69, 72). See Ambiguity A. This is a live contradiction that affects all seven tracks and will make a planner give a wrong eligibility answer to a student with a 2.7.
2. **BUSN 321 and BUSN 352 have identical descriptions** (pp.71, 72) — same title "Marketing and Promotions", same text — and 352 is "Not open to students with credit in BUSN 321" (p.72). The Marketing track requires 352 outright. A student who took 321 earlier is locked out of the Marketing track with no stated substitute. A planner must treat 321 as a disqualifier for Marketing, which the track text nowhere says.
3. **BUSN 351's prerequisite list omits PSY 217** (p.72) although PSY 217 satisfies the statistics slot in six of the seven tracks (p.69). A student who uses PSY 217 for statistics and then tries to use BUSN 351 at line 3, or in the Analytics track's choose-three, will be blocked. This is a real planning failure mode.
4. **No course in the Business section is labelled a culminating experience**, though p.8 requires one for every major. BUSN 411 is the only capstone-shaped course (p.72). A planner that looks for an explicit culminating-experience label in this section will find none and may report the major as incomplete.
5. **Double-count traps between line 3 and the choose-three lists.** BUSN 323 and BUSN 351 appear both in the line-3 alternatives of every track and in the choose-three elective lists of the Finance and Management tracks (p.69). A planner must enforce distinctness or it will certify a 12-unit track as 13.
6. **ECO 113 and ECO 114 are both HS courses in the same discipline** (p.34), and HS requires "2 units in different disciplines" (p.33). A planner that credits both to HS will overstate Core progress by one unit, for every track.
7. **BUSN 257 is explicitly worthless to both the major and the minor** (p.70) yet is a 0.50-unit graded-Pass/Fail course "May be repeated one time for credit". A planner should show it as career-development credit toward the 35-unit graduation total only.
8. **BUSN 305 is 0.50 unit and needs two enrolments to count as one elective** (p.70). Any planner counting courses rather than units will mis-handle it, as it will BUSN 257.
9. **"An accounting pathway is also available to Business Majors"** (pp.68-69) — named, never specified. See the final entry in this file.

---

## Program 2: Business: Analytics Track

### name and type
- `name`: Business: Analytics Track
- `type`: track (within the Business major; declarable per Ambiguity C)
- `pages`: 69

### verbatim
- p.69: "Business: Analytics Track. 211; 215; 325; 327; 335 or 352; 357 or one of 323, 326, 329, or 351; 411; one of MAT 217, ECO 257, or PSY 217; ECO 113; ECO 114; plus three of the following: 351, DSCI 110, MAT 327, or CS 229. Total of 13 units."

### requirements

1. `all of: BUSN 211, BUSN 215, BUSN 325, BUSN 327, BUSN 411` — `unit_value`: 5 — `status`: exact (p.69)
2. `1 of: BUSN 335, BUSN 352` — `unit_value`: 1 — `status`: exact (p.69)
3. `1 of: BUSN 357, BUSN 323, BUSN 326, BUSN 329, BUSN 351` — `unit_value`: 1 — `status`: external if 357 chosen (Ambiguity A); exact otherwise (p.69)
4. `1 of: MAT 217, ECO 257, PSY 217` — the statistics slot, **with MAT 327 omitted** — `unit_value`: 1 — `status`: ambiguous (see Ambiguity D) (p.69)
5. `all of: ECO 113, ECO 114` — `unit_value`: 2 — `status`: exact (p.69)
6. `3 of: BUSN 351, DSCI 110, MAT 327, CS 229` — three from a four-item list — `unit_value`: 3 — `status`: ambiguous (see Ambiguity E) (p.69)

Note: **this track has no "one additional BUSN elective" line.** The general track has one; none of the six concentration tracks does.

### alternatives

**Line 2 (2):** BUSN 335; BUSN 352.
**Line 3 (5):** BUSN 357; BUSN 323; BUSN 326; BUSN 329; BUSN 351.
**Line 4 (3):** MAT 217 Applied Statistics; ECO 257; PSY 217. **MAT 327 is not an alternative here**, unlike in the other six programs.
**Line 6 — three of four, so four distinct combinations, fully expanded:**
1. BUSN 351 + DSCI 110 + MAT 327
2. BUSN 351 + DSCI 110 + CS 229
3. BUSN 351 + MAT 327 + CS 229
4. DSCI 110 + MAT 327 + CS 229
   - No `open` element: closed list of four.

### ambiguities

**Ambiguity D — line 4, why MAT 327 is missing from the Analytics statistics slot (p.69).**
- Reading 1: deliberate. MAT 327 appears in this track's choose-three list at line 6, so removing it from line 4 prevents one course satisfying two requirements.
- Reading 2: a transcription slip. The other six programs all read "one of MAT 217, MAT 327, ECO 257, or PSY 217"; only Analytics reads "one of MAT 217, ECO 257, or PSY 217".
- **Judgement: Reading 1.** The deciding fact is that MAT 327 is the only one of the four statistics courses that also appears at line 6 of this same track — "plus three of the following: 351, DSCI 110, **MAT 327**, or CS 229". Removing exactly the overlapping item, and only in the track where the overlap exists, is a coherent anti-double-count edit, not a random omission. The same editorial hand did **not** remove BUSN 351 from line 3 even though 351 also appears at line 6, which cuts against Reading 1 — so this is not airtight.
- A registrar would have to confirm: whether a student may use MAT 327 as the statistics course in the Analytics track, and separately whether BUSN 351 may be used at both line 3 and line 6 (the text does not forbid it, and the 13-unit total requires that it not be).

**Ambiguity E — line 6 and line 3 both admit BUSN 351 (p.69).**
- Reading 1: BUSN 351 may be used once only; if used at line 3, the student picks the other three (combination 4) at line 6, which is forced.
- Reading 2: BUSN 351 counts twice, so a student taking 351, DSCI 110 and MAT 327 satisfies both lines with three courses.
- **Judgement: Reading 1.** The deciding evidence is the stated total: "Total of 13 units" (p.69). Reading 2 yields 12. Note the consequence a planner must surface: **a student who chooses BUSN 351 at line 3 has no choice at line 6** — the only remaining combination is DSCI 110 + MAT 327 + CS 229.
- A registrar would have to confirm nothing; the total settles it. But the forced-choice consequence is not stated in the catalogue and a planner should state it.

Ambiguity A (internship GPA) and Ambiguity C (track vs concentration) apply to this program as stated under Program 1.

### expected_planner_output

- **Exact set of course units required, counted: 13.**
- `catalogue_total`: "Total of 13 units." (p.69)
- `derived_total`: 5 + 1 + 1 + 1 + 2 + 3 = 13 units.
- `total_matches`: **yes.**
- `cognates` (outside the BUSN prefix): ECO 113, ECO 114, the statistics course (MAT 217 / ECO 257 / PSY 217), and two or three of DSCI 110, MAT 327, CS 229 — so **5 to 6 of the 13 units sit outside the Business Program**, the highest proportion of any track. All are inside the stated 13-unit total, not added to it.
- `core_overlap` (only where the catalogue says so):
  - ECO 113, ECO 114 — HS list, p.34 (same discipline; only one counts toward HS's "2 units in different disciplines", p.33).
  - MAT 217 — SM/SL list p.39, QL list p.52.
  - DSCI 110 — SM/SL list p.38 and QL list p.51.
  - CS 229 — appears in no Core list and has no description in the assigned text (CS 220 and CS 223 are in the SM/SL list, p.38; CS 229 is not).
  - MAT 327, ECO 257, PSY 217 — no Core listing.
  - BUSN 211, 215, 325, 327, 335, 352, 351, 411 — no Core designation (pp.69-72).
  - This track can therefore close out SM/SL more fully than the others: DSCI 110 (one discipline) plus MAT 217 (a second) plus one HS unit and QL.
- `free_electives`: **35 − 13 = 22**, stated as an **upper bound**; realistically about **8**, after LA (2), one further HS unit in a different discipline, PP (1), RP (1), one further SM/SL unit with at least 1 SL, WL (2), W1 (1), W2 (1), S (1), CP (1), HW (1) and the 0.5-unit First-Year Seminar. Double-counting with Core undetermined.
- `blocking_conditions`: all Program 1 blocking conditions apply (BUSN 211/215 sophomore standing, p.69-70; 325 → 327 → 411 chain with senior standing on 411, pp.71-72; BUSN 328 spring only, p.71; BUSN 352 barred to students with BUSN 321 credit, p.72; internship GPA gate, pp.69/72). Added here:
  - BUSN 351 "Prerequisites: One course in statistics (MAT 217, MAT 327, or ECO 257)" (p.72) — so a student who satisfies line 4 with **PSY 217** cannot take BUSN 351 at line 3 or line 6 without first taking another statistics course. In a track where BUSN 351 is one of only four line-6 options, choosing PSY 217 at line 4 forces combination 4 (DSCI 110 + MAT 327 + CS 229) and removes BUSN 351 from line 3 as well.
  - DSCI 110, MAT 327 and CS 229 prerequisites are not stated in the assigned section text.

### notes_for_reviewer

1. **MAT 327 is silently dropped from the Analytics statistics slot** (p.69). See Ambiguity D. A planner that reuses one statistics list across all seven tracks will wrongly accept MAT 327 here.
2. **Choosing BUSN 351 at line 3 forces the line-6 combination** (p.69). See Ambiguity E. Not stated in the catalogue; a planner should state it.
3. **PSY 217 at line 4 forecloses BUSN 351 everywhere in this track** (pp.69, 72). This is the sharpest instance of the PSY 217 problem flagged under Program 1 note 3.
4. **CS 229 cannot be verified from the assigned text.** It appears nowhere but in this one line (p.69) and in the Biology BS cognate pairs (p.66). CS 112, CS 220, CS 223 and CS 263 are confirmed to exist via the Core lists (pp.38, 46-47); CS 229 is not.
5. **No "additional BUSN elective" line in any concentration track** (p.69), only in the general Business track. A planner that derives the tracks by adding electives to the general track will over-count by one unit.

---

## Program 3: Business: Finance

### name and type
- `name`: Business: Finance
- `type`: track
- `pages`: 69

### verbatim
- p.69: "Business: Finance. 211; 215; 325; 327; 335 or 352; 357 or one of 323, 326, 329, or 351; 411; ECO 113; ECO 114; one of MAT 217, MAT 327, ECO 257, or PSY 217; plus three of the following, at least one of which must be from a discipline outside the Business Program: 323, 351, ECO 234, ECO 321, or ECO 333. Total of 13 units."

### requirements

1-5. `SPINE` as defined at the head of this file — `unit_value`: 10 — `status`: exact, except the line-3 internship option which is `external` (p.69)
6. `3 of: BUSN 323, BUSN 351, ECO 234, ECO 321, ECO 333`, **at least one of which must be from a discipline outside the Business Program** — `unit_value`: 3 — `status`: ambiguous (see Ambiguity F) (p.69)

### alternatives

`SPINE` alternatives as listed under Program 1 (line 2: 2 alternatives; line 3: 5 alternatives; statistics slot: 4 alternatives).

**Line 6 — three of five, with an outside-discipline constraint. All ten raw combinations, with validity marked:**
1. BUSN 323 + BUSN 351 + ECO 234 — valid (ECO 234 is outside)
2. BUSN 323 + BUSN 351 + ECO 321 — valid
3. BUSN 323 + BUSN 351 + ECO 333 — valid
4. BUSN 323 + ECO 234 + ECO 321 — valid
5. BUSN 323 + ECO 234 + ECO 333 — valid
6. BUSN 323 + ECO 321 + ECO 333 — valid
7. BUSN 351 + ECO 234 + ECO 321 — valid
8. BUSN 351 + ECO 234 + ECO 333 — valid
9. BUSN 351 + ECO 321 + ECO 333 — valid
10. **BUSN 323 + BUSN 351 + (nothing else available)** — the only all-inside combination would need three BUSN courses, and the list contains only two, so the outside-discipline constraint is **automatically satisfied by the list's own composition**. It constrains nothing.
   - No `open` element: closed list of five.
   - Distinctness constraint: BUSN 323 and BUSN 351 also appear at line 3 of the `SPINE`. If either is used at line 3 it cannot be reused here, which removes it from the line-6 pool and narrows the ten combinations accordingly.

### ambiguities

**Ambiguity F — line 6, "at least one of which must be from a discipline outside the Business Program" (p.69).**
- Reading 1: the clause is a live constraint that a planner must check.
- Reading 2: the clause is inert here, because the five-item list contains only two Business Program courses (323, 351) and any selection of three must therefore include at least one ECO course.
- **Judgement: Reading 2 is arithmetically correct, Reading 1 is how it is written.** The deciding fact is the list's composition: "323, 351, ECO 234, ECO 321, or ECO 333" — two inside, three outside, choose three. There is no way to violate the constraint. A planner may implement the check, but it will never fire in this track. (Contrast the Management track, where the constraint *does* bite — and the Marketing track, where it bites hardest.)
- A registrar would have to confirm nothing in this track. The clause matters only because it is copied into Management and Marketing, where it does constrain, and because of the COM 319 problem flagged there.

Ambiguities A (internship GPA), B (not applicable — no additional-elective line) and C (track vs concentration) apply as stated under Program 1.

### expected_planner_output

- **Exact set of course units required, counted: 13.**
- `catalogue_total`: "Total of 13 units." (p.69)
- `derived_total`: 10 (`SPINE`) + 3 = 13 units.
- `total_matches`: **yes.**
- `cognates` (outside BUSN): ECO 113, ECO 114, the statistics course, and two or three of ECO 234 / ECO 321 / ECO 333 — **5 to 6 of 13 units**, all inside the stated total.
- `core_overlap` (only where the catalogue says so):
  - ECO 113, ECO 114 — HS list, p.34 (same discipline; only one counts toward HS, p.33).
  - ECO 234 Rational Choices — SM/SL list p.39 **and** QL list p.52. This is the only line-6 option with a stated Core value.
  - ECO 321, ECO 333 — no Core listing; no description in the assigned text.
  - MAT 217 — SM/SL p.39, QL p.52.
  - No BUSN course required by this track carries a Core designation (pp.69-72).
- `free_electives`: **35 − 13 = 22**, **upper bound**; realistically about **8**. Double-counting with Core undetermined.
- `blocking_conditions`: all Program 1 blocking conditions (BUSN 211/215 sophomore standing; 325 → 327 → 411 with senior standing; internship GPA contradiction; BUSN 352/321 exclusion; BUSN 328 spring only). Added here:
  - BUSN 323 Investments — **no prerequisite stated** (p.71), unusually for a 300-level finance course.
  - BUSN 351 prereq "One course in statistics (MAT 217, MAT 327, or ECO 257)" (p.72) — PSY 217 does not satisfy it. See Program 1 note 3.
  - BUSN 305 Student-Managed Investment Fund: "Prior completion of BUSN 323 is strongly recommended" (p.70) — a recommendation, not a prerequisite, and 305 is not required by this track.
  - ECO 234, ECO 321, ECO 333 prerequisites are not stated in the assigned section text.

### notes_for_reviewer

1. **The "outside the Business Program" constraint cannot fire in this track** (p.69). See Ambiguity F. Harmless, but a planner that reports it to a student as a live requirement is misinforming them.
2. **BUSN 323 and BUSN 351 appear at both line 3 and line 6** (p.69). Distinctness must be enforced; otherwise an 11-unit plan reads as 13.
3. **ECO 234 is the only line-6 option that does Core work** (SM/SL p.39, QL p.52). Worth surfacing to a student choosing among the five.
4. **ECO 321 and ECO 333 cannot be verified from the assigned text** — neither appears in any Core list nor in any description in this section. ECO 333 also appears in the International Business list (p.69).

---

## Program 4: International Business

### name and type
- `name`: International Business
- `type`: track
- `pages`: 69

Naming note: this is the only one of the six concentrations whose heading omits the "Business:" prefix — the catalogue writes "International Business." (p.69) where the others read "Business: Finance.", "Business: Management." and so on. The intro prose lists the concentration as "international business" (pp.68-69).

### verbatim
- p.69: "International Business. 211; 215; 325; 327; 335 or 352; 357 or one of 323, 326, 329, or 351; 411; ECO 113; ECO 114; one of MAT 217, MAT 327, ECO 257, or PSY 217; plus three of the following courses: ANTH 222, ANTH 334, ECO 333, HIS 264, INS 161, PLS 217, PLS 218, PLS 231, or PLS 335. A modern language double-major or minor is strongly recommended. Total of 13 units."

### requirements

1-5. `SPINE` — `unit_value`: 10 — `status`: exact, line-3 internship option `external` (p.69)
6. `3 of: ANTH 222, ANTH 334, ECO 333, HIS 264, INS 161, PLS 217, PLS 218, PLS 231, PLS 335` — `unit_value`: 3 — `status`: exact (p.69)
7. Recommendation, not a requirement: "A modern language double-major or minor is strongly recommended" — `unit_value`: 0 — `status`: exact as a recommendation (p.69)

### alternatives

`SPINE` alternatives as under Program 1.

**Line 6 — three of nine. All nine named alternatives:**
1. ANTH 222 World Ethnographies
2. ANTH 334 International Development
3. ECO 333 (International Trade & Finance)
4. HIS 264
5. INS 161
6. PLS 217
7. PLS 218
8. PLS 231
9. PLS 335
   - This is a closed list of nine; choosing three gives 84 combinations, all valid — the catalogue imposes no outside-discipline or sub-list constraint here, and every one of the nine is already outside the Business Program.
   - No `open` element.

**Line 7 — the recommended companion program (open):** "a modern language double-major or minor". The catalogue's minors list (pp.11-12) names French, German, German studies, Greek, Latin and Spanish; its majors list (pp.9-10) names French, German, German studies, Latin and Spanish. "Modern language" would exclude Greek and Latin. Type `open` — the catalogue neither enumerates nor requires.

### ambiguities

No requirement in this track is ambiguous on its own terms. The track inherits Ambiguity A (internship GPA, pp.69/72) and Ambiguity C (track vs concentration, pp.68-69) as stated under Program 1.

One matter adjacent to ambiguity, recorded for completeness: **the heading has no "Business:" prefix** (p.69), which raises the question of whether the transcript reads "International Business" or "Business: International Business". That is a naming question for the registrar, not a requirement ambiguity — the requirement list is unambiguous.

### expected_planner_output

- **Exact set of course units required, counted: 13.**
- `catalogue_total`: "Total of 13 units." (p.69)
- `derived_total`: 10 + 3 = 13 units.
- `total_matches`: **yes.**
- `cognates` (outside BUSN): ECO 113, ECO 114, the statistics course, and **all three** line-6 courses — **6 of 13 units**, all inside the stated total. This track pushes nearly half the major outside the Business Program.
- `core_overlap` (only where the catalogue says so):
  - ECO 113, ECO 114 — HS list, p.34 (same discipline; one counts).
  - ANTH 222 World Ethnographies — LA list, p.29 (listed under Anthropology).
  - ANTH 334 International Development — HS list, p.33.
  - MAT 217 — SM/SL p.39, QL p.52.
  - ECO 333, HIS 264, INS 161, PLS 217, PLS 218, PLS 231, PLS 335 — none appears in any Core list and none has a description in the assigned text.
  - If ANTH 222 and ANTH 334 are both chosen, the student gains one LA unit and one HS unit in a discipline (ANTH) different from ECO — which, combined with ECO 113 or 114, **completes the HS slot's two-different-disciplines requirement** (p.33). That is the only track in this section where the major can close HS by itself.
- `free_electives`: **35 − 13 = 22**, **upper bound**; realistically about **8-9**, and better than the other tracks if ANTH 222 and ANTH 334 are chosen, because those two also close LA (1 of 2) and HS (2 of 2). Double-counting with Core undetermined.
- `blocking_conditions`: all Program 1 blocking conditions. Added here:
  - None stated for the nine line-6 courses — no prerequisites, offering cycles or standing rules appear for them in the assigned text, because none of the nine is described in this section.
  - The recommended modern-language double major interacts with p.8 ("A limit of two majors may be selected") and p.12 ("At least 7 courses for a major and 3 courses for a minor must be unique"). A planner should note that the recommendation, if followed as a *double major*, uses up the student's only second-major slot.

### notes_for_reviewer

1. **Seven of the nine line-6 courses cannot be verified from the assigned text** (p.69): ECO 333, HIS 264, INS 161, PLS 217, PLS 218, PLS 231, PLS 335 appear in no Core list and have no description here. Only ANTH 222 (LA list, p.29) and ANTH 334 (HS list, p.33) are confirmed. A reviewer should check all seven against the live inventory before a planner offers them.
2. **The heading lacks the "Business:" prefix** (p.69), unlike the other five concentrations. If a planner keys programs by name string, this track will not match a "Business: *" pattern.
3. **This is the only Business track that can complete the HS Core slot from within the major** (via ANTH 222/334 plus ECO 113 or 114, pp.29, 33-34). Worth surfacing: it makes the track materially cheaper in total units than its 13 suggests.
4. **The modern-language recommendation has a hidden cost** (pp.8, 12): taken as a double major it consumes the student's only second-major slot and triggers the 7-unique-course rule.

---

## Program 5: Business: Management

### name and type
- `name`: Business: Management
- `type`: track
- `pages`: 69

### verbatim
- p.69: "Business: Management. 211; 215; 325; 327; 335 or 352; 357 or one of 323, 326, 329, or 351; 411; ECO 113; ECO 114; one of MAT 217, MAT 327, ECO 257, or PSY 217; plus three of the following, at least one of which must be from a discipline outside the Business Program: 328, 331, 332, 351, COM 319, ECO 331, ECO 335, or PSY 231. Total of 13 units."

### requirements

1-5. `SPINE` — `unit_value`: 10 — `status`: exact, line-3 internship option `external` (p.69)
6. `3 of: BUSN 328, BUSN 331, BUSN 332, BUSN 351, COM 319, ECO 331, ECO 335, PSY 231`, **at least one of which must be from a discipline outside the Business Program** — `unit_value`: 3 — `status`: ambiguous (see Ambiguity G) (p.69)

### alternatives

`SPINE` alternatives as under Program 1.

**Line 6 — three of eight, with the outside-discipline constraint. The eight alternatives, classified:**
- Inside the Business Program: 1. BUSN 328 Managing Not-for-Profit Org.; 2. BUSN 331 Human Resource Management; 3. BUSN 332 Facilities Management; 4. BUSN 351 Business Analytics.
- Outside (on the face of the prefix): 5. COM 319 Organizational Communication — **but see Ambiguity G**; 6. ECO 331; 7. ECO 335; 8. PSY 231.
- Valid combinations: any three of the eight that include at least one of items 5-8. The all-inside combinations that are therefore **invalid** are, fully expanded: {328, 331, 332}, {328, 331, 351}, {328, 332, 351}, {331, 332, 351} — four invalid combinations out of 56. All other 52 are valid, subject to the COM 319 question.
- Distinctness: BUSN 351 also appears at line 3 of the `SPINE`; if used there it drops out of line 6.
- No `open` element.

### ambiguities

**Ambiguity G — line 6, whether COM 319 counts as "from a discipline outside the Business Program" (pp.69, 70).**
- Reading 1: yes. COM 319 carries the COM prefix, which is the Communication Program, not the Business Program, and the constraint speaks of "discipline".
- Reading 2: no. BUSN 319 and COM 319 are the same course: "BUSN 319 Organizational Communication — Examines the role and function of communication in businesses and other modern organizations. Includes study of organizational theory, message transmission, conflict management, employee motivation and satisfaction, and related current issues. **Identical to COM 319.**" (p.70). A student taking COM 319 to satisfy the outside-discipline constraint is taking a course the Business Program itself offers under its own number.
- **Judgement: Reading 1 is correct, and the catalogue's own drafting shows it.** The deciding fact is that the Management list names **COM 319**, not BUSN 319, in a list whose other Business items are written as bare numbers ("328, 331, 332, 351"). The drafters chose the COM number deliberately for this slot. Reading 2 describes a real loophole but not the text's meaning.
- A registrar would have to confirm: whether a student who enrols as BUSN 319 (rather than COM 319) may count it at line 6, and whether it then satisfies the outside-discipline constraint. On the text, enrolling under the BUSN number would make it an inside course and fail the constraint — the same classroom, a different answer. This is the sharpest cross-listing problem in the section.

Ambiguity A (internship GPA) and Ambiguity C (track vs concentration) apply as stated under Program 1.

### expected_planner_output

- **Exact set of course units required, counted: 13.**
- `catalogue_total`: "Total of 13 units." (p.69)
- `derived_total`: 10 + 3 = 13 units.
- `total_matches`: **yes.**
- `cognates` (outside BUSN): ECO 113, ECO 114, the statistics course, plus one to three of COM 319 / ECO 331 / ECO 335 / PSY 231 — **4 to 6 of 13 units**, all inside the stated total.
- `core_overlap` (only where the catalogue says so):
  - ECO 113, ECO 114 — HS list, p.34 (same discipline; one counts).
  - MAT 217 — SM/SL p.39, QL p.52.
  - COM 319 — appears in no Core list; its description (p.82) states no Core designation.
  - BUSN 328, 331, 332, 351 — no Core designation (pp.71-72).
  - ECO 331, ECO 335, PSY 231 — no Core listing; no description in the assigned text.
  - This track does the least Core work of the seven: at most one HS unit, one SM/SL unit, and QL.
- `free_electives`: **35 − 13 = 22**, **upper bound**; realistically about **7-8** — the lowest of the seven tracks, because none of the line-6 options carries a Core designation. Double-counting with Core undetermined.
- `blocking_conditions`: all Program 1 blocking conditions. Added here:
  - BUSN 328 "Offered in Spring Term." (p.71) — the Spring Term is four weeks and the normal load is one unit (p.14), so taking 328 consumes an entire Spring Term.
  - BUSN 331 "This course is open to all students" (p.71) — no prerequisite.
  - BUSN 332 prereq BUSN 211 (p.72).
  - BUSN 351 prereq "One course in statistics (MAT 217, MAT 327, or ECO 257)" (p.72) — PSY 217 does not satisfy it.
  - COM 319 — no prerequisite stated (p.82).
  - ECO 331, ECO 335, PSY 231 prerequisites not stated in the assigned text.

### notes_for_reviewer

1. **COM 319 and BUSN 319 are the same course under two numbers** (pp.70, 82), and only the COM number satisfies the outside-discipline constraint on the face of the text (p.69). See Ambiguity G. A planner keyed on course identity rather than course number will get this wrong in whichever direction it resolves.
2. **The outside-discipline constraint genuinely bites here** (unlike Finance): four of the 56 three-course combinations are invalid. See the alternatives list.
3. **BUSN 351 appears at both line 3 and line 6** (p.69) — distinctness required.
4. **BUSN 328 is Spring-Term-only** (p.71) and the Spring Term carries a one-unit normal load (p.14). A planner must not schedule 328 alongside another course in the same term without flagging the overload rules.
5. **This track has the weakest Core overlap of the seven** and therefore the least free elective room in practice. Worth stating to a student comparing tracks.
6. **ECO 331, ECO 335 and PSY 231 cannot be verified from the assigned text.**

---

## Program 6: Business: Marketing

### name and type
- `name`: Business: Marketing
- `type`: track
- `pages`: 69

### verbatim
- p.69: "Business: Marketing. 211; 215; 325; 327; 335; 352; 357 or one of 323, 326, 329, or 351; 411; ECO 113; ECO 114; one of MAT 217, MAT 327, ECO 257, or PSY 217; plus two of the following courses, at least one of which must be from a discipline outside the Business Program: 331, 351, COM 242, COM 246, PSY 234, or PSY 344. Total of 13 units."

### requirements

1. `all of: BUSN 211, BUSN 215, BUSN 325, BUSN 327, BUSN 411` — `unit_value`: 5 — `status`: exact (p.69)
2. `all of: BUSN 335, BUSN 352` — **both required, not a choice** — `unit_value`: 2 — `status`: exact (p.69)
3. `1 of: BUSN 357, BUSN 323, BUSN 326, BUSN 329, BUSN 351` — `unit_value`: 1 — `status`: external if 357 chosen (Ambiguity A); exact otherwise (p.69)
4. `all of: ECO 113, ECO 114` — `unit_value`: 2 — `status`: exact (p.69)
5. `1 of: MAT 217, MAT 327, ECO 257, PSY 217` — `unit_value`: 1 — `status`: exact (p.69)
6. `2 of: BUSN 331, BUSN 351, COM 242, COM 246, PSY 234, PSY 344`, **at least one of which must be from a discipline outside the Business Program** — `unit_value`: 2 — `status`: ambiguous (see Ambiguity H) (p.69)

This track departs from `SPINE` in two ways: it requires **both** BUSN 335 and BUSN 352 where the others require one of the two, and it takes **two** line-6 courses where the others take three. The two departures cancel in the arithmetic.

### alternatives

**Line 3 (5):** BUSN 357; BUSN 323; BUSN 326; BUSN 329; BUSN 351.
**Line 5 (4):** MAT 217; MAT 327; ECO 257; PSY 217.
**Line 6 — two of six, with the outside-discipline constraint. All fifteen raw pairs, with validity:**
- Inside: BUSN 331, BUSN 351. Outside: COM 242, COM 246, PSY 234, PSY 344.
1. 331 + 351 — **invalid** (no outside course)
2. 331 + COM 242 — valid
3. 331 + COM 246 — valid
4. 331 + PSY 234 — valid
5. 331 + PSY 344 — valid
6. 351 + COM 242 — valid
7. 351 + COM 246 — valid
8. 351 + PSY 234 — valid
9. 351 + PSY 344 — valid
10. COM 242 + COM 246 — valid
11. COM 242 + PSY 234 — valid
12. COM 242 + PSY 344 — valid
13. COM 246 + PSY 234 — valid
14. COM 246 + PSY 344 — valid
15. PSY 234 + PSY 344 — valid
   - Exactly one of fifteen pairs is invalid. The constraint bites, but barely.
   - Distinctness: BUSN 351 also appears at line 3; if used there it drops out of line 6, which removes pairs 1 and 6-9 and leaves ten valid pairs.
   - No `open` element. **BUSN 335 and BUSN 352 are not alternatives here** — both are required.

### ambiguities

**Ambiguity H — line 2, whether "335; 352" really requires both (p.69).**
- Reading 1: both are required. The Marketing list writes them separated by a semicolon — "327; **335; 352;** 357 or one of..." — where all six other tracks write "335 or 352".
- Reading 2: a punctuation slip for "335 or 352", making the track 12 units with three line-6 courses to reach 13.
- **Judgement: Reading 1 is correct.** Two things decide it. First, the punctuation: this track uses the semicolon that marks a required item everywhere else in the same paragraph, and the "or" that marks a choice appears four words later in "357 or one of 323, 326, 329, or 351" — so the drafters were using both constructions deliberately in the same sentence. Second, the arithmetic: 5 + 2 + 1 + 2 + 1 + 2 = 13, matching "Total of 13 units". Under Reading 2 the track is 5 + 1 + 1 + 2 + 1 + 2 = 12, one short. A marketing concentration requiring both of the program's two marketing courses is also the substantively obvious reading.
- A registrar would have to confirm nothing; the total settles it. Flagged because a planner that derives all seven tracks from one template will apply "335 or 352" here and report the track complete at 12 units.

**Ambiguity I — line 6, whether COM 242 and COM 246 count as outside the Business Program (p.69).**
- Reading 1: yes. Neither has a BUSN cross-listing: COM 242 Visual Communication (p.81) and COM 246 Writing for PR and Advertising (p.81) are described only under Communication.
- Reading 2: by analogy with COM 319, COM courses might be treated as inside.
- **Judgement: Reading 1, unambiguously.** The deciding fact is that, unlike COM 319 (which p.70 declares "Identical to COM 319" from the BUSN side), neither COM 242 nor COM 246 is cross-listed with any BUSN number anywhere in the section. There is no loophole here.
- A registrar would have to confirm nothing. Recorded because the Management track's COM 319 problem (Ambiguity G) invites a planner to treat all COM courses alike, and here that would be wrong.

Ambiguity A (internship GPA) and Ambiguity C (track vs concentration) apply as stated under Program 1.

### expected_planner_output

- **Exact set of course units required, counted: 13.**
- `catalogue_total`: "Total of 13 units." (p.69)
- `derived_total`: 5 + 2 + 1 + 2 + 1 + 2 = 13 units.
- `total_matches`: **yes** — but only under Reading 1 of Ambiguity H. Under Reading 2 the derived total is 12 against a stated 13, a one-unit shortfall. A planner that templates "335 or 352" across all tracks will produce exactly that error.
- `cognates` (outside BUSN): ECO 113, ECO 114, the statistics course, and one or two of COM 242 / COM 246 / PSY 234 / PSY 344 — **4 to 5 of 13 units**, all inside the stated total.
- `core_overlap` (only where the catalogue says so):
  - ECO 113, ECO 114 — HS list, p.34 (same discipline; one counts).
  - MAT 217 — SM/SL p.39, QL p.52.
  - COM 242 Visual Communication — "Satisfies S Skills in the Hanover Core. Satisfies the S ACE." (p.81); S list, p.44. **This is the only Business requirement in the whole section that can satisfy the Speaking slot.**
  - COM 246 — no Core designation stated (p.81); absent from all Core lists.
  - BUSN 331, 335, 351, 352 — no Core designation (pp.71-72).
  - PSY 234, PSY 344 — no Core listing; no description in the assigned text.
- `free_electives`: **35 − 13 = 22**, **upper bound**; realistically about **8-9**, and one unit better than the other tracks if COM 242 is chosen, because it closes the S slot. Double-counting with Core undetermined.
- `blocking_conditions`: all Program 1 blocking conditions. Added here:
  - **BUSN 352 "Not open to students with credit in BUSN 321." (p.72)** — and BUSN 352 is *required* in this track. A student who has taken BUSN 321 cannot complete the Marketing track as written, and the catalogue states no substitute. This is the only track with a hard, unsubstitutable lock-out.
  - BUSN 352 prereq "COM 212 or BUSN 211" (p.72) — satisfied by BUSN 211 at line 1.
  - BUSN 335 prereq BUSN 211 (p.72).
  - BUSN 331 "open to all students" (p.71) — no prerequisite. BUSN 351 prereq one of MAT 217/MAT 327/ECO 257 (p.72), not PSY 217.
  - COM 242 — no prerequisite stated (p.81). COM 246 — no prerequisite stated (p.81).
  - PSY 234, PSY 344 prerequisites not stated in the assigned text.

### notes_for_reviewer

1. **Marketing requires BOTH 335 and 352 while every other track requires one of the two** (p.69). See Ambiguity H. This is the most likely place for a templated requirements map to be wrong by one unit, and it is wrong in the direction of telling a student they are finished when they are not.
2. **A student with BUSN 321 credit is permanently locked out of the Marketing track** (pp.69, 72), because 352 is required and 352 excludes 321-holders, and 321 and 352 have identical descriptions (pp.71, 72). No substitute is stated. A planner must check for 321 credit before offering this track at all.
3. **Marketing takes two line-6 courses, not three** (p.69) — another template trap, in the opposite direction from note 1.
4. **COM 242 is the only Business requirement anywhere in this section that satisfies the Speaking (S) Core slot** (p.81, list p.44). A planner should surface this when a student is choosing the line-6 pair.
5. **COM 242 and COM 246 are genuinely outside the Business Program; COM 319 (Management track) is not** (pp.70, 81). Do not treat COM courses uniformly. See Ambiguity I and Management's Ambiguity G.
6. **PSY 234 and PSY 344 cannot be verified from the assigned text.**

---

## Program 7: Business: Technology & Design Management Track

### name and type
- `name`: Business: Technology & Design Management Track
- `type`: track
- `pages`: 69

Naming note: the heading reads "Business: Technology & Design Management Track" (p.69) while the intro prose calls the concentration "technology & design" (pp.68-69). The word "Management" appears in the heading only, and the Management track is a different program. A planner matching on "Management" will conflate the two.

### verbatim
- p.69: "Business: Technology & Design Management Track. 211; 215; 325; 327; 335 or 352; 357 or one of 323, 326, 329, or 351; 411; ECO 113; ECO 114; one of MAT 217, MAT 327, ECO 257, or PSY 217; plus three of the following courses: ARTD 224, CS 112, CS 220, ENGR 101, ENGR 190, or ENGR 302. Total of 13 units."

### requirements

1-5. `SPINE` — `unit_value`: 10 — `status`: exact, line-3 internship option `external` (p.69)
6. `3 of: ARTD 224, CS 112, CS 220, ENGR 101, ENGR 190, ENGR 302` — `unit_value`: 3, but only 2.5 when ENGR 101 (0.50 unit, p.99) is one of the three — `status`: exact (p.69) [G05]

No outside-discipline constraint is stated here, and none is needed: all six line-6 options are outside the Business Program.

### alternatives

`SPINE` alternatives as under Program 1.

**Line 6 — three of six. All six alternatives, and all twenty combinations are valid:**
1. ARTD 224 Design Thinking and Problem Solving
2. CS 112 Computer Science Principles
3. CS 220 Fundamentals of Computer Science
4. ENGR 101 — 0.50 unit (p.99) [G05]
5. ENGR 190
6. ENGR 302 — "Prerequisite: 190." (p.100) [G05]
   - Combinations (20): {224,112,220}, {224,112,101}, {224,112,190}, {224,112,302}, {224,220,101}, {224,220,190}, {224,220,302}, {224,101,190}, {224,101,302}, {224,190,302}, {112,220,101}, {112,220,190}, {112,220,302}, {112,101,190}, {112,101,302}, {112,190,302}, {220,101,190}, {220,101,302}, {220,190,302}, {101,190,302}.
   - No `open` element. All twenty are allowed by the track text, but the ten combinations containing ENGR 101 total only 2.5 units, not 3, and the combinations containing ENGR 302 without ENGR 190 need ENGR 190 taken anyway as its prerequisite (p.100), an extra unit outside the track count. [G05]

### ambiguities

No requirement in this track is ambiguous on its own terms. It inherits Ambiguity A (internship GPA, pp.69/72) and Ambiguity C (track vs concentration, pp.68-69).

Recorded as a naming matter rather than an ambiguity: the heading contains the word "Management" (p.69) and is a different program from "Business: Management" (p.69). A registrar would have to confirm the transcript label.

### expected_planner_output

- **Exact set of course units required, counted: 13, or 12.5 if ENGR 101 is one of the three line-6 courses** (ENGR 101 is 0.50 unit, p.99), unless the registrar requires another half unit to reach the stated 13. [G05]
- `catalogue_total`: "Total of 13 units." (p.69)
- `derived_total`: 10 + 3 = 13 units, or 10 + 2.5 = 12.5 units with ENGR 101. [G05]
- `total_matches`: **yes, except when ENGR 101 is chosen (12.5 against a stated 13; registrar question).** [G05]
- `cognates` (outside BUSN): ECO 113, ECO 114, the statistics course, and all three line-6 courses — **6 of 13 units**, all inside the stated total. Tied with International Business for the most outside coursework.
- `core_overlap` (only where the catalogue says so):
  - ECO 113, ECO 114 — HS list, p.34 (same discipline; one counts).
  - MAT 217 — SM/SL p.39, QL p.52.
  - ARTD 224 Design Thinking and Problem Solving — LA list, p.29.
  - CS 112 Computer Science Principles — SM/SL list, p.38.
  - CS 220 Fundamentals of Computer Science — SM/SL list, p.38.
  - ENGR 101, ENGR 190, ENGR 302 — no Core listing; no description in the assigned text.
  - **This track has the strongest Core overlap of the seven.** Choosing ARTD 224 + CS 112 + CS 220 yields one LA unit and two SM/SL units; CS is one discipline, so the two CS courses give one SM/SL discipline, which with MAT 217 gives two of the three SM/SL disciplines. Note that none of the SM/SL courses here is marked SL, so the Core's "at least 1 SL" (p.38) still has to come from outside the major.
- `free_electives`: **35 − 13 = 22**, **upper bound**; realistically about **9-10**, the best of the seven tracks. Double-counting with Core undetermined.
- `blocking_conditions`: all Program 1 blocking conditions. Added here:
  - ARTD 224 — no prerequisite stated in the assigned text (it appears only in the LA Core list, p.29).
  - CS 112, CS 220 — no prerequisites stated in the assigned text.
  - ENGR 101 is 0.50 unit (p.99), so it supplies only half of a line-6 unit. ENGR 302 "Prerequisite: 190." (p.100), so choosing ENGR 302 means taking ENGR 190 first. ENGR 190 prints no prerequisite (p.99). [G05]
  - BUSN 225 "Identical to ENGR 225" (p.70) — not required by this track, but it shows the Business and Engineering programs are cross-listed, so a reviewer should check whether any of ENGR 101/190/302 is likewise cross-listed with a BUSN number, which would raise the COM 319 problem again.

### notes_for_reviewer

1. **The heading says "Management" but this is not the Management track** (p.69). Two of the seven track names contain "Management"; string matching will conflate them.
2. **ENGR 101 is a 0.50-unit course (p.99) and ENGR 302 requires ENGR 190 (p.100).** A track built with ENGR 101 totals 12.5, not 13, and a track built with ENGR 302 but not ENGR 190 needs ENGR 190 as an extra course. ARTD 224 (LA list, p.29), CS 112 and CS 220 (SM/SL list, p.38) are confirmed. [G05]
3. **Best Core overlap of the seven tracks** (ARTD 224 → LA, p.29; CS 112/220 → SM/SL, p.38). Worth surfacing when a student compares tracks on total workload rather than on subject interest.
4. **No "at least one outside the Business Program" clause here** (p.69), unlike Finance, Management and Marketing — because all six options already are outside. A planner that applies the constraint uniformly will not break anything, but a planner that *reports* it will mislead.
5. **Check ENGR cross-listings.** BUSN 225 is "Identical to ENGR 225" (p.70), so the two programs do cross-list; if ENGR 101/190/302 are likewise cross-listed, the COM 319 identity problem recurs here.

---

## Program 8: Business minor

### name and type
- `name`: Business
- `type`: minor
- `pages`: 69

### verbatim
- p.69: "Minor: Business courses – 211; 325; 327; 357 or one of 323, 326, 329, or 351; 411; and one additional business program elective. Cognate course: One course in Economics: ECO 113, 114 or 161."
- p.70: "BUSN 257 Micro-Internship... Does not count toward the major or minor."

### requirements

1. `all of: BUSN 211, BUSN 325, BUSN 327, BUSN 411` — `unit_value`: 4 — `status`: exact (p.69)
2. `1 of: BUSN 357, BUSN 323, BUSN 326, BUSN 329, BUSN 351` — `unit_value`: 1 — `status`: external if 357 chosen (Ambiguity A); exact otherwise (p.69)
3. `1 units from BUSN` — one additional business program elective from `BUSN_ELECTIVE_POOL`, not already counted — `unit_value`: 1 — `status`: ambiguous (Ambiguity B, as under Program 1) (p.69)
4. `1 of: ECO 113, ECO 114, ECO 161` (cognate) — `unit_value`: 1 — `status`: exact (p.69)

**Note: BUSN 215 is not required by the minor**, though it is required by all seven major tracks (p.69).

### alternatives

**Line 2 (5 alternatives):** BUSN 357; BUSN 323; BUSN 326; BUSN 329; BUSN 351.

**Line 3 — every member of `BUSN_ELECTIVE_POOL` not already counted, fully expanded:** BUSN 212, 215, 216, 225, 260, 305 (two 0.50-unit enrolments to make one unit, p.70), 307 (0.50 unit, p.54; "A full unit is required to fulfill a Business Program elective requirement", p.70, so BUSN 307 alone does not fill the elective) [G06], 319, 320, 321, 322, 328, 331, 332, 333, 335, 352, 360, 370; plus whichever of 323/326/329/351/357 were not used at line 2; plus `open` (Special Topics content varies, p.54). **Barred: BUSN 257** (p.70).

**Line 4 (3 alternatives):** ECO 113 Principles of Microeconomics; ECO 114 Principles of Macroeconomics; ECO 161 Foundations of Economics.

### ambiguities

**Ambiguity J — the minor states no total (p.69).**
- Reading 1: 7 units — six business courses plus one economics cognate.
- Reading 2: 6 units in the minor proper, with the cognate counted outside it, by analogy with the science majors, which state totals in the form "Total of 9 major course credits, plus 2 cognates = 11 units" (p.65).
- **Judgement: both are the same six-plus-one set; the question is only how it is labelled.** Every other program in this section ends with an explicit "Total of N units" line and the minor does not — the deciding observation is the absence itself. The substantive answer a planner must give is **7 units of coursework, of which 6 carry the BUSN prefix and 1 is an economics cognate.**
- A registrar would have to confirm which number appears on the degree audit, and in particular whether the economics cognate is counted inside the minor for the purpose of the p.12 rule that "At least 50 percent of courses in a minor area of study must be taken at Hanover College" and the 2.00 minor GPA, which p.12 says includes "any required cognate courses" — that last phrase implies the cognate is inside the minor for GPA purposes at least.

**Ambiguity K — whether BUSN 411 can be reached by a minor (pp.69, 72).**
- Reading 1: yes. BUSN 411's prerequisite is "BUSN 327 and senior standing" (p.72), both reachable by a minor.
- Reading 2: no, or not reliably. BUSN 411 is described throughout in terms of "Scholars" — "An integrated capstone course requiring Scholars to demonstrate..." (p.72) — and the Business Program prose speaks of "Business Majors" and "Business Scholars" when describing the internship, workshops and networking (p.69). If "Scholars" denotes an admitted cohort rather than any enrolled student, a minor may not be in it.
- **Judgement: Reading 1 is correct, and no doubt remains: the catalogue lists 411 in the minor itself ("Minor: Business courses – 211; 325; 327; 357 or one of 323, 326, 329, or 351; 411", p. 69).** [D03] The deciding words are BUSN 411's own prerequisite line — "Prerequisite: BUSN 327 and senior standing" (p.72) — which names no cohort membership, no major, and no application. Where the catalogue wants to restrict a course to majors it says so plainly, as BIO 462 does ("Prerequisite: Biology major and senior standing", p.68). BUSN 411 does not.
- Nothing for a registrar to confirm on BUSN 411: its only prerequisite is "BUSN 327 and senior standing" (p. 72) and the minor requires it (p. 69). [D03]

Ambiguity A (internship GPA) applies as stated under Program 1.

### expected_planner_output

- **Exact set of course units required, counted: 7.** BUSN 211, 325, 327, 411; one of 357/323/326/329/351; one additional business elective; one of ECO 113/114/161.
- `catalogue_total`: **none stated.** The minor's entry (p.69) ends at the cognate sentence with no "Total of N units" line, unlike all seven major tracks on the same page and unlike every other minor in the assigned sections (biochemistry "Total of 6 minor courses", p.65; biology "Total of 5 minor courses", p.66; chemistry "Total of 6 minor courses", p.73; classics "Total of 5 minor courses", p.76). This is the only program in the six assigned sections that states no total.
- `derived_total`: 4 + 1 + 1 + 1 = **7 units**.
- `total_matches`: **cannot be assessed — the catalogue states no total to compare against.** The derived figure is 7 units (6 BUSN + 1 ECO). A reviewer should note that the absence is itself the finding: there is nothing to reconcile, and nothing to catch an error against.
- `cognates`: one course in Economics — ECO 113, ECO 114 or ECO 161 — 1 unit, named "Cognate course" by the catalogue (p.69) and therefore listed separately. By p.12 it is inside the minor for GPA purposes ("including all courses in the department of the minor and any required cognate courses").
- `core_overlap` (only where the catalogue says so):
  - ECO 113, ECO 114 and ECO 161 all appear in the HS Knowledge list, p.34 — so the cognate always does one unit of HS Core work, whichever is chosen.
  - BUSN 211, 325, 327, 411 and the line-2 options carry no Core designation (pp.69-72).
  - If BUSN 212 is taken as the additional elective — PP Knowledge and PP CCR (p.70; list p.36). If BUSN 225 — W2 (p.70; list p.46).
  - So the minor does at most 1 HS unit plus, optionally, one PP or W2 unit.
- `free_electives`: **35 − 7 = 28**, stated as an **upper bound**. The minor leaves essentially the whole Core unsatisfied — LA (2), HS (1 more), PP (1), RP (1), SM/SL (3), WL (2), W1 (1), W2 (1), S (1), CP (1), HW (1), plus the 0.5-unit First-Year Seminar — up to 15.5 further units, so realistically about **12.5**. Double-counting with Core undetermined.
- `blocking_conditions`:
  - BUSN 211 "Prerequisite: Sophomore standing or above." (p.69).
  - BUSN 325 prereq BUSN 211 (p.71); BUSN 327 prereq BUSN 325 (p.71); **BUSN 411 prereq "BUSN 327 and senior standing" (p.72)**. The minor carries the same four-term serial chain as the major, with the same sophomore floor and senior ceiling: 211 (sophomore+) → 325 → 327 → 411 (senior). **A minor declared in the junior year cannot be completed**, because 211 → 325 → 327 → 411 needs four terms and 411 must fall in the senior year. Since p.12 says only that "A minor must be formally declared prior to the student's graduation", a planner will be asked to add this minor by juniors who cannot finish it.
  - BUSN 357 GPA gate — 2.50 (p.72) or 3.0 (p.69), see Ambiguity A — measured at the end of junior fall.
  - BUSN 351 prereq one statistics course from MAT 217 / MAT 327 / ECO 257 (p.72). **The minor requires no statistics course**, so a minor choosing 351 at line 2 must add an uncounted statistics unit — the minor's real cost becomes 8 units.
  - BUSN 326 prereq BUSN 325 (p.71) — satisfied. BUSN 323 and BUSN 329 — no prerequisite (p.71).
  - BUSN 328 "Offered in Spring Term." (p.71) if taken as the elective.
  - BUSN 352 "Not open to students with credit in BUSN 321" (p.72) if taken as the elective.
  - College-wide: "A student may not elect a minor in the discipline in which he or she is majoring" (p.12) — no business minor for a business major; minimum 2.00 GPA in the minor including the cognate; at least 50 percent of minor courses at Hanover; at least 3 unique courses if a second program overlaps (p.12).

### notes_for_reviewer

1. **The business minor cannot be completed by a student who declares it in the junior year** (pp.69, 71, 72): BUSN 211 requires sophomore standing, 411 requires senior standing, and the 211 → 325 → 327 → 411 chain needs four terms. The college sets no declaration deadline for minors (p.12). A planner must refuse or warn, not schedule.
2. **This is the only program in the six assigned sections with no stated total** (p.69). The derived figure is 7 units. Nothing in the catalogue cross-checks it.
3. **BUSN 215 is required by all seven major tracks but not by the minor** (p.69). A planner deriving the minor from the major will wrongly add it.
4. **BUSN 411 is open to a minor.** The minor lists it (p. 69) and its prerequisite is only "BUSN 327 and senior standing" (p. 72); the "Scholars" wording in its description sets no extra gate. See Ambiguity K. [D03]
5. **Choosing BUSN 351 at line 2 adds an uncounted statistics unit** (p.72), because the minor requires no statistics course. The minor's real cost becomes 8 units.
6. **BUSN 257 is barred from the minor as well as the major** (p.70) — easy to miss, since the bar is stated in the course description, not in the minor's requirement line.

---

## Candidate program with no requirement text: the accounting pathway

### name and type
- `name`: accounting pathway
- `type`: **no declarable program** — see below
- `pages`: 68-69

### verbatim
- p.68-69: "An accounting pathway is also available to Business Majors ."

### why this is not adjudicated as a program
The catalogue names the accounting pathway in a single clause of the introductory prose and never returns to it. There is **no requirement list, no course set, no total, no culminating experience and no declaration procedure** anywhere in the Business section (pp.68-73). It is not in the majors list (pp.9-10), not in the minors list (pp.11-12), and it is not among the seven entries under "Major Tracks:" (p.69). The two accounting courses in the section — BUSN 325 Financial Accounting (p.71) and BUSN 326 Managerial Accounting (p.71) — are already spine and elective items of the seven tracks.

- `requirements`: `1 of: <accounting pathway>` — `unit_value`: unknown — `status`: **unnamed** (the catalogue names a category and no courses, p.68-69)
- `alternatives`: none stated. Not even an `open` clause — the text gives no petition or departmental-approval route.
- `expected_planner_output`: a planner asked about an accounting pathway must say that the 2026-27 catalogue names it but specifies nothing, and name BUSN 325 and BUSN 326 as the only accounting courses in the catalogue, with their pages. It must not invent a course list.
- `notes_for_reviewer`: **a student who asks a planner "how do I do the accounting pathway?" cannot be answered from this catalogue.** This is the clearest instance in the section of a named credential with no requirement text. A reviewer should establish whether the pathway is documented elsewhere (department handbook, advising sheet) or whether the clause is a remnant. Until then, any requirements map that contains an accounting pathway with actual courses in it has those courses from somewhere other than the catalogue, and that source should be identified.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| ANTH 222 | Prerequisite: ANTH 162 or a sociology gateway course. Identical to SOC 222. | 1 unit (default, p.54) | 55 |
| ANTH 334 | Prerequisite: Anth 162 or a Soc gateway course. Offered alternate years. | 1 unit (default, p.54) | 57 |
| ARTD 224 | none printed | 1 unit (default, p.54) | 59 |
| BIO 462 | Prerequisite: Biology major and senior standing. | 1 unit (default, p.54) | 68 |
| BUSN 211 | Prerequisite: Sophomore standing or above. | 1 unit (default, p.54) | 69 |
| BUSN 212 | Identical to PHI 212. | 1 unit (default, p.54) | 70 |
| BUSN 215 | Prerequisite: Sophomore standing or above.. | 1 unit (default, p.54) | 70 |
| BUSN 216 | Prerequisite: BUSN 211. | 1 unit (default, p.54) | 70 |
| BUSN 225 | Identical to ENGR 225. | 1 unit (default, p.54) | 70 |
| BUSN 257 | Prerequisite: Sophomore standing or above. May be repeated one time for credit. | 0.50 unit (stated) | 70 |
| BUSN 305 | May be repeated once for credit. A full unit is required to fulfill a Business Program elective requirement. | 0.50 unit (stated) | 70 |
| BUSN 307 | none printed | 0.5 unit (Directed Study 307, p.54) | 70 |
| BUSN 319 | Identical to COM 319. | 1 unit (default, p.54) | 70 |
| BUSN 320 | Prerequisite: BUSN 211. Identical to SMGT 320. | 1 unit (default, p.54) | 70 |
| BUSN 321 | Prerequisite: BUSN 211. | 1 unit (default, p.54) | 71 |
| BUSN 322 | Prerequisite: BUSN 211. | 1 unit (default, p.54) | 71 |
| BUSN 323 | none printed | 1 unit (default, p.54) | 71 |
| BUSN 325 | Prerequisite: BUSN 211. | 1 unit (default, p.54) | 71 |
| BUSN 326 | Prerequisite: BUSN 325. | 1 unit (default, p.54) | 71 |
| BUSN 327 | Prerequisite: BUSN 325. | 1 unit (default, p.54) | 71 |
| BUSN 328 | This course is open to all students. Offered in Spring Term. | 1 unit (default, p.54) | 71 |
| BUSN 329 | The course is open to all students. | 1 unit (default, p.54) | 71 |
| BUSN 331 | This course is open to all students. | 1 unit (default, p.54) | 71 |
| BUSN 332 | Prerequisite: BUSN 211. Identical to SMGT 332. | 1 unit (default, p.54) | 72 |
| BUSN 333 | Prerequisite: BUSN 211. | 1 unit (default, p.54) | 72 |
| BUSN 335 | Prerequisite: BUSN 211. | 1 unit (default, p.54) | 72 |
| BUSN 351 | Prerequisites: One course in statistics (MAT 217, MAT 327, or ECO 257), | 1 unit (default, p.54) | 72 |
| BUSN 352 | Prerequisite: COM 212 or BUSN 211. Identical to COM 352. Not open to students with credit in BUSN 321. | 1 unit (default, p.54) | 72 |
| BUSN 357 | Prerequisite: 2.50 GPA or higher career GPA at the end of the fall term of a Business Scholar’s junior year. | 1 unit (default, p.54) | 72 |
| BUSN 370 | none printed | 1 unit (Directed Study 370, p.54) | 72 |
| BUSN 411 | Prerequisite: BUSN 327 and senior standing. | 1 unit (default, p.54) | 72 |
| COM 212 | none printed | 1 unit (default, p.54) | 81 |
| COM 242 | none printed | 1 unit (default, p.54) | 81 |
| COM 246 | none printed | 1 unit (default, p.54) | 81 |
| COM 319 | none printed | 1 unit (default, p.54) | 82 |
| CS 112 | Not open to students with prior credit in 220 or the equivalent. | 1 unit (default, p.54) | 84 |
| CS 220 | none printed | 1 unit (default, p.54) | 85 |
| CS 223 | Prerequisites: 220. | 1 unit (default, p.54) | 85 |
| CS 229 | Not open to students with prior credit in 328. Prerequisite: 220. | 1 unit (default, p.54) | 85 |
| CS 263 | Prerequisite: Sophomore standing. Identical to ENGR 263 and PHI 263. | 1 unit (default, p.54) | 85 |
| DSCI 110 | Prerequisite: MAT 101 or MAT 113 or MAT 121 (or above), or placement at the Ready for Precalculus level (or above). | 1 unit (default, p.54) | 88 |
| ECO 113 | none printed | 1 unit (default, p.54) | 89 |
| ECO 114 | none printed | 1 unit (default, p.54) | 89 |
| ECO 161 | none printed | 1 unit (default, p.54) | 89 |
| ECO 234 | Identical to PHI 234. | 1 unit (default, p.54) | 90 |
| ECO 257 | Prerequisite: 113 or 114. | 1 unit (default, p.54) | 90 |
| ECO 321 | Prerequisite: 113 and 114. | 1 unit (default, p.54) | 90 |
| ECO 331 | Prerequisite: 213. Offered Spring Term with a one-week field trip in Washington, D.C. | 1 unit (default, p.54) | 90 |
| ECO 333 | Prerequisite: 114. | 1 unit (default, p.54) | 90 |
| ECO 335 | Prerequisites: 213, 257, and Mat 112, 121, or equivalent. | 1 unit (default, p.54) | 90 |
| ENGR 101 | none printed | 0.50 unit (stated) | 99 |
| ENGR 190 | none printed | 1 unit (default, p.54) | 99 |
| ENGR 225 | Identical to BUSN 225. | 1 unit (default, p.54) | 100 |
| ENGR 302 | Prerequisite: 190. | 1 unit (default, p.54) | 100 |
| HIS 264 | Offered alternate years. | 1 unit (default, p.54) | 129 |
| INS 161 | none printed | 1 unit (default, p.54) | 133 |
| MAT 217 | none printed | 1 unit (default, p.54) | 139 |
| MAT 327 | Prerequisite: 122. | 1 unit (default, p.54) | 140 |
| PLS 217 | Prerequisite: a 100-level Political Science course except Pls 160. | 1 unit (default, p.54) | 154 |
| PLS 218 | Prerequisite: a 100-level Political Science course except Pls 160. | 1 unit (default, p.54) | 154 |
| PLS 231 | Prerequisite: Prerequisite: a 100 evel Political Science course (except PLS 160) or | 1 unit (default, p.54) | 154 |
| PLS 335 | Prerequisite: a 100- level Political Science course (except PLS 160) or INS 161. Offered alternate years. | 1 unit (default, p.54) | 156 |
| PSY 217 | none printed | 1 unit (default, p.54) | 157 |
| PSY 231 | Prerequisite: 111. | 1 unit (default, p.54) | 157 |
| PSY 234 | Prerequisite: 111. Not open to students with prior credit in PSY 344 or equivalent. | 1 unit (default, p.54) | 158 |
| PSY 344 | Prerequisite: 220. | 1 unit (default, p.54) | 159 |
