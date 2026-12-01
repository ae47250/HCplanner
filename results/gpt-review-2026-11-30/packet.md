# Review request: Hanover College course-planner data (2026-27 catalogue)

You are reviewing data files that a course planner uses to plan a Hanover College student's four years. Check them against the Hanover College 2026-27 Academic Catalogue, which is public here:
https://hc-pf.vercel.app/evidence/catalog.pdf   (226 pages; page numbers below are PDF pages)

Pages to read:
- Elementary and Secondary Education, Teaching Diverse Learners, Mild Intervention dual licence: pp.91-93; EDU course descriptions pp.94-98
- Environmental Science major, tracks and ENV course descriptions: pp.108-110
- Theatre major and minor, THR 051: p.173
- Physics major (PHY 301): pp.151-152
- Latin major (LAT 321, LAT 324): pp.136-137
- MAT 461: p.141;  PHI 351: p.150
- Social Justice Leadership Program (certificate) and SJ courses: pp.163-167

## Questions
1. Compare each data file below with the catalogue, requirement by requirement. List every place where a file leaves out a requirement, adds one, names a wrong course, misses a course, reads a rule differently from the catalogue, or gets a timing rule (term, year, standing) wrong. Check the notes and labels inside the files too.
2. Is this data any good for planning a student's courses? What would mislead a student or an advisor?

## How to answer
Number each finding F1, F2, ... and give for each:
- File and field (for example "certificate file, slots[defining]")
- Catalogue quote and page
- What is wrong
- What the fix should be
- How sure you are (certain / likely / unsure)
Then answer question 2. If you find nothing wrong in a file, say so.

## How to read the files (format only)
- A program has "slots" (requirement lines). type "all" = every listed course is required. type "choose" with n = choose n of the listed courses; if the label says "units", n is a number of course units. type "choose_group" = complete exactly one of the listed groups (a group may be two courses taken together).
- "max_per_department": at most that many courses from one department (department = the course prefix, e.g. SOC).
- "min_at_level", "min_at_exact_level": at least n courses at or above / exactly at a level (300 = 300-level).
- A major with "tracks" = its versions (concentrations). The plan uses the common "slots" plus the chosen track's slots.
- "total_units" on a one-course line = the course is taken several times (e.g. THR 051 is 0.25 unit; total_units 1.0 = four times).
- major-additions.json adds hand-made lines to a major. A line with "tracks" applies only in those versions. A line with "replaces": "67" takes the place of line 67 in those versions.
- slot-overrides.json corrects a line of the source program cards; "starts" is the start of the card text it corrects; "tracks" adds lines to named versions; "still_unmodelled" means the line is not counted.
- offering-overrides.json: "terms" = terms a course runs; "standing": "junior" = Year 3 or later, "senior" = Year 4; "by_year": 2 = must be taken in Year 1 or 2.
- "approximations" and "notes" are the builders' own explanations; check them too.


