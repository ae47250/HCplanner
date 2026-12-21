# Derived requirements — Greek

Source file: `/home/claude/review/sections/greek.txt` (catalogue pages 122–123).
Shared frame: `/home/claude/review/college-rules.txt`, `/home/claude/review/core-rules.txt`.

Programs found in this section: **1** (Greek minor).

**There is no Greek major.** The catalogue's majors list (college-rules p. 9) does not include Greek;
the minors list (college-rules p. 11) does: "Greek". The Greek section itself states only a minor
(p. 122). A planner must not offer a Greek major. Note that "classical studies" is a major and
"classics" is a minor (college-rules p. 9, p. 11), both of which presumably use GRE courses, but
neither program's requirement text appears in any assigned section, so nothing is claimed about them
here beyond what the Greek minor's own double-counting clause implies (see below).

Note on shared pages: `greek.txt` also carries the tail of the German course list (page 122) and the
opening of the Health and Fitness section (pages 123–124, cut). Those are adjudicated in
`german-studies.md` and `health-and-fitness.md`.

### Course inventory for the GRE prefix as printed on pages 122–123

| Code | Title | Unit | Page | Prerequisite stated | Cycle stated |
|---|---|---|---|---|---|
| GRE 115 | Beginning Classical Greek I | not stated (default 1.0) | 122 | none | none |
| GRE 116 | Beginning Classical Greek II | not stated (default 1.0) | 122 | Gre 115 | none |
| GRE 217 | Intermediate Greek I | not stated (default 1.0) | 122 | Gre 116 | none |
| GRE 218 | Intermediate Greek II | not stated (default 1.0) | 122 | Gre 217 | none |
| GRE 307 | Directed Study | **0.50 unit** (stated) | 122 | none | none |
| GRE 323 | Ancient Greek Poetry/Drama | not stated (default 1.0) | 122 | 218 | "Normally, a course on fifth-century drama will alternate with a course on Homer and other early poetry." |
| GRE 324 | Ancient Greek Prose | not stated (default 1.0) | 123 | 218 | "Normally, a course on Herodotus and Thucydides will alternate with a course based on the texts of the orators, Plato and Aristotle." |
| GRE 370 | Directed Study | 1.0 (college-rules p. 54) | 123 | none | none |

Under the general rule on college-rules p. 54 — "any department may offer Special Topics courses (260
and 360), Senior Thesis courses (471), and Directed Study courses (307, 1/2 unit; 370, one unit)" —
**GRE 260, GRE 360 and GRE 471 may exist but are not printed in the Greek listing.** See
`notes_for_reviewer` 3.

---

## Program 1

### name
Greek

### type
minor

### pages
122

### verbatim

- "Minor: Any five courses in Greek." (p. 122)
- "With the exception of courses specifically required for a student's major, no other Greek language course may be counted both toward this minor and toward the student's major itself." (p. 122)
- "Total of 5 minor courses." (p. 122)

### requirements

1. `5 units from GRE` — unit_value 5.0 — status **ambiguous** (see ambiguities 1 and 2) — p. 122. No level filter, no exclusion, no required course.
2. `all of: <double-count restriction: GRE courses not specifically required for the student's major may not count toward both this minor and that major>` — unit_value 0 (an eligibility filter, not a course) — status **ambiguous** (see ambiguity 3) — p. 122.

That is the entire program. The Greek minor is the simplest in the assigned sections: no required
course, no distribution rule, no level floor, no culminating experience, no cognates.

### alternatives

**Line 1 — every GRE course printed in the catalogue, each listed individually:**
1. GRE 115 Beginning Classical Greek I (p. 122)
2. GRE 116 Beginning Classical Greek II (p. 122)
3. GRE 217 Intermediate Greek I (p. 122)
4. GRE 218 Intermediate Greek II (p. 122)
5. GRE 307 Directed Study (p. 122) — **0.50 unit**
6. GRE 323 Ancient Greek Poetry/Drama (p. 122)
7. GRE 324 Ancient Greek Prose (p. 123)
8. GRE 370 Directed Study (p. 123)

