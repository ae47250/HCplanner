# Derived Requirements — French (catalogue pages 112–114)

Source file: `/home/claude/review/sections/french.txt`
Shared frame used: `college-rules.txt` (35 course units, p.7; major rules, p.8; minor rules, pp.11–12; By-Pass Credit, p.12), `core-rules.txt` (Core slot structure, pp.27–29).

**Programs found in this section: 2**
1. French, B.A. (major)
2. French minor

**No track or concentration.** The French section defines no tracks. "French" appears in the college's list of majors (college-rules.txt, p.9) and in its list of minors (college-rules.txt, p.11). The catalogue names no B.S. option, so by college-rules.txt p.10 the major is a B.A.

**Boundary note.** Catalogue p.112 is shared with the whole of the First-Year Experience section (FY 101) above, and p.114 continues into Gender Studies below. Only the paragraphs from the "French / Faculty: Kirkland" heading through FRE 471 belong to French. **The Gender Studies requirement text on p.114 ("Major: GNDS 111; GNDS 471; and any seven others...") is not claimed here.**

**Placement and by-pass framework (applies to both programs).** Verbatim:
- "Students with one or more years of high school foreign language experience and who wish to continue that same language at Hanover MUST take the placement test administered by the Department of Modern Languages and Culture before enrolling in a language course." (p.112)
- "Students who have had two years or less of high school French can place into 115, 116, 217, 218 or above 218. Students who have had three years or more of high school French must start at 116 or above depending upon placement test results." (p.112)
- "Failure to follow the appropriate sequence may jeopardize receipt of credit." (p.112)
- "By-pass credit opportunity: Students who place directly into 218, and who earn a grade of B or better for the course will receive credit for 217 upon application to the Registrar. In order to fulfill the World Languages and Cultures (WL) CCR, these students must take an advanced level course after completing 218. Students who place above 218 and who subsequently enroll in an advanced level course and earn a grade of B or better will receive credit for the appropriate prerequisite course upon application to the Registrar. In order to fulfill the WL CCR, these students must take a second advanced level course. Only courses taught in the respective language count towards satisfying the World Language CCR." (p.112)

**The eligible FRE course pool (p.112–114), with the major/minor exclusions applied.** The section describes 24 FRE courses. Three are excluded from both the major and the minor by name — 115, 116, 222 (p.112). The remaining 21, by level:
- 100-level: FRE 161 (the only countable 100-level French course)
- 200-level: FRE 217, 218, 227, 228, 239, 240, 260 (Special Topics)
- 300-level: FRE 307 (Directed Study), 310, 311, 312, 320, 332, 335, 336, 360 (Special Topics), 370 (Directed Study)
- 400-level: FRE 423, 457 (Internship), 471 (Senior Thesis)

---

## Program 1

### name
French (major)

### type
major-BA

### pages
112 (requirements, placement, by-pass credit); 112–114 (course descriptions and prerequisites)

### verbatim
- "Major: 8 French courses, not including 115, 116, or 222, at least 3 of which must be at or above the 300 level; 457 or 471 (culminating experience). Total of 9 major courses." (p.112)
- "FRE 222 French Cinema - Taught in English ... Counts for Film Studies minor. Does not count toward French major or minor. Students cannot receive credit for both 222 and 312." (p.113)
- "FRE 457 Internship - Academic internship as the culminating experience." (p.114)
- "FRE 471 Senior Thesis - Each student will choose a topic, carry out the necessary research and write an extensive paper in French." (p.114)
- "Majors and minors are encouraged to participate in an off-campus study program in a francophone area if at all possible." (p.112)

### requirements
1. `8 units from FRE`, filter: excluding FRE 115, FRE 116 and FRE 222 — unit_value 8 — status **exact** as to the count and the exclusions (p.112)
2. `all of: <at least 3 of those 8 at or above the 300 level>` — a level floor on line 1, not an additional requirement — unit_value 0 — status **ambiguous** (see A2: whether the culminating course counts toward the three) (p.112)
3. `1 of: FRE 457, FRE 471` (culminating experience) — unit_value 1 — status **ambiguous** as to whether it sits inside or outside the 8 (see A1), **external** as to access (FRE 457 is an "Academic internship", which the catalogue elsewhere gates on advisor permission for every comparable course) (pp.112, 114)
4. `all of: <placement test, for any student with one or more years of high school French>` — a gate, not a course — unit_value 0 — status **external** (p.112)