## File 1: Social Justice Leadership certificate (data/2026-27/certificates/social-justice-leadership-certificate.json)
~~~json
{
 "id": "social-justice-leadership-certificate",
 "name": "Social Justice Leadership (certificate)",
 "kind": "certificate",
 "source": "Catalogue 2026-27 pp.163-167 (Social Justice; catalogue text lines 8205-8432)",
 "page": 163,
 "quote": "SJ 161, 257, 402 and 403; two units of electives from the Defining Social Problems category, which may be from two different departments OR one course from a department and one from the SJ Category OR two courses that each have the Social Justice (SJ) prefix; two units of electives from the Addressing Social Problems category, which may be from two different departments OR one course from a department and one from the SJ category OR two courses that each have the Social Justice (SJ) prefix. Students may also petition to have appropriate Special Topics courses count toward their work in the program. Other requirements: Satisfactory completion of SJLP co-curricular components; completion of a liberal arts major.",
 "slots": [
  {"id": "required", "type": "all", "courses": ["SJ 161", "SJ 257", "SJ 402", "SJ 403"], "label": "SJ 161, 257, 402 and 403", "source": "certificate: catalogue pp.163-164"},
  {
   "id": "defining",
   "type": "choose",
   "n": 2,
   "courses": ["ANTH 162", "ANTH 222", "ANTH 228", "ANTH 233", "ANTH 238", "ANTH 242", "ANTH 243", "ANTH 311", "ANTH 325", "ANTH 336", "BUSN 328", "BUSN 333", "COM 161", "COM 325", "EDU 221", "EDU 231", "EDU 240", "EDU 254", "ENG 182", "ENG 183", "ENG 325", "ENG 332", "FRE 161", "GNDS 111", "GER 241", "GER 244", "GER 341", "GER 344", "HIS 173", "HIS 223", "HIS 229", "HIS 232", "HIS 348", "HIS 349", "HIS 361", "INS 161", "PHI 211", "PHI 237", "PLS 225", "PLS 232", "PSY 244", "PSY 346", "SOC 216", "SOC 228", "SOC 229", "SOC 318", "SOC 328", "SOC 336", "SOC 338", "SOC 348", "SPA 219", "THR 217", "THS 228", "THS 331", "SJ 412"],
   "max_per_department": 1,
   "label": "two units from the Defining Social Problems list (planner reading: not both from one department; SJ 412 as the SJ-prefix option)",
   "source": "certificate: catalogue pp.163-166"
  },
  {
   "id": "addressing",
   "type": "choose",
   "n": 2,
   "courses": ["ANTH 259", "ANTH 334", "BUSN 357", "COM 323", "COM 346", "COM 350", "ECO 161", "ECO 221", "ECO 223", "EDU 310", "EDU 312", "GER 245", "GER 345", "HIS 219", "PHI 264", "PLS 226", "SOC 235", "SOC 236", "SOC 237", "SOC 238", "SOC 241", "THS 111", "THS 222", "THS 239", "THS 325", "SJ 412"],
   "max_per_department": 1,
   "label": "two units from the Addressing Social Problems list (planner reading: not both from one department; SJ 412 as the SJ-prefix option)",
   "source": "certificate: catalogue pp.166-167"
  }
 ],
 "notes": ["ACCEPTANCE: the certificate is for students accepted into the Social Justice Leadership Program (catalogue p.163: 'After acceptance into the program ...'). Apply to the program; SJ 161, SJ 257 and SJ 412 also need the instructor's permission. It also requires completing a liberal arts major.", "NOT IN THE PLAN: the program's co-curricular components and skill-building workshops (catalogue p.163). Every participant also completes a paid internship; the catalogue does not say whether that is the SJ 257 Social Justice Internship or something extra. Ask the program.", "SJ 402 AND SJ 403: the requirement line names them, but the 2026-27 course listings have no SJ 402 or SJ 403 (they list SJ 412 Project Implementation). The plan shows them as printed and assumes 1 unit each (the catalogue gives no unit). Ask the program director (faculty: Hadley, Patterson) which courses they are.", "SHARED COURSES (planner judgement): the catalogue does not say whether a certificate course may also count toward the major, a minor or a Core Knowledge area. The plan lets the electives count toward the major and minors; toward a Core Knowledge area only when double counting with the Core is allowed, the same rule as for minors. Core Skills (SJ 161 carries S) count as usual. Ask the Registrar.", "ELECTIVES (planner reading): the catalogue allows two electives 'from two different departments OR one course from a department and one from the SJ Category OR two courses that each have the SJ prefix'; the plan reads this as not both from one department, and offers SJ 412 (the one SJ course outside the required list) as the SJ option. HIS 361 Genocide and SOC 229 Environmental Sociology are on the Defining list but have no 2026-27 listing, so the plan uses them only if nothing else fits. SOC/THS 235 and 236 are one course each, listed under Sociology. Special Topics courses may count by petition (not planned)."],
 "courses_not_in_catalogue": ["SJ 402", "SJ 403", "HIS 361", "SOC 229"],
 "list_typos": ["'TTHS 239' read as THS 239 (THS 239 is in the listings; TTHS is not a prefix)"],
 "courses_not_in_catalogue_note": "Printed in the program text but with no 2026-27 course description (same field name as the minor files).",
 "cross_listed": ["SOC 235 = THS 235 and SOC 236 = THS 236; listed under Sociology, so only the SOC numbers are in the Addressing list"]
}
~~~

