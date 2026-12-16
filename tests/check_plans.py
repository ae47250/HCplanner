"""Run every major and concentration through the engine the way the form does, and check each plan.

Checks (each one names the student problem it guards against):
  1. every plan solves                       - a student must never get "the planner could not solve this major"
  2. no restricted course is chosen unless the major names it or draws from its department
                                              - a first-year should not be sent to Florence or a class taught in German by default
  3. Core courses chosen by the engine are 100- or 200-level where a same-cost choice exists (reported, not failed)
  5. a 100-level World Language course is in Years 1-2 (fail otherwise); report plans where it is not Year 1 Fall then Winter
  6. a Core Health and Fitness activity course (HFA) is in Year 3 (owner rule)
  7. report plans with no W1 course in the first Fall (catalogue: "if at all possible")
  8. offering patterns from the 2025-26 and 2026-27 schedules, in Years 2-4 (Dec 4 2026, after ChatGPT found ECO 213 and
     ECO 214 in one term): a course in a term it never ran, or in the year it did not run when it ran in only one of the
     two years, must carry a note saying so; two courses that swapped opposite terms between the years are never together
  4. the original failure: Business - Finance returns the Finance electives (3 of BUSN 323, BUSN 351, ECO 234, ECO 321,
     ECO 333, at least one outside Business)
Usage (from the project folder): python3 tests/check_plans.py [--math=basic] [--entry-year=2026]   (HC_READING=cautious: the other Core-overlap reading)
Exit code 0 = all checks passed. Results are also written to results/plan-check.json.
"""
import glob, json, os, re, subprocess, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
MATH = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--math=")), "basic")
YEAR = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--entry-year=")), "2026")
auto = {os.path.basename(f)[:-5]: f for f in glob.glob("data/2026-27/majors-auto/*.json")}
hand = {os.path.basename(f)[:-5]: f for f in glob.glob("data/2026-27/majors/*.json")}
sys.path.insert(0, "engine")
FLAG = ["--no-major-knowledge-overlap"] if os.environ.get("HC_READING") == "cautious" else []  # default = the planner's default reading (a course may count for a major and a Core area); HC_READING=cautious tests the other reading
import termsched as TS
NM = {"Fall": "FALL", "Winter": "WINTER", "Spring/May": "MAY"}
def pattern_failures(label, terms, stdout):
    notes = stdout[stdout.find("\nADVISOR NOTES"):]; out = []
    for c, (y, k) in terms.items():
        b = re.sub(r" \(\d+/\d+\)$", "", c)
        if y == 1 or not re.match(r"[A-Z]{2,5} \d{3}$", b) or int(b[-3:]) >= 900 or b not in TS.S25 and b not in TS.S26: continue
        ay = int(YEAR) + y - 1; seen = set(TS.S25.get(b, [])) | set(TS.S26.get(b, [])); stated = (TS.OFFER.get(b) or {}).get("terms")
        if NM[k] not in seen and not stated and not re.search(re.escape(b) + r" ran only in", notes): out.append(f"{label}: {b} in {k} Year {y}, a term it never ran, with no note")
        if (b in TS.S25) != (b in TS.S26) and ay % 2 != (2025 if b in TS.S25 else 2026) % 2 and (TS.OFFER.get(b) or {}).get("pattern") not in ("alternate_years", "rare") \
                and not re.search(re.escape(b) + r"[^\n]*?not the expected year", notes): out.append(f"{label}: {b} in Year {y}, a year it may not run, with no note")
    for a_, b_ in TS.SWAP_PAIRS:
        if a_ in terms and terms.get(a_) == terms.get(b_) and terms[a_][0] > 1: out.append(f"{label}: {a_} and {b_} swapped opposite terms in both schedule years but are together in {terms[a_][1]} Year {terms[a_][0]}")
    return out
RESTRICTED = {c for c in json.load(open("data/2026-27/restricted-courses.json")) if not c.startswith("_")}
row_re = re.compile(r"^([A-Z]{2,5} \d{3}[A-Z]?)\s")

def course_rows(stdout):
    """(code, major slot or "") for each course in the engine's course table, read by column position like the form does."""
    lines = stdout.split("\n")
    h = next(i for i, l in enumerate(lines) if l.startswith("course") and "counts toward" in l)
    a, b = lines[h].index("counts toward"), lines[h].index("Knowledge")
    out = []
    for l in lines[h + 1:]:
        if l.startswith("units used"): break
        m = row_re.match(l)
        if m: out.append((m.group(1), l[a:b].strip()))
    return out

def term_of(stdout):
    """course -> (year, term) from the TERM PLAN lines."""
    out = {}
    for m in re.finditer(r"^\s+Year (\d) (Fall|Winter|Spring/May)\s+\d{4}: (.*?)\s{2,}[\d.]+ required", stdout, re.M):
        for c in [x.strip() for x in m.group(3).split(",") if x.strip() and x.strip() != "-"]:
            out[c] = (int(m.group(1)), m.group(2))
    return out

def knowledge_and_skills(stdout):
    lines = stdout.split("\n")
    h = next(i for i, l in enumerate(lines) if l.startswith("course") and "counts toward" in l)
    b, c2 = lines[h].index("Knowledge"), lines[h].index("Skills")
    out = {}
    for l in lines[h + 1:]:
        if l.startswith("units used"): break
        m = row_re.match(l)
        if m: out[m.group(1)] = (l[b:c2].strip(), l[c2:c2 + 17].strip())
    return out

