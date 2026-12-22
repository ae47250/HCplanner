"""Engine round, Dec 18, 2026: Explore by the declaration deadline, keep_open, capstones in the final year, the late Economics
decider, and the small engine items (each a student problem a reviewer confirmed). Each case states what the student must see."""
import glob, json, os, re, sys
from pathlib import Path
REPO = str(Path(__file__).resolve().parents[1])
os.chdir(REPO); sys.path.insert(0, REPO); sys.path.insert(0, os.path.join(REPO, "api"))
from _common import run_plan, AUTO, HAND

bad = 0
def check(name, ok, detail=""):
    global bad
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  | " + str(detail)[:400]))
    bad += not ok
def note(b, start): return next((l.strip() for l in b.get("plan_text", "").split("\n") if re.match(r"\s*\d+\. " + re.escape(start), l)), "")
def where(b, code): return [f"{t['year']}:{t['kind']}" for t in b.get("terms") or [] for c in t["courses"] if c == code]
def courses(b): return sorted(re.sub(r"@.*", "", c) for c in b.get("current_schedule", []))
def units(b, upto):  # major and minor units in terms before index upto (Year 1 Fall = 0; 5 = through Year 2 Winter)
    codes = {c for pr in b["programs"] if pr["role"].startswith("M") for g in pr["groups"] for c in g["courses"]}
    return sum(b["course_units"].get(re.sub(r" \(\d+/\d+\)$", "", c), 1) for t in b["terms"] if (t["year"] - 1) * 3 + ["Fall", "Winter", "Spring/May"].index(t["kind"]) < upto
               for c in t["courses"] if re.sub(r" \(\d+/\d+\)$", "", c) in codes and not re.search(r" 9\d\d \(", c))

# 1. Explore: Balanced's own courses, fewer major and minor units through Year 2 Winter, Year 1 no heavier.
for m in ("economics-ba", "psychology-ba", "history-ba"):
    sb, b = run_plan(m, math="precalc")
    se, e = run_plan(m, math="precalc", strategy="explore")
    ok = sb == se == 200 and e["checked_by_oracle"] and units(e, 5) < units(b, 5) and units(e, 3) <= units(b, 3) and courses(e) == courses(b) and e["free_courses"] == b["free_courses"]
    check(f"Explore {m}: {units(e, 5) if se == 200 else '-'} units by Year 2 Winter instead of {units(b, 5)}, same courses, Year 1 no heavier", ok, e.get("error"))
    check(f"Explore {m}: the note names the moved courses, through Year 2 Winter, no change message", re.search(r"Explore moves [A-Z]+ \d{3} from Year \d \w+ to Year \d \w+", e.get("plan_text", "")) and "through Year 2 Winter" in note(e, "Explore moves") and not e.get("change_text"), note(e, "Explore moves"))
st, e = run_plan("economics-ba", math="precalc", entry_year=2025, next_year=2, next_term="Spring", completed="FY 101, ENG 176, PSY 111, SPA 115, SPA 116, HIS 215, THS 172, MAT 101, BIO 161, SOC 164, PHI 165, ARTD 171, AST 166, CS 220, PSY 162", strategy="explore")
check("Explore with no term left before the deadline: the specific reason", st == 422 and "February 26, 2027" in e["error"] and "nothing to make lighter" in e["error"], e)

