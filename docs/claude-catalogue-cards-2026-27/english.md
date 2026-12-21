# Derived Requirements — English (catalogue pages 103–108)

Source file: `/home/claude/review/sections/english.txt`
Shared frame used: `college-rules.txt` (graduation: 35 course units, p.7; major/minor rules, pp.8, 11–12), `core-rules.txt` (Core slot structure, pp.27–29).

**Programs found in this section: 3**
1. English, B.A. — Literary Studies track
2. English, B.A. — Creative Writing track
3. English minor

**Program-shell note.** The catalogue defines one English major with a forced choice of track: "Students must select either the Literary Studies or Creative Writing track." (p.103). Because the two tracks have different required courses, different cognate exposure and different culminating-experience rules, they are adjudicated below as two separate declarable programs. The catalogue names no B.S. option for English, so by the college rule "If a major listed in the Catalog does not mention a Bachelor of Science option, the default is that the major leads to a Bachelor of Arts degree." (college-rules.txt, p.10) both tracks are B.A.

**Minor not claimed here.** `college-rules.txt` p.11 lists "creative writing" as a separately declarable minor. No requirement text for a Creative Writing *minor* appears anywhere in the English section; the English section's only minor is the English minor. Do not infer a Creative Writing minor from the Creative Writing *track*.

---

## Program 1

### name
English — Literary Studies track

### type
major-BA / track

### pages
103 (requirements); 105–108 (course descriptions and prerequisites)

### verbatim
- "Major: Students must select either the Literary Studies or Creative Writing track. No more than one 100-level course may count toward the major." (p.103)
- "Literary Studies Track: Ten English courses, including—240; not less than three or more than four of the following: 243, 244, 245, 246 and 247; one from 353, 354, and 356; either 461 or 471. Total of 10 English courses." (p.103)
- "ENG 471 Senior Thesis - ... Proposals for Fall or Winter Term Senior Thesis, including preference for director, must be submitted to Chair for departmental approval before Winter Term registration of junior year (due dates announced annually). Prerequisite: senior major status." (p.108)
- "ENG 353 Studies in Poetry - A seminar, primarily for junior English majors ... Prerequisites: junior major status or permission. May be repeated for additional credit, including additional credit toward the major or minor in English, with permission of the instructor." (p.107)

### requirements
1. `all of: ENG 240` — unit_value 1 — status **exact** (p.103)
2. `3 of: ENG 243, ENG 244, ENG 245, ENG 246, ENG 247` **or** `4 of: ENG 243, ENG 244, ENG 245, ENG 246, ENG 247` — unit_value 3 or 4 — status **ambiguous** (see Ambiguity A1) (p.103). The range itself is exact text ("not less than three or more than four"); what is ambiguous is how the residual elective count flexes.
3. `1 of: ENG 353, ENG 354, ENG 356` — unit_value 1 — status **external** (p.103 for the choice; p.107 for the gate: "Prerequisites: junior major status or permission")
4. `1 of: ENG 461, ENG 471` — unit_value 1 — status **external** (p.103; ENG 471 requires departmental approval of a proposal and senior major status, p.108; ENG 461 carries no stated prerequisite, p.108)
5. `N units from ENG` where N = 10 minus the units consumed by lines 1–4, i.e. 3 units if line 2 = four surveys, 4 units if line 2 = three surveys; filter: no more than one 100-level ENG course may count toward the major in total — unit_value 3 or 4 — status **ambiguous** (see A1) (p.103)
6. `all of: <at most one 100-level ENG course across the whole major>` — a cap, not an additive requirement — unit_value 0 — status **exact** (p.103)

Derived count: 1 + (3 or 4) + 1 + 1 + (4 or 3) = **10 ENG units** in either branch.

### alternatives
**Line 2 — survey block (closed list of 5, choose 3 or 4). All admissible sets, fully expanded:**

Choose-3 sets (10):
1. 243, 244, 245
2. 243, 244, 246
3. 243, 244, 247
4. 243, 245, 246
5. 243, 245, 247
6. 243, 246, 247
7. 244, 245, 246
8. 244, 245, 247
9. 244, 246, 247
10. 245, 246, 247

Choose-4 sets (5):
11. 243, 244, 245, 246
12. 243, 244, 245, 247
13. 243, 244, 246, 247
14. 243, 245, 246, 247
15. 244, 245, 246, 247

**Line 3 — junior seminar (closed list of 3):**
1. ENG 353 Studies in Poetry
2. ENG 354 Studies in Fiction
3. ENG 356 Studies in Drama

Type `open` sub-alternative: each of 353, 354, 356 "May be repeated for additional credit, including additional credit toward the major or minor in English, with permission of the instructor." (p.107) — so a student may satisfy line 3 and also consume line-5 elective slots with repeats of the same seminar number. Open-ended because the number of permitted repeats is not stated.

**Line 4 — culminating experience (closed list of 2):**
1. ENG 461 Senior Seminar
2. ENG 471 Senior Thesis

