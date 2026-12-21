# Derived Requirements — Art and Design (catalogue pages 58–61)

Source file: `/home/claude/review/sections/art-and-design.txt`
Shared frame: `/home/claude/review/college-rules.txt` (pp. 7–16), `/home/claude/review/core-rules.txt` (pp. 27–54)

**Programs found in this section: 3** — Major in Art and Design (BA), Art minor, Design minor.

All three requirement statements sit on **page 58**, immediately under the department heading. The ARTD course descriptions they point to run pages 58–61. Page 58 is shared with the tail of the Archaeology minor (claimed in `archaeology.md`) and page 61 is shared with the head of Art History (claimed in `art-history.md`).

Degree variant: "art and design" appears in the list of majors (p. 9) with no Bachelor of Science option mentioned anywhere in this section, so the catalogue's default applies — "If a major listed in the Catalog does not mention a Bachelor of Science option, the default is that the major leads to a Bachelor of Arts degree" (p. 10). BA only; no track or concentration is declared. The eight media sequences are **options inside one requirement line, not named tracks**: the catalogue gives them no names as credentials and records nothing about them on the degree.

The minors list (p. 11) names "art" and "design" as two separate minors, matching the two minor clauses here. Note that the minor is called **art**, not "art and design"; a planner keying on the department name will not find it.

---

## Program 1

### name
Art and Design

### type
major-BA

### pages
58 (requirement text); 58–61 (ARTD course descriptions); 61–63 (ARTH course descriptions for the two art-history lines)

### verbatim

> "Major: 126; 171; 172; a 3-course sequence in one of – ceramics, graphic design, illustration, painting, photography, printmaking, drawing, or sculpture; 402; 471 (culminating experience); 3 additional art electives." — p. 58

> "Two Art History courses: a Western Art History course (ARTH 112, 328, 339, 343, 344, or 345) and an Eastern Art History course (ARTH 111, 210 or 212) or others by petition. Total of 12.5 major courses." — p. 58

> "ARTD 402 Senior Workshops - A series of required preparatory projects that support the thesis exhibition experience. 0.50 unit." — p. 60

> "ARTD 307 Directed Study - Does not count towards Art and Design major or minor. 0.50 unit." — p. 59

> "ARTD 357 Internship: - Off-campus supervised experience in art. Majors only." — p. 60

> "ARTD 457 Art Internship - Supervised off-campus educational experience in a professional environment. Majors only." — p. 61

### requirements

1. `all of: ARTD 126` — unit_value 1 — status **exact**
2. `all of: ARTD 171` — unit_value 1 — status **exact**
3. `all of: ARTD 172` — unit_value 1 — status **exact**
4. `sequence (choose 1): ARTD 227+ARTD 327+ARTD 427 | ARTD 210+ARTD 310+ARTD 410 | ARTD 213+ARTD 313+ARTD 413 | ARTD 248+ARTD 348+ARTD 448 | ARTD 237+ARTD 337+ARTD 437 | ARTD 236+ARTD 336+ARTD 436 | ARTD 126+ARTD 226+ARTD 326 | ARTD 231+ARTD 331+ARTD 431` — unit_value 3 — status **ambiguous** (the catalogue names eight media but no course codes; the codes above are reconstructed from the course titles on pp. 58–61, and the drawing option collides with line 1 — see ambiguity 1 and ambiguity 2)
5. `all of: ARTD 402` — unit_value **0.5** — status **exact** (the description states "0.50 unit", p. 60)
6. `all of: ARTD 471` (culminating experience) — unit_value 1 — status **exact**
7. `3 units from ARTD`, excluding ARTD 307 and excluding any course already counted at lines 1–6 — unit_value 3 — status **ambiguous** (whether "art electives" means ARTD only — see ambiguity 3)
8. `1 of: ARTH 112, ARTH 328, ARTH 339, ARTH 343, ARTH 344, ARTH 345` (Western Art History) — unit_value 1 — status **external** (an "or others by petition" escape attaches to this clause; see ambiguity 4)
9. `1 of: ARTH 111, ARTH 210, ARTH 212` (Eastern Art History) — unit_value 1 — status **external** (same petition escape)

### alternatives

**Line 4 — the 3-course sequence. Eight alternatives, all enumerated, with the codes reconstructed from the catalogue's own course titles:**

1. **Ceramics** — ARTD 227 Ceramics I (p. 59) + ARTD 327 Ceramics II (p. 60) + ARTD 427 Ceramics III (p. 61). Chain: 327 requires 227; 427 requires 327.
2. **Graphic design** — ARTD 210 Graphic Design I (p. 58) + ARTD 310 Graphic Design II (p. 60) + ARTD 410 Graphic Design III (p. 61). Chain: 310 requires 210; 410 requires 310. ARTD 210 is "Identical to COM 210" (p. 58).
3. **Illustration** — ARTD 213 Illustration I (p. 58) + ARTD 313 Illustration II (p. 60) + ARTD 413 Illustration III (p. 61). Chain: 313 requires 213; 413 requires 313.
4. **Painting** — ARTD 248 Painting I (p. 59) + ARTD 348 Painting II (p. 60) + ARTD 448 Painting III (p. 61). Chain: 348 requires 248; 448 requires 348.
5. **Photography** — ARTD 237 Photography I (p. 59) + ARTD 337 Photography II (p. 60) + ARTD 437 Photography III (p. 61). Chain: 337 requires 237; 437 requires 337.
6. **Printmaking** — ARTD 236 Printmaking I (p. 59) + ARTD 336 Printmaking II (p. 60) + ARTD 436 Printmaking III (p. 61). Chain: 336 requires 236; 436 requires 336.
7. **Drawing** — ARTD 126 Drawing I (p. 58) + ARTD 226 Drawing II (p. 59) + ARTD 326 Drawing III (p. 60). Chain: 226 requires 126; 326 requires 226. **This option overlaps line 1, which already requires ARTD 126.** See ambiguity 2.
8. **Sculpture** — ARTD 231 Sculpture I (p. 59) + ARTD 331 Sculpture II (p. 60) + ARTD 431 Sculpture III (p. 61). Chain: 331 requires 231; 431 requires 331.

