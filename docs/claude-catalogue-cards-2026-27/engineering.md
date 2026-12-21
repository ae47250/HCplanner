# Derived Requirements — Engineering
Source file: `/home/claude/review/sections/engineering.txt` (SECTION header: "Engineering (catalogue pages 98-103)")

**Scope note.** Page 98 of this file carries the tail of the **Education** course list (EDU 360 - EDU 499), adjudicated in `education.md`. Page 103 runs on into the **English** department: faculty line, narrative, and the English major's requirement sentences including its **Literary Studies Track** and **Creative Writing Track**. Those are English programs, their text belongs to the English section, and they are **not claimed here** — but see `creative-writing.md` note 1, because the English Creative Writing Track collides by name with the Creative Writing minor. The Engineering requirement text is on **page 99**.

**Programs found in this section: 2** — Engineering (BS), Engineering Science (BA). The catalogue states flatly: "**Minors are not offered.**" (p. 99), so there is no engineering minor, consistent with the minor list on pp. 11-12, which omits engineering.

**Shared structure.** Both degrees are built on one common "Engineering Core", stated once (p. 99) and referenced by both major sentences. It is set out below and then referenced, rather than repeated, so a reviewer can see that the two programs share it exactly.

---

## Shared component — Engineering Core (not itself a declarable program)

### verbatim
- "Engineering Core for both B.A. and B.S. / Core Engineering Requirements Science – CHE 161; CS 220; MAT 121; MAT 122; PHY 162; PHY 186; PHY 245 / Engineering – 190; 250; 408-409 or 471 (culminating experience). Total of 10 units." (p. 99)
- "Strongly recommended: Eco 113, 114, or 161." (p. 99)
- "Note: Late-entry engineering or engineering science students can petition to SAAC to substitute PHY 161 and PHY 185 for PHY 162 and PHY 186 respectively." (p. 99)

### requirements (Core)

C1. `all of: CHE 161, CS 220, MAT 121, MAT 122, PHY 245` — unit_value 5 — status **exact**
C2. `sequence (choose 1): PHY 162+PHY 186 | PHY 161+PHY 185` — unit_value 2 — status **external** (the substitution requires an SAAC petition and applies only to "late-entry" students)
C3. `all of: ENGR 190, ENGR 250` — unit_value 2 — status **exact**
C4. `sequence (choose 1): ENGR 408+ENGR 409 | ENGR 471` — unit_value 1 — status **exact** — culminating experience, labelled as such by the catalogue
**Core total: 10 units.** 5 + 2 + 2 + 1 = 10 ✓ matches "Total of 10 units" (p. 99).

### alternatives (Core)
- **C2 — 2 alternatives:** (a) PHY 162 Introductory Mechanics + PHY 186 Introductory Electromagnetism, the default; (b) PHY 161 General Physics I + PHY 185 General Physics II, **only** "Late-entry engineering or engineering science students" and **only** by petition to SAAC (p. 99). Type `external`.
- **C4 — 2 alternatives:** (a) ENGR 408 + ENGR 409, each "A two-semester equivalent of 471. 0.50 unit." (pp. 102-103) — together 1.00 unit; (b) ENGR 471 Senior Thesis - Design Project (p. 103), 1 unit by the catalogue's default ("Unless otherwise stated, courses listed carry one unit of credit", p. 54), which is what the Core total of 10 needs. [G18]
- **Strongly recommended, NOT required:** one of ECO 113, ECO 114, ECO 161 (p. 99). Recorded so a planner does not promote it.

### Math & Basic Science Electives list (referenced by both majors)
### verbatim
- "Math & Basic Science Electives: BIO 161, BIO 185, CHE 185, CHE 221, CHE 222, CHE 225, GEO 167, GEO 324, MAT 221, MAT 243, PHY 225, PHY 320, PHY 331, PHY 332, PHY 340, PHY 341, PHY 432." (p. 99)

**17 options, closed, fully expanded:** BIO 161; BIO 185; CHE 185; CHE 221; CHE 222; CHE 225; GEO 167; GEO 324; MAT 221; MAT 243; PHY 225; PHY 320; PHY 331; PHY 332; PHY 340; PHY 341; PHY 432. Type `open`: none stated.

---

## Program 1

### name
Engineering

### type
major-BS

### pages
99 (requirement sentence); 99-103 (ENGR course descriptions, prerequisites, unit values)

### verbatim
- "The Department of Engineering offers a Bachelor of Science Degree in Engineering and a Bachelor of Arts Degree in Engineering Science. Minors are not offered." (p. 99)
- "Major: Bachelor of Science - Engineering: completion of the Engineering Core (10 units); ENGR 311; 401; one unit from ENGR 315, 321, 347, 414, 418 or 422; two units from the Math & Basic Science Electives listed below; and eleven additional units from Engineering courses or CS 223, CS 231, CS 315, CS 340, CS 345, CS 362." (p. 99)
- "Up to four of those twelve additional units can be replaced with additional Math and Basic Science electives listed below." (p. 99)
- "ENGR 401 Prep for Engineering Profession ... Prerequisites: Senior standing and declared major in Engineering or Engineering Science. 0.50 unit." (p. 102)
- "It is important that students who consider majoring in Engineering or Engineering Science create a four-year schedule as early as possible during their studies, in consultation with their Academic Advisor and the Director of the Engineering Program." (p. 99)

### requirements

1. `all of: Engineering Core (C1-C4 above)` — unit_value 10 — status **exact**
2. `all of: ENGR 311` — unit_value 1 — status **exact**
3. `all of: ENGR 401` — unit_value 0.5 — status **exact**
4. `1 of: ENGR 315, ENGR 321, ENGR 347, ENGR 414, ENGR 418, ENGR 422` — unit_value 1 — status **exact**
5. `2 units from the Math & Basic Science Electives list (17 options)` — unit_value 2 — status **exact**
6. `11 units from ENGR, or from CS 223, CS 231, CS 315, CS 340, CS 345, CS 362` — unit_value 11 — status **ambiguous** (see A1)
7. `substitution: up to 4 of the units at lines 4+6 may instead come from the Math & Basic Science Electives list` — unit_value 0 (replacement) — status **ambiguous** (see A1)