**Line 5 — residual English electives.** Open within the ENG prefix. Every ENG course listed in the section is eligible except as constrained by the 100-level cap and by course-level exclusions:
- 100-level (at most one may count, p.103): ENG 113, 160, 172, 173, 175, 176, 177, 178, 179, 181, 182, 183, 184, 185, 186
- 200-level: ENG 217, 218, 219, 224, 240 (already required), 243–247 (already in line 2), 251, 252, 253, 260
- 300-level: ENG 307, 321, 322, 324, 325, 326, 327, 332, 334, 336, 343, 347, 348, 350, 353, 354, 355, 356, 357, 358, 360, 370
- 400-level: ENG 457, 461, 471
- Type `open`: ENG 160/260/360 Special Topics and ENG 307/370 Directed Study carry no stated content, so the eligible set is not closed by the catalogue (pp.103, 106, 107, 108).
- Type `open`: ENG 348 Shakespeare in England and ENG 350 Florence of Dante & Petrarch require "Permission of the instructor" and are offered only in named off-campus terms in alternate years (p.107).
- Type `open`: ENG 358 "May be repeated for credit with permission of instructor." (p.108); ENG 348 "May be repeated for credit." (p.107); ENG 355 "May be repeated for additional credit, with permission of the instructor." (p.107)

### ambiguities

**A1 — Does the survey block absorb an elective slot, or add to the ten?**

Reading 1: The ten total is fixed and the survey range flexes *against* the free-elective residual. Three surveys → four free ENG electives; four surveys → three free ENG electives. Total is 10 either way.

Reading 2: The listed items are a floor and "not less than three or more than four" lets the fourth survey be *extra*, taking the major to 11 units when four are taken.

Judgement: **Reading 1 is correct.** The deciding words are "Total of 10 English courses." (p.103), which is stated after the whole enumeration and is not conditioned on the survey count. Reading 2 would make the stated total false for any student who takes four surveys. A registrar would have to confirm that the degree audit flexes the unspecified-elective bucket from 4 down to 3 when the fourth survey is taken, rather than hard-coding four elective slots.

**A2 — Is ENG 240 allowed to be the one permitted 100-level course, and is any 100-level course ever required?**

Reading 1: The 100-level cap is purely permissive — no 100-level course is required by any line, so a compliant plan may contain zero 100-level courses.

Reading 2: The cap implies an expectation that one 100-level course normally appears.

Judgement: **Reading 1 is correct.** "No more than one 100-level course may count toward the major" (p.103) is a ceiling, with no matching floor anywhere in the section. A planner that reserves a 100-level slot would overconstrain. Nothing for a registrar to confirm; flagged because a planner could mis-model a cap as a slot.

**A3 — Does a repeated seminar count twice toward the ten?**

Reading 1: Yes. "May be repeated for additional credit, including additional credit toward the major or minor in English" (p.107) says explicitly that the repeat counts toward the major, so a second sitting of ENG 354 fills a line-5 elective slot.

Reading 2: No — the repeat earns credit but the major counts distinct course numbers.

Judgement: **Reading 1 is correct**; the words "including additional credit toward the major or minor in English" are decisive and leave Reading 2 unsupportable. A registrar would have to confirm only the mechanics (how a repeated number is displayed on the audit) and the instructor-permission record, not the policy.

### expected_planner_output

- **exact set of course units required (counted):** 10 ENG units. Fixed: ENG 240 (1). Choice-constrained: 3 or 4 of {243, 244, 245, 246, 247}; 1 of {353, 354, 356}; 1 of {461, 471}. Unspecified: 4 or 3 further ENG units, subject to the one-100-level cap.
- **catalogue_total:** "Total of 10 English courses." (p.103)
- **derived_total:** 10.0 units
- **total_matches:** yes, in both survey branches (1 + 3 + 1 + 1 + 4 = 10; 1 + 4 + 1 + 1 + 3 = 10)
- **cognates:** none. Every required course is ENG-prefixed. Note ENG 251 is "Identical to Com 251" (p.106) and ENG 343 is "Identical to THR 343" (p.107); these are cross-listings, not cognates, and are optional in this track.
- **core_overlap** (only where the catalogue states it):
  - ENG 240: no Core attribution stated (p.105) — the planner must not assume a W-slot for it despite the description calling it "writing-intensive".
  - ENG 243: "Partially satisfies the LA Knowledge in the Hanover Core. Satisfies the S Skills in the Hanover Core. Partially satisfies the LA CCR. Satisfies S ACE." (p.105)
  - ENG 244, 245, 246, 247: each "Partially satisfies the LA Knowledge in the Hanover Core. Satisfies the W2 Skills in the Hanover Core. Partially satisfies the LA CCR. Satisfies W2 ACE." (p.106)
  - ENG 353, 354, 356: each "Satisfies the W2 Skills in the Hanover Core. Satisfies W2 ACE." (p.107) — LA is **not** claimed for these three.
  - ENG 461, ENG 471: no Core attribution stated (p.108).
  - Consequence a planner must show: a Literary Studies student taking three or four of 244–247, or any of 353/354/356, satisfies W2 inside the major. LA (2 units, different disciplines, core-rules.txt p.28) can be only *partially* satisfied by ENG courses, and the second LA unit must come from a different discipline.
