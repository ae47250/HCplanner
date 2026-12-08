"""Whole elective classes (owner decision Dec 8 2026, after the elective-fraction review).

The term placer spreads the free units of a plan over the terms. Before this change it could top every light term up with a
quarter or half unit (2.75 free units as 0.5 + 0.75 + 0.75 + 0.75: no whole class of the student's choice anywhere).
Its second pass now keeps every course where it was placed and re-spreads only the free units, preferring whole units.

Judging rule (written before the first run, Dec 8 2026), per case:
  a. the independent oracle finds no problem in the plan;
  b. the free units add up to the same total as 35 minus the units used (no extra course, no 35.25);
  c. at most ONE term holds a leftover fraction of free units (0.25, 0.5 or 0.75 beyond whole units), whenever the
     plan's free units are not a whole number, and NO term holds one when they are a whole number;
  d. for the case with fixed expectations (Business Analytics + Economics and History minors, basic math, entering 2026):
     2.75 free units, 2 whole free units in the term plan, and the 0.75 in a single term;
  e. control: the courses sit in the same terms as with the second pass switched off is NOT checked here (that needs the
     old code); the 125-plan comparison in the pull request did that once (0 courses moved).
Usage: python3 tests/check_whole_electives.py     exit 0 = every case passes
"""
import json, math, os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, "tests", "oracle"))
from check_plan import check

B, M = "data/2026-27/majors/business-ba.json", "data/2026-27/minors/"
CASES = [
    ("Business Analytics + Economics and History minors", [B, "--track=Analytics", f"--minor={M}economics-minor.json", f"--minor={M}history-minor.json"], {"free": 2.75, "whole": 2}),
    ("Business Marketing + Economics and History minors", [B, "--track=Marketing", f"--minor={M}economics-minor.json", f"--minor={M}history-minor.json"], None),
    ("Business Management + Economics and History minors", [B, "--track=Management", f"--minor={M}economics-minor.json", f"--minor={M}history-minor.json"], None),
    ("Economics + History minor", ["data/2026-27/majors/economics-ba.json", f"--minor={M}history-minor.json"], None),
    ("Anthropology", ["data/2026-27/majors-auto/anthropology-ba.json"], None),
    ("Art and Design", ["data/2026-27/majors-auto/art-and-design-ba.json"], None),
]

def frac(x): return abs(x - round(x)) > 1e-9

bad = 0
tmp = tempfile.mkdtemp()
for name, args, want in CASES:
    out = os.path.join(tmp, "p.json"); p = []
    r = subprocess.run([sys.executable, "engine/optimize.py", *args, "--math=basic", "--entry-year=2026", f"--plan-json={out}"],
                       capture_output=True, text=True, timeout=600, env={**os.environ, "PYTHONHASHSEED": "0"})
    if r.returncode or not os.path.exists(out):
        print(f"FAIL  {name}: the planner gave no plan"); bad += 1; continue
    d = json.load(open(out)); os.remove(out)
    p += [f"a: {x}" for x in check(d)]
    free = [t["free"] for t in d["terms"]]
    total = round(sum(free), 2)
    left = round(35 - d["units_used"], 2)
    if total != left: p.append(f"b: free units add to {total:g}, but 35 minus the units used is {left:g}")
    nfrac = sum(1 for x in free if frac(x))
    if nfrac > (1 if frac(total) else 0): p.append(f"c: {nfrac} terms hold a leftover fraction of free units: {[x for x in free if x]}")
    if want:
        whole = sum(math.floor(x + 1e-9) for x in free)
        if total != want["free"]: p.append(f"d: free units {total:g}, expected {want['free']:g}")
        if whole != want["whole"]: p.append(f"d: {whole} whole free units in the term plan, expected {want['whole']}")
    print(f"{'FAIL' if p else 'PASS'}  {name}  (free by term: {[x for x in free if x]})")
    for x in p: print("      " + x)
    bad += bool(p)
print(f"RESULT: {'FAIL (' + str(bad) + ' of ' + str(len(CASES)) + ')' if bad else 'PASS (' + str(len(CASES)) + ' cases)'}")
sys.exit(1 if bad else 0)
