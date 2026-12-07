"""The site works out "the number if the Registrar says no" with a second planner run that skips the search for a better course
order (--no-second-look, Dec 7 2026: Engineering BS took 41 s on the live site, half of it this second run). That is safe only if
the free-class count, the four-year fit and the unplaced units come out the same with and without that search. A one-off run of
all 384 major, track, math and minor cases in both readings found 0 differences; this keeps the slowest cases checked.
Usage: python3 tests/check_if_no.py      exit 0 = same numbers, and the skipped run really was the faster one
"""
import os, subprocess, sys, time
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
bad = 0
for major, track, math, extra in CASES:
    got = {}
    for name, strip in (("full", True), ("skip", False)):
        _common.subprocess.run = timed(strip); t = time.time()
        for overlap in (True, False):  # both readings: the site runs this for whichever one the student did not get
            st, b = _common.run_plan(major, track, math, overlap, **extra, _inner=True)
            got[name, overlap] = (st, {k: b.get(k) for k in ("free_courses", "over_four_years", "unplaced", "no_schedule_fit")} if st == 200 else b)
        got[name] = time.time() - t
    same = all(got["full", o] == got["skip", o] for o in (True, False)) and all(got["skip", o][0] == 200 for o in (True, False))
    faster = got["skip"] < got["full"]
    print(f"{'PASS' if same and faster else 'FAIL'}  {major} {math} {extra}: full {got['full']:.1f} s, skip {got['skip']:.1f} s" + ("" if same else f"  DIFFERENT: {got}"))
    bad += 0 if same and faster else 1
print("RESULT:", "FAIL" if bad else "PASS")
sys.exit(1 if bad else 0)