Derived count: 8 + 1 = **9 units**.

### alternatives

**Line 1 — eight French courses. The complete eligible pool, with the catalogue's own titles:**

*Countable at the 100 level (1 course):*
1. FRE 161 Francophone Multiculturalism (p.112)

*Countable at the 200 level (7 courses):*
2. FRE 217 Intermediate French (p.113)
3. FRE 218 Advanced Intermediate French (p.113)
4. FRE 227 Off-Campus French Conversation (p.113)
5. FRE 228 On-Campus French Conversation (p.113)
6. FRE 239 French Civ. & Culture before 1900 (p.113)
7. FRE 240 Contemp. French Business & Culture (p.113)
8. FRE 260 Special Topics (p.113) — type `open`, no stated content

*Countable at or above the 300 level (11 courses, any 3 of which can satisfy line 2):*
9. FRE 307 Directed Study (p.113) — type `open`; **0.5 unit** ("Directed Study courses (307, 1/2 unit; 370, one unit)", p.54) [G21]
10. FRE 310 Studies in French Lit & Culture (p.113)
11. FRE 311 Studies in Francophone Lit & Cult (p.113)
12. FRE 312 French Film Studies (p.113)
13. FRE 320 Introduction to French Literature (pp.113–114)
14. FRE 332 17th and 18th Century French Lit. (p.114)
15. FRE 335 19th Century French Literature (p.114)
16. FRE 336 20th Century French Literature (p.114)
17. FRE 360 Special Topics (p.114) — type `open`
18. FRE 370 Directed Study (p.114) — type `open`
19. FRE 423 French Middle Ages & 16th Cent (p.114)

*Explicitly excluded from the major (3 courses):*
- FRE 115 Beginning French I (p.112) — "not including 115, 116, or 222" (p.112)
- FRE 116 Beginning French II (p.112) — same
- FRE 222 French Cinema (p.113) — excluded twice: by the major sentence (p.112) and by its own description, "Does not count toward French major or minor" (p.113)

**Repeatability (type `open`):** "Fre 227 may be repeated once for credit." (p.113) — a bounded repeat, the only one in the French section, and the catalogue does not say whether the repeat counts toward the major.

**Line 3 — culminating experience (closed list of 2):**
1. FRE 457 Internship — "Academic internship as the culminating experience." (p.114)
2. FRE 471 Senior Thesis — "Each student will choose a topic, carry out the necessary research and write an extensive paper in French." (p.114)

**By-pass credit alternatives (type `open`, affecting how the 8 are reached):**
1. Place directly into 218 + grade of B or better in 218 → "will receive credit for 217 upon application to the Registrar" (p.112). The student gains FRE 217 as a counted unit without taking it.
2. Place above 218 + enrol in an advanced level course + grade of B or better → "will receive credit for the appropriate prerequisite course upon application to the Registrar" (p.112). Which course is credited is determined by placement, not stated.
Both routes require an application to the Registrar, and the general rule limits them: "Students so enrolled in an advanced course may be awarded credit for one, but no more than one, of the bypassed prerequisite course(s)" (college-rules.txt, p.12).

**Off-campus study:** encouraged, not required — "Majors and minors are encouraged to participate in an off-campus study program in a francophone area if at all possible." (p.112). FRE 227 is "Conducted in a French-speaking country" (p.113) and is the one course that embodies this.

### ambiguities

**A1 — Is the culminating experience one of the 8, or a 9th course?**

Reading 1: A 9th. The requirement reads "8 French courses, not including 115, 116, or 222, at least 3 of which must be at or above the 300 level; 457 or 471 (culminating experience). Total of 9 major courses." (p.112) — 8 + 1 = 9.

Reading 2: One of the 8, with the 9th being something unstated.

- **Settled by the catalogue (checked Dec 21, 2026):** Nine courses: eight French courses plus FRE 457 or 471 as a ninth. Evidence: '8 French courses, not including 115, 116, or 222 ...; 457 or 471 (culminating experience). Total of 9 major courses.' (p.112) [Q066]

**A2 — Does the culminating course count toward "at least 3 ... at or above the 300 level"?**

Reading 1: No. The level floor is attached grammatically to the 8 — "8 French courses ... at least 3 of which must be at or above the 300 level" — where "of which" refers to the eight. So three of the eight must be 300+ *in addition to* the 400-level culminating course, giving a minimum of four courses at or above the 300 level overall.

