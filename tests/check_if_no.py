"""The site works out "the number if the Registrar says no" with a second planner run that skips the search for a better course
order (--no-second-look, Dec 7 2026: Engineering BS took 41 s on the live site, half of it this second run). That is safe only if
the free-class count, the four-year fit and the units without a term come out the same with and without that search. A one-off run of
384 major, track, math and minor cases in both readings and of the 79 test students found 0 differences in those numbers (only the
names of example Core courses in one student's list of units without a term differed, which this run never shows); this keeps the slowest cases checked.
Usage: python3 tests/check_if_no.py      exit 0 = same numbers; timings are reported separately
"""
import json, os, subprocess, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); sys.path.insert(0, os.path.join(ROOT, "api"))
import _common
real = subprocess.run
def timed(strip):
    def run(cmd, *a, **k):
        if strip: cmd = [c for c in cmd if c != "--no-second-look"]
        return real(cmd, *a, **k)
    return run
CASES = [("engineering-bs", None, "calc", {}), ("engineering-bs", None, "basic", {}),
         ("geology-ba", None, "calc", {"major2": "engineering-science-ba"}), ("physics-ba", None, "calc", {})]
students=json.load(open("tests/students.json"))["students"]
for sid in ("N2", "T18", "N1a", "N1e"):
    student=next(s for s in students if s["id"]==sid); args=dict(student["input"]); args.pop("overlap",None)
    assert student["expect"] and args
    CASES.append((args.pop("major"),args.pop("track",None),args.pop("math","basic"),args))
cert=next(s for s in json.load(open("tests/edge_cases_combinations.json")) if s["id"]=="cert-sustainability");args=dict(cert["input"])
CASES.append((args.pop("major"),args.pop("track",None),args.pop("math","basic"),args))
CASES.append(("economics-ba",None,"basic",{"major2":"business-ba","track2":"Finance"}))
bad = 0
for major, track, math, extra in CASES:
    got = {}
    for name, strip in (("full", True), ("skip", False)):
        _common.subprocess.run = timed(strip); t = time.time()
        st, b = _common.run_plan(major, track, math, False, **extra, _inner=True)  # the "if no" run: the cautious reading
        u = b.get("unplaced") or {}  # only these are read from it (api/_common.py); the names of the example courses it lists are not
        got[name, False] = (st, {"free": b.get("free_courses"), "over": b.get("over_four_years"), "req": u.get("required_units"), "own": u.get("free_units")} if st == 200 else b)
        got[name] = time.time() - t
    same = got["full", False] == got["skip", False] and got["skip", False][0] == 200
    print(f"TIMING {major}: full {got['full']:.1f} s, skip {got['skip']:.1f} s")
    print(f"{'PASS' if same else 'FAIL'}  {major} {math} {extra}" + ("" if same else f"  DIFFERENT: {got}"))
    bad += 0 if same else 1
print("RESULT:", "FAIL" if bad else "PASS")
sys.exit(1 if bad else 0)
