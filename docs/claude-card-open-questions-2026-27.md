# Open questions from Claude's catalogue cards, 2026-27 (checked Dec 21, 2026)

All 150 "Registrar must confirm" items in docs/claude-catalogue-cards-2026-27/ were checked against the catalogue text: 59 are answered by the catalogue, 24 were the card writer's guesses and are closed, 45 are questions only a department can answer, and 22 are places where the catalogue reads two ways. The answers are written into each card where the question was. Item numbers (Q001-Q150) match the cards.

## How this list is organised (Dec 21, 2026)

Agust asked for the department questions grouped by department, ready to send, and the Registrar questions grouped by kind and ordered by what they change. Every item is **assumed, awaiting answer**: the planner uses the working assumption until someone answers.

Consequence: **High** = the answer can change a program's units, the student's free electives or graduation timing, or whether a program can be done at all; **Medium** = it changes which courses fill a line, or their order; **Low** = it changes wording or a label, or adds an option, without changing any plan. "L" numbers are lines of data/2026-27/catalogue-2026-27.txt.

103 open items (105 first listed; 2 answered by the catalogue, see below): 70 for 26 departments, 33 for the Registrar in 6 categories. Some items repeat another (Q011 and C06 repeat D08, C17 repeats Q076, C18 repeats Q116, C28 repeats Q127, Q091 repeats Q089): ask each once.

**Independent review (Dec 21):** a reviewer given only the catalogue and this list checked all 105 items. 72 hold as written (some got sharper line numbers); 31 were fixed (11 only in the catalogue line cited; 20 in the assumption, the consequence line or the rating); 2 were answered by the catalogue and moved to the end. The review changed the working assumption of Q010, Q019, Q027, Q033, Q058, Q064, Q111, Q128, Q131 and Q148. Q111 (Latin repeats) and Q033 (EDU 241) now differ from what the planner does; Q027, Q058, Q128 and Q131 still need that check. They join the later engine round.

## Department questions, by department (70)

### Chemistry (2)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| C03 | Chemistry BA | CHE 372 as a 300-level elective: Claude's cards read "Eligible (exists via W2 list, not excluded)", ChatGPT's "Omitted from the eligible list; no standalone entry" | CHE 372 is not planned (no course entry); it counts if already taken. (L2189) | If CHE 372 runs and counts, Chemistry BA students gain an elective option. | Low |
| C04 | Chemistry BS | CHE 372 as the additional 300-level elective: Claude's cards read "Eligible", ChatGPT's "Omitted from the eligible list" | As C03. (L2189) | If CHE 372 runs and counts, Chemistry BS students gain an elective option. | Low |

### Computer Science (3)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| D05 | Computer Science | Confirm CS 461 (not CS 497, the comprehensive evaluation) is the culminating experience. | CS 461 is the culminating experience; CS 497 is also required. (L4143, L4290) | Changes only which course is labelled culminating; both are planned. | Low |
| Q001 | Computer Science | Does a course CS 335 exist or will it be offered, or is '327 or 335' a misprint? (Until answered, CS 327 satisfies the line either way.) | CS 335 is not offered; plan CS 327. (L4143) | If CS 335 exists, it is an alternative to CS 327; no plan change. | Low |
| Q004 | Computer Science | Which CS course does the degree audit record as the senior culminating experience (461, 497 or 471)? Both 461 and 497 are required, so plans are unchanged. | Both CS 461 and CS 497 are planned; the audit's label does not matter. (L4143) | Changes only the label in the degree audit; both courses are planned. | Low |

### Data Science (3)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| C06 | Data Science BA | DSCI 451 before DSCI 452: Claude's cards read "Defensible both: 451 is not a stated prerequisite; registrar question", ChatGPT's "Plan 451 then 452 for the Corporate Partners route" | As D08: DSCI 451 first. (L4371) | Same question as D08. | Medium |
| D08 | Data Science | Must DSCI 451 come before DSCI 452 ("Second part of a two-course sequence")? | DSCI 451 comes before DSCI 452. (L4363, L4371 ("Second part of a two-course sequence")) | If DSCI 451 is optional, a DSCI 452 student gains a free choice for that slot. | Medium |
| Q011 | Data Science | Reading A: DSCI 452 requires DSCI 451 first, so a 452 student uses the elective slot on 451 (still 13 courses). Reading B: the only stated prerequisite is instructor permission, so 451 is optional. | As D08: DSCI 451 first. (L4363, L4371) | Same question as D08. | Medium |

### Economics (2)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q015 | Economics | **Reading A is the catalogue's plain reading (Dec 21 recheck).** Reading A: "others" means ECO courses only, so a second statistics course such as PSY 217 cannot count. Reading B: the minor's explicit exclusion of MAT 217 implies that non-ECO courses could otherwise count as "others", so PSY 217 could count. | Reading A: "others" are ECO courses; PSY 217 does not count. (L4397-4398) | If PSY 217 counts as an 'other' ECO course, an Economics minor needs one fewer ECO course. | Medium |
| Q019 | Economics | The minor says "113 and 114 (by end of sophomore year)" (L4397). Is that course timing binding? (When to declare is answered by L543: any time before graduation.) | ECO 113 and 114 are finished by the end of the sophomore year (treated as binding); the minor itself may be declared any time before graduation (L543 answers that part). (L4397, L543) | If the course timing is only advice, a student may finish ECO 113 and 114 after the sophomore year and still earn the minor. | Medium |

### Education (9)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| C08 | Education Studies BA | Is EDU 330 blocked by its link to EDU 315: Claude's cards read "Structural contradiction: 330 must be taken with 315, which needs EPP admission; flag 330 as blocked", ChatGPT's "330 coordinates with 315 but lists no separate 315 enrollment; Studies majors are exempt from admission" | Education Studies majors can take EDU 330 with EDU 315 work (admission not required). (L4581-4582, L4663, L4807) | If EDU 330 is blocked, the Education Studies major cannot be completed as printed. | High |
| Q022 | Elementary Education | Which minors count as an "approved liberal arts area" for the Elementary Education major? (The minor is required unless the student has a second major or completes Teaching Diverse Learners.) | Any Hanover minor of 5-6 courses counts until the department names the approved areas; the plan reserves a minor's courses. (L4525, L4597, L9790-9791) | If only some minors are approved, an Elementary Education student may need a different 5-6 course minor. | High |
| Q024 | Elementary Education — K-6 Licensure Certification | Reading A (p.93): K-6 licensure also requires EDU 213 (printed as "MAT 213"). Reading B (p.91): only EDU 310, 456 and MAT 212 are required. | Reading A: K-6 licensure also needs EDU 213. (L4602) | If EDU 213 is not required, K-6 students gain a free unit. | High |
| Q027 | Secondary Education | The approved majors are listed at L9793-9796 (no Geology). Which listed major, if any, leads to the Earth/Space Science area, and is Social Studies reached through history? | Pairing per the approved-major list at L9793-9796: history leads to Historical Perspectives and Social Studies, political science to Government. No listed major leads to Earth/Space Science, so no Geology route to certification is planned until the department confirms one. (L4549-4550, L4610-4612, L9793-9796) | If a Geology (or other) major does lead to Earth/Space Science, the planner can offer that certification route; otherwise unchanged. | High |
| Q030 | All Grade (P-12) Education Certification | **PE/Health answered (Dec 21 recheck): Health and Movement Studies (p.194); Visual Arts still open.** Which major qualifies for each P-12 area: Art History or Art & Design for Visual Arts, and Health & Movement Studies or Kinesiology for PE/Health? | Visual Arts P-12: the Art and Design major qualifies, Art History does not. (L9793-9796) | If Art History qualifies for Visual Arts, those majors gain a certification route. | High |
| Q033 | Teaching Diverse Learners / Mild Interventions (P-12 Special Needs) | Is EDU 241 The Science of Reading the "science of reading" requirement for Secondary mild-interventions candidates, or are EDU 341 and EDU 440 also required? What does the literacy endorsement require? | Plan EDU 241 The Science of Reading for Secondary mild-interventions candidates; the department confirms whether EDU 341 and EDU 440 are also needed. (L4567, L4724, L4849, L4861) | If EDU 341 and EDU 440 are also required, Secondary mild-interventions plans need two more units; if EDU 241 is not the course, the line changes. | High |
| Q026 | Secondary Education | Which EDU 33X methods course does each certification area take, especially Psychology, Economics, Sociology, Government and Historical Perspectives? | The methods course follows the student's certification subject; the advisor confirms which. (p.92-93) | Each certification area would get one named methods course instead of a free choice. | Medium |
| Q031 | All Grade (P-12) Education Certification | Which EDU 33X secondary methods course does a Theatre Arts P-12 candidate take, since the catalogue lists methods courses for Art (332), World Languages (334) and PE/Health (336) but none for Theatre? | Theatre P-12 takes one EDU 33X methods course named by the department; until then the line is shown as open. (p.92-93) | A named Theatre methods course would replace the open line. | Medium |
| Q037 | Education Studies | How often does SAAC approve petitions to substitute other courses within an Education Studies theme, and can more than one course in a theme be replaced? | No SAAC substitutions; plan the listed theme courses. (L4673) | Petitions would add options; the listed courses still work. | Low |

### Engineering (2)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q041 | Engineering | Reading A: 11 additional units, and "those twelve" = the one-unit ENGR 315/321/... choice + the 11, so that choice may also be swapped. Reading B: the requirement is 12 (or the 4-unit swap pool is only the 11). Changes total units by one and what may be swapped. | Reading B: twelve additional units. (L4936-4939) | If eleven units are required (Reading A), Engineering BS plans need one unit fewer and gain a free unit, and the ENGR 315/321/... unit may also be swapped. | High |
| Q044 | Engineering | What is ENGR 325's first prerequisite, given that the catalogue lists no ENGR 305? | ENGR 325 needs ENGR 316 (ENGR 305 has no entry). (L5040) | If ENGR 305 exists and is required first, ENGR 325 moves later. | Medium |

### English (2)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q049 | English minor | Is ENG 461 Senior Seminar open to English minors, given that its description states no prerequisite? | ENG 461 is not open to English minors; it is not planned for one. (ENG 461 entry) | If ENG 461 is open to minors, it becomes an option for them. | Low |
| Q050 | English minor | How does a non-major get the "permission" to enrol in ENG 353, 354 or 356 (instructor or chair)? | ENG 353, 354, 356 need the instructor's permission for a non-major; the plan says so. (ENG entries) | Changes only who signs the permission. | Low |