## File 2: Elementary Education major, as built (data/2026-27/majors-auto/education-elementary-ba.json)
~~~json
{
 "id": "education-elementary-ba",
 "name": "Elementary Education (BA)",
 "auto": true,
 "source": "HC-PF card education-elementary-ba, section 3",
 "slots": [
  {"type": "all", "courses": ["EDU 221"], "id": "56", "source": "education-elementary-ba:56", "label": "Gateway course to the program (admission needs i"},
  {"type": "all", "courses": ["EDU 203", "EDU 231"], "id": "57", "source": "education-elementary-ba:57", "label": "Assessment and law"},
  {"type": "all", "courses": ["EDU 240", "EDU 241", "EDU 341"], "id": "58", "source": "education-elementary-ba:58", "label": "Literacy and children's literature"},
  {"type": "all", "courses": ["EDU 302", "EDU 304", "EDU 305", "EDU 308"], "id": "59", "source": "education-elementary-ba:59", "label": "Elementary methods"},
  {"type": "all", "courses": ["EDU 403"], "id": "60", "source": "education-elementary-ba:60", "label": "Assessment in a cultural context (taken with stu"},
  {"type": "all", "courses": ["EDU 461"], "id": "61", "source": "education-elementary-ba:61", "label": "Culminating experience"},
  {"type": "all", "courses": ["PSY 111"], "id": "62", "source": "education-elementary-ba:62", "label": "Psychology"},
  {"type": "choose", "n": 1, "courses": ["PSY 244", "PSY 247"], "id": "63", "source": "education-elementary-ba:63", "label": "Child or lifespan development (choose 1)"},
  {"type": "all", "courses": ["HF 101", "HF 105"], "id": "64", "source": "education-elementary-ba:64", "label": "Health and movement"},
  {"type": "all", "courses": ["EDU 172"], "id": "65", "source": "education-elementary-ba:65", "label": "Exploring the Arts"},
  {"type": "choose", "n": 1, "courses": ["BIO 165", "BIO 161"], "id": "66", "source": "education-elementary-ba:66", "label": "Biology (choose 1)"},
  {"type": "choose", "n": 1, "courses": ["HIS 225", "HIS 226", "HIS 229", "HIS 230", "HIS 231", "HIS 234", "HIS 330", "HIS 333", "HIS 334", "HIS 335", "HIS 336", "HIS 337"], "id": "67", "source": "education-elementary-ba:67", "label": "U.S. history cognate (choose 1) (course from ano"}
 ],
 "tracks": {
  "K-6 licensure": [
   {"type": "all", "courses": ["EDU 310", "EDU 456", "MAT 212", "EDU 213"], "label": "Added for K-6 licensure only (catalogue pp.91, 93: EDU 310, EDU 456 student teaching, MAT 212, and 'MAT 213 Elementary Math Concepts', listed as EDU 213)", "id": "68", "source": "education-elementary-ba:68"}
  ],
  "K-6 licensure + Mild Interventions licence (Teaching Diverse Learners)": [
   {"type": "all", "courses": ["EDU 310", "EDU 458", "MAT 212", "EDU 213"], "label": "Added for K-6 licensure, with EDU 458 Integrated Student Teaching in place of EDU 456 (catalogue p.92: EDU 458 'replaces EDU 455, 456, and 459 for the Mild Interventions candidate')", "id": "68-K6lice", "source": "education-elementary-ba:68"},
   {"type": "all", "courses": ["EDU 206", "EDU 207", "EDU 252", "EDU 254", "EDU 255", "EDU 256"], "label": "Teaching Diverse Learners courses (catalogue p.92: 'EDU 206, 207, 252, 254, 255 and 256'; 5 units, EDU 206 and 207 are 0.5 unit each)", "id": "69-K6lice", "source": "education-elementary-ba:69"}
  ],
  "K-6 licensure + Teaching Diverse Learners courses instead of a minor": [
   {"type": "all", "courses": ["EDU 310", "EDU 456", "MAT 212", "EDU 213"], "label": "Added for K-6 licensure only (catalogue pp.91, 93: EDU 310, EDU 456 student teaching, MAT 212, and 'MAT 213 Elementary Math Concepts', listed as EDU 213)", "id": "68-K6lice", "source": "education-elementary-ba:68"},
   {"type": "all", "courses": ["EDU 206", "EDU 207", "EDU 252", "EDU 254", "EDU 255", "EDU 256"], "label": "Teaching Diverse Learners courses (catalogue p.92: 'EDU 206, 207, 252, 254, 255 and 256'; 5 units, EDU 206 and 207 are 0.5 unit each)", "id": "69-K6lice", "source": "education-elementary-ba:69"}
  ],
  "K-6 licensure without a second major or Teaching Diverse Learners": [],
  "No teaching licence + Teaching Diverse Learners courses instead of a minor": [
   {"type": "all", "courses": ["EDU 206", "EDU 207", "EDU 252", "EDU 254", "EDU 255", "EDU 256"], "label": "Teaching Diverse Learners courses (catalogue p.92: 'EDU 206, 207, 252, 254, 255 and 256'; 5 units, EDU 206 and 207 are 0.5 unit each)", "id": "69-Noteac", "source": "education-elementary-ba:69"}
  ]
 },
 "unparsed": [
  {"groupId": "education-elementary-ba:69", "text": "Minor in an approved liberal arts area (not needed with a second major or the Teaching Diverse Learners Program): a minor of 5-6 courses, depending on the area selected.", "reason": "needs a second major or minor chosen by the student"}
 ],
 "approximations": [
  {"groupId": "education-elementary-ba:67", "notes": ["CARD NOTE: The catalogue list also names HIS 227, which has no 2026-27 course entry, and allows \"other U.S. history courses by petition\"."]},
  {
   "groupId": "education-elementary-ba:68",
   "notes": ["HAND CORRECTION (not read by the converter): Independent catalogue check (Nov 30, 2026): catalogue p.93 adds 'MAT 213 Elementary Math Concepts' to the K-6 licensure requirements; the course is listed as EDU 213 Elementary Math Concepts (catalogue line 4698), so EDU 213 is planned. Teaching Diverse Learners versions (catalogue p.92): with the Mild Interventions licence, EDU 458 Integrated Student Teaching takes the place of EDU 456; without that licence, EDU 456 stays ('Students may complete the mild interventions courses in place of a minor and choose not to become licensed in mild interventions by not completing student teaching in EDU 458')."]
  },
  {
   "groupId": "education-elementary-ba:69",
   "notes": ["HAND CORRECTION (not read by the converter): Teaching Diverse Learners versions only: the six Teaching Diverse Learners courses take the place of the minor (catalogue p.93: a minor is required 'except for students who complete a second major or the Teaching Diverse Learners Program'). In the other versions the minor stays a line the student fills by choosing a minor."]
  }
 ]
}
~~~