Reading 2: Yes. FRE 457 and FRE 471 are 400-level, hence "at or above the 300 level", so taking one satisfies part of the floor and only two of the eight need be 300+.

Judgement: **Reading 1 is correct.** The deciding words are "of which", whose antecedent is unambiguously "8 French courses"; the culminating experience is introduced after a semicolon and is grammatically outside that set. Reading 2 also conflicts with A1: if the culminating course is not one of the eight, it cannot be one of "3 of which".

- **Settled by the catalogue (checked Dec 21, 2026):** Three of the eight (not counting the culminating course) must be 300-level or above. Evidence: '8 French courses ... at least 3 of which must be at or above the 300 level; 457 or 471 (culminating experience).' (p.112) [Q067]

**A3 — Is FRE 161 countable toward the major, and is there a cap on 100-level courses?**

Reading 1: Yes, countable, with no cap. The exclusion list is exactly "115, 116, or 222" (p.112); FRE 161 is not on it, and the French section states no 100-level cap.

Reading 2: 100-level courses should be capped by analogy with the English major ("No more than one 100-level course may count toward the major", p.103).

Judgement: **Reading 1 is correct.** The French major sentence names its exclusions exhaustively and imposes only one filter beyond them (the 300-level floor). The English rule is a rule of the English section, and the catalogue states level caps where it wants them — compare the Environmental Science minor's "no more than two 16X courses" (p.109) and the English minor's "No more than one 100-level course" (p.103). Nothing for a registrar to confirm; flagged because a planner that generalises the English cap will wrongly reject a plan containing FRE 161. Note the practical ceiling anyway: FRE 161 is the only countable 100-level French course, so at most one 100-level unit can appear.

**A4 — Does FRE 312 count toward the French major?**

Reading 1: Yes. The exclusion list is "115, 116, or 222" (p.112). FRE 312's own description does **not** carry the sentence "Does not count toward French major or minor" that FRE 222's does (p.113) — the drafter wrote that sentence for 222 and not for 312, on the same page, in two otherwise near-identical descriptions.

Reading 2: No, because FRE 312 is also "Taught in English" (p.113) and the section says "Only courses taught in the respective language count towards satisfying the World Language CCR" (p.112).

Judgement: **Reading 1 is correct.** The decisive contrast is the presence of "Does not count toward French major or minor" under FRE 222 and its absence under FRE 312 (both p.113); the two descriptions are otherwise almost word-for-word identical ("Taught in English, a survey course examining French cinema from its 19th century pioneers to the innovative New Wave directors of the 1950s to contemporary filmmakers"), differing in that FRE 312 adds "Students will write papers in French." That added clause is the stated reason 312 counts and 222 does not. Reading 2 confuses two different rules: the WL **CCR** rule governs Core credit, not major credit, and the section applies it to the CCR only.

- **Settled by the catalogue (checked Dec 21, 2026):** FRE 312 counts toward the major. Only 115, 116 and 222 are excluded. Evidence: '8 French courses, not including 115, 116, or 222' (p.112); FRE 222 alone says 'Does not count toward French major or minor.' (p.113) [Q068]

**A5 — Does FRE 227's permitted repeat count twice toward the major?**

Reading 1: Yes. "Fre 227 may be repeated once for credit." (p.113) and the major counts "8 French courses" with no stated bar on repeats.

Reading 2: No. The college's general rule is "A maximum of one course unit will be used for all attempts" for repeated courses (college-rules.txt, p.15).

Judgement: **Reading 2 is correct, and the tension is real.** The college-level repeat rule (college-rules.txt, p.15) is about *repeating* a course — retaking the same content, where only one unit counts — whereas FRE 227 is an off-campus conversation course whose content differs by destination and term, which is why the catalogue grants a single repeat "for credit". The English section shows the drafter knows how to say a repeat counts toward a program ("May be repeated for additional credit, including additional credit toward the major or minor in English", p.107); the French section says no such thing about FRE 227. On the text as written, the safer reading is that the second FRE 227 earns credit toward the 35 but its status toward the 8 is unstated.

- **Registrar question, the catalogue reads two ways (checked Dec 21, 2026):** Department rule says a second FRE 227 earns credit; college rule says repeats count one unit in total. The catalogue does not say which wins. Evidence: 'Fre 227 may be repeated once for credit.' (p.113) vs 'A maximum of one course unit will be used for all attempts' (p.15) [Q069]

### expected_planner_output