### Environmental Science (2)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q057 | Environmental Science minor | May ENV special-topics or directed-study courses (ENV 260, 307, 360, 370) count as natural-science courses for the Environmental Science minor? | ENV special topics and directed studies do not count as natural-science courses. (L5427-5432) | If special topics or directed studies count, minors gain options. | Medium |
| Q058 | Environmental Science minor | Which majors count as "a natural science discipline" for the Environmental Science minor rule (e.g. is Psychology, Kinesiology or Mathematics one)? | Natural-science disciplines are Biology, Biochemistry, Chemistry, Geology, Physics, Astronomy (not Psychology, Kinesiology, Mathematics); a Biochemistry major uses neither BIO nor CHE courses for the minor. (L5407-5410, L5427-5432) | If Psychology, Kinesiology or Mathematics counts, those majors gain courses for the minor; if Biochemistry is not one, a Biochemistry major may use BIO or CHE courses. | Medium |

### Environmental Studies (2)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q059 | Environmental Studies minor | Which academic division is each of the 17 Environmental Studies electives in (in particular: are ENG and PHI different divisions, and where does BUSN 328 sit)? | "Two different academic divisions" means two of the college's divisions, not two departments. (L5520) | If divisions mean departments, more elective pairs satisfy the rule. | Medium |
| Q060 | Environmental Studies minor | Reading A: the cap counts electives the student actually uses for Core/CCR/ACE. Reading B: it counts any elective able to meet one, so at least one elective must carry no Core value. CCR/ACE-only courses count under both ("or"). | Reading B: at least one elective must carry no Core, CCR or ACE value. (L5543) | If the cap counts only courses actually used for the Core, more electives may also count for the Core. | Medium |

### French (1)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q070 | French minor | May a French minor take FRE 457 or FRE 471 and count it toward the minor? | FRE 457 and FRE 471 do not count toward the minor. (L5693, L5695) | If FRE 457 or 471 counts, French minors gain an option. | Low |

### Gender Studies (1)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| C22 | Gender Studies Minor | SAAC petition for the minor: Claude's cards read "Petition to SAAC is an open route for minor courses (line 5)", ChatGPT's "Petition sentence sits under the major; no automatic minor substitutions" | No SAAC substitutions for the Gender Studies minor. (L5709-5712) | Petitions would add options for the minor. | Low |

### Geology (3)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| C09 | Geology BA | Which courses fill 'a 16X': Claude's cards read "Only GEO 167 or GEO 168; GEO 160 goes to the additional-course pool", ChatGPT's "16X is a numeric family whose entries are GEO 160 (special topics), 167 and 168" | "A 16X" is GEO 167 or GEO 168 only. (L5757, L5772) | If GEO 160 counts as a 16X, Geology BA students gain an entry course. | Medium |
| C10 | Geology BS | Which courses fill 'one 16X course': Claude's cards read "Only GEO 167 or GEO 168; GEO 160 goes to the additional-course pool", ChatGPT's "16X is a numeric family whose entries are GEO 160 (special topics), 167 and 168" | As C09. (L5765) | Same question for the Geology BS. | Medium |
| C23 | Geology Minor | Which courses count as "a 16X": Claude's cards read "16X = GEO 167 or GEO 168 only; GEO 160 Special Topics counts among the five others", ChatGPT's "16X is a numeric family: GEO 160, 167, 168; older GEO 161/162/163 named elsewhere get no automatic equivalency" | As C09. (L5770) | Same question for the Geology minor. | Medium |

### German (11)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| C11 | German BA | Does GER 322 count as a course 'in German': Claude's cards read "Sub-reading (i), most defensible: counts toward the German minimum (papers in German)", ChatGPT's "Taught in English and not on the English list, so it needs a petition as an English course" | GER 322 does not count as a course in German. (L6024-6025) | If GER 322 counts in German, German BA students gain an in-German course. | Medium |
| C13 | German BA | Do bilingual GER 241 and GER 341 count 'in German': Claude's cards read "Listed in the in-German pool without condition", ChatGPT's "Open registrar question: in-German minimum or the English allowance" | GER 241 and GER 341 do not count toward the in-German minimum. (L5980, L6046) | If bilingual GER 241 and 341 count in German, German BA students keep them in the in-German pool. | Medium |
| C14 | German Studies BA | Does GER 322 count as a course 'in German': Claude's cards read "Sub-reading (i), most defensible: counts toward the German minimum (papers in German)", ChatGPT's "Taught in English and not on the English list, so it needs a petition as an English course" | As C11. (L6024-6025) | Same for German Studies BA. | Medium |
| C16 | German Studies BA | Do bilingual GER 241 and GER 341 count 'in German': Claude's cards read "Listed in the in-German pool without condition", ChatGPT's "Open registrar question: in-German minimum or the English allowance" | As C13. (L5980, L6046) | Same for German Studies BA. | Medium |
| C24 | German Minor | GER 322 in German or in English: Claude's cards read "GER 322 counted in the in-German pool (German minor: judged most defensible; German Studies: unresolved, flagged)", ChatGPT's "GER 322 is taught in English and is not on the English list, so it needs a petition as an English course" | GER 322 does not count in German for the German minor. (L6024-6025) | Same for the German minor. | Medium |
| C25 | German Minor | Bilingual GER 241 and GER 341: Claude's cards read "Counted in the in-German pool without comment", ChatGPT's "Registrar question: may bilingual courses count toward the in-German minimum?" | As C13, for the German minor. (L5980, L6046) | Same for the German minor. | Medium |
| C26 | German Studies Minor | GER 322 in German or in English: Claude's cards read "GER 322 counted in the in-German pool (German minor: judged most defensible; German Studies: unresolved, flagged)", ChatGPT's "GER 322 is taught in English and is not on the English list, so it needs a petition as an English course" | As C24, for the German Studies minor. (L6024-6025) | Same for the German Studies minor. | Medium |
| C27 | German Studies Minor | Bilingual GER 241 and GER 341: Claude's cards read "Counted in the in-German pool without comment", ChatGPT's "Registrar question: may bilingual courses count toward the in-German minimum?" | As C25, for the German Studies minor. (L5980, L6046) | Same for the German Studies minor. | Medium |
| G22 | German Studies | Does a 400-level course count toward "at least 2 at the 300-level"? | A 400-level GER course does not count toward "at least 2 at the 300-level". (L5929) | If 400-level courses count, German Studies students meet the 300-level rule more easily. | Medium |
| C12 | German BA | Can GER 457 be planned as the culminating course: Claude's cards read "GER 457 has no course entry; do not offer it, show GER 471 only", ChatGPT's "GER 457 is authorized by the program text despite the missing entry" | GER 457 is not planned (no entry); GER 471 is. (L5911-5929) | If GER 457 runs, it is a second culminating option for the German BA. | Low |
| C15 | German Studies BA | Can GER 457 be planned as the culminating course: Claude's cards read "GER 457 has no course entry; do not offer it, show GER 471 only", ChatGPT's "GER 457 is authorized by the program text despite the missing entry" | As C12. (L5911-5929) | Same for German Studies BA. | Low |

### Health and Movement Studies (3)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q078 | Health and Movement Studies | Either the leading 'KIP 161;' is a duplicate (6 courses, matches total) or the minor needs KIP 161 and KIP 327 (7 courses, contradicts total). | The minor needs KIP 161 and KIP 327 (7 courses). (L6248) | If KIP 161 is a duplicate, the minor is six courses, one fewer than assumed. | High |
| C17 | Health and Movement Studies BA | 'Any two of the following': may both come from one item: Claude's cards read "Reading 2 (low confidence): two 300-level KIP or two 300-level HMS allowed; registrar question Q076", ChatGPT's "Two distinct items: at most one extra KIP and one extra HMS" | As Q076. (L6240) | Same question as Q076. | Medium |
| Q076 | Health and Movement Studies | Unclear whether two courses from one item (e.g. two 300-level KIP) are allowed. Reuse of a course already counted elsewhere is ruled out by the total of 12. | The two courses come from two different items. (L6240) | If both may come from one item, two 300-level KIP courses would fill the line. | Medium |

### History (3)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| G11 | Elementary Education | Is HIS 227 (named in the U.S. history list) offered? It has no entry in the History section. | HIS 227 is not offered; the plan takes another course from the U.S. history list. (L4593 (no HIS 227 entry)) | If HIS 227 runs, Elementary Education students gain an option. | Low |
| G42 | History; Medieval and Renaissance Studies | Is HIS 327 (listed, no description) offered? | HIS 327 is not planned (no description); it counts if already taken. (L1636, L5913) | If HIS 327 runs, German and MRS students gain an option. | Low |
| Q083 | History | Can a History minor (not a major) enrol in HIS 471 Senior Thesis? | HIS 471 is not planned for a History minor. (HIS 471 entry) | If minors may take HIS 471, it becomes an option for them. | Low |

### International Studies (4)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q087 | International Studies | Which ECO courses count as 'a course with an emphasis in international economics' (for example ECO 333, ECO 337)? (ECO 114 is a stated prerequisite of ECO 333, so the order is settled for that course.) | The international economics course is ECO 333 or ECO 337. (L6666) | If other ECO courses count, students gain options for the economics line. | Medium |
| Q088 | International Studies | Is 'an area studies course' the Anthropology geographical area list (ANTH 223, 233, 238, 242, 243), or a wider set? | "An area studies course" is from the Anthropology area list. (L2622, L6667) | If the set is wider, students gain area studies options. | Medium |
| Q089 | International Studies | Does the department keep lists of approved focus courses, or does it approve each student's four courses one by one? | Each student's four focus courses are approved one by one; the plan shows four open lines. (L6666-6670) | Approved lists would replace the four open focus lines with named courses. | Medium |
| Q091 | International Studies | Does International Studies keep approved lists of courses for regional or topical focuses, or is each student's four-course focus approved one by one? | As Q089. (L6666-6670) | Same question as Q089. | Medium |

### Kinesiology (2)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q107 | Kinesiology and Integrative Physiology — Bachelor of Science | Which course is the KIP Bachelor of Science senior culminating experience (KIP 462, KIP 471 or another)? | KIP 462 is the BS culminating experience. (L6724) | If the culminating course is not KIP 462, a KIP BS plan may need another course. | Medium |
| Q108 | Kinesiology and Integrative Physiology | Reading 1: the fifth minor unit must be KIP (the bare numbers in the line carry the KIP prefix). Reading 2: any unit at 200 or above (or KIP/HMS) qualifies, since no prefix is stated. Department must say which. | The fifth minor unit is a KIP course at 200 or above. (L6732) | If any 200-level unit counts, KIP minors gain options outside KIP. | Medium |

