"""Program names, course codes, cut descriptions, department rulings and the one-year-early wording (accuracy round, Dec 18, 2026).
Judging rules, written before the run:
  A. every program, both directions: each major by its listed name, "X BA/BS", "X (BA)/(BS)", "X B.A./B.S.", "Bachelor of Arts/
     Science in X" and "X major" gives that major (a name with both a BA and a BS asked without the degree gets the question
     which, naming both); each minor by "X minor" (and by "X" in a minors field) gives that minor; a major with no minor asked as
     "X minor", a minor with no major asked as "X major", and a one-degree major asked with the other degree each get the reason and
     what exists, never another program. get_requirements (requirements.find) and /api/majors?resolve= give the same answers.
  B. no course description stops where the next catalogue page continues it; ECO 223 has its prerequisite; ECO 461 starts with
     its description, not part of its title; the descriptions file is what scripts/build-descriptions.py builds.
  C. course_info for ECO 461 shows the PSY 217 department ruling, apart from the catalogue description.
  D. every course code in the catalogue, typed as BIO165, bio 165, Bio-165, BIO  165 or bio_165, is read as BIO 165 by
     course_code, course_info, find_core_courses and completed courses; a move typed "eco213" works.
  E. the one-year-early comparison says it leaves out moves and edits when there are any, and a time-out is "not known", never
     "not possible".
Usage: python3 tests/check_names_codes.py"""
import json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "api"))
os.chdir(ROOT)
import _common, requirements, majors as majors_api
from _common import resolve_program, course_code, list_majors, list_minors, parse_courses, run_plan

bad = []
def check(ok, what):
    if not ok: bad.append(what)

# A. program names
MAJ, MIN = list_majors(), list_minors()
AL = json.load(open("data/2026-27/program-aliases.json"))["aliases"]  # program nicknames (final round)
base = lambda m: m["name"].split(" (")[0]
minor_names = {m["name"] for m in MIN}
by_base = {}
for m in MAJ: by_base.setdefault(base(m), []).append(m)
for b, ms in by_base.items():
    for m in ms:
        d = m["id"][-2:].upper()
        for q in [m["name"], m["id"], f"{b} {d}", f"{b} ({d})", f"{b} {d[0]}.{d[1]}.", f"Bachelor of {'Arts' if d == 'BA' else 'Science'} in {b}", f"{b.lower()} {d.lower()}"]:
            r = resolve_program(q, "major")
            check(r.get("id") == m["id"], f"A: '{q}' as a major gave {r}, expected {m['id']}")
            r = requirements.find(q, None)
            check(r.get("id") == m["id"] and r.get("kind") == "major", f"A: get_requirements '{q}' gave {r.get('id') or r.get('error')}, expected {m['id']}")
    other = {"BA": "BS", "BS": "BA"}
    r = resolve_program(f"{b} major", None)
    if len(ms) == 1:
        check(r.get("id") == ms[0]["id"], f"A: '{b} major' gave {r}")
        o = other[ms[0]["id"][-2:].upper()]
        for q in [f"{b} ({o})", f"{b} {o[0]}.{o[1]}."]:
            r = resolve_program(q, "major")
            check("id" not in r and r["error"].startswith(f"Hanover has no {b} ({o}). {b} is offered only as {ms[0]['name']}."), f"A: '{q}' gave {r}")
    else:
        check("id" not in r and all(m["name"] in r["error"] for m in ms), f"A: '{b} major' (BA and BS) should ask which, gave {r}")
    if b not in minor_names:
        r = resolve_program(f"{b} minor", None)
        check("id" not in r and r["error"].startswith(f"Hanover has no {b} minor. {b} is offered as a major"), f"A: '{b} minor' gave {r}")
        check(requirements.find(f"{b} minor", None).get("error") == r.get("error"), f"A: get_requirements '{b} minor' differs")
