"""Every program, not only the first major (Dec 21, 2026).

A rule or note that the catalogue ties to a program must hold whichever place the program has in the request: the first
major, the second major, or either minor; with and without a term plan; for a new or a started student. Each case states
what the student must see. Also checks the PR 94 fixes: THS 471 required (9 courses), GER 201 = 0.25 unit."""
import json, os, re, subprocess, sys, tempfile
from pathlib import Path
REPO = str(Path(__file__).resolve().parents[1])
os.chdir(REPO); sys.path.insert(0, REPO); sys.path.insert(0, os.path.join(REPO, "api"))
from _common import run_plan

bad = 0
def check(name, ok, detail=""):
    global bad
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  | " + str(detail)[:400]))
    bad += not ok
def lines(b, text): return [l.strip() for l in b.get("plan_text", "").split("\n") if text.lower() in l.lower()]
def prog(b, role): return next((p for p in b.get("programs", []) if p["role"] == role), None)
def codes(p): return [c for g in p["groups"] for c in g["courses"]]
def run(**k):
    st, b = run_plan(**k)
    if st != 200: check(f"plan runs: {k}", False, b.get("error"))
    return b if st == 200 else {}

# 1. Theological Studies: THS 471 is required and counted once; the major stays 9 courses; at most two 100-level electives;
#    the note shows for a first or second major, with or without a term plan, for a new or a started student.
THS_NOTE = "THS 471 Senior Thesis is planned because its course entry says it is required of majors"
for label, k, role in [
        ("first major", dict(major="theological-studies-ba"), "M1"),
        ("first major, no term plan", dict(major="theological-studies-ba", schedule=False), "M1"),
        ("first major, started student with transfer units", dict(major="theological-studies-ba", entry_year=2024, next_year=3, next_term="Fall",
                                                                  completed="FY 101, THS 241, THS 227, ENG 176", transfer_units=14), "M1"),
        ("second major (with Economics)", dict(major="economics-ba", major2="theological-studies-ba"), "M2")]:
    b = run(**k)
    if not b: continue
    p = prog(b, role); cs = codes(p) if p else []
    electives = next((g["courses"] for g in p["groups"] if g.get("label", "").startswith("Electives")), []) if p else []
    check(f"THS {label}: THS 471 once, 9 different courses, at most two 100-level electives",
          cs.count("THS 471") == 1 and len(cs) == len(set(cs)) == 9 and sum(1 for c in electives if re.match(r"THS 1\d\d", c)) <= 2, cs)
    check(f"THS {label}: the THS 471 note is shown", len(lines(b, THS_NOTE)) == 1, lines(b, "THS 471"))
    if k.get("schedule", True): check(f"THS {label}: THS 471 is in the term plan once", sum(t["courses"].count("THS 471") for t in b.get("terms") or []) == 1, b.get("terms"))

# 2. PSY 217 for Economics statistics: the department ruling is named whenever PSY 217 fills it, first or second major; never otherwise.
PSY_NOTE = "the Economics department accepts PSY 217 as its statistics prerequisite"
for label, k, role in [("first major", dict(major="economics-ba", completed="PSY 217"), "M1"),
                       ("second major", dict(major="theological-studies-ba", major2="economics-ba", completed="PSY 217"), "M2")]:
    b = run(**k)
    if b: check(f"PSY 217 note, Economics as {label}", "PSY 217" in codes(prog(b, role)) and len(lines(b, PSY_NOTE)) == 1, lines(b, "PSY 217"))
b = run(major="economics-ba")
check("PSY 217 note absent when PSY 217 is not in the plan", b and not lines(b, PSY_NOTE), lines(b, "PSY 217"))
b = run(major="economics-ba", completed="PSY 217, MAT 217")
if b: check("PSY 217 note shown exactly when PSY 217 fills Economics statistics (MAT 217 also done)",
            bool(lines(b, PSY_NOTE)) == ("PSY 217" in codes(prog(b, "M1"))), (codes(prog(b, "M1")), lines(b, PSY_NOTE)))

# 3. Engineering late entry: the SAAC petition note for PHY 161/185 when Engineering Science is the second major.
b = run(major="physics-ba", major2="engineering-science-ba", math="calc", completed="PHY 161")
check("Engineering Science as second major: the PHY 161/185 petition note", b and len(lines(b, "Late-entry Engineering students can petition SAAC")) == 1, lines(b, "petition"))

# 4. Education: the three Educator Preparation Program steps whichever place the Education major has.
for label, k in [("Elementary, first major", dict(major="education-elementary-ba", track="K-6 licensure", minors=["art-minor"])),
                 ("Elementary, second major", dict(major="history-ba", major2="education-elementary-ba", track2="K-6 licensure")),
                 ("Secondary, second major", dict(major="history-ba", major2="education-secondary-ba", track2="5-12 licensure"))]:
    b = run(**k)
    check(f"Education steps, {label}: all three", b and len(lines(b, "Education step:")) == 3, lines(b, "Education step"))

