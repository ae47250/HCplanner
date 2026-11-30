"""Run every major and concentration through the engine (basic and calculus placement, Fall 2026, the form's settings)
and check each plan with the independent oracle. Then plant known faults in one plan and confirm the oracle catches
each of them (a checker that passes everything proves nothing).
Usage: python3 tests/oracle/run_all.py      exit 0 = every plan clean and every planted fault caught
"""
import copy, glob, json, os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, "tests", "oracle"))
from check_plan import check

auto = {os.path.basename(f)[:-5]: f for f in glob.glob("data/2026-27/majors-auto/*.json")}
hand = {os.path.basename(f)[:-5]: f for f in glob.glob("data/2026-27/majors/*.json")}
tmp = tempfile.mkdtemp()

def plan_for(path, track, math, minors=()):
    out = os.path.join(tmp, "p.json")
    cmd = [sys.executable, "engine/optimize.py", path, f"--math={math}", "--entry-year=2026", "--no-major-knowledge-overlap", f"--plan-json={out}"]
    if track: cmd.append(f"--track={track}")
    for m in minors: cmd.append(f"--minor={m}")
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120, env={**os.environ, "PYTHONHASHSEED": "0"})
    if r.returncode != 0 or not os.path.exists(out): return None, (r.stderr.strip().split("\n") or [""])[-1][:150]
    d = json.load(open(out)); os.remove(out)
    return d, ""

fails, n = [], 0
for mid in sorted(auto):
    path = hand.get(mid, auto[mid]); spec = json.load(open(path))
    for t in (list((spec.get("tracks") or {}).keys()) or [None]):
        for math in ("basic", "calc"):
            n += 1
            label = f"{mid}{' / ' + t if t else ''} ({math})"
            d, err = plan_for(path, t, math)
            if d is None: fails.append(f"{label}: engine failed: {err}"); continue
            for x in check(d): fails.append(f"{label}: {x}")

# planted faults on Business - Finance
base, _ = plan_for("data/2026-27/majors/business-ba.json", "Finance", "basic")
def term_index(d, c): return next(i for i, t in enumerate(d["terms"]) if c in t["courses"])
def move(d, c, i):
    d["terms"][term_index(d, c)]["courses"].remove(c); d["terms"][i]["courses"].append(c)
wl = sorted(c for c, a in base["knowledge"] if a == "WL")
hfa = next(c for c in base["taken"] if c.startswith("HFA "))
hs = [c for c, a in base["knowledge"] if a == "HS"]
faults = {
    "drop a Finance elective": lambda d: d.update(major_slots=[x for x in d["major_slots"] if x[1] != "track-three"][:] + [x for x in d["major_slots"] if x[1] == "track-three"][1:]),
    "language 116 before 115": lambda d: (move(d, wl[1], 0), move(d, wl[0], 1)),
    "HFA in Year 1": lambda d: move(d, hfa, 0),
    "seminar in Winter": lambda d: move(d, "FY 101", 1),
    "wrong unit total": lambda d: d.update(units_used=d["units_used"] - 1),
    "course counted for a Core area it lacks": lambda d: d["knowledge"].append(["BUSN 211", "LA"]),
    "two HS courses from one department": lambda d: d.update(knowledge=d["knowledge"] + [["HIS 173", "HS"]], taken=d["taken"] + ["HIS 173"]),
    "Florence course added": lambda d: d.update(taken=d["taken"] + ["ENG 350"]),
    "overloaded Fall": lambda d: d["terms"][0].update(free=d["terms"][0]["free"] + 2),
    "BUSN 411 before senior year": lambda d: move(d, "BUSN 411", 3),
    "prerequisite missing (BUSN 211 removed)": lambda d: d.update(taken=[c for c in d["taken"] if c != "BUSN 211"]),
}
missed = []
for name, f in faults.items():
    d = copy.deepcopy(base); f(d)
    if not check(d): missed.append(name)
print(f"{n} plans checked; {len(fails)} problem(s); planted faults caught {len(faults) - len(missed)} of {len(faults)}")
for x in fails[:60]: print("  " + x)
for x in missed: print("  NOT CAUGHT: " + x)
sys.exit(1 if fails or missed else 0)
