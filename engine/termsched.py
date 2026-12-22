"""HCplanner term scheduler: put the courses the optimizer chose into Fall / Winter / Spring-May terms.

Rules (each with its source):
  load       Fall 4 units, Winter 4 units, Spring-May 1 unit (normal load, no overload approval). The catalogue states the load
             in course units ("Normal load during the Fall and Winter Terms is four course units"), so half-unit courses use half a
             unit of room, not a whole course slot. (EconPlanner's rule also caps the term at 4 courses; that cap is kept for
             full-unit courses only.)
             Source: econplanner/policy/rules/terms-load-graduation.json CAPACITY-FALL, -WINTER, -MAY (Hanover course-load policy).
             Health and Fitness activity courses (HFA) and part-unit music courses (MUS under 1 unit) are EXTRA: they do not count
             against the 4-course or 4-unit limit. Source: 2026-27 catalogue, Course Load, "Health and Fitness activity courses and
             music courses may be taken in addition to the standard course load in any term."
             Totals including extras stay under the extra-tuition lines: 4.50 units in Fall, 5.50 in Winter plus Spring.
             "Music courses" means part-unit music (ensembles, lessons), not full-unit MUS classes (confirmed by the faculty advisor, Nov 2026).
  May term       every Spring/May term gets one unit (a required course or a free choice). Source: catalogue full-time status needs at
                 least one course unit in Spring Term; the faculty advisor confirmed every May term should be planned (Nov 2026).
  prerequisites  a prerequisite must be completed in an EARLIER term (no same-term). Same prerequisite data as the optimizer.
  term limits    from the catalogue's own offering sentence (data/2026-27/offerings.json); a course with no
                 stated term is assumed to run in Fall or Winter, NOT in the one-course Spring/May term (my assumption, flagged).
  alternate years  the catalogue never says which years -> placed, then flagged "confirm year".
  standing       "Sophomore/Junior/Senior standing" (when it is the whole prerequisite) -> year 2 / 3 / 4 or later; "Open to junior
                 and senior ..." in a course description -> Year 3 or later (offering-overrides.json, PHY 301 and MAT 461).
  repeated course  a named course a program requires more than once (THR 051 four times) -> one piece per time, each in its
                 own term, each with the course's units, term limits, standing and prerequisites.
  First-Year Seminar  first Fall term (catalogue: "must be taken in the first semester").
  World Language     a 100-level sequence (e.g. SPA 115, 116) is placed in Years 1-2 (hard), preferably Year 1 Fall then Winter (owner rule, Nov 29, 2026).
  HFA                a Health and Fitness activity course chosen for the Core goes in Year 3 (owner rule, Nov 29, 2026).
  W1                 a W1 course in the first Fall where possible (catalogue: "should be taken in a student's first semester ... if at all possible").
  first-year only    courses the catalogue opens "only to first-year students" go in Year 1 (data/2026-27/exclusions.json)
  order              "may not be taken after X": planned before X when both are in the plan
  100-level Core     Core courses at the 100 level preferably in Years 1-2 (light weight, so the major's first courses come first) (catalogue: 100/200-level courses are "intended primarily for first-year students and sophomores").
  ordering heuristic (MY OWN, not a Hanover rule): prefer 100-level courses in year 1, 200 in year 2, 300 in year 3, 400 in year 4; spread the load evenly.
"""
import json, re, pulp
from canon_solver import CanonicalHiGHS  # the same plan whatever order the model was built in (DET)
_vid = lambda c: re.sub(r"\W", "_", c)  # variables named by course code, not list position (DET)
from graphlib import TopologicalSorter, CycleError

OFFER = json.load(open("data/2026-27/offerings.json"))
OFFER.update({k: v for k, v in json.load(open("data/2026-27/offering-overrides.json")).items() if not k.startswith("_")})
NAMES = {"FALL": "Fall", "WINTER": "Winter", "MAY": "Spring/May"}
# The Registrar's course schedules (data/2026-27/schedule.json, built by scripts/build-schedule.py). Owner rule (Dec 1 2026): any
# known terms, dates and class times MUST be taken into account. The 2026-27 schedule is final (advisor), so in 2026-27:
#   - a course is planned only in a term the schedule lists it in; a course not on the schedule is not planned in 2026-27;
#   - each planned course gets one section (and one lab that goes with it) so that no two classes meet at the same time.
# Later years have no published schedule: the terms a course ran in 2025-26 and 2026-27 are a preference (an estimate), and an
# "alternate years" course that ran in only one of those years is expected two years later (estimate). Times are not guessed.
SCHED = json.load(open("data/2026-27/schedule.json"))
TWINS = {}  # one course, two codes (cross-listed.json): the schedule may list it under only one of them
for _a, _b in (p["courses"] for p in json.load(open("data/2026-27/cross-listed.json"))):
    TWINS.setdefault(_a, set()).add(_b); TWINS.setdefault(_b, set()).add(_a)
S25, S26 = SCHED["terms"]["2025-26"], SCHED["terms"]["2026-27"]
SECTIONS, LABS, HAS_LAB = SCHED["sections"], SCHED["labs"], set(SCHED["has_lab"])
KNOWN_AY = 2026
def _fw(s): return sorted({x for x in (s or []) if x in ("FALL", "WINTER")})
# Offering pattern (owner rule from EconPlanner, Dec 4 2026: "ECO 213 and ECO 214 must be in different terms"): two courses of
# one department that each ran in one Fall or Winter term in both schedule years, in opposite terms both times, and swapped
# terms between the years. They were never offered together, so a later year never gets both in one term.
_SW = [c for c in S25 if c in S26 and len(_fw(S25[c])) == 1 and len(_fw(S26[c])) == 1 and _fw(S25[c]) != _fw(S26[c])]
SWAP_PAIRS = [(a, b) for a in _SW for b in _SW if a < b and a.split()[0] == b.split()[0] and _fw(S25[a]) != _fw(S25[b]) and _fw(S26[a]) != _fw(S26[b])]
# courses the catalogue titles "Senior ..." (Senior Thesis, Senior Seminar, Senior Recital ...): senior year only (found Dec 2 2026:
# ENGR 408-409 Senior Thesis was planned in Year 2, DSCI 471 Senior Thesis in Year 3)
SENIOR_TITLED = {c for c, v in json.load(open("data/2026-27/catalogue-courses.json")).items() if re.match(r"Senior ", v.get("title", ""))}
# catalogue p.15: two Senior Thesis courses in the same term need the Student Academic Assistance Committee's permission
# (Dec 5 2026, ChatGPT review: English + History put ENG 471 and HIS 471 together in Fall 2029 with "Nothing blocks")
THESIS = {c for c, v in json.load(open("data/2026-27/catalogue-courses.json")).items() if "senior thesis" in v.get("title", "").lower()}  # the academic year (by its Fall) with a final schedule

LANG_LATE = "a beginning language sequence normally goes in Years 1-2. With the terms you have left, no plan fits it there, so it comes later."
def acad_year(term):  # (kind, year index, calendar year) -> the academic year by its Fall: Winter 2027 -> 2026
    return term[2] if term[0] == "Fall" else term[2] - 1

def scheduled(c):  # a real catalogue course (not an unnamed item numbered 900 or more) that the 2026-27 schedule must govern
    m = re.search(r"\d{3}", c)
    return bool(m) and int(m.group()) < 900

def clock(m, ampm=True): return f"{(m // 60 - 1) % 12 + 1}:{m % 60:02d}" + ((" am" if m < 720 else " pm") if ampm else "")
def days(d): return d.replace("R", "Th")  # the schedule's R is Thursday
def meet_text(meets):  # 12-hour times, e.g. "MWF 9:20-10:30 am", "TTh 11:00 am-12:45 pm" (Dec 5 2026: readers misread 14:15 and R)
    return "; ".join(f"{days(d)} {clock(a, (a < 720) != (b < 720))}-{clock(b)}" for d, a, b in meets) if meets else "time not listed"
def clash(m1, m2):  # two lists of meetings share a day and overlap in time
    return any(set(d1) & set(d2) and a1 < b2 and a2 < b1 for d1, a1, b1 in m1 for d2, a2, b2 in m2)

def alt_parity(c):  # a course seen in exactly one of the two schedules: the parity of the academic years it is expected in
    a, b = c in S25, c in S26
    return (2025 % 2) if a and not b else (2026 % 2) if b and not a else None
CAP = {"Fall": (4, 4.0), "Winter": (4, 4.0), "Spring/May": (1, 1.0)}   # (courses, units)

def extra_load(code, units):
    # Catalogue, Course Load: activity and music courses may be taken in addition to the standard load.
    return code.startswith("HFA ") or (code.startswith("MUS ") and units < 1)

def term_list(entry_year):
    out = []
    for y in range(4):
        out += [("Fall", y, entry_year + y), ("Winter", y, entry_year + y + 1), ("Spring/May", y, entry_year + y + 1)]
    return out  # (kind, year index 0-3, calendar year of the term)

# Courses that must be finished by the end of Year 1 (index 0). Source: the 2026-27 catalogue, Education Program: EDU 221 is the
# "Education Program gateway course" / "entry level course"; students "may apply as early as the winter of their first year with
# the deadline being October 1 of their sophomore year", and formal admission is required for 300- and 400-level EDU courses.
GATEWAY = {"EDU 221": 0}
# catalogue: ECO 113 and 114 are "highly recommended by the end of sophomore year" (year index 0 = Year 1, 1 = Year 2)
LATEST = {"ECO 113": 1, "ECO 114": 1, "PSY 220": 1}  # PSY 220 entry: "Should be completed before junior year."
_EX = json.load(open("data/2026-27/exclusions.json"))
FIRST_YEAR = {e["course"] for e in _EX["first_year"]}  # "This class is open only to first-year students"
BEFORE = [(e["first"], e["then"]) for e in _EX["before"]]  # "may not be taken after ..."
ORD = json.load(open("data/2026-27/order-rules.json"))
# senior comprehensive examinations: the 2026-27 calendar dates them Saturday, February 13 and Saturday, March 13, 2027 (catalogue
# lines 91 and 106), both in the Winter term -> every "Major Comprehensive Evaluation" goes in the final Winter term
EXAM_UNKNOWN = set(json.load(open("data/2026-27/unit-overrides.json"))["_assumed_one_unit"])
EXAMS = {c for c, v in json.load(open("data/2026-27/catalogue-courses.json")).items() if "Comprehensive Evaluation" in v.get("title", "")}
SAME_TERM = {e["course"]: e for e in ORD["same_term"]}  # catalogue: EDU 403 "is done in conjunction with student teaching"
PIECE = re.compile(r"^(.*) \((\d+)/(\d+)\)$")  # "MUS 902 (3/6)": one 0.25-unit term of a multi-term placeholder
MAJOR_SET = set()
WL100 = set()  # set per call: the plan's 100-level World Language courses