**Repeat alternatives** (the same code counted more than once), each stated by the catalogue:
- GRE 323 "Course can be repeated for credit." (p. 122) — **no permission requirement stated**,
  unlike the German courses, which all require "permission of instructor". The repeat is on a stated
  rotation: "Normally, a course on fifth-century drama will alternate with a course on Homer and other
  early poetry." (p. 122)
- GRE 324 "Course can be repeated for credit." (p. 123) — on the rotation "Normally, a course on
  Herodotus and Thucydides will alternate with a course based on the texts of the orators, Plato and
  Aristotle." (p. 123)

**Open alternatives:**
- `<GRE 260 Special Topics>` — type **`open`**. Not printed in the Greek listing, but college-rules
  p. 54 states "any department may offer Special Topics courses (260 and 360)". Content unspecified.
- `<GRE 360 Special Topics>` — type **`open`**, same basis.
- `<GRE 471 Senior Thesis>` — type **`open`**, same basis ("Senior Thesis courses (471)").

**The eight printed courses alone give only eight distinct codes for a five-course minor**, two of
which (GRE 307, GRE 370) are directed studies that must be "designed by a faculty member and a
student" (college-rules p. 54) and so are effectively `external`. **Counting only the regularly
taught courses, there are six: GRE 115, 116, 217, 218, 323, 324** — and they form an almost strictly
ordered chain (see blocking_conditions). This is the defining practical fact about the program.

**Enumerated five-course sets** built from the printed courses, assuming no placement credit:
1. GRE 115 + GRE 116 + GRE 217 + GRE 218 + GRE 323 — 5.0 units, all regularly taught
2. GRE 115 + GRE 116 + GRE 217 + GRE 218 + GRE 324 — 5.0 units, all regularly taught
3. GRE 115 + GRE 116 + GRE 217 + GRE 218 + GRE 370 — 5.0 units, but GRE 370 is a directed study that
   must be designed by a faculty member with the student (college-rules p. 54), so `external`
4. GRE 115 + GRE 116 + GRE 217 + GRE 218 + GRE 307 — **4.5 units, not 5.0** (GRE 307 is 0.50 unit);
   see ambiguity 2
5. GRE 115 + GRE 116 + GRE 217 + GRE 218 + GRE 260 / GRE 360 / GRE 471 — 5.0 units if those courses
   are offered, which the Greek listing does not confirm; `open`

Sets 1 and 2 are the only five-course, five-unit paths the printed catalogue supports without a
directed study, a special topic, a thesis or placement credit. Note that repeating GRE 323 or GRE 324
on its alternate topic does not create an additional five-course set — it extends sets 1 and 2 to six
courses — and whether a repeat may be counted toward the five at all is unresolved (see
`notes_for_reviewer` 8). A planner should say this plainly rather than presenting five free choices.

### ambiguities

**Ambiguity 1 (line 1) — what counts as a "course in Greek"?**

- *Reading A (GRE prefix):* the five courses must carry the GRE prefix.
- *Reading B (Greek content, any prefix):* "courses in Greek" could include courses about Greek
  antiquity taught in English from other prefixes — for example classical-studies or history courses.

**I judge Reading A correct.** The deciding words are in the minor's own second sentence: **"no other
Greek language course may be counted both toward this minor and toward the student's major itself"**
(p. 122). The phrase "Greek **language** course" names the class of thing the minor is made of, and
the only Greek-language courses in the catalogue carry the GRE prefix. Reading B would also make
"Any five courses in Greek" the only requirement statement in the assigned sections that admits an
unnamed and unbounded pool, which no neighbouring program does.

*A registrar would have to confirm:* that the minor is five GRE-prefix courses and that no
English-language course on Greek antiquity counts. The German and German Studies programs on
pages 118–119 explicitly permit outside courses "in English"; the Greek minor does not, and a planner
should not import that permission.

**Ambiguity 2 (line 1) — five *courses* or five *units*?**

- *Reading A (five courses, whatever their unit value):* "Any five courses in Greek" and "Total of 5
  minor courses" both say courses. GRE 307 at 0.50 unit would therefore count as one of the five,
  giving a 4.5-unit minor.
