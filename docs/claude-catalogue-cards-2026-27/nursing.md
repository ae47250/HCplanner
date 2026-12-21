# Derived requirements — Nursing (catalogue pages 145–147)

Programs found in this section: **1** (Nursing major, Bachelor of Science).

Scope note: the section file also reproduces the Applied Music and Ensemble Music listings (p. 145) and the opening of Philosophy (p. 147). Those belong to `music.md` and to the Philosophy section respectively. The "1+2+1 Ivy Tech Community College ASN Courses" list (p. 146) is **not** a declarable Hanover program — it is the transfer component of the Nursing major and is adjudicated here as a requirement of that major.

**The central finding of this section, stated up front:** the Nursing major's printed total of 15 units reconciles exactly with its requirement lines. But the **programme as a whole does not reconcile with the college's graduation rules**: 15 Hanover units plus 8.75 transferred ASN units is 23.75, against a 35-unit degree (p. 7), and the 1+2+1 structure leaves only two years of Hanover enrolment in which to earn both the remaining units and the entire Hanover Core. That arithmetic is set out and labelled as my derivation under `total_matches` below.

Shared-frame constants: "a minimum of 35 course units, at least 17 of which must be taken at Hanover College" (p. 7); 50 percent of major courses at Hanover (p. 10); "Bachelor of Science majors require more focus on the discipline and the natural sciences in general" and "students pursuing a BS major will not be allowed to complete two majors" (p. 10); transfer conversion "3, 4, or 5 semester hours course = 1 Hanover unit; 2 semester hours = .5 Hanover unit; 1 semester hour = .25 Hanover unit" (p. 14); "Unless otherwise stated, courses listed carry one unit of credit" (p. 54).

---

## Program 1

### name
Nursing

### type
major-BS

The catalogue states the degree expressly: "Fourth-year post-licensure coursework at Hanover College leads to the Bachelor of Science with a major in Nursing." (p. 146). I have **not** typed this as major-BSN: the catalogue never writes "BSN" as a degree. It writes "Bachelor of Science with a major in Nursing" (p. 146) and "the Hanover College Baccalaureate Nursing Program" (p. 145), and uses the letters BSN only inside course prerequisites — "Admission to the post-licensure BSN program" (NUR 312, 313, 314, 315, 462, p. 147). See note 1.

### pages
145–146 (mission, vision, 1+2+1 structure, requirement text); 146–147 (NUR course descriptions)

### verbatim

1. "The 1+2+1 program is offered in partnership with Ivy Tech Community College." — p. 146
2. "Students seeking entry into the 1+2+1 pathway must complete at least two semesters of residency coursework at Hanover and meet Ivy Tech admissions requirements for the Associates of Science in Nursing program." — p. 146
3. "The successful completion of this major is contingent upon the successful completion of Ivy Tech Community College's Associate of Science in Nursing degree." — p. 146
4. "Fourth-year post-licensure coursework at Hanover College leads to the Bachelor of Science with a major in Nursing." — p. 146
5. "Students must take at least 17 units at Hanover College to receive a Hanover bachelor's degree." — p. 146
6. "Major: NUR 111, 310, 311, 312, 313, 314, 315, 316, and 462" — p. 146
7. "Cognate courses: KIP 162; KIP 186; Ivy Tech APHY 201 or KIP 230; CHE 161, BIOL 201, or BIOL 211; COM 211 or 327; PSY 111." — p. 146
8. "Total of 15 units in addition to the 8.75 ASN units." — p. 146
9. "Prerequisite: Permission of instructor." (NUR 310) — p. 147
10. "Prerequisite: Admission to the post-licensure BSN program." (NUR 312) — p. 147
11. "Clinical component. Prerequisite: Permission of instructor." (NUR 311) — p. 147
12. "Clinical component. Prerequisite: Permission of instructor." (NUR 316) — p. 147
13. "Satisfies the W1 Skills in the Hanover Core. Satisfies the W1 ACE." (NUR 111) — p. 146
14. "Satisfies the W2 Skills in the Hanover Core. Satisfies the W2 ACE." (NUR 312) — p. 147

### requirements