**No total is stated for this degree.** Compare the BA, which ends "Total of 16 units" (p. 99). See `derived_total`.

### alternatives

**Line 4 — 6 alternatives, closed:**
- a. ENGR 315 Electronic Circuits and Design (prereq 250, PHY 245)
- b. ENGR 321 Instrumentation and Statistics (prereq 250, CS 220)
- c. ENGR 347 Control Theory and Design (prereq 311)
- d. ENGR 414 Mechanics of Materials II (prereq 207, 334)
- e. ENGR 418 Communication Systems (prereq 311)
- f. ENGR 422 Heat Transfer (prereq 311, 336, 339)

**Line 5 — 17 alternatives**, as listed in the shared component above. Number of distinct 2-course selections: **136**.

**Line 6 — fully expanded. Eligible ENGR courses, i.e. every ENGR code the catalogue defines, minus those consumed at the Core and lines 2-4:**
- ENGR 101 Exploring Engineering (**0.50 unit**)
- ENGR 207 Materials Science I
- ENGR 208 Materials Science II
- ENGR 225 Patents and Intellectual Property
- ENGR 226 Project Management/Societal Impact
- ENGR 260 Special Topics (no title; 1 unit by the p. 54 default) [G18]
- ENGR 263 Ethics of Computer Technology
- ENGR 302 Mechanical Engineering Tools
- ENGR 307 Directed Study (0.50 unit: "Directed Study courses (307, 1/2 unit; 370, one unit)", p. 54) [G18]
- ENGR 316 Digital Systems
- ENGR 317 Semiconductor Electronics
- ENGR 323 Electronics Integration
- ENGR 325 Embedded Microcomputer Systems
- ENGR 328 Robotics
- ENGR 330 Numerical Simulation
- ENGR 334 Mechanics of Materials I
- ENGR 336 Fluid Dynamics
- ENGR 339 Thermodynamics
- ENGR 342 Signal Processing
- ENGR 350 Engineering Design & Manufacturing
- ENGR 352 Engineering Electromagnetics
- ENGR 357 Internship (1 unit by the p. 54 default) [G18]
- ENGR 360 Special Topics (1 unit by the p. 54 default) [G18]
- ENGR 370 Directed Study (1 unit: "370, one unit", p. 54) [G18]
- whichever of ENGR 315, 321, 347, 414, 418, 422 were **not** used at line 4 (five of the six remain available)

Plus the six named Computer Science courses, closed:
- CS 223 Data Structures (prereq CS 220, which the Core supplies)
- CS 231 System Fundamentals (prereq CS 220 + mathematics placement)
- CS 315 Algorithmic Analysis (prereq CS 220 and one of MAT 243 or MAT 220 — **MAT 243 is on the Math & Basic Science list**, so this is reachable)
- CS 340 Computer Networks (prereq CS 223 and CS 231; "Offered alternate years")
- CS 345 Operating Systems (prereq CS 223 and CS 231; "Offered alternate years")
- CS 362 Foundations of Machine Learning (prereq CS 220 + mathematics placement + one statistics course from DSCI 110, PSY 217, MAT 217, MAT 327, ECO 257 — **none of which is on any Engineering list**)

- Type `open`: **none stated.** No petition clause for engineering electives. (The only petition in the section is the late-entry PHY substitution, p. 99.)

**Line 7 — the same 17 Math & Basic Science options**, used as replacements rather than additions.

### ambiguities

**A1 — "eleven additional units" versus "those twelve additional units", in consecutive sentences.**
- The text: "...and **eleven** additional units from Engineering courses or CS 223, CS 231, CS 315, CS 340, CS 345, CS 362. Up to four of **those twelve** additional units can be replaced with additional Math and Basic Science electives listed below." (p. 99)
- Reading 1 (adopted): "those twelve" counts the **one unit chosen at line 4 plus the eleven additional units** = 12 units of engineering-side coursework beyond ENGR 311 and ENGR 401. On this reading the two sentences are consistent and the substitution pool is the whole 12, including the line-4 choice.
- Reading 2: "eleven" is the error and the requirement is twelve additional units. Total would then be 26.5.
- Reading 3: "twelve" is the error and the requirement is eleven additional units, of which up to four may be replaced. Total 25.5, substitution pool 11.
- **Judged correct: Reading 1.** The decisive word is "**those**", a back-reference. A back-reference to a set of eleven cannot produce "twelve" by mistake as easily as it can by counting an adjacent requirement, and line 4 is the only adjacent one-unit engineering requirement. Reading 1 also leaves both numerals standing, which the other readings do not.
- **Registrar question, the catalogue reads two ways (checked Dec 21, 2026):** Reading A: 11 additional units, and "those twelve" = the one-unit ENGR 315/321/... choice + the 11, so that choice may also be swapped. Reading B: the requirement is 12 (or the 4-unit swap pool is only the 11). Changes total units by one and what may be swapped. Evidence: p.99: "one unit from ENGR 315, 321, 347, 414, 418 or 422; two units from the Math & Basic Science Electives listed below; and eleven additional units from Engineering courses or CS 223..."; p.99: "Up to four of those twelve additional units can be replaced" [Q041]

