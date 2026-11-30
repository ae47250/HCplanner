"""Run every major and concentration through the engine the way the form does, and check each plan.

Checks (each one names the student problem it guards against):
  1. every plan solves                       - a student must never get "the planner could not solve this major"
  2. no restricted course is chosen unless the major names it or draws from its department
                                              - a first-year should not be sent to Florence or a class taught in German by default
  3. Core courses chosen by the engine are 100- or 200-level where a same-cost choice exists (reported, not failed)
  4. the original failure: Business - Finance returns the Finance electives (3 of BUSN 323, BUSN 351, ECO 234, ECO 321,
     ECO 333, at least one outside Business)
Usage (from the project folder): python3 tests/check_plans.py [--math=basic] [--entry-year=2026]
Exit code 0 = all checks passed. Results are also written to results/plan-check.json.
"""
import glob, json, os, re, subprocess, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
MATH = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--math=")), "basic")
YEAR = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--entry-year=")), "2026")
auto = {os.path.basename(f)[:-5]: f for f in glob.glob("data/2026-27/majors-auto/*.json")}
hand = {os.path.basename(f)[:-5]: f for f in glob.glob("data/2026-27/majors/*.json")}
RESTRICTED = {c for c in json.load(open("data/2026-27/restricted-courses.json")) if not c.startswith("_")}
row_re = re.compile(r"^([A-Z]{2,5} \d{3}[A-Z]?)\s")

def course_rows(stdout):
    """(code, major slot or "") for each course in the engine's course table, read by column position like the form does."""
    lines = stdout.split("\n")
    h = next(i for i, l in enumerate(lines) if l.startswith("course") and "major-slot" in l)
    a, b = lines[h].index("major-slot"), lines[h].index("Knowledge")
    out = []
    for l in lines[h + 1:]:
        if l.startswith("units used"): break
        m = row_re.match(l)
        if m: out.append((m.group(1), l[a:b].strip()))
    return out

def major_depts(spec, track):
    slots = (spec.get("common") or spec.get("slots") or []) + ((spec.get("tracks") or {}).get(track) or [])
    return {d for s in slots for d in (s.get("departments") or ([s["department"]] if s.get("department") else []))}

def named(spec, track):
    slots = (spec.get("common") or spec.get("slots") or []) + ((spec.get("tracks") or {}).get(track) or [])
    out = set()
    for s in slots:
        out |= set(s.get("courses") or [])
        for g in s.get("groups", []):
            for term in g: out |= set(term)
    return out

results, failures = [], []
for mid in sorted(auto):
    path = hand.get(mid, auto[mid]); spec = json.load(open(path))
    for t in (list((spec.get("tracks") or {}).keys()) or [None]):
        cmd = [sys.executable, "engine/optimize.py", path, f"--math={MATH}", f"--entry-year={YEAR}", "--no-major-knowledge-overlap"] + ([f"--track={t}"] if t else [])
        t0 = time.time()
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120, env={**os.environ, "PYTHONHASHSEED": "0"})
        secs = round(time.time() - t0, 1)
        label = mid + (f" / {t}" if t else "")
        m = re.search(r"units used = ([\d.]+).*FREE COURSES = ([\d.-]+)", r.stdout)
        if not m:
            failures.append(f"{label}: did not solve ({(r.stderr.strip().split(chr(10)) or [''])[-1][:120]})"); results.append({"plan": label, "solved": False}); continue
        taken = course_rows(r.stdout)
        nm = named(spec, t); md = major_depts(spec, t)
        bad = [c for c, _ in taken if c in RESTRICTED and c not in nm and c.split()[0] not in md]
        if bad: failures.append(f"{label}: restricted course chosen though the major does not name it: {', '.join(bad)}")
        high = [c for c, slot in taken if not slot and int(c.split()[1][0]) >= 3]  # chosen for the Core or as a prerequisite
        results.append({"plan": label, "solved": True, "units": float(m.group(1)), "free": float(m.group(2)), "secs": secs,
                        "restricted": bad, "upper_level_open_choices": high, "no_schedule": "no four-year placement" in r.stdout})
        if mid == "business-ba" and t == "Finance":
            fin = {"BUSN 323", "BUSN 351", "ECO 234", "ECO 321", "ECO 333"}
            got = [c for c, slot in taken if slot == "track-three"]
            if len(got) != 3 or not set(got) <= fin or not any(not c.startswith("BUSN") for c in got):
                failures.append(f"Business / Finance: Finance electives wrong: {got}")
os.makedirs("results", exist_ok=True)
json.dump({"math": MATH, "entry_year": YEAR, "plans": results, "failures": failures}, open("results/plan-check.json", "w"), indent=1)
ok = [x for x in results if x.get("solved")]
print(f"{len(results)} plans, {len(ok)} solved, slowest {max((x['secs'] for x in ok), default=0)} s")
print(f"open choices at 300/400 level: {sum(1 for x in ok if x['upper_level_open_choices'])} plans "
      f"({', '.join(sorted({c for x in ok for c in x['upper_level_open_choices']}))})")
print(f"over 35 units: {', '.join(x['plan'] for x in ok if x['free'] < 0) or 'none'}")
print(f"no four-year schedule: {', '.join(x['plan'] for x in ok if x['no_schedule']) or 'none'}")
print("FAILURES:" if failures else "All checks passed.")
for f in failures: print("  " + f)
sys.exit(1 if failures else 0)