def concurrent(text):
    """Courses the catalogue lets a student take in the SAME term as this one ("or concurrent enrollment in Mat 122")."""
    return {f"{d.upper()} {n}" for d, n in re.findall(r"concurrent enrollment in ([A-Za-z]{2,5}) ?(\d{3})", text or "", re.I)}

def standing_year(text):
    t = text.strip().lower()
    if re.search(r"permission|\bor a\b|\bor above or\b|major", t) and not re.match(r"^senior major (status|standing)$", t): return None
    for word, yr in (("senior", 3), ("junior", 2), ("sophomore", 1)):
        if t.startswith(word): return yr
    return None

def standing_floor(text):
    """(first year index the course may be taken in, True when the catalogue also allows permission instead): 'Sophomore
    standing or above' -> (1, False); 'Sophomore standing or above or instructor permission' -> (1, True); else (None, False)."""
    y = standing_year(text)
    if y is not None: return y, False
    m = re.match(r"^(sophomore|junior|senior)\b.*\bor (?:instructor )?permission", text.strip().lower())
    return ({"sophomore": 1, "junior": 2, "senior": 3}[m.group(1)], True) if m else (None, False)

def evidence_notes(c, kind, cal, ay):
    """What the two schedule years say about a course placed in a later year: a term it never ran in, a year it may not run
    (it ran in only one of the two years), or no schedule at all. Used by the term placer and by the Nursing pathway rows."""
    notes, lab = [], f"{kind} {cal}"
    seen = sorted({NAMES[x] for x in set(S25.get(c, [])) | set(S26.get(c, []))})
    o = OFFER.get(c)
    if ay > KNOWN_AY and scheduled(c) and seen and not (o and o.get("terms")) and kind not in seen:
        notes.append(f"TERM ESTIMATE: {c} ran only in {' and '.join(seen)} on the 2025-26 and 2026-27 schedules; this plan places it in {lab}. Check the {ay}-{str(ay + 1)[2:]} schedule when it is published.")
    if ay > KNOWN_AY and scheduled(c) and alt_parity(c) is not None and not (o and o.get("pattern") in ("alternate_years", "rare")):
        ran = "2025-26" if alt_parity(c) == 2025 % 2 else "2026-27"
        other = "2026-27" if ran == "2025-26" else "2025-26"
        notes.append(f"YEAR ESTIMATE: {c} is on the {ran} schedule but not the {other} one, so it may run every other year; this plan places it in {lab}"
                     + (", the expected year." if ay % 2 == alt_parity(c) else ", which is not the expected year.") + " Confirm when that year's schedule is published.")  # printed for the expected year too (Dec 3 2026 review: PHI 222 rested on this guess with no note)
    if ay > KNOWN_AY and scheduled(c) and c not in S25 and c not in S26 and not (o and o.get("pattern") == "alternate_years"):
        notes.append(f"NOT ON RECENT SCHEDULES: {c} is on neither the 2025-26 nor the 2026-27 Registrar schedule; this plan places it in {lab}. Confirm with the department that it will run.")
    return notes

