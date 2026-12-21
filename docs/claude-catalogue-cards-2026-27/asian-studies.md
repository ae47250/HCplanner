# Derived Requirements — Asian Studies (catalogue page 64)

Source file: `/home/claude/review/sections/asian-studies.txt`
Shared frame: `/home/claude/review/college-rules.txt` (pp. 7–16), `/home/claude/review/core-rules.txt` (pp. 27–54)

**Programs found in this section: 1** — Minor in Asian Studies.

The whole section sits on **page 64**, which it shares with the tail of the Art History course list (claimed in `art-history.md`) and with Astronomy (claimed in `astronomy.md`). Only the Asian Studies minor's requirement text is claimed here.

There is **no Asian Studies major.** "Asian studies" does not appear in the catalogue's list of majors (p. 9); it does appear in the list of minors as "Asian studies" (p. 11), and this section states requirements for a minor only. No track or concentration is defined. The section states no courses of its own — there is no ASIA or AST-equivalent prefix — so like Archaeology this is a minor assembled entirely from other departments' courses.

---

## Program 1

### name
Asian Studies (minor)

### type
minor

### pages
64 (requirement text); 62–63 (ARTH course descriptions for the four art-history options); HIS and PHI course descriptions are **not** in my assigned files

### verbatim

> "Minor: At least five course units, selected from among the following, no more than two of which can be from the same department: ARTH 111: History of Eastern Art; ARTH 210: Arts and Cultures of China; ARTH 212: Arts and Cultures of Japan; ARTH 348: Modern & Contemporary Chinese Art; HIS 266: History of China; HIS 267: History of Japan; HIS 362: Modern China; HIS 364: Traditional China; HIS 367: China and Christianity; PHI 222: Classical Indian Philosophy; PHI 240: Philosophy and the Martial Arts; PHI 241: Prana, Qi and Ki; PHI 242: Taoism and Cooking; PHI 244: Taoism and Zen Buddhism; PHI 246: The Logic of Daoism; PHI 247: Wisdom Traditions of Ancient China; PHI 322: Classical Chinese Philosophy. Total of 5 courses." — p. 64

> "Except for minor courses specifically required for a student's major, no more than one course may be counted toward both a major and a minor or to any two minors." — p. 64

### requirements

1. `5 of: ARTH 111, ARTH 210, ARTH 212, ARTH 348, HIS 266, HIS 267, HIS 362, HIS 364, HIS 367, PHI 222, PHI 240, PHI 241, PHI 242, PHI 244, PHI 246, PHI 247, PHI 322` — unit_value 5 — status **exact** as a closed choose-5-of-17
2. Constraint on line 1 (not a unit-consuming line): `at most 2 units from any one department` — status **exact** as a rule, **ambiguous** as to what counts as one department (see ambiguity 2). **This constraint is binding, not decorative** — see the arithmetic below.
3. Constraint (not a unit-consuming line): `at most 1 of the minor's courses may also count toward a major or another minor`, except courses "specifically required for a student's major" — status **exact** as a rule, **ambiguous** in scope (see ambiguity 3)

### alternatives

**Line 1 — all seventeen named courses, fully enumerated, grouped by prefix:**

*Art History (4 courses — all described in my assigned files):*
1. ARTH 111 History of Eastern Art (described p. 62) — no prerequisite; partially satisfies LA Knowledge, satisfies CP Skills
2. ARTH 210 Arts and Cultures of China (described p. 62 as "Arts & Culture of China") — "Prerequisite: Sophomore standing or above"; LA partial, W2, CP
3. ARTH 212 Arts and Cultures of Japan (described p. 62) — no prerequisite; LA partial, S, CP
4. ARTH 348 Modern & Contemporary Chinese Art (described p. 63 as "Modern and Contemporary Chinese Art") — no prerequisite stated; LA partial, S, CP