- *Reading B (five full units):* the minor is understood as 5.0 units, so GRE 307 counts as half a
  course and a student using it needs six courses.

**I judge Reading A correct on the text, while flagging that it produces a result the catalogue
nowhere acknowledges.** The deciding words are the catalogue's own **"Total of 5 minor courses"** —
courses, not units — and the general rule on college-rules p. 54 that "Unless otherwise stated,
courses listed carry one unit of credit", which by naming GRE 307 as "0.50 unit" marks it as a stated
exception rather than excluding it. Nothing in the Greek text restricts the five to full-unit courses.

The consequence is concrete: a student taking GRE 115, 116, 217, 218 and GRE 307 has five Greek
courses and **4.5 units**. Whether the Registrar would certify that as a Greek minor is not
determinable from the catalogue.

*A registrar would have to confirm:* whether a half-unit directed study (GRE 307) may be one of the
five, and if so whether the minor is then 4.5 units. The same question arises for the Geology minor
and both German programs; the Greek minor is where it bites hardest, because the printed pool is
smallest and GRE 307 is one of only eight codes.

**Ambiguity 3 (line 2) — what does the double-counting sentence actually permit?**

The sentence is: "With the exception of courses specifically required for a student's major, no other
Greek language course may be counted both toward this minor and toward the student's major itself."

- *Reading A (the exception is permissive):* a GRE course that is *specifically required* for the
  student's major **may** be counted toward both the major and the Greek minor; any *other* GRE
  course may not be double-counted. So a Classical Studies major whose major requires, say, GRE 218
  may count GRE 218 toward both; GRE courses they took as major electives may count toward only one.
- *Reading B (the exception is restrictive):* the sentence bars double-counting generally, and the
  opening clause merely acknowledges that specifically required courses are already governed
  elsewhere.

**I judge Reading A correct.** The deciding structure is **"With the exception of ... no other ... may
be counted both"** — the phrase "no **other**" presupposes that the excepted courses *can* be counted
both ways, otherwise "other" has no referent. Reading B would require reading "With the exception of"
as doing no work at all.

*A registrar would have to confirm:* that specifically required major courses may be double-counted
into the Greek minor, and — the harder question — **which courses count as "specifically required"**
for a given major. The catalogue does not define the phrase, and the distinction between a course
named outright in a major's requirement text and one chosen from a closed list is exactly the kind of
line a planner cannot draw without the other major's text. No major's requirement text appears in any
assigned section, so this cannot be resolved here.

**How this interacts with the college rule.** College-rules p. 12 requires that "At least ... 3
courses for a minor must be unique." For a 5-course minor that permits at most 2 shared courses. The
Greek clause, under Reading A, permits an unbounded number of shared courses so long as each is
"specifically required" for the major. **The two rules conflict where a major specifically requires
three or more GRE courses:** the department's clause would allow all three to be shared, the college's
rule would not. I judge the college rule controlling, because it is stated as a general condition of
"Completing Multiple Programs" (college-rules p. 11–12) and the departmental clause addresses a
different question (which courses are eligible to be shared at all, not how many). A planner must
apply both: a course must be specifically required for the major **and** at least 3 of the 5 minor
courses must remain unique.

*A registrar would have to confirm* which rule governs when they conflict.

### expected_planner_output

- **Exact set of course units required, counted:** 5.0 units on the reading that the five are
  full-unit courses; **4.5 units** if GRE 307 is one of them (ambiguity 2).
  - 5 courses from GRE 115, GRE 116, GRE 217, GRE 218, GRE 307 (0.50), GRE 323, GRE 324, GRE 370, plus
    any GRE 260 / GRE 360 / GRE 471 the department offers
  - no required course, no level floor, no distribution rule
- **catalogue_total:** "Total of 5 minor courses." (p. 122)
- **derived_total:** 5.0 units if all five are full-unit courses; 4.5 if GRE 307 is counted.
- **total_matches:** yes in course count (5 = 5). **Unit count does not necessarily match:** the
  catalogue states a total in *courses* and never states a unit total, so a student can satisfy
  "5 minor courses" with 4.5 units. Arithmetic: 1.0 + 1.0 + 1.0 + 1.0 + 0.50 = 4.50. The catalogue
  does not name this discrepancy and does not forbid it.