# Explore never costs more than Balanced (reviewers, Dec 18 2026): no new tuition or approval term, no new "may not run then" warning.
RISK = lambda p: set(re.findall(r"[A-Z]{2,5} \d{3}", " ".join(l for l in p.get("plan_text", "").split("\n") if re.match(r"\s*\d+\. (Term is an estimate|Ran in only one of the last two years|Not on the last two schedules|Runs every other year, year unknown):", l) or "not the expected year" in l)))
def no_dearer(b, e): return set(e["tuition_terms"]) <= set(b["tuition_terms"]) and set(e["approval_terms"]) <= set(b["approval_terms"]) and RISK(e) <= RISK(b)
st, e = run_plan("engineering-bs", math="calc", strategy="explore")
# Dec 22 2026 (DET round): the lighter Explore start now runs over in Year 3 (Winter and Spring 2029) instead of Year 4 (2030);
# the reason names the terms the Explore attempt itself would add (api/_common.py:251), so only the year changed
check("Engineering BS: no Explore that adds extra tuition, and the reason says where", st == 422 and "would mean extra tuition in Winter and Spring 2029" in e["error"] and e["error"].endswith("Use Balanced."), e)
for m, mp in (("biology-bs", "precalc"), ("computer-science-bs", "calc")):
    sb, b = run_plan(m, math=mp); se, e = run_plan(m, math=mp, strategy="explore")
    check(f"Explore {m}: shown only when it costs no more than Balanced", sb == 200 and (se == 200 and no_dearer(b, e) and where(e, "CHE 161") == where(b, "CHE 161") or se == 422 and e["error"].startswith("Explore isn't shown: ")), (se, e.get("error"), RISK(e) - RISK(b) if se == 200 else ""))

# 2. keep_open: same free count, Core picks that also count for the named field, the note, and the limits.
s0, b0 = run_plan("economics-ba", math="precalc")
s1, b1 = run_plan("economics-ba", math="precalc", keep_open=["psychology-ba"])
check("keep_open Psychology: same free count, PSY 111 now in the plan", s0 == s1 == 200 and b1["checked_by_oracle"] and b1["free_courses"] == b0["free_courses"] == 14.25 and "PSY 111" in b1["course_units"] and "PSY 111" not in b0["course_units"], (b0.get("free_courses"), b1.get("free_courses")))
n = note(b1, "Keeping other fields open")
check("keep_open note names the shared course and what may cost a class", "PSY 111 counts for Psychology and your Historical and Social Perspectives Core" in n and "may cost one class of your own choice" in n, n)
s2, b2 = run_plan("economics-ba", math="precalc", keep_open=["art-minor"])
check("keep_open Art minor: ARTD 171 at no cost", s2 == 200 and "ARTD 171" in b2["course_units"] and b2["free_courses"] == b0["free_courses"], b2.get("free_courses"))
st, b = run_plan("economics-ba", math="precalc", keep_open=["statistics-minor"])
check("keep_open Statistics: MAT 217, already in the Economics plan, is named", "MAT 217 counts for Statistics and your Economics major" in note(b, "Keeping other fields open"), note(b, "Keeping other fields open"))
st, b = run_plan("economics-ba", math="precalc", keep_open=["business-ba"])
n = note(b, "Keeping other fields open")
check("keep_open Business: ECO 113 named, track-only courses say their track, no 'Core area you still need'", "ECO 113 counts for Business and your Economics major" in n and "track only)" in n and "still need" not in n, n)
late100 = lambda p: note(p, "100-level course in Year 3 or 4")
hk = dict(math="basic", entry_year=2024, completed="FY 101, HIS 111, HIS 112, ENG 176, SPA 115, SPA 116", transfer_units=8, next_year=3, next_term="Fall")
_, h0 = run_plan("history-ba", **hk); _, h1 = run_plan("history-ba", **hk, keep_open=["biology-ba", "psychology-ba", "art-and-design-ba"])
check("keep_open adds no 100-level course for a junior (no new warning)", h1["free_courses"] == h0["free_courses"] and len(set(re.findall(r"[A-Z]{2,5} \d{3}", late100(h1)))) <= len(set(re.findall(r"[A-Z]{2,5} \d{3}", late100(h0)))), (late100(h0), late100(h1)))
st, e = run_plan("economics-ba", math="precalc", keep_open=["psychology-ba", "art-minor", "history-ba", "biology-ba", "french-minor", "music-ba"])
check("six fields: the planner asks which three", st == 400 and e["error"] == "The planner can keep up to three fields open at once. You named six: Psychology, Art, History, Biology, French, Music. Which three matter most to you right now?", e)
st, e = run_plan("economics-ba", math="precalc", keep_open=["astrology-ba"])
check("unknown field: named in the refusal", st == 400 and "'astrology-ba'" in e["error"], e)