*History (5 courses — none described in my assigned files; Core designations recovered from the Core course lists):*
5. HIS 266 History of China — in the HS Knowledge list (p. 35) and the CP Skills list (p. 50); no description available to me
6. HIS 267 History of Japan — HS (p. 35), CP (p. 50)
7. HIS 362 Modern China — HS (p. 35), CP (p. 50)
8. HIS 364 Traditional China — HS (p. 35), CP (p. 50)
9. HIS 367 China and Christianity — HS (p. 35), CP (p. 50)

*Philosophy (8 courses — none described in my assigned files):*
10. PHI 222 Classical Indian Philosophy — in the PP Knowledge list (p. 37) and the CP Skills list (p. 50)
11. PHI 240 Philosophy and the Martial Arts — PP (p. 37), CP (p. 50); the Core lists print this code as "Philosophy and Tai Ji" (p. 37)
12. PHI 241 Prana, Qi and Ki — **in no Hanover Core course list I can find**
13. PHI 242 Taoism and Cooking — PP (p. 37), CP (p. 50); the Core lists print this code as "Daoism and Cooking" (p. 37)
14. PHI 244 Taoism and Zen Buddhism — PP (p. 37), CP (p. 50); the Core lists print this code as "Daoism and Chan Buddhism" (p. 37)
15. PHI 246 The Logic of Daoism — PP (p. 37), CP (p. 50)
16. PHI 247 Wisdom Traditions of Ancient China — in the **LA** Knowledge list (p. 32), not PP, and in the CP Skills list (p. 50)
17. PHI 322 Classical Chinese Philosophy — **in no Hanover Core course list I can find**

Type: **closed**. The clause says "selected from among the following" (p. 64) with no "include but are not limited to", no "or others by petition", and no Special Topics provision — in deliberate contrast to the Archaeology minor two pages earlier (pp. 57–58) and the Art and Design major (p. 58). **There is no open alternative in this program.**

**The admissible combinations, worked out.** The two-per-department cap and the five-unit floor interact, and the result is not obvious from the text:

- Available per department: ARTH 4, HIS 5, PHI 8 — seventeen courses in three departments.
- Maximum countable under the cap: 2 + 2 + 2 = **6 units**. The minor cannot exceed six units from this list.
- Minimum required: 5 units.
- Therefore every valid completion is either **(2, 2, 1)** across the three departments in some order, or **(2, 2, 2)**.
- **Consequence: all three departments must be represented in every valid minor.** A student cannot complete this minor from Art History and Philosophy alone (2 + 2 = 4 < 5), nor from any two departments at all. The requirement text never says "courses from all three departments", but the arithmetic makes it unavoidable. This is the single most important derived fact about the program.

Counting the five-unit combinations explicitly:
- ARTH contributes 1, HIS 2, PHI 2: 4 × C(5,2) × C(8,2) = 4 × 10 × 28 = **1,120**
- HIS contributes 1, ARTH 2, PHI 2: 5 × C(4,2) × C(8,2) = 5 × 6 × 28 = **840**
- PHI contributes 1, ARTH 2, HIS 2: 8 × C(4,2) × C(5,2) = 8 × 6 × 10 = **480**
- **Total: 2,440 distinct five-course completions**, plus C(4,2) × C(5,2) × C(8,2) = 6 × 10 × 28 = **1,680** six-course completions if "at least five" is read as permitting six.

I enumerate the seventeen courses and this structure rather than printing 2,440 tuples: the seventeen are the alternatives the text offers, and the combination count is their consequence, shown with its arithmetic so a reviewer can check it.

### ambiguities