- **free_electives:** 35 − 10 = **25**, stated as an **upper bound**. The Core slots that English courses satisfy (LA partial, W1, W2, S, CP, RP via ENG 186) are not stated to be excluded from the major count, so overlap reduces the Core's separate demand rather than the major's; 25 is the maximum number of units not committed to the major, not the number left after Core.
- **blocking_conditions:**
  - ENG 353/354/356: "Prerequisites: junior major status or permission." (p.107) — line 3 cannot be scheduled before junior year without permission.
  - ENG 471: "Prerequisite: senior major status." and the proposal "must be submitted to Chair for departmental approval before Winter Term registration of junior year" (p.108) — a student who decides on the thesis route after junior-year Winter registration has missed the proposal window and is pushed to ENG 461.
  - "Students completing two majors ... must complete a culminating experience in each major." (college-rules.txt, p.8)
  - Alternate-year / term-locked electives: ENG 219 "Offered Spring Term only" (p.105); ENG 325 "Offered alternate years" (p.106); ENG 334 "Offered on campus alternate years" (p.107); ENG 336 "Offered alternate years" (p.107); ENG 348 "Offered in Stratford-upon-Avon in Spring Term odd-numbered years" (p.107); ENG 350 "Taught in Florence in Spring Term in even-numbered years" (p.107).
  - GPA/grade caps from the shared frame: minimum 2.0 GPA in the major, and "No more than two courses in which a student has earned a grade in the D range may be counted toward the fulfillment of a major" (college-rules.txt, p.8); at least 50% of major courses taken at Hanover (p.8) — material because ENG 348 and 350 are off-campus.
  - Pass-Fail is unavailable for these courses: "Courses meeting College general degree or major or minor requirements, and courses in the department of the major or minor, may not be taken with a Pass-Fail Option status." (college-rules.txt, p.15)

### notes_for_reviewer
- **ENG 224 exclusion risk:** "Not open to students with prior credit in ENG 220." (p.105). ENG 220 is not described anywhere in this section — a planner cannot validate this gate from the English section alone.
- **ENG 252/352 trap (affects students who switch tracks):** ENG 252 is "Not open to students with prior credit in ENG 352." (p.106). ENG 352 has no description in the catalogue section at all, yet ENG 355's prerequisite is "ENG 252 or ENG 352" (p.107). A planner that offers ENG 252 to a student holding ENG 352 credit will produce a plan the registrar rejects.
- **ENG 240 is called a foundation course for minors but is not required of minors.** The description says it is "a foundation course for majors and minors" (p.105), yet the minor's requirement text (p.103) does not require it and the Creative Writing track does not require it either. Treat the description as advisory prose, not a rule.
- **Cross-listed codes that can double-count by accident:** ENG 251 ≡ COM 251 (p.106); ENG 343 ≡ THR 343 (p.107); ENG 348 ≡ THR 348 (p.107). A student who took COM 251 or THR 343 under the non-ENG code must not have it counted twice, and whether it counts as an "English course" for line 5 is not stated.
- **FRE 222 is excluded elsewhere, ENG courses are not symmetrically flagged.** Within the French section the catalogue explicitly says FRE 222 "Does not count toward French major or minor" (p.113). The English section contains no comparable exclusion for any ENG course other than the 100-level cap — so a planner should not assume analogous hidden exclusions, but should note that the catalogue's drafting style is inconsistent about stating them.
- **Seminar scarcity:** line 3 draws on exactly three courses (353, 354, 356), all described as seminars "primarily for junior English majors" (p.107) with no stated offering frequency. The catalogue gives a planner nothing to schedule against.
- **ENG 357 vs ENG 457:** both are titled "Internship" (pp.107, 108). ENG 457 requires "Senior major status and consent of advisor" (p.108); ENG 357 states only "Off-campus supervised experience in English." Neither is a permitted culminating experience in this track — only 461 or 471 — which is easy to get wrong because internships are culminating experiences in other programs (e.g. ENV 457, FRE 457).

---

## Program 2

### name
English — Creative Writing track

### type
major-BA / track

### pages
103 (requirements); 105–108 (course descriptions and prerequisites)

### verbatim
- "Major: Students must select either the Literary Studies or Creative Writing track. No more than one 100-level course may count toward the major." (p.103)
- "Creative Writing Track: Ten courses, including—252 and 355; two from the following: 243, 244, 245, 246, 247; two from the following: COM 246, ENG/COM 251, ENG 253, ENG/ THR 343, ENG 358, THR 345, THR 346; one from 321, 322, and 336; 471; two other English courses. Total of 10 courses." (p.103)
- "ENG 252 Creative Writng for the Digital Age - ... Not open to students with prior credit in ENG 352." (p.106)
- "ENG 355 Advanced Creative Writing Workshop - ... Prerequisite: ENG 252 or ENG 352." (p.107)
- "ENG 253 Creative Writing and the Podcast - ... Prerequisite: ENG 252." (p.106)

### requirements
1. `all of: ENG 252, ENG 355` — unit_value 2 — status **exact** (p.103)
2. `2 of: ENG 243, ENG 244, ENG 245, ENG 246, ENG 247` — unit_value 2 — status **exact** (p.103)
3. `2 of: COM 246, ENG 251 (= COM 251), ENG 253, ENG 343 (= THR 343), ENG 358, THR 345, THR 346` — unit_value 2 — status **ambiguous** (see B1 — COM 246, THR 345, THR 346 are described in the Communication (p.81) and Theatre (p.176) sections, 1 unit each by the p.54 default) (p.103) [D13]
4. `1 of: ENG 321, ENG 322, ENG 336` — unit_value 1 — status **exact** (p.103)
5. `all of: ENG 471` — unit_value 1 — status **external** (p.103; "Prerequisite: senior major status" and chair approval of the proposal before Winter Term registration of junior year, p.108)
6. `2 units from ENG` ("two other English courses"), filter: not already counted above; no more than one 100-level ENG course may count toward the major in total — unit_value 2 — status **ambiguous** (see B2) (p.103)
7. `all of: <at most one 100-level course across the whole major>` — a cap — unit_value 0 — status **exact** (p.103)

