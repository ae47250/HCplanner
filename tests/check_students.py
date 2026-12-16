"""Fictional students who have already started (tests/students.json), run through the live-site path
(api/_common.run_plan: planner, then the independent checker).

Judging rule (written before the first run, Dec 1 2026). For each student:
  1. the status is the expected one (a list means any of them). 200 also means the independent checker passed the plan.
  2. for a 200 plan:
     a. no completed course appears in the term plan (a course the program requires several times may appear for the
        remaining times only, shown as "CODE (k/n)");
     b. the first term shown is the next term to plan, and no earlier term is shown;
     c. every listed note fragment appears in the plan text; "if_200_one_of_notes" needs at least one of them;
     d. the free-course figure equals 35 minus the units used (no hidden counting);
     e. courses in "never_in_terms" are not planned; notes in "not_notes" do not appear.
  3. for a 400 or 422, the error mentions the listed fragment (if any).
Usage: python3 tests/check_students.py      exit 0 = every student meets every expectation
"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT); sys.path.insert(0, ROOT)
from api._common import run_plan

TERMS = ["Fall", "Winter", "Spring/May"]
CAT_UNITS = {c: v.get("units", 1.0) for c, v in json.load(open("data/2026-27/catalogue-courses.json")).items()}
bad = 0
for s in json.load(open("tests/students.json"))["students"]:
    if sys.argv[1:] and s['id'] not in sys.argv[1:]: continue
    i, e = s["input"], s["expect"]
    st, b = run_plan(i["major"], i.get("track"), i.get("math", "basic"), i.get("overlap", os.environ.get("HC_READING") != "cautious"), i.get("multi_knowledge", False), i.get("entry_year", 2026), True, i.get("hs_language"),
                     i.get("minors"), i.get("certificate"), i.get("completed"), i.get("transfer_units", 0), i.get("next_year"), i.get("next_term"),
                     hanover_start=i.get("hanover_start"), transfer_core=i.get("transfer_core"), transfer_courses=i.get("transfer_courses"),
                     major2=i.get("major2"), track2=i.get("track2"))
    probs = []
    want = e["status"] if isinstance(e["status"], list) else [e["status"]]
    if st not in want: probs.append(f"status {st}, expected {want}: {b.get('error') or b.get('checker_problems')}")
    if st == 200:
        t = b["plan_text"]
        rows = re.findall(r"^\s+Year (\d) (Fall|Winter|Spring/May)\s+\d{4}: (.*?)\s{2,}", t, re.M)
        done = set(b.get("completed") or [])
        for yr, kind, cs in rows:
            for c in [x.strip() for x in cs.split(",") if x.strip() and x.strip() != "-"]:
                base = re.sub(r" \(\d+/\d+\)$", "", c)
                if base in done and not re.search(r" \(\d+/\d+\)$", c): probs.append(f"a: completed course {c} is planned again (Year {yr} {kind})")
                if base in e.get("never_in_terms", []): probs.append(f"e: {base} is planned but should not be")
        ny, nt = b["next_term"].split(":")
        if rows:
            first = (int(rows[0][0]), rows[0][1])
            if first != (int(ny), {"Fall": "Fall", "Winter": "Winter", "Spring": "Spring/May"}[nt]): probs.append(f"b: first term shown is Year {first[0]} {first[1]}, expected Year {ny} {nt}")
        elif "no four-year placement" not in t and not re.search(r"these courses need [\d.]+ units, but at most [\d.]+ of them fit", t): probs.append("b: no term plan and no explanation")
        for frag in e.get("notes", []):
            if frag not in t: probs.append(f"c: note missing: '{frag}'")
        for frag in e.get("not_notes", []):
            if frag in t: probs.append(f"c: note should not appear: '{frag}'")
        if e.get("if_200_one_of_notes") and not any(f_ in t for f_ in e["if_200_one_of_notes"]): probs.append(f"c: none of {e['if_200_one_of_notes']} in the plan")
        # f. units with no term (Nursing 1+2+1; Dec 5 2026, ChatGPT review): the amounts equal the units of the courses named, the
        #    other reading never "fits in four years" while something has no term, and the expectations below hold
        for tag, u in (("plan", b.get("unplaced")), ("other reading", (b.get("if_core_overlap_allowed") or {}).get("unplaced"))):
            if u and abs(sum(CAT_UNITS.get(c, 1.0) for c in u["required"]) - u["required_units"]) > 1e-9: probs.append(f"f: {tag}: required_units {u['required_units']} differ from the courses named {u['required']}")
        alt = b.get("if_core_overlap_allowed") or {}
        if alt.get("fits_four_years") and any((alt.get("unplaced") or {}).get(k_) for k_ in ("required_units", "free_units")): probs.append("f: other reading said to fit in four years while units have no term")
        has = any((b.get("unplaced") or {}).get(k_) for k_ in ("required_units", "free_units"))
        if "has_unplaced" in e and has != e["has_unplaced"]: probs.append(f"f: units with no term: {b.get('unplaced')}, expected {'some' if e['has_unplaced'] else 'none'}")
        if "alt_fits_four_years" in e and alt.get("fits_four_years") != e["alt_fits_four_years"]: probs.append(f"f: other reading fits_four_years {alt.get('fits_four_years')}, expected {e['alt_fits_four_years']}")
        # g. the terms that need the advisor's approval and the terms that cost extra tuition (Dec 6 2026, ChatGPT Batch 2 review): the
        #    lists equal the expected ones, every listed term is named in the plan's notes, and the two theses records match the expected courses
        for key in ("approval_terms", "tuition_terms"):
            if key in e and b.get(key) not in [e[key], *e.get(key + "_also", [])]: probs.append(f"g: {key} {b.get(key)}, expected {e[key]}")
            for x_ in b.get(key) or []:
                if x_ not in t: probs.append(f"g: {key}: {x_} is not named in the plan's notes")
        if "two_theses" in e and [r["courses"] for r in b.get("two_theses", [])] != e["two_theses"]: probs.append(f"g: two_theses {[r['courses'] for r in b.get('two_theses', [])]}, expected {e['two_theses']}")
        m = re.search(r"units used = ([\d.]+).*FREE COURSES = ([\d.-]+)", t)
        if m and abs(35 - float(m.group(1)) - float(m.group(2))) > 1e-9: probs.append("d: free courses is not 35 minus units used")
    elif e.get("error") and e["error"] not in (b.get("error") or ""): probs.append(f"error does not mention '{e['error']}': {b.get('error')}")
    print(f"{'PASS' if not probs else 'FAIL'}  {s['id']} {s['who'][:70]}  (status {st}{', free ' + str(b.get('free_courses')) if st == 200 else ''})")
    for x in probs: print("      " + x)
    bad += bool(probs)
# the second planner run (the other reading's number) fails: the plan still arrives and says the number could not be calculated (ChatGPT review of PR #2)
import subprocess, api._common as _C
_real, _n = _C.subprocess.run, [0]
def _second_fails(*a, **k):
    _n[0] += 1
    if _n[0] == 2: raise subprocess.TimeoutExpired(a[0], 1)
    return _real(*a, **k)
_C.subprocess.run = _second_fails
_st, _b = run_plan("business-ba", "Finance", "basic", True)
_C.subprocess.run = _real
_ok = _st == 200 and "could not be calculated just now" in _b["plan_text"] and "this plan would leave" not in _b["plan_text"]
print(f"{'PASS' if _ok else 'FAIL'}  second run fails: the plan arrives and says the other number could not be calculated (status {_st})")
bad += not _ok
print("RESULT:", "PASS" if not bad else f"FAIL ({bad})")
sys.exit(1 if bad else 0)