**Ambiguity 1 — "At least five course units" versus "Total of 5 courses".**
- Reading A: Exactly five. The clause closes "Total of 5 courses" (p. 64), the same formula every other minor in my sections uses.
- Reading B: Five or more. The clause opens "**At least** five course units" (p. 64), and the cap permits six.
- Reading C: The two phrases measure different things — "course units" at the start, "courses" at the end — so one is a unit floor and the other a course count.
- **I judge Reading A correct for planning and Reading B correct as a permission.** The deciding words cut both ways within one sentence: "At least five course units" plainly sets a floor rather than a target, while "Total of 5 courses" is the catalogue's standard closing formula for a minor and appears in identical form for Anthropology (p. 54), Archaeology (p. 58), Art (p. 58), Design (p. 58) and Art History (p. 61) — in every one of those cases meaning exactly five. The most coherent reconstruction is that five is the requirement and a sixth course is permitted but earns nothing extra. Reading C has no support: all seventeen courses are presumptively one unit under the general rule "Unless otherwise stated, courses listed carry one unit of credit" (p. 54), so units and courses coincide here and the distinction collapses.
- **A registrar would have to confirm** whether a sixth qualifying course is counted toward the minor, and more importantly whether a student who takes, say, ARTH 111 and a half-unit Asian-studies course anywhere could fall short on units while meeting the course count. On the evidence available, none of the seventeen is a half-unit course, so this is a latent rather than live risk.

**Ambiguity 2 — what is "the same department"?**
- Reading A: The course prefix. ARTH, HIS and PHI are three departments, giving the (2,2,1) structure above.
- Reading B: The academic department as the catalogue organises it. On this reading the answer is the same for the courses listed — all four art courses are ARTH — but the question is live because **the catalogue gives Art and Design and Art History identical faculty lists**: "Faculty: Bennett, Gaddie, Jackson, M. Wu., X. Wu" appears verbatim under both headings (pp. 58 and 61), which suggests one department with two prefixes.
- **I judge Reading A correct and the distinction immaterial for this minor.** The deciding fact is that the list contains no ARTD course, so whether ARTD and ARTH are one department or two cannot change any count here. The departmental grouping of the seventeen is unambiguous: 4 ARTH, 5 HIS, 8 PHI.
- **A registrar would have to confirm** nothing for this program. Recorded because a planner implementing "no more than two from the same department" as a reusable rule must decide whether its department key is the prefix or a department table — and the ARTD/ARTH faculty identity (pp. 58, 61) shows the two are not the same thing elsewhere in the catalogue.

**Ambiguity 3 — scope of the double-counting sentence.**
- Reading A: It limits sharing to one course across all of the minor's five.
- Reading B: It limits sharing of each pairing separately — one with a major, one with another minor.
- **I judge Reading A correct.** The deciding words are "**no more than one course** may be counted toward both a major and a minor **or** to any two minors" (p. 64): one course is the cap, and the disjunction describes the two kinds of sharing it covers, not two separate allowances. Reading B would require "one course each", which the sentence does not say.
- **A registrar would have to confirm** how the carve-out applies. The carve-out reads "Except for **minor courses specifically required for a student's major**" (p. 64) — note the odd phrasing, "minor courses ... required for a ... major". The carve-out operates whenever the student's major specifically requires one of the listed courses: for example the Art History major requires ARTH 111 ("Eight Art History courses: 111, 112 and 362", p. 61), so ARTH 111 can count toward both without using the one-course allowance. [D02]
- Note again that this local rule is **stricter than the college-wide default**: p. 12 allows up to 2 of a 5-course minor to be shared ("At least ... 3 courses for a minor must be unique"), while this clause allows 1. A planner must apply the local rule.

**Ambiguity 4 — must a student declare a home discipline or complete a culminating experience?**
- Reading A: No. The clause states five courses, two constraints and nothing else (p. 64).
- Reading B: An interdisciplinary program implies a capstone.
- **Reading A is correct.** The catalogue states the senior culminating requirement for **majors** only — "All majors must, during their senior year, complete a senior culminating experience" (p. 8) — and this section states no capstone, no methods course and no integrative requirement. Recorded because a planner generalising from interdisciplinary majors (which do require a capstone, p. 10) would invent one here.
- **Nothing for a registrar to confirm.**