Derived count: 2 + 2 + 2 + 1 + 1 + 2 = **10 units**.

### alternatives

**Line 2 — survey block, choose exactly 2 from 5. All 10 sets:**
1. 243, 244
2. 243, 245
3. 243, 246
4. 243, 247
5. 244, 245
6. 244, 246
7. 244, 247
8. 245, 246
9. 245, 247
10. 246, 247

**Line 3 — craft/media block, choose exactly 2 from 7. All 21 pairs:**
1. COM 246 + ENG 251
2. COM 246 + ENG 253
3. COM 246 + ENG 343
4. COM 246 + ENG 358
5. COM 246 + THR 345
6. COM 246 + THR 346
7. ENG 251 + ENG 253
8. ENG 251 + ENG 343
9. ENG 251 + ENG 358
10. ENG 251 + THR 345
11. ENG 251 + THR 346
12. ENG 253 + ENG 343
13. ENG 253 + ENG 358
14. ENG 253 + THR 345
15. ENG 253 + THR 346
16. ENG 343 + ENG 358
17. ENG 343 + THR 345
18. ENG 343 + THR 346
19. ENG 358 + THR 345
20. ENG 358 + THR 346
21. THR 345 + THR 346

Cross-listing sub-alternatives inside line 3 (the catalogue writes the codes jointly): ENG 251 may be taken as COM 251 ("Identical to Com 251", p.106); ENG 343 may be taken as THR 343 ("Identical to THR 343", p.107). Type `open`: ENG 358 "May be repeated for credit with permission of instructor." (p.108), so a repeat could in principle fill a line-6 slot, though the catalogue does not say a repeat counts toward the major (unlike 353/354/356, where it does say so).

**Line 4 — 20th-century/drama block (closed list of 3):**
1. ENG 321 20th-Century Poetry
2. ENG 322 20th-Century Fiction
3. ENG 336 Modern Drama

**Line 5 — culminating experience:** no alternative. ENG 471 only. (Contrast the Literary Studies track, which allows 461.)

**Line 6 — two other English courses.** Open within ENG, same eligible set and same `open` caveats as Literary Studies line 5 above (Special Topics 160/260/360, Directed Study 307/370, permission-gated 348/350, repeatable 348/355/358).

### ambiguities

**B1 — What are COM 246, THR 345 and THR 346, and are they "English courses"?**

Reading 1: They are courses in other departments, cited by code only, and the track total is phrased as "Ten courses" rather than "Ten English courses" precisely to accommodate them. Up to two of the ten may therefore be non-ENG.

Reading 2: They are cross-listed with ENG equivalents not printed in this section, so all ten remain English courses.

Judgement: **Reading 1 is correct.** The deciding contrast is within the catalogue's own two sentences on the same page: the Literary Studies track reads "Ten English courses ... Total of 10 English courses", while the Creative Writing track reads "Ten courses ... Total of 10 courses" (p.103) — the word "English" is dropped exactly where non-ENG codes appear in the list. A second decider is line 6's wording, "two other English courses", which would be redundant if everything in the list were already English. COM 246 Writing for PR and Advertising (p.81), THR 345 Playwriting and THR 346 Advanced Playwriting (p.176, prerequisite THR 345) exist, with no unit stated, so 1 unit each (p.54) [D13]; a registrar would only have to confirm whether a line-3 non-ENG course also counts toward the 50%-at-Hanover and D-grade caps as a "course in the department of the major" (college-rules.txt, p.8).

**B2 — Does "two other English courses" exclude the non-ENG line-3 choices from counting again, and may a 100-level course fill one of them?**

Reading 1: "other" means not already counted; the two slots are ENG-prefixed by the word "English"; one of them may be a 100-level course, since the only cap is one 100-level course across the major.

Reading 2: "other English courses" means any two ENG courses including ones already listed in the track, allowing e.g. a third survey from 243–247 to fill a slot.

- **No open question (checked Dec 21, 2026): the earlier doubt was the card writer's guess, not catalogue text.** "Two other English courses" sets no cap, so a third survey from 243-247 may fill one; only the minor carries a two-survey cap. Evidence: p.103: "two from the following: 243, 244, 245, 246, 247; ... 471; two other English courses. Total of 10 courses."; p.103 (minor only): "No more than two courses may be from 243, 244, 245, 246 and 247." [Q048]

**B3 — Is ENG 240 required of Creative Writing majors?**

Reading 1: No. The track enumeration does not include 240, and the total of ten is reached without it.

Reading 2: Yes, implicitly, because ENG 240's own description calls it "a foundation course for majors and minors" (p.105).