Type: closed as to the eight media (the catalogue's list is "one of – ceramics, graphic design, illustration, painting, photography, printmaking, drawing, or sculpture", p. 58, with no "or others"); **unnamed** as to the courses, since no codes are given. Every sequence is a strict three-term prerequisite chain, so line 4 costs a minimum of three terms whichever option is chosen.

**Line 7 — the 3 additional art electives (open within ARTD, minus exclusions).** Every ARTD course described in this section, with its eligibility:
- ARTD 126, 171, 172 — already consumed by lines 1–3; cannot double as electives
- ARTD 210 Graphic Design I (p. 58) — eligible if not used in the sequence
- ARTD 213 Illustration I (p. 58) — eligible if not used in the sequence
- ARTD 224 Design Thinking and Problem Solving (p. 59) — eligible; belongs to no sequence
- ARTD 226 Drawing II (p. 59) — eligible if not used in the sequence
- ARTD 227 Ceramics I (p. 59) — eligible if not used in the sequence
- ARTD 231 Sculpture I (p. 59) — eligible if not used in the sequence
- ARTD 236 Printmaking I (p. 59) — eligible if not used in the sequence
- ARTD 237 Photography I (p. 59) — eligible if not used in the sequence
- ARTD 248 Painting I (p. 59) — eligible if not used in the sequence
- ARTD 260 Special Topics (p. 59) — eligible; "Special Topics may occasionally carry added fees"
- **ARTD 307 Directed Study — EXCLUDED.** "Does not count towards Art and Design major or minor. 0.50 unit." (p. 59)
- ARTD 310, 313, 326, 327, 331, 336, 337, 348 (p. 60) — eligible if not used in the sequence
- ARTD 357 Internship (p. 60) — eligible, "Majors only"; no unit value stated
- ARTD 360 Special Topics (p. 60) — eligible
- ARTD 370 Directed Study (p. 60) — eligible; note that 307 is excluded by name but **370 is not**
- ARTD 402 Senior Workshops (p. 60) — already consumed by line 5
- ARTD 410, 413, 427, 431, 436, 437, 448 (p. 61) — eligible if not used in the sequence, but each sits at the top of a prerequisite chain
- ARTD 457 Art Internship (p. 61) — eligible, "Majors only"
- ARTD 471 Senior Thesis (p. 61) — already consumed by line 6
- Type **open** for whether non-ARTD "art" courses qualify (see ambiguity 3)

**Line 8 — Western Art History. Six alternatives, all enumerated:**
1. ARTH 112 History of Western Art (described p. 62)
2. ARTH 328 Contemporary Art (described p. 63) — "Field trips to major museums and galleries"
3. ARTH 339 — **no description exists in the catalogue text**; titled "Ancient Art and Architecture" only in the Core LA list (p. 29)
4. ARTH 343 Baroque & 18th Cent Art/Architectur (p. 63) — "Offered alternate years"
5. ARTH 344 19th Century Art and Architecture (p. 63) — "Offered alternate years"
6. ARTH 345 Art in the United States (p. 63) — "Offered alternate years"; "Field trips are a required element of this class"
7. **Open alternative:** "or others by petition" (p. 58). Type: **open / external** — any other course accepted on petition. The catalogue does not say who decides or on what grounds.

**Line 9 — Eastern Art History. Three alternatives, all enumerated:**
1. ARTH 111 History of Eastern Art (described p. 62)
2. ARTH 210 Arts & Culture of China (p. 62) — "Prerequisite: Sophomore standing or above"
3. ARTH 212 Arts and Cultures of Japan (p. 62)
4. **Open alternative:** "or others by petition" (p. 58). Type: **open / external**.

Taking lines 8 and 9 together with the named lists only, there are 6 × 3 = **18 art-history pairs**, plus an undetermined number admitted by petition.

### ambiguities

**Ambiguity 1 — the sequence line names media, not courses.**
- Reading A: Each medium maps to the obvious Roman-numeral chain in the course list (I → II → III), as reconstructed above.
- Reading B: A "3-course sequence in graphic design" could be assembled from any three graphic-design-related courses — e.g. 210 + 310 + 224 — rather than the strict I/II/III chain.
- **I judge Reading A correct.** Two things decide it. First, the catalogue's word is "**sequence**", which in this section can only mean the prerequisite chains it actually builds: every medium has exactly three courses numbered I, II and III, each stating the previous one as its prerequisite (e.g. "Prerequisite: ARTD 310" on 410, p. 61). Second, the count works: three courses per medium is exactly three, with no choice left over, and the stated total of 12.5 depends on the sequence costing exactly 3 units. Reading B would make the number of sequence courses indeterminate.
- **A registrar would have to confirm** the code mapping, because the catalogue never writes it down. A planner is reconstructing eight requirement sets from course titles. That reconstruction is sound but it is a reconstruction, and it should be labelled as such in any tool that shows it.

**Ambiguity 2 — the drawing sequence collides with the separately required ARTD 126. This is the most serious defect in this program.**

The major requires ARTD 126 outright (line 1) and offers "drawing" as one of the eight sequence media (line 4). The only drawing courses in the catalogue are ARTD 126 Drawing I, ARTD 226 Drawing II and ARTD 326 Drawing III (pp. 58–60). So a student choosing drawing has three candidate readings:

1. **Reading A — ARTD 126 counts twice.** It satisfies line 1 and also serves as the first course of the drawing sequence. The student takes 126 + 226 + 326 and the major's distinct course set is 126, 171, 172, 226, 326, 402, 471, 3 electives, 2 art history = **11.5 units, not 12.5**.
2. **Reading B — the drawing sequence is 226 + 326 + one more drawing course.** There is no fourth drawing course in the catalogue, so this reading makes the drawing option unsatisfiable.
3. **Reading C — the student takes 126 + 226 + 326 and must add a fourth course elsewhere** (a fourth elective) to reach 12.5. The catalogue says nothing about this.

- **I judge Reading A to be what the text produces and Reading C to be what the stated total requires**, and I do not think the text resolves the conflict. The deciding words are on both sides: "126; 171; 172; a 3-course sequence in one of – ... drawing ..." (p. 58) plainly lists 126 as its own item *and* lists drawing as a sequence option, while "**Total of 12.5 major courses**" (p. 58) is arithmetic that only holds if the sequence contributes three courses none of which is already counted. For every other medium the two statements agree: ceramics, graphic design, illustration, painting, photography, printmaking and sculpture all start at a course (227, 210, 213, 248, 237, 236, 231) that line 1 does not require, so the sequence adds a clean 3. Drawing is the single option where they do not agree, which is the signature of an oversight rather than a design.
- **A registrar would have to confirm** whether a student electing the drawing sequence completes 11.5 or 12.5 units, and if 12.5, which fourth course fills the gap. Until that is answered, a planner should either refuse to offer the drawing sequence or offer it with an explicit warning that the unit total does not resolve.

**Ambiguity 3 — what is an "art elective"?**
- Reading A: ARTD only. "3 additional art electives" (p. 58) sits in a clause whose every other item is a bare ARTD number, and the art-history requirement is stated separately and prefixed "ARTH".
- Reading B: ARTD or ARTH. "Art" is the department's informal name and the minor is literally called the "Art minor" (p. 58).
- **I judge Reading A correct.** Three things decide it. First, the clause's own structure: the sentence lists "126; 171; 172; ... 402; 471 ...; 3 additional art electives" with bare numbers throughout, and then starts a **new sentence** — "Two Art History courses: ..." — in which every code is written with the ARTH prefix (p. 58). The prefix is used precisely where the department changes. Second, ARTD 307's exclusion is phrased "Does not count towards Art and Design major or minor" (p. 59), language that presupposes "art" and "design" name the ARTD offerings. Third, the total holds either way, so arithmetic does not decide it — but Reading B would make the two named art-history courses redundant as a distinct requirement, since electives could supply them.
- **A registrar would have to confirm** whether ARTH courses beyond the two required ones may count as "additional art electives". This matters directly to double-programme students: an Art History minor requires ARTH 112 plus four more ARTH courses (p. 61), and whether those can also count as art electives changes whether the combination is feasible under the uniqueness rule on p. 12.

**Ambiguity 4 — what does "or others by petition" attach to?**
- Reading A: Only to the Eastern list. The phrase sits immediately after "(ARTH 111, 210 or 212)".
- Reading B: To both lists. The sentence is a single requirement about two art-history courses, and the phrase closes it.
- **I judge Reading B correct, with moderate confidence.** The deciding structure is that "Two Art History courses:" governs the whole sentence, and "or others by petition" is positioned after both parenthetical lists have closed, at the end of the sentence, before the total — a position that reads as closing the whole requirement rather than the last parenthesis. Reading A would also produce an odd asymmetry, with the six-course Western list closed and the three-course Eastern list open. But the phrase is genuinely adjacent to the Eastern parenthesis, and a stricter reading is defensible.
- **A registrar would have to confirm** whether a petition can substitute for a Western art-history course. The practical case is a student who wants ARTH 225 (Classical art and archaeology, p. 63) or ARTH 335 (Archaeology of East Asia, p. 63) to count — neither is on either list, though ARTH 335 is plainly Eastern and ARTH 225 plainly Western in subject.

**Ambiguity 5 — may ARTD 370 count as an elective when ARTD 307 cannot?**
- Reading A: Yes. The catalogue excludes 307 by name and says nothing about 370 (pp. 59–60).
- Reading B: No. Both are Directed Study; the exclusion was meant for the category.
- **I judge Reading A correct.** The deciding fact is that the exclusion is written into one course's description and not the other's, when the two descriptions are fourteen lines apart in the same list — "ARTD 307 Directed Study - **Does not count towards Art and Design major or minor.** 0.50 unit." (p. 59) versus "ARTD 370 Directed Study - An advanced study proposed by the student, work is produced in consultation with a faculty Art and Design advisor. Fee charged." (p. 60), which carries no exclusion and whose text positively connects it to the department. A departmental advisor's supervision is written into 370 and not into 307.
- **A registrar would have to confirm** that ARTD 370 counts. A planner that generalises 307's exclusion to all directed study will understate a student's options; one that misses 307's exclusion will count a course that cannot count.

### expected_planner_output

**Exact set of course units required, counted:**

| # | Requirement | Units |
|---|---|---|
| 1 | ARTD 126 | 1 |
| 2 | ARTD 171 | 1 |
| 3 | ARTD 172 | 1 |
| 4 | 3-course sequence in one medium | 3 |
| 5 | ARTD 402 Senior Workshops | 0.5 |
| 6 | ARTD 471 Senior Thesis | 1 |
| 7 | 3 additional art electives | 3 |
| 8 | Western Art History course | 1 |
| 9 | Eastern Art History course | 1 |
| | **Total** | **12.5** |

**catalogue_total:** "Total of 12.5 major courses." (p. 58)

**derived_total:** 12.5 units (1 + 1 + 1 + 3 + 0.5 + 1 + 3 + 1 + 1).

**total_matches:** **Yes — exactly, for seven of the eight sequence options.** This is the only program in my assigned sections where the catalogue states a fractional total, and the fraction is correct: ARTD 402 is the only half-unit course in the required set (p. 60), and 12 full units plus 0.5 gives 12.5. **No for the drawing option**, where the arithmetic gives 11.5 because ARTD 126 is counted at both line 1 and line 4: 1 (126) + 1 (171) + 1 (172) + 2 (226, 326 — the sequence's other two) + 0.5 (402) + 1 (471) + 3 (electives) + 2 (art history) = **11.5**, one unit short of the stated 12.5. The discrepancy is exactly one course unit and is confined to the drawing sequence. See ambiguity 2.

**cognates:** **Two units, both from Art History** — one Western ARTH course (line 8) and one Eastern ARTH course (line 9), pp. 58, 62–63. These are counted *inside* the 12.5 total, not outside it: 10.5 ARTD units + 2 ARTH units = 12.5. A planner must not add them on top. Note also that ARTD 210, if used, is "Identical to COM 210" (p. 58), which is a shared code rather than a cognate. The Design minor's COM 242 is a true cognate but belongs to Program 3 below.

**core_overlap** (only where the catalogue states it, with the page of each statement):
- ARTD 126 (p. 58) — partially satisfies LA Knowledge; partially satisfies the LA CCR
- ARTD 171 (p. 58) — partially satisfies LA Knowledge; **satisfies W1 Skills**; partially satisfies LA CCR; satisfies the W1 ACE
- ARTD 172 (p. 58) — partially satisfies LA Knowledge; partially satisfies LA CCR
- ARTD 210 (p. 58) — partially satisfies LA Knowledge; partially satisfies the LA CCR
- ARTD 213 (pp. 58–59) — partially satisfies LA Knowledge; **satisfies S Skills**; partially satisfies the LA CCR; satisfies the S ACE
- ARTD 224 (p. 59) — partially satisfies LA Knowledge; satisfies S Skills; partially satisfies the LA CCR; satisfies the S ACE
- ARTD 227, 231, 236, 237, 248 (p. 59) — each: partially satisfies LA Knowledge; **satisfies S Skills**; partially satisfies the LA CCR; satisfies the S ACE
- ARTD 310, 313, 327, 331, 336, 337, 348 (p. 60) — each: partially satisfies LA Knowledge; partially satisfies the LA CCR. **No Skills designation.**
- **ARTD 226 and ARTD 326 carry no stated Core designation** (pp. 59–60)
- **ARTD 410, 413, 427, 431, 436, 437, 448 carry no stated Core designation** (p. 61)
- **ARTD 402 and ARTD 471 carry no stated Core designation** (pp. 60–61)
- ARTH 112, 328, 343, 344, 345 (pp. 62–63) — LA Knowledge / LA CCR (343's text reads "satisfies LA Knowledge" without the word "Partially" that the parallel entries carry — see note 7)
- ARTH 111 (p. 62) — LA partial, **CP Skills**, CP ACE; ARTH 210 (p. 62) — LA partial, **W2 Skills**, CP Skills, W2 ACE, CP ACE; ARTH 212 (p. 62) — LA partial, **S Skills**, CP Skills, S ACE, CP ACE
- ARTH 339 — **unknown** (no description; the Core LA list on p. 29 names it, which is the only Core statement available)

Practical consequence worth surfacing to a student: the LA Knowledge requirement is "2 units in different disciplines" (pp. 28–29). ARTD and ARTH are listed as **different disciplines** in the Core LA list (p. 29 gives separate "Art and Design" and "Art History" headings), so this major can supply both LA units — one from a studio course and one from the required art-history course. The first-level studio courses carry S Skills and the Eastern art-history options carry CP, so W1 (171), S (any of 213/224/227/231/236/237/248) and CP (111, 210 or 212) are all reachable from required coursework. **W2 is reachable only through ARTH 210** among this major's requirements; a student who picks ARTH 111 or 212 for line 9 must find W2 elsewhere.

**free_electives:** 35 − 12.5 = **22.5**. **Upper bound.** The Core's Knowledge block is 11 units plus 0.5 for the First-Year Seminar (pp. 27–28); this major can cover at most 2 of those (both LA units), leaving at least 9.5 Knowledge/FY units to be taken from outside — HS 2, PP 1, RP 1, SM/SL 3, WL 2, FY 0.5, none of which any ARTD or required ARTH course supplies. Realistic free-elective room is therefore about 22.5 − 9.5 = **13**, before the HW Skills requirement, which no course in this major satisfies. For the drawing-sequence student the required total is 11.5 rather than 12.5, so the upper bound rises to 23.5 — which is itself a reason the drawing ambiguity needs resolving.

**blocking_conditions:**
- **Sophomore-standing gate on the entry courses.** ARTD 210, 213, 227, 231, 236, 237 and 248 each state "Prerequisite: Sophomore standing or above or instructor permission" (pp. 58–59). Six of the eight sequences therefore cannot start in the first year — only drawing (126 has no prerequisite, p. 58) and nothing else. Since each sequence is a three-term chain, a student starting a sequence in the sophomore year has no slack.
- **Three-term prerequisite chains, all eight options.** 226←126, 326←226 (pp. 59–60); 310←210, 410←310 (pp. 60–61); 313←213, 413←313 (pp. 60–61); 327←227, 427←327 (pp. 60–61); 331←231, 431←331 (pp. 60–61); 336←236, 436←336 (pp. 60–61); 337←237, 437←337 (pp. 60–61); 348←248, 448←348 (pp. 60–61).
- ARTH 210 — "Prerequisite: Sophomore standing or above" (p. 62).
- ARTH 343, 344, 345 — each "Offered alternate years" (p. 63). Three of the six Western options are alternate-year, so a student who needs a specific one may have a single window.
- ARTH 345 — "Field trips are a required element of this class" (p. 63); ARTH 328 — "Field trips to major museums and galleries" (p. 63). Scheduling and cost implications.
- **Fees.** "Fee charged" appears on ARTD 126, 171, 172, 210, 213, 224, 226, 227, 231, 236, 237, 248, 310, 313, 326, 327, 331, 336, 337, 348, 370, 410, 413, 427, 431, 436, 437, 448 (pp. 58–61) — effectively every studio course, plus "Special Topics may occasionally carry added fees" (p. 59). Not an academic block, but a planner that never mentions it will surprise a student.
- ARTD 357 and ARTD 457 — "Majors only" (pp. 60–61). Available here but not to minors.
- College rules: senior culminating experience in the senior year (p. 8); at least 50 percent of major courses at Hanover (p. 8); minimum 2.0 major GPA including required cognates (p. 8); at most two D-range grades counted toward the major (p. 8). Because the two ARTH courses are required cognates, they enter the major GPA.

### notes_for_reviewer

1. **The drawing sequence double-counts ARTD 126 and the total does not reach 12.5.** Choosing drawing yields 11.5 units by the catalogue's own arithmetic. Every other medium yields exactly 12.5. This is a real internal contradiction on a single page (p. 58), not a reading difficulty, and it is the defect most likely to make a planner give a wrong answer about this major. A planner must either suppress the drawing option or flag it.
2. **The eight sequences are named but never coded.** A planner has to reconstruct 24 course codes from media names (p. 58) against the titles on pp. 58–61. The reconstruction is unambiguous for seven media, and the reconstruction itself is what a reviewer should check first.
3. **ARTD 307 is explicitly excluded from both the major and the minor and sits in the middle of the elective-eligible list** (p. 59). A planner built by pattern-matching the ARTD prefix will count it. ARTD 370, a nearly identical Directed Study course fourteen lines later, carries no such exclusion (p. 60).
4. **ARTH 339 is on the Western Art History list and has no course description.** The Art History course list on pp. 62–64 runs 335 → 343 with nothing between. The course's title ("Ancient Art and Architecture") survives only in the Core LA list (p. 29). A planner that offers it cannot state its prerequisites or term.
5. **Six of the eight sequence entry courses require sophomore standing** (pp. 58–59), which, combined with the three-term chain, means a transfer student arriving as a junior can still finish only by taking the sequence in consecutive terms with no failure tolerance. Drawing is the one sequence with a prerequisite-free entry (ARTD 126, p. 58) — and drawing is the broken option.
6. **ARTD 210 is identical to COM 210** (p. 58) and also appears in the Design minor's required pair (p. 58). A planner must treat ARTD 210 and COM 210 as one course, or a student will appear to satisfy two requirements with two enrolments in the same class.
7. **Transcription irregularity worth verifying against the PDF:** ARTH 343's description reads "satisfies LA Knowledge in the Hanover Core" where the parallel entries for 344, 345 and 328 read "Partially satisfies LA Knowledge" (p. 63). If "Partially" was dropped in transcription, nothing changes; if the catalogue really says ARTH 343 fully satisfies LA, it is the only art-history course that does, and that would change a student's Core plan. Flagging rather than resolving, because I cannot check the PDF.
8. **Two half-unit courses exist in this department and only one is required.** ARTD 402 is 0.50 unit and required (p. 60); ARTD 307 is 0.50 unit and barred (p. 59). A planner that models ARTD courses as one unit each will compute 13 units for the major and disagree with the catalogue's 12.5.
9. **"Art minor" is the catalogue's name, not "Art and Design minor."** The minors list (p. 11) has "art" and "design" as separate entries; this section's clauses are "Art minor" and "Design minor" (p. 58). Any planner keying minors off department names will mis-label or miss them.
10. **Nothing in this major requires HW, PP, RP, SM/SL, WL or QL.** A planner showing only "12.5 of 35 units used" materially understates the constraint; see the free-electives bound above.

---

## Program 2

### name
Art (minor)

### type
minor

### pages
58 (requirement text); 58–61 (ARTD course descriptions)

### verbatim

> "Art minor: 126, 171, 172; two additional art electives for a total of 5 minor courses." — p. 58

> "ARTD 307 Directed Study - Does not count towards Art and Design major or minor. 0.50 unit." — p. 59

### requirements

1. `all of: ARTD 126` — unit_value 1 — status **exact**
2. `all of: ARTD 171` — unit_value 1 — status **exact**
3. `all of: ARTD 172` — unit_value 1 — status **exact**
4. `2 units from ARTD`, excluding ARTD 307 and excluding 126, 171, 172 — unit_value 2 — status **ambiguous** (same "what is an art elective" question as the major; see ambiguity 1)

### alternatives

**Line 4 — two additional art electives.** Candidate set is every ARTD course on pp. 58–61 except the three already required and except ARTD 307. Fully enumerated:
1. ARTD 210 Graphic Design I (p. 58) — sophomore standing or instructor permission; identical to COM 210
2. ARTD 213 Illustration I (p. 58) — sophomore standing or instructor permission
3. ARTD 224 Design Thinking and Problem Solving (p. 59) — no prerequisite stated
4. ARTD 226 Drawing II (p. 59) — prereq ARTD 126, which the minor already requires: the natural second step
5. ARTD 227 Ceramics I (p. 59) — sophomore standing or instructor permission
6. ARTD 231 Sculpture I (p. 59) — sophomore standing or instructor permission
7. ARTD 236 Printmaking I (p. 59) — sophomore standing or instructor permission
8. ARTD 237 Photography I (p. 59) — sophomore standing or instructor permission
9. ARTD 248 Painting I (p. 59) — sophomore standing or instructor permission
10. ARTD 260 Special Topics (p. 59)
11. ARTD 310 Graphic Design II (p. 60) — prereq ARTD 210
12. ARTD 313 Illustration II (p. 60) — prereq ARTD 213
13. ARTD 326 Drawing III (p. 60) — prereq ARTD 226
14. ARTD 327 Ceramics II (p. 60) — prereq ARTD 227
15. ARTD 331 Sculpture II (p. 60) — prereq ARTD 231
16. ARTD 336 Printmaking II (p. 60) — prereq ARTD 236
17. ARTD 337 Photography II (p. 60) — prereq ARTD 237
18. ARTD 348 Painting II (p. 60) — prereq ARTD 248
19. ARTD 360 Special Topics (p. 60)
20. ARTD 370 Directed Study (p. 60) — not excluded, unlike 307
21. ARTD 402 Senior Workshops (p. 60) — **0.50 unit**; nothing bars a minor from counting it, which would make the minor 4.5 units
22. ARTD 410, 413, 427, 431, 436, 437, 448 (p. 61) — each requires the II-level course in its chain
23. ARTD 471 Senior Thesis (p. 61) — no restriction stated
24. **Not available:** ARTD 357 and ARTD 457, both "Majors only" (pp. 60–61)
25. **Excluded by name:** ARTD 307 (p. 59)

Type: **open within ARTD** as to which courses count, **closed** as to the exclusions the catalogue states.

### ambiguities

**Ambiguity 1 — may ARTH courses count as the minor's "art electives"?**
- Reading A: No, ARTD only.
- Reading B: Yes, "art" covers the department's art-history offerings too.
- **I judge Reading A correct**, for the reason given at the major's ambiguity 3 and one more that is specific to the minor: the catalogue lists **"art"** and **"art history"** as two separate minors (p. 11) and states a separate "Minor: ARTH 112; plus four additional art history courses" (p. 61). If ARTH courses counted as art electives, the two minors would overlap at the catalogue's own definition, and the college's rule that "At least 7 courses for a major and 3 courses for a minor must be unique" (p. 12) would be doing work the definitions should have done.
- **A registrar would have to confirm** this, because the stakes are small but constant: a student one course short of the art minor with four ARTH courses in hand will ask.

**Ambiguity 2 — may ARTD 402 (0.50 unit) count as one of the two electives?**
- Reading A: Yes. The catalogue excludes only 307 from the minor (p. 59) and says nothing about 402.
- Reading B: No. ARTD 402 Senior Workshops exists to "support the thesis exhibition experience" (p. 60), which is a major's culminating structure, so it is not meant for minors.
- **I judge Reading A correct as written and Reading B as intended.** The deciding words are negative: the catalogue took the trouble to write "Does not count towards Art and Design major or minor" on 307 (p. 59) and wrote no such sentence on 402 (p. 60), so on the catalogue's own method of exclusion 402 is not excluded. Against that, 402's stated purpose presupposes a thesis the minor does not require.
- **A registrar would have to confirm** whether 402 counts, because if it does the minor can be completed in **4.5 units** while still being "a total of 5 minor courses", exactly the course-versus-unit problem that recurs across my sections.

### expected_planner_output

**Exact set of course units required, counted:**

| # | Requirement | Units |
|---|---|---|
| 1 | ARTD 126 | 1 |
| 2 | ARTD 171 | 1 |
| 3 | ARTD 172 | 1 |
| 4 | 2 additional art electives | 2 |
| | **Total** | **5** |

**catalogue_total:** "for a total of 5 minor courses" (p. 58)

**derived_total:** 5 courses = 5.0 units, assuming each elective is a one-unit course.

**total_matches:** Yes — 3 + 2 = 5, matching exactly. The unit total matches only if neither elective is ARTD 402 (0.5 unit, p. 60); see ambiguity 2.

**cognates:** **None.** All five courses are ARTD. (ARTD 210, if chosen as an elective, is identical to COM 210, p. 58 — a shared code, not a cognate.)

**core_overlap:** ARTD 126 — LA partial, LA CCR partial (p. 58). ARTD 171 — LA partial, **W1 Skills**, W1 ACE (p. 58). ARTD 172 — LA partial (p. 58). The three required courses therefore deliver W1 and contribute to LA. An elective chosen from 213, 224, 227, 231, 236, 237 or 248 adds **S Skills** (pp. 58–59). An elective chosen from 226, 326, 410, 413, 427, 431, 436, 437, 448, 402 or 471 adds **nothing** to the Core (pp. 59–61).

**free_electives:** 35 − 5 = **30**, **upper bound**. The required three cover W1 and part of LA only; 11 Knowledge units plus 0.5 FY (pp. 27–28) remain largely untouched, so genuinely free room is nearer 30 − 9 = **21** for a student with no other overlapping program. Under the college rule "At least ... 3 courses for a minor must be unique" (p. 12), at most 2 of these 5 may be shared with another program.

**blocking_conditions:**
- ARTD 126, 171, 172 — no prerequisites stated (p. 58); the minor's required core is open to first-year students.
- Most electives gate on "Sophomore standing or above or instructor permission" (pp. 58–59) or on a I-level prerequisite (pp. 60–61), so the two electives are realistically sophomore-year or later.
- ARTD 357 and ARTD 457 are unavailable: "Majors only" (pp. 60–61).
- ARTD 307 is barred by name (p. 59).
- "Fee charged" on essentially every studio course (pp. 58–61).
- College rules: 50 percent of minor courses at Hanover; 2.00 minimum GPA in the minor including required cognates; declaration before graduation (pp. 11–12); "A student may not elect a minor in the discipline in which he or she is majoring" (p. 12) — so an Art and Design major cannot take this minor, and a planner must also decide whether the Design minor counts as the same discipline (see Program 3, note 4).

### notes_for_reviewer

1. **ARTD 307 must be excluded** (p. 59). It is the only course in the department barred from the minor by name, and it sits inline in the course list where a prefix-matching planner will pick it up.
2. **ARTD 402 at 0.50 unit is not barred from the minor** (p. 60), so a literal reading lets a 5-course minor be 4.5 units.
3. **ARTD 357 and ARTD 457 are majors-only** (pp. 60–61) and must be filtered out of the minor's elective list.
4. **The art minor and the art and design major share their entire required core** (126, 171, 172 — p. 58). Combined with "A student may not elect a minor in the discipline in which he or she is majoring" (p. 12), this is fine, but a student holding the **Design** minor and the **Art** minor would share ARTD 171 and have only 3 unique courses in each — exactly at the p. 12 floor of 3 unique courses per minor, and only if nothing else overlaps.
5. **No culminating experience is required**, consistent with the catalogue stating that requirement for majors only (p. 8).

---

## Program 3

### name
Design (minor)

### type
minor

### pages
58 (requirement text); 58–61 (ARTD course descriptions); COM 242 is not described in this section

### verbatim

> "Design minor: 171, 210; three of the following courses: 224, 310, 410, COM 242. Total of 5 minor courses." — p. 58

> "ARTD 310 Graphic Design II - ... Prerequisite: ARTD 210." — p. 60

> "ARTD 410 Graphic Design III - ... Prerequisite ARTD 310." — p. 61

### requirements

1. `all of: ARTD 171` — unit_value 1 — status **exact**
2. `all of: ARTD 210` — unit_value 1 — status **exact**
3. `3 of: ARTD 224, ARTD 310, ARTD 410, COM 242` — unit_value 3 — status **exact** as a closed choose-3-of-4, but see ambiguity 1: one of the four combinations is not completable within the minor

### alternatives

**Line 3 — all four courses, fully enumerated:**
1. ARTD 224 Design Thinking and Problem Solving (p. 59) — no prerequisite stated; "Partially satisfies LA Knowledge ... Satisfies S Skills"
2. ARTD 310 Graphic Design II (p. 60) — "Prerequisite: ARTD 210", which line 2 already requires, so always reachable
3. ARTD 410 Graphic Design III (p. 61) — "Prerequisite ARTD 310"
4. COM 242 — named only by code; **not described in this section**. It is a real course: the Hanover Core Speaking list names "COM 242 Visual Communication" (p. 44).

**The four combinations of 3 from 4, each adjudicated:**
- **{224, 310, 410}** — feasible. 210 (required) → 310 → 410, plus 224 standalone. Total 5 courses, all ARTD. Three terms of sequencing minimum.
- **{224, 310, COM 242}** — feasible. 210 → 310; 224 and COM 242 standalone. Total 5 courses, one cognate.
- **{310, 410, COM 242}** — feasible. 210 → 310 → 410, plus COM 242. Total 5 courses, one cognate. Three terms minimum.
- **{224, 410, COM 242}** — **not completable as 5 courses.** ARTD 410 requires ARTD 310 (p. 61), and 310 is not in this combination. The student must take 310 as a sixth course that counts toward nothing in the minor. See ambiguity 1.

Type: **closed**. No petition or "others" language attaches to this list.

### ambiguities

**Ambiguity 1 — is the combination {224, 410, COM 242} a real option?**
- Reading A: Yes, it is one of the four ways to choose three from the stated list, and the student simply has to take ARTD 310 as an extra, uncounted course — making the minor 6 courses in practice while remaining "5 minor courses" on paper.
- Reading B: No, it is a dead option created by the catalogue listing 410 alongside 310 without noting the dependency; a planner should not offer it.
- **I judge Reading A correct as a matter of text and Reading B correct as advice.** The deciding words are ARTD 410's own prerequisite line — "Prerequisite ARTD 310" (p. 61) — set against "three of the following courses: 224, 310, 410, COM 242" (p. 58), which imposes no ordering and no dependency note. Nothing in the text excludes the combination; the prerequisite simply makes it cost six courses instead of five. Note that no equivalent problem arises for 310, because its prerequisite ARTD 210 is required at line 2.
- **A registrar would have to confirm** whether a student in that combination may count ARTD 310 toward the minor as a substitute, or must genuinely take six courses. A planner that lists four equal options without this warning will produce a plan a student cannot finish on the stated unit count.

**Ambiguity 2 — does the minor intend a graphic-design chain or a design-thinking breadth?** Not a textual ambiguity, but worth recording for anyone checking the derivation: three of the four options (210, 310, 410) form a single prerequisite chain, so the minor is in practice a graphic-design minor with two non-chain escapes (224 and COM 242). A student choosing both escapes must still take 310 or 410, because only three of the four may be chosen and 224 + COM 242 is two. **Consequence: ARTD 310 or ARTD 410 is unavoidable.** Every feasible combination above contains 310 (and the one that does not — {224, 410, COM 242} — needs 310 anyway as a prerequisite). So **ARTD 310 is a de facto requirement of this minor**, which the requirement text never says.

**Ambiguity 3 — is COM 242 the right code?**
- Reading A: Yes; COM 242 Visual Communication (p. 44) is a communication course that fits a design minor and the Core lists it under Speaking.
- Reading B: The code could be stale, as with the ARTH 339 and GEO 167/168 cases elsewhere in my sections.
- **I judge Reading A correct.** The deciding evidence is that the Hanover Core Speaking course list prints "COM 242 Visual Communication" (p. 44) — the code and a title that matches a design minor's purpose. Unlike ARTH 339, which appears only in a Core list and nowhere else, COM 242 is attested in a Core list *and* used in a requirement.
- **A registrar would have to confirm** COM 242's prerequisites, unit value and term, none of which appear in my assigned files. Because it is one of only four options for a three-course line, a planner cannot safely show it without those facts.

### expected_planner_output

**Exact set of course units required, counted:**

| # | Requirement | Units |
|---|---|---|
| 1 | ARTD 171 | 1 |
| 2 | ARTD 210 | 1 |
| 3 | 3 of {ARTD 224, ARTD 310, ARTD 410, COM 242} | 3 |
| | **Total** | **5** |

**catalogue_total:** "Total of 5 minor courses." (p. 58)

**derived_total:** 5 courses = 5.0 units, assuming COM 242 is one unit (not stated in my assigned files) and applying the general rule that "Unless otherwise stated, courses listed carry one unit of credit" (p. 54).

**total_matches:** Yes — 2 + 3 = 5, matching exactly — **for three of the four combinations.** For {224, 410, COM 242} the student must additionally pass ARTD 310 (p. 61) to be eligible for 410, giving 6 courses attempted for a 5-course minor. The catalogue's total is not wrong; the option set is incomplete about its own dependency.

**cognates:** **COM 242, if chosen** — one unit from Communication, counted *inside* the 5-course total (p. 58). It is the only non-ARTD course any of this section's three programs can require. It is a required cognate when selected, so it enters the minor GPA under p. 12.

**core_overlap** (as stated):
- ARTD 171 (p. 58) — partially satisfies LA Knowledge; **satisfies W1 Skills**; partially satisfies LA CCR; satisfies the W1 ACE
- ARTD 210 (p. 58) — partially satisfies LA Knowledge; partially satisfies the LA CCR
- ARTD 224 (p. 59) — partially satisfies LA Knowledge; **satisfies S Skills**; partially satisfies the LA CCR; satisfies the S ACE
- ARTD 310 (p. 60) — partially satisfies LA Knowledge; partially satisfies the LA CCR
- ARTD 410 (p. 61) — **no Core designation stated**
- COM 242 — the catalogue places it in the **Speaking (S)** course list (p. 44); no designation is stated in this section

So a Design minor that includes ARTD 224 covers W1 (171) and S (224) and contributes to LA. A minor built as 171 + 210 + 310 + 410 + COM 242 covers W1 and S (via COM 242's Core listing) but nothing else.

**free_electives:** 35 − 5 = **30**, **upper bound**, for the same reasons as the other minors: the Core's 11 Knowledge units plus 0.5 FY (pp. 27–28) are barely touched, and for the {224, 410, COM 242} combination the effective figure is 29 because of the uncounted ARTD 310.

**blocking_conditions:**
- ARTD 210 — "Prerequisite: Sophomore standing or above or instructor permission" (p. 58). The minor's second required course cannot normally be taken in the first year, which pushes the 310/410 chain to the junior and senior years.
- ARTD 310 — "Prerequisite: ARTD 210" (p. 60).
- ARTD 410 — "Prerequisite ARTD 310" (p. 61). With the sophomore gate on 210, a student taking 410 needs three consecutive years: 210 (soph) → 310 (jr) → 410 (sr).
- ARTD 171 — no prerequisite (p. 58).
- ARTD 224 — no prerequisite (p. 59).
- COM 242 — prerequisites unknown; not described in my assigned files.
- "Fee charged" on ARTD 171, 210, 224, 310, 410 (pp. 58–61).
- College rules: 50 percent at Hanover; 2.00 minimum GPA in the minor including required cognates; declaration before graduation (pp. 11–12).

### notes_for_reviewer

1. **ARTD 310 is effectively mandatory but never stated as such.** Every feasible way to satisfy "three of: 224, 310, 410, COM 242" (p. 58) either includes 310 or requires it as a prerequisite for 410 (p. 61). A planner that treats the four options as independent will present a false picture of the minor's flexibility.
2. **One of the four combinations cannot be completed in five courses.** {224, 410, COM 242} needs ARTD 310 as an uncounted sixth course. This is a smaller version of the same class of defect as the Art and Design major's drawing sequence: a choice list written without checking the prerequisite graph.
3. **COM 242 is the only cognate in this section and is undescribed here.** Its title comes from the Core Speaking list (p. 44); its prerequisites, unit value and term are unknown from my assigned material. A planner showing it as one of three choices on a five-course minor is showing 20 percent of the program with no detail behind it.
4. **The relationship between the Art minor and the Design minor needs a ruling.** They are listed as separate minors (p. 11) and share ARTD 171 (p. 58). "A student may not elect a minor in the discipline in which he or she is majoring" (p. 12) raises the question whether an Art and Design major is barred from the Design minor as well as the Art minor — both consist almost entirely of ARTD courses, and the major's own exclusion sentence on ARTD 307 reads "Does not count towards Art and Design major **or minor**" (p. 59), treating the department's minors as a single thing. My reading is that a major in Art and Design is barred from both, because both are minors in that department's discipline, but the catalogue does not say it.
5. **ARTD 210's dual identity.** It is "Identical to COM 210" (p. 58), is required by this minor, and is the first course of the major's graphic-design sequence. A student holding COM 210 has satisfied line 2 and a planner must recognise it.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| ARTD 126 | none printed | 1 unit (default, p.54) | 58 |
| ARTD 171 | none printed | 1 unit (default, p.54) | 58 |
| ARTD 172 | none printed | 1 unit (default, p.54) | 58 |
| ARTD 210 | Prerequisite: Sophomore standing or above or instructor permission. Identical to COM 210. | 1 unit (default, p.54) | 58 |
| ARTD 213 | Prerequisite: Sophomore standing or above or instructor permission. | 1 unit (default, p.54) | 58 |
| ARTD 224 | none printed | 1 unit (default, p.54) | 59 |
| ARTD 226 | Prerequisite: ARTD 126. | 1 unit (default, p.54) | 59 |
| ARTD 227 | Prerequisite: Sophomore standing or above or instructor permission. | 1 unit (default, p.54) | 59 |
| ARTD 231 | Prerequisite: Sophomore standing or above or instructor permission. | 1 unit (default, p.54) | 59 |
| ARTD 236 | Prerequisite: Sophomore standing or above or instructor permission. | 1 unit (default, p.54) | 59 |
| ARTD 237 | Prerequisite: Sophomore standing or above or instructor permission. | 1 unit (default, p.54) | 59 |
| ARTD 248 | Prerequisite: Sophomore standing or above or instructor permission. | 1 unit (default, p.54) | 59 |
| ARTD 260 | none printed | 1 unit (default, p.54) | 59 |
| ARTD 307 | none printed | 0.50 unit (stated) | 59 |
| ARTD 310 | Prerequisite: ARTD 210. | 1 unit (default, p.54) | 60 |
| ARTD 313 | Prerequisite: ARTD 213. | 1 unit (default, p.54) | 60 |
| ARTD 326 | Prerequisite: ARTD 226. | 1 unit (default, p.54) | 60 |
| ARTD 327 | Additional techniques for creating, surfacing, and firing clay will be explored through direct experimentation with materials, Prerequisite: ARTD 227. | 1 unit (default, p.54) | 60 |
| ARTD 331 | Prerequisite: | 1 unit (default, p.54) | 60 |
| ARTD 336 | Prerequisite: ARTD 236. | 1 unit (default, p.54) | 60 |
| ARTD 337 | Prerequisite: ARTD 237. | 1 unit (default, p.54) | 60 |
| ARTD 348 | Prerequisite ARTD 248. | 1 unit (default, p.54) | 60 |
| ARTD 357 | none printed | 1 unit (default, p.54) | 60 |
| ARTD 360 | none printed | 1 unit (default, p.54) | 60 |
| ARTD 370 | none printed | 1 unit (Directed Study 370, p.54) | 60 |
| ARTD 402 | none printed | 0.50 unit (stated) | 60 |
| ARTD 410 | Prerequisite ARTD 310. | 1 unit (default, p.54) | 61 |
| ARTD 413 | Prerequisite ARTD 313. | 1 unit (default, p.54) | 61 |
| ARTD 427 | An advanced course in ceramics, this course further explores traditional and contemporary studio practice, with focus on individual portfolio development Prerequisite ARTD 327. | 1 unit (default, p.54) | 61 |
| ARTD 431 | Prerequisite ARTD 331. | 1 unit (default, p.54) | 61 |
| ARTD 436 | Prerequisite: ARTD 336. | 1 unit (default, p.54) | 61 |
| ARTD 437 | Prerequisite ARTD 337. | 1 unit (default, p.54) | 61 |
| ARTD 448 | Prerequisite: ARTD 348. | 1 unit (default, p.54) | 61 |
| ARTD 457 | none printed | 1 unit (default, p.54) | 61 |
| ARTD 471 | none printed | 1 unit (default, p.54) | 61 |
| ARTH 111 | none printed | 1 unit (default, p.54) | 62 |
| ARTH 112 | none printed | 1 unit (default, p.54) | 62 |
| ARTH 210 | Prerequisite: Sophomore standing or above. | 1 unit (default, p.54) | 62 |
| ARTH 212 | none printed | 1 unit (default, p.54) | 62 |
| ARTH 225 | Identical to CLA225. | 1 unit (default, p.54) | 63 |
| ARTH 328 | none printed | 1 unit (default, p.54) | 63 |
| ARTH 335 | none printed | 1 unit (default, p.54) | 63 |
| ARTH 339 | no course entry in the 2026-27 catalogue | | |
| ARTH 343 | Offered alternate years. satisfies LA Knowledge in the Hanover Core. | 1 unit (default, p.54) | 63 |
| ARTH 344 | Offered alternate years. | 1 unit (default, p.54) | 63 |
| ARTH 345 | Offered alternate years. | 1 unit (default, p.54) | 63 |
| COM 210 | Prerequisite: Sophomore standing or above or instructor permission. Identical to ARTD 210. | 1 unit (default, p.54) | 81 |
| COM 242 | none printed | 1 unit (default, p.54) | 81 |
| GEO 167 | Not open to students with prior credit in a 16X course. | 1 unit (default, p.54) | 116 |