### Medieval-Renaissance Studies (4)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| C28 | Medieval Renaissance Studies Minor | Does the SAAC petition route reach the minor's 'three others': Claude's cards read "[Q127] Catalogue reads two ways: petition sentence says 'students' but sits inside the major paragraph; registrar must confirm", ChatGPT's "Petition encouragement belongs to the major; no automatic minor substitution" | As Q127. (L7097-7102) | Same question as Q127. | High |
| Q125 | Medieval-Renaissance Studies | Which courses are on the 'list below' for the MRS major's five other courses, and can unused courses from the named lists count there? (The catalogue prints no such list.) | The MRS major's five others are courses the department approves; the plan shows five open lines. (L7098) | A list would replace five open lines with named courses; unused named-list courses might count. | High |
| Q127 | Medieval-Renaissance Studies minor | The petition sentence says 'students', but it sits inside the major paragraph, before the major's total. The minor depends on the same missing list, so if minors cannot petition, they may have no way to fill 3 of their 5 courses. | Minors may not petition SAAC; the three others are courses the department approves. (L7097-7102) | If minors may petition, they gain a way to fill three of their five courses. | High |
| Q126 | Medieval-Renaissance Studies minor | Can MRS 471 be one of the minor's "three others"? (The list it refers to is missing.) | MRS 471 is not one of the minor's "three others". (L7104) | If MRS 471 counts, a minor can use the thesis for one of its three others. | Medium |

### Music (2)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q128 | Music | The listed lines add up to 10 courses (121,122,221,231,232,233,471 plus three others), but the printed total is 11. MUS 499 has no unit value. One reading: the major is 10 courses plus MUS 499. The other: an 11th course or unit is required. | Eleven course units without MUS 499 (a fourth "other" is planned), and MUS 499 as a separate requirement with no unit value. (L7127-7129, L7244) | If MUS 499 counts as the 11th unit, Music students need one course fewer and gain a free unit. | High |
| Q131 | Music | Must a Senior Recital (MUS 471) student file anything with the Duggan Library under the Senior Thesis rules? | A Senior Recital (MUS 471, titled Senior Thesis) student follows the Senior Thesis rules: application to the Registrar by the drop/add deadline and a copy or record filed with the Duggan Library before commencement. (L352, L7242, L9426, L9430) | If no filing is needed, the step is dropped; the diploma depends on it (L9430), so the plan names it until the department answers. | Medium |

### Nursing (1)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q136 | Nursing | Are 'BIOL 201' and 'BIOL 211' in the Nursing cognates Ivy Tech courses? The Hanover Biology listing has no BIO 201 or BIO 211. If they are Ivy Tech courses, do they count inside the 15 units? | BIOL 201 and BIOL 211 are Ivy Tech courses; at Hanover the plan uses CHE 161. (L7336) | If BIOL 201 or 211 count inside the 15 units, Nursing students gain an Ivy Tech option. | Medium |

### Social Justice Leadership (1)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q141 | Social Justice Leadership (the Social Justice Leadership Program, SJLP) | Can any student apply to the Social Justice Leadership Program, or only students named Social Justice Leadership Scholars? | Only students named Social Justice Leadership Scholars may take the program; the plan says to confirm. (L8210, L8223) | If any student may apply, the planner can offer the certificate without a warning. | High |

### Spanish (2)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| C29 | Spanish BA | Does SPA 229 (Off-Campus Spanish Conversation and Culture) fill the "227 or 228" line? The Core list gives SPA 227 the same title (p.41 vs p.169). | SPA 229 does not fill the "227 or 228" line. (L1942, L8455, L8496) | If SPA 229 fills '227 or 228', Spanish majors gain an off-campus option. | Medium |
| C30 | Spanish BA | SPA 229 prerequisite "SPA 219 or placement above 219 and permission of the instructor": is permission needed after SPA 219 too? | SPA 229 needs the instructor's permission after SPA 219 too. (L8498) | Changes only whether permission is needed after SPA 219. | Low |

### Sports Management (1)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q142 | Sports Management | Which course is the Sports Management culminating experience, SMGT 412 or SMGT 357? Both are required anyway, so the plan does not change. | Both SMGT 412 and SMGT 357 are planned. (L8607) | Changes only the label; both courses are planned. | Low |

### Sustainability Studies (1)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| D25 | Sustainability Studies | Is the Geomorphology endpoint GEO 335 (printed 334 in the sequences, 336 in the electives)? | The Geomorphology course is GEO 335 (the only one with an entry). (L5858; L5533, L8691) | Changes only which code is planned for Geomorphology. | Low |

### Theological Studies (2)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q146 | Theological Studies | The major sentence (9 courses, 412 as culminating experience) leaves THS 471 out, but the course entry says THS 471 is required of majors. Reading 1: 9 courses with 471 optional. Reading 2: 471 is required too. | THS 471 is required of majors. (L9167) | If THS 471 is optional, majors gain a free choice among the four others (the planner now requires it). | Medium |
| Q145 | Theological Studies | Does THS 322 exist, and if not, does THS 321 count for the ethics area? The plan is unaffected because five other ethics courses are listed. | THS 322 is not offered; THS 321 does not count for ethics. (L8932) | If THS 322 runs or THS 321 counts, students gain an ethics option. | Low |

### World Religions (1)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q150 | World Religions | Does 'ANTH 232: Native North American Cultures' on the World Religions list mean ANTH 233? The Anthropology listing has no ANTH 232. The plan is unaffected because 21 other courses are listed. | ANTH 232 is not planned; ANTH 233 counts only once the department confirms. (L9185) | If ANTH 232 means ANTH 233, World Religions minors gain an option. | Low |

## Registrar questions, by category (33)

Categories are ordered by their highest consequence; questions by consequence within each.

### Unit values and half-unit courses (14)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| C01 | Anthropology BA | half-unit ANTH courses in the 10-course total: Claude's cards read "Total counts courses: ANTH 307/309 (0.5) each fill one of the ten; registrar to confirm; plan assumes 10.0 units", ChatGPT's "Use actual earned units; implies the ten must reach 10 units" | ANTH 307/309 do not fill one of the ten; the ten must reach 10 units. (L2623, L2697) | If half-unit ANTH courses fill one of the ten, the major can be under 10 units. | High |
| C02 | Art History BA | whether a 0.5-unit ARTD course (307, 402) satisfies the one ARTD course: Claude's cards read "Yes as written (major could be 8.5 units); registrar to confirm", ChatGPT's "No: one full ARTD unit needed; 402 or 307 alone is 0.5" | ARTD 307 or 402 alone does not satisfy the one ARTD course. (L2986, L2937) | If ARTD 307/402 fills the ARTD line, Art History can be 8.5 units. | High |
| C18 | Mathematics BA | MAT 307 (0.50 unit) as one of the 'two others': Claude's cards read "Registrar question [Q116]: catalogue reads two ways (counts as a course, major = 10.75; or only half a slot).", ChatGPT's "Meet the 12.25 total as well as the slot count; add fractional choices as needed (unit reading, settled)." | As Q116. (L6929-6933) | Same question as Q116; ask once. | High |
| C19 | Anthropology Minor | Can a half-unit ANTH course (307, 309) fill one of the five: Claude's cards read "Yes as written: 'Total of 5 minor courses' counts courses, so the minor can be 4.5 units (registrar to confirm)", ChatGPT's "Use actual earned units: five full units needed, half-unit courses count only at their unit value" | ANTH 307/309 do not fill one of the minor's five. (L2627, L2697) | If half-unit ANTH courses fill one of five, the minor can be 4.5 units. | High |
| C20 | Art Minor | Can ARTD 402 (0.5 unit) be one of the two art electives: Claude's cards read "Yes as written (only 307 is barred), making a 4.5-unit minor; registrar to confirm", ChatGPT's "No: ARTD 402 alone is short of a full elective; fractional entries do not yield one unit" | ARTD 402 does not fill an art elective. (L2802, L2937) | If ARTD 402 fills an elective, the Art minor can be 4.5 units. | High |
| Q052 | Environmental Science, Environmental Geology | ENV 496: the totals imply 0.25 unit, but its entry states none (p.54 default is 1). Confirm 0.25. | ENV 496 is 0.25 unit. (L5443-5444, L5505, L2591) | If ENV 496 is 1 unit, Environmental Geology students lose 0.75 free unit. | High |
| Q072 | Geology BA and BS | GEO 496: the totals imply 0.25 unit, but its entry states none. Confirm 0.25. | GEO 496 is 0.25 unit. (L5757-5761 (Total of 8.25)) | If GEO 496 is 1 unit, Geology students lose 0.75 free unit. | High |
| Q077 | Health and Movement Studies | Does a 0.50-unit Directed Study (HMS 307 or KIP 307) count as one of the 12 major courses? | A 0.50-unit HMS 307 or KIP 307 does not count as one of the 12 courses. (L6239-6241, L6259, L6767) | If a 0.50-unit Directed Study fills one of the 12, the major can be half a unit lighter. | High |
| Q081 | History | Does a 0.50-unit HIS 307 Directed Study count as one of the nine History major courses? | HIS 307 (0.50) does not count as one of the nine History courses. (L6310, L6508) | If HIS 307 fills one of the nine, the History major can be 8.5 units. | High |
| Q084 | History | Does a 0.50-unit HIS 307 Directed Study count as one of the five History minor courses? | HIS 307 does not count as one of the five minor courses. (L6313, L6508) | If HIS 307 fills one of five, the History minor can be 4.5 units. | High |
| Q110 | Latin | What unit value does LAT 499 carry, and when is it taken? Is LAT 499 really CLA 499 (L3897, the only comprehensive evaluation entry)? (Listed items sum to 8.5 units because CLA 401 is 0.50 unit, so 9.5 only reconciles if it is 1 unit.) | LAT 499 is 1 unit, taken in Year 4. (L6855-6858, L3891-3893, L3897, L2591) | If LAT 499 is not 1 unit (it may be CLA 499, whose entry states no unit), the Latin total of 9.5 and the free units change. | High |
| Q114 | Latin minor | LAT 307 is 0.50 unit (p.54). Does it fill one of the minor's "four courses" (3.5 units), or does the minor need 4.0 units? | LAT 307 (0.50 unit) does not fill one of the minor's four courses; the minor needs four full units. (L6861-6863, L2597) | If LAT 307 fills a course, a Latin minor can be 3.5 units and the student gains half a free unit. | High |
| Q116 | Mathematics | Reading 1: "two others" counts courses, so 0.50-unit MAT 307 fills one (major = 10.75 units). Reading 2: the 11.25 total requires the two others to add 2.00 units, so MAT 307 fills only half a slot. | Reading 2: MAT 307 fills only half a slot; the two others add 2.00 units. (L6927-6933, L7081) | If MAT 307 fills a whole slot, the Mathematics major can be 10.75 units. | High |
| Q120 | Mathematics minor | MAT 307 is 0.50 unit (p.140). Does it fill one of the "three others" (4.5 units), or does the minor need 5.0 units? | MAT 307 (0.50 unit) does not fill one of the "three others"; the minor needs 5.0 units. (L6938-6940, L7032) | If MAT 307 fills a course, the minor can be 4.5 units; half a unit is freed. | High |