# 3. Culminating experience in the final year, every major with such a slot, Balanced and Explore (and Year 3 for One Year Early).
culm = lambda sl: sl.get("id") == "culminating" or "culminating experience" in (sl.get("label") or "").lower()
late_capstones = []
for mid in sorted(AUTO):
    spec = json.load(open(HAND.get(mid) or AUTO[mid]))
    if spec.get("no_term_plan"): continue
    for tr in (list(spec.get("tracks") or {}) or [None]):
        slots = (spec.get("common") or spec.get("slots") or []) + ((spec.get("tracks") or {}).get(tr) or [])
        if not any(culm(s) for s in slots): continue
        for strat in ("balanced", "explore"):
            st, b = run_plan(mid, tr, "precalc", strategy=strat)
            if strat == "explore" and st == 422 and b["error"].startswith("Explore isn't shown: "): continue  # no lighter timing exists (Spanish: one prerequisite chain); the form says why
            if st != 200 or not b.get("terms"): late_capstones.append((mid, tr, strat, st, b.get("error"))); continue
            if strat == "explore": late_capstones += [(mid, tr, "explore costs more than Balanced")] if not no_dearer(bal_, b) else []
            else: bal_ = b
            caps = [c for pr in b["programs"] if pr["role"] == "M1" for g in pr["groups"] if "culminating" in g["label"].lower() for c in g["courses"]]
            late_capstones += [(mid, tr, strat, c, where(b, c)) for c in caps if any(not w.startswith("4:") for w in where(b, c))]
            if not caps: late_capstones.append((mid, tr, strat, "no culminating course in the plan"))
check("no culminating-experience course before Year 4 in any major (Balanced and Explore)", not late_capstones, late_capstones)
for d in ("chemistry-ba", "data-science-ba", "english-ba", "gender-studies-ba", "kinesiology-integrative-physiology-ba"):
    check(f"{d} has a culminating-experience slot", any(culm(s) for s in (json.load(open(AUTO[d])).get("slots") or []) + [s for t in (json.load(open(AUTO[d])).get("tracks") or {}).values() for s in t]))
st, b = run_plan("spanish-ba", math="precalc")
check("Spanish still has 16.25 free units, SPA 457 or 471 in Year 4", st == 200 and b["free_courses"] == 16.25 and all(w.startswith("4:") for c in ("SPA 457", "SPA 471") for w in where(b, c)) and (where(b, "SPA 457") or where(b, "SPA 471")), b.get("free_courses"))
st, e = run_plan("spanish-ba", math="precalc", strategy="explore")
check("Spanish Explore: no SPA 457 in Year 1 any more; the reason when no lighter plan exists", st == 422 and "than the 2 in Balanced. Use Balanced." in e["error"], e)
for m, code in (("economics-ba", "ECO 461"), ("psychology-ba", "PSY 462"), ("history-ba", "HIS 471")):
    st, b = run_plan(m, math="precalc", transfer_units=8, strategy="early")
    check(f"One Year Early {m}: {code} is in Year 3, the final year", st == 200 and b["checked_by_oracle"] and where(b, code) and all(w.startswith("3:") for w in where(b, code)), (st, b.get("error"), where(b, code)))
st, b = run_plan("spanish-ba", math="precalc", transfer_units=8, strategy="early")  # the SPA 217-219-228-320 chain needs more Fall and Winter terms than three years leave (same before this round)
check("One Year Early Spanish: still refused with the reason, no SPA 457 or 471 before Year 3", st == 422 and "three-year" in b["error"] or st == 200 and all(w.startswith("3:") for c in ("SPA 457", "SPA 471") for w in where(b, c)), (st, b.get("error")))