Judgement: **Reading 1 is correct.** The requirement text on p.103 is the operative rule and it omits 240; the p.105 description is catalogue prose about intent, not a requirement line, and the same sentence also claims 240 is a foundation for minors, which the minor's own text (p.103) contradicts. A registrar would have to confirm that the Creative Writing audit does not carry ENG 240 as a hidden prerequisite to ENG 353/354/356-style work; nothing in the text imposes it.

### expected_planner_output

- **exact set of course units required (counted):** 10 units. Fixed: ENG 252, ENG 355, ENG 471 (3). Choice-constrained: 2 of {243–247}; 2 of {COM 246, ENG 251, ENG 253, ENG 343, ENG 358, THR 345, THR 346}; 1 of {321, 322, 336} (5). Unspecified: 2 further ENG units (2).
- **catalogue_total:** "Total of 10 courses." (p.103)
- **derived_total:** 10.0 units
- **total_matches:** yes (2 + 2 + 2 + 1 + 1 + 2 = 10)
- **cognates:** Up to 2 units may sit outside ENG, drawn from line 3: **COM 246**, **THR 345**, **THR 346** (and COM 251 / THR 343 if the cross-listed code is used). The catalogue does **not** say these are excluded from the ten — unlike several Environmental Science tracks, which count cognates on top of the major total. Here they are inside the ten.
- **core_overlap** (only where stated):
  - ENG 243: "Satisfies the S Skills in the Hanover Core ... Satisfies S ACE." plus "Partially satisfies the LA Knowledge" and "Partially satisfies the LA CCR" (p.105)
  - ENG 244, 245, 246, 247: W2 Skills and W2 ACE, plus LA partial (p.106)
  - ENG 251: "Satisfies the W1 Skills in the Hanover Core ... Satisfies W1 ACE." plus LA partial (p.106)
  - ENG 253: "Satisfies the S Skills in the Hanover Core. Satisfies the S ACE." (p.106) — no LA claimed
  - ENG 321: "Partially satisfies the LA Knowledge ... Partially satisfies the LA CCR." (p.106) — no W slot
  - ENG 322: LA partial + "Satisfies the W2 Skills in the Hanover Core ... Satisfies the W2 ACE." (p.106)
  - ENG 336: LA partial only (p.107)
  - ENG 252, ENG 343, ENG 358, ENG 471: **no Core attribution stated** (pp.106, 107, 108)
  - Consequence: a Creative Writing student can land W1 (via 251), W2 (via a 244–247 survey or 322) and S (via 243 or 253) inside the major, but three of the five fixed/near-fixed courses (252, 355, 471) carry no stated Core value at all.
- **free_electives:** 35 − 10 = **25**, **upper bound** (Core double-counting undetermined by the section text).
- **blocking_conditions:**
  - ENG 253 "Prerequisite: ENG 252." (p.106) — if 253 is chosen for line 3, it must follow 252, so 252 is effectively a first- or second-year course.
  - ENG 355 "Prerequisite: ENG 252 or ENG 352." (p.107) — line 1 is internally ordered: 252 before 355.
  - ENG 252 "Not open to students with prior credit in ENG 352." (p.106) — see notes; a hard conflict for some students.
  - ENG 471 "Prerequisite: senior major status" and proposal due to the Chair "before Winter Term registration of junior year" (p.108). Because 471 is the **only** culminating option in this track, missing that deadline has no fallback inside the track.
  - "Com/PSY 250 has prerequisite of COM 212 or COM 242 or PSY 111." — not applicable here, but note the catalogue states prerequisites for outside-department courses elsewhere (Film Studies, p.111) and states none for COM 246 or THR 345; THR 346 has "Prerequisite: THR 345" (p.176), so a student choosing THR 346 needs THR 345 first. [D13]
  - ENG 336 "Offered alternate years" (p.107) — one of only three line-4 options; ENG 321 and 322 carry no stated offering frequency.
  - Shared-frame rules: 2.0 major GPA; at most two D-range courses in the major; 50% of major courses at Hanover (college-rules.txt, p.8); no Pass-Fail on major courses (p.15).

### notes_for_reviewer
- **Hard contradiction affecting a real student path.** ENG 252 is "Not open to students with prior credit in ENG 352" (p.106), but ENG 252 is *required* by this track and ENG 355's prerequisite explicitly accepts "ENG 252 or ENG 352" (p.107). A student who already holds ENG 352 credit is barred from the one course the track mandates, with no stated substitution. The catalogue nowhere describes ENG 352 or states that 352 substitutes for 252 in the major. **Remedy a planner must surface:** flag the student to the department for a written substitution of ENG 352 for ENG 252; do not silently accept 352.
- **The three non-ENG codes in line 3 exist:** COM 246 Writing for PR and Advertising (p.81), THR 345 Playwriting and THR 346 Advanced Playwriting (p.176; THR 346 requires THR 345). No unit is stated, so each is 1 unit by the p.54 default. [D13]
- **"ENG/COM 251" and "ENG/ THR 343" are written as joint codes in the requirement line** (p.103, including the stray space in "ENG/ THR 343"). A planner matching on exact strings will miss these; it must normalise to ENG 251/COM 251 and ENG 343/THR 343.
- **ENG 471 is the sole culminating experience, with a junior-year proposal deadline.** This is the most schedule-fragile requirement in the English section and the one most likely to strand a late declarer. Literary Studies has ENG 461 as a fallback; Creative Writing has none.
- **The 100-level cap is stated for "the major" generally** (p.103), so it binds both tracks, but in Creative Writing no line can be filled by a 100-level course except line 6 — the cap is nearly inert here.
- **ENG 358 appears in line 3 and is repeatable** (p.108), but unlike 353/354/356 the catalogue does *not* say the repeat counts toward the major. Do not assume symmetry between the two repeatability statements.
- **Track-switch risk.** Because the two tracks share only the survey block and the 100-level cap, a student who switches from Literary Studies to Creative Writing in junior year loses ENG 240, the junior seminar and (if taken) ENG 461 as major credit — they fall into line 6, which holds only two slots. A planner should warn on track change after sophomore year.