### expected_planner_output

**Exact set of course units required, counted:**

| # | Requirement | Units |
|---|---|---|
| 1 | 5 courses from the 17-course list | 5 |
| | subject to: at most 2 from any one department | — |
| | subject to: at most 1 course shared with another program | — |
| | **Total** | **5** |

**catalogue_total:** "At least five course units" and "Total of 5 courses." (both p. 64)

**derived_total:** 5 courses = 5.0 units, since none of the seventeen states a fractional unit value and the general rule gives one unit per course (p. 54). Four of the seventeen (the ARTH courses) I can verify directly from their descriptions (pp. 62–63); the other thirteen I cannot, because the History and Philosophy sections are outside my assignment.

**total_matches:** Yes — 5 = 5. The arithmetic is trivially consistent. But the catalogue states the total twice in one sentence using two different measures ("five course **units**" and "5 **courses**"), which is a wording inconsistency rather than an arithmetic one; see ambiguity 1.

**cognates — the entire minor is cognate.** There is no Asian Studies prefix. All five courses come from Art History, History and Philosophy, and by the arithmetic above **all three departments must contribute**. Required-cognate breakdown for any valid plan: 1 or 2 units ARTH, 1 or 2 units HIS, 1 or 2 units PHI. As with the Archaeology minor, the minor-GPA rule's phrase "all courses in the department of the minor" (p. 12) has no referent here, since the minor has no department.

