# Derived requirements — Music (catalogue pages 141–145)

Programs found in this section: **2** (Music major, Music minor).

Scope note: the section file also reproduces the end of the Mathematics course list, the whole Medieval-Renaissance Studies entry, the two-line Modern Languages and Cultures heading (all p. 141), and the opening of Nursing (p. 145). Those are adjudicated in `mathematics.md`, `medieval-renaissance-studies.md`, `modern-languages-and-cultures.md` and `nursing.md`. "Applied Music" (pp. 144–145) and "Ensemble Music" (p. 145) are **not** declarable programs — they are course groupings open to all students — and are adjudicated here as components of the major and minor.

**Stated up front:** the Music major's printed total of 11 is reached by its requirement lines (10) plus MUS 499 at the catalogue's one-unit default ("Unless otherwise stated, courses listed carry one unit of credit", p. 54) [G24]. Separately, both programs require several units of applied and ensemble registration that the printed totals exclude entirely.

Shared-frame constants: 35 units to graduate, at least 17 at Hanover (p. 7); 50 percent of major courses at Hanover (p. 10); 7 unique major courses / 3 unique minor courses when combining programs (p. 12); "Unless otherwise stated, courses listed carry one unit of credit" (p. 54); "Health and Fitness activity courses and music courses may be taken in addition to the standard course load in any term" (p. 14).

---

## Program 1

### name
Music

### type
major-BA