---

## Program 3

### name
English minor

### type
minor

### pages
103 (requirements); 105–108 (course descriptions and prerequisites)

### verbatim
- "Minor: English courses – Five courses. No more than one 100-level course may count toward the minor. No more than two courses may be from 243, 244, 245, 246 and 247. Total of 5 minor courses." (p.103)
- "ENG 353 Studies in Poetry - ... May be repeated for additional credit, including additional credit toward the major or minor in English, with permission of the instructor." (p.107)

### requirements
1. `5 units from ENG` — unit_value 5 — status **exact** as to the count (p.103)
2. `all of: <at most one 100-level ENG course>` — a cap — unit_value 0 — status **exact** (p.103)
3. `all of: <at most two from ENG 243, 244, 245, 246, 247>` — a cap — unit_value 0 — status **exact** (p.103)

Derived count: **5 ENG units**, with two caps and no named required course.

### alternatives
The minor names **no** required course. Every ENG course in the section is eligible, subject to the two caps:
- 100-level (at most one): ENG 113, 160, 172, 173, 175, 176, 177, 178, 179, 181, 182, 183, 184, 185, 186
- 200-level: ENG 217, 218, 219, 224, 240, 243, 244, 245, 246, 247 (the five surveys capped at two), 251, 252, 253, 260
- 300-level: ENG 307, 321, 322, 324, 325, 326, 327, 332, 334, 336, 343, 347, 348, 350, 353, 354, 355, 356, 357, 358, 360, 370
- 400-level: ENG 457, 461, 471
- Type `open`: ENG 160/260/360 Special Topics and ENG 307/370 Directed Study have no stated content (pp.103, 106, 107, 108), so the eligible set is not closed. ENG 307 is 0.5 unit (p.54). [G36]
- Type `open`: repeats of ENG 353, 354 or 356 count toward the minor with instructor permission (p.107); repeats of ENG 348 (p.107), ENG 355 (p.107) and ENG 358 (p.108) are permitted for credit but are not stated to count toward the minor.
- Type `open`: ENG 348 and ENG 350 require instructor permission and are offered off campus in alternate years (p.107).

### ambiguities

**C1 — Is ENG 240 required of minors?**

Reading 1: No. The minor text (p.103) names no course at all.

Reading 2: Yes, because ENG 240's description calls it "a foundation course for majors and minors" (p.105).

Judgement: **Reading 1 is correct.** The requirement sentence is "English courses – Five courses" with two caps and nothing more; a requirement that exists only in a course description, phrased as design intent, is not a rule. A registrar would have to confirm that the minor audit carries no 240 requirement — this is worth confirming precisely because the two pages read differently.

**C2 — Can ENG 457/461/471 count toward the minor?**

Reading 1: Yes. They are English courses and the minor imposes only a count and two caps.

Reading 2: No. ENG 457 requires "Senior major status and consent of advisor" (p.108) and ENG 471 requires "senior major status" (p.108); a minor is not a major, so these are closed to minors in practice.

- **Department question (checked Dec 21, 2026):** Is ENG 461 Senior Seminar open to English minors, given that its description states no prerequisite? Evidence: p.108: "ENG 461 Senior Seminar - Analysis and discussion of basic principles of literary study." (no prerequisite); p.108: ENG 471 "Prerequisite: senior major status." [Q049]

**C3 — Do the junior-seminar courses 353/354/356 admit minors?**

Reading 1: Yes with permission. "Prerequisites: junior major status or permission." (p.107) — the "or permission" branch is open to non-majors, and the repeatability sentence names "the major or minor in English", which presupposes minors can take them.

Reading 2: No; "junior major status" excludes minors.

- **Department question (checked Dec 21, 2026):** How does a non-major get the "permission" to enrol in ENG 353, 354 or 356 (instructor or chair)? Evidence: p.107: "Prerequisites: junior major status or permission. May be repeated for additional credit, including additional credit toward the major or minor in English" [Q050]

### expected_planner_output