## File 3: Hand additions for the Elementary Education major (major-additions.json, entry "education-elementary-ba")
~~~json
{
 "track_labels": {"K-6 licensure without a second major or Teaching Diverse Learners": "No teaching licence (no student teaching; a minor is required)", "K-6 licensure": "K-6 licensure (a minor is required)"}
}
~~~

## File 4: Secondary Education major, as built (data/2026-27/majors-auto/education-secondary-ba.json)
~~~json
{
 "id": "education-secondary-ba",
 "name": "Secondary Education (BA)",
 "auto": true,
 "source": "HC-PF card education-secondary-ba, section 3",
 "slots": [
  {"type": "all", "courses": ["EDU 221"], "id": "54", "source": "education-secondary-ba:54", "label": "Gateway course to the program (admission needs i"},
  {"type": "all", "courses": ["EDU 203", "EDU 226", "EDU 231"], "id": "55", "source": "education-secondary-ba:55", "label": "Assessment, technology, law and ethics"},
  {"type": "all", "courses": ["EDU 241"], "id": "56", "source": "education-secondary-ba:56", "label": "Science of reading"},
  {"type": "all", "courses": ["EDU 252", "EDU 255"], "id": "57", "source": "education-secondary-ba:57", "label": "Professional collaboration and classroom managem"},
  {"type": "all", "courses": ["EDU 314", "EDU 315"], "id": "58", "source": "education-secondary-ba:58", "label": "Methods for middle school and high school"},
  {"type": "choose", "n": 1, "courses": ["EDU 332", "EDU 333", "EDU 334", "EDU 335", "EDU 336", "EDU 337", "EDU 338"], "id": "59", "source": "education-secondary-ba:59", "label": "Content-area methods \"33X\" (choose 1)"},
  {"type": "all", "courses": ["EDU 403"], "id": "60", "source": "education-secondary-ba:60", "label": "Assessment in a cultural context (taken with stu"},
  {"type": "all", "courses": ["EDU 461"], "id": "61", "source": "education-secondary-ba:61", "label": "Culminating experience"},
  {"type": "all", "courses": ["PSY 111"], "id": "62", "source": "education-secondary-ba:62", "label": "Psychology cognate (course from another departme"},
  {"type": "choose", "n": 1, "courses": ["PSY 244", "PSY 247"], "id": "63", "source": "education-secondary-ba:63", "label": "Child or lifespan development cognate (choose 1)"}
 ],
 "tracks": {
  "5-12 licensure": [
   {"type": "all", "courses": ["EDU 312"], "id": "65", "source": "education-secondary-ba:65", "label": "Added for 5-12 licensure only (the catalogue cal"},
   {"type": "all", "courses": ["EDU 455"], "id": "66-512lic", "source": "education-secondary-ba:66", "label": "Student teaching"}
  ],
  "P-12 licensure": [
   {"type": "all", "courses": ["EDU 459"], "id": "66-P12lic", "source": "education-secondary-ba:66", "label": "Student teaching"}
  ],
  "5-12 licensure + Mild Interventions licence (Teaching Diverse Learners)": [
   {"type": "all", "courses": ["EDU 458"], "label": "Integrated Student Teaching (catalogue p.92: EDU 458 'replaces EDU 455, 456, and 459 for the Mild Interventions candidate')", "id": "66-512lica", "source": "education-secondary-ba:66"},
   {"type": "all", "courses": ["EDU 312"], "label": "Urban Teaching in the Secondary School (certification, catalogue p.91)", "id": "66-512licb", "source": "education-secondary-ba:66"},
   {"type": "all", "courses": ["EDU 206", "EDU 207", "EDU 254", "EDU 256"], "label": "Teaching Diverse Learners courses (catalogue p.92: EDU 206, 207, 252, 254, 255, 256; EDU 252 and 255 are already major courses)", "id": "66-512licc", "source": "education-secondary-ba:66"}
  ],
  "P-12 licensure + Mild Interventions licence (Teaching Diverse Learners)": [
   {"type": "all", "courses": ["EDU 458"], "label": "Integrated Student Teaching (catalogue p.92: EDU 458 'replaces EDU 455, 456, and 459 for the Mild Interventions candidate')", "id": "66-P12lica", "source": "education-secondary-ba:66"},
   {"type": "all", "courses": ["EDU 206", "EDU 207", "EDU 254", "EDU 256"], "label": "Teaching Diverse Learners courses (catalogue p.92: EDU 206, 207, 252, 254, 255, 256; EDU 252 and 255 are already major courses)", "id": "66-P12licb", "source": "education-secondary-ba:66"}
  ]
 },
 "unparsed": [
  {"groupId": "education-secondary-ba:64", "text": "Paired content major (required for certification): a dual major in a liberal arts teaching content. Note: the catalogue lists the approved content areas in two places that do not match; ask the Education Department for the current approved list.", "reason": "needs a second major or minor chosen by the student"}
 ],
 "approximations": [
  {"groupId": "education-secondary-ba:59", "notes": ["HAND CORRECTION (not read by the converter): Reviewer-checked: the card prints the seven courses EDU 332-338 and does not say which fits which content area; modelled as any one of the seven (all are 1 unit)."]},
  {
   "groupId": "education-secondary-ba:66",
   "notes": ["HAND CORRECTION (not read by the converter): Card line: EDU 455 for the 5-12 licensure route and EDU 459 for the P-12 route (4 units each in the catalogue). Modelled as one course per route. Mild Interventions dual licence versions (catalogue p.92): EDU 458 Integrated Student Teaching takes the place of EDU 455 or EDU 459, and EDU 206, 207, 254, 256 are added (EDU 252 and 255 are already major courses). Planner judgement: the certification courses EDU 312 and EDU 499 stay, because the program 'accompanies one of the other teacher preparation programs'; the catalogue's dual-licence list does not repeat them (open question in docs/registrar-questions.md)."]
  }
 ]
}
~~~