**core_overlap** — stated only for the four courses described in my assigned files:
- ARTH 111 (p. 62) — partially satisfies LA Knowledge; **satisfies CP Skills**; partially satisfies the LA CCR; satisfies the CP ACE
- ARTH 210 (p. 62) — partially satisfies LA Knowledge; **satisfies W2 Skills**; **satisfies CP Skills**; partially satisfies the LA CCR; satisfies the CP ACE; satisfies the W2 ACE
- ARTH 212 (p. 62) — partially satisfies LA Knowledge; **satisfies S Skills**; **satisfies CP Skills**; partially satisfies the LA CCR; satisfies the S ACE; satisfies the CP ACE
- ARTH 348 (p. 63) — partially satisfies LA Knowledge; **satisfies S Skills**; **satisfies CP Skills**; partially satisfies the LA CCR; satisfies the S ACE; "Satisfies the CP ACEs" (the catalogue's plural)

The HIS and PHI course descriptions are outside my assigned files, but the catalogue's own Hanover Core course lists name all five HIS courses and six of the eight PHI courses, and those lists are the catalogue stating the designation:
- **HIS 266, HIS 267, HIS 362, HIS 364, HIS 367** — all five appear in the **Historical and Social Perspectives (HS)** Knowledge course list (p. 35) and in the **Cultural Perspectives (CP)** Skills course list (p. 50)
- **PHI 222, PHI 240, PHI 242, PHI 244, PHI 246** — all five appear in the **Philosophical Perspectives (PP)** Knowledge course list (p. 37) and in the **CP** Skills list (p. 50)
- **PHI 247** — appears in the **Literary and Artistic Perspectives (LA)** Knowledge course list (p. 32) and in the **CP** Skills list (p. 50). Note it is the one PHI course on this minor's list that the Core treats as LA rather than PP.
- **PHI 241 Prana, Qi and Ki and PHI 322 Classical Chinese Philosophy appear in no Hanover Core course list** that I can find in the shared-frame file. Either they carry no Core designation or the lists omit them; I cannot tell which, and their own descriptions are outside my assignment.

Practical consequences, which a planner should surface and which follow from the compulsory three-department structure:
- **Every valid plan satisfies CP Skills.** All four ARTH options carry CP (pp. 62–63); all five HIS options are in the CP list (p. 50); six of the eight PHI options are in the CP list (p. 50). Since every plan draws from all three departments, CP is unavoidable.
- **Every valid plan contributes to HS Knowledge**, because at least one HIS course is compulsory and all five are in the HS list (p. 35). HS requires "2 units in different disciplines" (p. 28), so HIS can supply at most one of the two.
- **Almost every valid plan can close PP Knowledge** (1 unit, p. 28): five of the eight compulsory-department PHI options are in the PP list (p. 37). A student whose PHI choices are 241, 247 and 322 would not — 247 is LA, and 241 and 322 are in no list I can see.
- The LA Knowledge requirement (2 units, different disciplines, p. 28) can take one unit from ARTH (111, 210, 212, 348 are all LA, pp. 62–63) and, unusually, a second from PHI 247 (p. 32), since the Core lists Philosophy and Art History as different disciplines (pp. 29, 32).

**free_electives:** 35 − 5 = **30**. **Upper bound**, but a comparatively honest one: this is the most Core-productive program in my six sections. A five-course plan drawing from all three compulsory departments can deliver 1 CP Skills unit, 1 HS Knowledge unit, 1 PP Knowledge unit and up to 2 LA Knowledge units — 4 of the Core's 11 Knowledge units plus one Skills requirement — entirely from within the minor (pp. 32, 35, 37, 50, 62–63). Against that, the local rule allows at most one of the five to count toward another *program* (p. 64), so four of the five are genuinely additional for a double-programme student, and the minor touches none of SM/SL (3 units), WL (2 units), RP (1 unit), W1, W2, QL or HW. Netting the Core units it cannot supply (about 6.5 of Knowledge plus FY), realistic free-elective room is around **23.5**, against the nominal 30.

**blocking_conditions:**
- ARTH 210 — "Prerequisite: Sophomore standing or above" (p. 62). Year-standing rule.
- ARTH 111, 212, 348 — no prerequisites stated (pp. 62–63); none is marked alternate-year.
- PHI 322 and HIS 362, HIS 364, HIS 367 — 300-level courses whose prerequisites and offering cycles I cannot read. **external.**
- **The two-per-department cap is itself a structural blocking condition** (p. 64): it can invalidate an otherwise complete five-course plan. A student who takes ARTH 111, ARTH 210, ARTH 212 and ARTH 348 has four Asian-art courses and **two** countable units.
- **The one-shared-course rule** (p. 64) can invalidate a plan for a student who also majors in History, Philosophy or Art History — and note that an **Art History major cannot use this minor to extend their art-history work**, since at most two ARTH units count; ARTH 111, which the Art History major requires (p. 61), may be shared under the carve-out, plus one further course. [D02]
- College rules: 50 percent of minor courses at Hanover; 2.00 minimum GPA in the minor including required cognates; formal declaration before graduation (pp. 11–12). Note that "A student may not elect a minor in the discipline in which he or she is majoring" (p. 12) is hard to apply to a minor with three disciplines — see note 5.

### notes_for_reviewer

1. **All three departments are compulsory, and the catalogue never says so.** With a two-per-department cap and a five-unit floor over 4 ARTH + 5 HIS + 8 PHI courses, the only admissible distributions are (2,2,1) and (2,2,2) — so no student can finish this minor without a course from each of Art History, History and Philosophy (p. 64). A planner that implements the cap but does not surface this will let a student build a four-course ARTH+PHI plan and discover the dead end late. **This is my top finding for this section.**
2. **Three of the seventeen courses have titles in this list that do not match the titles the catalogue uses elsewhere, and the mismatch is not cosmetic.** The minor writes "PHI 240: Philosophy and the Martial Arts", "PHI 242: Taoism and Cooking" and "PHI 244: Taoism and Zen Buddhism" (p. 64), while the Hanover Core Philosophical Perspectives list prints the same codes as "PHI 240 Philosophy and Tai Ji", "PHI 242 Daoism and Cooking" and "PHI 244 Daoism and Chan Buddhism" (p. 37) — Tai Ji for martial arts, Daoism for Taoism, Chan for Zen. These look like courses renamed in one place and not the other. A planner matching by title will fail on all three; worse, a student reading the minor's list and then searching the schedule for "Taoism and Zen Buddhism" may not find PHI 244 at all. **This needs reconciling against the Philosophy section.**
3. **Thirteen of the seventeen courses have no description in my assigned material.** All five HIS courses and all eight PHI courses are named by code and title only (p. 64): no prerequisites, no offering cycle, no unit value. Their Core designations I can recover from the Core course lists (pp. 32, 35, 37, 50), but nothing else. A planner cannot show a student whether PHI 322 or HIS 362 is taught in a given year, and **PHI 241 and PHI 322 appear in no Core course list at all**, so even that much is unavailable for two of them. Those thirteen must be reconciled against the History and Philosophy sections.
4. **The local double-counting rule is stricter than the college-wide rule** (one shared course, p. 64, versus up to two, p. 12) and its carve-out exempts any listed course that the student's major specifically requires (e.g. ARTH 111 for an Art History major, p. 61). [D02]
5. **Two title mismatches between the minor's list and the course descriptions.** The minor writes "ARTH 210: Arts and Cultures of China" while the description heading reads "ARTH 210 Arts & Culture of China" (pp. 62, 64), and "ARTH 348: Modern & Contemporary Chinese Art" against "ARTH 348 Modern and Contemporary Chinese Art" (pp. 63, 64). The codes match, so nothing is broken — but a planner that matches courses by title rather than code will fail on both.
6. **"A student may not elect a minor in the discipline in which he or she is majoring" (p. 12) is indeterminate for this program.** An Art History major, a History major and a Philosophy major each share one of the minor's three constituent disciplines. My reading is that the rule does not bar any of them, because Asian Studies is not the discipline of any of those majors, but a planner needs an explicit decision and the catalogue gives none.
7. **This is the only program in my six sections with no open or petition alternative.** "Selected from among the following" (p. 64) is a closed seventeen, with no Special Topics escape. That is a point in its favour for machine-checkability and should be preserved, not softened.
8. **Every valid plan satisfies the Core's CP Skills requirement**, because every plan contains at least one ARTH course and all four ARTH options carry CP (pp. 62–63). Worth showing the student.
9. **The faculty list — "Carrell, M. Wu, X. Wu, Yoon" (p. 64)** — spans departments, consistent with a cross-department minor holding no courses of its own.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| ARTH 111 | none printed | 1 unit (default, p.54) | 62 |
| ARTH 210 | Prerequisite: Sophomore standing or above. | 1 unit (default, p.54) | 62 |
| ARTH 212 | none printed | 1 unit (default, p.54) | 62 |
| ARTH 348 | none printed | 1 unit (default, p.54) | 63 |
| HIS 266 | none printed | 1 unit (default, p.54) | 129 |
| HIS 267 | none printed | 1 unit (default, p.54) | 130 |
| HIS 362 | none printed | 1 unit (default, p.54) | 131 |
| HIS 364 | Offered alternate years. | 1 unit (default, p.54) | 132 |
| HIS 367 | Offered alternate years. | 1 unit (default, p.54) | 132 |
| PHI 222 | none printed | 1 unit (default, p.54) | 149 |
| PHI 240 | no course entry in the 2026-27 catalogue | | |
| PHI 241 | no course entry in the 2026-27 catalogue | | |
| PHI 242 | no course entry in the 2026-27 catalogue | | |
| PHI 244 | Prerequisite: Sophomore standing or 100-level philosophy course. | 1 unit (default, p.54) | 149 |
| PHI 246 | Prerequisite: Sophomore standing or 100-level philosophy course. | 1 unit (default, p.54) | 150 |
| PHI 247 | no course entry in the 2026-27 catalogue | | |
| PHI 322 | no course entry in the 2026-27 catalogue | | |