- **exact set of course units required (counted):** 9 units. 8 FRE units excluding FRE 115, FRE 116 and FRE 222, of which at least 3 at or above the 300 level; plus 1 of {FRE 457, FRE 471}. **No individual course is named as required** — the French major, like the English and Film Studies minors, has no mandatory anchor course.
- **catalogue_total:** "Total of 9 major courses." (p.112)
- **derived_total:** 9.0 units if FRE 307 is not used; 8.5 units if FRE 307 (0.5 unit, p.54) fills one of the eight. [G21]
- **total_matches:** yes (8 + 1 = 9) when every course is a full unit. FRE 307 is 0.5 unit by the college rule "Directed Study courses (307, 1/2 unit; 370, one unit)" (p.54); all other FRE courses carry the one-unit default (p.54). Whether a half-unit FRE 307 fills one of the "8 French courses" is not stated; a planner should count it as 0.5 and ask the department. [G21]
- **cognates:** **none.** Every required unit is FRE-prefixed. The section names no cognate, no outside-department requirement and no "or equivalent". Contrast the Environmental Science tracks, three of which state cognates explicitly (p.109).
- **core_overlap** (only where the catalogue states it):
  - WL Knowledge / WL CCR — "Partially satisfies the WL Knowledge in the Hanover Core. Partially satisfies WL CCR." is stated for FRE 115, 116 (p.112), 217, 218, 227, 228, 239, 240 (p.113), 310, 311 (p.113), 320 (pp.113–114), 332, 335, 336 (p.114) and 423 (p.114). The Core requires "World Languages (WL): 2-course sequence (2 units)" (core-rules.txt, p.28), and each French course is only a *partial* satisfaction, consistent with a two-course sequence.
  - FRE 161: "Partially satisfies the HS Knowledge in the Hanover Core. Satisfies the CP Skills in the Hanover Core. Partially satisfies HS CCR. Satisfies CP ACE." (p.112) — **not** a WL course, despite being a French course. The only countable 100-level French course carries HS and CP instead.
  - FRE 312: "Partially satisfies the LA Knowledge in the Hanover Core. Satisfies the W1 Skills in the Hanover Core. Partially satisfies LA CCR. Satisfies W1 ACE." (p.113) — LA and W1, **not** WL.
  - FRE 222 (excluded from the major): same attributions as 312 (p.113).
  - FRE 260, 307, 360, 370, 457, 471: **no Core attribution stated** (pp.113, 114).
  - **The decisive negative rule:** "Only courses taught in the respective language count towards satisfying the World Language CCR." (p.112). FRE 222 and FRE 312 are "Taught in English" (p.113), so neither advances the WL CCR. FRE 161's description does not say what language it is taught in, and it claims HS/CP rather than WL (p.112) — consistent with it being taught in English.
  - **Consequence a planner must show:** a French major can satisfy WL inside the major (any two of the WL-bearing courses), and can pick up CP via FRE 161 or W1 via FRE 312 — but a student who builds the major heavily out of FRE 161 and FRE 312 may finish the major without completing the WL sequence.
  - By-pass interaction with the Core: "In order to fulfill the World Languages and Cultures (WL) CCR, these students must take an advanced level course after completing 218" and, for students placing above 218, "must take a second advanced level course." (p.112). So by-pass credit advances the major but does **not** by itself discharge the WL CCR.
