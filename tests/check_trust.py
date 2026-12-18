"""Trust round, Dec 17, 2026 (ChatGPT's test report, each case confirmed by a reviewer before it was fixed).
Every case is a statement a student was told that was not true, with its comparison case beside it."""
import json, os, re, sys
from pathlib import Path
REPO = str(Path(__file__).resolve().parents[1])
os.chdir(REPO); sys.path.insert(0, REPO); sys.path.insert(0, os.path.join(REPO, "api"))
from _common import run_plan

bad = 0
def check(name, ok, detail=""):
    global bad
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  | " + str(detail)[:300]))
    bad += not ok
def status(b): return (re.search(r"^STATUS: (.*)$", b.get("plan_text", ""), re.M) or [None, ""])[1]
def note(b, start): return next((l.strip() for l in b.get("plan_text", "").split("\n") if re.match(r"\s*\d+\. " + re.escape(start), l)), "")

# 1. Half of a minor's or major's courses at Hanover (catalogue p.8, p.11): the headline must not say "Nothing blocks".
TC = ["ECO 113", "ECO 114", "ECO 213", "ECO 221", "MAT 113"]
def minor(tc, **kw): return run_plan("psychology-ba", None, "precalc", True, False, 2025, True, None, ["economics-minor"], None, tc, 4, 2, "Fall", hanover_start=2026, transfer_courses=tc, **kw)
st, b = minor(TC)
n = note(b, "At least half at Hanover")
check("4 of 6 minor courses transferred: headline says at risk", st == 200 and "more than half of a major's or minor's courses taken elsewhere" in status(b) and "Nothing blocks" not in status(b), status(b))
check("the note gives the numbers and what to do", "needs at least 3 of its 6 courses taken at Hanover" in n and "This plan has 2" in n and "At least 1 more must be taken at Hanover" in n and "ask the chat" in n, n)
free_before = b.get("free_courses")
st, b = minor(["ECO 113", "ECO 114", "ECO 213", "MAT 113"])
check("3 of 6 at Hanover: no warning (comparison case)", st == 200 and not note(b, "At least half at Hanover") and "taken elsewhere" not in status(b), status(b))
st, b = minor(TC, half_at_hanover=True)
n = note(b, "Hanover courses added at your request")
check("on request the planner adds the Hanover course and says what it costs", st == 200 and "counts 3 of the 6" in n and not note(b, "At least half at Hanover") and b.get("free_courses") == free_before - 1 and "taken elsewhere" not in status(b), (b.get("free_courses"), free_before, n, b.get("error")))
TM = ["ECO 113", "ECO 114", "ECO 213", "ECO 214", "ECO 257", "ECO 221", "ECO 222", "MAT 113"]
st, b = run_plan("economics-ba", None, "precalc", True, False, 2025, True, None, None, None, TM, 4, 2, "Fall", hanover_start=2026, transfer_courses=TM, half_at_hanover=True)
planned = {re.sub(r" \(\d+/\d+\)$", "", c) for t in b.get("terms") or [] for c in t["courses"]}
check("for a major, no second statistics course is planned for a student who transferred one", st == 200 and not ({"MAT 217", "PSY 217"} & planned) and "counts 6 of the 12" in note(b, "Hanover courses added at your request"), (st, sorted(planned), b.get("error")))

PT = ["PSY 111", "PSY 220", "PSY 162", "PSY 231"]
st, b = run_plan("economics-ba", None, "precalc", True, False, 2025, True, None, ["psychology-minor"], None, PT, 4, 2, "Fall", hanover_start=2026, transfer_courses=PT, half_at_hanover=True)
check("a transferred course that was one of several choices can be replaced by another choice at Hanover", st == 200 and "counts 3 of the 6" in note(b, "Hanover courses added at your request"), (st, b.get("error"), note(b, "Hanover courses added at your request")))

# 2. "Fits in four years" only when a term plan exists (student T2, cautious reading).
STUDENTS = [s for v in json.load(open("tests/students.json")).values() if isinstance(v, list) for s in v if isinstance(s, dict)]
T2 = next(s for s in STUDENTS if s.get("id") == "T2")["input"]
def t2(overlap): return run_plan(T2["major"], None, T2["math"], overlap, False, T2["entry_year"], True, None, None, None, T2["completed"], T2["transfer_units"], T2["next_year"], T2["next_term"], hanover_start=T2["hanover_start"], transfer_courses=T2["transfer_courses"])
st1, shared = t2(True); st0, cautious = t2(False)
alt = cautious.get("if_core_overlap_allowed") or {}
check("no 'fits in four years' when the other reading has no term plan", st0 == 200 and st1 == 200 and shared.get("no_schedule_fit") is True and alt.get("fits_four_years") is False, (shared.get("no_schedule_fit"), alt))

# 3. A senior whose last Winter needs five courses: planned with the advisor's approval, not refused (catalogue p.14).
C5 = dict(next(s for s in STUDENTS if s.get("id") == "C5")["input"])
def senior(i): return run_plan(i["major"], None, i["math"], True, False, i["entry_year"], True, None, None, None, i["completed"], i["transfer_units"], i["next_year"], i["next_term"])
st, b = senior(C5)
check("the original senior (ECO 461 before its prerequisite) is still refused (comparison case)", st == 422 and "ECO 461" in b.get("error", ""), (st, b.get("error")))
V = dict(C5, next_term="Winter", completed=C5["completed"].replace("ECO 221", "ECO 214").replace("HFA 030", "HFA 096"), transfer_units=9.25)
st, b = senior(V)
check("five courses in the last Winter: a plan with the advisor's approval and the tuition said", st == 200 and b.get("approval_terms") and "advisor" in b.get("plan_text", "") and (b.get("tuition_terms") or "tuition" in b.get("plan_text", "").lower()), (st, b.get("error"), b.get("approval_terms"), b.get("tuition_terms")))

st, b = senior(dict(V, transfer_units=8.25))
check("seven units left for one Winter and one May is more than the approved 6.5: still a plain refusal, not a plan without terms", st == 422 and "cannot be finished" in b.get("error", ""), (st, b.get("error"), b.get("no_schedule_fit")))

# 4. A transferred course taken several times counts every time toward the credit from other schools (catalogue p.7: 17 units at Hanover).
def theatre(other): return run_plan("theatre-ba", None, "precalc", True, False, 2024, True, None, None, None, ["THR 051"] * 4, other, 3, "Fall", hanover_start=2026, transfer_core=["HS", "HS", "WL", "WL", "SL", "W1", "CP", "HW"], transfer_courses=["THR 051"] * 4)
st, b = theatre(9.75)
check("THR 051 four times elsewhere plus 17.75 other units: refused, more than 18 units from other schools", st == 400 and "at most 18 can count" in b.get("error", ""), (st, b.get("error")))
st, b = theatre(9.0)
check("the same student with 18 units from other schools is planned (comparison case)", st == 200 and not note(b, "At least 17 units at Hanover"), (st, b.get("error"), note(b, "At least 17 units at Hanover")))

st, b = run_plan("economics-ba", None, "precalc", True, False, 2024, True, None, None, None, ["ECO 113", "ECO 113"], 17, 3, "Fall", hanover_start=2026, transfer_courses=["ECO 113", "ECO 113"])
check("a full course typed twice counts once (18 units from other schools, planned)", st == 200, (st, b.get("error")))

print("RESULT:", "FAIL" if bad else "PASS")
sys.exit(1 if bad else 0)