## File 5: Hand additions for the Secondary Education major (major-additions.json, entry "education-secondary-ba")
~~~json
{
 "slots": [
  {
   "id": "add-edu499-cert",
   "type": "all",
   "courses": ["EDU 499"],
   "tracks": ["5-12 licensure", "P-12 licensure", "5-12 licensure + Mild Interventions licence (Teaching Diverse Learners)", "P-12 licensure + Mild Interventions licence (Teaching Diverse Learners)"],
   "label": "Major Comprehensive Evaluation, required for certification (catalogue p.91: certification requires '... EDU 226, 252, 255, 461 and EDU 499')",
   "source": "catalogue p.91"
  },
  {"id": "add-edu312-p12", "type": "all", "courses": ["EDU 312"], "tracks": ["P-12 licensure", "P-12 licensure + Mild Interventions licence (Teaching Diverse Learners)"], "label": "Urban Teaching in the Secondary School (catalogue p.92: P-12 certification 'otherwise is the same as the Secondary Education certification requirements', which include EDU 312)", "source": "catalogue p.91-92"}
 ],
 "approximations": ["Certification names PSY 244 (catalogue p.91), while the major line allows PSY 244 or PSY 247; licensure plans should take PSY 244. Found by the independent catalogue check, Nov 30, 2026.", "Mild Interventions dual licence versions: the catalogue says secondary candidates 'must complete the science of reading courses and achieve a literacy endorsement'; the only course titled Science of Reading is EDU 241, which the major already requires. Ask the Education Department whether more courses (e.g. EDU 341) are needed."]
}
~~~