- **free_electives:** 35 − 9 = **26**, stated as an **upper bound** (Core double-counting undetermined; the WL sequence alone is 2 units the major can absorb). Subtract a further 0.5 for FY 101 if not waived (p.112).
- **blocking_conditions:**
  - **Placement test, mandatory:** "Students with one or more years of high school foreign language experience and who wish to continue that same language at Hanover MUST take the placement test administered by the Department of Modern Languages and Culture before enrolling in a language course." (p.112) — a gate before the first course, not after.
  - **Placement floors:** two years or less of high school French → may place into 115, 116, 217, 218 or above 218; three years or more → "must start at 116 or above depending upon placement test results." (p.112). A three-year student is therefore barred from FRE 115 — which is excluded from the major anyway.
  - **Credit at risk if the sequence is broken:** "Failure to follow the appropriate sequence may jeopardize receipt of credit." (p.112).
  - **Course prerequisite chain:** FRE 116 "Prerequisite: Fre 115 or placement into 116" (p.112); FRE 217 "Prerequisite: Fre 116 or placement into 217" (p.113); FRE 218 "Prerequisite: Fre 217 or placement into 218" (p.113); FRE 227 "Prerequisite: successful completion of 218 and permission of instructor" (p.113); FRE 228 "Prerequisite: successful completion of 218" (p.113). So FRE 218 gates both conversation courses, and FRE 115→116→217→218 is a four-term ladder for a beginner — of which only 217 and 218 count toward the major.
  - **Ordering rule between the two conversation courses:** "After taking Fre 227, Fre 228 cannot be taken for credit." (p.113) and "May precede Fre 227, but may not be taken after Fre 227." (p.113) — FRE 228 must come before FRE 227 or not at all. A planner that offers 228 to a student who has taken 227 is offering a course that earns no credit.
  - **Alternate-year offering:** FRE 228 "Offered alternate years." (p.113). It is the only French course with a stated offering frequency, and it is one of only two conversation courses.
  - **No stated prerequisite** for FRE 161, 239, 240, 310, 311, 312, 320, 332, 335, 336 or 423 — so the 300-level courses that satisfy the level floor are, on the catalogue text, open. **Flag: it is implausible that FRE 332/335/336/423 (literature courses taught in French) have no language prerequisite; the catalogue simply does not state one.** FRE 320 is described as preparing "students for more extensive readings in advanced French literature courses" (pp.113–114), which implies a sequence the catalogue does not mandate.
  - **By-pass credit requires a B or better and an application to the Registrar** (p.112), and the college caps it at one bypassed course (college-rules.txt, p.12).
  - Shared frame: 2.0 GPA in the major; "No more than two courses in which a student has earned a grade in the D range may be counted toward the fulfillment of a major"; "At least 50 percent of courses in a major area of study must be taken at Hanover College" (college-rules.txt, p.8) — material because FRE 227 is "Conducted in a French-speaking country" (p.113) and the section encourages off-campus study (p.112); at most 4.5 of the 9 may be earned off campus.
  - First major must be declared "no later than the Friday before Winter Term Break of the sophomore year" (college-rules.txt, p.8).
  - No Pass-Fail on major courses or courses in the department of the major (college-rules.txt, p.15).

### notes_for_reviewer
- **The 300-level floor and the culminating experience (A2) is the finding most likely to change a plan.** On the correct reading a French major needs three 300+ courses *plus* FRE 457/471, i.e. four units at or above the 300 level out of nine. A planner reading the floor as satisfied in part by FRE 471 will validate plans one 300-level course short. Of the 11 countable 300+ courses, three are Special Topics or Directed Study (307, 360, 370) with no stated content, so the genuinely substantive 300+ pool is eight courses taught by a department listed with **one faculty member** ("Faculty: Kirkland", p.112). Scheduling three or four of them is the practical constraint, and the catalogue gives offering frequency for none of them.
- **The French major's arithmetic convention is the opposite of English's, on adjacent pages.** English Literary Studies counts its culminating experience *inside* the ten (p.103); French counts its culminating experience *outside* the eight (p.112). A requirements map that applies one convention to both will be wrong about one of them.
- **FRE 222 versus FRE 312 is a two-way trap.** FRE 222 is excluded from the French major and minor (p.113) but counts for the Film Studies minor (p.113); FRE 312 counts for *both* (p.113); and the two are mutually exclusive for credit — "Students cannot receive credit for both 222 and 312" (p.113). A student pursuing the French major and the Film Studies minor should take 312, not 222 — but then the same unit serves both programs, and with 9 and 5 courses respectively the 3-unique-courses rule (college-rules.txt, p.12) must be checked.
- **FRE 161 is a French course that satisfies HS and CP, not WL** (p.112). A planner that assumes every FRE course advances the World Language sequence will over-credit a student by up to two units of Core progress.
- **FRE 228 must precede FRE 227 or be forgone** (p.113), and FRE 228 is offered only in alternate years. This is the only hard ordering rule between two optional courses in the French section and it is stated twice, in two different wordings, in the same two descriptions.
- **FRE 227's single permitted repeat (p.113) has unstated major status** — see A5. Unresolved on the text.
- **FRE 307 is 0.5 unit** (college rule, p.54: "Directed Study courses (307, 1/2 unit; 370, one unit)"); every other FRE course is one unit by the default (p.54). The 9-unit figure holds only if FRE 307 is not counted as one of the eight. [G21]
- **The 300-level literature courses show no prerequisites** (pp.114), which cannot be right for courses taught in French to students who may have placed in at 217. A reviewer should confirm against the department whether FRE 320 is a de facto gateway to 332/335/336/423 — the description's own words, "This course will prepare students for more extensive readings in advanced French literature courses" (pp.113–114), suggest it is.
- **"Fre" versus "FRE".** The section writes the prefix as "Fre" inside prerequisite sentences ("Prerequisite: Fre 115 or placement into 116", p.112) and as "FRE" in course headings. Case-sensitive matching will drop every prerequisite.