### Transfer, placement and AP credit (2)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q119 | Mathematics | If a student is placed into MAT 122 and does not earn bypass credit for 121, does the major still need a replacement unit, and which course? | A student placed into MAT 122 without bypass credit still needs the unit: one more MAT course at 200 or above. (L6927, L6958-6960) | If no replacement unit is needed, a student placed into MAT 122 gains a free unit. | High |
| Q139 | Nursing | Does the Ivy Tech ASN transfer as one 8.75-unit block, or is a Hanover unit value assigned to each NSGA course? | The ASN counts as one 8.75-unit block. (L7360) | If the ASN is credited course by course, Nursing totals and free units change. | High |

### Programs, declarations and timing (3)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q010 | Creative Writing | Reading A: an English major may take the Creative Writing minor, because creative writing is listed as its own minor discipline. Reading B: an English major on the Creative Writing track is majoring in that discipline, so the minor is barred. | Treated as barred until the Registrar answers (an English major on the Creative Writing track majors in that discipline). If allowed, the minor shares at most one course with the major, so it needs four courses of its own. (L542, L4317-4318, L5145-5147) | If the pair is allowed, an English Creative Writing student can add the minor with four courses of its own; the planner offers it instead of refusing. | High |
| Q143 | Sustainability Studies | Can students declare the Sustainability Studies major in 2026-27? It is missing from the p.9 list of majors. | Sustainability Studies can be declared; the plan says to confirm with the Registrar. (L274-279, L396-436, L5414, L8648) | If Sustainability Studies cannot be declared, the planner must stop offering the major. | High |
| Q064 | First-Year Experience (FY 101) | FY 101 "must be taken in the first semester after matriculation" (L5571). Is it offered in Winter Term for students who enter mid-year? | FY 101 goes in the student's first term (Winter for a Winter starter); the plan flags it if Winter has no section. College-level transfer students are exempt. (L5571-5573, L1305) | If FY 101 has no Winter section, a Winter starter takes it the next Fall and the plan carries a warning. | Medium |

### Repeated courses (5)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q111 | Latin | Reading 1: a repeat of LAT 321 or 324 earns new credit and counts as another of the four. Reading 2: the college repeat rule caps all attempts at one unit, so it counts once. | A repeat of LAT 321 or 324 counts once. The fourth 300-level course is LAT 360 Special Topics or LAT 370 Directed Study (one unit); a repeat is only a fallback. (L698-699, L6855, L6901, L6906, L6910, L6912, L2597) | If a repeat counts, the student need not rely on LAT 360 or 370 being offered; the major stays 9.5 units either way. | High |
| G10 | Classics, Language and Literature | Does a repeated GRE 323/324 or LAT 321/324 fill both "Two 300-level courses"? | A repeated GRE 323/324 or LAT 321/324 fills only one of the "Two 300-level courses". (L3745-3748; college repeat rule) | If a repeat counts twice, a Classics student needs one fewer different 300-level course. | Medium |
| Q069 | French (major) | Department rule says a second FRE 227 earns credit; college rule says repeats count one unit in total. The catalogue does not say which wins. | A second FRE 227 counts once. (L5596, L5635, L698-699) | If a second FRE 227 counts, French majors gain a course option and possibly a free unit. | Medium |
| Q073 | Greek | Department says GRE 323/324 can be repeated for credit; college rule caps all attempts at one unit. The catalogue does not say whether a second topic counts again toward the five. | A second GRE 323/324 topic counts once. (L6127; college repeat rule) | If a second GRE 323/324 topic counts, Greek students gain a course option. | Medium |
| Q117 | Mathematics | Reading 1: MAT 461 may be repeated for credit, so a second 461 counts as one of the two others. Reading 2: the college cap of one unit for all attempts (or "others" meaning other course numbers) means it does not. | A second MAT 461 does not count as one of the two others. (L6928, L7075) | If a second MAT 461 counts, Mathematics majors gain an option for the two others. | Medium |