## File 6: Environmental Science major, as built (data/2026-27/majors-auto/environmental-science-ba.json)
~~~json
{
 "id": "environmental-science-ba",
 "name": "Environmental Science (BA)",
 "auto": true,
 "source": "HC-PF card environmental-science-ba, section 3",
 "slots": [
  {"type": "all", "courses": ["ENV 201"], "id": "64", "source": "environmental-science-ba:64", "label": "Seminar (first or second year, Winter Term only)"},
  {"type": "all", "courses": ["ENV 265"], "id": "65", "source": "environmental-science-ba:65", "label": "Foundation"},
  {"type": "all", "courses": ["ENV 401"], "id": "66", "source": "environmental-science-ba:66", "label": "Senior seminar (senior year, Winter Term only)"},
  {"type": "choose", "n": 1, "courses": ["ENV 457", "ENV 471"], "id": "67", "source": "environmental-science-ba:67", "label": "Culminating experience (choose 1)"}
 ],
 "tracks": {
  "Environmental Biology": [
   {"type": "all", "courses": ["BIO 161", "BIO 185", "BIO 221", "BIO 231"], "id": "68", "source": "environmental-science-ba:68", "label": "Core biology"},
   {
    "type": "choose",
    "n": 4,
    "courses": ["BIO 214", "BIO 225", "BIO 227", "BIO 234", "BIO 235", "BIO 312", "BIO 313", "BIO 314", "BIO 315", "BIO 316", "BIO 317", "BIO 332", "BIO 333", "BIO 335"],
    "min_at_exact_level": [
     {"level": 300, "n": 2}
    ],
    "id": "69",
    "source": "environmental-science-ba:69",
    "label": "Four more biology (choose 4, two at 300-level)"
   },
   {"type": "all", "courses": ["CHE 161"], "id": "70", "source": "environmental-science-ba:70", "label": "Chemistry cognate (course from another departmen"},
   {"type": "choose", "n": 1, "courses": ["GEO 167", "GEO 168", "GEO 222", "GEO 235"], "id": "71", "source": "environmental-science-ba:71", "label": "Geology cognate (choose 1) (course from another "}
  ],
  "Environmental Geology": [
   {"type": "choose", "n": 1, "courses": ["GEO 167", "GEO 168"], "id": "80", "source": "environmental-science-ba:80", "label": "Introductory geology (any GEO 16X course)"},
   {"type": "all", "courses": ["GEO 235"], "id": "81", "source": "environmental-science-ba:81", "label": "Earth processes"},
   {
    "type": "choose",
    "n": 5,
    "courses": ["GEO 222", "GEO 225", "GEO 240", "GEO 263", "GEO 324", "GEO 321", "GEO 328", "GEO 335", "GEO 337"],
    "min_at_level": [
     {"level": 300, "n": 2}
    ],
    "id": "82",
    "source": "environmental-science-ba:82",
    "label": "Five more geology (choose 5, two at 300+)"
   },
   {"type": "choose", "n": 1, "courses": ["GEO 168", "GEO 337", "GEO 240"], "id": "83", "source": "environmental-science-ba:83", "label": "Field course (choose 1)"},
   {"type": "all", "courses": ["CHE 161"], "id": "84", "source": "environmental-science-ba:84", "label": "Chemistry cognate (course from another departmen"},
   {"type": "choose", "n": 1, "courses": ["BIO 161", "BIO 165"], "id": "85", "source": "environmental-science-ba:85", "label": "Biology cognate (choose 1) (course from another "},
   {"type": "all", "courses": ["ENV 496"], "id": "86", "source": "environmental-science-ba:86", "label": "Comprehensive evaluation"}
  ],
  "Geochemistry": [
   {"type": "choose", "n": 1, "courses": ["GEO 167", "GEO 168"], "id": "80", "source": "environmental-science-ba:80", "label": "Introductory geology (any GEO 16X course)"},
   {"type": "all", "courses": ["CHE 161", "CHE 185", "CHE 221", "CHE 222", "CHE 225"], "id": "95", "source": "environmental-science-ba:95", "label": "Chemistry core"},
   {"type": "choose", "n": 1, "courses": ["CHE 311", "CHE 324", "CHE 325", "CHE 341"], "id": "96", "source": "environmental-science-ba:96", "label": "One more chemistry (choose 1)"},
   {"type": "all", "courses": ["GEO 225"], "id": "97", "source": "environmental-science-ba:97", "label": "Geology"},
   {
    "type": "choose",
    "n": 2,
    "courses": ["GEO 235", "GEO 321", "GEO 328", "GEO 335", "GEO 337"],
    "min_at_level": [
     {"level": 300, "n": 1}
    ],
    "id": "99",
    "source": "environmental-science-ba:99",
    "label": "Two more geology (choose 2, one at 300+)"
   },
   {"type": "choose", "n": 1, "courses": ["GEO 168", "GEO 240", "GEO 337"], "id": "100", "source": "environmental-science-ba:100", "label": "Field course (choose 1)"}
  ],
  "Geophysics": [
   {"type": "choose", "n": 1, "courses": ["GEO 167", "GEO 168"], "id": "80", "source": "environmental-science-ba:80", "label": "Introductory geology (any GEO 16X course)"},
   {"type": "choose", "n": 1, "courses": ["GEO 168", "GEO 240", "GEO 337"], "id": "100", "source": "environmental-science-ba:100", "label": "Field course (choose 1)"},
   {"type": "choose", "n": 1, "courses": ["PHY 161", "PHY 162"], "id": "109", "source": "environmental-science-ba:109", "label": "Physics I (choose 1)"},
   {"type": "choose", "n": 1, "courses": ["PHY 185", "PHY 186"], "id": "110", "source": "environmental-science-ba:110", "label": "Physics II (choose 1)"},
   {"type": "all", "courses": ["PHY 320", "PHY 331"], "id": "111", "source": "environmental-science-ba:111", "label": "Upper physics"},
   {"type": "choose", "n": 1, "courses": ["AST 166", "PHY 332", "PHY 341"], "id": "112", "source": "environmental-science-ba:112", "label": "One of (choose 1)"},
   {"type": "all", "courses": ["GEO 324"], "id": "113", "source": "environmental-science-ba:113", "label": "Geology"},
   {
    "type": "choose",
    "n": 2,
    "courses": ["GEO 328", "GEO 335", "GEO 337"],
    "min_at_level": [
     {"level": 300, "n": 1}
    ],
    "id": "115",
    "source": "environmental-science-ba:115",
    "label": "Two more geology (choose 2, one at 300+)"
   },
   {"type": "all", "courses": ["MAT 121"], "id": "117", "source": "environmental-science-ba:117", "label": "Math cognate (course from another department)"}
  ]
 },
 "unparsed": [],
 "approximations": [
  {"groupId": "environmental-science-ba:67", "notes": ["the text also allows something outside the listed courses (e.g. 'or equivalent', 'also any ...', 'may instead take ...'); only the listed courses are modelled, so this plan may be stricter than needed"]},
  {"groupId": "environmental-science-ba:70", "notes": ["the text also allows something outside the listed courses (e.g. 'or equivalent', 'also any ...', 'may instead take ...'); only the listed courses are modelled, so this plan may be stricter than needed"]},
  {"groupId": "environmental-science-ba:71", "notes": ["HAND CORRECTION (not read by the converter): 'GEO 16X' read as GEO 167 or 168 (the 16X courses with a 2026-27 entry), plus GEO 222 and GEO 235 as printed."]},
  {"groupId": "environmental-science-ba:80", "notes": ["HAND CORRECTION (not read by the converter): The card names GEO 167 and GEO 168 as the 16X courses with a 2026-27 entry."]},
  {"groupId": "environmental-science-ba:83", "notes": ["CARD NOTE: The catalogue does not say whether the field course counts as one of the geology courses already listed or as an extra course; ask the department."]},
  {"groupId": "environmental-science-ba:85", "notes": ["the text also allows something outside the listed courses (e.g. 'or equivalent', 'also any ...', 'may instead take ...'); only the listed courses are modelled, so this plan may be stricter than needed"]},
  {"groupId": "environmental-science-ba:96", "notes": ["HAND CORRECTION (not read by the converter): CHE 351 is printed but has no 2026-27 catalogue entry; it is left out and the four other options are modelled. If CHE 351 exists it could only add an option."]},
  {"groupId": "environmental-science-ba:100", "notes": ["CARD NOTE: The catalogue does not say whether the field course counts as one of the geology courses already listed or as an extra course; ask the department."]}
 ]
}
~~~