def schedule(taken, units, prereq, placement_ok, entry_year=2026, total_units=35, major=(), recommended=(), wl=(), w1=(), overload=False, spread=None, major_lessons=(), repeat=None, major_id=None, programs=(), done=(), start=0, done_units=0.0, late_out=None, done_times=None, sections_out=None, relax_standing=False, load_out=None, language_year=1, moves=(), dual_core=(), core=(), major_ids=(), avoid_schedules=(), current_schedule=None, program_spread=None, pace_work=None, normal_first_year=True, abroad=(), early_graduation=False, capstones=(), relax_language=False, explore_cap=None, few_courses_entered=False):
    """taken: list of course codes; returns (rows, notes) or (None, notes) when no schedule exists.
    spread: {placeholder code: n} for unnamed items that are n terms of 0.25 unit (applied lessons, ensembles; catalogue p.142);
    each is split into n pieces "CODE (k/n)" placed in n different Fall/Winter terms, in order, from Year 1.
    repeat: {course: n} for a named course the program requires n times (THR 051 four times, catalogue "May be repeated for
    up to 1 unit"); each time is a piece "CODE (k/n)" with the course's own units, in n different terms, and each piece keeps
    the course's own term limits, standing and prerequisites."""
    _args = dict(locals())  # the call's own arguments, for the last-resort second try below
    baseline = {c: (int(t[0])-1)*3 + ["Fall", "Winter", "Spring"].index(t[2:]) for c, t in (current_schedule or {}).items()}
    years = 3 if early_graduation else 4
    terms = term_list(entry_year)[:years * 3]
    T = range(len(terms))
    # a student who has already started (Dec 1 2026): courses in `done` are completed or in progress before term `start`;
    # nothing is planned before `start`; a completed course satisfies prerequisites and order rules as an earlier course
    done = set(done)
    early = {}  # (course, term) -> (catalogue text, permission allowed): placements before the class standing, last resort only
    sy = start // 3 + 1  # the Year (1-4) of the first term to plan
    def passed(D): return sy > D  # a "by Year D" window that closed before planning starts
    late = late_out if late_out is not None else {}
    dt = {c: min((done_times or {}).get(c, 1), n) for c, n in (repeat or {}).items() if c in done}  # times already done
    taken = [c for c in taken if c not in done or (repeat or {}).get(c, 1) - dt.get(c, 1) > 0]
    repeat = {c: n - dt.get(c, 0) for c, n in (repeat or {}).items()}
    sdone = {c: min((done_times or {}).get(c, 1), n) for c, n in (spread or {}).items() if c in done}  # lesson terms already done
    taken = [c for c in taken if not (c in sdone and sdone[c] >= spread[c])] + [c for c in sdone if 0 < spread[c] - sdone[c] and c not in taken]
    spread = {c: n for c, n in (spread or {}).items() if c in taken}
    pieces = {c: [f"{c} ({k}/{n})" for k in range(sdone.get(c, 0) + 1, n + 1)] for c, n in spread.items()}  # numbering continues
    repeat = {c: n for c, n in (repeat or {}).items() if c in taken and n > 1}
    rpieces = {c: [f"{c} ({k}/{n})" for k in range(1, n + 1)] for c, n in repeat.items()}
    base_of = {q: c for c, ps in list(pieces.items()) + list(rpieces.items()) for q in ps}
    def lesson(c): return c in base_of and base_of[c] in pieces  # one quarter-unit term of an unnamed lesson/ensemble item
    def firstp(c): return rpieces[c][0] if c in rpieces else c   # a course needing a repeated course follows its first time
    def lastp(c): return rpieces[c][-1] if c in rpieces else c
    taken = [p for c in taken for p in (pieces.get(c) or rpieces.get(c) or [c])]
    courses = list(taken) + (["FY 101"] if start == 0 else [])
    uni = {c: (0.5 if c == "FY 101" else 0.25 if lesson(c) else units(base_of.get(c, c))) for c in courses}
    # EDU 403 placed with student teaching sits on top of that term's 4 units (catalogue; flagged for the Education Department)
    with_st = {c for c in courses if c in SAME_TERM and any(o in courses for o in SAME_TERM[c]["with_any"])}
    def xload(c): return extra_load(c, uni[c]) or c in with_st
    early_max = 5 if early_graduation and all((2 * uni[c]).is_integer() for c in courses if not xload(c)) else 5.25  # half-unit loads cannot fill a 5.25-unit ceiling
    capacity = sum((1 if terms[t][0] == "Spring/May" else early_max if overload else 4) for t in T if t >= start and t not in abroad) + sum(uni[c] for c in courses if xload(c))
    abroad_units = sum(CAP[terms[t][0]][1] for t in abroad)
    if start > 0 and not early_graduation and overload == "tuition":
        needed = sum(uni.values()) if few_courses_entered else max(sum(uni.values()), total_units - done_units - (0.5 if start > 0 else 0) - abroad_units)
        approved_room = sum(1.25 if terms[t][0] == "Spring/May" else 5.25 for t in T if t >= start and t not in abroad) + sum(uni[c] for c in courses if xload(c))
        if needed > approved_room + 1e-6:
            return None, [f"SCHEDULE: These courses cannot be finished by the end of Year 4: {needed:g} units remain, but at most {approved_room:g} fit in the terms left even with approved overloads. Add any completed electives or other credit not listed, or ask your advisor about summer courses or a later graduation term."]
    if early_graduation and overload == "tuition" and max(sum(uni.values()), total_units - done_units - (0.5 if start > 0 else 0) - abroad_units) > capacity + 1e-6:
        return None, [f"SCHEDULE: These courses need {max(35, total_units, sum(uni.values()) + done_units + (0.5 if start > 0 else 0) + abroad_units):g} units, but at most {capacity + done_units + (0.5 if start > 0 else 0) + abroad_units:g} fit by May {entry_year + 3}, even with approved overloads. AP, transfer or summer credit could close the gap; otherwise graduate in May {entry_year + 4}."]
    if sum(uni.values()) > capacity + 1e-6:
        return None, [f"SCHEDULE: no four-year placement satisfies the load limits: these courses need {sum(uni.values()):g} units in the {len(terms)-start} terms left, but at most {capacity:g} units fit " + ("even with approved overloads" if overload else "at normal loads") + ", including permitted additional courses. Choose one major or fewer minors, or ask your advisor about summer courses or a later graduation term."]
    P = pulp.LpProblem("terms", pulp.LpMinimize)
    z = {(c, t): pulp.LpVariable(f"z_{_vid(c)}_{t}", cat="Binary") for c in courses for t in T if True}
    notes, flags = [], {}
    if abroad: notes.append("STUDY ABROAD: Credit earned abroad counts only after the Registrar approves it (Transfer Credit Approval); courses abroad count toward the major only if the department agrees.")
    if early_graduation: notes.append("SENIOR STANDING: Year 3 is the final year in this early plan. The Registrar must confirm senior standing for courses that require it.")
    global WL100, MAJOR_SET
    MAJOR_SET = set(major)
    WL100 = {c for c in wl if c in courses and int(re.search(r"\d{3}", c).group()[0]) == 1}

    def closed(c, D=1):  # every term left in Years 1..D is one the course does not run in (2026-27 schedule, or its stated terms)
        for t in T:
            if t < start or terms[t][1] >= D: continue
            kind = terms[t][0]
            if acad_year(terms[t]) == KNOWN_AY and scheduled(c): ok = kind in {NAMES[x] for x in S26.get(c, [])}
            else:
                o = OFFER.get(c); lim = o and o.get("terms")
                ok = kind in {NAMES[x] for x in lim} if lim else kind != "Spring/May"
            if ok: return False
        return True

    def allowed(c, t):
        kind, yr, cal = terms[t]
        if t < start or t in abroad: return False  # past or reserved abroad
        c0 = c
        c = base_of.get(c, c)  # each time of a repeated course keeps that course's own term rules
        if c == "FY 101": return t == 0
        o = OFFER.get(c)
        if acad_year(terms[t]) == KNOWN_AY and scheduled(c) and not (c in EXAMS and c not in S26):  # the final 2026-27 schedule decides the term (owner rule: MUST); a comprehensive exam the schedule omits still happens (catalogue calendar dates it)
            if kind not in {NAMES[x] for x in S26.get(c, [])}: return False
        else:
            lim = set(o["terms"]) if o and o.get("terms") else None
            if lim is not None:
                if kind not in {NAMES[x] for x in lim}: return False
            elif kind == "Spring/May" and "MAY" not in set(S25.get(c, [])) | set(S26.get(c, [])):
                return False  # no stated term and never seen in a May term on the schedules: assumed Fall or Winter
        if o and o.get("parity") and kind == "Spring/May" and (cal % 2 == 0) != (o["parity"] == "even"): return False
        if (o and o.get("standing") == "senior" or c in SENIOR_TITLED or c in capstones) and yr < years - 1: return False  # a "Senior ..." course or a major's culminating experience (catalogue: "during their senior year") is senior year
        if o and o.get("standing") == "junior" and yr < 2: return False  # "Open to junior and senior ..." (offering-overrides.json)
        # deadline rules ("by Year D"): when the window closed before the start term, the course is planned anyway, flagged LATE
        def dl(D, why):
            if passed(D) or closed(c, D): late[c] = why + (". That window closed before your first planned term." if passed(D) else f". No term left by the end of Year {D} offers it."); return True
            return yr + 1 <= D
        if o and o.get("by_year") and not dl(o["by_year"], f"the catalogue wants it by Year {o['by_year']} ('{o.get('text', '').strip()}')"): return False
        if c in GATEWAY and not dl(GATEWAY[c] + 1, "the Education gateway course belongs in Year 1 (application deadline October 1 of sophomore year)"): return False
        if c.startswith("HFA ") and c not in MAJOR_SET and not (passed(3) and dl(3, "the Core Health and Fitness course is planned in Year 3")) and yr != 2: return False  # owner rule (Nov 29, 2026): the Core's Health and Fitness activity course goes in Year 3
        if c in WL100 and not relax_language and not dl(2, "a 100-level language sequence belongs in Years 1-2"): return False
        if c in LATEST and not dl(LATEST[c] + 1, "the catalogue recommends it by the end of Year 2"): return False
        for r in ORD.get("major_deadlines", []):
            if c in r["courses"] and (set(major_ids or [major_id]) | set(programs)) & set(r["majors"]) and not dl(r["by_year"], r["catalogue"] if set(programs) & set(r["majors"]) else f"for this major it is due by the end of Year {r['by_year']} ({r['catalogue'][:70]})"): return False  # a program's stated deadline (majors and minors, order-rules.json)
        if c in FIRST_YEAR:
            if not passed(1) and closed(c):  # Year 1 not over, but no Year 1 term left offers it (e.g. BIO 161 runs only in Fall and the student starts planning in Winter)
                late[c] = "the catalogue opens it only to first-year students, and no Year 1 term left offers it. Ask the department whether it may be taken in Year 2."
                if yr + 1 > 2: return False
            elif not dl(1, "the catalogue opens it only to first-year students; ask the department"): return False
        for piece in (prereq.get(c) or {}).get("unparsed", []):
            fy_, perm_ = standing_floor(piece)
            if fy_ is not None and yr < (years - 1 if fy_ == 3 else fy_):  # class standing: a hard rule, dropped only when no plan fits any other way
                if not relax_standing: return False
                early[c0, t] = (piece, perm_)
        return True

    if early_graduation or abroad:
        for c, ps in list(pieces.items()) + list(rpieces.items()):
            available = {t for q in ps for t in T if allowed(q, t)}
            if len(ps) > len(available):
                return None, [f"SCHEDULE: This plan's {c} course sequence needs {len(ps)} separate terms, but only {len(available)} eligible Hanover terms remain by May {entry_year + years}. Choose a later graduation term or ask the department about a shorter approved sequence."]
    for c in courses:
        P += pulp.lpSum(z[c, t] for t in T) == 1
        for t in T:
            if not allowed(c, t): P += z[c, t] == 0
    def pre_of(c):  # prerequisite groups of a plan item: a repeated course's first time carries them, its later times follow it
        b = base_of.get(c, c)
        if lesson(c) or (b in rpieces and c != rpieces[b][0]): return []
        return prereq.get(b, {}).get("all_of", [])
    last_winter = max(t for t in T if terms[t][0] == "Winter")
    bst = ORD["before_student_teaching"]
    methods = [(c, st) for st in bst["student_teaching"] if st in courses for c in courses if c.split()[0] == bst["department"] and not PIECE.match(c) and int(re.search(r"\d{3}", c).group()[0]) == bst["level"]]
    move_targets = {c: (int(term.split(":")[0]) - 1) * 3 + {"Fall": 0, "Winter": 1, "Spring": 2}[term.split(":")[1]] for c, term in (m.split("@", 1) for m in moves)}
    ordered = [(lastp(r["first"]), firstp(b)) for r in ORD.get("program_before", []) if set(r["programs"]) & ({major_id} | set(programs)) and r["first"] not in done for b in r["then"]] + [(lastp(a), firstp(b)) for a, b in BEFORE] + methods
    def groups(c):
        for group in pre_of(c):
            if any(placement_ok.get(o) or o in done for o in group): continue
            opts = [firstp(o) for o in group if firstp(o) in courses]
            if opts: yield opts, concurrent(prereq.get(base_of.get(c, c), {}).get("text", ""))
        for a, b in ordered:
            if b == c and a in courses: yield [a], set()
    def label(t): return f"Year {t // 3 + 1} {terms[t][0].replace('/May', '')}"
    def move_slots(c, fixed):
        return [q for q in ([fixed[c]] if c in fixed else range(start, len(terms))) if allowed(c, q) and (c not in EXAMS or q == last_winter) and not (c in WL100 and language_year == 2 and start < 3 and terms[q][1] != 1)]
    def move_problem(moved, t):
        if moved in WL100 and language_year == 2 and start < 3 and terms[t][1] != 1:
            return "It belongs in Year 2, because you chose Year 2 to start your language."
        if not allowed(moved, t):
            offered = acad_year(terms[t]) == KNOWN_AY and scheduled(moved) and terms[t][0] not in {NAMES[x] for x in S26.get(moved, [])}
            deadline = next((r["by_year"] for r in ORD.get("major_deadlines", []) if moved in r["courses"] and set(major_ids or [major_id]) & set(r["majors"])), None)
            c = base_of.get(moved, moved); o = OFFER.get(c) or {}; kind, yr, cal = terms[t]
            floor = next((f for piece in (prereq.get(c) or {}).get("unparsed", []) for f, _ in [standing_floor(piece)] if f is not None and yr < f), None)
            springs = [str(terms[q][2]) for q in range(start, len(terms)) if terms[q][0] == "Spring/May" and (terms[q][2] % 2 == 0) == (o.get("parity") == "even")]
            rule = ("It's open only to seniors" if (o.get("standing") == "senior" or c in SENIOR_TITLED) and yr < years - 1 else
                    f"It's your major's senior culminating experience, which the catalogue puts in senior year. Move it to Year {years}" if c in capstones and yr < years - 1 else
                    "It's open only to juniors and seniors" if o.get("standing") == "junior" and yr < 2 else
                    f"It's open only to students in Year {floor + 1} or later" if floor is not None and not relax_standing else
                    f"It must be taken by the end of Year {o['by_year']}" if o.get("by_year") and not passed(o["by_year"]) and yr + 1 > o["by_year"] else
                    "It's planned in Year 1 for the Education program" if c in GATEWAY and not passed(GATEWAY[c]+1) and yr > GATEWAY[c] else
                    "It stays in Year 3, where the planner uses it for Core Health and Wellness" if c.startswith("HFA ") and c not in MAJOR_SET and yr != 2 else
                    "It's a beginning language course, which must be done by the end of Year 2" if c in WL100 and not passed(2) and yr > 1 else
                    f"It must be taken by the end of Year {LATEST[c]+1}" if c in LATEST and not passed(LATEST[c]+1) and yr > LATEST[c] else
                    "It's open only to first-year students" if c in FIRST_YEAR else
                    (f"It runs only in Spring {' and '.join(springs)}" if springs else f"It runs only in Spring of {o.get('parity')}-numbered years, and none is left in this plan") if o.get("parity") and kind == "Spring/May" and (cal % 2 == 0) != (o["parity"] == "even") else
                    "It's the First-Year Seminar, taken in your first term" if c == "FY 101" else
                    "It's offered only in " + " or ".join(NAMES[x] for x in o["terms"]) if o.get("terms") else
                    "It's kept in Fall or Winter because the last two class schedules didn't offer it in Spring")
            twin = next((x for x in sorted(TWINS.get(moved, ())) if kind in {NAMES[y] for y in S26.get(x, [])}), None)
            why = ((f"It's on the 2026-27 class schedule for that term only as {twin}, the same course under another code. Ask your advisor which code to register under" if twin else
                    "It isn't on the 2026-27 class schedule for that term") if offered else
                   f"It must be taken by the end of Year {deadline} for your major" if deadline and t // 3 + 1 > deadline else
                   rule)
            return f"{why}."
        fixed = {**move_targets, moved: t}
        possible = {c: move_slots(c, fixed) for c in courses}
        if terms[t][0] == "Spring/May" and uni[moved] == 0.5 and not xload(moved) and not any(c != moved and uni[c] == 0.5 and not xload(c) and t in possible[c] for c in courses):
            return f"Spring term holds exactly one full course. {moved} is half a unit, and no other half-unit course in your plan can fill the rest of that term."
        changed = True  # propagate term exclusions along prerequisite chains (Mackworth, 1977)
        while changed:
            changed = False
            for c in [moved] + [c for c in courses if c != moved]:
                for opts, conc in groups(c):
                    remaining = [later for later in possible[c] if any(q < later or (q == later and base_of.get(p, p) in conc) for p in opts for q in possible[p])]
                    if not remaining:
                        if any((p, c) in methods for p in opts): return f"Methods courses such as {opts[0]} must come before student teaching ({c}), and no later term is left for it."
                        need = opts[0] if len(opts) == 1 else "one of " + ", ".join(opts)
                        other = ", and ".join(f"you kept {p} in {label(fixed[p])}" if baseline.get(p) == fixed[p] else f"you moved {p} to {label(fixed[p])}" for p in opts if p in fixed)
                        return (f"{c} needs {need} in an earlier term. {(other[0].upper() + other[1:]) if other else label(t) + ' is the first term in your plan' if t == start else 'None can be taken before ' + label(t)}." if c == moved else
                                f"{c} needs {need} earlier. No later term offers {c}.")
                    if remaining != possible[c]: possible[c] = remaining; changed = True
            for c in with_st:
                part = [o for o in SAME_TERM[c]["with_any"] if o in courses]
                shared = [q for q in possible[c] if any(q in possible[o] for o in part)]
                if not shared: return f"{c} must be taken in the same term as student teaching ({' or '.join(part)})."
                if shared != possible[c]: possible[c] = shared; changed = True
                if len(part) == 1 and possible[part[0]] != shared: possible[part[0]] = shared; changed = True
    for moved, t in sorted(reversed(list(move_targets.items())), key=lambda item: baseline.get(item[0]) == item[1]):
        if moved not in courses: return None, [f"MOVE: {moved} is not in the remaining plan."]
        if t < start: return None, [f"MOVE: {label(t)} is before the next term you are planning."]
        if moved in EXAMS and t != last_winter: return None, [f"MOVE: {moved} is the senior comprehensive exam, which is always in {terms[last_winter][0]} of Year {terms[last_winter][1] + 1}, so it can't be moved."]
        problem = move_problem(moved, t)
        if problem:
            earliest = next((q for q in range(start, len(terms)) if not move_problem(moved, q)), None)
            suggestion = f" The earliest term that works is {label(earliest)}." if earliest is not None else " No term in the four years works for it with your other changes. Undo another change or ask your advisor."
            return None, ["MOVE: " + problem + suggestion]
        P += z[moved, t] == 1
    for t in set(move_targets.values()):
        pinned = [c for c,q in move_targets.items() if q == t and not xload(c)]
        maxc, maxu = (5, 5.25) if overload and terms[t][0] != "Spring/May" else CAP[terms[t][0]]
        if sum(uni[c] for c in pinned) > maxu or sum(uni[c] >= 1 for c in pinned) > maxc:
            return None, [f"MOVE: {label(t)} is full: your pinned courses ({', '.join(pinned)}) need {sum(uni[c] for c in pinned):g} units. Its limit is {maxu:g} units and {maxc} full-unit courses. Move one of those courses to another term."]
    for row in avoid_schedules:
        old = {}
        for item in row:
            c, target = item.rsplit("@", 1)
            y, kind = target.split(":", 1)
            old[c] = (int(y) - 1) * 3 + {"Fall": 0, "Winter": 1, "Spring": 2}[kind]
        if len(row) == len(courses) and set(old) == set(courses):
            P += pulp.lpSum(z[c, old[c]] for c in courses) <= len(courses) - 1
    if WL100 and language_year == 2 and start < 3:
        for c in WL100:
            for t in T:
                if terms[t][1] != 1: P += z[c, t] == 0
    swapped = [(a_, b_) for a_, b_ in SWAP_PAIRS if a_ in courses and b_ in courses]
    for a_, b_ in swapped:
        for t in T:
            if acad_year(terms[t]) > KNOWN_AY: P += z[a_, t] + z[b_, t] <= 1
    # --- 2026-27 sections: each planned course gets one section, and one lab section that goes with it (the lab's letter names
    # its lecture section; a lab with no matching letter may go with any section); no two chosen classes meet at the same time.
    secv, items = {}, {}  # (c, t) -> [(var, section, [(lab var, lab)])];  t -> [(course, var, meetings)]
    for c in courses:
        b = base_of.get(c, c)
        if lesson(c) or not scheduled(b): continue
        for t in T:
            if t < start or acad_year(terms[t]) != KNOWN_AY or not allowed(c, t): continue
            kind = terms[t][0]
            secs = [s for s in SECTIONS.get(b, []) if NAMES[s["term"]] == kind]
            labs = [l for l in LABS.get(b, []) if NAMES[l["term"]] == kind]
            if not secs:
                if b not in EXAMS: P += z[c, t] == 0  # (allowed() already needs the course on the schedule in this term)
                continue
            lst = []
            for i, s in enumerate(secs):
                v = pulp.LpVariable(f"sec_{_vid(c)}_{t}_{i}", cat="Binary")
                compat = [l for l in labs if l["parent"] == s["sec"]] or [l for l in labs if l["parent"] is None]  # its own lab first; an unmatched lab only for a section with none
                lv = [(pulp.LpVariable(f"lab_{_vid(c)}_{t}_{i}_{j}", cat="Binary"), l) for j, l in enumerate(compat)]
                if lv: P += pulp.lpSum(w for w, _ in lv) == v
                lst.append((v, s, lv))
                items.setdefault(t, []).append((c, v, s["meet"]))
                items[t] += [(c, w, l["meet"]) for w, l in lv]
            P += pulp.lpSum(v for v, _, _ in lst) == z[c, t]
            secv[c, t] = lst
    for t, its in items.items():  # owner rule (Dec 1 2026): never two classes at the same time in a 2026-27 term
        for i in range(len(its)):
            for j in range(i + 1, len(its)):
                if its[i][0] != its[j][0] and its[i][2] and its[j][2] and clash(its[i][2], its[j][2]):
                    P += its[i][1] + its[j][1] <= 1
    # later years (no published schedule): prefer the terms a course ran in 2025-26 / 2026-27, and for an "alternate years"
    # course seen in only one of those years, the academic years two apart from it (both estimates, flagged in the notes)
    est = []
    thes = [c for c in courses if base_of.get(c, c) in THESIS]
    if len(thes) > 1:  # one Senior Thesis per term unless nothing else fits (then optimize.py's TWO THESES note names the committee)
        for t in T:
            two = pulp.LpVariable(f"thesis2_{t}", lowBound=0); P += two >= pulp.lpSum(z[c, t] for c in thes) - 1; est.append(200.0 * two)
    for c in courses:
        b = base_of.get(c, c)
        if lesson(c) or not scheduled(b): continue
        seen = {NAMES[x] for x in set(S25.get(b, [])) | set(S26.get(b, []))}
        par = alt_parity(b)
        stated = OFFER.get(b) and OFFER[b].get("terms")
        for t in T:
            if acad_year(terms[t]) <= KNOWN_AY: continue
            # Dec 3 2026: the schedule evidence outweighs every pacing preference (blind review: EDU 310, KIP 322, MAT 122 placed in
            # terms they never ran, MAT 221 and MAT 337 in off years, with room elsewhere). Broken only when nothing else fits, e.g.
            # MAT 327 -> MAT 337, which both ran only in Fall 2026, cannot both keep an every-other-year pattern.
            warns = lambda q: evidence_notes(b, *terms[q][::2], acad_year(terms[q])) or ((OFFER.get(b) or {}).get("pattern") in ("alternate_years", "rare") and acad_year(terms[q]) > KNOWN_AY)
            if explore_cap and baseline.get(c) != t and warns(t) and not (c in baseline and warns(baseline[c])):
                P += z[c, t] == 0  # Explore adds no new "may not run then" warning to Balanced's plan
            if par is not None and acad_year(terms[t]) % 2 != par: est.append((40.0 if (OFFER.get(b) or {}).get("pattern") == "alternate_years" else 30.0) * z[c, t])
            if seen and not stated and terms[t][0] not in seen: est.append(40.0 * z[c, t])
            if terms[t][1] == years - 1 and (b in MAJOR_SET and evidence_notes(b, *terms[t][::2], acad_year(terms[t]))  # a required course that may not run then, or
                    or terms[t][0] == "Spring/May" and {NAMES[x] for x in (stated or [])} | (set() if stated else seen) == {"Spring/May"}):  # a May-only course (ECO 224): its final May leaves no second chance
                est.append(5.0 * z[c, t])  # not in the last year when an earlier term fits
    # free courses: whatever is left of the 35 units after the required courses, spread over the terms
    free_total = total_units - sum(uni.values()) - done_units - (0.5 if start > 0 else 0)  # done courses and the First-Year Seminar already count
    # Ordinary elective courses occupy one full unit, including the last fractional gap to 35.
    f = {t: pulp.LpVariable(f"free_{t}", lowBound=0, cat="Integer") for t in T}
    # at least the units left to reach 35; more only if needed to give every Spring/May term its one unit (heavily penalised)
    P += pulp.lpSum(f.values()) >= free_total
    beyond = pulp.LpVariable("beyond_35", lowBound=0)
    P += beyond >= pulp.lpSum(f.values()) - free_total
    for t in T:
        if t < start: P += f[t] == 0; continue  # nothing is planned in a past term
        if t in abroad: P += f[t] == CAP[terms[t][0]][1]; continue
        kind = terms[t][0]; maxc, maxu = CAP[kind]
        if overload and kind != "Spring/May": maxc, maxu = 5, 5.25  # catalogue p.14: up to 5.25 units with the advisor's approval
        P += pulp.lpSum(z[c, t] for c in courses if uni[c] >= 1 and not xload(c)) <= maxc  # full-unit courses; half-unit courses use units only
        P += pulp.lpSum(uni[c] * z[c, t] for c in courses if not xload(c)) + f[t] <= maxu
        if kind == "Spring/May":  # every May term is planned with one unit (advisor decision; catalogue full-time minimum)
            P += pulp.lpSum(uni[c] * z[c, t] for c in courses if not xload(c)) + f[t] >= 1
        if kind == "Fall" and overload != "tuition":  # catalogue: more than 4.50 units in Fall brings extra tuition, extras included
            P += pulp.lpSum(uni[c] * z[c, t] for c in courses) + f[t] <= 4.5
        if kind != "Spring/May":  # catalogue: full-time status needs at least 3 units in Fall and in Winter
            P += pulp.lpSum(uni[c] * z[c, t] for c in courses) + f[t] >= 3
    for t in T:  # catalogue: more than 5.50 units across Winter and the following Spring brings extra tuition
        if terms[t][0] == "Winter" and t + 1 in T and terms[t + 1][0] == "Spring/May" and overload != "tuition":
            P += pulp.lpSum(uni[c] * (z[c, t] + z[c, t + 1]) for c in courses) + f[t] + f[t + 1] <= 5.5
    tt = {c: pulp.lpSum(t * z[c, t] for t in T) for c in courses}
    inplan = set(courses)
    for c, rule in json.load(open("data/2026-27/not-open.json"))["rules"].items():
        for later in rule["not_after"]:
            if firstp(c) in inplan and firstp(later) in inplan: P += tt[firstp(c)] <= tt[firstp(later)]
    for ci, c in enumerate(taken):  # prerequisites: some option completed in an earlier term
        for gi, group in enumerate(pre_of(c)):
            if any(placement_ok.get(o) for o in group) or any(o in done for o in group): continue
            opts = [firstp(o) for o in group if firstp(o) in inplan]
            if not opts: continue
            sel = {o: pulp.LpVariable(f"s_{ci}_{gi}_{j}", cat="Binary") for j, o in enumerate(opts)}
            P += pulp.lpSum(sel.values()) >= 1
            conc = concurrent(prereq.get(base_of.get(c, c), {}).get("text", ""))  # catalogue: "or concurrent enrollment in MAT 122" -> same term allowed
            for o in opts:
                P += tt[c] >= tt[o] + (0 if base_of.get(o, o) in conc else 1) - 20 * (1 - sel[o])
    for r_ in ORD.get("program_before", []):  # a program's own order ("ECO 114 followed by ...", International Studies p.133)
        if not (set(r_["programs"]) & ({major_id} | set(programs))) or firstp(r_["first"]) not in inplan or r_["first"] in done: continue
        for b_ in r_["then"]:
            if firstp(b_) in inplan: P += tt[firstp(b_)] >= tt[lastp(r_["first"])] + 1
    for r_ in ORD.get("count_before", []):  # "Four courses each in Chemistry and Biology" before BCH 412
        c = r_["course"]
        if firstp(c) not in inplan: continue
        for k_, nd in enumerate(r_["needs"]):
            cand = [o for o in inplan if o != firstp(c) and base_of.get(o, o).split()[0] in nd["departments"]]
            bv = {o: pulp.LpVariable(f"cb_{k_}_{j}", cat="Binary") for j, o in enumerate(cand)}
            for o, v in bv.items(): P += tt[firstp(c)] >= tt[o] + 1 - 20 * (1 - v)
            P += pulp.lpSum(bv.values()) >= nd["n"] - sum(1 for o in done if o.split()[0] in nd["departments"])
    for a_, b_ in BEFORE:  # catalogue: a_ "may not be taken after" b_
        if firstp(a_) in inplan and firstp(b_) in inplan: P += tt[lastp(a_)] + 1 <= tt[firstp(b_)]
    for c in with_st:  # catalogue: same term as one of the student-teaching courses in the plan
        part = [o for o in SAME_TERM[c]["with_any"] if o in courses]
        for t in T: P += z[c, t] <= pulp.lpSum(z[o, t] for o in part)
    for c in (c for c in courses if c in EXAMS): P += z[c, last_winter] == 1
    stpen = []
    for c, st in methods: P += tt[c] + 1 <= tt[st]
    for st in (o for o in bst["student_teaching"] if o in courses):
        last = max(t for t in T if terms[t][0] == "Winter")  # judgement (order-rules.json): student teaching in the final Winter if it fits
        stpen.append(bst["prefer_last_term"]["weight"] * (1 - z[st, last]))
    for c, ps in list(pieces.items()) + list(rpieces.items()):  # the terms of one multi-term item: different terms, in order
        for t in T: P += pulp.lpSum(z[q, t] for q in ps) <= 1
        for a_, b_ in zip(ps, ps[1:]): P += tt[a_] + 1 <= tt[b_]
    # one item's lesson terms run back to back (no gap terms), starting in Year 1 or 2 (planner judgement, music-ba approximations)
    fwpos = {t: k for k, t in enumerate(t for t in T if terms[t][0] != "Spring/May")}
    for c, ps in pieces.items():
        pos = {q: pulp.lpSum(fwpos[t] * z[q, t] for t in fwpos) for q in ps}
        for a_, b_ in zip(ps, ps[1:]): P += pos[b_] == pos[a_] + 1
        P += pulp.lpSum(z[ps[0], t] for t in T if terms[t][1] >= max(2, sy)) == 0
    gap = []
    for c in taken:
        for group in pre_of(c):
            opts = [firstp(o) for o in group if firstp(o) in inplan]
            if len(group) == 1 and len(opts) == 1:
                gap.append(tt[c] - tt[opts[0]] - 1)  # always >= 0
                if c in major and opts[0] in major:  # a sequence inside the major: more than a year between two steps counts extra (Dec 4 2026: Music theory had MUS 122 in Year 1 and MUS 221 in Year 4)
                    over_ = pulp.LpVariable(f"seqgap_{len(gap)}", lowBound=0); P += over_ >= tt[c] - tt[opts[0]] - 4; gap.append(3.0 * over_)
    # objective: level ordering heuristic + even load
    Lmax = pulp.LpVariable("Lmax", lowBound=0)
    pen = []
    for c in courses:
        if c == "FY 101" or lesson(c): continue
        m = re.search(r"\d{3}", c)
        if int(m.group()) >= 900: continue  # an unnamed course ("four other appropriate courses") has no level: the even-load rule places it
        lvl = int(m.group()[0])
        for t in T:
            pen.append(abs(terms[t][1] + 1 - min(lvl, 4)) * z[c, t])
    for t in T:
        if terms[t][0] != "Spring/May" and t >= start: P += pulp.lpSum(uni[c] * z[c, t] for c in courses) + f[t] <= Lmax
    # Major-course pacing (soft preferences, adapted from EconPlanner's owner-approved strategies, Nov 2026 advisor decision):
    #   (Explore keeps Balanced's courses and re-times them under explore_cap; see below.)
    #   Year 1: at least one intro major course (two for Balanced); no 300/400-level ones.
    #   Major courses spread evenly over the four years, with at least two in Year 4.
    #   Avoid major courses in May (a course offered only in May still goes there).
    #   Within a year, spread major courses between Fall and Winter.
    M = [c for c in courses if base_of.get(c, c) in set(major) and c != "FY 101"]
    pace = list(stpen) + est
    program_gap = None
    if M:
        lvl = {c: int(re.search(r"\d{3}", c).group()[0]) for c in M}
        yr_count = [pulp.lpSum(uni[c] * z[c, t] for c in M for t in T if terms[t][1] == y) for y in range(years)]  # in units, so a 0.25-unit exam is not a full course
        if isinstance(program_spread, (int, float)) and program_spread is not False:
            for y in range(start // 3, years):
                for other in range(start // 3, years): P += yr_count[y] - yr_count[other] <= program_spread
        elif program_spread == "best":
            program_gap = pulp.LpVariable("program_gap", lowBound=0)
            for y in range(years):
                for other in range(years): P += program_gap >= yr_count[y] - yr_count[other]
        # majors with no 100-level course (e.g. History) start with their lowest level; a 0-level practicum (THR 051, COM 049)
        # is not an introductory course, so it does not set the starting level
        low = min((v for v in lvl.values() if v > 0), default=min(lvl.values()))
        # intro courses: the catalogue's "Recommended" major courses when it names some (History: 215-217), else the lowest level
        intro = [c for c in M if c in set(recommended)] or [c for c in M if lvl[c] == low]
        first_year = start // 3
        active_years = list(range(first_year, years))
        want1 = min(2, len(intro))
        s1 = pulp.LpVariable("short_intro", lowBound=0)
        P += s1 >= want1 - pulp.lpSum(z[c, t] for c in intro for t in T if terms[t][1] == first_year)
        pace.append(6.0 * s1)
        pace.append(4.0 * pulp.lpSum(z[c, t] for c in M if lvl[c] >= 3 and lvl[c] > low for t in T if terms[t][1] == 0))
        want4 = min(2, len(M))
        s4 = pulp.LpVariable("short_final", lowBound=0)
        P += s4 >= want4 - yr_count[years - 1]
        pace.append(3.0 * s4)
        total_major = sum(uni[c] for c in M)
        def even_targets(total, years):
            whole, rem = divmod(int(total), years)
            return [whole + (i >= years - rem) + (total - int(total) if i == years - 1 else 0) for i in range(years)]
        targets = even_targets(total_major, len(active_years))
        if overload == "tuition":  # keep the established timing when the normal tuition limits cannot fit this course set
            targets = [total_major / len(active_years)] * len(active_years)
        for y, target in zip(active_years, targets):
            d = pulp.LpVariable(f"dev_{y}", lowBound=0)
            P += d >= yr_count[y] - target
            P += d >= target - yr_count[y]
            pace.append(1.0 * d if overload == "tuition" else 6.0 * d)
        if explore_cap:  # Explore (owner decision Dec 18 2026): Balanced's courses, with fewer major and minor units by Year 2 Winter (the declaration deadline) and a Year 1 no heavier
            P += pulp.lpSum(uni[c] * z[c, t] for c in M for t in T if t <= 4) <= explore_cap[0] + 1e-6
            P += yr_count[0] <= explore_cap[1] + 1e-6
        if start == 0:  # a full four-year plan: put selected major + Core overlaps early when offerings and prerequisites permit
            pace.append(5.0 * pulp.lpSum(z[c, t] for c in dual_core if c in courses for t in T if terms[t][1] >= 2))
        if overload == "tuition":
            may_seen = {c for c in M if {NAMES[x] for x in set(S25.get(base_of.get(c, c), [])) | set(S26.get(base_of.get(c, c), []))} == {"Spring/May"}}
            pace.append(3.0 * pulp.lpSum(z[c, t] for c in M if c not in may_seen for t in T if terms[t][0] == "Spring/May"))
        for y in range(years):
            tf = [t for t in T if terms[t][1] == y and terms[t][0] == "Fall"][0]
            tw = [t for t in T if terms[t][1] == y and terms[t][0] == "Winter"][0]
            if overload != "tuition" and y in active_years:
                tm = [t for t in T if terms[t][1] == y and terms[t][0] == "Spring/May"][0]
                may = pulp.lpSum(z[c, tm] for c in M)
                target = targets[y - first_year]
                want_may = int(target >= 5)
                md = pulp.LpVariable(f"may_dev_{y}", lowBound=0)
                P += md >= may - want_may; P += md >= want_may - may; pace.append(0.75 * md)
            e = pulp.LpVariable(f"fw_{y}", lowBound=0)
            P += e >= pulp.lpSum(z[c, tf] for c in M) - pulp.lpSum(z[c, tw] for c in M)
            P += e >= pulp.lpSum(z[c, tw] for c in M) - pulp.lpSum(z[c, tf] for c in M)
            pace.append(0.5 * e)
            if overload != "tuition" and y in active_years:
                extra = pulp.LpVariable(f"fw_excess_{y}", lowBound=0); P += extra >= e - 1; pace.append(0.5 * extra)
    early_core = [c for c in courses if base_of.get(c, c) in set(core) and c not in M and not c.startswith("HFA ")]
    if early_core and start < 6 and overload != "tuition":
        cy = [pulp.lpSum(z[c, t] for c in early_core for t in T if terms[t][1] == y) for y in (0, 1)]
        cd = pulp.LpVariable("core_early_diff", lowBound=0)
        P += cd >= cy[0] - cy[1]; P += cd >= cy[1] - cy[0]
        pace.append(0.05 * (cd + pulp.lpSum(z[c, t] for c in early_core for t in T if terms[t][1] >= 2)))
    # Owner rule (Nov 29, 2026): the 100-level World Language sequence goes in Year 1, first course in Fall, second in Winter.
    # Hard limit above keeps it in Years 1-2; here a strong preference for Year 1 Fall then Year 1 Winter.
    wlpen = []
    w1sorted = sorted(WL100, key=lambda c: c)
    if w1sorted:
        # the first planned course goes in Year 1 Fall and the next in Year 1 Winter; for a student who has started, they go in the
        # first Fall/Winter terms left instead (bug found Dec 1 2026: with SPA 115 done, SPA 116 was aimed at the past Fall, so the
        # preference did nothing and SPA 116 slipped a year)
        fw_left = [t for t in T if t >= start and terms[t][0] != "Spring/May"]
        slots = fw_left if start > 0 else ([3, 4] if language_year == 2 else [0, 1])
        want = {c: slots[i] for i, c in enumerate(w1sorted[:2]) if i < len(slots)}  # none when no Fall/Winter term is left
        for c, tw in want.items():
            wlpen.append(25.0 * (1 - z[c, tw]))  # above the 20 per 100-level course in Years 3-4, so the language keeps Year 1 (Dec 3 2026)
    # catalogue line 1974: "A W1 course should be taken in a student's first semester at Hanover if at all possible."
    w1c = [c for c in courses if c in set(w1)]
    if w1c:
        miss = pulp.LpVariable("no_w1_first_fall", lowBound=0)
        P += miss >= 1 - pulp.lpSum(z[c, 0] for c in w1c)
        wlpen.append(6.0 * miss)
    # catalogue line 2589: 100- and 200-level courses are "intended primarily for first-year students and sophomores".
    # Every 100-level course (Core or major) gets a strong preference for Years 1-2; applying it to Core courses only pushed
    # major 100-level courses (CHE 161, MAT 121, THR 114) into Years 3-4 (check_plans, Dec 3 2026).
    for c in courses:
        if c == "FY 101": continue
        if lesson(c): continue
        if int(re.search(r"\d{3}", c).group()[0]) == 1:  # catalogue line 680: juniors/seniors take 100-level courses only when
            wlpen.append(20.0 * pulp.lpSum(z[c, t] for t in T if terms[t][1] >= 2))  # needed, or with permission -> Years 1-2 (weight raised Dec 3 2026: blind review found ARTD 171, CLA 172, HIS 172, PHI 165 in Years 3-4 with room in Year 1)
    preferred = list(wlpen)
    pace += wlpen
    # a course that opens other planned courses (a prerequisite) is placed early, so the chain after it is not squeezed into
    # the last years (e.g. BUSN 211 -> 325 -> 327 -> 411, PSY 111 -> 220, MAT 101 -> 113 -> 121)
    _bases = sorted({base_of.get(c, c) for c in taken})
    opens = {firstp(b): sum(1 for d in _bases for g in prereq.get(d, {}).get("all_of", []) if b in g) for b in _bases if not b in pieces}
    pace.append(0.15 * pulp.lpSum(opens[c] * tt[c] for c in opens if opens[c]))
    # a MAJOR course that opens later major courses gets a stronger pull to early terms (blind review, Dec 1 2026: ECO 213/214
    # had landed in senior Fall with ECO 461 the next Winter while Core courses filled Year 2, so one slip delayed graduation)
    pace.append(0.6 * pulp.lpSum(opens[c] * tt[c] for c in opens if opens[c] and base_of.get(c, c) in set(major)))
    # a course already past its deadline ("by the end of Year 2", first-year only, a gateway course) goes in the first term that
    # can take it: once it is late, each later term only makes it later (DET round, Dec 22 2026: a Year 2 Spring Economics
    # decider got ECO 114 in Year 3 Fall but ECO 113 in Year 3 Winter, a tie the plan used to break the right way by luck)
    pace.append(1.0 * pulp.lpSum(tt[c] for c in sorted(late) if c in tt))
    # a student who has started: a course that opens later courses goes in its known 2026-27 term rather than in a later year whose
    # terms are only estimates (blind review, Dec 1 2026: ECO 214 ran Winter 2027 but was put in Year 4 Fall, risking ECO 461)
    if start > 0:
        for c in (c for c in opens if opens[c]):
            if any(acad_year(terms[t]) == KNOWN_AY and t >= start and allowed(c, t) for t in T):
                pace.append(1.5 * pulp.lpSum(z[c, t] for t in T if acad_year(terms[t]) > KNOWN_AY))
    # a major that requires General Chemistry: CHE 161 in Year 1 where it fits (owner decision, Dec 1 2026: science and pre-health
    # students usually take chemistry in the first year; the blind review found it pushed to Year 2 with room in Year 1)
    if "CHE 161" in courses and "CHE 161" in set(major):
        pace.append(4.0 * pulp.lpSum(z["CHE 161", t] for t in T if terms[t][1] >= 1)); preferred.append(pace[-1])
    # 100-level math (the placement sequence MAT 101 -> 113 -> 121) is finished in Years 1-2 where possible
    pace.append(2.0 * pulp.lpSum(z[c, t] for c in courses if c.startswith("MAT 1") for t in T if terms[t][1] >= 2)); preferred.append(pace[-1])
    # major-area lessons continue into the senior-recital term (MUS 471 "Full Senior Recital in the major applied area")
    recital = "MUS 471" if "MUS 471" in courses else None
    for c, ps in pieces.items():
        if recital and c in set(major_lessons):  # penalty when the recital term has no major-area lesson
            hit = pulp.LpVariable(f"recital_{c}".replace(" ", "_"), lowBound=0)
            for t in T: P += hit >= z[recital, t] - pulp.lpSum(z[q, t] for q in ps)
            pace.append(2.0 * hit)
    # catalogue line 2589 (100/200-level courses "intended primarily for first-year students and sophomores"): the major's own
    # 100-level courses in Years 1-2 (stronger than the evenness preference, so an intro course is not pushed to Year 4)
    pace.append(8.0 * pulp.lpSum(z[c, t] for c in M if lvl[c] == 1 for t in T if terms[t][1] >= 2)); preferred.append(pace[-1])
    # soft order preferences from data/2026-27/order-rules.json (FRE 320 before advanced French literature; language sequence first)
    def after(a_, b_, w):  # penalty w per term that b_ comes too early (b_ should be at least one term after a_)
        v = pulp.LpVariable(f"ord_{a_}_{b_}".replace(" ", "_"), lowBound=0)
        P.__iadd__(v >= tt[a_] + 1 - tt[b_]); pace.append(w * v)
    for e in ORD["prefer_before"]:
        if firstp(e["first"]) in courses:
            for b_ in e["then"]:
                if firstp(b_) in courses: after(lastp(e["first"]), firstp(b_), e["weight"])
    ls = ORD["language_sequence"]
    for d_ in ls["departments"]:
        seq = [c for c in courses if c.split()[0] == d_ and not lesson(c) and int(re.search(r"\d{3}", c).group()) in ls["sequence_numbers"]]
        for b_ in courses:
            if b_.split()[0] == d_ and not lesson(b_) and int(re.search(r"\d{3}", b_).group()) >= 220 and base_of.get(b_, b_) not in ls["taught_in_english"]:
                for a_ in seq: after(a_, b_, ls["weight"])
    # EVEN LOAD (owner request Nov 30, 2026; method: the Balanced Academic Curriculum Problem, CSPLib prob030, which balances the
    # load of each period). Load = every unit in the term, extras (lessons, HFA) included, plus free units.
    #   (weaker than keeping 100-level courses in Years 1-2: a lighter first term never pushes an intro course to Year 3)
    #   Year 1 Fall: at most 3.5 units where possible = the half-unit First-Year Seminar plus three courses (lighter first term;
    #   owner request). Year 1 Winter: at most 4. (31 Fall/Winter units over 8 terms leave no room to lighten both terms without
    #   pushing a later term past the normal 4, or leaving a stray half-unit free choice.)
    #   Years 2-4 Fall and Winter: as close to each other as possible (heaviest minus lightest)
    FW = [t for t in T if terms[t][0] != "Spring/May" and t >= start and t not in abroad]
    load_t = {t: pulp.lpSum(uni[c] * z[c, t] for c in courses) + f[t] for t in FW}
    for t in (t for t in FW if terms[t][1] == 0):
        if overload and start == 0 and normal_first_year and not baseline: P += pulp.lpSum(uni[c] * z[c, t] for c in courses if not xload(c)) + f[t] <= 4
        v = pulp.LpVariable(f"y1_over_{t}", lowBound=0); P += v >= load_t[t] - (3.5 if terms[t][0] == "Fall" else 4.0); pace.append(2.0 * v)
    hi, lo = pulp.LpVariable("load_hi", lowBound=0), pulp.LpVariable("load_lo", lowBound=0)
    for t in (t for t in FW if terms[t][1] > 0): P += hi >= load_t[t]; P += lo <= load_t[t]
    pace.append(4.0 * (hi - lo))
    P += hi - lo <= 1  # Years 2-4: heaviest and lightest Fall/Winter terms at most 1 unit apart (owner rule, checked by the oracle)
    # Owner approved Dec 11: exclude FY101 only from this balance comparison, never actual loads or tuition.
    later_fw = [t for t in FW if terms[t][1] > 0]
    for t in (t for t in FW if terms[t][1] == 0 and later_fw):
        b = {s_: pulp.LpVariable(f"y1cmp_{t}_{s_}", cat="Binary") for s_ in later_fw}
        P += pulp.lpSum(b.values()) >= 1
        fy_allowance = .5 * z["FY 101", t] if ("FY 101", t) in z else 0
        for s_ in later_fw: P += load_t[s_] >= load_t[t] - fy_allowance - 10 * (1 - b[s_])
    #   required courses (not free choices) also spread over Years 2-4, so no year is all free choices and another all required
    rq = {t: pulp.lpSum(uni[c] * z[c, t] for c in courses) for t in FW if terms[t][1] > 0}
    rhi, rlo = pulp.LpVariable("req_hi", lowBound=0), pulp.LpVariable("req_lo", lowBound=0)
    for t in rq: P += rhi >= rq[t]; P += rlo <= rq[t]
    pace.append(1.0 * (rhi - rlo))
    # Keep whole-unit free choices available in each year rather than clustering them at the end.
    free_years = [y for y in range(years) if any(terms[t][1] == y and t >= start for t in T)]
    if len(free_years) > 1:
        fh, fl = pulp.LpVariable("free_year_hi", lowBound=0), pulp.LpVariable("free_year_lo", lowBound=0)
        for y in free_years:
            fy = pulp.lpSum(f[t] for t in T if terms[t][1] == y)
            P += fh >= fy; P += fl <= fy
        pace.append(4.0 * (fh - fl))
    # free courses go to Fall/Winter first; the one-course Spring/May terms only take what does not fit (my preference)
    P += 40 * pulp.lpSum(z[k] for k in early) + 50 * beyond + pulp.lpSum(pen) + 0.3 * pulp.lpSum(gap) + 2.0 * Lmax + 0.3 * pulp.lpSum(f[t] for t in T if terms[t][0] == "Spring/May") + pulp.lpSum(pace)
    preservation = pulp.lpSum(1 - z[c, t] - .1 * pulp.lpSum(z[c, old] for old in {baseline[m] for m, target in move_targets.items() if target == t and m in baseline and baseline[m] != t}) for c, t in baseline.items() if c in courses and t >= start and c not in done and c not in move_targets)
    full_objective = (.001 * (P.objective - pulp.lpSum(preferred)) + pulp.lpSum(preferred) + preservation) if baseline and overload == "tuition" else P.objective  # repair above small pacing preferences, below the retained placement weights
    # Owner acceptance is identical repeated Linux plans; fixed HiGHS seed and one thread suffice.
    early100 = [z[c, t] for c in courses if c != "FY 101" and not lesson(c) and int(re.search(r"\d{3}", c).group()[0]) == 1 for t in T if terms[t][1] >= 2]
    solver = CanonicalHiGHS(msg=False, gapRel=0, threads=1, parallel="off", random_seed=0, mip_max_nodes=max(1, pace_work[0]) if pace_work is not None and program_spread is not False else 1000000)
    if isinstance(program_spread, (int, float)) and program_spread is not False: P += pulp.lpSum(early100) == 0  # spreading never creates a late introductory course
    if overload and start == 0 and normal_first_year and not baseline and M: P += pulp.lpSum(z[c, t] for c in M if lvl[c] == 1 for t in T if terms[t][1] >= 2) == 0
    priorities = []
    if early100: priorities.append(pulp.lpSum(early100))  # catalogue placement before annual pacing and term shapes
    if program_gap is not None: priorities.append(program_gap)
    if baseline: priorities += [pulp.lpSum(preferred), preservation]
    feasible_standard = False
    for objective in ([] if overload == "tuition" else priorities) + [full_objective]:
        P.setObjective(objective)
        if program_spread is False and objective is full_objective: solver.optionsDict["mip_max_nodes"] = 100
        try: P.solve(solver)
        except KeyError:
            if program_spread is False and objective is full_objective and P.solverModel.getModelStatus().name == "kSolutionLimit":
                if P.solverModel.getInfo().primal_solution_status == 2:
                    feasible_standard = True; break  # PuLP assigned the feasible incumbent; only optional pacing remains unproved.
                solver.optionsDict["mip_max_nodes"] = 1000000; P.solve(solver)  # correctness before speed if no feasible incumbent exists
            elif pace_work is not None and program_spread is not False and P.solverModel.getModelStatus().name == "kSolutionLimit": return None, ["PACE LIMIT"]
            else: raise
        if pace_work is not None and program_spread is not False:
            pace_work[0] -= P.solverModel.getInfo().mip_node_count
            if pace_work[0] <= 0: return None, ["PACE LIMIT"]
            solver.optionsDict["mip_max_nodes"] = max(1, pace_work[0])
        if pulp.LpStatus[P.status] != "Optimal": break
        if objective is not full_objective: P += objective <= pulp.value(objective) + 1e-6
    if pulp.LpStatus[P.status] != "Optimal" and not feasible_standard:
        if overload and start == 0 and normal_first_year and not baseline and program_spread in (None, False):
            rows, warnings = schedule(**{**_args, "normal_first_year": False})
            if rows: warnings.append("OVERLOAD: These selected courses cannot keep introductory program courses in Years 1–2 and fit the remaining terms with Year 1 Fall and Winter limited to 4 units; the plan therefore needs the first-year overloads shown. Ask your advisor about summer courses or a later graduation term.")
            return rows, warnings
        if WL100 and start > 0 and not passed(2) and not relax_language and not move_targets:  # a student who has started: the language pair alone may block Years 1-2
            rows, warnings = schedule(**{**_args, "relax_language": True})
            if rows: return rows, warnings
        if overload == "tuition" and not relax_standing and any(standing_floor(u_)[0] is not None for c in courses for u_ in (prereq.get(base_of.get(c, c)) or {}).get("unparsed", [])):
            return schedule(**{**_args, "relax_standing": True})  # last resort: a course before its class standing, flagged BEFORE CLASS STANDING
        if move_targets:
            moved, t = next(((c, q) for c, q in reversed(move_targets.items()) if baseline.get(c) != q), next(reversed(move_targets.items()))); chain = {moved}
            while True:
                following = {c for c in courses if any(set(opts) <= chain for opts, _ in groups(c))}
                if following <= chain: break
                chain |= following
            if len(chain) > 1:
                try: ordered_chain = list(TopologicalSorter({c: {p for opts, _ in groups(c) if set(opts) <= chain for p in opts} for c in sorted(chain)}).static_order())
                except CycleError: ordered_chain = []
                if ordered_chain and ordered_chain[0] == moved:
                    latest = max(move_slots(ordered_chain[-1], move_targets), default=None)
                    end = f" {ordered_chain[-1]} can go no later than {label(latest)}." if latest is not None else ""
                    return None, [f"MOVE: It leaves too little time for the courses that must follow it, one after another: {', '.join(ordered_chain[1:])}.{end}"]
        left = len([t for t in T if t >= start])
        need = sum(uni.values())
        if overload == "tuition" and not move_targets:
            room = pulp.LpProblem("capacity", pulp.LpMaximize)
            room += pulp.lpSum(uni[c] * z[c,t] for c in courses for t in T)
            for c in courses:
                room += pulp.lpSum(z[c,t] for t in T) <= 1
                for t in T:
                    if not allowed(c,t): room += z[c,t] == 0
            for t in T:
                room += pulp.lpSum(uni[c]*z[c,t] for c in courses if not xload(c)) <= (1 if terms[t][0] == "Spring/May" else 5.25)
                room += pulp.lpSum(z[c,t] for c in courses if uni[c]>=1 and not xload(c)) <= (1 if terms[t][0] == "Spring/May" else 5)
            room.solve(solver)
            if pulp.LpStatus[room.status] == "Optimal" and pulp.value(room.objective) < need - 1e-6:
                return None, [f"SCHEDULE: these courses need {need:g} units, but at most {pulp.value(room.objective):g} of them fit in the {left} terms left under their offered terms and course-load limits, even with approved overloads and extra tuition. " + ("Choose fewer programs, or ask" if len(major_ids) + len(programs) > 1 else "Ask") + " your advisor about summer courses or a later graduation term." + (" If you have taken courses not listed (electives or other credit), adding them may make it fit." if start > 0 else "")]
        miss26 = sorted({base_of.get(c, c) for c in courses if scheduled(base_of.get(c, c)) and base_of.get(c, c) not in S26 and all(acad_year(terms[t]) == KNOWN_AY for t in T if t >= start)})
        return None, ["SCHEDULE: no four-year placement satisfies the load limits, prerequisite order, term limits and the 2026-27 Registrar schedule (terms and class times) for this course set. "
                      + (f"Not on the 2026-27 schedule, and every term left is in 2026-27: {', '.join(miss26)}. " if miss26 else "")
                      + (f"From the first planned term there are {left} terms left ({sum(1 for t in T if t >= start and terms[t][0] != 'Spring/May')} Fall/Winter terms of 4 units, "
                         f"{sum(1 for t in T if t >= start and terms[t][0] == 'Spring/May')} Spring/May terms of 1) for {need:g} units of required courses and {max(free_total, 0):g} units still to reach 35. If the student has taken courses not listed (electives, other credit), adding them may make it fit. " if start > 0 else "")
                      + "Needs a course in a Summer term, an overload approval, a later graduation date, or a different course choice."]
    rows = []
    if beyond.value() and beyond.value() > 1e-6:
        notes.append(f"TOTAL PLANNED UNITS: this plan totals about {35 + beyond.value():g} units. Graduation requires at least 35 units; ordinary one-unit electives and a course in each Spring/May term can bring the total above that minimum.")
    late100 = [r[1] for r in []]
    for c in courses:
        if c == "FY 101" or PIECE.match(c) or c in set(major): continue
        if int(re.search(r"\d{3}", c).group()[0]) == 1:
            tw = next(t for t in T if (pulp.value(z[c, t]) or 0) > 0.5)
            if terms[tw][1] >= 2: late100.append(f"{c} ({terms[tw][0]} Year {terms[tw][1] + 1})")
    if late100:
        notes.append("100-LEVEL IN YEAR 3-4: " + ", ".join(late100) + ". The catalogue (Enrollment in 100-level courses) lets juniors and seniors take 100-level courses only when no 200/300-level option is possible or with the instructor's permission and the advisor's approval; choose a 200/300-level course for that Core area or ask.")
    for c in (c for c in courses if c in EXAMS):
        notes.append(f"EXAM: {c} is placed in the final Winter term (the 2026-27 calendar holds senior comprehensive exams on February 13 and March 13)."
                     + (" The catalogue gives no unit for it; the plan counts 1 unit. Ask the Registrar." if c in EXAM_UNKNOWN else "")
                     + " The Registrar signs seniors into the exam; there is no section to choose."
                     + (" It is not on the 2026-27 Registrar schedule, so the department may have dropped it (Economics dropped its exam). The plan keeps it because the catalogue still requires it; if it is gone, this unit becomes one more free choice. Confirm with the department."
                        if c not in S26 else ""))
    for c in with_st:
        notes.append(f"SAME TERM: {c} is placed with student teaching (catalogue: \"{SAME_TERM[c]['catalogue']}\"). {SAME_TERM[c]['load']}")
    for c in (c for c in courses if c in SAME_TERM and c not in with_st):
        notes.append(f"ASK EDUCATION: the catalogue says {c} is done with student teaching (\"{SAME_TERM[c]['catalogue']}\"), but this plan has no student teaching (the major without a licence still lists {c}). Ask the Education Department whether and when to take it.")
    for c, ps in rpieces.items():
        where = [next(f"{terms[t][0]} Year {terms[t][1] + 1}" for t in T if (pulp.value(z[q, t]) or 0) > 0.5) for q in ps]
        notes.append(f"REPEATED COURSE: the program requires {c} {len(ps)} times ({uni[ps[0]]:g} unit each, {uni[ps[0]] * len(ps):g} in total); planned in {len(ps)} different terms: {', '.join(where)} (shown as {c} (1/{len(ps)}) and so on).")
    for c, ps in pieces.items():
        t0 = next(t for t in T if (pulp.value(z[ps[0], t]) or 0) > 0.5)
        notes.append(f"EVERY TERM: {c} is {len(ps)} terms of 0.25 unit, planned in {len(ps)} back-to-back Fall/Winter terms starting {terms[t0][0]} Year {terms[t0][1] + 1} (shown as {c} (1/{len(ps)}) and so on; the form shows each term's lessons as one item). Music courses under one unit may be taken on top of the 4-unit load (catalogue, Course Load).")
    # Which terms need the advisor's approval, and which cost extra tuition, read from the solved totals themselves (not from the
    # way the plan was found). Approval: more than the normal load, activity and music courses on top left out (catalogue p.14).
    # Extra tuition: more than 4.50 units in Fall, or more than 5.50 across a Winter and the Spring after it, extras included.
    def _tot(t, extras=True): return sum(uni[c] for c in courses if (extras or not xload(c)) and (z[c, t].value() or 0) > .5) + round(pulp.value(f[t]))
    appr = [t for t in T if t >= start and _tot(t, False) > (1 if terms[t][0] == "Spring/May" else 4) + 1e-6]
    tuit = [t for t in T if t >= start and ((terms[t][0] == "Fall" and _tot(t) > 4.5 + 1e-6)
                                            or (terms[t][0] == "Winter" and t + 1 in T and _tot(t) + _tot(t + 1) > 5.5 + 1e-6))]
    if load_out is not None:
        load_out["approval"] = [{"kind": terms[t][0], "calendar": terms[t][2]} for t in appr]
        load_out["tuition"] = [{"kind": terms[t][0], "calendar": terms[t][2]} for t in tuit]
    if isinstance(program_spread, (int, float)) and program_spread is not False and (tuit or appr):
        what = "extra tuition" if tuit else "an overload"
        when = ", ".join(f"{terms[t][0]} {terms[t][2]}" for t in (tuit or appr))
        notes.append(f"PROGRAM SPREAD: Spreading your major and minor courses evenly needs {what} in {when}.")
    appr_txt = ", ".join(f"{terms[t][0]} {terms[t][2]}" for t in appr)
    if tuit:
        over = {t: _tot(t) - 4.5 if terms[t][0] == "Fall" else _tot(t) + _tot(t + 1) - 5.5 for t in tuit}
        notes.append("EXTRA TUITION: Hanover charges extra tuition for more than 4.5 units in Fall and for more than 5.5 units across a Winter and the Spring after it (catalogue p.14). This plan goes over in "
                     + " and ".join(f"{'Winter and Spring ' if terms[t][0] == 'Winter' else 'Fall '}{terms[t][2]} by {u:g} unit{'s' if u > 1 else ''}" for t, u in over.items())
                     + f". At $5,137 per extra unit (catalogue p.208), that is about ${round(5137 * sum(over.values())):,}. For the courses this plan chose, no {'three' if early_graduation else 'four'}-year timetable under those limits" + (" with a program-unit spread of at most 2" if program_spread not in (None, False) else "") + " was found. "
                     + (f"The terms above the normal 4 units are {appr_txt}. Each needs your advisor's approval (up to 5.25 units in Fall or Winter, not while on academic probation). " if appr else "")
                     + "Other ways out: summer courses elsewhere, or a later graduation term.")
    elif appr:
        notes.append(f"OVERLOAD: this plan has more than the normal load (4 units in Fall or Winter, 1 in Spring/May) in {appr_txt}. Each of those terms needs your advisor's approval (catalogue p.14: up to 5.25 units in Fall or Winter, 1.25 in Spring/May; "
                     "not while on academic probation). None goes over an extra-tuition line (more than 4.50 units in Fall, or more than 5.50 across a Winter and the Spring after it).")
    for t in T:
        if t < start: continue  # past terms are not shown
        here = [c for c in courses if z[c, t].value() > 0.5]
        rows.append((terms[t], here, round(pulp.value(f[t]) * 4) / 4))
    so = sections_out if sections_out is not None else {}
    nolab = []
    for (c, t), lst in secv.items():
        for v, s, lv in lst:
            if (v.value() or 0) < 0.5: continue
            pick = next(((w, l) for w, l in lv if (w.value() or 0) > 0.5), None)
            if base_of.get(c, c) in HAS_LAB and not lv: nolab.append(f"{c} section {s['sec']}")
            so.setdefault(terms[t], []).append({"course": c, "section": s["sec"], "meet": s["meet"], "lab": pick[1]["sec"] if pick else None,
                                                "lab_meet": pick[1]["meet"] if pick else None,
                                                "text": f"{c} {s['sec']} {meet_text(s['meet'])}" + (f" + lab {pick[1]['sec']} {meet_text(pick[1]['meet'])}" if pick else "")})
    if so:
        for a_ in sorted(WL100):  # a beginning language pair more than one term apart
            b_ = a_[:-3] + "116"
            if a_.endswith(" 115") and b_ in WL100:
                ta_, tb_ = (next(t for t in T if (pulp.value(z[q, t]) or 0) > 0.5) for q in (a_, b_))
                if tb_ - ta_ > 2 or (tb_ - ta_ == 2 and terms[ta_][0] != "Winter"):
                    notes.append(f"LANGUAGE GAP: {a_} is planned in {terms[ta_][0]} {terms[ta_][2]} and {b_} not until {terms[tb_][0]} {terms[tb_][2]}, because {b_} does not fit the terms between (class times or a full term). "
                                 "A language is easier without a gap: ask the Modern Languages Department whether another section or another language fits, and take the placement test if you have studied a language before.")
        for a_, b_ in swapped:
            notes.append(f"OPPOSITE TERMS: {a_} and {b_} ran in opposite terms in both 2025-26 and 2026-27 and swapped between the years, so this plan keeps them in different terms. Which one runs in Fall may change: check each year's schedule.")
        notes.append("CLASS TIMES (2026-27): the sections shown for 2026-27 are one choice with no time clashes (Registrar's final schedule). Seats fill, so register early, and a free choice must fit around these times. Times for later years are not checked.")
    labc = sorted({base_of.get(c, c) for c in courses if base_of.get(c, c) in HAS_LAB})
    if labc:
        notes.append(f"LAB: {', '.join(labc)} include{'s' if len(labc) == 1 else ''} a lab section (part of the course, no extra unit). Register for one lab "
                     "section that goes with your lecture section (same letter: lecture A, lab A1). The term plan names the lab for 2026-27 terms.")
    if nolab:
        notes.append(f"LAB NOT LISTED: the 2026-27 schedule lists no lab section for {', '.join(nolab)}, although the course has labs. Ask the department.")
    for c in (c for c in WL100 if relax_language and terms[next(t for t in T if (pulp.value(z[c, t]) or 0) > .5)][1] >= 2):
        late[c] = LANG_LATE
    for c, why in sorted(late.items()):
        if c in courses: notes.append(f"LATE: {c} is planned later than usual: {why} Ask your advisor.")
    for (c, t), (piece, perm_) in early.items():
        if (pulp.value(z[c, t]) or 0) > 0.5:
            notes.append(f"BEFORE CLASS STANDING: {c} is planned in {terms[t][0]} Year {terms[t][1] + 1}, before the class standing the catalogue asks for (\"{piece.strip().rstrip('.')}\"); no plan fits otherwise. "
                         + ("The student needs the instructor's permission to take it then: ask the instructor teaching the course." if perm_ else "The catalogue names no exception: ask the department whether the student may take it then, or change the plan."))
    for c in taken:
        if c in base_of:
            if lesson(c) or c != rpieces[base_of[c]][0]: continue
            c = base_of[c]  # a repeated course's term notes are written once, for its first time
        if c in GATEWAY: notes.append(f"EDU GATEWAY: {c} is placed in Year 1 because the catalogue makes it the Education Program entry course and sets the application deadline at October 1 of sophomore year; 300- and 400-level EDU courses need formal admission first.")
        t = next(t for t in T if z[firstp(c), t].value() > 0.5)
        kind, yr, cal = terms[t]
        lab = f"{kind} {cal}"
        ay = acad_year(terms[t])
        notes += evidence_notes(c, kind, cal, ay)
        o = OFFER.get(c)
        if not o: continue
        on26 = f"{c} is on the final 2026-27 schedule ({', '.join(NAMES[x] for x in S26.get(c, []))})"
        if o["pattern"] in ("alternate_years", "rare") and ay == KNOWN_AY:
            notes.append(f"{'ALTERNATE YEARS' if o['pattern'] == 'alternate_years' else 'RARELY OFFERED'}: {on26}; placed in {lab}.")
        elif o["pattern"] == "alternate_years" and alt_parity(c) is not None:
            ran = "2025-26" if alt_parity(c) == 2025 % 2 else "2026-27"
            notes.append(f"ALTERNATE YEARS (ESTIMATE): {c} is offered in alternate years (catalogue: \"{o['text'].strip()}\"). It is on the {ran} schedule"
                         + (" but not the 2026-27 one" if ran == "2025-26" else "") + f", so this plan expects it two years later and places it in {lab}. Confirm when that year's schedule is published.")
        elif o["pattern"] == "alternate_years" and c in S25 and c in S26:  # was wrongly reported as on neither schedule (review, Dec 3 2026: HIS 334)
            notes.append(f"CONFIRM YEAR: {c} is offered in alternate years (catalogue: \"{o['text'].strip()}\"), but it is on both the 2025-26 and 2026-27 schedules, so it may now run every year. Placed in {lab}. Confirm when that year's schedule is published.")
        elif o["pattern"] == "alternate_years": notes.append(f"CONFIRM YEAR: {c} is offered in alternate years (catalogue: \"{o['text'].strip()}\"); it is on neither the 2025-26 nor the 2026-27 schedule, so the year is unknown. Placed in {lab}. If it is not offered then, move it one year.")
        elif o["pattern"] == "rare": notes.append(f"RARELY OFFERED: {c} (catalogue: \"{o['text'].strip()}\")" + (" and not on the final 2026-27 schedule" if ay > KNOWN_AY else "") + ". Confirm with the department that it will run.")
        elif o.get("parity"): notes.append(f"TERM-LIMITED: {c} runs only {o['text'].strip()} Placed in {lab}; the Florence offering usually needs an application and permission.")
        elif o["pattern"] == "stated_terms":
            src = f" Source: {o.get('source_short') or 'the catalogue'}."  # the full audit source stays in the data file
            notes.append(f"TERM-LIMITED: {c} - \"{o['text'].strip()}\" Placed in {lab}.{src}")
    return rows, notes