# 4. Late Economics decider: Year 2 Spring start with no ECO 113/114 gets a full plan, both in Year 3 Fall, flagged late.
st, b = run_plan("economics-ba", entry_year=2025, completed="FY 101, ENG 176, PSY 111, SPA 115, SPA 116, HIS 215, THS 172, MAT 101, BIO 161, SOC 164, PHI 165, ARTD 171, AST 166, CS 220, PSY 162", next_year=2, next_term="Spring")
check("late Economics decider: a full plan with ECO 113 and 114 in Year 3 Fall", st == 200 and b["checked_by_oracle"] and b.get("terms") and where(b, "ECO 113") == where(b, "ECO 114") == ["3:Fall"], (st, b.get("error"), b.get("schedule_failure")))
check("late Economics decider: Planned late notes", "No term left by the end of Year 2 offers it" in note(b, "Planned late: ECO 113") and note(b, "Planned late: ECO 114"), note(b, "Planned late"))
st, b = run_plan("history-ba", minors=["economics-minor"], math="basic", entry_year=2025, completed="FY 101, ENG 176, PSY 111, SPA 115, SPA 116, HIS 215, THS 172, MAT 101, BIO 161, SOC 164, PHI 165, ARTD 171, AST 166, CS 220, PSY 162", next_year=2, next_term="Spring")
n = note(b, "Planned late: ECO 113")
check("Economics minor from Year 2 Spring: the minor's own deadline is quoted, ask the department, At risk", "the Economics minor requires 113 and 114 'by end of sophomore year' (catalogue p.89)" in n and "Ask the Economics department whether you can still complete the minor" in n and "At risk" in (re.search(r"^STATUS: (.*)$", b["plan_text"], re.M) or [None, ""])[1], n)
sb, b = run_plan("biology-bs", math="basic", entry_year=2027)
stat = (re.search(r"^STATUS: (.*)$", b["plan_text"], re.M) or [None, ""])[1]
# Dec 22 2026 (DET round): the check names the rule, not one course. BIO 231 opened five courses only in the plan that
# happened to pick electives needing it; now that ties are broken the same way every time, the plan picks electives that
# don't need BIO 231, so the rule is checked for every course that opens another planned course.
PRE = json.load(open("data/2026-27/prerequisites.json"))
_plan = {re.sub(r" \(\d+/\d+\)$", "", c) for t in b.get("terms") or [] for c in t["courses"]}
_opens = [c for c in sorted(_plan) if any(c in g for d in _plan for g in PRE.get(d, {}).get("all_of", []))]
check("Biology BS: no course that opens another planned course is left to the last year, and a last-year risk shows in STATUS", sb == 200 and _opens and not any(w.startswith("4:") for c in _opens for w in where(b, c)) and (not note(b, "Required course in your last year") or "a required course in your last year may not run that year" in stat), (where(b, "BIO 231"), stat))
c5 = next(c for c in json.load(open("tests/students.json"))["students"] if c["id"] == "C5")["input"]
st, b = run_plan(c5["major"], math=c5["math"], entry_year=c5["entry_year"], next_year=4, next_term="Fall", transfer_units=8, completed=c5["completed"])
check("the senior C5 case is still refused", st == 422, (st, b.get("error")))

# 5. Older live problems.
st, b = run_plan("economics-ba", math="basic", entry_year=2025, next_year=2, next_term="Fall", completed="ECO 113, ZZZ 999")
check("ZZZ 999 is refused with the reason", st == 400 and b["error"] == "ZZZ 999 is not a Hanover course in the 2026-27 catalogue. Check the code. If it's credit from another school with no Hanover number, enter it as other credit, in units.", b)
st, b = run_plan("economics-ba", math="basic", entry_year=2025, next_year=2, next_term="Fall", completed="ECO 113, ECO 215")
check("an older-catalogue course of a real department still counts", st == 200, b.get("error"))
# Dec 22 2026 (DET round): INS 161 now fills the HS and CP places ANTH 162 used to fill in this plan (a tie broken the same way
# every time), so the swap replaces INS 161
st, b = run_plan("economics-ba", math="precalc", replace_course="INS 161", with_course="PSY 111")
check("swap confirmation is one clean sentence", st == 200 and re.fullmatch(r"PSY 111 replaces INS 161 in Year \d \w+\.( To fit it, [^.]+\.)?", b["change_text"]), b.get("change_text"))
st, b = run_plan("economics-ba", math="precalc", replace_course="ENG 178", with_course="ECO 213")
term = next(c.split("@")[1] for c in b0["current_schedule"] if c.startswith("ECO 213@"))
check("swapping in a course already in the plan is refused", st == 422 and b["error"] == f"ECO 213 is already in your plan, in Year {term[0]} {term[2:]}. Choose a different course.", b)