---

## Program 2

### name
French minor

### type
minor

### pages
112 (requirements, placement, by-pass credit); 112–114 (course descriptions and prerequisites)

### verbatim
- "Minor: 5 French courses, not including 115, 116, or 222. Total of 5 minor courses." (p.112)
- "FRE 222 French Cinema - ... Does not count toward French major or minor." (p.113)
- "Majors and minors are encouraged to participate in an off-campus study program in a francophone area if at all possible." (p.112)

### requirements
1. `5 units from FRE`, filter: excluding FRE 115, FRE 116 and FRE 222 — unit_value 5 — status **exact** (p.112)
2. `all of: <placement test, for any student with one or more years of high school French>` — a gate — unit_value 0 — status **external** (p.112)

Derived count: **5 units**.

### alternatives
The minor names **no** required course, imposes **no** level floor and requires **no** culminating experience. The eligible pool is identical to the major's line-1 pool — all 18 countable FRE courses listed in the framework section above:

FRE 161; 217; 218; 227; 228; 239; 240; 260; 307; 310; 311; 312; 320; 332; 335; 336; 360; 370; 423. *(19 entries listed; with FRE 457 and FRE 471 — discussed under A6 — the countable pool is 21.)*

Excluded: FRE 115, FRE 116, FRE 222 (p.112, restated for 222 at p.113).

Type `open`: FRE 260, 360 (Special Topics) and FRE 307, 370 (Directed Study) have no stated content (pp.113, 114). FRE 307 is 0.5 unit (p.54). [G39] FRE 227 "may be repeated once for credit" (p.113). By-pass credit for FRE 217 or a placement-determined prerequisite is available on the same terms as for the major (p.112).

### ambiguities

**A6 — Can FRE 457 and FRE 471 count toward the minor?**

Reading 1: Yes. They are French courses, and the minor's only filters are the count of five and the exclusion of 115, 116 and 222 (p.112).

Reading 2: No. FRE 457 is "Academic internship as the culminating experience" and FRE 471 is the senior thesis (p.114); a culminating experience belongs to the major, and the college requires one "in the major" (college-rules.txt, p.8), not in a minor.

Judgement: **Reading 1 is correct on the text, and this is a genuine gap.** The minor sentence excludes exactly three courses and nothing else; unlike English — where ENG 457 and ENG 471 are self-excluding because they require "senior major status" (p.108) — **neither FRE 457 nor FRE 471 states any prerequisite at all** (p.114). So the French section provides no mechanism that keeps a minor out of them.

- **Department question (checked Dec 21, 2026):** May a French minor take FRE 457 or FRE 471 and count it toward the minor? Evidence: Minor: '5 French courses, not including 115, 116, or 222.' (p.112); 'FRE 457 Internship - Academic internship as the culminating experience.' (p.114) [Q070]

**A7 — "5 French courses": is there a level requirement?**

Reading 1: No. The minor states a count and three exclusions, nothing more (p.112).

Reading 2: Some level distribution is implied by parallel with the major's "at least 3 ... at or above the 300 level".

Judgement: **Reading 1 is correct.** The major sentence and the minor sentence sit on consecutive lines of p.112 and the level floor appears in one and not the other. The drafter's practice elsewhere confirms the omission is deliberate: the English minor states both a 100-level cap and a survey cap (p.103), the Gender Studies minor states "four of which must be at or above the 200-level" (p.114), and the Environmental Science minor states a 16X cap (p.109). French states none.

**Consequence:** a French minor can be completed as FRE 161 + 217 + 218 + 239 + 240 — five courses, four at the 200 level and one at the 100 level, with no 300-level work. Nothing for a registrar to confirm; recorded because it is the lowest-level minor in the assigned sections and a planner should not invent a floor.

**A8 — Is FRE 161 countable, and is FRE 312 countable?**

Reading 1: Both yes. Neither is on the exclusion list, and FRE 312's description — unlike FRE 222's — does not say it fails to count toward the minor (p.113).

