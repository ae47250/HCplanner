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
  standing       "Sophomore/Junior/Senior standing" (when it is the whole prerequisite) -> year 2 / 3 / 4 or later.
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

OFFER = json.load(open("data/2026-27/offerings.json"))
OFFER.update({k: v for k, v in json.load(open("data/2026-27/offering-overrides.json")).items() if not k.startswith("_")})
NAMES = {"FALL": "Fall", "WINTER": "Winter", "MAY": "Spring/May"}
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
SAME_TERM = {e["course"]: e for e in ORD["same_term"]}  # catalogue: EDU 403 "is done in conjunction with student teaching"
PIECE = re.compile(r"^(.*) \((\d+)/(\d+)\)$")  # "MUS 902 (3/6)": one 0.25-unit term of a multi-term placeholder
MAJOR_SET = set()
WL100 = set()  # set per call: the plan's 100-level World Language courses

def concurrent(text):
    """Courses the catalogue lets a student take in the SAME term as this one ("or concurrent enrollment in Mat 122")."""
    return {f"{d.upper()} {n}" for d, n in re.findall(r"concurrent enrollment in ([A-Za-z]{2,5}) ?(\d{3})", text or "", re.I)}

def standing_year(text):
    t = text.strip().lower()
    if re.search(r"permission|\bor a\b|\bor above or\b|major", t) and not re.match(r"^senior major status$", t): return None
    for word, yr in (("senior", 3), ("junior", 2), ("sophomore", 1)):
        if t.startswith(word): return yr
    return None

