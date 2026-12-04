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
bad = 0
for s in json.load(open("tests/students.json"))["students"]:
    i, e = s["input"], s["expect"]
    st, b = run_plan(i["major"], i.get("track"), i.get("math", "basic"), False, False, i.get("entry_year", 2026), True, i.get("hs_language"),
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
        elif "no four-year placement" not in t: probs.append("b: no term plan and no explanation")
        for frag in e.get("notes", []):
            if frag not in t: probs.append(f"c: note missing: '{frag}'")
        for frag in e.get("not_notes", []):
            if frag in t: probs.append(f"c: note should not appear: '{frag}'")
        if e.get("if_200_one_of_notes") and not any(f_ in t for f_ in e["if_200_one_of_notes"]): probs.append(f"c: none of {e['if_200_one_of_notes']} in the plan")
        m = re.search(r"units used = ([\d.]+).*FREE COURSES = ([\d.-]+)", t)
        if m and abs(35 - float(m.group(1)) - float(m.group(2))) > 1e-9: probs.append("d: free courses is not 35 minus units used")
    elif e.get("error") and e["error"] not in (b.get("error") or ""): probs.append(f"error does not mention '{e['error']}': {b.get('error')}")
    print(f"{'PASS' if not probs else 'FAIL'}  {s['id']} {s['who'][:70]}  (status {st}{', free ' + str(b.get('free_courses')) if st == 200 else ''})")
    for x in probs: print("      " + x)
    bad += bool(probs)
print("RESULT:", "PASS" if not bad else f"FAIL ({bad})")
sys.exit(1 if bad else 0)