for m in MIN:
    for q, want in [(f"{m['name']} minor", None), (f"{m['name']} minor", "minor"), (m["name"], "minor"), (m["id"], None), (f"minor in {m['name']}", None)]:
        r = resolve_program(q, want)
        check(r.get("id") == m["id"], f"A: '{q}' ({want}) gave {r}, expected {m['id']}")
    r = requirements.find(f"{m['name']} minor", None)
    check(r.get("kind") == "minor" and r.get("id") == m["id"], f"A: get_requirements '{m['name']} minor' gave {r.get('id') or r.get('error')}")
    if m["name"] not in by_base:
        r = resolve_program(f"{m['name']} major", None)
        lead = f"No major is called just {m['name']}. Hanover's {m['name'].lower()} majors are " if len(AL.get(m["name"].lower(), [])) > 1 else f"There is no {m['name']} major. Hanover has a"  # final round: "Education" names several majors
        check("id" not in r and r["error"].startswith(lead), f"A: '{m['name']} major' gave {r}")
        r2 = resolve_program(m["name"], "major")
        check("id" not in r2 and r2["error"] == r["error"], f"A: '{m['name']}' in a major field gave {r2}")
# the examples from the live server, word for word
for q, want in [("Nursing minor", "Hanover has no Nursing minor. Nursing is offered as a major, Nursing (BS)."),
                ("Statistics major", "There is no Statistics major. Hanover has a Statistics minor."),
                ("Economics (BS)", "Hanover has no Economics (BS). Economics is offered only as Economics (BA).")]:
    check(resolve_program(q).get("error") == want, f"A: '{q}' gave {resolve_program(q)}")
check(resolve_program("Psychology (BS)").get("id") == "psychology-bs", "A: Psychology (BS)")
# reviewer fixes (Dec 18, 2026): a part of a name that fits majors and minors asks which; close names start with the same letters;
# a name that fits only without the degree says what exists
for q in ["Environmental"]:
    r = resolve_program(q)
    check("id" not in r and "Say which" in r["error"] and any(c.endswith("-minor") for c in r["choices"]) and any(not c.endswith("-minor") for c in r["choices"]), f"A: '{q}' should list majors and minors, gave {r}")
# nicknames (data/2026-27/program-aliases.json, final round Dec 18, 2026): "Bio" and "Kinesiology" are nicknames now (they listed
# Biochemistry and the minors before); each nickname gives exactly what its full name gives, in every field and with every degree
names = {m["name"].split(" (")[0] for m in MAJ} | minor_names
check(all(n in names for v in AL.values() for n in v), f"A: a nickname names a program not in data/2026-27: {[n for v in AL.values() for n in v if n not in names]}")
for nick, full in [*AL.items(), ("Bio", ["Biology"]), ("Kinesiology", ["Kinesiology and Integrative Physiology"]), ("POLI SCI", ["Political Science"])]:
    if len(full) > 1: continue
    for suffix, want in [("", None), ("", "major"), ("", "minor"), (" major", None), (" minor", None), (" BA", None), (" (BS)", None)]:
        a, b = resolve_program(nick + suffix, want), resolve_program(full[0] + suffix, want)
        check(a.get("id") == b.get("id") and a.get("choices") == b.get("choices"), f"A: nickname '{nick}{suffix}' ({want}) gave {a}, '{full[0]}{suffix}' gives {b}")
check("Biochemistry" not in resolve_program("bio")["error"] and resolve_program("bio", "minor").get("id") == "biology-minor", f"A: 'bio' gave {resolve_program('bio')}")
check(resolve_program("comp sci")["choices"] == ["computer-science-ba", "computer-science-bs"] and "Say which" in resolve_program("comp sci")["error"], f"A: 'comp sci' gave {resolve_program('comp sci')}")
check(resolve_program("poli sci").get("id") == "political-science-ba", f"A: 'poli sci' gave {resolve_program('poli sci')}")
check(resolve_program("stats major")["error"] == "There is no Statistics major. Hanover has a Statistics minor.", f"A: 'stats major' gave {resolve_program('stats major')}")
edu = ["education-elementary-ba", "education-secondary-ba", "education-studies-ba", "education-minor"]
for q, want, ids in [("ed", None, edu), ("education", None, edu), ("ed major", None, edu[:3]), ("Education", "major", edu[:3])]:
    r = resolve_program(q, want)
    check("id" not in r and r["choices"] == ids and "Say which" in r["error"], f"A: '{q}' ({want}) should list {ids}, gave {r}")