- **cognates:** **none.** The Greek minor states no cognate courses and admits no non-GRE course at
  all. A planner must not offer outside courses here, in contrast to the German, German Studies and
  Gender Studies programs on pages 114–119.
- **core_overlap:** stated for every GRE course that has a description:
  - GRE 115 — "Partially satisfies the WL Knowledge in the Hanover Core. Partially satisfies WL CCR."
    (p. 122)
  - GRE 116 — "Partially satisfies the WL Knowledge in the Hanover Core. Partially satisfies WL CCR."
    (p. 122)
  - GRE 217 — "Partially satisfies the WL Knowledge in the Hanover Core. Partially satisfies WL CCR."
    (p. 122)
  - GRE 218 — "Partially satisfies the WL Knowledge in the Hanover Core. Satisfies the W2 Skills in
    the Hanover Core. Partially satisfies WLCCR. Satisfies W2 ACE." (p. 122) — note the catalogue's
    run-together "WLCCR"
  - GRE 323 — "Partially satisfies the WL Knowledge in the Hanover Core. Partially satisfies WL CCR."
    (p. 122)
  - GRE 324 — "Partially satisfies the WL Knowledge in the Hanover Core. Partially satisfies WL CCR."
    (p. 123)
  - **No Core statement** for GRE 307 or GRE 370.
  What a planner should show the student: the World Languages requirement is a "2-course sequence
  (2 units)" (core-rules p. 28, p. 53), so **GRE 115 + GRE 116 discharges the entire WL requirement
  from inside the minor** — all six described GRE courses carry partial WL credit, and any two
  consecutive ones complete the sequence. GRE 218 additionally discharges **W2** outright (both the
  Hanover Core Skills slot and the W2 ACE). So a five-course Greek minor built as
  115+116+217+218+323 carries 2 WL units and the W2 slot — three Core obligations met inside a
  five-course minor. That is the strongest Core return of any program in the assigned sections.
- **free_electives:** 35 − 5 = **30 units**, stated as an **upper bound on units outside the minor and
  therefore a conservative figure**. Because GRE 115+116 fill the two-unit WL requirement and GRE 218
  fills W2, a Greek minor consumes three Core obligations, so the student's genuinely unconstrained
  elective room is larger than the raw subtraction suggests. The exact extent is not stated. If
  GRE 307 is one of the five, the figure is 35 − 4.5 = 30.5.