### Cross-listed courses and codes (6)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| C05 | Computer Science BS | GEO cognate pair with codes not in the catalogue: Claude's cards read "Printed GEO codes are stale; current equivalents GEO 167/168, 225, 321, 324, 335", ChatGPT's "Keep printed codes; prior-credit bars do not confer new codes; registrar question" | The printed GEO codes are kept; the plan uses another cognate pair unless Geology was already taken. (L4151, L5804) | If the printed GEO codes map to current courses, Computer Science BS students gain a Geology cognate route. | Medium |
| C21 | English Minor | ENG 251 taken as COM 251: Claude's cards read "Whether ENG 251 taken as COM 251 counts is not stated", ChatGPT's "ENG 251 (= COM 251) is in the pool" | ENG 251 taken as COM 251 counts. (L5281) | If COM 251 does not count, an English minor who took it needs another ENG course. | Medium |
| Q043 | Engineering | Does ENGR 263 count toward the BS additional units when a student registers for it under its CS 263 or PHI 263 code? (ENGR 101 counting is a writer's guess: no words exclude it.) | ENGR 263 counts when registered as CS 263 or PHI 263. (L4217, L4938, L4989-4995) | If CS 263 or PHI 263 does not count, an Engineering BS student needs another course. | Medium |
| Q080 | History | If a student took a cross-listed course under its CLA code (e.g. CLA 251), does it count as one of the nine History courses? | A CLA-coded cross-listed course (CLA 251) counts as a History course; plan it under HIS. (L3835, L6310, L6459) | If a CLA-coded course does not count, a History major who took it needs another History course. | Medium |
| Q140 | Political Science | For a cross-listed course (PLS 235 = PHI 338, PLS 236 = PHI 236), does the degree audit count a registration under the other prefix? | PHI 338 or PHI 236 counts as PLS 235 or PLS 236; the plan registers the course under its PLS code. (L2275, L7563 ("Identical to")) | If a PHI registration does not count, a Political Science major needs another course. | Medium |
| Q147 | Theological Studies minor | Does a SOC 235 or SOC 236 registration count as one of "five courses in the department"? | SOC 235 or SOC 236 counts as one of the five THS courses; the plan registers it as THS. (L8129, L8928, L9084) | If a SOC registration does not count, a THS minor needs another course. | Medium |

### GPA and grading (3)

| # | Program | Question | Working assumption, assumed, awaiting answer (catalogue line) | What changes if the answer differs | Consequence |
|---|---|---|---|---|---|
| Q098 | Journalism | Registrar: for the Journalism minor GPA, which courses count as "courses in the department of the minor" (only the five minor courses, or all COM and ENG courses)? | Journalism minor GPA: every COM and ENG course counts. (L543-545, L6705-6710) | Changes only which grades count in the minor GPA; the planner does not compute grades. | Low |
| Q100 | Journalism | Registrar: for a Journalism minor, does the pass-fail ban cover all COM and ENG courses, or only the courses used for the minor? | The pass-fail ban covers every COM and ENG course. (L694-696) | If the ban is narrower, some COM or ENG courses may be taken pass-fail; no plan change. | Low |
| Q148 | World Religions | For the World Religions minor, which courses go into the 2.00 minor GPA: only the five counted courses, every THS course, or every course in the contributing departments? | Use the same reading as Q098, the broadest set of grades: the World Religions minor GPA includes every THS course (the minor is listed as "theological studies and world religions"). (L540, L543-545, L9180) | Changes only which grades count; no plan change. | Low |

## Answered by the catalogue (independent review, Dec 21)

These were on the lists above until a reviewer, given only the catalogue, found the answer in it. They are kept here as a record.

| # | Program | Answer |
|---|---|---|
| C07 | Education Secondary BA | Answered by L4546: 5-12 certification requires PSY 244 ("certification requirements, including PSY 111, PSY 244"). Planner: certification students take PSY 244. |
| Q056 | Environmental Science minor | Answered by L5428: "take at least four other courses", so four is a floor. The minimum plan stays 5.5 units (ENV 401 is 0.25 unit, L5490). |

## Record: the lists as first written

The sections below are the record the lists above were built from: the recheck after ChatGPT's check, the working assumptions with what the planner does today, and the original tables by source. Item numbers match the cards.

### After ChatGPT's check of the 230 corrections (Dec 21, 2026)

Every open item in this section is **assumed, awaiting answer**: see Working assumptions below.

ChatGPT checked all 230 tagged corrections: 190 CORRECT, 8 WRONG, 32 UNSUPPORTED. Claude rechecked the 40 against the catalogue; each change is tagged [V-<tag>] in the card. Answered or settled by that recheck: Q013, Q028, Q029, Q034, Q074, Q093, Q105, and the PE/Health half of Q030 (marked in the tables below). Newly open:

| # | Program | Question | Changes the plan |
|---|---|---|---|
| Q114 | Latin minor | LAT 307 is 0.50 unit (p.54). Does it fill one of the minor's "four courses" (3.5 units), or does the minor need 4.0 units? | YES (units) |
| Q120 | Mathematics minor | MAT 307 is 0.50 unit (p.140). Does it fill one of the "three others" (4.5 units), or does the minor need 5.0 units? | YES (units) |
| Q140 | Political Science | For a cross-listed course (PLS 235 = PHI 338, PLS 236 = PHI 236), does the degree audit count a registration under the other prefix? | NO (planner counts either) |
| Q147 | Theological Studies minor | Does a SOC 235 or SOC 236 registration count as one of "five courses in the department"? | NO (planner counts either) |
| Q052 | Environmental Science, Environmental Geology | ENV 496: the totals imply 0.25 unit, but its entry states none (p.54 default is 1). Confirm 0.25. | NO |
| Q072 | Geology BA and BS | GEO 496: the totals imply 0.25 unit, but its entry states none. Confirm 0.25. | NO |
| G10 | Classics, Language and Literature | Does a repeated GRE 323/324 or LAT 321/324 fill both "Two 300-level courses"? | NO (choices only) |
| G11 | Elementary Education | Is HIS 227 (named in the U.S. history list) offered? It has no entry in the History section. | NO |
| G22 | German Studies | Does a 400-level course count toward "at least 2 at the 300-level"? | NO |
| G42 | German, German Studies | Is HIS 327 (listed, no description) offered? | NO |
| D25 | Sustainability Studies | Is the Geomorphology endpoint GEO 335 (printed 334 in the sequences, 336 in the electives)? | NO |
| Q126 | Medieval-Renaissance Studies minor | Can MRS 471 be one of the minor's "three others"? (The list it refers to is missing.) | NO |
| Q131 | Music | Must a Senior Recital (MUS 471) student file anything with the Duggan Library under the Senior Thesis rules? | NO |
| D05 | Computer Science | Confirm CS 461 (not CS 497, the comprehensive evaluation) is the culminating experience. | NO |
| D08 | Data Science | Must DSCI 451 come before DSCI 452 ("Second part of a two-course sequence")? | YES (order) |

### Working assumptions until answered (Dec 21, 2026)

Agust (Dec 21, 2026): every open question gets a working assumption: the reading the planner uses for now. Each item stays on the question list, **assumed, awaiting answer**, until the department or the Registrar answers. Where the catalogue reads two ways, the assumption is the reading least likely to leave a requirement unmet. "L" numbers are lines of data/2026-27/catalogue-2026-27.txt.

Open items: 105 (15 new after ChatGPT's check, 41 department, 19 Registrar, 30 where the two answer keys differ). Answered and not listed here: Q013, Q028, Q029, Q034, Q074, Q093, Q105.

"Planner today" was checked on PR #91 (f9c9bb3) from the program data and test plans. 18 assumptions differ from what the planner does: Q026, Q049, Q059, Q064, Q141, Q010, Q041, Q060, Q076, Q078, Q146, C13, C16, C17, C24, C25, C26, C27. They go into a later engine round. Items marked "Not checked" still need that check; "Not modelled" means the planner does not track the rule (grades, pass-fail).

#### New after ChatGPT's check (15)

| # | Working assumption (assumed, awaiting answer) | Catalogue | Why this reading | Planner today |
|---|---|---|---|---|
| Q114 | LAT 307 (0.50 unit) does not fill one of the minor's four courses; the minor needs four full units. | L6861, L6894 | A half unit could leave the minor short if the audit counts units. | Same: department lists leave out courses under 1 unit (engine/optimize.py:432). |
| Q120 | MAT 307 (0.50 unit) does not fill one of the "three others"; the minor needs 5.0 units. | L7032 | Same reason as Q114. | Same: as Q114. |
| Q140 | PHI 338 or PHI 236 counts as PLS 235 or PLS 236; the plan registers the course under its PLS code. | L2275, L7563 ("Identical to") | The catalogue calls them the same course; the PLS code removes any doubt. | Same: counts either code (cross-listed.json). |
| Q147 | SOC 235 or SOC 236 counts as one of the five THS courses; the plan registers it as THS. | L8706, L9084 | As Q140. | Same: counts either code. |
| Q052 | ENV 496 is 0.25 unit. | p.109 track totals (7.25 Geology courses) | Only 0.25 makes the printed total add up; an exam carries no class time. | Same: unit-overrides.json. |
| Q072 | GEO 496 is 0.25 unit. | L5757-5761 (Total of 8.25) | As Q052. | Same: unit-overrides.json. |
| G10 | A repeated GRE 323/324 or LAT 321/324 fills only one of the "Two 300-level courses". | L3745-3748; college repeat rule | Two different 300-level courses exist, so no repeat is needed; counting a repeat could fail the audit. | Same: a course fills a line once (engine/optimize.py:465). |
| G11 | HIS 227 is not offered; the plan takes another course from the U.S. history list. | L4593 (no HIS 227 entry) | A course with no entry may not run. | Same: used only if nothing else fits. |
| G22 | A 400-level GER course does not count toward "at least 2 at the 300-level". | L5929 | Read as printed: 300-level. | Same: exactly-300 rule in the slot. |
| G42 | HIS 327 is not planned (no description); it counts if already taken. | L1636, L5913 | A course with no entry may not run. | Same: no catalogue entry, used only if needed. |
| D25 | The Geomorphology course is GEO 335 (the only one with an entry). | L5858; L5533, L8691 | Plan the course that exists. | Same in effect: GEO 334 has no entry and is used only if needed. |
| Q126 | MRS 471 is not one of the minor's "three others". | L7104 | Counting the thesis could leave the minor a course short. | Same in effect: the three are planned as unnamed courses from the department's list. |
| Q131 | A Senior Recital student files nothing with the library; the plan is unchanged. | L7242 | No plan change either way. | Same. |
| D05 | CS 461 is the culminating experience; CS 497 is also required. | L4143, L4290 | Both are planned, so nothing can be missed. | Same: both required. |
| D08 | DSCI 451 comes before DSCI 452. | L4363, L4371 ("Second part of a two-course sequence") | Taking 451 first can't hurt; skipping it might. | Same: prerequisites.json plans 451 first. |

#### Department questions (41)

| # | Working assumption (assumed, awaiting answer) | Catalogue | Why this reading | Planner today |
|---|---|---|---|---|
| Q001 | CS 335 is not offered; plan CS 327. | L4143 | Only CS 327 has an entry. | Same. |
| Q004 | Both CS 461 and CS 497 are planned; the audit's label does not matter. | L4143 | Both are required. | Same. |
| Q022 | Any Hanover minor of 5-6 courses counts until the department names the approved areas; the plan reserves a minor's courses. | L4597 | Reserving the room means no shortfall later. | Same: MINOR 901 lines reserve the units (how many not checked against 6). |
| Q026 | The methods course follows the student's certification subject; the advisor confirms which. | p.92-93 | A wrong methods course does not count. | Differs: the planner lets any EDU 332-338 fill the line. |
| Q027 | Claude's pairing of majors with certification areas (p.93) stands; the advisor confirms. | L4550 | No list is printed; the pairing follows the subject names. | Not checked |
| Q030 | Visual Arts P-12: the Art and Design major qualifies, Art History does not. | p.92-93 | Studio work is what a visual arts teacher teaches. | Not checked |
| Q031 | Theatre P-12 takes one EDU 33X methods course named by the department; until then the line is shown as open. | p.92-93 | No theatre methods course is printed. | Not checked |
| Q033 | The science of reading courses are left to the advisor; the plan names none. | L4567 | The catalogue names no course. | Not checked |
| Q037 | No SAAC substitutions; plan the listed theme courses. | L4673 | A petition may be refused. | Same: plans listed courses only. |
| Q043 | ENGR 263 counts when registered as CS 263 or PHI 263. | cross-listed courses | Same course. | Same: counts either code. |
| Q044 | ENGR 325 needs ENGR 316 (ENGR 305 has no entry). | L5040 | Plan the prerequisite that exists. | Same: prerequisites.json. |
| Q049 | ENG 461 is not open to English minors; it is not planned for one. | ENG 461 entry | Planning it could block registration. | Differs: the minor's ENG pool can pick ENG 461. |
| Q050 | ENG 353, 354, 356 need the instructor's permission for a non-major; the plan says so. | ENG entries | Ask the person who decides. | Not checked |
| Q057 | ENV special topics and directed studies do not count as natural-science courses. | L5427-5432 | They are not science courses by name. | Same: such titles are left out. |
| Q058 | Natural-science disciplines are Biology, Chemistry, Geology, Physics, Astronomy (not Psychology, Kinesiology, Mathematics). | L5400, L5427-5432 | The minor's own course list. | Same: slot departments. |
| Q059 | "Two different academic divisions" means two of the college's divisions, not two departments. | L5520 | Two departments in one division may not be enough. | Differs: the planner checks two departments. |
| Q064 | FY 101 is not offered in Winter; a Winter starter takes it the next Fall. | L5567 | Assuming it is done could leave it missing. | Differs: a started student is assumed to have it (decision PD 1 and 3). |
| Q070 | FRE 457 and FRE 471 do not count toward the minor. | L5693, L5695 | Culminating courses belong to the major. | Same: internship and thesis titles are left out. |
| Q077 | A 0.50-unit HMS 307 or KIP 307 does not count as one of the 12 courses. | HMS/KIP 307 entries | Half a unit could leave the major short. | Same: not in the major's lists. |
| Q080 | A CLA-coded cross-listed course (CLA 251) counts as a History course; plan it under HIS. | cross-listed courses | Same course. | Same: counts either code. |
| Q081 | HIS 307 (0.50) does not count as one of the nine History courses. | HIS 307 entry | As Q077. | Same: under-1-unit courses left out. |
| Q083 | HIS 471 is not planned for a History minor. | HIS 471 entry | The thesis belongs to the major. | Same: thesis titles left out. |
| Q084 | HIS 307 does not count as one of the five minor courses. | HIS 307 entry | As Q077. | Same. |
| Q087 | The international economics course is ECO 333 or ECO 337. | L6666 | The courses with that emphasis in their entries. | Same: plans ECO 333. |
| Q088 | "An area studies course" is from the Anthropology area list. | L6667 | The list the catalogue gives. | Same: ANTH 233, 238, 242, 243. |
| Q089 | Each student's four focus courses are approved one by one; the plan shows four open lines. | L6666-6670 | No list is printed. | Same: INS 901-904 lines. |
| Q091 | As Q089. | L6666-6670 | As Q089. | Same. |
| Q098 | Journalism minor GPA: every COM and ENG course counts. | p.18 GPA rule | The wider set is the stricter test. | Not modelled: the planner does not compute grades. |
| Q100 | The pass-fail ban covers every COM and ENG course. | Journalism minor text | The wider ban can't be broken by accident. | Not modelled: the plan should say so (note only). |
| Q107 | KIP 462 is the BS culminating experience. | KIP BS text | It is the required senior course. | Same: KIP 462 required. |
| Q110 | LAT 499 is 1 unit, taken in Year 4. | L6855 (Total of 9.5) | Only 1 unit makes 9.5 add up. | Not checked |
| Q119 | A student placed into MAT 122 without bypass credit still needs the unit: one more MAT course at 200 or above. | L571 | Skipping the unit could leave the major short. | Not checked |
| Q125 | The MRS major's five others are courses the department approves; the plan shows five open lines. | L7098 | No list is printed. | Not checked |
| Q136 | BIOL 201 and BIOL 211 are Ivy Tech courses; at Hanover the plan uses CHE 161. | L7336 | Hanover has no BIO 201 or 211. | Same: CHE 161 planned. |
| Q139 | The ASN counts as one 8.75-unit block. | L7360 | The catalogue states it that way. | Same: extra_units 8.75. |
| Q141 | Only students named Social Justice Leadership Scholars may take the program; the plan says to confirm. | L8210, L8223 | Planning it for others could fail. | Differs: the certificate is offered to anyone with no warning. |
| Q142 | Both SMGT 412 and SMGT 357 are planned. | Sports Management text | Both are required. | Same. |
| Q143 | Sustainability Studies can be declared; the plan says to confirm with the Registrar. | p.9 list, program text | It has a full program text. | Same (no note). |
| Q145 | THS 322 is not offered; THS 321 does not count for ethics. | THS list | Plan the listed courses that exist. | Same: the ethics line lists neither. |
| Q148 | World Religions GPA: only the five counted courses. | p.18 GPA rule | No department of its own. | Not modelled. |
| Q150 | ANTH 232 is not planned; ANTH 233 counts only once the department confirms. | L9185 | No ANTH 232 entry. | Same in effect: ANTH 232 has no entry; ANTH 233 is not on the list. |

#### Registrar questions: two readings (19)

| # | Working assumption (assumed, awaiting answer) | Catalogue | Why this reading | Planner today |
|---|---|---|---|---|
| Q010 | An English major may take the Creative Writing minor, and the plan warns that the Registrar may count it as the same discipline. | L542 | Allowed as printed; the warning protects the student. | Differs: allowed with no warning. |
| Q011 | As D08: DSCI 451 first. | L4363, L4371 | As D08. | Same. |
| Q015 | Reading A: "others" are ECO courses; PSY 217 does not count. | Economics minor text | The plain reading (Dec 21 recheck). | Same: ECO only. |
| Q019 | Reading A: the minor's declaration deadline is binding. | Economics minor text | Meeting a deadline that is advisory costs nothing. | Not checked |
| Q024 | Reading A: K-6 licensure also needs EDU 213. | L4602 | Taking it can't leave the licence short. | Same: EDU 213 in the K-6 track. |
| Q041 | Reading B: twelve additional units. | L4939 | The larger number can't leave the major short. Engineering plans have 0.75 free units, so this needs the department's answer before an engine change. | Differs: eleven units plus the one-unit choice. |
| Q056 | Exactly four natural-science courses: ENV 201 (0.25) + 265 (1) + 401 (0.25) + 4 = 5.5, as printed. | L5427-5432; ENV 401 entry L5489 | The total and "at least four" agree. | Same: exactly four. |
| Q060 | Reading B: at least one elective must carry no Core, CCR or ACE value. | L5543 | The stricter reading meets both. | Differs: not modelled (the advisor checks it). |
| Q069 | A second FRE 227 counts once. | college repeat rule | The college rule caps all attempts at one unit. | Same: a course fills a line once. |
| Q073 | A second GRE 323/324 topic counts once. | L6127; college repeat rule | As Q069. | Same. |
| Q076 | The two courses come from two different items. | L6240 | The narrower reading meets both. | Differs: the planner picked two 300-level KIP courses (KIP 323, KIP 331). |
| Q078 | The minor needs KIP 161 and KIP 327 (7 courses). | L6248 | The longer list meets both readings. | Differs: the planner needs one of KIP 161 or KIP 327. |
| Q108 | The fifth minor unit is a KIP course at 200 or above. | L6732 | The narrower reading meets both. | Same: KIP only. |
| Q111 | Latin BA: a repeat of LAT 321 or 324 with different texts counts as another 300-level course. | L6855, L6900 | Only three regular 300-level Latin courses exist, so the major needs a repeat. | Same: LAT 321 and 324 planned twice. |
| Q116 | Reading 2: MAT 307 fills only half a slot; the two others add 2.00 units. | L6929-6933, L7032 | Units can't fall short. | Same: under-1-unit courses left out. |
| Q117 | A second MAT 461 does not count as one of the two others. | L6928, L7075 | As Q069. | Same. |
| Q127 | Minors may not petition SAAC; the three others are courses the department approves. | L7097-7102 | A petition may be refused. | Same in effect: unnamed lines. |
| Q128 | Eleven units: the listed courses plus MUS 499 as 1 unit. | L7128 | The larger total can't fall short. | Same: MUS 499 planned as 1 unit. |
| Q146 | THS 471 is required of majors. | L9167 | The course entry says so. | Differs: optional today; first fix of the next round (CATF). |

#### Where the two answer keys differ (30)

| # | Working assumption (assumed, awaiting answer) | Catalogue | Why this reading | Planner today |
|---|---|---|---|---|
| C01 | ANTH 307/309 do not fill one of the ten; the ten must reach 10 units. | L2623, L2697 | Units can't fall short. | Same: under-1-unit courses left out. |
| C02 | ARTD 307 or 402 alone does not satisfy the one ARTD course. | L2986, L2937 | As C01. | Same. |
| C03 | CHE 372 is not planned (no course entry); it counts if already taken. | L2189 | A course with no entry may not run. | Same: not in the catalogue course list. |
| C04 | As C03. | L2189 | As C03. | Same. |
| C05 | The printed GEO codes are kept; the plan uses another cognate pair unless Geology was already taken. | L4151, L5804 | The Registrar decides equivalences. | Same in effect: the printed GEO codes have no entries, so another pair is planned. |
| C06 | As D08: DSCI 451 first. | L4371 | As D08. | Same. |
| C07 | 5-12 certification students take PSY 244. | L4546, L4606 | Certification names PSY 244. | Not checked |
| C08 | Education Studies majors can take EDU 330 with EDU 315 work (admission not required). | L4663, L4807 | The catalogue exempts them from admission. | Same: EDU 330 planned. |
| C09 | "A 16X" is GEO 167 or GEO 168 only. | L5757, L5772 | GEO 160 is special topics. | Same. |
| C10 | As C09. | L5765 | As C09. | Same. |
| C11 | GER 322 does not count as a course in German. | L6024-6025 | It is taught in English. | Same: left out of the in-German pool. |
| C12 | GER 457 is not planned (no entry); GER 471 is. | L5911-5929 | Plan the course that exists. | Same. |
| C13 | GER 241 and GER 341 do not count toward the in-German minimum. | L5980, L6046 | Partly taught in English. | Differs: they count in the German pool. |
| C14 | As C11. | L6024-6025 | As C11. | Same. |
| C15 | As C12. | L5911-5929 | As C12. | Same. |
| C16 | As C13. | L5980, L6046 | As C13. | Differs: as C13. |
| C17 | As Q076. | L6240 | As Q076. | Differs: as Q076. |
| C18 | As Q116. | L6929-6933 | As Q116. | Same. |
| C19 | ANTH 307/309 do not fill one of the minor's five. | L2627, L2697 | As C01. | Same. |
| C20 | ARTD 402 does not fill an art elective. | L2802, L2937 | As C01. | Same. |
| C21 | ENG 251 taken as COM 251 counts. | L5281 | Same course. | Same: counts either code. |
| C22 | No SAAC substitutions for the Gender Studies minor. | L5709-5712 | A petition may be refused. | Same. |
| C23 | As C09. | L5770 | As C09. | Same. |
| C24 | GER 322 does not count in German for the German minor. | L6024-6025 | As C11. | Differs: the minor counts it in German. |
| C25 | As C13, for the German minor. | L5980, L6046 | As C13. | Differs: the minor counts them in German. |
| C26 | As C24, for the German Studies minor. | L6024-6025 | As C11. | Differs: as C24. |
| C27 | As C25, for the German Studies minor. | L5980, L6046 | As C13. | Differs: as C25. |
| C28 | As Q127. | L7097-7102 | As Q127. | Same. |
| C29 | SPA 229 does not fill the "227 or 228" line. | p.41, p.169 | Read the line as printed. | Same: the line lists 227 and 228 only. |
| C30 | SPA 229 needs the instructor's permission after SPA 219 too. | p.169 | Asking costs nothing. | Not checked |

### Department questions (45)

Every open item below is **assumed, awaiting answer**: see Working assumptions above.

"Changes the plan" says whether the answer changes what a plan must contain.

| # | Program | Question | Changes the plan |
|---|---|---|---|
| Q001 | Computer Science | Does a course CS 335 exist or will it be offered, or is '327 or 335' a misprint? (Until answered, CS 327 satisfies the line either way.) | NO |
| Q004 | Computer Science | Which CS course does the degree audit record as the senior culminating experience (461, 497 or 471)? Both 461 and 497 are required, so plans are unchanged. | NO |
| Q013 | Data Science | **Answered (Dec 21 recheck): 1 unit, "Senior Thesis projects carry one full unit of credit" (p.187).** What unit value does DSCI 471 carry? The major total counts courses (13), so the unit value does not change which courses a plan needs. | NO |
| Q022 | Elementary Education | Which minors count as an "approved liberal arts area" for the Elementary Education major? (The minor is required unless the student has a second major or completes Teaching Diverse Learners.) | YES |
| Q026 | Secondary Education | Which EDU 33X methods course does each certification area take, especially Psychology, Economics, Sociology, Government and Historical Perspectives? | YES |
| Q027 | Secondary Education | **The p.93 areas are not paired with majors in the text; the pairing is Claude's reading.** Which declarable majors lead to the Earth/Space Science, Social Studies, Historical Perspectives and Government certification areas? The catalogue promises a list "later in this catalog", but it does not appear in the Education section. | YES |
| Q030 | All Grade (P-12) Education Certification | **PE/Health answered (Dec 21 recheck): Health and Movement Studies (p.194); Visual Arts still open.** Which major qualifies for each P-12 area: Art History or Art & Design for Visual Arts, and Health & Movement Studies or Kinesiology for PE/Health? | YES |
| Q031 | All Grade (P-12) Education Certification | Which EDU 33X secondary methods course does a Theatre Arts P-12 candidate take, since the catalogue lists methods courses for Art (332), World Languages (334) and PE/Health (336) but none for Theatre? | YES |
| Q033 | Teaching Diverse Learners / Mild Interventions (P-12 Special Needs) | Which courses are "the science of reading courses" that Secondary mild-interventions candidates must complete, and what does the literacy endorsement require? | YES |
| Q037 | Education Studies | How often does SAAC approve petitions to substitute other courses within an Education Studies theme, and can more than one course in a theme be replaced? | NO |
| Q043 | Engineering | Does ENGR 263 count toward the BS additional units when a student registers for it under its CS 263 or PHI 263 code? (ENGR 101 counting is a writer's guess: no words exclude it.) | NO |
| Q044 | Engineering | What is ENGR 325's first prerequisite, given that the catalogue lists no ENGR 305? | NO |
| Q049 | English minor | Is ENG 461 Senior Seminar open to English minors, given that its description states no prerequisite? | NO |
| Q050 | English minor | How does a non-major get the "permission" to enrol in ENG 353, 354 or 356 (instructor or chair)? | NO |
| Q057 | Environmental Science minor | May ENV special-topics or directed-study courses (ENV 260, 307, 360, 370) count as natural-science courses for the Environmental Science minor? | NO |
| Q058 | Environmental Science minor | Which majors count as "a natural science discipline" for the Environmental Science minor rule (e.g. is Psychology, Kinesiology or Mathematics one)? | YES |
| Q059 | Environmental Studies minor | Which academic division is each of the 17 Environmental Studies electives in (in particular: are ENG and PHI different divisions, and where does BUSN 328 sit)? | YES |
| Q064 | first-year-experience.md | Is FY 101 offered in Winter Term for students who enter mid-year, so they can take it in their first term? | NO |
| Q070 | French minor | May a French minor take FRE 457 or FRE 471 and count it toward the minor? | NO |
| Q074 | Health and Movement Studies | **Answered (Dec 21 recheck): no; KIP 345 needs KIP 230, so those students also take KIP 230.** Does KIP 162 + KIP 186 satisfy the KIP 230 prerequisite for KIP 345, or must those students also take KIP 230? (The writer misread the bar: KIP 162 is closed to students who already have 215/230, not the other way round.) | YES |
| Q077 | Health and Movement Studies | Does a 0.50-unit Directed Study (HMS 307 or KIP 307) count as one of the 12 major courses? | YES |
| Q080 | History | If a student took a cross-listed course under its CLA code (e.g. CLA 251), does it count as one of the nine History courses? | YES |
| Q081 | History | Does a 0.50-unit HIS 307 Directed Study count as one of the nine History major courses? | YES |
| Q083 | History | Can a History minor (not a major) enrol in HIS 471 Senior Thesis? | NO |
| Q084 | History | Does a 0.50-unit HIS 307 Directed Study count as one of the five History minor courses? | YES |
| Q087 | International Studies | Which ECO courses count as 'a course with an emphasis in international economics' (for example ECO 333, ECO 337)? (ECO 114 is a stated prerequisite of ECO 333, so the order is settled for that course.) | YES |
| Q088 | International Studies | Is 'an area studies course' the Anthropology geographical area list (ANTH 223, 233, 238, 242, 243), or a wider set? | YES |
| Q089 | International Studies | Does the department keep lists of approved focus courses, or does it approve each student's four courses one by one? | YES |
| Q091 | International Studies | Does International Studies keep approved lists of courses for regional or topical focuses, or is each student's four-course focus approved one by one? | YES |
| Q093 | International Studies | **Answered (Dec 21 recheck): every course used in the major counts (p.18).** Registrar: for the International Studies major GPA, which courses count as "courses in the department of the major" (INS-prefix only, or all courses used in the major)? | NO |
| Q098 | Journalism | Registrar: for the Journalism minor GPA, which courses count as "courses in the department of the minor" (only the five minor courses, or all COM and ENG courses)? | NO |
| Q100 | Journalism | Registrar: for a Journalism minor, does the pass-fail ban cover all COM and ENG courses, or only the courses used for the minor? | NO |
| Q105 | Kinesiology and Integrative Physiology — Bachelor of Arts | **Answered (Dec 21 recheck): KIP 463 Capstone Seminar (owner, Dec 18).** Which course is the KIP Bachelor of Arts senior culminating experience (KIP 463 or another)? | YES |
| Q107 | Kinesiology and Integrative Physiology — Bachelor of Science | Which course is the KIP Bachelor of Science senior culminating experience (KIP 462, KIP 471 or another)? | YES |
| Q110 | Latin | What unit value does LAT 499 carry, and when is it taken? (Listed items sum to 8.5 units because CLA 401 is 0.50 unit, so 9.5 only reconciles if LAT 499 is 1 unit.) | NO |
| Q119 | Mathematics | If a student is placed into MAT 122 and does not earn bypass credit for 121, does the major still need a replacement unit, and which course? | YES |
| Q125 | Medieval-Renaissance Studies | Which courses are on the 'list below' for the MRS major's five other courses, and can unused courses from the named lists count there? (The catalogue prints no such list.) | YES |
| Q136 | Nursing | Are 'BIOL 201' and 'BIOL 211' in the Nursing cognates Ivy Tech courses? The Hanover Biology listing has no BIO 201 or BIO 211. If they are Ivy Tech courses, do they count inside the 15 units? | YES |
| Q139 | Nursing | Does the Ivy Tech ASN transfer as one 8.75-unit block, or is a Hanover unit value assigned to each NSGA course? | NO |
| Q141 | Social Justice Leadership (the Social Justice Leadership Program, SJLP) | Can any student apply to the Social Justice Leadership Program, or only students named Social Justice Leadership Scholars? | NO |
| Q142 | Sports Management | Which course is the Sports Management culminating experience, SMGT 412 or SMGT 357? Both are required anyway, so the plan does not change. | NO |
| Q143 | Sustainability Studies | Can students declare the Sustainability Studies major in 2026-27? It is missing from the p.9 list of majors. | NO |
| Q145 | Theological Studies | Does THS 322 exist, and if not, does THS 321 count for the ethics area? The plan is unaffected because five other ethics courses are listed. | NO |
| Q148 | World Religions | For the World Religions minor, which has no department of its own, which courses go into the 2.00 minor GPA: only the five counted courses, or every course in the contributing departments? | NO |
| Q150 | World Religions | Does 'ANTH 232: Native North American Cultures' on the World Religions list mean ANTH 233? The Anthropology listing has no ANTH 232. The plan is unaffected because 21 other courses are listed. | NO |

### Registrar questions: the catalogue reads two ways (22)

Every open item below is **assumed, awaiting answer**: see Working assumptions above.

| # | Program | Question | Changes the plan |
|---|---|---|---|
| Q010 | Creative Writing | Reading A: an English major may take the Creative Writing minor, because creative writing is listed as its own minor discipline. Reading B: an English major on the Creative Writing track is majoring in that discipline, so the minor is barred. | YES |
| Q011 | Data Science | Reading A: DSCI 452 requires DSCI 451 first, so a 452 student uses the elective slot on 451 (still 13 courses). Reading B: the only stated prerequisite is instructor permission, so 451 is optional. | YES |
| Q015 | Economics | **Reading A is the catalogue's plain reading (Dec 21 recheck).** Reading A: "others" means ECO courses only, so a second statistics course such as PSY 217 cannot count. Reading B: the minor's explicit exclusion of MAT 217 implies that non-ECO courses could otherwise count as "others", so PSY 217 could count. | YES |
| Q019 | Economics | **Reading A is supported (Dec 21 recheck).** Reading A: a binding deadline, because the minor drops "highly recommended". Reading B: the same advisory timing as the major; a minor need only be declared before graduation. | YES |
| Q024 | Elementary Education — K-6 Licensure Certification | Reading A (p.93): K-6 licensure also requires EDU 213 (printed as "MAT 213"). Reading B (p.91): only EDU 310, 456 and MAT 212 are required. | YES |
| Q028 | Secondary Education | **Settled (Dec 21 recheck): EDU 499 is required; p.93 adds courses and waives nothing.** Reading A (p.92): EDU 499 is required for secondary certification. Reading B (p.93): certification adds only EDU 312 and EDU 455. The 455/459 part is settled: EDU 459 is the P-12 route (p.92, p.93). | YES |
| Q029 | Secondary Education — 5-12 Licensure Certification | **Settled (Dec 21 recheck): required, 1 unit by the p.54 default.** This is the same conflict as Q028. Reading A: EDU 499 is required (p.92). Reading B: it is not (p.93). EDU 499's unit value is not stated. | YES |
| Q034 | Dual License option in Mild Intervention (P-12) — Secondary Education Certification | **Settled (Dec 21 recheck): Reading B (added to a full base preparation).** Reading A: the Dual License list is the full Secondary requirement (no EDU 226, 241, 403, 461). Reading B: the six Mild Intervention courses are added on top of a full Secondary base preparation, so 226, 241, 403, 461 stay required. | YES |
| Q041 | Engineering | Reading A: 11 additional units, and "those twelve" = the one-unit ENGR 315/321/... choice + the 11, so that choice may also be swapped. Reading B: the requirement is 12 (or the 4-unit swap pool is only the 11). Changes total units by one and what may be swapped. | YES |
| Q056 | Environmental Science minor | Reading A: exactly four natural-science courses (total 5.5). Reading B: four is a floor and extra courses may count. Matters only for the 3-unique-courses check of a student with two programs; the minimum plan is the same. | NO |
| Q060 | Environmental Studies minor | Reading A: the cap counts electives the student actually uses for Core/CCR/ACE. Reading B: it counts any elective able to meet one, so at least one elective must carry no Core value. CCR/ACE-only courses count under both ("or"). | YES |
| Q069 | French (major) | Department rule says a second FRE 227 earns credit; college rule says repeats count one unit in total. The catalogue does not say which wins. | YES |
| Q073 | Greek | Department says GRE 323/324 can be repeated for credit; college rule caps all attempts at one unit. The catalogue does not say whether a second topic counts again toward the five. | YES |
| Q076 | Health and Movement Studies | Unclear whether two courses from one item (e.g. two 300-level KIP) are allowed. Reuse of a course already counted elsewhere is ruled out by the total of 12. | YES |
| Q078 | Health and Movement Studies | Either the leading 'KIP 161;' is a duplicate (6 courses, matches total) or the minor needs KIP 161 and KIP 327 (7 courses, contradicts total). | YES |
| Q108 | Kinesiology and Integrative Physiology | Reading 1: the fifth minor unit must be KIP (the bare numbers in the line carry the KIP prefix). Reading 2: any unit at 200 or above (or KIP/HMS) qualifies, since no prefix is stated. Department must say which. | YES |
| Q111 | Latin | Reading 1: a repeat of LAT 321 or 324 earns new credit and counts as another of the four. Reading 2: the college repeat rule caps all attempts at one unit, so it counts once. | YES |
| Q116 | Mathematics | Reading 1: "two others" counts courses, so 0.50-unit MAT 307 fills one (major = 10.75 units). Reading 2: the 11.25 total requires the two others to add 2.00 units, so MAT 307 fills only half a slot. | YES |
| Q117 | Mathematics | Reading 1: MAT 461 may be repeated for credit, so a second 461 counts as one of the two others. Reading 2: the college cap of one unit for all attempts (or "others" meaning other course numbers) means it does not. | YES |
| Q127 | Medieval-Renaissance Studies minor | The petition sentence says 'students', but it sits inside the major paragraph, before the major's total. The minor depends on the same missing list, so if minors cannot petition, they may have no way to fill 3 of their 5 courses. | YES |
| Q128 | Music | The listed lines add up to 10 courses (121,122,221,231,232,233,471 plus three others), but the printed total is 11. MUS 499 has no unit value. One reading: the major is 10 courses plus MUS 499. The other: an 11th course or unit is required. | YES |
| Q146 | Theological Studies | The major sentence (9 courses, 412 as culminating experience) leaves THS 471 out, but the course entry says THS 471 is required of majors. Reading 1: 9 courses with 471 optional. Reading 2: 471 is required too. | YES |

### Where Claude's and ChatGPT's answer keys differ and the catalogue supports both (30)

Every open item below is **assumed, awaiting answer**: see Working assumptions above.

Found by comparing the two keys program by program (Dec 21, 2026). Each needs a department or Registrar answer.

| # | Program | Question | Catalogue evidence |
|---|---|---|---|
| C01 | Anthropology BA | half-unit ANTH courses in the 10-course total: Claude's cards read "Total counts courses: ANTH 307/309 (0.5) each fill one of the ten; registrar to confirm; plan assumes 10.0 units", ChatGPT's "Use actual earned units; implies the ten must reach 10 units" | L2623 "Total of 10 major courses."; L2697-2698 "ANTH 307 Directed Study ... 0.50 unit." (courses, not units) |
| C02 | Art History BA | whether a 0.5-unit ARTD course (307, 402) satisfies the one ARTD course: Claude's cards read "Yes as written (major could be 8.5 units); registrar to confirm", ChatGPT's "No: one full ARTD unit needed; 402 or 307 alone is 0.5" | L2986-2987 "One Art and Design course. Total of 9 major courses."; L2937-2938 ARTD 402 "0.50 unit." |
| C03 | Chemistry BA | CHE 372 as a 300-level elective: Claude's cards read "Eligible (exists via W2 list, not excluded)", ChatGPT's "Omitted from the eligible list; no standalone entry" | L2189 "CHE 372 Communication in Chemistry" (W2 list only; no course entry in Chemistry section) |
| C04 | Chemistry BS | CHE 372 as the additional 300-level elective: Claude's cards read "Eligible", ChatGPT's "Omitted from the eligible list" | L2189 "CHE 372 Communication in Chemistry" (W2 list only) |
| C05 | Computer Science BS | GEO cognate pair with codes not in the catalogue: Claude's cards read "Printed GEO codes are stale; current equivalents GEO 167/168, 225, 321, 324, 335", ChatGPT's "Keep printed codes; prior-credit bars do not confer new codes; registrar question" | L4151 "One of GEO 161, 162, 163; and one of GEO 224, 323, 327, 328, 334"; L5804-5805 GEO 225 "Not open to students with credit in GEO 224" |
| C06 | Data Science BA | DSCI 451 before DSCI 452: Claude's cards read "Defensible both: 451 is not a stated prerequisite; registrar question", ChatGPT's "Plan 451 then 452 for the Corporate Partners route" | L4371 DSCI 452 "Second part of a two-course sequence, withDSCI 451."; DSCI 452 prerequisite is only "Permission of instructor" |
| C07 | Education Secondary BA | PSY 244 vs 247 for 5-12 certification: Claude's cards read "Program 4: PSY 244 or PSY 247 inside the 13-unit major also serves certification", ChatGPT's "Certification requires PSY 244 specifically (per L4546)" | L4546: 'certification requirements, including PSY 111, PSY 244'; L4606 major: 'PSY 111; PSY 244 or PSY 247' |
| C08 | Education Studies BA | Is EDU 330 blocked by its link to EDU 315: Claude's cards read "Structural contradiction: 330 must be taken with 315, which needs EPP admission; flag 330 as blocked", ChatGPT's "330 coordinates with 315 but lists no separate 315 enrollment; Studies majors are exempt from admission" | L4807-4808: 'Course work is done in conjunction with EDU 315. Prerequisite: EDU 221 and permission of instructor.'; L4663: 'Admittance to the Education program is not required.' |
| C09 | Geology BA | Which courses fill 'a 16X': Claude's cards read "Only GEO 167 or GEO 168; GEO 160 goes to the additional-course pool", ChatGPT's "16X is a numeric family whose entries are GEO 160 (special topics), 167 and 168" | L5757: 'one of a 16X'; L5772: 'GEO 160 Special Topics' (no rule saying whether it counts as the 16X) |
| C10 | Geology BS | Which courses fill 'one 16X course': Claude's cards read "Only GEO 167 or GEO 168; GEO 160 goes to the additional-course pool", ChatGPT's "16X is a numeric family whose entries are GEO 160 (special topics), 167 and 168" | L5765: 'one 16X course'; L5772: 'GEO 160 Special Topics' |
| C11 | German BA | Does GER 322 count as a course 'in German': Claude's cards read "Sub-reading (i), most defensible: counts toward the German minimum (papers in German)", ChatGPT's "Taught in English and not on the English list, so it needs a petition as an English course" | L6024-6025: 'Taught in English, a survey course ... Students will write papers in German.' |
| C12 | German BA | Can GER 457 be planned as the culminating course: Claude's cards read "GER 457 has no course entry; do not offer it, show GER 471 only", ChatGPT's "GER 457 is authorized by the program text despite the missing entry" | L5911-5912 / L5928-5929: 'GER 457 or 471 (culminating experience)'; no GER 457 entry in L5937-6092 |
| C13 | German BA | Do bilingual GER 241 and GER 341 count 'in German': Claude's cards read "Listed in the in-German pool without condition", ChatGPT's "Open registrar question: in-German minimum or the English allowance" | L5980: 'Taught in German and English.' (same at L6046) |
| C14 | German Studies BA | Does GER 322 count as a course 'in German': Claude's cards read "Sub-reading (i), most defensible: counts toward the German minimum (papers in German)", ChatGPT's "Taught in English and not on the English list, so it needs a petition as an English course" | L6024-6025: 'Taught in English, a survey course ... Students will write papers in German.' |
| C15 | German Studies BA | Can GER 457 be planned as the culminating course: Claude's cards read "GER 457 has no course entry; do not offer it, show GER 471 only", ChatGPT's "GER 457 is authorized by the program text despite the missing entry" | L5911-5912 / L5928-5929: 'GER 457 or 471 (culminating experience)'; no GER 457 entry in L5937-6092 |
| C16 | German Studies BA | Do bilingual GER 241 and GER 341 count 'in German': Claude's cards read "Listed in the in-German pool without condition", ChatGPT's "Open registrar question: in-German minimum or the English allowance" | L5980: 'Taught in German and English.' (same at L6046) |
| C17 | Health and Movement Studies BA | 'Any two of the following': may both come from one item: Claude's cards read "Reading 2 (low confidence): two 300-level KIP or two 300-level HMS allowed; registrar question Q076", ChatGPT's "Two distinct items: at most one extra KIP and one extra HMS" | L6240-6241: 'any two of the following: PSY 231, 300-level KIP course, 300-level HMS course.' |
| C18 | Mathematics BA | MAT 307 (0.50 unit) as one of the 'two others': Claude's cards read "Registrar question [Q116]: catalogue reads two ways (counts as a course, major = 10.75; or only half a slot).", ChatGPT's "Meet the 12.25 total as well as the slot count; add fractional choices as needed (unit reading, settled)." | L6929-6933: "two others ... Total of 11.25 major courses, plus 1 cognate = 12.25." L7032: "MAT 307 Directed Study - 0.50 unit." |
| C19 | Anthropology Minor | Can a half-unit ANTH course (307, 309) fill one of the five: Claude's cards read "Yes as written: 'Total of 5 minor courses' counts courses, so the minor can be 4.5 units (registrar to confirm)", ChatGPT's "Use actual earned units: five full units needed, half-unit courses count only at their unit value" | L2627 'Total of 5 minor courses.' L2591 'Unless otherwise stated, courses listed carry one unit of credit'; L2697 ANTH 307 '...0.50' unit |
| C20 | Art Minor | Can ARTD 402 (0.5 unit) be one of the two art electives: Claude's cards read "Yes as written (only 307 is barred), making a 4.5-unit minor; registrar to confirm", ChatGPT's "No: ARTD 402 alone is short of a full elective; fractional entries do not yield one unit" | L2802 'two additional art electives for a total of 5 minor courses.' L2886 only ARTD 307 'Does not count towards Art and Design major or minor'; ARTD 402 is 0.50 unit (L2937 entry) |
| C21 | English Minor | ENG 251 taken as COM 251: Claude's cards read "Whether ENG 251 taken as COM 251 counts is not stated", ChatGPT's "ENG 251 (= COM 251) is in the pool" | L5281: ENG 251 "Identical to Com 251."; L5149: "English courses – Five courses." Identical course, but the minor names English courses only |
| C22 | Gender Studies Minor | SAAC petition for the minor: Claude's cards read "Petition to SAAC is an open route for minor courses (line 5)", ChatGPT's "Petition sentence sits under the major; no automatic minor substitutions" | L5709-5710: "We encourage students to petition SAAC with other courses..." printed after the Major line and before the Minor line; neither line names it |
| C23 | Geology Minor | Which courses count as "a 16X": Claude's cards read "16X = GEO 167 or GEO 168 only; GEO 160 Special Topics counts among the five others", ChatGPT's "16X is a numeric family: GEO 160, 167, 168; older GEO 161/162/163 named elsewhere get no automatic equivalency" | L5770: "Geology courses: one of a 16X; any five others."; L5772: "GEO 160 Special Topics". Catalogue never lists the 16X members |
| C24 | German Minor | GER 322 in German or in English: Claude's cards read "GER 322 counted in the in-German pool (German minor: judged most defensible; German Studies: unresolved, flagged)", ChatGPT's "GER 322 is taught in English and is not on the English list, so it needs a petition as an English course" | L6024-6025 GER 322: "Taught in English ... Students will write papers in German." Not on the English list at L5913-5914 |
| C25 | German Minor | Bilingual GER 241 and GER 341: Claude's cards read "Counted in the in-German pool without comment", ChatGPT's "Registrar question: may bilingual courses count toward the in-German minimum?" | L5980 and L6046: "Taught in German and English." |
| C26 | German Studies Minor | GER 322 in German or in English: Claude's cards read "GER 322 counted in the in-German pool (German minor: judged most defensible; German Studies: unresolved, flagged)", ChatGPT's "GER 322 is taught in English and is not on the English list, so it needs a petition as an English course" | L6024-6025 GER 322: "Taught in English ... Students will write papers in German." Not on the English list at L5913-5914 |
| C27 | German Studies Minor | Bilingual GER 241 and GER 341: Claude's cards read "Counted in the in-German pool without comment", ChatGPT's "Registrar question: may bilingual courses count toward the in-German minimum?" | L5980 and L6046: "Taught in German and English." |
| C28 | Medieval Renaissance Studies Minor | Does the SAAC petition route reach the minor's 'three others': Claude's cards read "[Q127] Catalogue reads two ways: petition sentence says 'students' but sits inside the major paragraph; registrar must confirm", ChatGPT's "Petition encouragement belongs to the major; no automatic minor substitution" | L7097-7098: 'We encourage students to petition SAAC with other courses' is printed before 'Total of 11 major courses' (L7098-7099); minor L7101-7102 'three others drawn from the list below' (p.141) |
| C29 | Spanish BA | Does SPA 229 (Off-Campus Spanish Conversation and Culture) fill the "227 or 228" line? The Core list gives SPA 227 the same title (p.41 vs p.169). | p.41, p.169 |
| C30 | Spanish BA | SPA 229 prerequisite "SPA 219 or placement above 219 and permission of the instructor": is permission needed after SPA 219 too? | p.169 |
