# Requirement slot review, December 2, 2026

Scope: all 96 programs the planner offers (49 majors, 46 minors, 1 certificate). Method: `scripts/audit-slots.py` compares
each program's slots (after the hand additions in `data/2026-27/major-additions.json`, as the planner merges them) with
1. its program card (`hc-pf/data/hanover-source/cards/<id>.md`, section 3: one line per requirement group), and
2. the 2026-27 catalogue JSON (`data/2026-27/catalogue-2026-27.json`, the PDF page by page, same SHA-256 as
   `hc-pf/public/evidence/catalog.pdf`): the card's catalogue quotes must appear word for word on the cited PDF page, every
   course the catalogue requirement text names must be countable by some slot, every course the text excludes must not be,
   and every slot course drawn from a list elsewhere must appear on the pages the card cites.
Full output: `results/slot-audit.md` (rerun with `python3 scripts/audit-slots.py`).

## Corrections made (each in `data/2026-27/major-additions.json` with its catalogue source)

| Program | Catalogue (PDF page) | Was | Now |
|---|---|---|---|
| Psychology BA, biology cognate | "BIO 165 or some other Biology course with animal emphasis" (p.156) | BIO 165 only. A student with BIO 161 got no plan (BIO 165 is "not open to students with prior credit in Bio 161") | BIO 165 or BIO 161 (the Psychology department page lists both); other animal-emphasis courses need department approval (note printed) |
| Geology BA, science cognate | "AST 165, AST 166, PHY 161 or PHY 162, or any college-level, laboratory-based biology course" (p.115) | astronomy and physics only | also any Biology course whose catalogue entry includes a laboratory (directed research and BIO 462 left out) |
| Environmental Science BA, Environmental Geology track, biology cognate | "or any college-level, laboratory-based biology course" (p.109) | BIO 161 or 165 | the same laboratory Biology list |

| Music BA, "three others" | "three others from 218, 325, one course credit in major applied area, or one course credit in ensembles" (p.142) | MUS 218 and MUS 325 both required | one of MUS 218 or 325; the required lessons and ensemble terms supply the other two credits (found by the blind review) |

## Found by the blind review (three fresh reviewers: majors A-G, majors H-Z, minors and certificate) and fixed

| Problem | Catalogue | Fix |
|---|---|---|
| **Planner rule:** an "any N other courses" slot never took a course that another line of the program names, even when that line did not use it. A student with three area and three topics Anthropology courses was told to take two more; a Chemistry BA junior with CHE 311, 312, 314 and 323 was told to add two more electives | "six others, including at least two ... and at least two ..." (p.54); "two additional electives at the 300-level" (p.73) | Named courses may now fill an open slot when their own line does not use them (each course still fills one line). Economics keeps its owner rules as explicit exclusions: ECO 257 counts only as statistics, ECO 321 only as finance (from EconPlanner). The checker follows the same rule |
| German and German Studies minors: GER 322 and GER 343 missing from the courses taught in German | GER 322 "Students will write papers in German"; GER 243 "Students wishing for credit in German should register for 343" (pp.120-121) | added to both minors |
| Biochemistry major with a Chemistry or Biology minor was accepted | "Students majoring or minoring in Chemistry or Biology may not also major in Biochemistry" (p.65) | refused, with that sentence |
| The special-course filter dropped five regular courses whose titles start "Topics in" (CLA 224, CLA 345, CLA 353, CS 320, HIS 353) | course entries | the filter now catches only open-ended course types (special topics, directed study, internships, research and similar) |
| Health and Movement Studies: a 300-level internship may count among "any two" | p.125 | note printed (the planner does not schedule internships) |

Free electives for a first-year student, every major and concentration before vs after: only Music changes (8.75 to 9.75). The other fixes matter for students who have already taken courses.

## Open questions for departments (now tracked in `docs/registrar-questions.md`, section G, questions 43-48)

- Psychology BS: one of PSY 162/164 (as printed) or both (the total of 12.5 and the department site).
- Secondary Education: every version includes student teaching; the catalogue calls the licensure courses electives "for those students wishing to obtain certification" (p.93) but offers no non-licence version of this major (Education Studies is the non-licence major).
- Environmental Studies minor: "at least two different academic divisions" (p.110) is planned as two departments; the catalogue does not define divisions.
- Medieval-Renaissance Studies: "five other courses drawn from the list below" (p.141); no list is printed, so the plan uses unnamed courses.
- Social Justice Leadership certificate: SJ 402 and SJ 403 are required (p.163) but have no course entry; planned at 1 unit each.
- Latin BA: a completed LAT 320 is not counted toward "four 300-level LAT courses".

## Flags checked and found correct (no change)

- **Card vs slot course lists (32 flags):** all are documented hand corrections or card notes. Examples: catalogue typos
  ("MMAT 121", "33X", "PSY 11"), courses with no 2026-27 entry (CS 335, THS 322, MAT 213 printed for EDU 213, HIS 227),
  track-specific student teaching (EDU 455, 458, 459), cross-listed twins (THR/ENG 348), and course numbers the card
  mentions only in a note.
- **Courses named in the catalogue text but in no slot (14 flags):** each is a recommendation ("Recommended: 215, 216,
  217", History p.126), a prerequisite mentioned in passing (Film Studies minor: "COM 212 or COM 242 or PSY 111"), a
  threshold ("above 116", Spanish minor), or text from another program on the same page that the script picked up.
- **Slot courses not on a cited page (12 flags):** each comes from department-wide wording, and the slot lists the
  courses that wording covers. Examples: "eleven additional units from Engineering courses", "any 300-level KIP or HMS course",
  "three additional computer science units at the 200 level", "8 courses ... in German", and the laboratory Biology lists above.
- **Card quotes not found word for word (4):** all present; the only difference is a word split at a line break ("300- level").
  The script now joins these.
- **Requirement lines the converter could not read (21):** all covered by hand additions or unnamed-course placeholders,
  except: Elementary Education's "minor in an approved area" (met by the student's chosen minor) and Secondary
  Education's "paired content major" (the planner takes one major; the plan says so).

## Left as they are, with the reason

- "or equivalent" (CHE 161, BIO 161, MAT 121, statistics): means transfer or AP credit. Students enter that credit as
  the Hanover course, so the plan already counts it.
- "or others by petition" (Art and Design, Art History), "petition SAAC" (Education Studies themes), "approved by the
  Department" (International Studies focus, minor): the plan uses the listed courses or an unnamed approved course and
  prints the note. A petition is the department's decision.
- Latin BA "four 300-level LAT courses": planned as LAT 321 and LAT 324 twice each (both "can be repeated for
  credit"). LAT 320 is also a 300-level course. The plan does not count a completed LAT 320 toward this line, so a
  student who took it should ask the department. Left because changing it needs repeat handling across three courses.
- Psychology BS "162 or 164": the catalogue line says one, but its own total (12.5) and the department site point to
  both. Kept as printed (one) and listed in the card's conflicts; the Psychology department decides.
- Chemistry BS "two semesters of 308 or one semester of 309": planned as CHE 309 (the same 0.50 unit).