1. `all of: NUR 111`. unit_value: 1.0. status: exact.
2. `all of: NUR 310, NUR 311, NUR 312, NUR 313, NUR 314, NUR 315, NUR 316`. unit_value: 7.0. status: exact as a list; **external** as to access — every one is gated on "Permission of instructor" or "Admission to the post-licensure BSN program" (p. 147).
3. `all of: NUR 462` (culminating experience). unit_value: 1.0. status: exact; **external** ("Prerequisite: Admission to the post-licensure BSN program", p. 147). The course title is "Culm Exper for Nursing Professional" (p. 147), i.e. the culminating experience p. 10 requires of all majors. See Ambiguity A3.
4. `all of: KIP 162` (cognate). unit_value: 1.0. status: exact.
5. `all of: KIP 186` (cognate). unit_value: 1.0. status: **exact** — KIP 186 Anatomy & Physiology II is described on p. 134: "Prerequisite: KIP 162. Not open to students with prior credit in KIP 215 or KIP 230." [D24]
6. `1 of: APHY 201 (Ivy Tech), KIP 230` (cognate). unit_value: 1.0. status: **ambiguous** (see Ambiguity A2 — APHY 201 is an Ivy Tech course, so this unit may be earned off-campus and is subject to the transfer conversion on p. 14).
7. `1 of: CHE 161, BIOL 201, BIOL 211` (cognate). unit_value: 1.0. status: **ambiguous** (see Ambiguity A1 — the prefix "BIOL" is used nowhere else in the catalogue, which writes BIO).
8. `1 of: COM 211, COM 327` (cognate). unit_value: 1.0. status: exact.
9. `all of: PSY 111` (cognate). unit_value: 1.0. status: exact.
10. `all of: <Ivy Tech Associate of Science in Nursing degree — the 18 listed NSGA courses>`. unit_value: **8.75 in total** (stated); per-course values **not stated**. status: **external** (admission to and completion of another institution's degree) and **unnamed** as to unit allocation.

### alternatives

**Requirements 1–3 (the nine NUR courses).** **No alternatives.** The major line is a flat conjunction: "NUR 111, 310, 311, 312, 313, 314, 315, 316, and 462" (p. 146). There is no "or" anywhere in it, no elective slot, no "others", no choice of culminating experience. This is the most closed major in my six sections — a student declaring Nursing has **zero** discretion over the nine NUR units.

Courses in the NUR list that the major does **not** require: NUR 260 Special Topics (p. 146). On the face of the closed major line it counts toward nothing in the major.

**Requirement 4 — KIP 162.** No alternatives. KIP 162 "Prerequisite: Permission from Director of Nursing Program. Not open to students with prior credit in KIP 215 or KIP 230." (p. 134) [G26]

**Requirement 5 — KIP 186.** No alternatives.

**Requirement 6 — anatomy/physiology.** Fully expanded, both alternatives:
- **Ivy Tech APHY 201** — expressly identified as an Ivy Tech course (p. 146)
- **KIP 230** Physiology — a Hanover course (p. 135); "Prerequisite: BIO 165, 185 or KIP 161." KIP 162 and 186 do not satisfy it, so choosing KIP 230 adds one more course (BIO 165, BIO 185 or KIP 161) outside the major's 15. [G27] It may not come before KIP 162 or KIP 186, which are closed to students with prior credit in KIP 230; the catalogue does not address taking them in the same term. [G26] [V-G27]

**Requirement 7 — science cognate.** Fully expanded, all three alternatives:
- **CHE 161** Principles of Chemistry I — listed under "SL courses" (p. 39)
- **BIOL 201** — appears nowhere else in the catalogue under this prefix
- **BIOL 211** — appears nowhere else in the catalogue under this prefix

**Requirement 8 — communication cognate.** Fully expanded, both alternatives:
- **COM 211** Public Communication — listed under "Speaking (S)" (p. 44)
- **COM 327** Interpersonal Communication — listed under "Historical and Social Perspectives (HS)" (p. 34)

**Requirement 9 — PSY 111.** No alternatives. (PSY 111 Basic Principles of Psychology is listed under HS, p. 36.)

**Complete enumeration of cognate selections.** Requirements 4, 5 and 9 are fixed; requirements 6, 7 and 8 are choices of 2, 3 and 2 respectively, giving **12** admissible cognate sets. All twelve, fully expanded:

1. KIP 162 + KIP 186 + APHY 201 + CHE 161 + COM 211 + PSY 111
2. KIP 162 + KIP 186 + APHY 201 + CHE 161 + COM 327 + PSY 111
3. KIP 162 + KIP 186 + APHY 201 + BIOL 201 + COM 211 + PSY 111
4. KIP 162 + KIP 186 + APHY 201 + BIOL 201 + COM 327 + PSY 111
5. KIP 162 + KIP 186 + APHY 201 + BIOL 211 + COM 211 + PSY 111
6. KIP 162 + KIP 186 + APHY 201 + BIOL 211 + COM 327 + PSY 111
7. KIP 162 + KIP 186 + KIP 230 + CHE 161 + COM 211 + PSY 111
8. KIP 162 + KIP 186 + KIP 230 + CHE 161 + COM 327 + PSY 111
9. KIP 162 + KIP 186 + KIP 230 + BIOL 201 + COM 211 + PSY 111
10. KIP 162 + KIP 186 + KIP 230 + BIOL 201 + COM 327 + PSY 111
11. KIP 162 + KIP 186 + KIP 230 + BIOL 211 + COM 211 + PSY 111
12. KIP 162 + KIP 186 + KIP 230 + BIOL 211 + COM 327 + PSY 111

- type `open`: **none.** The Nursing entry contains no petition clause, no "including but not limited to", and no "or others by approval". Every alternative is a named course. The only unbounded element is requirement 10, whose content is fixed by another institution's degree rather than left to student choice.

**Requirement 10 — the ASN component.** Fully expanded, the eighteen courses the catalogue lists under "1+2+1 Ivy Tech Community College ASN Courses" (p. 146):

1. NSGA 140 Introduction to Nursing Concepts and Clinical Judgment
2. NSGA 142 Health and Wellness Across the Lifespan
3. NSGA 143 Health and Wellness Across the Lifespan Lab
4. NSGA 144 Foundations of Nursing Practice
5. NSGA 145 Foundations of Nursing Practice Lab and Clinical
6. NSGA 149 Introduction to Pharmacological Concepts
7. NSGA 150 Metabolic Health Concepts
8. NSGA 151 Metabolic Health Concepts Clinical
9. NSGA 152 Regulatory Health Concepts
10. NSGA 153 Regulatory Health Concepts Clinical
11. NSGA 154 Psychosocial and Community Health Concepts
12. NSGA 155 Psychosocial and Community Health Concepts Clinical
13. NSGA 214 Family and Community Health Concepts
14. NSGA 215 Family and Community Health Concepts Clinical
15. NSGA 216 Advanced Health Concepts
16. NSGA 217 Advanced Health Concepts Clinical
17. NSGA 220 Transition to RN Practice plus Lab
18. NSGA 221 Transition to RN Practice Clinical

No alternatives are stated: the list is presented as the ASN curriculum, and requirement 10 is satisfied by completing the degree, not by selecting among courses. **No per-course unit value is given for any of the eighteen**; only the aggregate 8.75 (p. 146).

### ambiguities

**A1. Is "BIOL" a real prefix, and are BIOL 201/211 Hanover courses or Ivy Tech courses?**

- Reading 1: **they are Hanover Biology courses and "BIOL" is a typographic variant of "BIO".** The catalogue uses BIO everywhere else — "BIO 161 Ecology and Evolution", "BIO 165 Concepts of Biology", "BIO 185 Cell and Molecular Biology", "BIO 223 General Microbiology" (p. 39), "BIO 462 Research Methods in Biology" (p. 51). On this reading the requirement means BIO 201 and BIO 211.
- Reading 2: **they are Ivy Tech courses**, like APHY 201 in the preceding cognate slot. Ivy Tech's own prefix for biology is BIOL, and APHY 201 is an Ivy Tech anatomy-and-physiology code — so this cognate line mixes two institutions' catalogues, and the drafter may have carried BIOL across from the Ivy Tech side without the "Ivy Tech" label.
- Reading 3: **they are Hanover courses under a prefix the catalogue uses only here** — i.e. BIOL is correct and BIO is the error.
- Judgement: **I cannot resolve this, and it is the ambiguity most likely to make a planner give a wrong answer.** Reading 2 has the stronger textual support in context: the immediately preceding cognate reads "Ivy Tech APHY 201 or KIP 230" (p. 146), pairing an Ivy Tech code with a Hanover one, and the very next cognate pairs CHE 161 (indisputably Hanover, "CHE 161 Principles of Chemistry I", p. 39) with two BIOL codes — the same Hanover-or-elsewhere pattern. Reading 1 has the stronger evidence from course numbering: Hanover biology courses do run at 161/165/185/223, so 201 and 211 are plausible Hanover numbers. The words that would decide it — the "Ivy Tech" label, present on APHY 201 and absent on BIOL 201/211 — cut toward Reading 1, since the drafter demonstrably labels Ivy Tech courses when they mean them. **Rechecked Dec 21, 2026: not resolved; only APHY 201 carries the "Ivy Tech" label, so the provider of BIOL 201/211 is unspecified (department question Q136).** [V-D23] Earlier judgement: **On balance I judge Reading 2 correct**: the Hanover Biology section has no BIO 201 or BIO 211, so these are best read as Ivy Tech courses, like APHY 201 beside them. [D23]
- **Department question (checked Dec 21, 2026):** Are 'BIOL 201' and 'BIOL 211' in the Nursing cognates Ivy Tech courses? The Hanover Biology listing has no BIO 201 or BIO 211. If they are Ivy Tech courses, do they count inside the 15 units? Evidence: 'CHE 161, BIOL 201, or BIOL 211' (p.146). The Biology course list (pp.39-51) has no BIO 201 or 211, and BIOL appears nowhere else in the catalogue. [Q136]

**A2. Is "Ivy Tech APHY 201" one of the 15 Hanover units or part of the 8.75 ASN units?**

- Reading 1: **part of the 15.** The sentence "Total of 15 units in addition to the 8.75 ASN units" (p. 146) follows the major line and the cognate line, and 9 NUR + 6 cognates = exactly 15. If APHY 201 sat in the 8.75 the cognate line would contribute only 5 and the total would be 14.
- Reading 2: **part of the 8.75.** APHY 201 is an Ivy Tech course and the 8.75 is the Ivy Tech component, so the natural home for an Ivy Tech course is the Ivy Tech total.
- Judgement: **Reading 1 is correct.** The deciding evidence is the arithmetic: 9 + 6 = 15 exactly, and the cognate line has six slots. Reading 2 breaks the printed total. What follows is awkward but unavoidable — a unit inside the "15" may be earned at Ivy Tech, so the 15 is **not** 15 Hanover units. That matters directly for the rule the catalogue states two sentences earlier: "Students must take at least 17 units at Hanover College" (p. 146).
- **Settled by the catalogue (checked Dec 21, 2026):** APHY 201 fills one of the six cognate slots, and 9 NUR + 6 cognates = the 15. The 8.75 is the listed NSGA (Ivy Tech nursing) block. The 17-Hanover-unit rule is stated separately and a planner can count it directly. Evidence: 'Ivy Tech APHY 201 or KIP 230' (p.146); 'Total of 15 units in addition to the 8.75 ASN units.' (p.146); 'Students must take at least 17 units at Hanover College' (p.146) [Q137]

**A3. Is NUR 462 the culminating experience, and does the catalogue say so?**

- Reading 1: yes. Its title is "Culm Exper for Nursing Professional" (p. 147) — an abbreviation of "Culminating Experience" — and its description requires that "Students will synthesize education and skills learned within the program and exhibit competencies as they align with program outcomes" (p. 147), which is exactly p. 10's definition ("a senior culminating experience, which requires the integration or application of knowledge gained in courses related to the major").
- Reading 2: the catalogue does not label it as such. Unlike every other program in my six sections — Latin "LAT 471 (culminating experience)" (p. 137), Mathematics "461 or 471 (culminating experience)" (p. 138), Medieval-Renaissance "471 (culminating experience)" (p. 141), Music "471 (culminating experience)" (p. 142) — the Nursing major line carries **no parenthetical marking at all**: "NUR 111, 310, 311, 312, 313, 314, 315, 316, and 462" (p. 146).
- Judgement: **Reading 1 is correct on substance.** The deciding words are the course title "Culm Exper" and the description's "synthesize education and skills learned within the program". But Reading 2 identifies a real gap: a planner that locates the culminating experience by searching for the string "(culminating experience)" in the major line — which works for the other four programs in these sections — will find none for Nursing and will report the major as having no senior culminating experience, in apparent breach of graduation requirement 5 on p. 8.
- **Settled by the catalogue (checked Dec 21, 2026):** NUR 462 is the culminating experience. Its title says so. Evidence: 'NUR 462 Culm Exper for Nursing Professional - Students will synthesize education and skills learned within the program' (p.147) [Q138]

**A4. How are the 8.75 ASN units distributed across the eighteen NSGA courses?**

- Reading 1: unknowable from the catalogue. Only the aggregate is given.
- Reading 2: derivable from the transfer conversion on p. 14 if the Ivy Tech semester-hour values were known — they are not stated anywhere in the catalogue.
- Judgement: **Reading 1.** Eighteen courses totalling 8.75 units averages 0.486 unit per course, so most NSGA courses must convert at 0.5 unit (2 semester hours) or 0.25 unit (1 semester hour) under p. 14's table, with some at 1.0. But the catalogue states no per-course value, so **no particular distribution is supported**. A planner cannot show a student partial progress through the ASN component, only "complete" or "not complete" — which is in fact how the catalogue frames it: "The successful completion of this major is contingent upon the successful completion of Ivy Tech Community College's Associate of Science in Nursing degree" (p. 146).
- **Department question (checked Dec 21, 2026):** Does the Ivy Tech ASN transfer as one 8.75-unit block, or is a Hanover unit value assigned to each NSGA course? Evidence: 'Total of 15 units in addition to the 8.75 ASN units.' (p.146). The NSGA course list (p.146) shows no unit value for any course. [Q139]

### expected_planner_output

**Exact set of course units required, counted**

| # | Requirement | Units | Where earned |
|---|---|---|---|
| 1 | NUR 111 Exploring Nursing | 1.00 | Hanover, year 1 |
| 2 | NUR 310 Found. for Prof Nursing Practice | 1.00 | Hanover, year 4 |
| 3 | NUR 311 Nursing Leadership and Management | 1.00 | Hanover, year 4 |
| 4 | NUR 312 Translational Evidence-Based Prac | 1.00 | Hanover, year 4 |
| 5 | NUR 313 Nursing Informatics | 1.00 | Hanover, year 4 |
| 6 | NUR 314 Healthcare Policy | 1.00 | Hanover, year 4 |
| 7 | NUR 315 Interprof Com in Healthcare Setting | 1.00 | Hanover, year 4 |
| 8 | NUR 316 Community Health Nursing | 1.00 | Hanover, year 4 |
| 9 | NUR 462 Culm Exper for Nursing Professional | 1.00 | Hanover, year 4 |
| 10 | KIP 162 (cognate) | 1.00 | Hanover |
| 11 | KIP 186 (cognate) | 1.00 | Hanover |
| 12 | APHY 201 (Ivy Tech) **or** KIP 230 (cognate) | 1.00 | Ivy Tech **or** Hanover |
| 13 | CHE 161 **or** BIOL 201 **or** BIOL 211 (cognate) | 1.00 | CHE 161 Hanover; BIOL 201/211 provider not stated (no BIO 201/211 exists — Ambiguity A1) [D23] [V-D23] |
| 14 | COM 211 **or** COM 327 (cognate) | 1.00 | Hanover |
| 15 | PSY 111 (cognate) | 1.00 | Hanover |
| | **Subtotal** | **15.00** | |
| 16 | Ivy Tech ASN degree (18 NSGA courses) | 8.75 | Ivy Tech, years 2–3 |
| | **Total** | **23.75** | |

**catalogue_total**: "Total of 15 units in addition to the 8.75 ASN units." (p. 146)

**derived_total**: 9 NUR units + 6 cognate units = **15.00**; plus the ASN component = **23.75**.

**total_matches**: **Yes for the 15 — exactly.** 9 named NUR courses at 1.00 each (p. 54 default; none states otherwise) + 6 cognate slots at 1.00 each = 15.00. Alongside Mathematics, this is one of only two programs in my six sections whose printed total reconciles with no residual.

**But the programme does not reconcile with the degree.** The following arithmetic is **my derivation from catalogue-stated numbers**, not a catalogue statement:

- The degree requires "a minimum of 35 course units, at least 17 of which must be taken at Hanover College" (p. 7), restated in the Nursing entry as "Students must take at least 17 units at Hanover College to receive a Hanover bachelor's degree" (p. 146).
- The major accounts for 23.75 units (15.00 + 8.75). 35.00 − 23.75 = **11.25 units must come from elsewhere**.
- The 1+2+1 structure places the student at Hanover in years 1 and 4 only (p. 146: "Fourth-year post-licensure coursework at Hanover College"). Normal load is "four course units" in each of Fall and Winter and "one course unit during the Spring Term" (p. 14) — 9.00 units per Hanover year, so **18.00 units across two Hanover years at normal load**.
- 18.00 (Hanover) + 8.75 (ASN) = **26.75 units — 8.25 short of 35**.
- At the maximum overload the catalogue permits — "up to 5.25 course units during the Fall or Winter Terms and with up to 1.25 units during the Spring Term … with the approval of the student's advisor" (p. 14) — a Hanover year yields 11.75 units, so two years yield 23.50. 23.50 + 8.75 = **32.25 — still 2.75 short of 35**, and that path incurs the tuition surcharge on p. 14.
- Of the 18.00 normal-load Hanover units, **15.00 are consumed by the major** (less any earned at Ivy Tech under Ambiguity A2), leaving **3.00 units** for the whole Hanover Core: LA 2, HS 2, PP 1, RP 1, SM/SL 3, WL 2, W1, W2, S, CP, HW (pp. 28–53) plus "First-Year Seminar (FY) — .5 unit" (p. 27). Even counting every Core overlap the catalogue grants this major (see below), the Core cannot fit in 3.00 units.
- **Named discrepancy**: the 1+2+1 Nursing pathway as described cannot reach 35 units in four years at normal load. It requires summer coursework — Hanover "offers classes during three possible Summer terms" (p. 13) — and/or term overloads, and/or transfer credit beyond the 8.75, none of which the Nursing entry mentions. A planner must not present this major as a four-year 35-unit plan without showing where the missing 8.25 units come from.

**cognates** (required courses outside the NUR prefix) — the catalogue names these expressly and, unlike Latin and Medieval-Renaissance Studies, uses the word:
- **KIP 162 Anatomy & Physiology I** — Kinesiology and Integrative Physiology; listed under "SL courses" (p. 40)
- **KIP 186** — Kinesiology and Integrative Physiology; KIP 186 Anatomy & Physiology II (p. 134), in no Core list [D24]
- **APHY 201 (Ivy Tech) or KIP 230** — anatomy and physiology; KIP 230 Physiology (p. 135, prerequisite BIO 165, 185 or KIP 161) [G27]; APHY 201 is an Ivy Tech code
- **CHE 161 or BIOL 201 or BIOL 211** — Chemistry or Biology; CHE 161 is Hanover ("CHE 161 Principles of Chemistry I", p. 39); BIOL 201/211 are best read as Ivy Tech courses, since Hanover has no BIO 201 or 211 [D23]
- **COM 211 or COM 327** — Communication; COM 211 Public Communication (p. 44), COM 327 Interpersonal Communication (p. 34)
- **PSY 111 Basic Principles of Psychology** — Psychology (p. 36)

Plus the eighteen **NSGA** courses at Ivy Tech (p. 146), which are cognate in the strongest sense: another institution's prefix entirely.

Note the counting convention: unlike Mathematics, which puts its cognate **outside** the major total ("Total of 11.25 major courses, plus 1 cognate = 12.25", p. 138), Nursing puts all six cognates **inside** the 15. A planner applying the Mathematics pattern will report 21 units.

Six of fifteen Hanover units (40 percent) carry a non-NUR prefix, and under p. 10 all of them enter the major GPA: "including all courses in the department of the major, and any required cognate courses".

**core_overlap** (only where the catalogue states it)
- **NUR 111**: "Satisfies the W1 Skills in the Hanover Core. Satisfies the W1 ACE." (p. 146) — corroborated by the Writing 1 (W1) list, which includes "NUR 111 Exploring Nursing" (p. 43). **W1 guaranteed.**
- **NUR 312**: "Satisfies the W2 Skills in the Hanover Core. Satisfies the W2 ACE." (p. 147) — corroborated by the Writing 2 (W2) list, which includes "NUR 312 Translational Evidence-Based Practice" (p. 47). **W2 guaranteed.**
- **CHE 161** (if chosen for requirement 13): listed under "SL courses" (p. 39) — a natural-science laboratory course. The Nursing entry itself states no designation.
- **KIP 162** (required): listed under "SL courses" (p. 40). The Nursing entry itself states no designation.
- **COM 211** (if chosen for requirement 14): listed under "Speaking (S)" (p. 44) — would satisfy the S Skills slot.
- **COM 327** (if chosen for requirement 14): listed under "Historical and Social Perspectives (HS)" (p. 34) — would partially satisfy HS.
- **PSY 111** (required): listed under "Historical and Social Perspectives (HS)" (p. 36) — partially satisfies HS.
- **NUR 310, 311, 313, 314, 315, 316, 462, 260: no Core designation stated** (pp. 146–147).
- **KIP 186, KIP 230, BIOL 201, BIOL 211: appear in no Core list** and carry no stated designation.

Consequence a planner must show, and it is the one place where the cognate choices have real downstream effect:
- W1 and W2 are both guaranteed by required NUR courses — the only program in my six sections that guarantees both writing slots from inside the major.
- The SM/SL slot requires "3 units in different disciplines; at least 1 course must include a natural-science laboratory or field-study experience (SL)" (p. 38). KIP 162 is SL, so the SL condition is **guaranteed**; CHE 161 would add a **second** discipline (Chemistry), so requirement 13 is effectively a choice between clearing two of three SM/SL units (CHE 161) or one (BIOL 201/211, whose designation is unknown).
- Requirement 14 is a genuine trade-off a planner must surface: **COM 211 clears the Speaking (S) Skills slot; COM 327 instead contributes one of the two HS Knowledge units.** PSY 111 already supplies one HS unit, and HS requires "2 units in different disciplines" (p. 33) — so COM 327 would complete HS, while COM 211 would complete S and leave one HS unit outstanding. Neither choice clears both.
- The major supplies **nothing** toward LA (2 units), PP (1), RP (1), WL (2), CP or HW, nor toward the 0.5-unit First-Year Seminar.

**free_electives**: 35.00 − 23.75 = **11.25**, stated as an **upper bound**, and in practice there are **no free electives at all**. The 11.25 remaining units must absorb the Hanover Core slots the major does not cover — LA 2, PP 1, RP 1, WL 2, CP 1, HW 1, FY 0.5, plus one or two of SM/SL and one of HS or S depending on the cognate choices — which is on the order of 9.5 to 11.5 units. Set against that, the derivation above shows the four-year 1+2+1 structure supplies only 26.75 units at normal load. **A planner must report this major as having zero elective capacity and a structural unit shortfall, not 11.25 free electives.**

**blocking_conditions**
- **Entry gate, two semesters plus external admission**: "Students seeking entry into the 1+2+1 pathway must complete at least two semesters of residency coursework at Hanover and meet Ivy Tech admissions requirements for the Associates of Science in Nursing program." (p. 146) — a year-standing rule plus an admission decision by another institution, which Hanover does not control.
- **Degree contingency on another institution**: "The successful completion of this major is contingent upon the successful completion of Ivy Tech Community College's Associate of Science in Nursing degree." (p. 146) — the Hanover major cannot be completed if the ASN is not.
- **Licensure gate implied by "post-licensure"**: NUR 312, 313, 314, 315 and 462 each require "Admission to the post-licensure BSN program" (p. 147), and p. 146 describes "Fourth-year post-licensure coursework". So RN licensure — an external examination outcome the catalogue nowhere describes — stands between the ASN and five of the nine NUR courses.
- **Residency floor**: "Students must take at least 17 units at Hanover College to receive a Hanover bachelor's degree." (p. 146), echoing p. 7. The major itself supplies at most 15 Hanover units and possibly fewer (Ambiguity A2).
- **Instructor permission**: NUR 310, 311 and 316 each require "Permission of instructor" (p. 147).
- **Program admission**: NUR 312, 313, 314, 315 and 462 each require "Admission to the post-licensure BSN program" (p. 147).
- **Clinical components**: NUR 311 and NUR 316 each carry a "Clinical component" (p. 147), and NUR 316's requires community fieldwork — "identify a determinant of health within the community; analyze the determinant at the local, state, and national levels" (p. 147). Scheduling and placement constraints are not stated.
- **KIP 162 needs permission from the Director of Nursing Program** (p. 134). KIP 162 and KIP 186 are each "Not open to students with prior credit in KIP 215 or KIP 230" (p. 134), so a student choosing KIP 230 must take it after both. Order: KIP 162 → KIP 186 → KIP 230. [G26]
- **KIP 230 "Prerequisite: BIO 165, 185 or KIP 161."** (p. 135) — taken separately; KIP 162/186 do not count. BIO 185 itself needs BIO 161, which is first-year only (p. 66). [G27] CHE 161, COM 211, COM 327 and PSY 111 print no prerequisite (pp. 73, 81, 82, 157); BIOL 201/211 are Ivy Tech courses with no Hanover entry.
- **BS-specific bar on double majors**: "Due to the elevated number of major requirements, students pursuing a BS major will not be allowed to complete two majors." (p. 10) — a Nursing student may hold at most this one major.
- **Senior culminating experience in the senior year** (p. 10) — NUR 462, taken in year 4.
- **Transfer conditions on the ASN**: the transferring institution must be accredited (p. 13), "The course work must have received a grade of C or better" (p. 14), and conversion follows the p. 14 table. Also "Students currently enrolled at Hanover College who wish to receive transfer credit … should secure approval from their faculty advisor and the Registrar before taking the course. Without prior approval, no assurance of transfer credit can be made." (p. 13).
- **GPA rules**: 2.0 minimum in the major including cognates (p. 10); no more than two D-range courses counted (p. 10). Note that transferred grades do not enter Hanover GPAs ("Grades earned in courses transferred for credit will not be included in the calculation of any grade point averages at Hanover", p. 13), so the major GPA rests entirely on the 15 Hanover units.
- **50 percent of major courses at Hanover** (p. 10) — with 8.75 of 23.75 units transferred, the major sits at roughly 63 percent Hanover, which clears the rule but leaves little margin if cognates are also taken at Ivy Tech.
- **Declaration deadline**: "The first major must be declared no later than the Friday before Winter Term Break of the sophomore year" (p. 10) — but under the 1+2+1 structure the sophomore year is spent at Ivy Tech. **The catalogue does not reconcile these two rules.**

### notes_for_reviewer

1. **The degree is "Bachelor of Science", not "BSN", but the course prerequisites say "BSN".** p. 146 says "the Bachelor of Science with a major in Nursing"; NUR 312, 313, 314, 315 and 462 each require "Admission to the post-licensure BSN program" (p. 147); p. 145 calls it "the Hanover College Baccalaureate Nursing Program". A planner must award the BS and must not display "BSN" as the credential, while still modelling "the post-licensure BSN program" as a distinct admission gate. These are two different objects with confusingly similar names.
2. **"BIOL" is not a Hanover prefix anywhere else in the catalogue, and Hanover has no BIO 201 or BIO 211.** BIOL 201/211 are best read as Ivy Tech courses; a planner must not map BIOL→BIO. [D23] See Ambiguity A1. This is the single most likely cause of a wrong answer in this section.
3. **The major line contains no "(culminating experience)" marker.** Every other program in my six sections marks it. A planner locating the capstone by that string will report Nursing as lacking one, contradicting graduation requirement 5 (p. 8). The capstone is NUR 462, identifiable only from its title "Culm Exper for Nursing Professional" (p. 147).
4. **The 1+2+1 pathway cannot reach 35 units in four years at normal load** — see the derivation under `total_matches`. 18.00 Hanover units + 8.75 ASN = 26.75 against 35. A planner that reports "11.25 free electives" from 35 − 23.75 will be telling a nursing student they have room they do not have; in truth they have a shortfall. This is a derivation from catalogue-stated figures (p. 7, p. 14, p. 146), not a catalogue statement, and it is the finding I would most want a registrar to check.
5. **A unit inside the "15" may be earned at Ivy Tech.** "Ivy Tech APHY 201 or KIP 230" (p. 146) sits in the cognate line that the 15 counts. So "15 units" is not "15 Hanover units", which collides with "Students must take at least 17 units at Hanover College" two sentences earlier on the same page. See Ambiguity A2.
6. **The sophomore-year declaration deadline is unreachable under the 1+2+1 structure.** p. 10 requires the first major to be declared by the Friday before Winter Term Break of the sophomore year; p. 146 places the student at Ivy Tech for years 2 and 3. The catalogue does not say how a 1+2+1 student declares. A planner must flag this rather than enforce the deadline.
7. **No per-course unit values for the eighteen NSGA courses.** Only the aggregate 8.75 (p. 146). A planner cannot show partial progress through years 2 and 3, and should present the ASN as a single all-or-nothing block, which matches the catalogue's own framing ("contingent upon the successful completion of … the Associate of Science in Nursing degree", p. 146). Eighteen courses at 8.75 units averages 0.486 unit each, so most must be fractional under the p. 14 conversion table — but no distribution is stated. See Ambiguity A4.
8. **The COM 211 / COM 327 choice silently decides a Core slot.** COM 211 clears Speaking (p. 44); COM 327 instead supplies the second HS unit (p. 34) that PSY 111 (p. 36) leaves outstanding. A planner that treats the two as interchangeable will tell a student a Core slot is filled when it is not. The same applies, less sharply, to CHE 161 (SL, p. 39) versus BIOL 201/211 (no known designation).
9. **KIP 186 is documented on p. 134**: Anatomy & Physiology II, prerequisite KIP 162, not open to students with prior credit in KIP 215 or KIP 230. [D24]
10. **NUR 260 Special Topics counts toward nothing** on the face of the closed major line (p. 146). For a nine-course major with zero electives that is worth confirming.
11. **The major has no electives at all.** Nine fixed NUR courses, six cognate slots of which only three offer any choice, and an externally-fixed ASN. A planner should present Nursing as a lockstep programme and should not offer course-substitution features for it — there is no petition clause anywhere in the entry.
12. **Mission and vision statements are not requirements.** pp. 145–146 carry a Mission Statement and a Vision Statement with aspirational language ("prepare graduates who exemplify professional excellence", "aligned with the standards of the Commission on Collegiate Nursing Education (CCNE)"). A planner must not extract requirements from them. The CCNE reference is an accreditation alignment claim, not a student requirement.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| BIO 161 | This class is open only to first-year students. | 1 unit (default, p.54) | 66 |
| BIO 165 | Not open to students with prior credit in Bio 161 or equivalent. | 1 unit (default, p.54) | 66 |
| BIO 185 | Prerequisite: BIO 161. | 1 unit (default, p.54) | 66 |
| BIO 201 | no course entry in the 2026-27 catalogue | | |
| BIO 211 | no course entry in the 2026-27 catalogue | | |
| BIO 223 | Prerequisite: CHEM 161 and one of BIO 185 or KIP 161. Not open to students with prior credit in BIO 333. | 1 unit (default, p.54) | 66 |
| BIO 462 | Prerequisite: Biology major and senior standing. | 1 unit (default, p.54) | 68 |
| CHE 161 | none printed | 1 unit (default, p.54) | 73 |
| COM 211 | none printed | 1 unit (default, p.54) | 81 |
| COM 327 | none printed | 1 unit (default, p.54) | 82 |
| KIP 161 | none printed | 1 unit (default, p.54) | 134 |
| KIP 162 | Prerequisite: Permission from Director of Nursing Program. Not open to students with prior credit in KIP 215 or KIP 230. | 1 unit (default, p.54) | 134 |
| KIP 186 | Prerequisite: KIP 162. Not open to students with prior credit in KIP 215 or KIP 230. | 1 unit (default, p.54) | 134 |
| KIP 215 | Not recommended for first-year students. Prerequisite: Bio 165, 185 or KIP 161. | 1 unit (default, p.54) | 134 |
| KIP 230 | Prerequisite: BIO 165, 185 or KIP 161. | 1 unit (default, p.54) | 135 |
| LAT 471 | no course entry in the 2026-27 catalogue | | |
| NUR 111 | none printed | 1 unit (default, p.54) | 146 |
| NUR 260 | none printed | 1 unit (default, p.54) | 146 |
| NUR 310 | Prerequisite: Permission of instructor. | 1 unit (default, p.54) | 147 |
| NUR 311 | Prerequisite: Permission of instructor. | 1 unit (default, p.54) | 147 |
| NUR 312 | Prerequisite: Admission to the post- licensure BSN program. | 1 unit (default, p.54) | 147 |
| NUR 313 | Prerequisite: Admission to the post-licensure BSN program | 1 unit (default, p.54) | 147 |
| NUR 314 | Prerequisite: Admission to the post-licensure BSN program | 1 unit (default, p.54) | 147 |
| NUR 315 | Prerequisite: Admission to the post-licensure BSN program | 1 unit (default, p.54) | 147 |
| NUR 316 | Prerequisite: Permission of instructor. | 1 unit (default, p.54) | 147 |
| NUR 462 | Prerequisite: Admission to the post-licensure BSN program | 1 unit (default, p.54) | 147 |
| PSY 111 | none printed | 1 unit (default, p.54) | 157 |
