# Derived requirements — German Studies

Source file: `/home/claude/review/sections/german-studies.txt` (catalogue pages 118–122).
Shared frame: `/home/claude/review/college-rules.txt`, `/home/claude/review/core-rules.txt`.

Programs found in this section: **2** (German Studies major-BA; German Studies minor).

Note on shared pages: this section file also carries the tail of the Geology course list and the
whole of the German program text (page 118), and the Greek program text (page 122). Those are
adjudicated in `geology.md`, `german.md` and `greek.md`. The German Studies *requirement* text
appears on page 119 only; the GER course descriptions it depends on run from page 119 to page 122 and
are all inside this file.

### The two course pools these programs refer to

**Pool E — "courses ... taken in English from the following"** (p. 119), 11 named courses plus an
open petition route:
GER 222, GER 243, HIS 327, HIS 349, HIS 354, HIS 355, MUS 232, PHI 163, PHI 224, PHI 246, PHI 325,
"and other courses by petition".

This is the **same list, verbatim, as the German major and minor use on page 118.** Only the
permitted count differs.

**Pool G — courses "in German".** Undefined by the catalogue; reconstructed from the
language-of-instruction sentence in each GER description on pages 119–122:

| Code | Title | Language sentence | Unit | Page |
|---|---|---|---|---|
| GER 217 | Intermediate German | none stated | 1.0 | 119 |
| GER 218 | Advanced Intermediate German | none stated | 1.0 | 119 |
| GER 223 | Cities and Regions | "Taught in German." | 1.0 | 119 |
| GER 226 | Off Campus German Conversation | immersion in a German-speaking country | 1.0 | 119 |
| GER 228 | German Conversation | none stated | 1.0 | 119–120 |
| GER 241 | German Americans and Social Justice | "Taught in German and English." | 1.0 | 120 |
| GER 244 | Intercultural Communication | "Taught in German." | 1.0 | 120 |
| GER 245 | Crossing Boundaries | "Taught in German." | 1.0 | 120 |
| GER 248 | German for the Professions | "Taught in German." | 1.0 | 120 |
| GER 260 | Special Topics | none stated | not stated | 120 |
| GER 301 | SPARK for German | teaching practicum, German classes | **0.50** | 120 |
| GER 307 | Directed Study | none stated | **0.50** (college-rules p. 54) | 120 |
| GER 322 | German Film Studies | "Taught in English ... Students will write papers in German." | 1.0 | 120 |
| GER 323 | Advanced Cities and Regions | "Taught in German." | 1.0 | 121 |
| GER 326 | Adv. Off Campus German Conversation | immersion in a German-speaking country | 1.0 | 121 |
| GER 328 | Adv. On Campus German Conversation | none stated | 1.0 | 121 |
| GER 341 | Adv. German Americans/Social Justic | "Taught in German and English." | 1.0 | 121 |
| GER 343 | Interdisciplinary Works in German | "Taught in English. Readings, writings, and conversation group in German." | 1.0 | 121 |
| GER 344 | Adv. Intercultural Communication | "Taught in German." | 1.0 | 121 |
| GER 345 | Adv. Crossing Boundaries | "Taught in German." | 1.0 | 121 |
| GER 348 | Adv. German for the Professions | "Taught in German." | 1.0 | 122 |
| GER 357 | Internshp | "Off-campus supervised experience in German." | not stated | 122 |
| GER 360 | Special Topics | none stated | not stated | 122 |
| GER 370 | Directed Study | none stated | 1.0 (college-rules p. 54) | 122 |
| GER 471 | Senior Thesis | "write an extensive paper in German" | not stated | 122 |