- **exact set of course units required (counted):** 5 ENG units, none named. Caps: ≤1 at the 100 level; ≤2 drawn from {243, 244, 245, 246, 247}. This means at least 2 of the 5 must come from outside both the 100 level and the survey block.
- **catalogue_total:** "Total of 5 minor courses." (p.103)
- **derived_total:** 5.0 units if ENG 307 is not used; 4.5 units if ENG 307 is one of the five, since ENG 307 is 0.5 unit ("Directed Study courses (307, 1/2 unit; 370, one unit)", p.54). Whether a half-unit course fills one of the five courses is not stated; count it as 0.5 and ask the department. [G36]
- **total_matches:** yes when all five are full units [G36]
- **cognates:** none. The minor is stated as "English courses" (p.103), so COM 246 / THR 345 / THR 346 — admissible in the Creative Writing *track* — are **not** admissible here. Whether ENG 251 taken as COM 251, or ENG 343 taken as THR 343, counts is not stated.
- **core_overlap** (only where stated): identical attributions to those listed for Programs 1 and 2 — e.g. ENG 172, 173, 175, 177, 178, 179, 181, 182, 183, 184, 185 each "Satisfies the W1 Skills in the Hanover Core ... Satisfies W1 ACE" plus LA partial (pp.103–105); ENG 176 additionally "Satisfies CP Skills in the Hanover Core ... Satisfies the CP ACE" (p.104); ENG 186 "Satisfies the RP Knowledge in the Hanover Core ... Satisfies the RP CCR" (p.105); ENG 217 "Satisfies the S Skills ... Satisfies the S ACE" (p.105); ENG 218 "Satisfies the W2 Skills ... Satisfies W2 ACE" (p.105); ENG 325 "Satisfies W2 Skills ... Satisfies CP Skills ... Satisfies W2 ACE. Satisfies CP ACE" (p.106); ENG 326 "Satisfies the S Skills ... Satisfies S ACE" (p.106); ENG 327 and ENG 347 "Satisfies the W2 Skills ... Satisfies W2 ACE" (pp.107). ENG 224, 240, 332, 343, 357, 358, 461, 471 carry **no** stated Core attribution.
  - Constraint a planner must apply: "No more than two elective courses in the minor can also meet the student's Hanover Core or CCRs/ACEs courses" is stated for the **Environmental Studies** minor (p.111) and **not** for the English minor. Do not transfer it.
- **free_electives:** 35 − 5 = **30**, **upper bound** (Core double-counting undetermined).
- **blocking_conditions:**
  - "A student may not elect a minor in the discipline in which he or she is majoring." (college-rules.txt, p.12) — an English major cannot add the English minor.
  - "At least 50 percent of courses in a minor area of study must be taken at Hanover College" (college-rules.txt, p.11) — at most 2 of the 5 may be transfer or off-campus (ENG 348 Stratford, ENG 350 Florence).
  - "A minimum cumulative grade-point average of 2.00 in the minor ... must be achieved in order for the minor to be designated officially" (college-rules.txt, p.12).
  - "At least 7 courses for a major and 3 courses for a minor must be unique." (college-rules.txt, p.12) — with only 5 courses in the minor, at most 2 may overlap another declared program. **With the Creative Writing minor the limit is one course:** the Creative Writing minor's own text says "No more than one course may be counted toward both a major and a minor or towards any two minors." (p.87). [G35] The 2-course limit is the binding constraint for anyone pairing the English minor with Film Studies (which admits ENG 343 via THR 343) or Environmental Studies (which admits ENG 179).
  - ENG 353/354/356 require junior standing or permission (p.107); ENG 348/350 require instructor permission and run in alternate Spring Terms (p.107); ENG 219 "Offered Spring Term only" (p.105); ENG 325, 334, 336 "Offered alternate years" (pp.106–107).
  - No Pass-Fail on minor courses or on any course in the department of the minor (college-rules.txt, p.15).