check(resolve_program("ed minor").get("id") == "education-minor" and resolve_program("education", "minor").get("id") == "education-minor", "A: 'ed minor' is not the Education minor")
check("none of them is a BS" in resolve_program("ed BS")["error"], f"A: 'ed BS' gave {resolve_program('ed BS')}")
check("Theological Studies (BA)" in resolve_program("Theology").get("error", ""), f"A: Theology gave {resolve_program('Theology')}")
check(resolve_program("Math BS").get("error") == "Hanover has no Mathematics (BS). Mathematics is offered only as Mathematics (BA).", f"A: Math BS gave {resolve_program('Math BS')}")
check("Close names: Economics (BA)" in resolve_program("Econmics", "major").get("error", ""), "A: a misspelling lists no close choices")
# /api/majors?resolve= gives the same answers (the route turns names into ids with it)
class Fake(majors_api.handler):
    def __init__(self, path): self.path, self.out = path, None
    def send_response(self, s): pass
    def send_header(self, *a): pass
    def end_headers(self): pass
    @property
    def wfile(self): return self
    def write(self, data): self.out = json.loads(data)
from urllib.parse import quote
f = Fake("/api/majors?resolve=" + quote(json.dumps({"major": "Psychology (BS)", "major2": "Nursing (BA)", "minors": ["Statistics", "Nursing"], "keep_open": ["Statistics major"]}))); f.do_GET()
rv = f.out["resolved"]
check(rv["major"] == {"kind": "major", "id": "psychology-bs"} and rv["minors"][0]["id"] == "statistics-minor" and "Hanover has no Nursing minor" in rv["minors"][1]["error"]
      and "Hanover has no Nursing (BA)" in rv["major2"]["error"] and "There is no Statistics major" in rv["keep_open"][0]["error"], f"A: /api/majors?resolve= gave {rv}")

# B. descriptions across page breaks
D = json.load(open("data/2026-27/course-descriptions.json"))
built = subprocess.run([sys.executable, "scripts/build-descriptions.py"], capture_output=True, text=True)
check(built.returncode == 0 and json.load(open("data/2026-27/course-descriptions.json")) == D, "B: course-descriptions.json is not what scripts/build-descriptions.py builds")
paras = [p.strip() for p in re.split(r"\n\s*\n", open("data/2026-27/catalogue-2026-27.md").read()) if p.strip() and not p.strip().startswith("[Open original")]
flat = lambda t: " ".join(t.split())
cut = 0
for i, p in enumerate(paras[:-2]):
    m = re.match(r"([A-Z]{2,4} \d{3}[A-Z]?) ", p)
    if m and paras[i + 1].startswith("## PDF page") and m[1] in D and D[m[1]]["page"] == int(re.search(r"\d+", paras[i + 1])[0]) - 1:
        nxt = paras[i + 2]
        if not nxt.startswith("#") and not re.match(r"[A-Z]{2,4} \d{3}", nxt) and len(nxt.split()) > 4:
            cut += 1
            check(flat(D[m[1]]["description"]).endswith(flat(nxt)), f"B: {m[1]} stops at the page break before '{flat(nxt)[:50]}'")
check(cut >= 36, f"B: only {cut} entries continue on the next page (36 expected)")
for code in "ANTH 333, BIO 317, BUSN 320, CHE 323, ECO 223, EDU 315, ENGR 311, ENGR 414, GEO 240, GER 348, KIP 215, MAT 343, PHI 244, PLS 232, SPA 331".split(", "):
    check("Prerequisite" in D[code]["description"], f"B: {code} lost its prerequisite")
check(D["ECO 223"]["description"].endswith("Prerequisites: Eco 113 or Eco 114 or Eco 161."), "B: ECO 223 lacks its prerequisite")
check(D["ECO 461"]["description"].startswith("Application of econometric procedures"), f"B: ECO 461 begins '{D['ECO 461']['description'][:30]}'")
for code, start in [("EDU 455", "Supervised student teaching"), ("HMS 325", "An exploration"), ("PHI 164", "Study of central"), ("THS 326", "A study of many")]:
    check(D[code]["description"].startswith(start), f"B: {code} begins with part of its title")

check(course_code("ECO 113L") == "ECO 113L", "D: a suffix letter written onto the number is kept")
# C. department rulings, apart from the catalogue text (the table and the dated sections that name a course)
check(any("ECO 161 counts as a 100-level Economics elective" in r for r in requirements.course_facts("eco161")["courses"][0]["department_rulings"]), "C: the ECO 161 ruling section is not shown")
e = requirements.course_facts("ECO 461")["courses"][0]
check(any("PSY 217" in r and "department ruling" in r for r in e["department_rulings"]) and "PSY 217" not in e["description"], f"C: ECO 461 rulings {e['department_rulings']}")