**Explicitly outside both pools:** GER 115 and GER 116 (excluded by the requirement text, "not
including 115 and 116", p. 119); GER 201 German Immersion ("Does not count toward the major or
minor", 0.25 credit, Pass/Fail, repeatable to 1 unit, p. 119). GER 222 and GER 243 are GER-prefix
courses that the catalogue places in **Pool E**.

**GER 457 is named as a requirement and is described nowhere** on pages 118–122. See
`notes_for_reviewer` 2.

---

## Program 1

### name
German Studies

### type
major-BA

("German studies" appears in the majors list, college-rules p. 9; no BS option is mentioned, so the
default on p. 10 makes it a BA.)

### pages
118–119 (requirements); 119–122 (course descriptions)

### verbatim

- "German Studies is an interdisciplinary concentration focusing on the language, literature, culture, historical development and politics of German-speaking countries, with additional courses offered in English by other departments." (p. 118)
- "Students have the flexibility to connect their studies in German with their other area(s) of interest." (p. 119)
- "German Studies Major: 8 courses, a minimum of 5 in German, not including 115 and 116, at least 2 at the 300-level; GER 457 or 471 (culminating experience)." (p. 119)
- "Up to 3 courses may be taken in English from the following: GER 222, GER 243, HIS 327, HIS 349, HIS 354, HIS 355, MUS 232, PHI 163, PHI 224, PHI 246, PHI 325, and other courses by petition." (p. 119)
- "Total of 9 major courses." (p. 119)
- "Students with more than one year of high school foreign language experience and who wish to continue that same language at Hanover MUST take the placement test administered by the Department of Modern Languages and Culture before enrolling in a language course." (p. 118)
- "Failure to follow the appropriate sequence may jeopardize receipt of credit." (p. 118)

### requirements

1. `1 of: GER 457, GER 471` — unit_value 1.0 — status **ambiguous** (see ambiguities 1 and 2) — p. 119. Culminating experience, explicitly so labelled.
2. `5 units from GER, courses in German, excluding GER 115, GER 116, GER 201` — unit_value 5.0 — status **ambiguous** (the catalogue never defines "in German"; see ambiguity 3) — p. 119.
3. `3 of: GER 222, GER 243, HIS 327, HIS 349, HIS 354, HIS 355, MUS 232, PHI 163, PHI 224, PHI 246, PHI 325, <other courses by petition>` — unit_value up to 3.0, **capped not required** ("Up to 3 courses **may** be taken") — status **external** (petition branch) — p. 119.
4. `2 of: <the counted courses numbered 300 or above>` — unit_value 0 (a filter on lines 2 and 3) — status **ambiguous** (see ambiguity 4) — p. 119.
5. `all of: <placement test administered by the Department of Modern Languages and Culture>` — unit_value 0 — status **external** — p. 118.

Lines 2 and 3 together supply the "8 courses" — 5 in German plus up to 3 in English — and line 1 is
the ninth. That is the reading I judge correct; see ambiguity 1. Note that line 3 is a **ceiling, not
a floor**: a student may take 0, 1, 2 or 3 English courses, with German courses filling the remainder
of the eight ("a **minimum** of 5 in German").

### alternatives

**Line 1 — 2 alternatives, fully expanded:**
1. GER 457 — **no catalogue description exists** on pages 118–122. The listing has GER 357
   "Internshp" (p. 122) but no GER 457. Status unresolvable from the catalogue.
2. GER 471 Senior Thesis (p. 122) — "Each student will choose a topic, carry out the necessary
   research and write an extensive paper in German."

**Line 2 — the Pool G courses eligible, each listed individually:**
1. GER 217 Intermediate German (p. 119)
2. GER 218 Advanced Intermediate German (p. 119)
3. GER 223 Cities and Regions (p. 119)
4. GER 226 Off Campus German Conversation (p. 119)
5. GER 228 German Conversation (p. 119–120)
6. GER 241 German Americans and Social Justice (p. 120)
7. GER 244 Intercultural Communication (p. 120)
8. GER 245 Crossing Boundaries (p. 120)
9. GER 248 German for the Professions (p. 120)
10. GER 260 Special Topics (p. 120) — type `open`
11. GER 301 SPARK for German (p. 120) — **0.50 unit**
12. GER 307 Directed Study (p. 120) — **0.50 unit**
13. GER 322 German Film Studies (p. 120) — taught in **English**; see ambiguity 3
14. GER 323 Advanced Cities and Regions (p. 121)
15. GER 326 Adv. Off Campus German Conversation (p. 121)
16. GER 328 Adv. On Campus German Conversation (p. 121)
17. GER 341 Adv. German Americans/Social Justic (p. 121)
18. GER 343 Interdisciplinary Works in German (p. 121) — taught in **English**; see ambiguity 3
19. GER 344 Adv. Intercultural Communication (p. 121)
20. GER 345 Adv. Crossing Boundaries (p. 121)
21. GER 348 Adv. German for the Professions (p. 122)
22. GER 357 Internshp (p. 122)
23. GER 360 Special Topics (p. 122) — type `open`
24. GER 370 Directed Study (p. 122)
25. GER 471 Senior Thesis (p. 122) — if not used at line 1

**Repeatability alternatives** (the same code counted more than once), each stated by the catalogue:
- GER 223 "May be repeated for credit with permission of instructor." (p. 119) — `external`
- GER 226 "May be repeated for credit with permission of instructor." (p. 119) — `external`
- GER 228 "May be repeated ... with permission of instructor." (p. 119–120) — `external`
- GER 301 "May be repeated one time for a total of 1.0 unit." (p. 120)
- GER 323 "May be repeated for credit with permission of instructor." (p. 121) — `external`
- GER 326 "May be repeated for credit with permission of instructor." (p. 121) — `external`
- GER 328 "May be repeated for credit with permission of instructor." (p. 121) — `external`
- GER 343 "May be repeated for credit with permission of instructor." (p. 121) — `external`
- GER 344 "Maybe repeated for credit with permission of instructor." (p. 121) — `external`
- GER 345 "May be repeated for credit with permission of instructor." (p. 121) — `external`

**Line 3 — 11 named alternatives plus one open branch, fully expanded. Up to three may be taken, so
every 1-, 2- and 3-element combination of the following is permitted:**
1. GER 222 German Cinema (p. 119) — "Counts toward the German major/minor and toward the Film Studies minor."
2. GER 243 Interdisciplinary Works (p. 120)
3. HIS 327 (p. 119) — title not given in any assigned section
4. HIS 349 (p. 119) — title not given
5. HIS 354 (p. 119) — title not given
6. HIS 355 (p. 119) — title not given
7. MUS 232 (p. 119) — title not given
8. PHI 163 (p. 119) — title not given
9. PHI 224 (p. 119) — title not given
10. PHI 246 (p. 119) — title not given
11. PHI 325 (p. 119) — title not given
12. `<other courses by petition>` (p. 119) — type **`open`**, recorded in the catalogue's own words:
    "and other courses by petition". No approver, no cap and no criterion named.

**Line 4 — courses numbered 300 or above that can discharge the 300-level clause, fully expanded:**
From Pool G: GER 301 (0.50 unit), GER 307 (0.50 unit), GER 322, GER 323, GER 326, GER 328, GER 341,
GER 343, GER 344, GER 345, GER 348, GER 357, GER 360, GER 370 (pages 120–122).
From Pool E: HIS 327, HIS 349, HIS 354, HIS 355, PHI 325 (p. 119) — and because this major permits up
to **three** English courses, a student could in principle discharge both 300-level slots with
Pool E courses. See ambiguity 4.
**GER 471 is 400-level, not 300-level.**

### ambiguities

**Ambiguity 1 (line 1) — "8 courses" against "Total of 9 major courses".**

- *Reading A (8 coursework + 1 culminating = 9):* the semicolon in "at least 2 at the 300-level;
  GER 457 or 471 (culminating experience)" separates the eight counted courses from the culminating
  experience, which is additional. 8 + 1 = 9.
- *Reading B (8 in total; "Total of 9" is an error):* the culminating course is one of the eight.

**I judge Reading A correct.** The deciding evidence is the internal accounting of the eight:
**"a minimum of 5 in German"** plus **"Up to 3 courses may be taken in English"** = 8 exactly, which
leaves no slot inside the eight for GER 457/471. The German major on page 118 is drafted on the same
pattern with a different split (7 German + 1 English = 8, "Total of 9"), so the structure is
deliberate: eight coursework courses plus a culminating course.

*A registrar would have to confirm:* that GER 457 or GER 471 is a ninth course on top of the eight,
making the major 9.0 units rather than 8.0. One full unit of a student's degree turns on it.

**Ambiguity 2 (line 1) — GER 457 is required as an option and does not exist in the catalogue.**

- *Reading A:* "GER 457" is an error for **GER 357** Internshp (p. 122), the internship course that
  does exist.
- *Reading B:* GER 457 is a real but undescribed course omitted from the listing.

**I cannot decide this from the catalogue and do not judge either reading correct.** Against Reading
A: Geology lists *both* GEO 357 and GEO 457 (p. 118), so the two numbers are distinct in this
catalogue's scheme. For Reading B: French lists FRE 457 Internship as "Academic internship as the
culminating experience" (p. 114) — exactly the role GER 457 plays here — so a 457 internship as
culminating experience is the house pattern.

*A registrar would have to confirm:* whether GER 457 exists and is offered. **Until then a planner
must not offer GER 457 as a scheduleable course.** It should present GER 471 as the only verifiable
culminating experience and flag GER 457 as unresolved, rather than quietly mapping it to GER 357.

**Ambiguity 3 (line 2) — what does "in German" mean, and where do GER 322 and GER 343 fall?**

- *Reading A (language of instruction):* "in German" = taught in German, the complement of the
  clause "may be taken **in English** from the following".
- *Reading B (GER prefix):* "in German" = any GER-prefix course.

**I judge Reading A correct.** The deciding evidence is that **GER 222 and GER 243 carry the GER
prefix and appear on the English list** (p. 119). Under Reading B they would already count as "in
German" and the English clause would contradict itself. Under Reading A the two lists are coherent.

**The live defect this leaves:** GER 322 German Film Studies is "Taught in English" (p. 120) and
GER 343 Interdisciplinary Works in German is "Taught in English" (p. 121), yet **neither is on the
English list on page 119.** Three sub-readings, none settled by the catalogue:

- *(i)* Both count as "in German" because they are not on the English list, and because the German
  work in them is substantial — GER 322 "Students will write papers in German"; GER 343 "Readings,
  writings, and conversation group in German".
- *(ii)* Both count against the English allowance, which here is 3 rather than 1, so the stake is
  smaller than in the German major but still real: a student taking GER 222, GER 243, GER 322 and
  GER 343 would be at four English courses against a cap of three.
- *(iii)* Neither can be counted at all, which cannot be right for courses in the department's own
  listing.

**I judge sub-reading (i) most defensible.** The deciding sentence is in GER 243's description:
**"Students wishing for credit in German should register for 343"** (p. 120), which presents GER 343
as the German-credit counterpart of the English-taught GER 243 — so GER 343 is "in German" for
counting purposes despite its language of instruction. The catalogue says nothing equivalent about
GER 322, so GER 322 remains genuinely unresolved.

*A registrar would have to confirm:* whether GER 322 and GER 343 count toward the "minimum of 5 in
German" or against the 3-course English allowance.

**Ambiguity 4 (line 4) — must the two 300-level courses be German courses?**

- *Reading A (any counted course):* "at least 2 at the 300-level" modifies the eight courses without
  distinction, so HIS 327, HIS 349, HIS 354, HIS 355 or PHI 325 — all 300-level Pool E courses — can
  discharge the requirement.
- *Reading B (German courses only):* the clause sits inside the phrase "a minimum of 5 in German, not
  including 115 and 116, at least 2 at the 300-level", so "at least 2 at the 300-level" qualifies the
  five German courses.

**I judge Reading B correct, with moderate confidence.** The deciding evidence is **comma
placement**: the clause "at least 2 at the 300-level" is the third item in a comma-separated series
that begins "a minimum of 5 in German" and continues "not including 115 and 116" — both of which
indisputably describe only the German courses. A clause in that series most naturally continues to
describe the same subject. The English allowance is introduced in a **separate sentence** beginning
"Up to 3 courses may be taken in English", so it is grammatically outside the series.

This matters more here than in the German major. Under Reading A a German Studies student could
satisfy both 300-level slots with history or philosophy courses and take all five German courses at
the 200-level — GER 217, GER 218 and three of GER 223/226/228/241/244/245/248 — never reaching a
300-level German course at all. Under Reading B at least two of the five German courses must be
300-level, which (given that GER 323/326/328/341/344/345/348 all require "GER 218 and at least one
more 200-level course above GER 218", pages 121–122) forces a four-stage sequence.

*A registrar would have to confirm:* whether the two 300-level courses must be German courses. This
determines whether a German Studies major can be completed without any advanced German coursework.

### expected_planner_output

- **Exact set of course units required, counted:** 9.0 units on the readings I judge correct.
  - GER 471 (or GER 457, if it exists) — 1.0 — culminating experience
  - 5 courses in German from Pool G, excluding GER 115, GER 116, GER 201 — 5.0
  - 0 to 3 courses in English from Pool E — up to 3.0; German courses fill any unused English slots
  - constrained so that at least 2 of the five German courses are numbered 300–399 (ambiguity 4,
    Reading B)
  - a plan with no English courses is 8 German courses + the culminating course = 9
- **catalogue_total:** "Total of 9 major courses." (p. 119)
- **derived_total:** 9.0 under ambiguity-1 Reading A; **8.0** under Reading B.
- **total_matches:** yes under Reading A (5 + 3 + 1 = 9, or 8 German + 1 = 9). **No under Reading B:**
  the sentence's own "8 courses" then contradicts "Total of 9 major courses" by one full unit. Show
  the student the arithmetic: the same four lines state both 8 and 9, and the only reconciliation puts
  the culminating experience outside the eight.
- **cognates:** none required. But **9 of the 11 named English-list courses carry non-GER prefixes** —
  HIS 327, HIS 349, HIS 354, HIS 355, MUS 232, PHI 163, PHI 224, PHI 246, PHI 325. The catalogue
  counts them **inside** the major total of 9, not as cognates, so a planner must not show them in a
  separate cognate block. They are the substance of the "interdisciplinary concentration ... with
  additional courses offered in English by other departments" (p. 118).
- **core_overlap:** stated for these courses on pages 119–122:
  - GER 115, GER 116, GER 217, GER 218 — each "Partially satisfies the WL Knowledge in the Hanover
    Core. Partially satisfies the WL CCR." (p. 119). GER 115 and GER 116 cannot count toward the major
    but do fill the World Languages "2-course sequence (2 units)" (core-rules p. 28) from outside it.
  - GER 222 — LA Knowledge partial; W2 Skills; LA CCR partial; W2 ACE (p. 119)
  - GER 223 — S Skills; S ACE (p. 119)
  - GER 241 — LA Knowledge partial; CP Skills; LA CCR partial; CP ACE (p. 120)
  - GER 243 — LA Knowledge partial; W2 Skills; LA CCR partial; W2 ACE (p. 120)
  - GER 244 — LA Knowledge partial; CP Skills; LA CCR partial; CP ACE (p. 120)
  - GER 245 — LA Knowledge partial; LA CCR partial (p. 120)
  - GER 248 — S Skills; S ACE (p. 120)
  - GER 322 — LA Knowledge partial; W2 Skills; LA CCR partial; W2 ACE (p. 120)
  - GER 323 — S Skills; S ACE (p. 121)
  - GER 341 — LA Knowledge partial; CP Skills; LA CCR partial; CP ACE (p. 121)
  - GER 343 — LA Knowledge partial; W2 Skills; LA CCR partial; W2 ACE (p. 121)
  - GER 344 — LA Knowledge partial; CP Skills; LA CCR partial; CP ACE (p. 121)
  - GER 345 — LA Knowledge partial; LA CCR partial (p. 121)
  - GER 348 — S Skills; S ACE (p. 122)
  - **No Core statement** for GER 201, GER 226, GER 228, GER 260, GER 301, GER 307, GER 326, GER 328,
    GER 357, GER 360, GER 370, GER 471.
  - By-pass clause, stated effect: "The combination of the by-pass credit and the completed course
    will satisfy the World Language and Culture requirement (CCR). Only courses taught in the
    respective language count towards satisfying the World Language CCR." (p. 118)
  - AP clause: a 4 or 5 gives credit for 218 "and the student will have to take one more German course
    above 218 to complete the language requirement." (p. 118)
- **free_electives:** 35 − 9 = **26 units**, an upper bound on units outside the major. Because the
  three English slots can be filled with HIS, MUS or PHI courses, a German Studies major can discharge
  Historical and Social Perspectives, Philosophical Perspectives and Literary and Artistic
  Perspectives slots from inside the major — but the catalogue states Core designations for only GER
  222 and GER 243 among the eleven, so the overlap for the other nine is undetermined from these
  pages. Under ambiguity-1 Reading B the figure is 35 − 8 = 27.
- **blocking_conditions:**
  - **Placement test mandatory** for any student with more than one year of high-school German
    continuing German at Hanover, "before enrolling in a language course" (p. 118).
  - Placement bands (p. 118): two years or less of high-school German places into 115, 116, 217, 218
    or above 218; three years or more "must start at 116 or above depending upon placement test
    results."
  - "Failure to follow the appropriate sequence may jeopardize receipt of credit." (p. 118)
  - By-pass credit (p. 118): placing into 218 or above **and** earning B or better yields credit for
    GER 217 or GER 218 "upon application to the Registrar" — the student must apply; it is not
    automatic. College-rules p. 12 caps it at one bypassed prerequisite.
  - Advanced Placement (p. 118): a 4 or 5 gives credit for GER 218 plus an obligation to take one more
    German course above 218.
  - Prerequisite chain (pages 119–122): GER 116 ← GER 115 or placement; GER 217 ← GER 116 or
    placement; GER 218 ← GER 217 or placement; GER 223, GER 226, GER 228, GER 241, GER 244, GER 245,
    GER 248, GER 322 and GER 343 each require **GER 218**; GER 301 requires "GER 218 or permission of
    the instructor"; GER 323, GER 326, GER 328, GER 341, GER 344, GER 345 and GER 348 each require
    **GER 218 and at least one more 200-level course above GER 218**.
  - **If ambiguity 4 resolves to Reading B** (two 300-level German courses required), the plan is four
    stages deep: 115/116 or placement → 217 → 218 → a 200-level course above 218 → the 300-level
    courses. GER 322 and GER 343 are the only 300-level GER courses reachable directly from GER 218,
    and GER 322's countability is itself unresolved (ambiguity 3).
  - GER 226 and GER 326 are "Offered spring term" (p. 119, p. 121); normal Spring load is one unit
    (college-rules p. 14), so each consumes a whole Spring Term.
  - GER 222 / GER 322 mutual exclusion: "Students cannot receive credit for both 222 and 322."
    (p. 120)
  - GER 201 cannot count toward the major (p. 119) and is Pass/Fail; college-rules p. 15 separately
    bars the Pass-Fail Option for "courses in the department of the major or minor".
  - GER 301 is 0.50 unit and GER 307 is 0.50 unit — see `notes_for_reviewer` 5.
  - College rules: minimum 2.00 GPA in the major (p. 8); no more than two D-range courses counted
    (p. 8); at least 50 percent of major courses taken at Hanover (p. 8), which the off-campus
    GER 226/326 and GER 357 work against; culminating experience in the senior year (p. 8); first
    major declared by the Friday before Winter Term Break of the sophomore year (p. 8).
  - Term availability for every GER course other than GER 226 and GER 326 is **not stated**; it must be
    taken from "the schedule of courses for the current academic year" (college-rules p. 54). No GER
    course is stated to be alternate-year.

### notes_for_reviewer

1. **"8 courses" and "Total of 9 major courses" in the same four lines** (p. 119) — identical to the
   defect in the German major on p. 118. The largest arithmetic hazard in the section. See
   ambiguity 1.
2. **GER 457 is required as one of two options and does not exist in the catalogue.** Pages 118–122
   describe GER 357 "Internshp" (p. 122) but no GER 457. A planner must not schedule it. See
   ambiguity 2.
3. **Whether the two 300-level courses must be German is unresolved, and it decides whether this
   major needs any advanced German at all.** See ambiguity 4. Under the looser reading, a German
   Studies major could consist of GER 217, GER 218, three 200-level German courses, three 300-level
   history/philosophy courses and GER 471 — a "German Studies" degree with no 300-level German
   coursework. That outcome is strange enough to be worth a registrar's attention on its own.
4. **GER 322 and GER 343 are "Taught in English" but are not on the English list** (pages 120, 121 vs
   p. 119). Whether they count toward the five German courses or against the three English slots is
   unresolved. See ambiguity 3.
5. **Unit values are not uniform, and the requirement counts courses, not units.** GER 301 is 0.50
   unit (p. 120) and GER 307 is 0.50 unit (college-rules p. 54). Both are 300-level, so a student
   discharging "at least 2 at the 300-level" with GER 301 + GER 307 contributes 1.0 unit where a
   planner counting courses records 2. Nine "courses" could be as few as 8.0 units, and GER 301's own
   repeat rule caps it at 1.0 unit total (p. 120). The catalogue does not say the nine must be
   full-unit courses.
6. **GER 201 is a trap:** 0.25 unit, Pass/Fail, repeatable to a full unit, and "Does not count toward
   the major or minor" (p. 119). A planner that counts every GER course will credit up to a full unit
   that cannot be counted.
7. **Nine of the eleven English-list courses have no description in any assigned section** — HIS 327,
   HIS 349, HIS 354, HIS 355, MUS 232, PHI 163, PHI 224, PHI 246, PHI 325. Titles, prerequisites,
   unit values, term cycles and Core designations are all unknown from these pages, and this major
   permits **three** of them. A planner built from the German Studies section alone cannot validate or
   schedule up to a third of the major's coursework.
8. **The Hanover Core's World Languages list cites two GER codes that do not exist.** Core-rules
   p. 41 names "GER 227 Off Campus German Conversation" and "GER 321 Cities and Regions". The German
   pages have **GER 226** Off Campus German Conversation (p. 119) and **GER 223** Cities and Regions
   (p. 119) / **GER 323** Advanced Cities and Regions (p. 121). There is no GER 227 and no GER 321
   anywhere in the German pages. A planner that builds World Languages eligibility from the Core pages
   will offer students two non-existent courses and will fail to credit GER 226 and GER 223. The error
   is confined to the WL list: the Literary and Artistic Perspectives list (core-rules p. 31 — GER 222,
   241, 243, 244, 245, 322, 341, 343, 344, 345), the Speaking list (p. 45 — GER 223, 248, 323, 348),
   the Cultural Perspectives list (p. 49 — GER 241, 244, 341, 344) and the Writing W2 list (p. 47 —
   GER 222, 243, 322, 343) each match the course descriptions on pages 119–122 exactly, with no
   omissions or extra codes. Checked course by course.
9. **German Studies' requirements are a strict relaxation of the German major's.** German: 7 German,
   1 English, 3 at 300-level. German Studies: 5 German, up to 3 English, 2 at 300-level (p. 118 vs
   p. 119). Every plan that satisfies the German major also satisfies German Studies. Under
   college-rules p. 12 — "At least 7 courses for a major ... must be unique" — the two majors cannot
   be held together, since both are 9 courses drawn from one pool. A planner must present them as
   alternatives and should tell a student which one their plan is closer to. The same holds for the
   two minors.
10. **Whether German Studies and German count as the same "discipline"** for the rule "A student may
    not elect a minor in the discipline in which he or she is majoring" (college-rules p. 12) is not
    stated anywhere. It matters directly: German Studies major + German minor is a combination a
    student would plausibly ask for, and the catalogue neither permits nor forbids it.
11. **Catalogue typographic errors, reproduced verbatim above** so that a code/title comparison is
    not read as a mismatch: "GER 357 Internshp" (p. 122); "Adv. German Americans/Social Justic"
    (p. 121); "Maybe repeated" for "May be repeated" (GER 344, p. 121); "German ¬speaking" with a
    stray hyphen character (GER 326, p. 121); "interpretating" in GEO 240 on p. 117. Most
    consequentially, the published catalogue still contains **unreviewed editing markers**
    — "[AS1.1]" in GER 243 (p. 120), "[AS2.1]" in GER 248 (p. 120), "[AS4.1]" in GER 343 (p. 121) and
    "[AS6.1]" in GER 345 (p. 121). Their presence means these four descriptions were still being
    revised when the catalogue was published, so their prerequisites and Core designations are the
    least trustworthy in the section.
12. **GER 323's prerequisite is stated two different ways within three pages.** GER 323 (p. 121)
    requires "GER 218, and at least one more 200-level course above GER 218"; GER 328 (p. 121)
    requires "GER 218 and at least one more upper-division course at the 200-level above 218";
    GER 326 (p. 121) requires "GER 218 and at least one more upper-division courses at the 200-level".
    GER 326's version omits "above 218" entirely, so on its face GER 217 would satisfy it. I read all
    three as the same rule — "above GER 218" — because the other two state it explicitly and the
    courses are parallel advanced versions, but a strict parser will produce three different
    prerequisite graphs. Registrar should confirm GER 326.

---

## Program 2

### name
German Studies

### type
minor

### pages
119 (requirements); 119–122 (course descriptions)

### verbatim

- "German Studies Minor: 5 courses, a minimum of 3 in German, not including 115 and 116." (p. 119)
- "Up to 2 courses may be taken in English from the following: GER 222, GER 243, HIS 327, HIS 349, HIS 354, HIS 355, MUS 232, PHI 163, PHI 224, PHI 246, PHI 325, and other courses by petition." (p. 119)
- "Total of 5 minor courses." (p. 119)

### requirements

1. `3 units from GER, courses in German, excluding GER 115, GER 116, GER 201` — unit_value 3.0 — status **ambiguous** (same undefined "in German"; see ambiguity 1) — p. 119.
2. `2 of: GER 222, GER 243, HIS 327, HIS 349, HIS 354, HIS 355, MUS 232, PHI 163, PHI 224, PHI 246, PHI 325, <other courses by petition>` — unit_value up to 2.0, **capped not required** ("Up to 2 courses **may** be taken") — status **external** (petition branch) — p. 119.
3. `all of: <placement test administered by the Department of Modern Languages and Culture>` — unit_value 0 — status **external** — p. 118.

No culminating experience. No 300-level requirement. No GER 457/471 requirement. A student who takes
no English courses must take five German courses ("a **minimum** of 3 in German").

### alternatives

**Line 1 — the same Pool G as the major**, each course listed individually: GER 217 (p. 119),
GER 218 (p. 119), GER 223 (p. 119), GER 226 (p. 119), GER 228 (p. 119–120), GER 241 (p. 120),
GER 244 (p. 120), GER 245 (p. 120), GER 248 (p. 120), GER 260 (p. 120, `open`), GER 301 (p. 120,
0.50 unit), GER 307 (p. 120, 0.50 unit), GER 322 (p. 120, see ambiguity 1), GER 323 (p. 121),
GER 326 (p. 121), GER 328 (p. 121), GER 341 (p. 121), GER 343 (p. 121, see ambiguity 1), GER 344
(p. 121), GER 345 (p. 121), GER 348 (p. 122), GER 357 (p. 122), GER 360 (p. 122, `open`), GER 370
(p. 122), GER 471 (p. 122).
Excluded: GER 115, GER 116 (requirement text, p. 119); GER 201 (own description, p. 119); GER 222 and
GER 243 sit in Pool E.

Repeatability alternatives identical to the major's list above — GER 223, 226, 228, 301, 323, 326,
328, 343, 344, 345 (pages 119–121), all requiring permission of instructor except GER 301, capped at
one repeat for a total of 1.0 unit.

**Line 2 — 11 named alternatives plus one open branch, fully expanded. Up to two may be taken, so
every 1- and 2-element combination of the following is permitted:**
1. GER 222 German Cinema (p. 119)
2. GER 243 Interdisciplinary Works (p. 120)
3. HIS 327 (p. 119)
4. HIS 349 (p. 119)
5. HIS 354 (p. 119)
6. HIS 355 (p. 119)
7. MUS 232 (p. 119)
8. PHI 163 (p. 119)
9. PHI 224 (p. 119)
10. PHI 246 (p. 119)
11. PHI 325 (p. 119)
12. `<other courses by petition>` (p. 119) — type **`open`**

### ambiguities

**Ambiguity 1 — "in German" is undefined, and GER 322 / GER 343 are unclassifiable.** Identical in
substance to the major's ambiguity 3 and resolved the same way: "in German" means taught in German
(decided by GER 222 and GER 243 appearing on the English list despite the GER prefix), and GER 343 is
most defensibly a German course (decided by "Students wishing for credit in German should register
for 343", p. 120), while GER 322's status is genuinely unresolved.

For a 5-course minor requiring only 3 in German, a misclassification is 20 percent of the minor and
can flip a plan from valid to invalid — for example GER 222 + GER 322 is already barred by the
mutual-exclusion rule (p. 120), but GER 222 + GER 343 + three German courses is valid under
sub-reading (i) and invalid under sub-reading (ii) only if GER 343 is counted as English, which would
make three English courses against a cap of two.

*A registrar would have to confirm:* the classification of GER 322 and GER 343.

**No arithmetic ambiguity.** The minor's figures agree: "5 courses" and "Total of 5 minor courses"
(p. 119), with 3 German + up to 2 English = 5.

### expected_planner_output

- **Exact set of course units required, counted:** 5.0 units.
  - 3 courses in German from Pool G, excluding GER 115, GER 116, GER 201 — 3.0
  - 0 to 2 courses in English from Pool E — up to 2.0; German courses fill any unused English slots
  - a plan with no English courses is 5 German courses
- **catalogue_total:** "Total of 5 minor courses." (p. 119)
- **derived_total:** 5.0
- **total_matches:** yes. 3 + 2 = 5, and the sentence's own "5 courses" agrees with the stated total —
  in contrast to both majors.
- **cognates:** none required. Nine of the eleven English-list options are non-GER courses but are
  counted inside the minor total, not as cognates.
- **core_overlap:** the same per-course statements as for the major (see Program 1), applying to
  whichever courses the student chooses. Worth showing a student: GER 115 and GER 116, which fill the
  World Languages two-course sequence outright, **cannot count toward the minor**, so a student who
  satisfies WL with 115+116 must build all five minor courses from GER 217 upward.
- **free_electives:** 35 − 5 = **30 units**, upper bound on units outside the minor. Core
  double-counting is substantial for the GER courses whose descriptions state it (S, CP, W2, LA
  slots) but is not stated for nine of the eleven English-list options, so the extent is undetermined.
- **blocking_conditions:**
  - Placement test mandatory for students with more than one year of high-school German (p. 118);
    placement bands as quoted for the major.
  - "Failure to follow the appropriate sequence may jeopardize receipt of credit." (p. 118)
  - By-pass credit and Advanced Placement clauses (p. 118), both requiring the student to act
    (application to the Registrar).
  - Prerequisite chain as for the major (pages 119–122). **Because the minor has no 300-level
    requirement, the shortest valid path is GER 217, GER 218 and one 200-level course above 218, plus
    two English courses** — three German courses, the minimum. That path is two stages deep, against
    the major's four, and is the single most useful fact a planner can give a student comparing the
    minor to the major.
  - GER 222 / GER 322 mutual exclusion (p. 120).
  - GER 201 cannot count (p. 119).
  - GER 226 and GER 326 "Offered spring term" (p. 119, p. 121).
  - A student may not elect a minor in the discipline of their major (college-rules p. 12). Whether
    German and German Studies are the same discipline for this purpose is not stated.
  - At least 3 of the 5 courses must be unique to the minor (college-rules p. 12); at least 50 percent
    taken at Hanover (college-rules p. 11) — at least 3 of 5, which GER 226/326 and GER 357 work
    against; minimum 2.00 GPA in the minor (college-rules p. 12); formal declaration before graduation
    (college-rules p. 12).

### notes_for_reviewer

Notes 4 through 8 and 10 through 12 of Program 1 apply to the minor unchanged (the GER 322 / GER 343
classification problem; the 0.50-unit GER 301 and GER 307; the GER 201 trap; the nine undescribed
English-list courses; the three Core-list contradictions including the non-existent GER 227 and
GER 321; the German/German Studies discipline question; the catalogue's typographic errors and
unreviewed "[AS…]" editing markers; the inconsistent GER 326 prerequisite). In addition:

1. **The German Studies minor is the loosest program in this section** — three German courses, no
   300-level floor, no culminating experience, and two slots fillable from history, music or
   philosophy. A planner should show a student that it can be completed in three German courses
   (GER 217, GER 218, one course above 218) plus two outside courses, which is materially easier than
   the German minor's four German courses.
2. **Every German minor satisfies the German Studies minor.** German minor: minimum 4 German, up to 1
   English. German Studies minor: minimum 3 German, up to 2 English (p. 118 vs p. 119). Both total 5.
   A student may declare up to two minors (college-rules p. 11) but at least 3 courses in each must be
   unique (p. 12), and a 5-course program cannot yield 3 unique courses against a 5-course
   near-identical program. Present them as alternatives, not as two minors.
3. **GER 471 Senior Thesis is textually eligible toward the minor's three German courses** — it is a
   GER course in which the student writes "an extensive paper in German" (p. 122) and nothing excludes
   it. A planner that reserves GER 471 for majors is adding a rule the catalogue does not state.
4. **Whether by-pass or AP credit counts toward the minor's three German courses is not stated.**
   Page 118 says the by-pass credit "will satisfy the World Language and Culture requirement (CCR)"
   and says nothing about major or minor counting. With only three German courses required, a single
   course of credit is a third of the German requirement — the most consequential unresolved point for
   this program.
5. **No committee or departmental approval is stated for either German Studies program**, unlike
   Gender Studies (p. 114). A planner should not gate either behind an approval the catalogue does not
   impose — the only approvals named are the placement test, the by-pass application to the Registrar,
   course-repeat permission from instructors, and the open petition route for English courses.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| FRE 457 | none printed | 1 unit (default, p.54) | 114 |
| GEO 240 | Prerequisite: Permission of instructor. Not open to students with credit in GEO 239. Offered May Term of alternate years. | 1 unit (default, p.54) | 116 |
| GEO 357 | none printed | 1 unit (default, p.54) | 118 |
| GEO 457 | Prerequisite: Permission of instructor. | 1 unit (default, p.54) | 118 |
| GER 115 | none printed | 1 unit (default, p.54) | 119 |
| GER 116 | Prerequisite: GER 115 or placement into 116. | 1 unit (default, p.54) | 119 |
| GER 201 | Prerequisite: GER 116 or permission of instructor. May be repeated for up to 1 unit. 0.25 credit. | 1 unit (default, p.54) | 119 |
| GER 217 | Prerequisite: GER 116 or placement into 217. | 1 unit (default, p.54) | 119 |
| GER 218 | Prerequisite: GER 217 or placement into 218. | 1 unit (default, p.54) | 119 |
| GER 222 | none printed | 1 unit (default, p.54) | 119 |
| GER 223 | Prerequisite: GER 218. May be repeated for credit with permission of instructor. | 1 unit (default, p.54) | 119 |
| GER 226 | Offered spring term. Prerequisite: GER 218. May be repeated for credit with permission of instructor. | 1 unit (default, p.54) | 119 |
| GER 227 | no course entry in the 2026-27 catalogue | | |
| GER 228 | Prerequisite: 218. May be repeated for credit with permission of instructor. | 1 unit (default, p.54) | 119 |
| GER 241 | Prerequisite: GER 218. | 1 unit (default, p.54) | 120 |
| GER 243 | Offered with rotating topics on literature, music, [AS1.1]philosophy, politics, science, technology and more. | 1 unit (default, p.54) | 120 |
| GER 244 | Prerequisite: GER 218. | 1 unit (default, p.54) | 120 |
| GER 245 | Offered with rotating topics examining the boundaries (and the crossing of boundaries) in language, culture, genre, gender, race, class and/or societies in literary works from the German-speaking world. Prerequisite: | 1 unit (default, p.54) | 120 |
| GER 248 | Prerequisite: | 1 unit (default, p.54) | 120 |
| GER 260 | none printed | 1 unit (default, p.54) | 120 |
| GER 301 | Prerequisite: GER 218 or permission of the instructor. May be repeated one time for a total of 1.0 unit. 0.50 unit. | 0.50 unit (stated) | 120 |
| GER 307 | none printed | 0.5 unit (Directed Study 307, p.54) | 120 |
| GER 321 | no course entry in the 2026-27 catalogue | | |
| GER 322 | Students cannot receive credit for both 222 and 322. Prerequisite 218. | 1 unit (default, p.54) | 120 |
| GER 323 | none printed | 1 unit (default, p.54) | 45 |
| GER 326 | Offered spring term. Prerequisite: GER 218 and at least one more upper-division courses at the 200-level. May be repeated for credit with permission of instructor. | 1 unit (default, p.54) | 121 |
| GER 328 | Prerequisite: GER 218 and at least one more upper-division course at the 200-level above 218 May be repeated for credit with permission of instructor. | 1 unit (default, p.54) | 121 |
| GER 341 | none printed | 1 unit (default, p.54) | 31 |
| GER 343 | none printed | 1 unit (default, p.54) | 47 |
| GER 344 | none printed | 1 unit (default, p.54) | 31 |
| GER 345 | none printed | 1 unit (default, p.54) | 31 |
| GER 348 | none printed | 1 unit (default, p.54) | 45 |
| GER 357 | none printed | 1 unit (default, p.54) | 122 |
| GER 360 | none printed | 1 unit (default, p.54) | 122 |
| GER 370 | none printed | 1 unit (Directed Study 370, p.54) | 122 |
| GER 457 | no course entry in the 2026-27 catalogue | | |
| GER 471 | none printed | 1 unit (default, p.54) | 122 |
| HIS 327 | no course entry in the 2026-27 catalogue | | |
| HIS 349 | Offered alternate years. | 1 unit (default, p.54) | 131 |
| HIS 354 | none printed | 1 unit (default, p.54) | 131 |
| HIS 355 | none printed | 1 unit (default, p.54) | 131 |
| MUS 232 | Prerequisite: 231. | 1 unit (default, p.54) | 143 |
| PHI 163 | none printed | 1 unit (default, p.54) | 148 |
| PHI 224 | Prerequisite: Sophomore standing or 100-level philosophy course. | 1 unit (default, p.54) | 149 |
| PHI 246 | Prerequisite: Sophomore standing or 100-level philosophy course. | 1 unit (default, p.54) | 150 |
| PHI 325 | none printed | 1 unit (default, p.54) | 150 |