**A2 — No total is stated for the BS, and the section never says so.**
- Reading 1: the omission is an oversight; the total is the sum of the stated parts.
- Reading 2: the BS total is deliberately open because the "up to four replaced" clause makes it variable — but replacement does not change the count, only the source, so this reading fails.
- **Judged correct: Reading 1.** The decisive evidence is that every other major in the assigned sections states a total ("Total of 16 units" for the BA on the same page, p. 99; "Total of 13 courses" p. 88; "Total of 11 major courses" p. 89; "Total of 11.5 major courses" p. 84). The BS is the only one that does not.
- **No open question (checked Dec 21, 2026): the earlier doubt was the card writer's guess, not catalogue text.** A missing total creates no doubt by itself: every part of the BS is listed. The only open point is the 11-vs-12 question (Q041). Evidence: p.99: "Major: Bachelor of Science - Engineering: completion of the Engineering Core (10 units); ENGR 311; 401; one unit from ...; and eleven additional units" (no total stated) [Q042]

**A3 — Does "Engineering courses" at line 6 mean ENGR-prefix only?**
- Reading 1: yes. The sentence then names six CS courses separately as an exception, which would be unnecessary if "Engineering courses" were broader.
- Reading 2: it includes anything taught by the Department of Engineering.
- **Judged correct: Reading 1.** The decisive construction is "from Engineering courses **or** CS 223, CS 231, ...": the explicit naming of CS courses proves "Engineering courses" excludes them, hence excludes other prefixes too.
- **Department question (checked Dec 21, 2026):** Does ENGR 263 count toward the BS additional units when a student registers for it under its CS 263 or PHI 263 code? (ENGR 101 counting is a writer's guess: no words exclude it.) Evidence: p.99: "eleven additional units from Engineering courses or CS 223, CS 231, CS 315, CS 340, CS 345, CS 362"; p.100: ENGR 263 "Identical to ENGR 263 and PHI 263."; p.99: ENGR 101 "0.50 unit" (no exclusion stated) [Q043]

**A4 — Prerequisite chains reference a course that does not exist.**
"ENGR 325 Embedded Microcomputer Systems ... Prerequisites: **305**, 316." (p. 101). The catalogue defines no ENGR 305. The defined ENGR codes are 101, 190, 207, 208, 225, 226, 250, 260, 263, 302, 307, 311, 315, 316, 317, 321, 323, 325, 328, 330, 334, 336, 339, 342, 347, 350, 352, 357, 360, 370, 401, 408, 409, 414, 418, 422, 471.
- Reading 1: ENGR 305 is a typographic error, most plausibly for ENGR 302 Mechanical Engineering Tools (the only 30x course) or ENGR 315.
- Reading 2: ENGR 305 is a withdrawn course whose number was left in the prerequisite line.
- **Judged: unresolvable from the text.** Both readings leave ENGR 325 unenterable as printed. `external`.
- **Department question (checked Dec 21, 2026):** What is ENGR 325's first prerequisite, given that the catalogue lists no ENGR 305? Evidence: p.101: ENGR 325 "Prerequisites: 305, 316. Strongly recommended: 311."; no ENGR 305 entry in pp.99-103 [Q044]

### expected_planner_output

**exact set of course units required, counted** (under Ambiguity A1 Reading 1)

| # | Requirement | Units |
|---|---|---|
| 1 | Engineering Core: CHE 161, CS 220, MAT 121, MAT 122, PHY 245, PHY 162+186 (or 161+185), ENGR 190, ENGR 250, ENGR 408+409 or 471 | 10 |
| 2 | ENGR 311 | 1 |
| 3 | ENGR 401 | 0.5 |
| 4 | one of ENGR 315, 321, 347, 414, 418, 422 | 1 |
| 5 | two Math & Basic Science electives | 2 |
| 6 | eleven additional units (ENGR, or CS 223/231/315/340/345/362) | 11 |
| — | **total** | **25.5** |

Under Ambiguity A1 Reading 2 the total is **26.5**.

**catalogue_total**
**None stated.** The catalogue gives no total for the Bachelor of Science in Engineering. This is the only major in the six assigned sections without one.

**derived_total**
**25.5 units** (10 + 1 + 0.5 + 1 + 2 + 11), labelled **derived, not quoted**.

**total_matches**
**Cannot be assessed — there is nothing to match against.** A planner must display 25.5 as a derived figure and say the catalogue states no total. Note the figure is fragile: ENGR 401 is 0.50 unit (p. 102), ENGR 101 is 0.50 unit (p. 99), and ENGR 307 is 0.50 unit (p. 54; ENGR 260, 357, 360, 370 and 471 take the one-unit default, p. 54), so an elective selection [G18] can move the real total below 25.5 while still satisfying "eleven additional units" on a course count.

**cognates**
The catalogue does **not** use the word "cognate" in the Engineering section. Everything is counted inside the degree. Required from outside the ENGR prefix:
- Inside the Core: CHE 161, CS 220, MAT 121, MAT 122, PHY 245, and PHY 162 + PHY 186 (or PHY 161 + PHY 185) — **7 of the Core's 10 units are not ENGR courses.**
- Line 5: two Math & Basic Science electives — 2 units, all non-ENGR.
- Line 6: up to 11 units may be CS courses rather than ENGR.
- Line 7: up to 4 further units may be Math & Basic Science.
**Worst case for a planner keyed on prefix: only 3.5 of 25.5 units (ENGR 190, 250, 311, 401 and the 408/409 or 471 capstone — in fact 4.5) are guaranteed ENGR.** Precisely: ENGR 190 (1) + ENGR 250 (1) + capstone (1) + ENGR 311 (1) + ENGR 401 (0.5) = **4.5 guaranteed ENGR units out of 25.5**.

**core_overlap** (only where the catalogue states it)
- CS 220 — SM (p. 85; listed p. 38)
- MAT 121 — SM (p. 39) and QL (p. 52); MAT 122 — SM (p. 39) and QL (p. 52)
- CHE 161 — SL (p. 39)
- PHY 162 — SL (p. 40) and QL (p. 52); PHY 186 — SL (p. 40) and QL (p. 52)
- PHY 161 — SL (p. 40) and QL (p. 52); PHY 185 — SL (p. 40) and QL (p. 52) (substitution route)
- ENGR 263, if chosen as an elective — "Satisfies the PP Knowledge in the Hanover Core. Satisfies the W2 Skills in the Hanover Core.Satisfies the PP CCR. Satisfies the W2 ACE." (p. 100); listed under PP (p. 37) and W2 (p. 46)
- ENGR 225, if chosen — "Satisfies the W2 Skills in the Hanover Core. Satisfies the W2 ACE." (p. 100); listed under W2 (p. 46)
- ENGR 226, if chosen — "Satisfies CP Skills in the Hanover Core. Satisfies the CP ACE." (p. 100); listed under CP (p. 49)
- Math & Basic Science options with stated Core credit: BIO 161 — SL (p. 39), QL (p. 51); BIO 185 — SL (p. 39), QL (p. 51); MAT 243 — SM (p. 39); PHY 341 — W2 (p. 48)
- **Not in any Core list:** PHY 245, CHE 185, CHE 221, CHE 222, CHE 225, GEO 167, GEO 324, MAT 221, PHY 225, PHY 320, PHY 331, PHY 332, PHY 340, PHY 432, and every other ENGR course
- **The Core SM/SL requirement is fully discharged inside the major**: three disciplines (CS, MAT, and CHE/PHY) with CHE 161, PHY 162 and PHY 186 all SL.
- Remaining Core cost outside the major: LA (2), HS (2), PP (1, unless ENGR 263 is taken), RP (1), WL (2), W1 (1), W2 (1, unless ENGR 263/225/341), S (1), CP (1, unless ENGR 226), HW (1), plus FY (0.5) — roughly **12-13.5 units**.

**free_electives**
35 − 25.5 = **9.5 units**, and this must be read as an **upper bound that is already over-committed**. Against 9.5 remaining units the student still owes roughly 12-13.5 units of Core (see above). **If Core slots filled by major courses do not also reduce the Core obligation, the BS in Engineering does not fit inside 35 units.** It fits only if ENGR 263 (PP + W2), ENGR 226 (CP) and the SM/SL coverage are counted as discharging both the major and the Core — i.e. only if double-counting is permitted. The catalogue nowhere states that it is. **A planner must surface this as a hard feasibility warning, not as a free-elective figure.** Under Ambiguity A1 Reading 2 (26.5 units) the position is worse by one unit.

**blocking_conditions**
- ENGR 190 — Core, no stated prerequisite; "Fee charged" (p. 99).
- ENGR 250 prereq "MAT 122 and PHY 186, **with a grade of C or higher in both**" (p. 100) — a **grade condition**, not just a completion condition, and the only one of its kind in the assigned sections. Recommended: CS 220.
- ENGR 311 prereq "190, 250, PHY 245" (p. 100-101); "Fee charged".
- ENGR 401 prereq "Senior standing and declared major in Engineering or Engineering Science" (p. 102) — `external`.
- ENGR 207 prereq "CHE 161, MAT 122, PHY 186" (p. 100); ENGR 208 prereq "207 or PHY 225" (p. 100).
- ENGR 302 prereq 190 (p. 100). ENGR 315 prereq "250, PHY 245" (p. 101). ENGR 316 prereq "PHY 186, CS 220" (p. 101). ENGR 317 prereq 315 (p. 101). ENGR 321 prereq "250, CS 220" (p. 101). ENGR 323 prereq 250 (p. 101).
- **ENGR 325 prereq "305, 316" — ENGR 305 does not exist** (p. 101). See Ambiguity A4. `external`.
- ENGR 328 prereq "311, CS 220" (p. 101). ENGR 330 prereq "CS 220, PHY 186, PHY 245" (p. 101).
- ENGR 334 prereq "Phy 245, Phy 331" (p. 101) — **PHY 331 is only a Math & Basic Science elective, not a requirement**, so ENGR 334 silently costs an extra course unless PHY 331 was one of the two chosen at line 5.
- ENGR 336 prereq "Phy 245, Phy 320" (p. 102) — same issue with PHY 320.
- ENGR 339 prereq "CHE 161, PHY 320, and MAT 122" (p. 102) — same issue with PHY 320.
- ENGR 342 prereq 311 (p. 102). ENGR 347 prereq 311 (p. 102).
- ENGR 350 prereq "190, 207, 302" (p. 102) — three prior ENGR courses, none of them required.
- ENGR 352 prereq "250, PHY 245, PHY 332" (p. 102) — PHY 332 is elective-only.
- ENGR 414 prereq "207, 334" (p. 102-103) — and ENGR 334 itself needs PHY 331. Choosing ENGR 414 at line 4 therefore chains back through ENGR 207, ENGR 334 and PHY 331: **four prior courses for one line-4 choice.**
- ENGR 418 prereq 311 (p. 103). ENGR 422 prereq "311, 336, 339" (p. 103) — and 336 needs PHY 320, 339 needs PHY 320: choosing ENGR 422 at line 4 chains back through ENGR 336, ENGR 339 and PHY 320.
- CS 340 and CS 345, if chosen at line 6, are each "Offered alternate years" (p. 86) and both require CS 223 **and** CS 231.
- CS 362, if chosen at line 6, requires a statistics course from a list containing nothing on any Engineering list (p. 86).
- **Alternate-year offerings within ENGR: none stated.** The section never says which engineering courses are offered in alternate years, but it does say "create a four-year schedule as early as possible ... in consultation with ... the Director of the Engineering Program" (p. 99), which implies the schedule is not derivable from the catalogue. `external`.
- Fees: ENGR 190, 311, 315, 316, 317, 321, 323, 325, 328, 347, 350, 414, 418, 422 all carry "Fee charged".
- Degree-level: "**students pursuing a BS major will not be allowed to complete two majors**" (p. 8) — a BS Engineering student cannot double-major. 2.00 major GPA, max two D-range major courses, 50% of major at Hanover (p. 8). Dual BA/BS requires Provost approval and caps total units at 52.5 (p. 8).

### notes_for_reviewer

1. **"eleven additional units" and "those twelve additional units" contradict each other in consecutive sentences** (p. 99). See Ambiguity A1. This is the most consequential drafting defect in the section — it moves the degree total and changes what may be substituted.
2. **The BS states no total.** Every other major in these sections does. A planner must label 25.5 as derived.
3. **The BS may not fit in 35 units.** 25.5 required + roughly 12-13.5 units of uncovered Core exceeds 35 unless Core slots filled by major courses also discharge the Core. See `free_electives`. This is the finding most likely to produce an impossible plan.
4. **ENGR 305 does not exist** but is a prerequisite of ENGR 325 (p. 101). ENGR 325 cannot be planned.
5. **ENGR 263's cross-listing line is self-referential:** "Identical to ENGR 263 and PHI 263" (p. 100). The CS version reads "Identical to ENGR 263 and PHI 263" (p. 85), which is correct from CS's point of view. The ENGR entry should read "Identical to CS 263 and PHI 263". A planner matching cross-listings mechanically will fail to link ENGR 263 to CS 263.
6. **Several ENGR electives depend on PHY courses that are only optional**: ENGR 334 and ENGR 352 need PHY 331/PHY 332; ENGR 336, ENGR 339 and (via them) ENGR 422 need PHY 320. None of PHY 320, 331, 332 is required; all three are Math & Basic Science electives. A student picking ENGR 414 or ENGR 422 at line 4 incurs two to four unlisted prior courses.
7. **ENGR 250 requires a grade of C or higher in MAT 122 and PHY 186** (p. 100), not merely completion. ENGR 250 is a Core requirement, so this grade condition gates the entire degree. No other program in these sections has a course-level grade gate.
8. **Half-unit and unvalued courses:** ENGR 101 and ENGR 401 are 0.50 unit; ENGR 408 and ENGR 409 are 0.50 each; ENGR 307 is 0.50 (p. 54). ENGR 260, 357, 360, 370 and 471 carry the one-unit default (p. 54), so the 25.5 figure holds with ENGR 471. [G18]
9. **A BS Engineering student cannot take a second major** (p. 8) and cannot take an engineering minor (none exists, p. 99).
10. **ENGR 226 is the only CP-satisfying course** in either engineering program and it is optional. Given the Core squeeze in note 3, a planner should treat ENGR 226 and ENGR 263 as near-mandatory in practice even though the catalogue lists them as ordinary electives.
11. **GEO 167 and GEO 324 cannot be verified** from the sections assigned here; neither appears in any Hanover Core list.

---

## Program 2

### name
Engineering Science

### type
major-BA

### pages
99 (requirement sentence); 99-103 (ENGR course descriptions)

### verbatim
- "Major: Bachelor of Arts - Engineering Science (ENGS): completion of Engineering Core (10 units); one unit from the Math & Basic Science electives listed below; and five additional engineering units. A total of four of the six elective units must be at the 300 level or above. Total of 16 units." (p. 99)
- "The Engineering Science curriculum attracts students who wish to benefit from multidisciplinary studies, tailored around a compact engineering core, so that they effectively pursue careers in engineering management, consulting, public service, business, or entrepreneurship." (p. 99)

### requirements

1. `all of: Engineering Core (C1-C4 above)` — unit_value 10 — status **exact**
2. `1 unit from the Math & Basic Science Electives list (17 options)` — unit_value 1 — status **exact**
3. `5 units from ENGR, excluding Core courses` — unit_value 5 — status **ambiguous** (see A5)
4. `constraint: of the 6 units at lines 2+3, at least 4 must be at the 300 level or above` — unit_value 0 — status **ambiguous** (see A6)

### alternatives

**Line 2 — 17 alternatives**, the Math & Basic Science Electives list in full (see shared component above).

**Line 3 — fully expanded. Every ENGR code the catalogue defines, minus ENGR 190, ENGR 250 and the capstone (408/409/471) consumed by the Core:**
- 100-level: ENGR 101 Exploring Engineering (**0.50 unit**)
- 200-level: ENGR 207; ENGR 208; ENGR 225; ENGR 226; ENGR 260 (1 unit by the p. 54 default) [G19]; ENGR 263
- 300-level: ENGR 302; ENGR 307 (0.50 unit, p. 54) [G19]; ENGR 311; ENGR 315; ENGR 316; ENGR 317; ENGR 321; ENGR 323; ENGR 325 (**unenterable — prerequisite ENGR 305 does not exist**); ENGR 328; ENGR 330; ENGR 334; ENGR 336; ENGR 339; ENGR 342; ENGR 347; ENGR 350; ENGR 352; ENGR 357, ENGR 360, ENGR 370 (1 unit each by the p. 54 default; 370 "one unit", p. 54) [G19]
- 400-level: ENGR 401 (**0.50 unit**); ENGR 414; ENGR 418; ENGR 422
- **Not eligible under Reading 1 of A5:** CS 223, CS 231, CS 315, CS 340, CS 345, CS 362 — the BS sentence names them explicitly and the BA sentence does not.
- Type `open`: none stated.

### ambiguities

**A5 — "five additional engineering units": ENGR-prefix only, or the BS's wider pool?**
- Reading 1: ENGR prefix only. The BS sentence spells out "from Engineering courses **or** CS 223, CS 231, CS 315, CS 340, CS 345, CS 362" (p. 99); the BA sentence says only "five additional **engineering** units". A list stated in one place and omitted in the parallel place is a difference.
- Reading 2: the CS courses are available to both, the BA sentence simply being briefer.
- **Judged correct: Reading 1.** The decisive evidence is that the two sentences sit in consecutive paragraphs on the same page and only one carries the CS list. The BA is described as "multidisciplinary studies, tailored around a **compact engineering core**" (p. 99), which would be served by a wider pool — so the reading cuts against the programme's own rationale, but the text is the text.
- **Settled by the catalogue (checked Dec 21, 2026):** For the BA, the five units must be engineering (ENGR) units; the CS list is attached only to the BS sentence. Evidence: p.99 BA: "one unit from the Math & Basic Science electives listed below; and five additional engineering units."; p.99 BS: "eleven additional units from Engineering courses or CS 223, CS 231, CS 315, CS 340, CS 345, CS 362" [Q045]

**A6 — "A total of four of the six elective units must be at the 300 level or above": which six?**
- Reading 1 (adopted): the six are line 2 (1 unit of Math & Basic Science) + line 3 (5 additional engineering units) = 6 elective units, of which 4 must be 300+. This is arithmetically exact and is the only grouping in the sentence that sums to six.
- Reading 2: the six are the five engineering units plus the capstone.
- Reading 3: the six are the five engineering units plus ENGR 401 — but ENGR 401 is not a BA requirement.
- **Judged correct: Reading 1.** The decisive words are "**the six elective units**" placed immediately after a sentence that has just named one elective unit and five additional units. 1 + 5 = 6.
- **Settled by the catalogue (checked Dec 21, 2026):** Yes. The six elective units are the one Math & Basic Science unit plus the five engineering units, so a 300-level science elective counts toward the four. Evidence: p.99: "one unit from the Math & Basic Science electives listed below; and five additional engineering units. A total of four of the six elective units must be at the 300 level or above." [Q046]

**A7 — Does ENGR 101 count, and can half-units satisfy the five?**
- **No open question (checked Dec 21, 2026): the earlier doubt was the card writer's guess, not catalogue text.** Nothing in the BA sentence excludes ENGR 101 or half-unit courses; the doubt rests on the writer reading the course description as a restriction. Evidence: p.99: "five additional engineering units"; p.99: ENGR 101 "For students who are intrigued by engineering ... 0.50 unit." (no restriction stated) [Q047]

### expected_planner_output

**exact set of course units required, counted**

| # | Requirement | Units |
|---|---|---|
| 1 | Engineering Core: CHE 161, CS 220, MAT 121, MAT 122, PHY 245, PHY 162+186 (or 161+185), ENGR 190, ENGR 250, ENGR 408+409 or 471 | 10 |
| 2 | one Math & Basic Science elective | 1 |
| 3 | five additional engineering units | 5 |
| 4 | (≥4 of the 6 elective units at 300 level or above) | — |
| — | **total** | **16** |

**catalogue_total**
"Total of 16 units." (p. 99)

**derived_total**
10 + 1 + 5 = **16 units**.

**total_matches**
**Yes.** The BA reconciles exactly, ENGR 471 being 1.00 unit by the p. 54 default, provided no half-unit elective is used. Using ENGR 101, ENGR 307 (0.50, p. 54) or ENGR 401 [G19] among the five additional units keeps the unit arithmetic intact but increases the course count, so a planner counting courses will show 17 or 18 courses against a stated 16 units.

**cognates**
The catalogue uses no cognate language. Required from outside the ENGR prefix:
- Inside the Core: CHE 161, CS 220, MAT 121, MAT 122, PHY 245, PHY 162 + PHY 186 (or PHY 161 + PHY 185) — **7 units**
- Line 2: one Math & Basic Science elective — **1 unit**
**Guaranteed ENGR units: ENGR 190 (1) + ENGR 250 (1) + capstone (1) + five additional (5) = 8 of 16.** Exactly half the degree is non-ENGR coursework.

**core_overlap** (only where the catalogue states it)
Identical to the BS for the shared Core: CS 220 — SM (p. 38); MAT 121, MAT 122 — SM (p. 39) and QL (p. 52); CHE 161 — SL (p. 39); PHY 162, PHY 186 — SL (p. 40) and QL (p. 52); PHY 161, PHY 185 — SL (p. 40) and QL (p. 52).
Electives with stated Core credit: ENGR 263 — PP (p. 37) and W2 (p. 46), stated at p. 100; ENGR 225 — W2 (p. 46), stated at p. 100; ENGR 226 — CP (p. 49), stated at p. 100; BIO 161, BIO 185 — SL (p. 39) and QL (p. 51); MAT 243 — SM (p. 39); PHY 341 — W2 (p. 48).
PHY 245 is in no Core list.
SM/SL is fully discharged inside the Core, as for the BS.
Remaining Core cost outside the major: LA (2), HS (2), PP (1 unless ENGR 263), RP (1), WL (2), W1 (1), W2 (1 unless ENGR 263/225/341), S (1), CP (1 unless ENGR 226), HW (1), FY (0.5) — roughly **12-13.5 units**.

**free_electives**
35 − 16 = **19 units**, an **upper bound**. Against those 19 the student owes roughly 12-13.5 units of uncovered Core, leaving about **5.5-7 genuinely free units**. Unlike the BS, the BA fits comfortably inside 35 units whether or not double-counting is permitted. Flagged as an upper bound because double-counting of Core slots with major courses (ENGR 263, ENGR 226, the SM/SL coverage) is undetermined in the catalogue.

**blocking_conditions**
All Core and ENGR prerequisites listed under the BS apply identically, in particular:
- ENGR 250 prereq "MAT 122 and PHY 186, **with a grade of C or higher in both**" (p. 100) — gates the Core.
- ENGR 311 prereq "190, 250, PHY 245" (p. 100-101) — and ENGR 311 is **not** required for the BA, but it is the prerequisite of ENGR 328, 342, 347, 418 and 422, five of the 300-level electives the BA's four-at-300 rule pushes students toward. A BA student must effectively take ENGR 311 to reach most 300-level engineering courses.
- ENGR 350 prereq "190, 207, 302" (p. 102); ENGR 414 prereq "207, 334" (p. 102-103); ENGR 422 prereq "311, 336, 339" (p. 103) — deep chains.
- ENGR 334 needs PHY 331; ENGR 336 and ENGR 339 need PHY 320; ENGR 352 needs PHY 332 — all elective-only courses.
- **ENGR 325 is unenterable** (prerequisite ENGR 305 does not exist, p. 101).
- "Late-entry engineering or engineering science students can petition to SAAC to substitute PHY 161 and PHY 185 for PHY 162 and PHY 186" (p. 99) — `external`.
- "create a four-year schedule as early as possible ... in consultation with their Academic Advisor and the Director of the Engineering Program" (p. 99) — the section gives no term or alternate-year information, so the schedule is not derivable from the catalogue. `external`.
- Degree-level: as a **BA**, the two-major prohibition on p. 8 does **not** apply, so Engineering Science may be paired with a second BA major, subject to "At least 7 courses for a major ... must be unique" (p. 11). With 16 units, 9 may be shared — in principle generous, but the Core's 7 non-ENGR units are the most shareable part.
- 2.00 major GPA, max two D-range major courses, 50% of major at Hanover (p. 8).

### notes_for_reviewer

1. **The BA's "four of the six elective units at 300 level or above" is the binding constraint, and the 300-level engineering courses are prerequisite-heavy.** ENGR 311 is not required but is the gateway to five of them. A planner that fills the five additional units without routing through ENGR 311 or ENGR 207/302 will produce a plan the prerequisites block.
2. **The BA appears to be denied the CS electives the BS is granted** (Ambiguity A5). Given the BA's stated audience — "engineering management, consulting, public service, business, or entrepreneurship" (p. 99) — this looks like a drafting omission rather than a design choice, but the text supports only the narrow reading.
3. **ENGR 325 is unenterable** (note 4 of the BS applies identically).
4. **"Engineering Science" is not in the catalogue's own list of majors.** The list on p. 9 names "engineering" and nothing else from this department, yet the section defines two distinct degrees with different requirements and different totals (p. 99). A planner driven by the p. 9 list will not know Engineering Science exists; one driven by p. 99 will not find it on p. 9.
5. **The ENGS abbreviation appears once** — "Engineering Science (ENGS)" (p. 99) — and no course carries an ENGS prefix. A planner must not search for ENGS courses.
6. **Half-unit courses (ENGR 101, ENGR 307, ENGR 401) can satisfy "units" while inflating the course count.** ENGR 260, 357, 360 and 370 are 1 unit each by the p. 54 default. See Ambiguity A7. [G19]
7. **Both engineering degrees share one Core, so a student switching between them loses nothing already completed** — 10 of the BA's 16 units and 10 of the BS's 25.5 are identical. Worth surfacing, because the BS's feasibility problem (BS note 3) makes a switch to the BA a realistic remedy.
8. **No engineering minor exists** — stated twice, at p. 99 ("Minors are not offered.") and by omission from pp. 11-12.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| BIO 161 | This class is open only to first-year students. | 1 unit (default, p.54) | 66 |
| BIO 185 | Prerequisite: BIO 161. | 1 unit (default, p.54) | 66 |
| CHE 161 | none printed | 1 unit (default, p.54) | 73 |
| CHE 185 | Prerequisite: 161. | 1 unit (default, p.54) | 73 |
| CHE 221 | Prerequisite: Che 185. | 1 unit (default, p.54) | 74 |
| CHE 222 | Prerequisite: Che 221. | 1 unit (default, p.54) | 74 |
| CHE 225 | Prerequisite CHE 185. | 1 unit (default, p.54) | 74 |
| CS 220 | none printed | 1 unit (default, p.54) | 85 |
| CS 223 | Prerequisites: 220. | 1 unit (default, p.54) | 85 |
| CS 231 | Prerequisites: 220; | 1 unit (default, p.54) | 85 |
| CS 263 | Prerequisite: Sophomore standing. Identical to ENGR 263 and PHI 263. | 1 unit (default, p.54) | 85 |
| CS 315 | Recommended by end of junior year. Prerequisites: 220 and one of Mat 243 or Mat 220. | 1 unit (default, p.54) | 85 |
| CS 340 | Prerequisite: 223 and 231. Offered alternate years. | 1 unit (default, p.54) | 86 |
| CS 345 | Prerequisite: 223 and 231. Offered alternate years. | 1 unit (default, p.54) | 86 |
| CS 362 | Prerequisites: CS 220; | 1 unit (default, p.54) | 86 |
| DSCI 110 | Prerequisite: MAT 101 or MAT 113 or MAT 121 (or above), or placement at the Ready for Precalculus level (or above). | 1 unit (default, p.54) | 88 |
| ECO 113 | none printed | 1 unit (default, p.54) | 89 |
| ECO 114 | none printed | 1 unit (default, p.54) | 89 |
| ECO 161 | none printed | 1 unit (default, p.54) | 89 |
| ECO 257 | Prerequisite: 113 or 114. | 1 unit (default, p.54) | 90 |
| EDU 360 | none printed | 1 unit (default, p.54) | 98 |
| EDU 499 | none printed | 1 unit (default, p.54) | 98 |
| ENGR 101 | none printed | 0.50 unit (stated) | 99 |
| ENGR 190 | none printed | 1 unit (default, p.54) | 99 |
| ENGR 207 | Prerequisites: CHE 161, MAT 122, PHY 186. | 1 unit (default, p.54) | 100 |
| ENGR 208 | Prerequisites: 207 or PHY 225. | 1 unit (default, p.54) | 100 |
| ENGR 225 | Identical to BUSN 225. | 1 unit (default, p.54) | 100 |
| ENGR 226 | none printed | 1 unit (default, p.54) | 100 |
| ENGR 250 | Prerequisites: MAT 122 and PHY 186, with a grade of C or higher in both. | 1 unit (default, p.54) | 100 |
| ENGR 260 | none printed | 1 unit (default, p.54) | 100 |
| ENGR 263 | Prerequisite: Sophomore standing. Identical to ENGR 263 and PHI 263. | 1 unit (default, p.54) | 100 |
| ENGR 302 | Prerequisite: 190. | 1 unit (default, p.54) | 100 |
| ENGR 305 | no course entry in the 2026-27 catalogue | | |
| ENGR 307 | none printed | 0.5 unit (Directed Study 307, p.54) | 100 |
| ENGR 311 | Prerequisites: 190, 250, PHY 245. | 1 unit (default, p.54) | 100 |
| ENGR 315 | Prerequisites: 250, PHY 245. | 1 unit (default, p.54) | 101 |
| ENGR 316 | Prerequisites: PHY 186, CS 220. | 1 unit (default, p.54) | 101 |
| ENGR 317 | Prerequisites: 315. | 1 unit (default, p.54) | 101 |
| ENGR 321 | Prerequisite: 250, CS 220. | 1 unit (default, p.54) | 101 |
| ENGR 323 | Prerequisite: 250. | 1 unit (default, p.54) | 101 |
| ENGR 325 | Prerequisites: 305, 316. | 1 unit (default, p.54) | 101 |
| ENGR 328 | Prerequisites: 311, CS 220. | 1 unit (default, p.54) | 101 |
| ENGR 330 | Prerequisites: CS 220, PHY 186, PHY 245. | 1 unit (default, p.54) | 101 |
| ENGR 334 | Prerequisites: Phy 245, Phy 331. | 1 unit (default, p.54) | 101 |
| ENGR 336 | Prerequisites: Phy 245, Phy 320. | 1 unit (default, p.54) | 102 |
| ENGR 339 | Prerequisites: CHE 161, PHY 320, and MAT 122. | 1 unit (default, p.54) | 102 |
| ENGR 342 | Prerequisite: 311. | 1 unit (default, p.54) | 102 |
| ENGR 347 | Prerequisite: 311. | 1 unit (default, p.54) | 102 |
| ENGR 350 | Prerequisites: 190, 207, 302. | 1 unit (default, p.54) | 102 |
| ENGR 352 | Prerequisites: 250, PHY 245, PHY 332. | 1 unit (default, p.54) | 102 |
| ENGR 357 | none printed | 1 unit (default, p.54) | 102 |
| ENGR 360 | none printed | 1 unit (default, p.54) | 102 |
| ENGR 370 | none printed | 1 unit (Directed Study 370, p.54) | 102 |
| ENGR 401 | Prerequisites: Senior standing and declared major in Engineering or Engineering Science. 0.50 unit. | 0.50 unit (stated) | 102 |
| ENGR 408 | none printed | 0.50 unit (stated) | 102 |
| ENGR 409 | none printed | 0.50 unit (stated) | 102 |
| ENGR 414 | Prerequisite: 207, 334. | 1 unit (default, p.54) | 102 |
| ENGR 418 | Prerequisites: 311. | 1 unit (default, p.54) | 103 |
| ENGR 422 | Prerequisites: 311, 336, 339. | 1 unit (default, p.54) | 103 |
| ENGR 471 | none printed | 1 unit (default, p.54) | 103 |
| GEO 167 | Not open to students with prior credit in a 16X course. | 1 unit (default, p.54) | 116 |
| GEO 324 | Prerequisite: a 16X course. Not open to students with credit in GEO 323. Offered Winter Term alternate years. | 1 unit (default, p.54) | 117 |
| MAT 121 | Prerequisite: MAT 113, or placement at the Ready for Calculus level. | 1 unit (default, p.54) | 139 |
| MAT 122 | Prerequisite: 121 or equivalent college course, or placement via departmental placement test. | 1 unit (default, p.54) | 139 |
| MAT 217 | none printed | 1 unit (default, p.54) | 139 |
| MAT 220 | none printed | 1 unit (default, p.54) | 139 |
| MAT 221 | Prerequisite: 122 or equivalent. | 1 unit (default, p.54) | 140 |
| MAT 243 | Prerequisite MAT 101 MAT 113, MAT 121 (or above), or placement at the Ready for Precalculus level or above, or concurrent enrollment in MAT 101. | 1 unit (default, p.54) | 140 |
| MAT 327 | Prerequisite: 122. | 1 unit (default, p.54) | 140 |
| PHI 263 | Prerequisite: Sophomore standing. Identical to ENGR 263 and PHI 263. | 1 unit (default, p.54) | 150 |
| PHY 161 | Prerequisite: MAT 101, MAT 113, MAT 121 (or above), placement at the Ready for Precalculus level or above, or concurrent enrollment in MAT 101. Not open to students with prior credit in Phy 162 or equivalent. | 1 unit (default, p.54) | 151 |
| PHY 162 | Prerequisite: MAT121 (or above) or concurrent enrollment in MAT 121. Not open to students with prior credit in Phy 161 or equivalent. | 1 unit (default, p.54) | 151 |
| PHY 185 | Prerequisite: 161 or 162. Not open to students with prior credit in Phy 186 or equivalent. | 1 unit (default, p.54) | 151 |
| PHY 186 | Prerequisites: 161 or 162; Not open to students with prior credit in PHY 185 or equivalent. | 1 unit (default, p.54) | 152 |
| PHY 225 | Prerequisite: 186. | 1 unit (default, p.54) | 152 |
| PHY 245 | Prerequisite: MAT 122. | 1 unit (default, p.54) | 152 |
| PHY 320 | Prerequisite: 186. | 1 unit (default, p.54) | 152 |
| PHY 331 | Prerequisites: 162 and MAT 122. | 1 unit (default, p.54) | 152 |
| PHY 332 | Prerequisite: 186. | 1 unit (default, p.54) | 152 |
| PHY 340 | Prerequisite:186. | 1 unit (default, p.54) | 152 |
| PHY 341 | Prerequisite: PHY 225. Offered alternate years. | 1 unit (default, p.54) | 153 |
| PHY 432 | Prerequisite: 225. | 1 unit (default, p.54) | 153 |
| PSY 217 | none printed | 1 unit (default, p.54) | 157 |