def schedule(taken, units, prereq, placement_ok, entry_year=2026, total_units=35, major=(), recommended=(), wl=(), w1=(), overload=False, spread=None):
    """taken: list of course codes; returns (rows, notes) or (None, notes) when no schedule exists.
    spread: {placeholder code: n} for unnamed items that are n terms of 0.25 unit (applied lessons, ensembles; catalogue p.142);
    each is split into n pieces "CODE (k/n)" placed in n different Fall/Winter terms, in order, from Year 1."""
    terms = term_list(entry_year)
    T = range(len(terms))
    spread = {c: n for c, n in (spread or {}).items() if c in taken}
    pieces = {c: [f"{c} ({k}/{n})" for k in range(1, n + 1)] for c, n in spread.items()}
    taken = [p for c in taken for p in (pieces.get(c) or [c])]
    courses = list(taken) + ["FY 101"]
    uni = {c: (0.5 if c == "FY 101" else 0.25 if PIECE.match(c) else units(c)) for c in courses}
    # EDU 403 placed with student teaching sits on top of that term's 4 units (catalogue; flagged for the Education Department)
    with_st = {c for c in courses if c in SAME_TERM and any(o in courses for o in SAME_TERM[c]["with_any"])}
    def xload(c): return extra_load(c, uni[c]) or c in with_st
    P = pulp.LpProblem("terms", pulp.LpMinimize)
    z = {(c, t): pulp.LpVariable(f"z_{i}_{t}", cat="Binary") for i, c in enumerate(courses) for t in T if True}
    notes, flags = [], {}
    global WL100, MAJOR_SET
    MAJOR_SET = set(major)
    WL100 = {c for c in wl if int(re.search(r"\d{3}", c).group()[0]) == 1}

    def allowed(c, t):
        kind, yr, cal = terms[t]
        if c == "FY 101": return t == 0
        o = OFFER.get(c)
        lim = set(o["terms"]) if o and o.get("terms") else None
        if lim is not None:
            if kind not in {NAMES[x] for x in lim}: return False
        else:
            if kind == "Spring/May": return False  # no stated term: assumed Fall or Winter
        if o and o.get("parity") and kind == "Spring/May" and (cal % 2 == 0) != (o["parity"] == "even"): return False
        if o and o.get("standing") == "senior" and yr < 3: return False
        if c in GATEWAY and yr > GATEWAY[c]: return False
        if c.startswith("HFA ") and c not in MAJOR_SET and yr != 2: return False  # owner rule (Nov 29, 2026): the Core's Health and Fitness activity course goes in Year 3
        if c in WL100 and yr > 1: return False  # owner rule (Nov 29, 2026): a 100-level World Language sequence is finished in the first two years
        if c in LATEST and yr > LATEST[c]: return False
        if c in FIRST_YEAR and yr > 0: return False
        for piece in (prereq.get(c) or {}).get("unparsed", []):
            sy = standing_year(piece)
            if sy is not None and yr < sy: return False
        return True

    for c in courses:
        P += pulp.lpSum(z[c, t] for t in T) == 1
        for t in T:
            if not allowed(c, t): P += z[c, t] == 0
    # free courses: whatever is left of the 35 units after the required courses, spread over the terms
    free_total = total_units - sum(uni.values())
    f = {t: pulp.LpVariable(f"f_{t}", lowBound=0) for t in T}
    # at least the units left to reach 35; more only if needed to give every Spring/May term its one unit (heavily penalised)
    P += pulp.lpSum(f.values()) >= free_total
    beyond = pulp.LpVariable("beyond_35", lowBound=0)
    P += beyond >= pulp.lpSum(f.values()) - free_total
    for t in T:
        kind = terms[t][0]; maxc, maxu = CAP[kind]
        if overload and kind != "Spring/May": maxc, maxu = 5, 5.25  # catalogue p.14: up to 5.25 units with the advisor's approval
        P += pulp.lpSum(z[c, t] for c in courses if uni[c] >= 1 and not xload(c)) <= maxc  # full-unit courses; half-unit courses use units only
        P += pulp.lpSum(uni[c] * z[c, t] for c in courses if not xload(c)) + f[t] <= maxu
        if kind == "Spring/May":  # every May term is planned with one unit (advisor decision; catalogue full-time minimum)
            P += pulp.lpSum(uni[c] * z[c, t] for c in courses if not xload(c)) + f[t] >= 1
        if kind == "Fall":  # catalogue: more than 4.50 units in Fall brings extra tuition, extras included
            P += pulp.lpSum(uni[c] * z[c, t] for c in courses) + f[t] <= 4.5
        if kind != "Spring/May":  # catalogue: full-time status needs at least 3 units in Fall and in Winter
            P += pulp.lpSum(uni[c] * z[c, t] for c in courses) + f[t] >= 3
    for t in T:  # catalogue: more than 5.50 units across Winter and the following Spring brings extra tuition
        if terms[t][0] == "Winter" and t + 1 in T and terms[t + 1][0] == "Spring/May":
            P += pulp.lpSum(uni[c] * (z[c, t] + z[c, t + 1]) for c in courses) + f[t] + f[t + 1] <= 5.5
    tt = {c: pulp.lpSum(t * z[c, t] for t in T) for c in courses}
    for c in taken:  # prerequisites: some option completed in an earlier term
        for gi, group in enumerate(prereq.get(c, {}).get("all_of", [])):
            if any(placement_ok.get(o) for o in group): continue
            opts = [o for o in group if o in taken]
            if not opts: continue
            sel = {o: pulp.LpVariable(f"s_{c}_{gi}_{o}".replace(" ", "_"), cat="Binary") for o in opts}
            P += pulp.lpSum(sel.values()) >= 1
            conc = concurrent(prereq.get(c, {}).get("text", ""))  # catalogue: "or concurrent enrollment in MAT 122" -> same term allowed
            for o in opts:
                P += tt[c] >= tt[o] + (0 if o in conc else 1) - 20 * (1 - sel[o])
    for a_, b_ in BEFORE:  # catalogue: a_ "may not be taken after" b_
        if a_ in taken and b_ in taken: P += tt[a_] + 1 <= tt[b_]
    for c in with_st:  # catalogue: same term as one of the student-teaching courses in the plan
        part = [o for o in SAME_TERM[c]["with_any"] if o in courses]
        for t in T: P += z[c, t] <= pulp.lpSum(z[o, t] for o in part)
    stpen = []
    bst = ORD["before_student_teaching"]  # catalogue Decision Point 2: 300-level EDU (methods) courses finished before student teaching
    for st in (o for o in bst["student_teaching"] if o in courses):
        for c in courses:
            if c.split()[0] == bst["department"] and not PIECE.match(c) and int(re.search(r"\d{3}", c).group()[0]) == bst["level"]:
                P += tt[c] + 1 <= tt[st]
        last = max(t for t in T if terms[t][0] == "Winter")  # judgement (order-rules.json): student teaching in the final Winter if it fits
        stpen.append(bst["prefer_last_term"]["weight"] * (1 - z[st, last]))
    for c, ps in pieces.items():  # the terms of one multi-term item: different terms, in order
        for t in T: P += pulp.lpSum(z[q, t] for q in ps) <= 1
        for a_, b_ in zip(ps, ps[1:]): P += tt[a_] + 1 <= tt[b_]
    gap = []
    for c in taken:
        for group in prereq.get(c, {}).get("all_of", []):
            opts = [o for o in group if o in taken]
            if len(group) == 1 and len(opts) == 1: gap.append(tt[c] - tt[opts[0]] - 1)  # always >= 0
    # objective: level ordering heuristic + even load
    Lmax = pulp.LpVariable("Lmax", lowBound=0)
    pen = []
    for c in courses:
        if c == "FY 101" or PIECE.match(c): continue
        m = re.search(r"\d{3}", c); lvl = int(m.group()[0])
        for t in T:
            pen.append(abs(terms[t][1] + 1 - min(lvl, 4)) * z[c, t])
    for t in T:
        if terms[t][0] != "Spring/May": P += pulp.lpSum(uni[c] * z[c, t] for c in courses) + f[t] <= Lmax
    # Major-course pacing (soft preferences, adapted from EconPlanner's owner-approved strategies, Nov 2026 advisor decision):
    #   Year 1: at least one, ideally two, intro major courses (the major's lowest level, usually 100); no 300/400-level ones.
    #   Major courses spread evenly over the four years, with at least two in Year 4.
    #   Avoid major courses in May (a course offered only in May still goes there).
    #   Within a year, spread major courses between Fall and Winter.
    M = [c for c in courses if c in set(major) and c != "FY 101"]
    pace = list(stpen)
    if M:
        lvl = {c: int(re.search(r"\d{3}", c).group()[0]) for c in M}
        yr_count = [pulp.lpSum(uni[c] * z[c, t] for c in M for t in T if terms[t][1] == y) for y in range(4)]  # in units, so a 0.25-unit exam is not a full course
        low = min(lvl.values())  # majors with no 100-level course (e.g. History) start with their lowest level
        # intro courses: the catalogue's "Recommended" major courses when it names some (History: 215-217), else the lowest level
        intro = [c for c in M if c in set(recommended)] or [c for c in M if lvl[c] == low]
        want1 = min(2, len(intro))
        s1 = pulp.LpVariable("short_intro", lowBound=0)
        P += s1 >= want1 - pulp.lpSum(z[c, t] for c in intro for t in T if terms[t][1] == 0)
        pace.append(6.0 * s1)
        pace.append(4.0 * pulp.lpSum(z[c, t] for c in M if lvl[c] >= 3 and lvl[c] > low for t in T if terms[t][1] == 0))
        want4 = min(2, len(M))
        s4 = pulp.LpVariable("short_final", lowBound=0)
        P += s4 >= want4 - yr_count[3]
        pace.append(3.0 * s4)
        avg = sum(uni[c] for c in M) / 4.0
        for y in range(4):
            d = pulp.LpVariable(f"dev_{y}", lowBound=0)
            P += d >= yr_count[y] - avg
            P += d >= avg - yr_count[y]
            pace.append(1.0 * d)
        pace.append(3.0 * pulp.lpSum(z[c, t] for c in M for t in T if terms[t][0] == "Spring/May"))
        for y in range(4):
            tf = [t for t in T if terms[t][1] == y and terms[t][0] == "Fall"][0]
            tw = [t for t in T if terms[t][1] == y and terms[t][0] == "Winter"][0]
            e = pulp.LpVariable(f"fw_{y}", lowBound=0)
            P += e >= pulp.lpSum(z[c, tf] for c in M) - pulp.lpSum(z[c, tw] for c in M)
            P += e >= pulp.lpSum(z[c, tw] for c in M) - pulp.lpSum(z[c, tf] for c in M)
            pace.append(0.5 * e)
    # Owner rule (Nov 29, 2026): the 100-level World Language sequence goes in Year 1, first course in Fall, second in Winter.
    # Hard limit above keeps it in Years 1-2; here a strong preference for Year 1 Fall then Year 1 Winter.
    wlpen = []
    w1sorted = sorted(WL100, key=lambda c: c)
    if w1sorted:
        want = {w1sorted[0]: 0}
        if len(w1sorted) > 1: want[w1sorted[1]] = 1
        for c, tw in want.items():
            wlpen.append(8.0 * (1 - z[c, tw]))
    # catalogue line 1974: "A W1 course should be taken in a student's first semester at Hanover if at all possible."
    w1c = [c for c in courses if c in set(w1)]
    if w1c:
        miss = pulp.LpVariable("no_w1_first_fall", lowBound=0)
        P += miss >= 1 - pulp.lpSum(z[c, 0] for c in w1c)
        wlpen.append(6.0 * miss)
    # catalogue line 2589: 100- and 200-level courses are "intended primarily for first-year students and sophomores".
    # Core courses (not in the major) at the 100 level: strong preference for Years 1-2.
    for c in courses:
        if c == "FY 101" or c in set(major): continue
        if int(re.search(r"\d{3}", c).group()[0]) == 1:
            wlpen.append(0.5 * pulp.lpSum(z[c, t] for t in T if terms[t][1] >= 2))
    pace += wlpen
    # a course that opens other planned courses (a prerequisite) is placed early, so the chain after it is not squeezed into
    # the last years (e.g. BUSN 211 -> 325 -> 327 -> 411, PSY 111 -> 220, MAT 101 -> 113 -> 121)
    opens = {c: sum(1 for d in taken for g in prereq.get(d, {}).get("all_of", []) if c in g) for c in taken}
    pace.append(0.15 * pulp.lpSum(opens[c] * tt[c] for c in taken if opens[c]))
    # 100-level math (the placement sequence MAT 101 -> 113 -> 121) is finished in Years 1-2 where possible
    pace.append(2.0 * pulp.lpSum(z[c, t] for c in courses if c.startswith("MAT 1") for t in T if terms[t][1] >= 2))
    # applied lessons / ensembles: "should run every term from Year 1" (major-additions, catalogue p.142) -> as early as possible
    pace.append(0.3 * pulp.lpSum(tt[q] for ps in pieces.values() for q in ps))
    # catalogue line 2589 (100/200-level courses "intended primarily for first-year students and sophomores"): the major's own
    # 100-level courses in Years 1-2 (stronger than the evenness preference, so an intro course is not pushed to Year 4)
    pace.append(3.0 * pulp.lpSum(z[c, t] for c in M if lvl[c] == 1 for t in T if terms[t][1] >= 2))
    # soft order preferences from data/2026-27/order-rules.json (FRE 320 before advanced French literature; language sequence first)
    def after(a_, b_, w):  # penalty w per term that b_ comes too early (b_ should be at least one term after a_)
        v = pulp.LpVariable(f"ord_{a_}_{b_}".replace(" ", "_"), lowBound=0)
        P.__iadd__(v >= tt[a_] + 1 - tt[b_]); pace.append(w * v)
    for e in ORD["prefer_before"]:
        if e["first"] in courses:
            for b_ in e["then"]:
                if b_ in courses: after(e["first"], b_, e["weight"])
    ls = ORD["language_sequence"]
    for d_ in ls["departments"]:
        seq = [c for c in courses if c.split()[0] == d_ and not PIECE.match(c) and int(re.search(r"\d{3}", c).group()) in ls["sequence_numbers"]]
        for b_ in courses:
            if b_.split()[0] == d_ and not PIECE.match(b_) and int(re.search(r"\d{3}", b_).group()) >= 220 and b_ not in ls["taught_in_english"]:
                for a_ in seq: after(a_, b_, ls["weight"])
    # free courses go to Fall/Winter first; the one-course Spring/May terms only take what does not fit (my preference)
    P += 50 * beyond + pulp.lpSum(pen) + 0.3 * pulp.lpSum(gap) + 2.0 * Lmax + 0.3 * pulp.lpSum(f[t] for t in T if terms[t][0] == "Spring/May") + pulp.lpSum(pace)
    P.solve(pulp.HiGHS(msg=False))
    if pulp.LpStatus[P.status] != "Optimal":
        return None, ["SCHEDULE: no four-year placement satisfies the load limits, prerequisite order and term limits for this course set. "
                      "Needs a course in a Summer term, an overload approval, or a different course choice."]
    rows = []
    if beyond.value() and beyond.value() > 1e-6:
        notes.append(f"MORE THAN 35 UNITS: the required courses leave too little room for every Spring/May term to have its one unit, so this plan totals about {35 + beyond.value():g} units. Ask the advisor whether a Spring term may be skipped or used for a required course.")
    for c in with_st:
        notes.append(f"SAME TERM: {c} is placed with student teaching (catalogue: \"{SAME_TERM[c]['catalogue']}\"). {SAME_TERM[c]['load']}")
    for c in (c for c in courses if c in SAME_TERM and c not in with_st):
        notes.append(f"ASK EDUCATION: the catalogue says {c} is done with student teaching (\"{SAME_TERM[c]['catalogue']}\"), but this plan has no student teaching (the major without a licence still lists {c}). Ask the Education Department when to take it.")
    for c, ps in pieces.items():
        notes.append(f"EVERY TERM: {c} is {len(ps)} terms of 0.25 unit; the plan spreads them over {len(ps)} Fall/Winter terms from Year 1 (shown as {c} (1/{len(ps)}) and so on). Music courses under one unit do not count against the 4-unit load (catalogue, Course Load).")
    if overload:
        heavy = [f"{terms[t][0]} {terms[t][2]}" for t in T if terms[t][0] != "Spring/May" and sum(uni[c] * z[c, t].value() for c in courses if not xload(c)) + f[t].value() > 4 + 1e-6]
        notes.append("OVERLOAD: these programs fit in four years only with more than the normal 4 units in " + ", ".join(heavy) +
                     ". The catalogue (p.14) allows up to 5.25 units with the advisor's approval (not while on academic probation); more than 4.50 in Fall or 5.50 in Winter plus Spring costs extra tuition.")
    for t in T:
        here = [c for c in courses if z[c, t].value() > 0.5]
        rows.append((terms[t], here, round(f[t].value() * 4) / 4))
    for c in taken:
        if c in GATEWAY: notes.append(f"EDU GATEWAY: {c} is placed in Year 1 because the catalogue makes it the Education Program entry course and sets the application deadline at October 1 of sophomore year; 300- and 400-level EDU courses need formal admission first.")
        o = OFFER.get(c)
        if not o: continue
        t = next(t for t in T if z[c, t].value() > 0.5)
        kind, yr, cal = terms[t]
        lab = f"{kind} {cal}"
        if o["pattern"] == "alternate_years": notes.append(f"CONFIRM YEAR: {c} is offered in alternate years (catalogue: \"{o['text'].strip()}\"); the catalogue does not say which years. Placed in {lab}. If it is not offered then, move it one year.")
        elif o["pattern"] == "rare": notes.append(f"RARELY OFFERED: {c} (catalogue: \"{o['text'].strip()}\"). Confirm with the department that it will run.")
        elif o.get("parity"): notes.append(f"TERM-LIMITED: {c} runs only {o['text'].strip()} Placed in {lab}; the Florence offering usually needs an application and permission.")
        elif o["pattern"] == "stated_terms":
            src = f" Source: {o['source']}." if o.get("source") else " Source: the catalogue's course description."
            notes.append(f"TERM-LIMITED: {c} - \"{o['text'].strip()}\" Placed in {lab}.{src}")
    return rows, notes
