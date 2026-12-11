"""Run every major and concentration through the engine (basic and calculus placement, Fall 2026, the form's settings)
and check each plan with the independent oracle. Then plant known faults in one plan and confirm the oracle catches
each of them (a checker that passes everything proves nothing).
Also runs every minor with a major, and six pairs of minors.
Usage: python3 tests/oracle/run_all.py      exit 0 = every plan clean and every planted fault caught
"""
import copy, re, glob, json, os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, "tests", "oracle"))
from check_plan import check
FLAG = ["--no-major-knowledge-overlap"] if os.environ.get("HC_READING") == "cautious" else []  # default = the planner's default reading (a course may count for a major and a Core area); HC_READING=cautious tests the other reading

auto = {os.path.basename(f)[:-5]: f for f in glob.glob("data/2026-27/majors-auto/*.json")}
hand = {os.path.basename(f)[:-5]: f for f in glob.glob("data/2026-27/majors/*.json")}
tmp = tempfile.mkdtemp()

def plan_for(path, track, math, minors=()):
    out = os.path.join(tmp, "p.json")
    cmd = [sys.executable, "engine/optimize.py", path, f"--math={math}", "--entry-year=2026", *FLAG, f"--plan-json={out}"]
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

# every minor with a major it is allowed with, plus pairs of minors
for f in sorted(glob.glob("data/2026-27/minors/*.json")):
    mn = json.load(open(f))
    maj = "data/2026-27/majors-auto/history-ba.json" if "history-ba" not in mn["not_with_majors"] else "data/2026-27/majors/economics-ba.json"
    n += 1
    d, err = plan_for(maj, None, "basic", [f])
    if d is None: fails.append(f"{os.path.basename(maj)} + {mn['id']}: engine failed: {err}"); continue
    for x in check(d): fails.append(f"{os.path.basename(maj)} + {mn['id']}: {x}")
PAIRS = [("data/2026-27/majors/business-ba.json", "Finance", ["economics-minor", "statistics-minor"]),
         ("data/2026-27/majors-auto/english-ba.json", "Literary Studies", ["music-minor", "theatre-minor"]),
         ("data/2026-27/majors-auto/psychology-ba.json", None, ["sociology-minor", "gender-studies-minor"]),
         ("data/2026-27/majors-auto/biology-ba.json", None, ["chemistry-minor", "biochemistry-minor"]),
         ("data/2026-27/majors-auto/political-science-ba.json", None, ["international-studies-minor", "spanish-minor"]),
         ("data/2026-27/majors/economics-ba.json", None, ["business-minor", "mathematics-minor"])]
for maj, t, ms in PAIRS:
    n += 1
    d, err = plan_for(maj, t, "basic", [f"data/2026-27/minors/{m}.json" for m in ms])
    if d is None: fails.append(f"{os.path.basename(maj)} + {ms}: engine failed: {err}"); continue
    for x in check(d): fails.append(f"{os.path.basename(maj)} + {ms}: {x}")

# the optional Social Justice Leadership certificate with a major, with a minor, and with a heavy major
CERT = "data/2026-27/certificates/social-justice-leadership-certificate.json"
def cert_plan(path, track, minors):
    out = os.path.join(tmp, "p.json")
    cmd = [sys.executable, "engine/optimize.py", path, "--math=basic", "--entry-year=2026", *FLAG, f"--plan-json={out}", f"--certificate={CERT}"]
    if track: cmd.append(f"--track={track}")
    cmd += [f"--minor=data/2026-27/minors/{m}.json" for m in minors]
    subprocess.run(cmd, capture_output=True, text=True, timeout=120, env={**os.environ, "PYTHONHASHSEED": "0"})
    if not os.path.exists(out): return None
    d = json.load(open(out)); os.remove(out); return d
for maj, t, ms in [("data/2026-27/majors-auto/sociology-ba.json", None, []), ("data/2026-27/majors/economics-ba.json", None, []),
                   ("data/2026-27/majors-auto/history-ba.json", None, ["sociology-minor"]),
                   ("data/2026-27/majors-auto/education-elementary-ba.json", "No teaching licence + Teaching Diverse Learners courses instead of a minor", [])]:
    n += 1
    d = cert_plan(maj, t, ms)
    if d is None: fails.append(f"{os.path.basename(maj)} + certificate: engine failed"); continue
    if not d.get("certificate"): fails.append(f"{os.path.basename(maj)} + certificate: the plan has no certificate"); continue
    for x in check(d): fails.append(f"{os.path.basename(maj)} + certificate: {x}")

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
    "BIO 161 and BIO 165 together": lambda d: (d.update(taken=d["taken"] + ["BIO 161", "BIO 165"]), d["terms"][0]["courses"].append("BIO 161"), d["terms"][1]["courses"].append("BIO 165")),
    "first-year-only course in Year 2": lambda d: (d.update(taken=d["taken"] + ["BIO 161"]), d["terms"][3]["courses"].append("BIO 161")),
}
mbase, _ = plan_for("data/2026-27/majors/business-ba.json", "Finance", "basic", ["data/2026-27/minors/economics-minor.json"])
def drop_unique(d):
    shared = {c for c, _ in d["major_slots"]}
    d["minors"][0]["slots"] = [x for x in d["minors"][0]["slots"] if x[0] in shared] + [x for x in d["minors"][0]["slots"] if x[0] not in shared][:1]