("music" is listed among the majors on p. 9; the entry mentions no Bachelor of Science option, so p. 10's default applies. The catalogue does not use the terms BM or BMus anywhere in this section.)

### pages
142 (requirement text); 142–145 (MUS course descriptions, Applied Music, Ensemble Music)

### verbatim

1. "Major: Music courses – 121; 122; 221; 231; 232; 233; 471 (culminating experience); three others from 218, 325, one course credit in major applied area, or one course credit in ensembles." — p. 142
2. "Total of 11 major course; MUS: 499 (oral, aural, and written) with a grade of C or better." — p. 142
3. "Applied music – Six to eight terms of applied registration in one major area." — p. 142
4. "A minimum of four terms applied registration in no more than two minor areas is also required: with voice or instrumental emphasis, a piano proficiency; with keyboard emphasis, another keyboard instrument, orchestral instrument, or voice." — p. 142
5. "Ensemble music – six to eight terms of registration." — p. 142
6. "All prospective music majors must pass an audition in their principal applied area of performance for the Department of Music faculty prior to formal declaration of the major." — p. 142
7. "Individual applied instruction is open to all students. A total of one unit may be applied toward the major. Additional units may be applied as an elective." — p. 144
8. "Ensemble instruction is open to all students. Units may be applied as an elective." — p. 145
9. "MUS 471 Senior Thesis - Full Senior Recital in the major applied area." — p. 144
10. "MUS 499 Major Comprehensive Evaluation - Major Comprehensive Evaluation" — p. 144
11. "Prerequisite: 121." (MUS 122) — p. 143
12. "Prerequisite: 122." (MUS 221) — p. 143
13. "Prerequisite: 231." (MUS 232) — p. 143
14. "Prerequisite: 232." (MUS 233) — p. 143
15. "Music reading skills are required." (MUS 325) — p. 143

### requirements

1. `all of: MUS 121, MUS 122, MUS 221`. unit_value: 3.0. status: exact. (Theory and aural-skills sequence.)
2. `all of: MUS 231, MUS 232, MUS 233`. unit_value: 3.0. status: exact. (Music-history sequence.)
3. `all of: MUS 471` (culminating experience). unit_value: 1.0. status: exact as a requirement; its content is "Full Senior Recital in the major applied area" (p. 144), which makes it dependent on requirement 5.
4. `3 of: MUS 218, MUS 325, 1 unit of major-area applied music, 1 unit of ensemble music`. unit_value: 3.0. status: exact as a closed list of four options; see Ambiguity A2 on what "one course credit" means in units.
5. `N units from PREFIX` — **applied registration in one major area, six to eight terms**. unit_value: **1.50 to 2.00** (6 to 8 terms at 0.25 unit per term, the printed value of MUS 071/073/074; 0.50 for the advanced 301/303/304). status: **ambiguous** (see Ambiguity A3) and **external** (audition required, and every applied course is "By permission of instructor only", pp. 142, 144).
6. `N units from PREFIX` — **applied registration in no more than two minor areas, at least four terms**, with the emphasis-dependent constraint. unit_value: **1.00 minimum** (4 terms × 0.25). status: **ambiguous** (see Ambiguity A3) and **external** (permission of instructor; proficiency judgement).
7. `N units from PREFIX` — **ensemble registration, six to eight terms**. unit_value: **1.50 to 2.00** (6 to 8 terms at 0.25 unit). status: **ambiguous** (see Ambiguity A3) and **external** ("By permission of instructor only" / "with instructor's permission", pp. 142–143; MUS 103 additionally "Membership by audition from membership in College Choir", p. 143).
8. `all of: MUS 499` — "(oral, aural, and written) with a grade of C or better". unit_value: **1.0** (no unit printed on p. 144, so the p. 54 one-unit default applies). status: exact. [G24]

### alternatives

**Requirements 1 and 2.** No alternatives. MUS 121, 122, 221, 231, 232, 233 are named individually with no "or".

**Requirement 3.** No alternatives. There is no MUS 461; the entry offers only "471 (culminating experience)".

**Requirement 4 — "three others".** A closed list of exactly four options, choose three. Fully expanded, all four admissible selections:

1. MUS 218 + MUS 325 + one course credit in major applied area
2. MUS 218 + MUS 325 + one course credit in ensembles
3. MUS 218 + one course credit in major applied area + one course credit in ensembles
4. MUS 325 + one course credit in major applied area + one course credit in ensembles

That is the complete enumeration: C(4,3) = 4. Note that the applied and ensemble options are each capped at **one** unit by the list's own wording ("one course credit in major applied area, or one course credit in ensembles") and independently by p. 144 ("A total of one unit may be applied toward the major"), so neither can be taken twice to fill two of the three slots.

The underlying courses that can constitute those two options:
- *One course credit in major applied area* — accumulated from MUS 071 Private Piano (0.25), MUS 073 Private Voice (0.25), MUS 074 Instrument (0.25), MUS 301 Advanced Private Piano (0.50), MUS 303 Advanced Private Voice (0.50), MUS 304 Advanced Instrument (0.50), and MUS 003 Applied Music (1 unit by the p. 54 default, since no unit is printed) [G25], **restricted to the student's declared major area**. Four 0.25-unit terms, or two 0.50-unit advanced terms, or one of each pairing that sums to 1.00.
- *One course credit in ensembles* — accumulated from MUS 001 Instrument Ensemble (1 unit by the p. 54 default), MUS 002 Choral Ensemble (1 unit by the p. 54 default) [G25], MUS 101 Concert Band (0.25), MUS 102 College Choir (0.25), MUS 103 Chamber Singers (0.25), MUS 104 Chamber Orchestra (0.25). Four 0.25-unit terms make one unit.
- type `open`: none stated. The entry contains no petition clause and no "or others".

**Requirement 5 — major applied area, six to eight terms.** The "major area" is the student's principal performance area, fixed by the audition (p. 142). Fully expanded, the available registrations:
- Piano: MUS 071 Private Piano (0.25 unit, p. 142), then MUS 301 Advanced Private Piano (0.50 unit, "Prerequisite: 071 or permission", p. 143)
- Voice: MUS 073 Private Voice (0.25 unit, p. 142), then MUS 303 Advanced Private Voice (0.50 unit, "Prerequisite: 073 or permission", p. 144)
- Instrument: MUS 074 Instrument (0.25 unit, p. 142), then MUS 304 Advanced Instrument (0.50 unit, "Prerequisite: 074 or permission", p. 144)
- MUS 003 Applied Music ("By permission of instructor. Fee charged.", p. 142) — area unstated; 1 unit by the p. 54 default [G25]

The term count is itself a stated range: 6, 7 or 8 terms. All three are admissible.

**Requirement 6 — minor areas, at least four terms in no more than two areas.** The catalogue states the admissible minor areas **conditionally on the student's emphasis**, and this is a genuine `sequence (choose 1)`-shaped alternative. Fully expanded:
- **If voice emphasis**: the minor-area requirement is "a piano proficiency" (p. 142) → MUS 071 / MUS 301
- **If instrumental emphasis**: the minor-area requirement is "a piano proficiency" (p. 142) → MUS 071 / MUS 301
- **If keyboard emphasis**: the minor area is "another keyboard instrument, orchestral instrument, or voice" (p. 142) → three alternatives: (a) another keyboard instrument (no course code given), (b) an orchestral instrument → MUS 074 / MUS 304, (c) voice → MUS 073 / MUS 303

"no more than two" minor areas means one or two areas are both admissible; "at least four terms" sets a floor with no stated ceiling.

**Requirement 7 — ensemble, six to eight terms.** Fully expanded, the available ensembles:
- MUS 001 Instrument Ensemble (p. 142; "By permission of instructor only"; 1 unit by the p. 54 default) [G25]
- MUS 002 Choral Ensemble (p. 142; "By permission of instructor only"; 1 unit by the p. 54 default) [G25]
- MUS 101 Concert Band (0.25 unit, p. 143; "Open to all students with instructor's permission")
- MUS 102 College Choir (0.25 unit, p. 143; "Open to all students with instructor's permission")
- MUS 103 Chamber Singers (0.25 unit, p. 143; "Membership by audition from membership in College Choir")
- MUS 104 Chamber Orchestra (0.25 unit, p. 143; "Open to all students with instructor's permission")

Term count: 6, 7 or 8 — all three admissible.

**Requirement 8 — MUS 499.** No alternatives. One instrument, three components ("oral, aural, and written"), one threshold ("a grade of C or better", p. 142).

**Courses in the MUS list that the major does NOT require and that are not in any choice list**, recorded so a planner does not offer them as major credit: MUS 112 Introduction to Music (p. 143), MUS 260 Special Topics (p. 143), MUS 307 Directed Study (0.50 unit, p. 144), MUS 357 Internship (p. 144), MUS 370 Directed Study (p. 144). None appears in requirement 4's closed list, so on the face of the text none counts toward the major.

### ambiguities

**A1. The printed total of 11 cannot be reached from the requirement lines, which sum to 10. What absorbs the missing unit?**

- Reading 1: **MUS 499 carries 1.00 unit.** Then 6 (requirements 1–2) + 1 (471) + 3 (three others) + 1 (499) = 11, matching "Total of 11 major course" (p. 142). Against it: MUS 499's own entry (p. 144) states no unit value, and the comparable instrument in Mathematics is explicitly fractional — "MAT 496 Major Comprehensive Evaluation. … 0.25 unit" (p. 141).
- Reading 2: **"three others" is an error for "four others."** Then 6 + 1 + 4 = 11. Against it: the choice list contains only four options, so "four others" would make it a closed conjunction rather than a choice, which the word "from" contradicts.
- Reading 3: **one unit of the required applied or ensemble registration counts toward the 11 over and above the "one course credit" already in the choice list.** Then 6 + 1 + 3 + 1 = 11. Against it: p. 144 says flatly "A total of one unit may be applied toward the major", which caps applied music at one unit; and p. 145 says ensemble "Units may be applied as an elective", i.e. not toward the major.
- Reading 4: **the printed total is simply wrong and the major is 10 units plus a zero-unit comprehensive evaluation.**
- Judgement: **Reading 1 is correct.** MUS 499 prints no unit value (p. 144), so the p. 54 rule "Unless otherwise stated, courses listed carry one unit of credit" gives it 1.00, and 7 + 3 + 1 = 11 matches the printed total. MAT 496 differs only because its entry states "0.25 unit" (p. 141). [G24] Earlier reasoning, superseded: The deciding consideration is that MUS 499 is the only item named in the same sentence as the total — "Total of 11 major course; MUS: 499 (oral, aural, and written) with a grade of C or better" (p. 142) — which suggests the drafter counted it. Reading 3 is excluded by the explicit one-unit cap on p. 144. Reading 2 is excluded by "from". But the catalogue nowhere states that MUS 499 carries a unit, and the parallel MAT 496 carries 0.25 rather than 1.00, so Reading 4 cannot be ruled out. **A planner must not silently display 11.**
- **Settled by the catalogue's one-unit default (checked Dec 21, 2026):** MUS 499 prints no unit value, so it carries one unit, and the listed lines (121, 122, 221, 231, 232, 233, 471 plus three others = 10) plus MUS 499 = 11, the printed total. No registrar question remains. Evidence: 'Unless otherwise stated, courses listed carry one unit of credit' (p.54); 'Total of 11 major course; MUS: 499 (oral, aural, and written)' (p.142); 'MUS 499 Major Comprehensive Evaluation - Major Comprehensive Evaluation' (p.144) [Q128] [G24]

**A2. What does "one course credit in major applied area" mean — one unit, or one registration?**

- Reading 1: one **unit** (1.00), accumulated over four 0.25-unit terms or two 0.50-unit advanced terms. Supported by p. 144: "A total of one unit may be applied toward the major."
- Reading 2: one **registration**, i.e. 0.25 unit for MUS 071/073/074 or 0.50 for MUS 301/303/304. Then the three others could total as little as 0.25 + 0.25 + 1.00 (218) = 1.50 rather than 3.00, and the major would total 8.50.
- Judgement: **Reading 1 is correct.** The deciding words are "A total of one unit may be applied toward the major" (p. 144) read with the phrase "one course credit", where "credit" in Hanover usage means a unit ("courses listed carry one unit of credit", p. 54). Reading 2 would also make the "three others" slot incommensurable with MUS 218 and MUS 325, which are 1.00-unit courses in the same list.
- **Settled by the catalogue (checked Dec 21, 2026):** One applied slot is one unit of applied music (for example four terms at 0.25). The catalogue says one unit of applied music may count toward the major. The same phrase, 'one course credit', is used for ensembles. Evidence: 'one course credit in major applied area, or one course credit in ensembles' (p.142); 'A total of one unit may be applied toward the major.' (p.144) [Q129]

**A3. Are the applied and ensemble registration requirements (6–8 terms applied major area, 4+ terms minor areas, 6–8 terms ensemble) inside the 11 or outside it?**

- Reading 1: **outside.** The 11 counts "Music courses"; the applied and ensemble paragraphs are stated separately, after the total, as additional requirements. p. 144 caps applied music at one unit toward the major and p. 145 says ensemble units apply "as an elective", both of which only make sense if the bulk of the registration sits outside the major count.
- Reading 2: **inside**, with the "one course credit" options in requirement 4 being the vehicle.
- Judgement: **Reading 1 is correct**, and this is the single most consequential finding about this major. The deciding words are "A total of one unit may be applied toward the major. Additional units may be applied as an elective." (p. 144) and "Units may be applied as an elective." (p. 145). A student must register for **4.00 to 5.00 units** of applied and ensemble work (6–8 terms major applied at 0.25 = 1.50–2.00; 4+ terms minor areas at 0.25 = 1.00+; 6–8 terms ensemble at 0.25 = 1.50–2.00), of which **at most 2.00** (one applied unit + one ensemble unit) may count inside the 11.
- **Settled by the catalogue (checked Dec 21, 2026):** The requirement counts terms of registration, so a term of MUS 301/303/304 is still one term. Evidence: 'Six to eight terms of applied registration in one major area.' (p.142); 'MUS 301 Advanced Private Piano ... 0.50 unit.' (p.143) [Q130]

**A4. Does "471 (culminating experience)" mean MUS 471, and is the Senior Recital separable from it?**

- Reading 1: MUS 471, whose content is "Full Senior Recital in the major applied area" (p. 144). The thesis and the recital are the same requirement.
- Reading 2: a written senior thesis plus a separate recital.
- Judgement: **Reading 1.** The deciding words are the course description itself, which replaces the usual thesis content with "Full Senior Recital in the major applied area" — the recital *is* the senior thesis in this department. A planner must not require a written thesis in addition.
- **Settled by the catalogue (checked Dec 21, 2026):** MUS 471 is the Senior Recital. No separate written thesis is required. Evidence: '471 (culminating experience)' (p.142); 'MUS 471 Senior Thesis - Full Senior Recital in the major applied area.' (p.144) [Q131]

**A5. Is MUS 112 excluded from the major, or merely unmentioned?**

- Reading 1: excluded. Requirement 4 is a closed list of four options; MUS 112 is not among them, and the major's required courses are named individually. On this reading MUS 112 cannot count toward the major at all.
- Reading 2: it may count as general elective credit but not toward the 11 — which is the same thing from the major's point of view.
- Judgement: **Reading 1, i.e. MUS 112 does not count toward the major.** The deciding evidence is the closed construction "three others from 218, 325, one course credit in major applied area, or one course credit in ensembles" (p. 142), which admits exactly four things. But note that the catalogue never says "does not count toward the major" for MUS 112 the way the Mathematics entry does for MAT 101/113/210/212/217 (p. 139), so a planner inferring exclusion from silence should say it is inferring.
- **Settled by the catalogue (checked Dec 21, 2026):** MUS 112 does not count toward the major. The 'three others' come from a closed list of four options. Evidence: 'three others from 218, 325, one course credit in major applied area, or one course credit in ensembles' (p.142) [Q132]

### expected_planner_output

**Exact set of course units required, counted**

| # | Requirement | Units counted in the "11" | Units actually registered |
|---|---|---|---|
| 1 | MUS 121 | 1.00 | 1.00 |
| 2 | MUS 122 | 1.00 | 1.00 |
| 3 | MUS 221 | 1.00 | 1.00 |
| 4 | MUS 231 | 1.00 | 1.00 |
| 5 | MUS 232 | 1.00 | 1.00 |
| 6 | MUS 233 | 1.00 | 1.00 |
| 7 | MUS 471 (culminating experience / Senior Recital) | 1.00 | 1.00 |
| 8 | Three others from {218, 325, 1 unit applied, 1 unit ensemble} | 3.00 | 3.00 |
| 9 | MUS 499 (oral, aural, written; C or better) | 1.00 (p. 54 default) [G24] | 1.00 |
| 10 | Applied: 6–8 terms, major area | 0.00 (capped; see line 8) | 1.50–2.00 |
| 11 | Applied: ≥4 terms, ≤2 minor areas | 0.00 | ≥1.00 |
| 12 | Ensemble: 6–8 terms | 0.00 (capped; see line 8) | 1.50–2.00 |
| | **Subtotal counted** | **11.00** [G24] | |
| | **Total actually registered** | | **13.00–15.00** [G24] |

Derivation of the "actually registered" range: 7.00 (lines 1–7) + 3.00 (line 8) = 10.00, of which up to 2.00 is applied/ensemble credit already included in lines 10–12; plus 4.00–5.00 of required applied and ensemble registration; minus the 0.00–2.00 of overlap. Lower bound 12.00 (three others = 218 + applied unit + ensemble unit, minimum term counts); upper bound 14.00 (three others = 218 + 325, so no applied or ensemble credit counts toward the major, with maximum term counts). MUS 499 (1.00, p. 54 default) adds to both, giving 13.00–15.00. [G24]

**catalogue_total**: "Total of 11 major course" (p. 142). (The catalogue's own wording is singular — "11 major course" — a typographic slip.)

**derived_total**: **11.00** — 10.00 from the requirement lines plus MUS 499 at the p. 54 one-unit default. [G24]

**total_matches**: **Yes.** Arithmetic: 1+1+1 (121, 122, 221) + 1+1+1 (231, 232, 233) = 6.00; + 1.00 (471) = 7.00; + 3.00 (three others) = 10.00; + 1.00 (MUS 499, p. 54 default) = **11.00**, the printed total. [G24] Separately and additionally, the printed total of 11 **understates the units a music major actually registers by 2.00 to 4.00**, because 4.00–5.00 units of required applied and ensemble registration are capped at 2.00 units of major credit (pp. 144–145).

**cognates** (required courses outside the program's own prefix): **none.** Every requirement carries the MUS prefix. The Music major is the only program in my six sections with no cognate at all — contrast Mathematics (CS 220), Latin (four CLA courses), Medieval-Renaissance Studies (ten of eleven units), and Nursing (six cognates).

**core_overlap** (only where the catalogue states it)
- **MUS 121** (required): "Satisfies the QL Skills in the Hanover Core. Satisfies the QL ACE." (p. 143) — corroborated by the QL list, which includes "MUS 121 Music Theory I: Fundamentals" under Music (p. 52). Note MUS 121 carries **no** LA designation.
- **MUS 231** (required): "Partially satisfies the LA Knowledge in the Hanover Core. Partially satisfies the LA CCR." (p. 143) — corroborated by the LA list (p. 31).
- **MUS 218** (a requirement-4 option): "Partially satisfies the LA Knowledge in the Hanover Core. Partially satisfies the LA CCR." (p. 143) — corroborated by the LA list (p. 31).
- **MUS 325** (a requirement-4 option): "Partially satisfies the LA Knowledge in the Hanover Core. Satisfies the S Skills in the Hanover Core. Partially satisfies the LA CCR. Satisfies the S ACE." (p. 143) — corroborated by the LA list (p. 31) and the Speaking (S) list (p. 45).
- **Applied music** (MUS 071, 073, 074, 301, 303, 304): "A total of 1 unit of applied music taken for academic credit partially satisfies LA Knowledge in the Hanover Core. A total of 1 unit of applied music taken for academic credit partially satisfies LA CCR." (pp. 142–144) — corroborated by the LA list (p. 32). Note the threshold: **one full unit** of applied music, not one registration.
- **Ensembles** (MUS 101, 102, 103, 104): "A total of 1 unit of applied music taken for academic credit partially satisfies LA Knowledge in the Hanover Core" (pp. 142–143), restated on p. 145 as "A total of 1 unit of ensemble music taken for academic credit partially satisfies the LA CCR" — corroborated by the LA list (p. 32). **See note 3: pp. 142–143 call the ensemble courses "applied music" while p. 145 calls the same courses "ensemble music".**
- **MUS 112** (not required): "Partially satisfies the LA Knowledge in the Hanover Core. Satisfies the W1 Skills in the Hanover Core. Partially satisfies the LA CCR. Satisfies the W1 ACE." (p. 143) — corroborated by the LA list (p. 31) and the W1 list (p. 43).
- **MUS 122, 221, 232, 233, 471, 499, 001, 002, 003, 260, 307, 357, 370: no Core designation stated.**

Consequence a planner must show, and it is counter-intuitive:
- The LA Knowledge slot requires "2 units in different disciplines" (p. 29). Music is **one** discipline, so **at most 1 of the 2 LA units can come from the major**, however many LA-bearing MUS courses the student takes. A planner that counts MUS 231 + MUS 218 as clearing LA is wrong.
- The QL Skills slot is cleared by MUS 121, which the major requires. This is guaranteed.
- The **S (Speaking) Skills slot is cleared only by MUS 325, which is optional** — one of four options for three slots. A student who picks 218 + applied + ensemble as the three others does **not** get S from the major. By contrast the Music **minor** requires MUS 325 outright (p. 142), so the minor guarantees S and the major does not.
- The major supplies **nothing** toward HS (2 units), PP (1), RP (1), SM/SL (3), WL (2), W1, W2, CP or HW.
- W1 is available from MUS 112 (p. 143), but MUS 112 does not count toward the major (Ambiguity A5).

**free_electives**: 35 − 13.00 = **22.00** at best; 35 − 15.00 = **20.00** at worst (MUS 499 counted at 1.00) [G24]. Stated as a **range, with 22.00 as the upper bound**. It is an upper bound because the major absorbs at most 1 LA unit, the QL slot and (optionally) the S slot, leaving roughly 13 units of Hanover Core (LA 1 remaining + HS 2 + PP 1 + RP 1 + SM/SL 3 + WL 2 + W1 + W2 + CP + HW) plus the 0.5-unit First-Year Seminar (p. 27) to be met outside the major. Netting Core against electives, a music major has on the order of **6 to 8** genuinely free units (estimate) [G24]. Note the one structural relief the catalogue grants: "Health and Fitness activity courses and music courses may be taken in addition to the standard course load in any term" (p. 14), so applied and ensemble registrations need not displace academic courses from a four-course term — this is why the 13–15 unit registration total is survivable. [G24]

**blocking_conditions**
- **Audition before declaration**: "All prospective music majors must pass an audition in their principal applied area of performance for the Department of Music faculty prior to formal declaration of the major." (p. 142) — a hard gate, and it interacts with the college deadline "The first major must be declared no later than the Friday before Winter Term Break of the sophomore year" (p. 10): the audition must precede that date.
- **Theory chain**: MUS 122 requires 121; MUS 221 requires 122 (p. 143). Three consecutive terms minimum.
- **History chain**: MUS 232 requires 231; MUS 233 requires 232 (p. 143). Three consecutive terms minimum.
- **The two chains are independent**, so the six-course core takes a minimum of three terms if run in parallel.
- **Term-count floors**: 6 terms of major-area applied registration and 6 terms of ensemble registration (p. 142). With a Fall/Winter/Spring calendar (p. 7), 6 terms is **two academic years at minimum** if Spring Term registrations count, and three years if they do not. The catalogue does not say whether a four-week Spring Term applied registration counts as a term.
- **Permission gates on every applied and ensemble course**: MUS 001, 002, 003, 071, 073, 074 "By permission of instructor only"; MUS 101, 102, 104 "Open to all students with instructor's permission"; MUS 103 "Membership by audition from membership in College Choir" — so MUS 103 requires prior College Choir membership (pp. 142–143).
- **Advanced applied prerequisites**: MUS 301 requires "071 or permission"; MUS 303 requires "073 or permission"; MUS 304 requires "074 or permission" (pp. 143–144).
- **MUS 325 "Music reading skills are required."** (p. 143) — the only MUS course that states this; MUS 112, 121, 218, 231 each state "Music reading skills are not required."
- **Fees**: MUS 003, 071, 073, 074, 301, 303, 304 are each "Fee charged" (pp. 142–144) and "Applied music students will be charged an individual fee for each course" (p. 144). Not an academic blocker, but a planner showing 6–8 terms of applied registration must show that each term carries a fee.
- **Senior-year rule**: MUS 471 (the Senior Recital) must fall in the senior year (p. 10).
- **MUS 499 "with a grade of C or better"** (p. 142) — a threshold stricter than the college's D-range tolerance (p. 10).
- **GPA rules**: 2.0 in the major "including all courses in the department of the major" (p. 10) — so every applied and ensemble registration on the transcript enters the major GPA, including the ones that do not count toward the 11.
- **Pass-fail bar**: "Courses meeting College general degree or major or minor requirements, and courses in the department of the major or minor, may not be taken with a Pass-Fail Option status" (p. 15) — this bars Pass-Fail for *every* MUS course a music major takes, applied and ensemble included.
- **Residency**: 50 percent of major courses at Hanover (p. 10).

### notes_for_reviewer

1. **The printed total of 11 includes MUS 499 at one unit.** 6 + 1 + 3 = 10, plus MUS 499, which prints no unit value and so carries the p. 54 one-unit default, = 11 (p. 142). A planner should display 11 with MUS 499 as the 11th unit. [G24]
2. **The printed total excludes 2.00 to 4.00 units of required registration.** Applied music: 6–8 terms major area plus ≥4 terms in minor areas; ensemble: 6–8 terms (p. 142). At 0.25 unit per term that is 4.00–5.00 units, of which p. 144 caps applied at "A total of one unit … toward the major" and p. 145 says ensemble units apply "as an elective". A planner reporting 11 units to a prospective music major understates the registration load by a third.
3. **The ensemble courses are described as "applied music" on pp. 142–143 and as "ensemble music" on p. 145.** MUS 101, 102, 103 and 104 each say, in the main course list, "A total of 1 unit of **applied music** taken for academic credit partially satisfies LA Knowledge" (pp. 142–143), while the Ensemble Music section repeats them saying "A total of 1 unit of **ensemble music** taken for academic credit partially satisfies the LA CCR" (p. 145). This matters because requirement 4 treats "one course credit in major applied area" and "one course credit in ensembles" as **two distinct options**. If ensemble registrations count as applied music, a student could be read as filling both options from ensembles alone. A planner must treat them as disjoint and flag the wording.
4. **Every MUS course is listed twice, with different titles and different stated facts.** MUS 071 is "Private Piano" on p. 142 and "Piano" on p. 144; MUS 073 is "Private Voice" then "Voice"; MUS 074 "Instrument" both times; MUS 301 "Advanced Private Piano" then "Advanced Piano"; MUS 303/304 likewise. More importantly, the **p. 142–144 entries claim both Hanover Core LA and CCR LA credit, while the p. 144–145 duplicates claim only CCR LA credit** — the Hanover Core sentence is dropped in the second listing. A planner reading the second listing will not credit applied music toward the Hanover Core LA slot. The LA list on p. 32 does include them, which supports the first listing.
5. **MUS 112 is titled "Introduction to Music" in the course list (p. 143) but "Literature of Music" in both the LA list (p. 31) and the W1 list (p. 43).** A planner matching on title will fail; matching on code succeeds.
6. **The S (Speaking) Core slot is guaranteed by the minor and optional in the major.** MUS 325 is compulsory for the minor (p. 142) and one of four options for three major slots. A planner should surface this asymmetry, because a major who skips 325 must find S elsewhere.
7. **At most one LA unit can come from Music.** "Literary and Artistic Perspectives (LA) — 2 units in different disciplines" (p. 29). MUS 231, 218, 325 and applied/ensemble credit are all Music. A planner that sums LA-bearing MUS courses will over-credit the LA slot.
8. **The 6–8 term requirements cannot be satisfied in under two years** and the catalogue does not say whether a four-week Spring Term registration counts as a term (p. 7 defines the three terms). This determines whether a transfer student or a late declarer can finish the major at all, and it is unresolved.
9. **MUS 003, 001 and 002 print no unit value** (pp. 142, 144–145), so the p. 54 default makes each registration 1 unit, unlike MUS 071/073/074 (0.25) and 301/303/304 (0.50). A planner should show 1 unit for each; one registration then fills a whole "one course credit" option, and the department may intend otherwise. [G25]
10. **No cognate and no 461.** Nothing outside MUS is required, and there is no MUS 461, so the "461 or 471" pattern must not be offered.
11. **MUS 307 and MUS 370 Directed Study, MUS 260 Special Topics and MUS 357 Internship count toward nothing in the major** on the face of the text (pp. 143–144), because requirement 4's list is closed. For a department this small that is worth confirming — most Hanover majors in neighbouring entries admit "others" from the whole prefix.

---

## Program 2

### name
Music minor

### type
minor

### pages
142

### verbatim

1. "Minor: Music courses – 121; 122; 221; 231; 232; 233; 325. – At least four terms of registration in one applied area." — p. 142
2. "Total of 7 minor courses." — p. 142
3. "Ensemble music – At least four terms of registration." — p. 142
4. "Individual applied instruction is open to all students. A total of one unit may be applied toward the major. Additional units may be applied as an elective." — p. 144
5. "Ensemble instruction is open to all students. Units may be applied as an elective." — p. 145

### requirements

1. `all of: MUS 121, MUS 122, MUS 221`. unit_value: 3.0. status: exact.
2. `all of: MUS 231, MUS 232, MUS 233`. unit_value: 3.0. status: exact.
3. `all of: MUS 325`. unit_value: 1.0. status: exact.
4. `N units from PREFIX` — **applied registration in one area, at least four terms**. unit_value: **1.00 minimum** (4 terms × 0.25). status: **ambiguous** (see Ambiguity B1) and **external** ("By permission of instructor only", pp. 142, 144).
5. `N units from PREFIX` — **ensemble registration, at least four terms**. unit_value: **1.00 minimum** (4 terms × 0.25). status: **ambiguous** (see Ambiguity B1) and **external** (instructor permission; MUS 103 by audition from College Choir membership).

### alternatives

**Requirements 1–3.** **No alternatives at all.** MUS 121, 122, 221, 231, 232, 233 and 325 are named individually with no "or" and no choice list. The Music minor is a fully closed, fully determined set of seven named courses — the most closed program in my six sections apart from the Statistics minor.

**Requirement 4 — four terms of applied registration in one area.** Fully expanded, the admissible registrations:
- MUS 071 Private Piano / Piano — 0.25 unit (pp. 142, 144); "By permission of instructor only"; fee charged
- MUS 073 Private Voice / Voice — 0.25 unit (pp. 142, 144); "By permission of instructor only"; fee charged
- MUS 074 Instrument — 0.25 unit (pp. 142, 144); "By permission of instructor only"; fee charged
- MUS 301 Advanced Private Piano / Advanced Piano — 0.50 unit (pp. 143, 144); prerequisite "071 or permission"
- MUS 303 Advanced Private Voice / Advanced Voice — 0.50 unit (pp. 144); prerequisite "073 or permission"
- MUS 304 Advanced Instrument — 0.50 unit (pp. 144, 145); prerequisite "074 or permission"
- MUS 003 Applied Music — 1 unit by the p. 54 default (no unit printed, pp. 142, 144); "By permission of instructor"; fee charged [G45]

Constraint: "in one applied area" — the four terms must be in a single area (piano, voice or instrument), not spread across areas. Unlike the major, the minor imposes **no** minor-area or piano-proficiency requirement and **no** audition.

**Requirement 5 — four terms of ensemble registration.** Fully expanded:
- MUS 001 Instrument Ensemble — 1 unit by the p. 54 default (pp. 142, 145); "By permission of instructor only" [G45]
- MUS 002 Choral Ensemble — 1 unit by the p. 54 default (pp. 142, 145); "By permission of instructor only" [G45]
- MUS 101 Concert Band — 0.25 unit (pp. 143, 145); "Open to all students with instructor's permission"
- MUS 102 College Choir — 0.25 unit (pp. 143, 145); "Open to all students with instructor's permission"
- MUS 103 Chamber Singers — 0.25 unit (pp. 143, 145); "Membership by audition from membership in College Choir"
- MUS 104 Chamber Orchestra — 0.25 unit (pp. 143, 145); "Open to all students with instructor's permission"

No "one ensemble" restriction is stated, so the four terms may be spread across ensembles.

- type `open`: none. The Music entry contains no petition clause.

### ambiguities

**B1. Are the four terms of applied registration and the four terms of ensemble registration inside the "7" or outside it?**

- Reading 1: **outside.** The total is "Total of 7 minor courses" (p. 142) and exactly seven courses are named (121, 122, 221, 231, 232, 233, 325). The applied and ensemble clauses are stated separately — the applied clause after a dash, the ensemble clause on its own line — and p. 144 restricts applied credit to "one unit … toward the major" while p. 145 makes ensemble units electives.
- Reading 2: **inside**, with the applied and ensemble registrations making up part of the 7.
- Judgement: **Reading 1 is correct, and the arithmetic settles it decisively.** The seven named courses are each 1.00 unit (p. 54 default; none states otherwise), so they sum to exactly 7.00 — the printed total, with nothing left over. There is no room inside the 7 for the applied or ensemble registration. The deciding evidence is the exact coincidence of the named-course count with the printed total.
- **Settled by the catalogue (checked Dec 21, 2026):** The 7 courses are the seven named courses. The four applied terms and four ensemble terms are required in addition to them. How the audit records those terms is a registrar formality and does not change the plan. Evidence: '121; 122; 221; 231; 232; 233; 325. – At least four terms of registration in one applied area. Total of 7 minor courses.' (p.142); 'Ensemble music – At least four terms of registration.' (p.142) [Q133]

**B2. Does "A total of one unit may be applied toward the major" (p. 144) also cap the minor?**

- Reading 1: the sentence says "the major" and so does not govern the minor; the minor's four applied terms stand outside the 7 regardless, so the cap is irrelevant to it.
- Reading 2: the sentence is a general policy clumsily worded, and applied music is capped at one unit toward any program.
- Judgement: **Reading 1 — but the point is moot.** The deciding word is "major". Either way, the minor's seven named courses already exhaust its printed total, so no applied unit counts inside the 7 and the cap has nothing to bite on.
- **Settled by the catalogue (checked Dec 21, 2026):** The one-unit cap is written for the major. It has no effect on the minor, whose 7 are named courses. Evidence: 'A total of one unit may be applied toward the major.' (p.144) [Q134]

**B3. Is a Music minor required to take ensembles, or is the ensemble line part of the major's paragraph?**

- Reading 1: it binds the minor. "Ensemble music – At least four terms of registration." (p. 142) is printed on its own line immediately after the Minor paragraph, in the same position and format as the major's own "Ensemble music – six to eight terms of registration." line, which follows the major's paragraph.
- Reading 2: it is a stray continuation of the major's ensemble clause.
- Judgement: **Reading 1 is correct.** The deciding evidence is the parallel structure: the major's paragraph is followed by "Applied music – …" and "Ensemble music – six to eight terms of registration."; the minor's paragraph contains its own applied clause inline ("At least four terms of registration in one applied area") and is followed by "Ensemble music – At least four terms of registration." The term counts differ (four versus six to eight), which proves the second is not a duplicate of the first.
- **Settled by the catalogue (checked Dec 21, 2026):** Yes. Music minors need at least four terms of ensemble registration. Evidence: 'Total of 7 minor courses.' followed by 'Ensemble music – At least four terms of registration.' (p.142) [Q135]

### expected_planner_output

**Exact set of course units required, counted**

| # | Requirement | Units counted in the "7" | Units actually registered |
|---|---|---|---|
| 1 | MUS 121 | 1.00 | 1.00 |
| 2 | MUS 122 | 1.00 | 1.00 |
| 3 | MUS 221 | 1.00 | 1.00 |
| 4 | MUS 231 | 1.00 | 1.00 |
| 5 | MUS 232 | 1.00 | 1.00 |
| 6 | MUS 233 | 1.00 | 1.00 |
| 7 | MUS 325 | 1.00 | 1.00 |
| 8 | Applied: ≥4 terms, one area | 0.00 | ≥1.00 |
| 9 | Ensemble: ≥4 terms | 0.00 | ≥1.00 |
| | **Subtotal counted** | **7.00** | |
| | **Total actually registered** | | **≥9.00** |

**catalogue_total**: "Total of 7 minor courses." (p. 142)

**derived_total**: **7.00** counted; **9.00 minimum** actually registered.

**total_matches**: **Yes for the counted total, no for the registered total.** 7 × 1.00 = 7.00, matching the printed figure exactly — the seven named courses account for it with no residual. But the minor additionally requires "At least four terms of registration in one applied area" and "At least four terms of registration" in ensembles (p. 142), which at 0.25 unit per term adds **2.00 units minimum** that the printed total does not mention. **Named discrepancy: the Music minor's printed total of 7 understates the units a minor actually registers by at least 2.00 (28 percent).** The understatement is larger if the student uses the 0.50-unit advanced applied courses: four terms of MUS 301 is 2.00 units, making 11.00 in all.

**cognates**: **none.** Every requirement carries the MUS prefix.

**core_overlap** (only where the catalogue states it)
- **MUS 121** (required): "Satisfies the QL Skills in the Hanover Core. Satisfies the QL ACE." (p. 143); corroborated by the QL list (p. 52). **Guaranteed** by the minor.
- **MUS 231** (required): "Partially satisfies the LA Knowledge in the Hanover Core. Partially satisfies the LA CCR." (p. 143); corroborated by the LA list (p. 31). **Guaranteed.**
- **MUS 325** (required): "Partially satisfies the LA Knowledge in the Hanover Core. Satisfies the S Skills in the Hanover Core. Partially satisfies the LA CCR. Satisfies the S ACE." (p. 143); corroborated by the LA list (p. 31) and the S list (p. 45). **Guaranteed** — so the minor guarantees the Speaking slot, which the major does not.
- **Applied music** (whichever of MUS 071/073/074/301/303/304 fills requirement 4): "A total of 1 unit of applied music taken for academic credit partially satisfies LA Knowledge in the Hanover Core" (pp. 142–144); corroborated by the LA list (p. 32). The minor's four terms at 0.25 reach exactly the 1-unit threshold, so this is **guaranteed** too — unless the student uses two 0.50-unit advanced terms, which also reaches 1.00. Either way the threshold is met.
- **Ensembles** (whichever of MUS 101/102/103/104 fills requirement 5): LA credit at the same 1-unit threshold (pp. 143, 145); corroborated by the LA list (p. 32). Four terms at 0.25 reach it. **Guaranteed.**
- **MUS 122, 221, 232, 233: no Core designation stated.**

Consequence a planner must show: the minor guarantees the **QL Skills** slot (MUS 121), the **S (Speaking) Skills** slot (MUS 325), and **1 unit** of the 2-unit LA Knowledge slot. It cannot supply the second LA unit, because "Literary and Artistic Perspectives (LA) — 2 units in different disciplines" (p. 29) and every LA-bearing course here is Music. It supplies nothing toward HS, PP, RP, SM/SL, WL, W1, W2, CP or HW.

**free_electives**: 35 − 9.00 = **26.00**, stated as an **upper bound**. Taking only the catalogue's printed total it would be 35 − 7.00 = 28.00, which is the figure a planner reading the total alone would show and which is **wrong by at least 2.00 units**. The bound falls further if the student uses advanced applied courses (35 − 11.00 = 24.00). Netting the Hanover Core: the minor covers QL, S and 1 LA unit, leaving roughly 12 Core units plus the 0.5-unit First-Year Seminar (p. 27) outside it. The relief on p. 14 applies here too: "music courses may be taken in addition to the standard course load in any term", so the eight applied and ensemble registrations need not displace academic courses.

**blocking_conditions**
- **No audition is required for the minor.** The audition rule on p. 142 is expressly for "All prospective music majors". A planner must not impose it on minors.
- **Theory chain**: MUS 122 requires 121; MUS 221 requires 122 (p. 143).
- **History chain**: MUS 232 requires 231; MUS 233 requires 232 (p. 143). Both chains are three terms deep and can run in parallel.
- **MUS 325 "Music reading skills are required."** (p. 143) — the minor is the only program in this section that makes a music-reading course compulsory. A student with no notation background must acquire it; MUS 121 covers "music notation, scales, intervals, triads, cadences" and states "Music reading skills are not required" (p. 143), so MUS 121 is the on-ramp, but the catalogue does not state that MUS 121 is a prerequisite for MUS 325.
- **Four-term floors**: 4 terms applied in one area and 4 terms ensemble (p. 142). With three terms a year (p. 7), 4 terms spans at least two academic years if Spring Term counts, and two full years if it does not. The catalogue does not say whether Spring Term registration counts as a term.
- **Permission gates**: MUS 071/073/074/003 "By permission of instructor only"; MUS 101/102/104 "Open to all students with instructor's permission"; MUS 103 "Membership by audition from membership in College Choir" (pp. 142–143).
- **Advanced applied prerequisites**: MUS 301 ← "071 or permission"; MUS 303 ← "073 or permission"; MUS 304 ← "074 or permission" (pp. 143–144).
- **Fees**: every applied course is "Fee charged", and "Applied music students will be charged an individual fee for each course" (p. 144) — four separate fees minimum.
- **"At least 50 percent of courses in a minor area of study must be taken at Hanover College"** (p. 11).
- **"A minimum cumulative grade-point average of 2.00 in the minor, including all courses in the department of the minor and any required cognate courses"** (p. 12) — every MUS registration on the transcript, applied and ensemble included, enters this average.
- **"A student may not elect a minor in the discipline in which he or she is majoring"** (p. 12) — bars the Music major from this minor.
- **"At least … 3 courses for a minor must be unique"** (p. 12) — see note 2.
- **Pass-fail bar** (p. 15) applies to every MUS course a minor takes.
- **No culminating experience and no comprehensive evaluation**: MUS 471 and MUS 499 belong to the major only.

### notes_for_reviewer

1. **The printed total of 7 omits at least 2.00 units of required registration.** Four terms applied plus four terms ensemble at 0.25 unit per term (p. 142). A planner showing "7 units" to a prospective music minor understates the load by 28 percent and, worse, omits eight separate registrations and at least four instrument fees.
2. **The Music minor requires 6 of the major's 6 core courses plus MUS 325**, so a Music major could never generate the 3 unique courses p. 12 demands — but p. 12 bars the combination outright anyway. The sharper interaction is the reverse one: the minor is a **superset** of the major's compulsory coursework (the major requires 121, 122, 221, 231, 232, 233 and makes 325 optional; the minor requires all seven). A planner should not model the minor as a reduced major.
3. **MUS 325 is compulsory in the minor and optional in the major.** The consequence for the Hanover Core is that the **minor guarantees the Speaking (S) slot and the major does not** (p. 143, p. 45). This is the kind of inversion that makes a planner give a wrong answer about which program clears which Core requirement.
4. **The ensemble clause is easy to miss.** "Ensemble music – At least four terms of registration." (p. 142) sits on its own line after the Minor paragraph and is not part of the sentence that gives the total. A planner extracting requirements from the "Minor:" sentence alone will drop it entirely, and the student will be two units and four registrations short at graduation.
5. **Every applied and ensemble course is listed twice with different titles and different Core claims** — see note 4 under Program 1. For the minor this matters because requirement 4 must be filled from those courses, and the second listing (pp. 144–145) drops the Hanover Core LA sentence that the first listing (pp. 142–144) carries.
6. **"At least four terms" has no stated ceiling** in either requirement 4 or 5, and p. 14 permits music courses above the standard load. A student may register for many more terms; the units count as electives (pp. 144–145) but all of them enter the minor GPA under p. 12.
7. **MUS 001, 002 and 003 print no unit value** (pp. 142, 144–145), so the p. 54 default makes each 1 unit. Four terms of MUS 003 for requirement 4, or of MUS 001/002 for requirement 5, would cost 4 units rather than the 1 unit from the 0.25-unit coded courses. A planner should show that cost. [G45]
8. **Whether a four-week Spring Term registration counts as a "term"** for the four-term floors is unstated (p. 7 defines Fall, Winter and Spring as the three enrolment periods; p. 14 permits a Spring load of one unit plus music courses). This determines whether the minor takes two years or three, and it is unresolved.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| CS 220 | none printed | 1 unit (default, p.54) | 85 |
| MAT 101 | Not open to students with prior credit in MAT113 or MAT121 or above. | 0.50 unit (stated) | 139 |
| MAT 496 | none printed | 0.25 unit (stated) | 141 |
| MUS 001 | By permission of instructor only. | 1 unit (default, p.54) | 142 |
| MUS 002 | By permission of instructor only. | 1 unit (default, p.54) | 142 |
| MUS 003 | By permission of instructor. | 1 unit (default, p.54) | 142 |
| MUS 071 | y permission of instructor only. | 0.25 unit (stated) | 142 |
| MUS 073 | By permission of instructor only. | 0.25 unit (stated) | 142 |
| MUS 074 | By permission of instructor only. | 0.25 unit (stated) | 142 |
| MUS 101 | Open to all students with instructor's permission. . | 0.25 unit (stated) | 142 |
| MUS 102 | Open to all students with instructor's permission. | 0.25 unit (stated) | 143 |
| MUS 103 | none printed | 0.25 unit (stated) | 143 |
| MUS 104 | Open to all students with instructor's permission. | 0.25 unit (stated) | 143 |
| MUS 112 | none printed | 1 unit (default, p.54) | 143 |
| MUS 121 | none printed | 1 unit (default, p.54) | 143 |
| MUS 122 | Prerequisite: 121. | 1 unit (default, p.54) | 143 |
| MUS 218 | none printed | 1 unit (default, p.54) | 143 |
| MUS 221 | Prerequisite: 122. | 1 unit (default, p.54) | 143 |
| MUS 231 | none printed | 1 unit (default, p.54) | 143 |
| MUS 232 | Prerequisite: 231. | 1 unit (default, p.54) | 143 |
| MUS 233 | Prerequisite: 232. | 1 unit (default, p.54) | 143 |
| MUS 260 | none printed | 1 unit (default, p.54) | 143 |
| MUS 301 | Prerequisite: 071 or permission. | 0.50 unit (stated) | 143 |
| MUS 303 | Prerequisite: 073 or permission. | 0.50 unit (stated) | 144 |
| MUS 304 | - Prerequisite: 074 or permission. | 0.50 unit (stated) | 144 |
| MUS 307 | none printed | 0.50 unit (stated) | 144 |
| MUS 325 | none printed | 1 unit (default, p.54) | 144 |
| MUS 357 | none printed | 1 unit (default, p.54) | 144 |
| MUS 370 | none printed | 1 unit (Directed Study 370, p.54) | 144 |
| MUS 461 | no course entry in the 2026-27 catalogue | | |
| MUS 471 | none printed | 1 unit (default, p.54) | 144 |
| MUS 499 | none printed | 1 unit (default, p.54) | 144 |