# 6. Small engine items.
args = dict(math="precalc", entry_year=2025, next_year=2, next_term="Fall")
_, once = run_plan("economics-ba", **args, completed="BUSN 211, BUSN 305")
_, twice = run_plan("economics-ba", **args, completed="BUSN 211, BUSN 305, BUSN 305")
check("BUSN 305 twice counts twice (0.5 unit more)", twice.get("checked_by_oracle") and once["free_courses"] - twice["free_courses"] == 0.5 and "BUSN 305 (2 times)" in twice["plan_text"], (once.get("free_courses"), twice.get("free_courses")))
check("term rows say units and the normal load, never '5 of 4'", not re.search(r"= [\d.]+ of [\d.]+", once["plan_text"] + twice["plan_text"]) and re.search(r"free = [\d.]+ units", once["plan_text"]))
st, b = run_plan("history-ba", math="basic", entry_year=2025, transfer_units=10, hanover_start=2026, hanover_start_term="Winter", next_year=2, next_term="Winter")
check("mid-year transfer: a plan, with the language placed later and said so", st == 200 and b["checked_by_oracle"] and not b["no_schedule_fit"] and "no plan fits it there" in note(b, "Planned late: SPA 115"), (st, b.get("schedule_failure")))
st, b = run_plan("economics-ba", math="basic", entry_year=2024, hanover_start=2026, transfer_units=18, next_year=3, next_term="Fall")
check("18 units from other schools: the limit note", "You're at the limit: 18 of your 35 units come from other schools, the most that can count, because at least 17 must be earned at Hanover (catalogue p.7)." in b.get("plan_text", ""))
st, b = run_plan("economics-ba", math="basic", entry_year=2024, hanover_start=2026, transfer_units=17, next_year=3, next_term="Fall")
check("17 units: no limit note", st == 200 and "You're at the limit" not in b["plan_text"])
import datetime
sys.path.insert(0, os.path.join(REPO, "engine"))
from plan_text import next_registration
CAL = json.load(open("data/2026-27/calendar.json"))
rows = [("Fall", 2026, ["HIS 215"]), ("Winter", 2027, ["HIS 216"]), ("Spring/May", 2027, ["HIS 217"]), ("Fall", 2027, ["HIS 231"])]  # a first-year Fall 2026 starter
for day, term, window, over in ((datetime.date(2026, 12, 18), ["Winter", 2027], "Winter and Spring 2027", True), (datetime.date(2027, 2, 1), ["Spring/May", 2027], "Winter and Spring 2027", True),
                                 (datetime.date(2026, 8, 1), ["Fall", 2026], "Winter and Spring 2027", False)):
    f, w, late = next_registration(rows, day, CAL)
    check(f"next registration on {day}: first term not begun {term}, window {window}", f == term and w["for"] == window and late == over, (f, w and w["for"], late))
st, b = run_plan("history-ba", math="basic", hanover_start_term="Winter", next_year=1, next_term="Winter")
check("Next registration names the plan's first term (Winter)", "register for Winter and Spring 2027" in note(b, "Next registration"), note(b, "Next registration"))
st, b = run_plan("economics-ba", entry_year=2025, completed="FY 101, ENG 176, PSY 111, SPA 115, SPA 116, HIS 215, THS 172, MAT 101, BIO 161, SOC 164, PHI 165, ARTD 171, AST 166, CS 220, PSY 162", next_year=2, next_term="Spring")
n = note(b, "Extra tuition")
check("extra-tuition note: terms, amounts and dollars", re.search(r"This plan goes over in .*by [\d.]+ unit", n) and "$5,137 per extra unit (catalogue p.208), that is about $" in n, n)
st, b = run_plan("economics-ba", math="basic", entry_year=2025, next_year=2, next_term="Fall", completed="ECO 113")
check("catalogue-year note says you", "you first enrolled at Hanover in Fall 2025" in b.get("plan_text", "") and "the student first enrolled" not in b["plan_text"])
for b_ in (b, once, twice):
    check("no '(owner rule)' in a student's plan", "(owner rule)" not in b_.get("plan_text", ""))