- **blocking_conditions:**
  - **A strict prerequisite chain, the tightest in the assigned sections.** GRE 116 requires GRE 115;
    GRE 217 requires GRE 116; GRE 218 requires GRE 217; GRE 323 requires 218; GRE 324 requires 218
    (pages 122–123). There is **no stated placement test, no by-pass credit clause and no Advanced
    Placement clause for Greek** — unlike German, which states all three on page 118. Consequence: a
    student with no prior Greek must take GRE 115, 116, 217 and 218 in four successive terms before
    any 300-level Greek opens, and the minor's fifth course cannot be taken until the fifth term.
    **A Greek minor cannot be started later than the second year** if the student intends to use the
    regularly taught courses, and it cannot be compressed.
  - The consequence for a planner is specific: **the minor's "Any five courses" is effectively a fixed
    sequence**, GRE 115 → 116 → 217 → 218 → (323 or 324), unless the student uses a directed study
    (GRE 307 / GRE 370, which require a faculty member to design them, college-rules p. 54), a special
    topic, or a thesis. A planner that presents five free choices is misleading.
  - **Alternate-topic rotation on both 300-level courses.** GRE 323 and GRE 324 each rotate their
    content "Normally" in alternate years (p. 122, p. 123). The catalogue does **not** say whether
    GRE 323 and GRE 324 are themselves offered in alternate years with each other, or both every year;
    it says only that the *topic within each course* alternates. A planner must not assert either.
  - No term of offering (Fall / Winter / Spring) is stated for any GRE course. Term availability must
    come from "the schedule of courses for the current academic year" (college-rules p. 54).
  - **Junior/senior enrollment in 100-level courses is restricted** (college-rules p. 15): juniors and
    seniors may enroll in 100-level courses only where "necessary to satisfy a specific degree
    requirement, because another option at the 200 or 300 level is not possible", or "necessary in
    order to meet a specific requirement for the student's major and/or teacher certification
    program", or as a repeat; **otherwise only with instructor permission and advisor approval.** A
    minor is not a major, so a junior starting GRE 115 for the Greek minor falls outside conditions (a)
    and (b) as written and needs permission. This is a real gate on a late-declared Greek minor and a
    planner should surface it.
  - A student may not elect a minor in the discipline of their major (college-rules p. 12). Because
    there is no Greek major, this does not bar anyone from the Greek minor — and the minor's own
    double-counting clause (p. 122) is written precisely for the student whose *other* major uses
    Greek courses, i.e. a Classical Studies major.
  - At least 50 percent of minor courses taken at Hanover (college-rules p. 11) — at least 3 of 5.
  - Minimum 2.00 cumulative GPA in the minor, "including all courses in the department of the minor
    and any required cognate courses" (college-rules p. 12).
  - At least 3 of the 5 courses must be unique to the minor (college-rules p. 12).
  - Minor must be formally declared prior to graduation (college-rules p. 12).
  - The Pass-Fail Option may not be used for "courses in the department of the major or minor"
    (college-rules p. 15) — so no GRE course may be taken Pass-Fail once the Greek minor is declared.

### notes_for_reviewer

1. **"Any five courses in Greek" is the loosest-sounding requirement in the assigned sections and in
   practice the most constrained.** The printed pool is eight codes, of which two are directed studies
   and two are 300-level courses gated behind a four-course prerequisite chain with no placement,
   by-pass or AP route. A planner that renders this as "choose any 5 GRE courses" will generate plans
   that cannot be scheduled. The only two straightforwardly available five-course sets are
   115+116+217+218+323 and 115+116+217+218+324. **This is the finding most likely to produce a wrong
   answer for a student.**
2. **Greek has no placement test, by-pass credit or AP clause, and German does.** Page 118 gives
   German all three in detail; pages 122–123 give Greek none. A planner that generalises the Modern
   Languages placement rules to Greek is inventing a route into GRE 217 or GRE 218 that the catalogue
   does not provide. Note that the placement sentence on page 118 is scoped to "the Department of
   Modern Languages and Culture" and to students continuing "that same language", and Classical Greek
   is not a modern language. Whether a student with high-school Greek can place out of GRE 115 is
   simply not addressed.
3. **GRE 260, GRE 360 and GRE 471 are not printed in the Greek listing but may exist.** College-rules
   p. 54 says "any department may offer Special Topics courses (260 and 360), Senior Thesis courses
   (471), and Directed Study courses (307, 1/2 unit; 370, one unit)". GRE 307 and GRE 370 *are*
   printed (pages 122–123), which shows the department uses the general numbering — so GRE 260,
   GRE 360 and GRE 471 are plausible. A planner should present them as possible-but-unlisted rather
   than either offering them as certain or denying they exist.
4. **GRE 307 at 0.50 unit can produce a 4.5-unit "five-course" minor.** See ambiguity 2. The Greek
   minor is the program in the assigned sections where this is most likely to happen, because the
   regularly taught pool is six courses and a student short of a fifth will reach for a directed study.
5. **The double-counting clause turns on an undefined phrase.** "Courses specifically required for a
   student's major" (p. 122) is not defined anywhere, and whether a course chosen from a closed list
   in another major counts as "specifically required" determines how many GRE courses a Classical
   Studies major may share. See ambiguity 3. It also conflicts with the college's 3-unique-courses
   rule where a major requires three or more GRE courses.
6. **Course titles disagree between the Greek section and the Core lists.** The Greek section
   (p. 122) titles GRE 217 "Intermediate Greek **I**" and GRE 218 "Intermediate Greek **II**". The
   Core World Languages list (core-rules p. 41) titles them "Intermediate Greek" and "**Advanced**
   Intermediate Greek" — the latter borrowing the German/French naming pattern. The codes agree, so no
   course is lost, but a planner that matches on title rather than code will fail to link GRE 218 to
   its Core credit, and will mislabel it to the student.