## File 7: Hand additions for Environmental Science (major-additions.json, entry "environmental-science-ba")
~~~json
{
 "slots": [
  {
   "id": "add-env-culminating",
   "replaces": "67",
   "type": "choose_group",
   "groups": [
    [
     ["ENV 457"]
    ],
    [
     ["ENV 471"]
    ],
    [
     ["ENV 408"],
     ["ENV 409"]
    ]
   ],
   "tracks": ["Geochemistry", "Geophysics"],
   "label": "Culminating experience: ENV 408-409, ENV 457 or ENV 471 (catalogue p.109: 'either ENV 408-409*, ENV 457 or ENV 471'; '* The ENV 408-409 option is only available to majors in the Environmental Geochemistry or Environmental Geophysics tracks')",
   "source": "catalogue p.109"
  }
 ],
 "approximations": ["ENV 408 and ENV 409 are the two halves of one senior thesis (catalogue: each is 0.50 unit, 'combined with' the other), so ENV 409 is planned in a later term than ENV 408 (planner judgement, as for PHY 408-409)."]
}
~~~

## File 8: Courses a program requires more than once
~~~json
{
 "theatre-ba (major), line 52": {"type": "all", "courses": ["THR 051"], "total_units": 1.0, "id": "52", "source": "theatre-ba:52", "label": "Theatre Laboratory production practicum (0.25 un"},
 "theatre-minor (whole file)": {
  "id": "theatre-minor",
  "name": "Theatre",
  "source": "Catalogue 2026-27 p.173",
  "page": 173,
  "quote": "Minor: 051 (.25; must take two times for a total of .5 unit); choice of 114, 122 or 222; 121; 125; 305 (0.5 unit); one other Theatre course.",
  "slots": [
   {"id": "lab", "type": "all", "courses": ["THR 051"], "label": "THR 051 twice (0.5 unit)", "total_units": 0.5, "source": "theatre-minor: catalogue p.173"},
   {"id": "history", "type": "choose", "n": 1, "courses": ["THR 114", "THR 122", "THR 222"], "label": "THR 114, 122 or 222", "source": "theatre-minor: catalogue p.173"},
   {"id": "required", "type": "all", "courses": ["THR 121", "THR 125", "THR 305"], "label": "THR 121, 125, 305", "source": "theatre-minor: catalogue p.173"},
   {"id": "other", "type": "choose", "n": 1, "departments": ["THR"], "label": "one other Theatre course", "include_named": true, "exclude": ["THR 051", "THR 121", "THR 125", "THR 305"], "source": "theatre-minor: catalogue p.173"}
  ],
  "not_with_majors": ["theatre-ba"],
  "courses_not_in_catalogue": []
 },
 "physics-ba (major), line 59": {"type": "all", "courses": ["PHY 301"], "total_units": 0.5, "id": "59", "source": "physics-ba:59", "label": "Physics Seminar (two terms; 0.25 unit each)"},
 "latin-ba (major), correction of line 55 (slot-overrides.json 'latin-ba:55')": {
  "starts": "Four 300-level Latin courses (choose 4)",
  "note": "OPEN RULE: only three 300-level LAT courses have a catalogue entry (320, 321, 324); LAT 321 and 324 say 'Course can be repeated for credit'. Modelled as all three plus one repeat of LAT 321 (the same unit cost as repeating 324). Ask the Registrar how the fourth course is met.",
  "slots": [
   {"type": "all", "courses": ["LAT 320", "LAT 324"]},
   {"type": "all", "courses": ["LAT 321"], "total_units": 2.0}
  ]
 }
}
~~~