### notes_for_reviewer
- **The minor has no anchor course.** Unlike every other program in the assigned sections, the English minor names zero specific courses. A planner must not invent ENG 240 as a requirement, and must not copy the major's 240 requirement across.
- **Two caps interact to force breadth.** ≤1 hundred-level and ≤2 surveys means a minimum of 2 units from the 200-level-non-survey / 300-level / 400-level pool. A planner that validates only the count of five will pass invalid plans (e.g. two 100-level + three surveys).
- **ENG 457 and ENG 471 are effectively closed to minors** by their "senior major status" prerequisites (p.108), yet nothing in the minor's requirement text excludes them. A planner that offers them to minors will produce plans the registrar rejects. ENG 461's status is genuinely unresolved.
- **Uniqueness collides with the 5-course size.** The 3-unique-courses rule (college-rules.txt, p.12) leaves only 2 shareable courses — tighter than the equivalent constraint on any major in these sections. Paired with the Creative Writing minor, only 1 course may be shared (p.87). [G35] This is the rule most likely to be missed for a student declaring two minors.
- **ENG 224's exclusion references a course (ENG 220) that the catalogue does not describe** (p.105), so the gate cannot be validated from the catalogue.
- **The survey cap is written as "No more than two courses may be from 243, 244, 245, 246 and 247"** (p.103) — note the list is joined with "and", not "or". Read as a set, not as a conjunctive requirement; a literal parser could mis-read it as requiring all five.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| COM 212 | none printed | 1 unit (default, p.54) | 81 |
| COM 242 | none printed | 1 unit (default, p.54) | 81 |
| COM 246 | none printed | 1 unit (default, p.54) | 81 |
| COM 251 | Identical to Eng 251. | 1 unit (default, p.54) | 82 |
| ENG 113 | none printed | 1 unit (default, p.54) | 103 |
| ENG 160 | none printed | 1 unit (default, p.54) | 103 |
| ENG 172 | none printed | 1 unit (default, p.54) | 103 |
| ENG 176 | none printed | 1 unit (default, p.54) | 104 |
| ENG 179 | none printed | 1 unit (default, p.54) | 104 |
| ENG 186 | none printed | 1 unit (default, p.54) | 105 |
| ENG 217 | none printed | 1 unit (default, p.54) | 105 |
| ENG 218 | none printed | 1 unit (default, p.54) | 105 |
| ENG 219 | Offered Spring Term only. | 1 unit (default, p.54) | 105 |
| ENG 220 | no course entry in the 2026-27 catalogue | | |
| ENG 224 | Not open to students with prior credit in ENG 220. | 1 unit (default, p.54) | 105 |
| ENG 240 | none printed | 1 unit (default, p.54) | 105 |
| ENG 243 | none printed | 1 unit (default, p.54) | 105 |
| ENG 244 | none printed | 1 unit (default, p.54) | 106 |
| ENG 245 | none printed | 1 unit (default, p.54) | 106 |
| ENG 246 | none printed | 1 unit (default, p.54) | 106 |
| ENG 247 | none printed | 1 unit (default, p.54) | 106 |
| ENG 251 | Identical to Com 251. | 1 unit (default, p.54) | 106 |
| ENG 252 | Not open to students with prior credit in ENG 352. | 1 unit (default, p.54) | 106 |
| ENG 253 | Prerequisite: ENG 252. | 1 unit (default, p.54) | 106 |
| ENG 307 | none printed | 0.5 unit (Directed Study 307, p.54) | 106 |
| ENG 321 | none printed | 1 unit (default, p.54) | 106 |
| ENG 322 | none printed | 1 unit (default, p.54) | 106 |
| ENG 325 | Offered alternate years. | 1 unit (default, p.54) | 106 |
| ENG 326 | none printed | 1 unit (default, p.54) | 106 |
| ENG 327 | none printed | 1 unit (default, p.54) | 107 |
| ENG 334 | Offered on campus alternate years. | 1 unit (default, p.54) | 107 |
| ENG 336 | Offered alternate years. | 1 unit (default, p.54) | 107 |
| ENG 343 | Identical to THR 343. | 1 unit (default, p.54) | 107 |
| ENG 347 | none printed | 1 unit (default, p.54) | 107 |
| ENG 348 | Identical to THR 348. Offered in Stratford-upon-Avon in Spring Term odd- numbered years. Permission of the instructor is required. May be repeated for credit. | 1 unit (default, p.54) | 107 |
| ENG 350 | Taught in Florence in Spring Term in even-numbered years. Permission of the instructor is required. | 1 unit (default, p.54) | 107 |
| ENG 352 | no course entry in the 2026-27 catalogue | | |
| ENG 353 | A seminar, primarily for junior English majors, on a relatively specific topic within the genre. Prerequisites: junior major status or permission. May be repeated for additional credit, including additional credit toward the major or minor in English, with permission of the instructor. | 1 unit (default, p.54) | 107 |
| ENG 354 | A seminar, primarily for junior English majors, on a relatively specific topic within the genre. Prerequisites: junior major status or permission. May be repeated for additional credit, including additional credit toward the major or minor in English, with permission of the instructor. | 1 unit (default, p.54) | 107 |
| ENG 355 | Prerequisite: ENG 252 or ENG 352. May be repeated for additional credit, with permission of the instructor. | 1 unit (default, p.54) | 107 |
| ENG 356 | A seminar, primarily for junior English majors, on a relatively specific topic within the genre. Prerequisites: junior major status or permission. May be repeated for additional credit, including additional credit toward the major or minor in English, with permission of the instructor. | 1 unit (default, p.54) | 107 |
| ENG 357 | none printed | 1 unit (default, p.54) | 107 |
| ENG 358 | May be repeated for credit with permission of instructor. | 1 unit (default, p.54) | 107 |
| ENG 457 | Prerequisites: Senior major status and consent of advisor. | 1 unit (default, p.54) | 108 |
| ENG 461 | none printed | 1 unit (default, p.54) | 108 |
| ENG 471 | Proposals for Fall or Winter Term Senior Thesis, including preference for director, must be submitted to Chair for departmental approval before Winter Term registration of junior year (due dates announced annually). Prerequisite: senior major status. | 1 unit (default, p.54) | 108 |
| ENV 457 | Permission of advisor. | 1 unit (default, p.54) | 110 |
| FRE 222 | Students cannot receive credit for both 222 and 312. | 1 unit (default, p.54) | 113 |
| FRE 457 | none printed | 1 unit (default, p.54) | 114 |
| PSY 111 | none printed | 1 unit (default, p.54) | 157 |
| PSY 250 | Prerequisite: 111 or COM 212 or COM 242. Identical to COM 250. | 1 unit (default, p.54) | 158 |
| THR 343 | Identical to ENG 343. | 1 unit (default, p.54) | 176 |
| THR 345 | none printed | 1 unit (default, p.54) | 176 |
| THR 346 | Prerequisite: THR 345. | 1 unit (default, p.54) | 176 |
| THR 348 | Identical to Eng 348. Offered in Stratford-upon-Avon in Spring Term alternate years. Permission of the instructor is required. May be repeated for credit. | 1 unit (default, p.54) | 176 |