# D. course codes, every catalogue code in every typed form
CAT = json.load(open("data/2026-27/catalogue-courses.json"))
forms = lambda c: [c.replace(" ", ""), c.lower(), c.title().replace(" ", "-"), c.replace(" ", "  "), c.lower().replace(" ", "_"), " " + c.lower().replace(" ", "") + " ",
                   c.lower() + ".", c + " lab", c.lower() + " a", c.replace(" ", "") + " LAB,"]
for c in CAT:
    for f_ in forms(c): check(course_code(f_) == c, f"D: '{f_}' read as '{course_code(f_)}', expected {c}")
check(parse_courses("eco113, MAT-121; bio165\nKip 215") == ["ECO 113", "MAT 121", "BIO 165", "KIP 215"], "D: completed courses")
codes = list(CAT)
for i in range(0, len(codes), 10):
    chunk = codes[i:i + 10]
    got = requirements.course_facts(",".join(c.replace(" ", "").lower() for c in chunk))["courses"]
    check([g["code"] for g in got] == chunk and all(g["known"] for g in got), f"D: course_info for {chunk[0]}...")
check(requirements.core_lookup(course="ths173").get("areas") == requirements.core_lookup(course="THS 173").get("areas"), "D: find_core_courses ths173")
st, b = run_plan("economics-ba", None, "basic", True, False, 2026, True, edits=[{"move_course": "eco213", "move_term": "2:Fall"}])
check(st in (200, 422) and "not a course" not in str(b.get("error", "")) and (st != 200 or "ECO 213@2:Fall" in b["current_schedule"]), f"D: move eco213: {st} {str(b.get('error'))[:120]}")

# E. the one-year-early comparison
st, b = run_plan("economics-ba", None, "basic", True, False, 2026, True, early_graduation=True, edits=[{"move_course": "ECO 213", "move_term": "2:Fall"}])
check(st == 200 and b.get("early_plan", {}).get("edits_not_included") is True, f"E: early comparison with a move: {st} {b.get('early_plan', {}).keys() if st == 200 else b.get('error')}")
real = _common.run_plan
_common.run_plan = lambda *a, **k: (504, {"error": "time"}) if k.get("strategy") == "early" else real(*a, **k)
try: st, b = real("economics-ba", None, "basic", True, False, 2026, True, early_graduation=True)
finally: _common.run_plan = real
ep = b.get("early_plan", {})
check(st == 200 and ep.get("unknown") is True and "not known" in ep.get("error", "") and "not possible" not in ep.get("error", ""), f"E: a time-out gave {ep}")
route = open("app/api/mcp/route.js").read()
check('ep.unknown ? ` One year early: not known. ' in route, "E: the chat reply still says 'not possible' for a time-out")
for phrase in ["(balanced, unless the student asked for Explore or the One Year Early plan)", "once rule 1's three details are given, call plan_major with strategy \"early\"",
               "otherwise give the catalogue rule (35 units, p.7) and ask for them", "the One Year Early plan as strategy \"early\", or a side-by-side one-year-early comparison as early_graduation",
               "strategy \"early\" shows the One Year Early plan itself; early_graduation only adds the side-by-side one-year-early comparison",
               "say HCplanner has no record of it in the 2026-27 catalogue and ask the student to check the code",
               # final round (Dec 18, 2026): "graduate a year early with no AP credit" gets the 35-unit rule and what it takes, in the chat, then the plan
               "A question about finishing in three years is answered by rule 9 in the chat, not by sending the student to the form",
               "When the student says they have no AP, transfer or other accepted credit, also say that 35 units in three years from Hanover courses alone needs the most load the catalogue allows with the advisor's approval in nearly every term (5.25 units in Fall and in Winter and 1.25 in May, at most 35.25 units in three years; catalogue p.14), that more than 4.50 units in a Fall or 5.50 across a Winter and its May costs extra tuition (p.14; fees p.208)",
               "never call it impossible and never give a three-year unit number of your own", "give its answer as it stands and say the Registrar confirms it"]:
    check(phrase in route, f"G: server instructions lack: {phrase}")

for x in bad[:60]: print("FAIL", x)
print(f"{len(bad)} problems" + (f" (first 60 shown)" if len(bad) > 60 else ""))
print("RESULT:", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