Reading 2: FRE 312 should be excluded alongside FRE 222, since both are taught in English and cover the same material.

Judgement: **Reading 1 is correct**, on the same evidence as A4: the sentence "Does not count toward French major or minor" appears under FRE 222 and not under FRE 312, in two otherwise near-identical descriptions on the same page (p.113), and FRE 312 adds "Students will write papers in French." A registrar would have to confirm only that this asymmetry is intended; the text is consistent about it, stating the exclusion for 222 in two separate places (pp.112, 113) and never for 312.

### expected_planner_output

- **exact set of course units required (counted):** 5 units, **none named**, from any FRE courses except 115, 116 and 222. No level floor, no distribution rule, no culminating experience.
- **catalogue_total:** "Total of 5 minor courses." (p.112)
- **derived_total:** 5.0 units if FRE 307 is not used; 4.5 units if FRE 307 (0.5 unit, p.54) is one of the five. [G39]
- **total_matches:** yes when all five are full units. FRE 307 is 0.5 unit (p.54); whether it fills one of the "5 French courses" is not stated, so count it as 0.5 and ask the department. [G39]
- **cognates:** none. All five units are FRE-prefixed; the section names no outside-department requirement.
- **core_overlap** (only where stated): identical attributions to those listed for the major — WL Knowledge partial + WL CCR partial for FRE 217, 218, 227, 228, 239, 240 (p.113), 310, 311 (p.113), 320 (pp.113–114), 332, 335, 336, 423 (p.114); HS partial + CP Skills + HS CCR partial + CP ACE for FRE 161 (p.112); LA partial + W1 Skills + LA CCR partial + W1 ACE for FRE 312 (p.113); nothing stated for FRE 260, 307, 360, 370, 457, 471 (pp.113–114).
  - "Only courses taught in the respective language count towards satisfying the World Language CCR." (p.112) — so FRE 312 does not advance WL even though it counts toward the minor.
  - **No cap is stated on how many minor courses may double-count with the Core.** The Environmental Studies minor states such a cap (p.111); the French minor does not. Do not transfer it.
- **free_electives:** 35 − 5 = **30**, stated as an **upper bound** (Core double-counting undetermined; the 2-unit WL sequence is fully absorbable by the minor). Subtract a further 0.5 for FY 101 if not waived (p.112).
- **blocking_conditions:**
  - Mandatory placement test for any student with one or more years of high school French, "before enrolling in a language course" (p.112).
  - Placement floors: three or more years of high school French → "must start at 116 or above" (p.112).
  - "Failure to follow the appropriate sequence may jeopardize receipt of credit." (p.112).
  - Prerequisite ladder: 116 ← 115 or placement (p.112); 217 ← 116 or placement; 218 ← 217 or placement; 227 ← "successful completion of 218 and permission of instructor"; 228 ← "successful completion of 218" (p.113). **Because FRE 115 and FRE 116 do not count toward the minor, a true beginner must take up to two non-counting courses before the minor's first countable unit.** A planner must show the minor as 5 counted units + up to 2 uncounted prerequisite units = up to 7 units of actual French.
  - "After taking Fre 227, Fre 228 cannot be taken for credit." (p.113); FRE 228 "Offered alternate years." (p.113).
  - FRE 227 requires "permission of instructor" and is "Conducted in a French-speaking country" (p.113).
  - By-pass credit: B or better plus application to the Registrar (p.112), capped at one course (college-rules.txt, p.12).
  - "A student may not elect a minor in the discipline in which he or she is majoring." (college-rules.txt, p.12) — a French major cannot add the French minor.
  - "At least 50 percent of courses in a minor area of study must be taken at Hanover College" (college-rules.txt, p.11) — at most 2 of 5 off campus, which constrains the encouraged francophone study (p.112) and FRE 227.
  - "A minimum cumulative grade-point average of 2.00 in the minor" (college-rules.txt, p.12).
  - "At least ... 3 courses for a minor must be unique." (college-rules.txt, p.12) — binding against the Film Studies minor, which admits FRE 222 and FRE 312; since FRE 222 does not count toward the French minor, only FRE 312 can be shared, so the two minors are compatible with 4 unique French courses.

