"""Write one requirement file per minor (data/2026-27/minors/<id>.json) from the 2026-27 catalogue's "Minor:" sentences.

Each file keeps the catalogue sentence word for word ("quote"), its PDF page, the requirement lines the engine and the
oracle use ("slots", same format as majors), and anything not modelled ("unparsed") or modelled loosely
("approximations"). The quote is copied from the catalogue text by this script, not typed, so a reviewer can compare.
Extra slot fields used only by minors:
  max_per_department  no more than N courses from one department ("no more than two of which can be from the same department")
  min_departments     courses from at least N departments ("in three different disciplines")
  max_from            {"courses": [...], "n": N}: at most N of these courses count ("Either 243 or 220 (not both)")
Program fields:
  placeholders        courses the catalogue requires but does not name (e.g. "three others drawn from the list below",
                      when no list is printed); each counts as one unit so the free-course number is not too high
  max_shared          the minor's own overlap limit; courses specifically required by the major do not count against it
  not_with_majors     majors in the same discipline (catalogue: "A student may not elect a minor in the discipline in
                      which he or she is majoring"); which majors share a discipline is a judgement, recorded per minor
Usage: python3 scripts/build-minors.py
"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "data", "2026-27")
TEXT = " ".join(open(os.path.join(D, "catalogue-2026-27.txt")).read().split())
CAT = json.load(open(os.path.join(D, "catalogue-courses.json")))
GENERIC = re.compile(r"directed study|internship|special topics|senior thesis|independent study|research|practicum|student teaching|tutorial", re.I)  # "topics in" removed Dec 2 2026 (regular courses CLA 224, 345, 353, CS 320, HIS 353)
OUT = os.path.join(D, "minors"); os.makedirs(OUT, exist_ok=True)
NOT_FOR = json.load(open(os.path.join(D, "not-for-major.json")))  # "Does not count toward the major or minor"

def quote(start, end):
    """The catalogue words from `start` through `end` (both must occur; the first `start` after the minors list)."""
    i = TEXT.find(start, TEXT.find("Opportunity for a Minor") + 3000)
    assert i >= 0, start
    j = TEXT.find(end, i)
    assert j >= 0 and j - i < 2500, (start, end)
    return TEXT[i:j + len(end)]

def level_list(dept, min_level=0, max_level=999, extra=(), exclude=()):
    """Full-unit, non-generic catalogue courses of one department in a level range (for lists like "CS 200+ or GEO 221")."""
    out = [c for c, v in CAT.items() if c.split()[0] == dept and min_level <= int(c.split()[1][0]) * 100 <= max_level
           and v["units"] >= 1 and not GENERIC.search(v["title"]) and c not in exclude and c not in NOT_FOR]
    return sorted(out) + [c for c in extra if c not in out]

def all_(sid, courses, label, **kw): return {"id": sid, "type": "all", "courses": courses, "label": label, **kw}
def choose(sid, n, courses, label, **kw): return {"id": sid, "type": "choose", "n": n, "courses": courses, "label": label, **kw}
def dept(sid, n, depts, label, **kw): return {"id": sid, "type": "choose", "n": n, "departments": depts, "label": label, **kw}
def C(dep, *nums): return [f"{dep} {n}" for n in nums]

SAME = "Except for courses specifically required for the student’s major, no more than one of these courses may be counted toward this minor and either a major or another minor."
minors = []
def minor(mid, name, page, q, slots, **kw):
    for s in slots: s.setdefault("source", f"{mid}: catalogue p.{page}")
    minors.append({"id": mid, "name": name, "source": f"Catalogue 2026-27 p.{page}", "page": page, "quote": q, "slots": slots, **kw})

minor("anthropology-minor", "Anthropology", 54, quote("Minor: Anthropology courses", "Total of 5 minor courses."), [
    all_("intro", ["ANTH 162"], "ANTH 162"),
    choose("theory", 1, C("ANTH", 222, 325, 424), "one of 222, 325 or 424"),
    choose("comparative", 1, C("ANTH", 259, 311, 316, 332, 333, 334, 336), "a comparative topics course"),
    choose("area", 1, C("ANTH", 223, 233, 238, 242, 243), "a geographical area course"),
    dept("other", 1, ["ANTH"], "one more Anthropology course", include_named=True, exclude=["ANTH 162"])],
    not_with_majors=["anthropology-ba"])

minor("archaeology-minor", "Archaeology", 57, quote("Minor: Required courses – CLA 228", "Total of 5 minor courses."), [
    all_("required", ["CLA 228", "ANTH 162"], "CLA 228 and ANTH 162"),
    choose("geology", 1, ["GEO 167", "GEO 168"], "GEO 167 or GEO 168"),
    choose("electives", 2, ["ARTH 210", "ARTH 335", "ARTH 339", "CLA 225", "CLA 345", "GEO 222", "GEO 240", "GEO 337"], "two electives, one at the 300 level", min_at_level=[{"level": 300, "n": 1}])],
    max_shared=1, max_shared_source=SAME,
    approximations=["Electives: the catalogue's list 'includes but is not limited to' these courses; only the listed ones are planned."])

minor("art-minor", "Art", 58, quote("Art minor: 126, 171, 172", "for a total of 5 minor courses."), [
    all_("required", C("ARTD", 126, 171, 172), "ARTD 126, 171, 172"),
    dept("electives", 2, ["ARTD"], "two more art electives")],
    not_with_majors=["art-and-design-ba"])

minor("design-minor", "Design", 58, quote("Design minor: 171, 210", "Total of 5 minor courses."), [
    all_("required", C("ARTD", 171, 210), "ARTD 171 and 210"),
    choose("three", 3, ["ARTD 224", "ARTD 310", "ARTD 410", "COM 242"], "three of ARTD 224, 310, 410, COM 242")],
    not_with_majors=["art-and-design-ba"])

minor("art-history-minor", "Art History", 61, quote("Minor: ARTH 112; plus four", "Total of 5 minor courses."), [
    all_("required", ["ARTH 112"], "ARTH 112"),
    dept("more", 4, ["ARTH"], "four more art history courses")],
    not_with_majors=["art-history-ba"])

ASIAN = ["ARTH 111", "ARTH 210", "ARTH 212", "ARTH 348", "HIS 266", "HIS 267", "HIS 362", "HIS 364", "HIS 367", "PHI 222", "PHI 240", "PHI 241", "PHI 242", "PHI 244", "PHI 246", "PHI 247", "PHI 322"]
minor("asian-studies-minor", "Asian Studies", 64, quote("Minor: At least five course units, selected from among the following, no more than two", "or to any two minors."), [
    choose("five", 5, ASIAN, "five courses from the list, no more than two from one department", max_per_department=2)],
    max_shared=1, max_shared_source="Except for minor courses specifically required for a student’s major, no more than one course may be counted toward both a major and a minor or to any two minors.")

minor("biochemistry-minor", "Biochemistry", 65, quote("Minor: CHE 225; CHE 341", "Total of 6 minor courses."), [
    all_("required", ["CHE 225", "CHE 341", "CHE 342", "BIO 221", "BIO 336"], "CHE 225, 341, 342, BIO 221, 336"),
    choose("bio", 1, ["BIO 314", "BIO 333"], "BIO 314 or BIO 333")],
    max_shared=1, max_shared_source=SAME, not_with_majors=["biochemistry-ba"])

minor("biology-minor", "Biology", 66, quote("Minor: Biology courses – 161 or equivalent", "Total of 5 minor courses."), [
    all_("required", ["BIO 161", "BIO 185"], "BIO 161 and 185"),
    dept("more", 3, ["BIO"], "three more Biology courses", exclude=C("BIO", 301, 302, 307, 308, 309, 370, 380))],
    not_with_majors=["biology-ba", "biology-bs", "biochemistry-ba"], not_with_majors_source="p.65: Students majoring or minoring in Chemistry or Biology may not also major in Biochemistry.")

minor("business-minor", "Business", 69, quote("Minor: Business courses – 211; 325; 327", "ECO 113, 114 or 161."), [
    all_("required", C("BUSN", 211, 325, 327, 411), "BUSN 211, 325, 327, 411"),
    choose("internship-or-alternative", 1, C("BUSN", 357, 323, 326, 329, 351), "BUSN 357 or one of 323, 326, 329, 351"),
    dept("elective", 1, ["BUSN"], "one more Business elective", include_named=True, exclude=C("BUSN", 211, 325, 327, 411)),
    choose("eco-cognate", 1, ["ECO 113", "ECO 114", "ECO 161"], "one of ECO 113, 114 or 161")],
    not_with_majors=["business-ba"])

minor("chemistry-minor", "Chemistry", 73, quote("Minor - Chemistry: Chemistry courses", "Total of 6 minor courses."), [
    all_("required", C("CHE", 161, 185, 221, 222, 225), "CHE 161, 185, 221, 222, 225"),
    dept("300", 1, ["CHE"], "one more at the 300 level", only_level=300)],
    not_with_majors=["chemistry-ba", "chemistry-bs", "biochemistry-ba"], not_with_majors_source="p.65: Students majoring or minoring in Chemistry or Biology may not also major in Biochemistry.")

minor("classics-minor", "Classics", 76, quote("Minor: CLA 225; CLA 251 or CLA 252", "Total of 5 minor courses."), [
    all_("required", ["CLA 225"], "CLA 225"),
    choose("history", 1, ["CLA 251", "CLA 252"], "CLA 251 or CLA 252"),
    dept("more", 3, ["CLA", "LAT", "GRE"], "three more Classical Studies, Latin or Greek courses, one at the 300 level",
         exclude=["LAT 115", "LAT 116", "GRE 115", "GRE 116", "CLA 225"], include_named=True, min_at_exact_level=[{"level": 300, "n": 1}])],  # "one of which must be at the 300-level" (GPT review 5-F10)
    max_shared=1, max_shared_source=SAME, not_with_majors=["classical-studies-ba"])

minor("communication-minor", "Communication", 80, quote("Minor: Any five Communication units.", "Minor: Any five Communication units."), [
    dept("five", 5, ["COM"], "any five Communication units")],
    not_with_majors=["communication-ba"])

CSALT = ["GEO 221", "MAT 220", "MAT 243"]
minor("computer-science-minor", "Computer Science", 84, quote("Minor: Computer Science courses—220; 223", "Total of 5 minor courses."), [
    all_("required", ["CS 220", "CS 223"], "CS 220 and 223"),
    choose("more", 3, level_list("CS", 200, 400, extra=["CS 320", "CS 321"] + CSALT, exclude=["CS 220", "CS 223", "CS 461"]), "three more CS units at the 200 level or above (one may be GEO 221, MAT 220 or MAT 243)",
           max_from={"courses": CSALT, "n": 1})],
    approximations=["Special topics, directed study, internship and thesis courses (CS 260, 307, 357, 360, 370, 408, 409, 471) are not planned; they need permission or a topic decision. CS 461 is left out: it requires being a computer science major (catalogue p.87)."],
    not_with_majors=["computer-science-ba", "computer-science-bs"])

minor("creative-writing-minor", "Creative Writing", 87, quote("Minor: One course in modern and contemporary literature", "Total of five courses."), [
    choose("modern", 1, ["ENG 321", "ENG 322", "ENG 336"], "one of ENG 321, 322, 336"),
    choose("writing", 4, ["COM 246", "ENG 161", "ENG 252", "ENG 253", "ENG 355", "ENG 343", "THR 343", "ENG 358", "THR 345", "THR 346", "ENG 251", "COM 251"], "four writing courses from the list")],
    max_shared=1, max_shared_source="No more than one course may be counted toward both a major and a minor or towards any two minors.")

minor("economics-minor", "Economics", 89, quote("Minor: Economics courses – 113 and 114", "Total of 6 minor courses."), [
    all_("principles", ["ECO 113", "ECO 114"], "ECO 113 and 114 (by end of sophomore year)"),
    choose("intermediate", 1, ["ECO 213", "ECO 214"], "ECO 213 or 214"),
    dept("more", 3, ["ECO"], "three more Economics courses, not ECO 257", include_named=True, exclude=["ECO 113", "ECO 114", "ECO 257"])],
    not_with_majors=["economics-ba"])

minor("education-minor", "Education", 94, quote("Minor: EDU 221; EDU 231; EDU 252", "Total of 6 minor courses"), [
    all_("required", ["EDU 221", "EDU 231", "EDU 252", "PSY 111", "PSY 244", "SOC 164"], "EDU 221, 231, 252, PSY 111, 244, SOC 164")],
    not_with_majors=["education-elementary-ba", "education-secondary-ba", "education-studies-ba"])

minor("english-minor", "English", 103, quote("Minor: English courses – Five courses.", "Total of 5 minor courses."), [
    dept("five", 5, ["ENG"], "five English courses, at most one 100-level, at most two of 243-247", max_100_level=1,
         max_from={"courses": C("ENG", 243, 244, 245, 246, 247), "n": 2})],
    not_with_majors=["english-ba"])

minor("environmental-science-minor", "Environmental Science", 109, quote("Minor: ENV 201(must first be taken", "Total of 5.5 courses."), [
    all_("seminars", ["ENV 201", "ENV 265", "ENV 401"], "ENV 201, 265, 401"),
    dept("science", 4, ["BIO", "CHE", "GEO", "PHY", "AST"], "four natural science courses, at most two 16X",
         max_from={"courses": ["AST 165", "AST 166", "BIO 160", "BIO 161", "BIO 165", "CHE 160", "CHE 161", "GEO 160", "GEO 167", "GEO 168", "PHY 161", "PHY 162"], "n": 2},  # "no more than two 16X courses", not all 100-level (GPT review 5-F22)
         # "Students majoring in a natural science discipline must focus coursework for the minor in natural science disciplines
         # other than the major discipline" (p.109): planned as none from the major's own department (GPT audit Dec 1 2026)
         exclude_departments_for_majors={"biology-ba": ["BIO"], "biology-bs": ["BIO"], "chemistry-ba": ["CHE"], "chemistry-bs": ["CHE"],
                                         "biochemistry-ba": ["BIO", "CHE"], "geology-ba": ["GEO"], "geology-bs": ["GEO"], "physics-ba": ["PHY", "AST"]})],
    not_with_majors=["environmental-science-ba"],
    approximations=["Natural science majors: 'must focus coursework for the minor in natural science disciplines other than the major discipline' (p.109) is planned as no science course from the major's own department; the catalogue does not say how strict 'focus' is, so the advisor may allow one.", "ENV 401 must be taken in the senior year and ENV 201 in Years 1-2 (catalogue pp.109-110); the term plan places them so."])

minor("environmental-studies-minor", "Environmental Studies", 110, quote("Minor: Six course units: ENV 265", "can also meet the student’s Hanover Core or CCRs/ACEs courses."), [
    all_("core", ["ENV 265"], "ENV 265"),
    choose("social", 1, ["ECO 221", "PLS 213", "SOC 231"], "one of ECO 221, PLS 213, SOC 231"),
    choose("natural", 1, ["BIO 161", "BIO 165", "GEO 167", "GEO 168"], "one of BIO 161, BIO 165, GEO 167, GEO 168"),
    choose("electives", 3, ["ANTH 334", "BIO 214", "BIO 225", "BIO 227", "BIO 234", "BUSN 328", "ECO 337", "ECO 224", "GEO 222", "GEO 235", "GEO 240", "GEO 335", "GEO 337", "ENG 179", "PHI 214", "PHI 264", "PLS 321",
                                    "ECO 221", "PLS 213", "SOC 231", "BIO 161", "BIO 165", "GEO 167", "GEO 168"], "three electives from at least two departments", min_departments=2)],
    unparsed=[{"text": "No more than two elective courses in the minor can also meet the student's Hanover Core or CCRs/ACEs courses.", "reason": "not modelled; the advisor checks it"}],
    approximations=["'At least two different academic divisions' is modelled as at least two departments; the catalogue does not list the divisions, so two natural-science departments (e.g. BIO and GEO) may not meet it. Check with the advisor (Registrar question 40)."])

FILM = ["COM 164", "COM 242", "COM 250", "PSY 250", "COM 243", "FRE 222", "FRE 312", "GER 222", "GER 322", "ML 161", "SPA 321", "THR 115", "THR 215", "THR 343"]
minor("film-studies-minor", "Film Studies", 111, quote("Minor: At least five course units from among the following COM 164", "Total of 5 courses."), [
    choose("five", 5, FILM, "five film courses from the list", max_from={"courses": ["COM 250", "PSY 250"], "n": 1})])

minor("french-minor", "French", 112, quote("Minor: 5 French courses", "Total of 5 minor courses."), [
    dept("five", 5, ["FRE"], "five French courses, not 115, 116 or 222", exclude=["FRE 115", "FRE 116", "FRE 222"])],
    not_with_majors=["french-ba"])

GNDS = ["ANTH 336", "COM 323", "ENG 326", "ENG 332", "HIS 229", "HIS 255", "PHI 211", "PLS 225", "PSY 233", "PSY 336", "SPA 329", "SPA 429", "SOC 225", "SOC 228", "SOC 348", "THS 227", "THS 321", "THS 326"]
minor("gender-studies-minor", "Gender Studies", 114, quote("Minor: GNDS 111; at least five units", "toward any two minors."), [
    all_("intro", ["GNDS 111"], "GNDS 111"),
    choose("five", 5, GNDS, "five courses in three disciplines, four at the 200 level or above", min_departments=3, min_at_level=[{"level": 200, "n": 4}])],
    max_shared=1, max_shared_source="No more than one course may be counted toward both a major and a minor or toward any two minors.",
    not_with_majors=["gender-studies-ba"],
    approximations=["The catalogue says 'GNDS 111; at least five units' and also 'Total of five courses'. Planned the cautious way: GNDS 111 plus five (6 courses). Ask the department."])

minor("geology-minor", "Geology", 116, quote("Minor: Geology courses: one of a 16X", "Total of 6 minor courses."), [
    choose("intro", 1, [c for c in CAT if c.startswith("GEO 16") and CAT[c]["units"] >= 1 and not GENERIC.search(CAT[c]["title"])], "one GEO 16X course"),
    dept("more", 5, ["GEO"], "five more Geology courses")],
    not_with_majors=["geology-ba", "geology-bs"])

GER_ENGLISH = ["GER 222", "GER 243", "HIS 327", "HIS 349", "HIS 354", "HIS 355", "MUS 232", "PHI 163", "PHI 224", "PHI 246", "PHI 325"]
GER_IN_GERMAN = level_list("GER", 100, 400, exclude=["GER 115", "GER 116", "GER 222", "GER 243", "GER 322", "GER 343"])  # 322 and 343 are "Taught in English"
minor("german-minor", "German", 118, quote("German Minor: 5 courses, a minimum of 4 in German", "Total of 5 minor courses."), [
    choose("german", 4, GER_IN_GERMAN, "four courses taught in German, not 115 or 116"),
    choose("one-more", 1, GER_IN_GERMAN + GER_ENGLISH, "one more, in German or from the English list")],
    not_with_majors=["german-ba"],
    approximations=["'Other courses by petition' are not planned."])

minor("german-studies-minor", "German Studies", 119, quote("German Studies Minor: 5 courses, a minimum of 3 in German", "Total of 5 minor courses."), [
    choose("german", 3, GER_IN_GERMAN, "three courses taught in German, not 115 or 116"),
    choose("two-more", 2, GER_IN_GERMAN + GER_ENGLISH, "two more, in German or from the English list")],
    not_with_majors=["german-studies-ba"],
    approximations=["'Other courses by petition' are not planned."])

minor("greek-minor", "Greek", 122, quote("Minor: Any five courses in Greek.", "Total of 5 minor courses."), [
    dept("five", 5, ["GRE"], "any five Greek courses")],
    max_shared=0, max_shared_with="major", max_shared_source="With the exception of courses specifically required for a student’s major, no other Greek language course may be counted both toward this minor and toward the student’s major itself.")

minor("health-and-movement-studies-minor", "Health and Movement Studies", 125, quote("Minor: KIP 161; KIP 161 or KIP 327", "Total of 6 minor courses."), [
    choose("first", 1, ["KIP 161", "KIP 327"], "KIP 161 or KIP 327"),
    all_("required", ["KIP 345", "HMS 231"], "KIP 345 and HMS 231"),
    {"id": "pair", "type": "choose_group", "groups": [[["KIP 162"], ["KIP 186"]], [["KIP 215"], ["KIP 230"]]], "label": "KIP 162 and 186, or KIP 215 and 230"},
    choose("last", 1, ["KIP 225"] + [c for c in level_list("KIP", 300, 300) + level_list("HMS", 300, 300)], "KIP 225 or any 300-level KIP or HMS course")],
    not_with_majors=["health-and-movement-studies-ba"],
    approximations=["The catalogue lists 'KIP 161; KIP 161 or KIP 327' and 'Total of 6 minor courses'. Read as one requirement, KIP 161 or KIP 327, which gives the stated 6. Ask the department."])

minor("history-minor", "History", 126, quote("Minor: History courses – Five.", "Minor: History courses – Five."), [
    dept("five", 5, ["HIS"], "any five History courses")],
    not_with_majors=["history-ba"])

ITEMS = {"PLS 231": [["PLS 231"]], "ECO sequence": [["ECO 114"], ["ECO 333", "ECO 337"]], "ANTH sequence": [["ANTH 162"], ["ANTH 223", "ANTH 233", "ANTH 238", "ANTH 242", "ANTH 243"]],
         "HIS 264": [["HIS 264"]], "methods": [["ANTH 325", "ECO 257", "HIS 372", "PLS 239", "SOC 320"]]}
keys = list(ITEMS)
minor("international-studies-minor", "International Studies", 133, quote("Minor: Any two of the items (1)-(5)", "Total of 5, 6, or 7 minor courses."), [
    {"id": "two-items", "type": "choose_group", "groups": [ITEMS[a] + ITEMS[b] for i, a in enumerate(keys) for b in keys[i + 1:]], "label": "two of: PLS 231; ECO 114 + an international economics course; ANTH 162 + an area course; HIS 264; a research methods course"}],
    placeholders=[{"dept": "INS", "label": "International Studies course approved by the department", "units": 1.0},
                  {"dept": "INS", "label": "International Studies course approved by the department", "units": 1.0},
                  {"dept": "INS", "label": "International Studies course approved by the department (one of the three at the 300 level or above)", "units": 1.0}],
    not_with_majors=["international-studies-ba"],
    approximations=["'A course with an emphasis in international economics' is read as ECO 333 or ECO 337; the three department-approved courses are placeholders."])

minor("journalism-minor", "Journalism", 134, quote("Minor: ENG/COM 251 American Journalism", "Total of five courses."), [
    choose("journalism", 1, ["COM 251", "ENG 251"], "ENG/COM 251 American Journalism"),
    all_("required", ["COM 342", "COM 350"], "COM 342 and COM 350"),
    choose("internship", 1, ["COM 357", "ENG 357"], "ENG/COM 357 Internship"),
    choose("one", 1, ["COM 240", "COM 246", "COM 351", "ENG 252", "ENG 253"], "one of COM 240, 246, 351, ENG 252, 253")],
    approximations=["The 'one from' list repeats COM 342, already required; it is left out of that list."])

minor("kinesiology-integrative-physiology-minor", "Kinesiology and Integrative Physiology", 134, quote("Minor: KIP 161; 215; 230; 327; and one unit", "at or above the 200-level."), [
    all_("required", C("KIP", 161, 215, 230, 327), "KIP 161, 215, 230, 327"),
    dept("one", 1, ["KIP"], "one more KIP unit at the 200 level or above", min_each_level=200)],
    not_with_majors=["kinesiology-integrative-physiology-ba", "kinesiology-integrative-physiology-bs"])

minor("latin-minor", "Latin", 137, quote("Minor: Any four courses in Latin beyond LAT 115", "Total of 4 minor courses."), [
    dept("four", 4, ["LAT"], "four Latin courses beyond LAT 115", exclude=["LAT 115"])],
    max_shared=0, max_shared_with="major", max_shared_source="With the exception of courses specifically required for a student’s major, no other Latin course may be counted both toward this minor and toward the student’s major itself.",
    not_with_majors=["latin-ba"])

minor("mathematics-minor", "Mathematics", 138, quote("Mathematics minor: Mathematics courses – 121 or equivalent", "Total of 5 minor courses."), [
    all_("calculus", ["MAT 121", "MAT 122"], "MAT 121 and 122"),
    dept("three", 3, ["MAT"], "three at the 200 level or above, not 210, 212, 217, 337; 243 or 220, not both", min_each_level=200,
         exclude=C("MAT", 210, 212, 217, 337, 461), max_from={"courses": ["MAT 243", "MAT 220"], "n": 1})],  # MAT 461: "Open to junior and senior math majors" (p.141)
    not_with_majors=["mathematics-ba"])

minor("statistics-minor", "Statistics", 138, quote("Statistics minor: Mathematics courses – 121", "Total of 5 minor courses."), [
    all_("required", C("MAT", 121, 122, 217, 327, 337), "MAT 121, 122, 217, 327, 337")])

minor("medieval-renaissance-studies-minor", "Medieval-Renaissance Studies", 141, quote("Minor: HIS 215; one from ENG 327", "Total of five minor courses."), [
    all_("history", ["HIS 215"], "HIS 215"),
    choose("literature", 1, ["ENG 327", "ENG 334", "ENG 347", "ENG 348", "THR 348", "FRE 423", "LAT 320", "SPA 336", "SPA 436"], "one literature course from the list")],
    placeholders=[{"dept": "MRS", "label": "Medieval-Renaissance course from the department's list", "units": 1.0}] * 3,
    not_with_majors=["medieval-renaissance-studies-ba"],
    unparsed=[{"text": "three others drawn from the list below", "reason": "the catalogue prints no list after this sentence; planned as three unnamed courses"}])

minor("music-minor", "Music", 142, quote("Minor: Music courses – 121; 122; 221", "Ensemble music – At least four terms of registration."), [
    all_("required", C("MUS", 121, 122, 221, 231, 232, 233, 325), "MUS 121, 122, 221, 231, 232, 233, 325")],
    placeholders=[{"dept": "MUS", "label": "four terms of lessons in one applied area (0.25 unit each)", "units": 1.0},
                  {"dept": "MUS", "label": "four terms of ensemble (0.25 unit each)", "units": 1.0}],
    not_with_majors=["music-ba"],
    approximations=["Applied lessons and ensembles are 0.25-unit courses (MUS 071/073/074, MUS 101-104); four terms of each are planned as one unit each.",
                    "The catalogue says 'Total of 7 minor courses' (the seven named courses) and then lists four terms of applied lessons and, on its own line, four terms of ensemble. Both are planned (9 units in all, the cautious reading). Ask the department whether the ensemble line belongs to the minor."])

minor("philosophy-minor", "Philosophy", 148, quote("Minor: Philosophy courses – any five", "Total of 5 minor courses."), [
    dept("five", 5, ["PHI"], "any five Philosophy courses above the 100 level", min_each_level=200)],
    not_with_majors=["philosophy-ba"])

minor("physics-minor", "Physics", 151, quote("Minor: Physics courses – Any five other than Phy 226", "Total of 7 minor courses"), [
    dept("five", 5, ["PHY"], "any five Physics courses other than PHY 226", exclude=["PHY 226"]),
    all_("math", ["MAT 121", "MAT 122"], "MAT 121 and 122")],
    not_with_majors=["physics-ba"])

minor("political-science-minor", "Political Science", 153, quote("Minor: A 100-level Political Science course", "Total of 5 minor courses."), [
    dept("intro", 1, ["PLS"], "a 100-level Political Science course (not PLS 160)", only_level=100, exclude=["PLS 160"]),
    dept("four", 4, ["PLS"], "four more, one at the 300 level", include_named=True, min_at_exact_level=[{"level": 300, "n": 1}])],  # "at least one at the 300 level" (GPT review 6-F8)
    not_with_majors=["political-science-ba"])

minor("psychology-minor", "Psychology", 156, quote("Minor: Psychology courses – 111; 220", "Total of 6 minor courses."), [
    all_("required", ["PSY 111", "PSY 220"], "PSY 111 and 220"),
    choose("cognitive", 1, ["PSY 162", "PSY 164"], "PSY 162 or 164"),
    choose("200s", 1, C("PSY", 231, 233, 234, 244, 247), "one of 231, 233, 234, 244, 247"),
    choose("300s", 1, C("PSY", 332, 333, 334, 336, 337, 346, 347, 348), "one of 332, 333, 334, 336, 337, 346, 347, 348"),
    dept("other", 1, ["PSY"], "one more Psychology course", include_named=True, exclude=["PSY 111", "PSY 220"])],
    not_with_majors=["psychology-ba", "psychology-bs"])

RACE = ["ANTH 238", "ANTH 242", "ANTH 311", "ANTH 316", "ANTH 424", "ECO 223", "EDU 230", "ENG 325", "FRE 161", "HIS 223", "HIS 325", "HIS 349", "HIS 361", "HIS 365", "PLS 219", "SOC 318", "SOC 327", "SOC 348", "SPA 219", "SPA 231", "SPA 439", "THR 217", "THS 228"]
minor("race-and-ethnic-studies-minor", "Race and Ethnic Studies", 160, quote("Minor: This interdisciplinary minor requires 5 of the following courses.", "no more than two courses in any single discipline."), [
    choose("five", 5, RACE, "five from the list, four at the 200 level or above, at most two per discipline", max_per_department=2, min_at_level=[{"level": 200, "n": 4}])])

minor("sociology-minor", "Sociology", 161, quote("Minor: Sociology courses – 164; at least one", "Total of 6 minor courses."), [
    all_("intro", ["SOC 164"], "SOC 164"),
    choose("inequality", 1, C("SOC", 228, 318, 338, 348), "a social inequality course"),
    dept("four", 4, ["SOC"], "four more Sociology courses, not 461 or 471", include_named=True, exclude=["SOC 164", "SOC 461", "SOC 471"])],
    not_with_majors=["sociology-ba"])

minor("spanish-minor", "Spanish", 168, quote("Minor: 319 or 320; five additional Spanish", "Total of 6 minor courses."), [
    choose("culture", 1, ["SPA 319", "SPA 320"], "SPA 319 or 320"),
    dept("five", 5, ["SPA"], "five more Spanish courses above 116", include_named=True, exclude=["SPA 115", "SPA 116"])],
    not_with_majors=["spanish-ba"])

minor("theatre-minor", "Theatre", 173, quote("Minor: 051 (.25; must take two times", "one other Theatre course."), [
    all_("lab", ["THR 051"], "THR 051 twice (0.5 unit)", total_units=0.5),
    choose("history", 1, ["THR 114", "THR 122", "THR 222"], "THR 114, 122 or 222"),
    all_("required", ["THR 121", "THR 125", "THR 305"], "THR 121, 125, 305"),
    dept("other", 1, ["THR"], "one other Theatre course", include_named=True, exclude=["THR 051", "THR 121", "THR 125", "THR 305"])],
    not_with_majors=["theatre-ba"])

minor("theological-studies-minor", "Theological Studies", 177, quote("Minor: Theological Studies courses — completion of five courses", "at the 1xx level."), [
    dept("five", 5, ["THS"], "five Theological Studies courses, at most two at the 100 level", max_100_level=2)],
    not_with_majors=["theological-studies-ba"])

WR = ["ANTH 232", "ANTH 311", "ANTH 316", "ANTH 333", "CLA 100", "HIS 346", "HIS 367", "PHI 221", "PHI 222", "PHI 226", "PHI 241", "PHI 244", "PHI 246", "PHI 322", "PHI 337", "SOC 335", "THS 229", "THS 325", "THS 331", "THS 332", "THS 354", "THS 355"]
minor("world-religions-minor", "World Religions", 182, quote("Minor: This minor requires 5 of the following courses.", "no more than three courses in any single discipline."), [
    choose("five", 5, WR, "five from the list, four at the 200 level or above, at most three per discipline", max_per_department=3, min_at_level=[{"level": 200, "n": 4}])],
    not_with_majors=["theological-studies-ba"],
    approximations=["The catalogue lists 'theological studies and world religions' as one minor discipline, so this minor is not offered with the Theological Studies major (judgement)."])

for mn in minors:
    named = {c for s in mn["slots"] for c in (s.get("courses") or [])} | {c for s in mn["slots"] for g in s.get("groups", []) for t in g for c in t}
    mn["courses_not_in_catalogue"] = sorted(c for c in named if c not in CAT)
    # the overlap limit exempts courses the major itself requires only when the catalogue sentence says so ("Except for ...")
    if mn.get("max_shared") is not None:
        mn["shared_limit_exempts_major_required"] = bool(re.search(r"except", mn.get("max_shared_source", ""), re.I))
    mn.setdefault("not_with_majors", [])
    json.dump(mn, open(os.path.join(OUT, mn["id"] + ".json"), "w"), indent=1, ensure_ascii=False)
print(len(minors), "minors written;", sum(len(m.get("placeholders", [])) for m in minors), "placeholder courses;",
      "courses not in the catalogue:", sorted({c for m in minors for c in m["courses_not_in_catalogue"]}))