def major_depts(spec, track):
    slots = (spec.get("common") or spec.get("slots") or []) + ((spec.get("tracks") or {}).get(track) or [])
    return {d for s in slots for d in (s.get("departments") or ([s["department"]] if s.get("department") else []))}

ADDITIONS = json.load(open("data/2026-27/major-additions.json"))
def named(spec, track):
    add = [x for x in (ADDITIONS.get(spec.get("id")) or {}).get("slots", []) if not x.get("tracks") or track in x["tracks"]]  # runtime additions name courses too
    slots = (spec.get("common") or spec.get("slots") or []) + ((spec.get("tracks") or {}).get(track) or []) + add
    out = set()
    for s in slots:
        out |= set(s.get("courses") or [])
        for g in s.get("groups", []):
            for term in g: out |= set(term)
    return out

results, failures = [], []
for mid in sorted(auto):
    if os.environ.get("HC_PLAN_ONLY") and mid != os.environ["HC_PLAN_ONLY"]: continue
    path = hand.get(mid, auto[mid]); spec = json.load(open(path))
    for t in (list((spec.get("tracks") or {}).keys()) or [None]):
        cmd = [sys.executable, "engine/optimize.py", path, f"--math={MATH}", f"--entry-year={YEAR}", *FLAG] + ([f"--track={t}"] if t else [])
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
        terms = term_of(r.stdout); ks = knowledge_and_skills(r.stdout)
        wl100 = sorted(c for c, (k, _) in ks.items() if "WL" in k.split(",") and c.split()[1][0] == "1")
        wl_late = [c for c in wl100 if c in terms and terms[c][0] > 2]
        if wl_late: failures.append(f"{label}: 100-level language course after Year 2: {wl_late}")
        wl_not_ideal = bool(terms) and len(wl100) == 2 and not (terms.get(wl100[0]) == (1, "Fall") and terms.get(wl100[1]) == (1, "Winter"))
        hfa_bad = [c for c, slot in taken if c.startswith("HFA ") and not slot and c in terms and terms[c][0] != (4 if "Years 2-3 at" in r.stdout else 3)]  # Year 3 at another school: the first Hanover year after it
        failures += pattern_failures(label, terms, r.stdout)
        if hfa_bad: failures.append(f"{label}: Health and Fitness course not in Year 3: {hfa_bad}")
        no_w1_first = bool(terms) and not any("W1" in ks.get(c, ("", ""))[1] and terms[c] == (1, "Fall") for c in terms)
        results.append({"plan": label, "solved": True, "wl_not_year1_fall_winter": wl_not_ideal, "no_w1_first_fall": no_w1_first, "units": float(m.group(1)), "free": float(m.group(2)), "secs": secs,
                        "restricted": bad, "upper_level_open_choices": high, "no_schedule": "no four-year placement" in r.stdout})
        # major's own 100-level courses in Years 1-2 (catalogue: 100/200-level courses are for first-year students and sophomores)
        intro_late = [c for c, slot in taken if slot and re.match(r"[A-Z]+ 1\d\d", c) and c in terms and terms[c][0] > 2]
        if intro_late: failures.append(f"{label}: major 100-level course after Year 2: {intro_late}")
        if mid == "french-ba" and "FRE 320" in terms:  # FRE 320 prepares students for advanced French literature courses
            early = [c for c in ("FRE 310", "FRE 311", "FRE 332", "FRE 335", "FRE 336") if c in terms and (terms[c][0], ["Fall", "Winter", "Spring/May"].index(terms[c][1])) <= (terms["FRE 320"][0], ["Fall", "Winter", "Spring/May"].index(terms["FRE 320"][1]))]
            if early: failures.append(f"{label}: French literature course not after FRE 320: {early}")
        if mid == "business-ba" and t == "Finance":
            fin = {"BUSN 323", "BUSN 351", "ECO 234", "ECO 321", "ECO 333"}
            got = [c for c, slot in taken if slot == "track-three"]
            if len(got) != 3 or not set(got) <= fin or not any(not c.startswith("BUSN") for c in got):
                failures.append(f"Business / Finance: Finance electives wrong: {got}")
os.makedirs("results", exist_ok=True)
json.dump({"reading": "cautious" if FLAG else "default", "math": MATH, "entry_year": YEAR, "plans": results, "failures": failures}, open("results/plan-check.json", "w"), indent=1)
ok = [x for x in results if x.get("solved")]
print(f"{len(results)} plans, {len(ok)} solved, slowest {max((x['secs'] for x in ok), default=0)} s")
print(f"open choices at 300/400 level: {sum(1 for x in ok if x['upper_level_open_choices'])} plans "
      f"({', '.join(sorted({c for x in ok for c in x['upper_level_open_choices']}))})")
print(f"over 35 units: {', '.join(x['plan'] for x in ok if x['free'] < 0) or 'none'}")
print(f"no four-year schedule: {', '.join(x['plan'] for x in ok if x['no_schedule']) or 'none'}")
print(f"language not in Year 1 Fall then Winter: {', '.join(x['plan'] for x in ok if x.get('wl_not_year1_fall_winter')) or 'none'}")
print(f"no W1 course in the first Fall: {', '.join(x['plan'] for x in ok if x.get('no_w1_first_fall')) or 'none'}")
print("FAILURES:" if failures else "All checks passed.")
for f in failures: print("  " + f)
sys.exit(1 if failures else 0)