## File 9: Timing rules added for single courses (offering-overrides.json, entries PHY 301, MAT 461, PHI 351, ENV 201, ENV 401)
~~~json
{
 "PHY 301": {"terms": null, "pattern": "standing_only", "standing": "junior", "text": "Open to junior and senior majors and minors in physics.", "source": "2026-27 catalogue, PHY 301 course description (line 7661); not a 'Prerequisite:' sentence, so the prerequisite reader misses it"},
 "MAT 461": {"terms": null, "pattern": "standing_only", "standing": "junior", "text": "Prerequisite: Open to junior and senior math majors.", "source": "2026-27 catalogue, MAT 461 course description (line 7076); the prerequisite reader keeps 'Open to junior' as an unchecked piece"},
 "PHI 351": {"terms": null, "pattern": "standing_only", "standing": "junior", "text": "May be taken junior or senior year.", "source": "2026-27 catalogue, PHI 351 course description (line 7569); read as junior standing (planner judgement: the sentence names only the junior and senior years)"},
 "ENV 201": {"terms": ["WINTER"], "pattern": "stated_terms", "by_year": 2, "text": "Offered Winter Term only. Must first be taken by students in the freshman or sophomore year.", "source": "2026-27 catalogue p.109, ENV 201 course description (line 5470) and the major line 'ENV 201 (must be taken in the freshman or sophomore year)' (line 5419)"},
 "ENV 401": {"terms": ["WINTER"], "pattern": "stated_terms", "standing": "senior", "text": "Offered Winter Term only. Must be taken in the senior year.", "source": "2026-27 catalogue p.109, ENV 401 course description and the major line 'ENV 401 (must be taken in the senior year)' (line 5419-5420)"}
}
~~~