7. **GRE 218's Core sentence contains a typographic defect:** "Partially satisfies WLCCR" with no
   space (p. 122). A parser splitting the Core designation on whitespace will fail to extract "WL
   CCR" for the one Greek course that carries the most Core weight.
8. **GRE 323 and GRE 324 are repeatable with no stated permission requirement** — "Course can be
   repeated for credit." (p. 122, p. 123) — in contrast to every repeatable German course, which
   requires "permission of instructor" (pages 119–121). College-rules p. 15 nonetheless requires
   advisor approval for repeating courses generally and caps credit: "A maximum of one course unit
   will be used for all attempts, and the grade for the most recent attempt will replace the earlier
   grade." **This general rule appears to contradict the Greek repeat permission:** if only one unit
   counts for all attempts, a second sitting of GRE 323 on the alternate topic cannot add a unit
   toward the five. The Greek section's "can be repeated for credit" says the opposite. I judge the
   departmental sentence to be describing a rotating-topic course where each topic is distinct
   content, which college-rules p. 15 arguably contemplates ("by completing a course in the same
   department that has been accepted by that department ... as covering the essential content of the
   original course" defines a repeat by *content*, so distinct content is not a repeat) — but the
   catalogue does not say this, and **a planner that counts GRE 323 twice toward the five is relying
- **Registrar question, the catalogue reads two ways (checked Dec 21, 2026):** Department says GRE 323/324 can be repeated for credit; college rule caps all attempts at one unit. The catalogue does not say whether a second topic counts again toward the five. Evidence: 'Course can be repeated for credit.' (p.122, p.123) vs 'A maximum of one course unit will be used for all attempts' (p.15) [Q073]
   in the section, because for a student who cannot reach five courses any other way, repeating
   GRE 323 or GRE 324 is the obvious move.
9. **No culminating experience and no comprehensive evaluation**, correctly — minors do not require
   one (college-rules p. 8 imposes it on majors only). A planner must not require GRE 471.
10. **The Greek minor admits no outside courses whatsoever.** Unlike Gender Studies (18 outside
    courses, p. 114–115), German (11 English-list courses, p. 118) and German Studies (11, p. 119),
    the Greek minor has no cognate block, no English-language option and no petition route stated.
    A planner that offers classics, history or philosophy courses toward the Greek minor is adding
    options the catalogue does not grant.
11. **Faculty of three for an eight-course listing** — "Faculty: Baechle, O'Neill, Pittenger"
    (p. 122). Not a requirement, but relevant to whether the alternate-topic rotations on GRE 323 and
    GRE 324 can both run in a given year. The catalogue states nothing about it.

## Catalogue conditions for every course named in this file

Taken from each course's own catalogue entry, in whatever department prints it (added Dec 21, 2026). A plan must respect these.

| Course | Conditions in its catalogue entry | Units | Page |
|---|---|---|---|
| GRE 115 | none printed | 1 unit (default, p.54) | 122 |
| GRE 116 | Prerequisite: Gre 115. | 1 unit (default, p.54) | 122 |
| GRE 217 | Prerequisite: Gre 116. | 1 unit (default, p.54) | 122 |
| GRE 218 | Prerequisite: Gre 217. | 1 unit (default, p.54) | 122 |
| GRE 260 | no course entry in the 2026-27 catalogue | | |
| GRE 307 | none printed | 0.50 unit (stated) | 122 |
| GRE 323 | Course can be repeated for credit. Prerequisite: 218. | 1 unit (default, p.54) | 122 |
| GRE 324 | Course can be repeated for credit. Prerequisite: 218. | 1 unit (default, p.54) | 123 |
| GRE 360 | no course entry in the 2026-27 catalogue | | |
| GRE 370 | none printed | 0.25 unit (stated) | 123 |
| GRE 471 | no course entry in the 2026-27 catalogue | | |