minor_faults = {
    "minor missing a required course": lambda d: d["minors"][0].update(slots=[x for x in d["minors"][0]["slots"] if x[0] != "ECO 113"]),
    "minor with fewer than 3 unique courses": drop_unique,
    "minor in the major's own discipline": lambda d: d.update(major_id="economics-ba"),
    "three minors": lambda d: d.update(minors=d["minors"] * 3),
}
faults.update({k: (lambda f: (lambda d: f(d)))(v) for k, v in minor_faults.items()})
# planted faults on Elementary Education (K-6 licensure) and Music: same-term, order and lesson-term rules
ebase, _ = plan_for("data/2026-27/majors-auto/education-elementary-ba.json", "K-6 licensure", "basic")
musbase, _ = plan_for("data/2026-27/majors-auto/music-ba.json", None, "basic")
def piece_twice(d):  # two terms of one lesson item in the same term
    i = next(i for i, t in enumerate(d["terms"]) if i > 0 and any(re.search(r"\(2/\d+\)$", c) for c in t["courses"]))
    c = next(c for c in d["terms"][i]["courses"] if re.search(r"\(2/\d+\)$", c))
    d["terms"][i]["courses"].remove(c); d["terms"][0]["courses"].append(c)
def piece_dropped(d):
    for t in d["terms"]: t["courses"] = [c for c in t["courses"] if not c.endswith("(1/4)")]
other_faults = {
    "EDU 403 not with student teaching": (ebase, lambda d: move(d, "EDU 403", 0 if term_index(d, "EDU 456") != 0 else 1)),
    "EDU 302 after student teaching": (ebase, lambda d: move(d, "EDU 302", min(term_index(d, "EDU 456") + 1, len(d["terms"]) - 2))),
    "two lesson terms in one term": (musbase, piece_twice),
    "a lesson term missing": (musbase, piece_dropped),
}
# planted faults for the even-load and exam-term rules; each must be caught BY THAT RULE (its message), not by another rule
def fw_idx(d): return [i for i, t in enumerate(d["terms"]) if t["kind"] != "Spring/May"]
def shift_free(d, src, dst, amt):
    d["terms"][src]["free"] -= amt; d["terms"][dst]["free"] += amt
def uneven(d):  # one later term 1.25 units lighter, another 1.25 heavier
    ix = fw_idx(d); src = max(ix[2:], key=lambda i: d["terms"][i]["free"]); dst = next(i for i in ix[2:] if i != src)
    shift_free(d, src, dst, 1.25)
def y1_heavy(d):  # exceed the later maximum even after the approved FY101 allowance
    ix = fw_idx(d); src = max(ix[2:], key=lambda i: d["terms"][i]["free"])
    load = lambda i: sum(__import__("check_plan").units(c) for c in d["terms"][i]["courses"]) + d["terms"][i]["free"]
    shift_free(d, src, ix[0], max(.75, max(load(i) for i in ix[2:]) - load(ix[0]) + .75))
rule_faults = {
    "Years 2-4 uneven": (musbase, uneven, "even load"),
    "Year 1 heaviest": (musbase, y1_heavy, "even load: Year 1"),
    "comprehensive exam not in final Winter": (musbase, lambda d: move(d, "MUS 499", fw_idx(d)[-2]), "exam:"),
}
missed = []
for name, (b_, f, want) in rule_faults.items():
    d = copy.deepcopy(b_); f(d)
    if not any(want in x for x in check(d)): missed.append(name)
for name, (b_, f) in other_faults.items():
    d = copy.deepcopy(b_); f(d)
    if not check(d): missed.append(name)
for name, f in faults.items():
    d = copy.deepcopy(mbase if name in minor_faults else base); f(d)
    if not check(d): missed.append(name)
print(f"{n} plans checked; {len(fails)} problem(s); planted faults caught {len(faults) + len(other_faults) + len(rule_faults) - len(missed)} of {len(faults) + len(other_faults) + len(rule_faults)}")
for x in fails[:60]: print("  " + x)
for x in missed: print("  NOT CAUGHT: " + x)
sys.exit(1 if fails or missed else 0)