check("no 'Declare minors' note without a minor", "Declare each minor" not in b0["plan_text"])
st, b = run_plan("economics-ba", math="precalc", minors=["art-minor"])
check("'Declare minors' note with a minor", st == 200 and "Declare each minor" in b["plan_text"])

# final round (Dec 18, 2026): a May-only course is not left to the final May (no second chance if it does not run) when an earlier May fits
for m, math in (("sustainability-studies-ba", "basic"), ("economics-ba", "precalc")):
    st, b = run_plan(m, math=math)
    check(f"{m} ({math}): ECO 224 (runs in May only) in an earlier May, not Year 4 May", st == 200 and b["checked_by_oracle"] and len(where(b, "ECO 224")) == 1 and where(b, "ECO 224")[0] in ("1:Spring/May", "2:Spring/May", "3:Spring/May"), where(b, "ECO 224"))
st, b = run_plan("sustainability-studies-ba", math="basic", strategy="early", transfer_units=4)
check("One Year Early Sustainability Studies: ECO 224 in May of Year 1 or 2, not the final May", st == 200 and where(b, "ECO 224") and where(b, "ECO 224")[0] in ("1:Spring/May", "2:Spring/May"), (st, where(b, "ECO 224"), b.get("error")))

# final round: the heavier-load retry gets only what is left of the 45 seconds, so one request never passes Vercel's 60; when that
# is too little (the retry is skipped or times out), the first run's own answer stands, never a time-out (reviewer, final round)
import _common, types, subprocess
real_run, real_time, clock, calls = _common.subprocess.run, _common.time.time, [0.0], []
FIRST = "first run: no term plan fits (its own reason)"
def fake_run(cmd, **k):  # the first engine run is real, "takes" `jump` seconds and finds no term plan; its retry times out
    if "--no-major-knowledge-overlap" in cmd: return real_run(cmd, **k)  # the cautious-reading note's own run
    calls.append((k.get("timeout"), float(next(x for x in cmd if x.startswith("--budget="))[9:])))
    if len(calls) > 1: raise subprocess.TimeoutExpired(cmd, k.get("timeout"))
    r = real_run(cmd, **k); clock[0] += jump
    pj = next(x for x in cmd if x.startswith("--plan-json="))[12:]
    json.dump({**json.load(open(pj)), "no_schedule_fit": True, "schedule_failure": FIRST}, open(pj, "w"))
    return types.SimpleNamespace(returncode=r.returncode, stderr=r.stderr + "\nOVERLOAD-ROOM-RETRY", stdout=r.stdout)
try:
    _common.subprocess.run, _common.time.time = fake_run, lambda: clock[0]
    jump = 40; st1, b1 = run_plan("economics-ba", math="precalc"); retry1 = list(calls)
    calls.clear(); jump = 46; st2, b2 = run_plan("economics-ba", math="precalc"); retry2 = list(calls)
finally: _common.subprocess.run, _common.time.time = real_run, real_time
check("the retry after 40 seconds gets at most the 5 seconds left", len(retry1) == 2 and retry1[1][0] <= 5 and retry1[1][1] <= 4.5, retry1)
check("the retry times out: the first run's own answer, not a time-out", st1 == 200 and b1.get("schedule_failure") == FIRST, (st1, b1.get("error"), b1.get("schedule_failure")))
check("no retry once the 45 seconds are used: the first run's own answer, not a time-out", len(retry2) == 1 and st2 == 200 and b2.get("schedule_failure") == FIRST, (retry2, st2, b2.get("error")))

print(f"\n{'PASS' if not bad else 'FAIL'}: engine round, {bad} failure(s)")
sys.exit(1 if bad else 0)