### notes_for_reviewer
- **The hidden cost of the exclusions is the main thing a planner must surface.** FRE 115 and FRE 116 do not count toward the minor (p.112) but are prerequisites to FRE 217, which is itself the prerequisite to FRE 218 (pp.112–113). A beginner therefore needs up to 7 units of French to show 5 on the minor. **Remedy: the planner should display "5 counted + up to 2 prerequisite (uncounted)" and point the student to the placement test, which may remove one or both.**
- **FRE 457 and FRE 471 state no prerequisite** (p.114), so nothing in the French section stops a minor counting a senior thesis toward a minor — in contrast with English, where both internship and thesis require senior *major* status (p.108). Unresolved; flag rather than offer.
- **No level floor at all.** The French minor is the only program in the assigned sections that imposes neither a level floor nor a level cap nor a distribution rule. A planner must not import the English minor's 100-level cap or the major's 300-level floor.
- **FRE 312 counts toward the French minor but not toward the WL CCR** (pp.112, 113) — the same split as in the major, and the same risk of over-crediting Core progress.
- **"not including 115, 116, or 222" is stated once for the minor and the exclusion of 222 is restated in its own description** (pp.112, 113), but **FRE 222's exclusion is not restated for 312**, which is the asymmetry that carries the whole A8 reading. A reviewer comparing the two descriptions side by side should confirm the French faculty intend it.
- **The department lists one faculty member** ("Faculty: Kirkland", p.112) against 24 courses, of which 13 are at the 300 level or above and only one (FRE 228) has a stated offering frequency. For the minor this matters less than for the major, since the minor can be built entirely from the 200 level — but a planner cannot tell a student when any course runs.
- **"Fre" versus "FRE" case inconsistency** (pp.112–113) affects prerequisite parsing for the minor exactly as for the major.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| ENG 457 | Prerequisites: Senior major status and consent of advisor. | 1 unit (default, p.54) | 108 |
| ENG 471 | Proposals for Fall or Winter Term Senior Thesis, including preference for director, must be submitted to Chair for departmental approval before Winter Term registration of junior year (due dates announced annually). Prerequisite: senior major status. | 1 unit (default, p.54) | 108 |
| FRE 115 | none printed | 1 unit (default, p.54) | 112 |
| FRE 116 | Prerequisite: Fre 115 or placement into 116. | 1 unit (default, p.54) | 112 |
| FRE 161 | none printed | 1 unit (default, p.54) | 112 |
| FRE 217 | Prerequisite: Fre 116 or placement into 217. | 1 unit (default, p.54) | 113 |
| FRE 218 | Prerequisite: Fre 217 or placement into 218. | 1 unit (default, p.54) | 113 |
| FRE 222 | Students cannot receive credit for both 222 and 312. | 1 unit (default, p.54) | 113 |
| FRE 227 | Prerequisite: successful completion of 218 and permission of instructor. Fre 227 may be repeated once for credit. | 1 unit (default, p.54) | 113 |
| FRE 228 | Prerequisite: successful completion of 218. Offered alternate years. | 1 unit (default, p.54) | 113 |
| FRE 239 | none printed | 1 unit (default, p.54) | 113 |
| FRE 240 | none printed | 1 unit (default, p.54) | 113 |
| FRE 260 | none printed | 1 unit (default, p.54) | 113 |
| FRE 307 | none printed | 0.5 unit (Directed Study 307, p.54) | 113 |
| FRE 310 | none printed | 1 unit (default, p.54) | 113 |
| FRE 311 | none printed | 1 unit (default, p.54) | 113 |
| FRE 312 | Students cannot receive credit for both 222 and 312. | 1 unit (default, p.54) | 113 |
| FRE 320 | none printed | 1 unit (default, p.54) | 113 |
| FRE 332 | none printed | 1 unit (default, p.54) | 114 |
| FRE 335 | none printed | 1 unit (default, p.54) | 114 |
| FRE 336 | none printed | 1 unit (default, p.54) | 114 |
| FRE 360 | none printed | 1 unit (default, p.54) | 114 |
| FRE 370 | none printed | 1 unit (Directed Study 370, p.54) | 114 |
| FRE 423 | none printed | 1 unit (default, p.54) | 114 |
| FRE 457 | none printed | 1 unit (default, p.54) | 114 |
| FRE 471 | none printed | 1 unit (default, p.54) | 114 |
| FY 101 | Must be taken in the first semester after matriculation. This requirement will be waived for college- level transfer students who successfully completed (C- or above) a minimum of one fulltime term of classes after high school graduation. | 0.50 unit (stated) | 112 |
| GNDS 111 | none printed | 1 unit (default, p.54) | 115 |
| GNDS 471 | none printed | 1 unit (default, p.54) | 115 |