# 5. Elementary Education's approved minor: asked for when the minor is required, not when a second major replaces it
#    ("except for students who complete a second major", catalogue line 4598).
b = run(major="education-elementary-ba", track="K-6 licensure", minors=["art-minor"])
check("Elementary with a minor and no second major: confirm the approved minor", b and len(lines(b, "Approved minor:")) == 1, lines(b, "approved minor"))
b = run(major="education-elementary-ba", track="K-6 licensure", major2="history-ba", minors=["art-minor"])
check("Elementary with a second major: no approved-minor note (the second major replaces the minor)", b and not lines(b, "Approved minor:"), lines(b, "approved minor"))

# 6. Unnamed courses of the second major are labelled as the second major's, not a minor's.
b = run(major="economics-ba", major2="international-studies-ba")
ph = [l for l in b.get("plan_text", "").split("\n") if re.match(r"INS 90\d\s", l)] if b else []
check("International Studies as second major: its focus courses say 'major', not 'minor'", ph and all("major international-studies-ba" in l for l in ph), ph)

# 7. Overlap limits count every major. Latin minor (no Latin course "counted both toward this minor and toward the student's
#    major", except courses that major requires) with Classical Studies as the second major; Gender Studies major
#    (no more than one course toward both a major and a minor) as the second major.
b = run(major="history-ba", major2="classical-studies-ba", track2="Classics: Language and Literature", minors=["latin-minor"])
if b:
    shared = set(codes(prog(b, "MI"))) & set(codes(prog(b, "M2")))
    check("Latin minor with Classical Studies as second major: no Latin course shared", not {c for c in shared if c.startswith("LAT ")}, shared)
for mn in ("creative-writing-minor", "sociology-minor", "psychology-minor"):
    b = run(major="english-ba", track="Literary Studies", major2="gender-studies-ba", minors=[mn])
    if b: check(f"Gender Studies as second major with the {mn}: at most one course shared with the minor",
                len(set(codes(prog(b, "MI"))) & set(codes(prog(b, "M2")))) <= 1, set(codes(prog(b, "MI"))) & set(codes(prog(b, "M2"))))

# 8. A second major's requirement lines the planner leaves out make the free-course figure an upper limit, like the first
#    major's. No current second-major choice has such a line, so the engine runs on a copy of History with one added.
with tempfile.TemporaryDirectory() as td:
    spec = json.load(open("data/2026-27/majors-auto/history-ba.json"))
    spec["unparsed"] = spec.get("unparsed", []) + [{"groupId": "test-line", "text": "Test line the planner does not model", "reason": "test"}]
    p2 = os.path.join(td, "history-ba.json"); json.dump(spec, open(p2, "w"))
    r = subprocess.run([sys.executable, "engine/optimize.py", "data/2026-27/majors-auto/economics-ba.json", f"--major2={p2}", "--math=basic", "--no-schedule"],
                       capture_output=True, text=True, timeout=120, env={**os.environ, "PYTHONHASHSEED": "0"})
    out = r.stdout
    check("second major's unmodelled line: the warning, the AT MOST figure and the advisor note", r.returncode == 0 and "1 requirement line(s) of your majors are NOT modelled" in out
          and re.search(r"FREE COURSES = [-\d.]+  \(AT MOST: 1 requirement line\(s\) of your majors", out) and "Not in this plan yet (major): (History (BA)): Test line" in out, (r.returncode, r.stderr[-300:], [l for l in out.split("\n") if "MODELLED" in l.upper()]))

# 9. GER 201 is 0.25 unit ("0.25 credit."), and the course list is exactly what the build script makes from the catalogue.
cc = json.load(open("data/2026-27/catalogue-courses.json"))
check("GER 201 German Immersion is 0.25 unit", cc.get("GER 201", {}).get("units") == 0.25, cc.get("GER 201"))
with tempfile.TemporaryDirectory() as td:
    o = os.path.join(td, "cc.json")
    subprocess.run([sys.executable, "scripts/build-catalogue-courses.py", "data/2026-27/catalogue-2026-27.txt", o], check=True)
    new = json.load(open(o))
    diff = sorted(c for c in set(new) | set(cc) if new.get(c) != cc.get(c))
    check("catalogue-courses.json is what the build script makes from the catalogue", not diff, diff[:10])

print(f"\n{'PASS' if not bad else 'FAIL'}: every program, {bad} failure(s)")
sys.exit(1 if bad else 0)
