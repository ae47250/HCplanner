"""HCplanner oracle: an independent check of one finished plan.

Written separately from engine/optimize.py and engine/termsched.py and never imports them. It reads only the
2026-27 data files and the plan file the engine writes (--plan-json). It re-derives every rule from the data and
the catalogue rules listed below, and reports each broken rule with the course, requirement and source.

The planner hands over its course list and which requirement each course fills; the oracle checks that this
hand-over really meets every requirement (a "certifying" check: Mehlhorn and colleagues, "Certifying algorithms",
Computer Science Review 2011). It does not search for a better plan.

Rules checked (source in brackets):
  Major / minor  every requirement line met with eligible courses; a course fills at most one line per program;
                 the number and units of unnamed courses match the program data
                 (program data built from HC-PF cards and the catalogue)
  Certificate    an optional certificate (Social Justice Leadership): every line met with eligible courses; its courses
                 are in the course list (catalogue pp.163-167); the minor-only rules are not applied to it (planner
                 judgement: the catalogue's p.12 rule names majors and minors only; open question)
  Conditions     a "condition" line (e.g. "at least one field course") is met by courses anywhere in the plan
  Minors         at least 3 courses of each minor used for no other program; minor overlap limits; no minor in the
                 major's discipline; at most two minors (catalogue p.11-12, "Opportunity for a Minor", "Completing
                 Multiple Programs", and each minor's own sentence)
  Core           LA 2 and HS 2 (each in two different disciplines), PP 1, RP 1, SM/SL 3 in different disciplines with at least 1 SL,
                 WL two-course sequence in one language; W1, W2, S, CP, QL, HW; First-Year Seminar 0.5
                 ("The Hanover Core Curriculum", Summary)
  Units          units used = courses + seminar + repeats; free = 35 - used (Graduation Requirements: 35 units); the
                 extra units equal the repeats plus the program's own extra units (program data)
  Term plan      every course once; prerequisites in an earlier term; "Open to junior and senior ..." -> Year 3 or later;
                 "must first be taken in the freshman or sophomore year" -> Year 1-2 (offering-overrides.json), or the same term where the catalogue says
                 "concurrent enrollment"; catalogue term limits; loads (4 units Fall and Winter, 1 in Spring/May, at
                 least 3 in Fall and Winter, 4.5 Fall and 5.5 Winter+Spring including extras; up to 5.25 when the plan
                 is marked overload) (Course Load); seminar first Fall; standing; owner rules: 100-level language in
                 Years 1-2, Core HFA course in Year 3
  Lesson terms   a multi-term 0.25-unit item ("MUS 901 (3/8)"): all pieces present, one per term, Fall/Winter only,
                 pieces add up to the item's units
  Repeats        a named course a program requires more than once (a one-course line with more units than the course,
                 e.g. THR 051 for 1 unit = four times): one piece per time ("THR 051 (2/4)"), all present, each in its own
                 term, and each piece meets the course's own term limits, standing and prerequisites (program data;
                 catalogue "May be repeated for up to 1 unit")
  Education      EDU 403 in the same term as student teaching ("done in conjunction with student teaching"); 300-level
                 EDU (methods) courses before student teaching (Decision Point 2) (order-rules.json)
  Even load      owner rule (Nov 30, 2026): Years 2-4 Fall/Winter totals at most 1 unit apart; Year 1 never the
                 heaviest term
  Exams          every "Major Comprehensive Evaluation" in the final Winter term (2026-27 calendar: Feb 13, Mar 13)
  Exam units     CLA 499 1, GEO 496 0.25 and ENV 496 0.25, worked out from the program totals (unit-overrides.json)
  Pairs          at most one course of each catalogue "not open to students with prior credit in" / "cannot receive credit for
                 both" pair; "open only to first-year students" in Year 1; "may not be taken after" order (exclusions.json)
  Choices        no Special Topics, Directed/Independent Study, internship, thesis or practicum course unless a program
                 names it; no course needing permission, taught off campus or abroad, with travel, or in another language,
                 unless the program names it or draws from its department (restricted-courses.json)
Usage: python3 tests/oracle/check_plan.py plan.json   (exit 0 = no problems)
"""
import json, os, re, sys
from threading import RLock
_CHECK_LOCK = RLock()

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = os.path.join(ROOT, "data", "2026-27")
def load(name): return json.load(open(os.path.join(D, name)))

CORE = load("core-map.json")["courses"]
CAT = load("catalogue-courses.json")
DESC = load("course-descriptions.json")  # course entries ("May be repeated once for credit")
PRE = load("prerequisites.json")
for code, o in load("prerequisite-overrides.json").items():
    if code.startswith("_"): continue
    PRE[code] = {**PRE[code], "all_of": [g + [o["option"]] if o["add_option_to_group_containing"] in g and o["option"] not in g else g for g in PRE[code]["all_of"]]}
OFF = load("offerings.json")
OFF.update({k: v for k, v in load("offering-overrides.json").items() if not k.startswith("_")})
# catalogue "Not open to students with (prior) credit in Y": X may not come after Y (same term allowed). not-open.json is built from
# the catalogue text (the live site does not ship catalogue-2026-27.md).
NOT_OPEN = {c: (set(r["not_after"]), r["catalogue"]) for c, r in load("not-open.json")["rules"].items()}
SCH = load("schedule.json")  # the Registrar's schedules: 2026-27 is final (terms, sections, class times, labs)
S25, S26 = SCH["terms"]["2025-26"], SCH["terms"]["2026-27"]
def one_fw(c, y): return [k for k in ("FALL", "WINTER") if k in y.get(c, [])]
def opposite_pair(a, b):  # same department, each in exactly one Fall/Winter term in both years, never together, and swapped between the years
    if a.split()[0] != b.split()[0]: return False
    f = [one_fw(c, y) for c in (a, b) for y in (S25, S26)]  # a25, a26, b25, b26
    return all(len(x) == 1 for x in f) and f[0] != f[1] and f[0] != f[2] and f[1] != f[3]
CROSS = [tuple(p["courses"]) for p in load("cross-listed.json")]
TWINS = {}
for a, b in CROSS:
    TWINS.setdefault(a, set()).add(b); TWINS.setdefault(b, set()).add(a)
for a, b in CROSS:  # a cross-listed course shares its prerequisite
    if a not in PRE and b in PRE: PRE[a] = PRE[b]
    if b not in PRE and a in PRE: PRE[b] = PRE[a]
NOT_FOR_MAJOR = load("not-for-major.json")
RESTRICTED = {c for c in load("restricted-courses.json") if not c.startswith("_")}
FILLER_RESTRICTED = RESTRICTED | set(load("majors-only.json")) | {"EDU 221", "EDU 255"} | {c for c in CAT if c.startswith("EDU ") and int(c.split()[1][:3]) >= 300}  # catalogue 4515, 4709-4710, 4744-4745: admission / field experience
EXCL = load("exclusions.json")
TOPIC = re.compile(r"directed study|internship|special topics|senior thesis|independent study|practicum|student teaching|tutorial", re.I)
GENERIC = re.compile(r"directed study|internship|special topics|senior thesis|independent study|research|practicum|student teaching|tutorial", re.I)  # "topics in" removed Dec 2 2026 (regular courses CLA 224, 345, 353, CS 320, HIS 353)

CREDIT_RULES = load("credit-implications.json")
CREDIT_USED = {}
DONE_CODES = set()
DONE_COUNTS = {}
PLACEHOLDERS = {}  # set per plan: unnamed required courses ("INS 901"), with their units
ORDER_RULES = load("order-rules.json")
UNIT_FIX = {k: v["units"] for k, v in load("unit-overrides.json").items() if not k.startswith("_")}
PIECE = re.compile(r"^(.*) \((\d+)/(\d+)\)$")  # one term of a multi-term item: "MUS 902 (3/6)" or a repeated course "THR 051 (2/4)"
def units(c):
    if c == "FY 101": return 0.5
    if PIECE.match(c):  # a lesson/ensemble term is 0.25 unit; one time of a repeated course has that course's units
        b = PIECE.match(c).group(1)
        return 0.25 if b in PLACEHOLDERS else units(b)
    if c in UNIT_FIX: return UNIT_FIX[c]
    if c in PLACEHOLDERS: return PLACEHOLDERS[c]["units"]
    return (CORE.get(c) or {}).get("units") or (CAT.get(c) or {}).get("units") or 1.0
def dept(c): return c.split()[0]
def depts(c): return {dept(c)} | {dept(t) for t in TWINS.get(c, ())}
def slot_own_depts(s):  # the departments a slot makes a program's own: any course of a required slot; for a choice slot, a department every option is in
    cs = s.get("courses") or []
    return set() if not cs else set().union(*map(depts, cs)) if s.get("type") == "all" else set.intersection(*map(depts, cs))
def level(c): return int(re.search(r"\d", c.split()[1]).group()) * 100
def areas(c): return set((CORE.get(c) or {}).get("areas") or [])
def extra_load(c): return c.startswith("HFA ") or (c.startswith("MUS ") and units(c) < 1)

ADDITIONS = load("major-additions.json")
# Environmental Science (catalogue p.108): no double major with a "correlated" science major, and one track only. The pairs the
# catalogue names or that share the track's own science are listed; other pairs are left to the 7-unique rule.
BARRED_TRACKS = {("biology-ba", "Environmental Biology"), ("geology-ba", "Environmental Geology"), ("geology-ba", "Geochemistry"),
                 ("chemistry-ba", "Geochemistry"), ("physics-ba", "Geophysics")}
BARRED_PAIRS = {("biochemistry-ba", "chemistry-ba"), ("biochemistry-ba", "biology-ba")}  # catalogue p.65
# Secondary Education's 33X methods course by teaching major (course titles, catalogue p.97; Theatre has none)
METHODS_FOR = {"EDU 332": {"art-and-design-ba"}, "EDU 333": {"english-ba"}, "EDU 334": {"french-ba", "german-ba", "latin-ba", "spanish-ba"}, "EDU 335": {"mathematics-ba"},
               "EDU 336": {"health-and-movement-studies-ba"}, "EDU 337": {"biology-ba", "chemistry-ba", "physics-ba"},
               "EDU 338": {"history-ba", "political-science-ba", "economics-ba", "sociology-ba", "psychology-ba"}}
def program_slots(spec, track):
    if spec.get("tracks"):
        base = spec["common"] if "common" in spec else spec.get("slots", [])
        slots = base + spec["tracks"][track]
    else:
        slots = list(spec.get("slots", []))
    if spec.get("id") == "mathematics-ba" and "education-secondary-ba" in PROGS_IN_PLAN: slots = slots + [{"id": "teaching-required", "type": "all", "courses": ["MAT 339"], "source": "Mathematics teaching certification, catalogue p.138"}]
    add = ADDITIONS.get(spec.get("id"), {}) if not spec.get("id", "").endswith("-minor") else {}
    if add and (not add.get("tracks") or track in add["tracks"]):
        new = [s for s in add.get("slots", []) if not s.get("tracks") or track in s["tracks"]]
        gone = {r for s in new for r in (s["replaces"] if isinstance(s.get("replaces"), list) else [s["replaces"]] if s.get("replaces") else [])}  # card lines replaced for this track
        slots = [s for s in slots if s["id"] not in gone] + new
    def completed(c): return next((d for d in DONE_CODES if d in TWINS.get(c, ())), c) if c not in DONE_CODES else c
    return [{**s, **({"courses": list(dict.fromkeys(completed(CREDIT_USED.get(c, c)) for c in s["courses"]))} if s.get("courses") else {}), **({"groups": [[[completed(CREDIT_USED.get(c, c)) for c in term] for term in g] for g in s["groups"]]} if s.get("groups") else {})} for s in slots]

def named_courses(slots):
    out = set()
    for s in slots:
        if not s.get("pool_only"): out |= set(s.get("courses") or [])
        for g in s.get("groups", []):
            for term in g: out |= set(term)
    return out

def eligible(s, c, named):
    """Can course c count toward slot s? Re-derived from the slot's own fields."""
    if s["type"] == "choose_group":
        return any(c in term for g in s["groups"] for term in g)
    if "departments" in s or "department" in s:
        if c in s.get("include", []): return True
        ds = s.get("departments") or [s["department"]]
        if not (depts(c) & set(ds)) and dept(c) not in ds: return False
        if s.get("exclude_named") and c in named: return False
        if units(c) < 1 and not (c in {"COM 049", "COM 101"} and re.search(r"\bunits?\b", s.get("label", ""), re.I)): return False
        if GENERIC.search((CAT.get(c) or {}).get("title") or ""): return False
        if c in NOT_FOR_MAJOR or c in s.get("exclude", []): return False
        if not (CAT.get(c) or CORE.get(c)): return False
    elif c not in (s.get("courses") or []):
        return False
    if s["type"] != "all" or ("departments" in s or "department" in s):
        if level(c) < s.get("min_each_level", 0): return False
        if s.get("only_level") is not None and level(c) != s["only_level"]: return False
    return True

def check_program(label, spec, track, assign, problems):
    """assign: {course: slot_id} for this program."""
    slots = program_slots(spec, track)
    by_id = {s["id"]: s for s in slots}
    named = named_courses(slots)
    for c, sid in assign.items():
        if sid not in by_id: problems.append(f"{label}: {c} is assigned to unknown requirement '{sid}'"); continue
        if not eligible(by_id[sid], c, named): problems.append(f"{label}: {c} does not count toward '{sid}' ({by_id[sid].get('source')})")
    for s in slots:
        if s.get("condition_only"): continue  # a condition line takes no course of its own; checked on the whole course list
        got = [c for c, sid in assign.items() if sid == s["id"] and eligible(s, c, named)]
        src = s.get("source", "")
        if s["type"] == "all":
            missing = [c for c in s["courses"] if c not in got]
            if missing: problems.append(f"{label}: requirement '{s['id']}' needs {', '.join(missing)} ({src})")
        elif s["type"] == "choose" and re.search(r"\bunits?\b", s.get("label", ""), re.I):
            have = sum(units(c) * (min(DONE_COUNTS.get(c, 1), 4 if c == "COM 049" else 2) if c in ("COM 049", "COM 101") else s.get("repeat_max", {}).get(c, 1)) for c in got)
            if have < s["n"] - 1e-9: problems.append(f"{label}: requirement '{s['id']}' needs {s['n']} units, has {have:g} ({src})")
        elif s["type"] == "choose":
            if len(got) < s["n"]: problems.append(f"{label}: requirement '{s['id']}' needs {s['n']} courses, has {len(got)} ({src})")
        elif s["type"] == "choose_group":
            if not any(all(any(c in got for c in term) for term in g) for g in s["groups"]):
                problems.append(f"{label}: requirement '{s['id']}' has no complete option ({src})")
        if s.get("min_outside_department"):
            o = s["min_outside_department"]
            if sum(1 for c in got if dept(c) != o["department"]) < o["n"]:
                problems.append(f"{label}: '{s['id']}' needs {o['n']} course(s) outside {o['department']} ({src})")
        if s.get("max_100_level") is not None and sum(1 for c in got if level(c) == 100) > s["max_100_level"]:
            problems.append(f"{label}: '{s['id']}' allows at most {s['max_100_level']} 100-level course(s) ({src})")
        for ml in s.get("min_at_level", []):
            other = [c for c, sid in assign.items() if sid in ml.get("with", [])]  # counted together with these lines
            if sum(1 for c in got + other if level(c) >= ml["level"]) < ml["n"]:
                problems.append(f"{label}: '{s['id']}' needs {ml['n']} at {ml['level']}-level or above ({src})")
        if s.get("max_per_department"):
            for d_ in {dept(c) for c in got}:
                if sum(1 for c in got if dept(c) == d_) > s["max_per_department"]: problems.append(f"{label}: '{s['id']}' has more than {s['max_per_department']} from {d_} ({src})")
        if s.get("min_departments") and len({dept(c) for c in got}) < s["min_departments"]:
            problems.append(f"{label}: '{s['id']}' needs courses from {s['min_departments']} departments ({src})")
        if s.get("max_from") and sum(1 for c in got if c in s["max_from"]["courses"]) > s["max_from"]["n"]:
            problems.append(f"{label}: '{s['id']}' counts more than {s['max_from']['n']} of {s['max_from']['courses']} ({src})")
        for ml in s.get("min_at_exact_level", []):
            if sum(1 for c in got if level(c) == ml["level"]) < ml["n"]:
                problems.append(f"{label}: '{s['id']}' needs {ml['n']} at the {ml['level']} level ({src})")
    return named

def load_record(plan):
    """The plan's own record of the terms that need the advisor's approval and the terms that cost extra tuition, as sorted (kind, calendar) pairs."""
    return (sorted((r["kind"], r["calendar"]) for r in plan.get("load_approval") or []),
            sorted((r["kind"], r["calendar"]) for r in plan.get("load_tuition") or []))

def load_mismatch(terms, plan, with_st=()):
    """Catalogue p.14, worked out from the terms alone: a term above the normal load (4 units in Fall or Winter, 1 in Spring/May; the
    activity and music courses on top left out) needs the advisor's approval; more than 4.50 units in Fall, or more than 5.50 across a
    Winter and the Spring after it (everything counted), costs extra tuition. The plan's record must name exactly those terms:
    none missing, none extra, none twice (Dec 6 2026, ChatGPT review: the warning came from one sentence, not from the totals)."""
    ap, tu = [], []
    for i, t in enumerate(terms):
        free = t.get("free", 0)
        core = sum(units(c) for c in t["courses"] if not extra_load(c) and c not in with_st) + free
        every = sum(units(c) for c in t["courses"]) + free
        if core > (1 if t["kind"] == "Spring/May" else 4) + 1e-9: ap.append((t["kind"], t["calendar"]))
        if t["kind"] == "Fall" and every > 4.5 + 1e-9: tu.append((t["kind"], t["calendar"]))
        nx = terms[i + 1] if i + 1 < len(terms) else None
        if t["kind"] == "Winter" and nx and nx["kind"] == "Spring/May" and nx["year"] == t["year"] and every + sum(units(c) for c in nx["courses"]) + nx.get("free", 0) > 5.5 + 1e-9:
            tu.append((t["kind"], t["calendar"]))
    out = []
    for what, calc, rec in (("needing the advisor's approval", sorted(ap), load_record(plan)[0]), ("costing extra tuition", sorted(tu), load_record(plan)[1])):
        if calc != rec: out.append(f"load: the terms {what} are {calc or 'none'} but the plan says {rec or 'none'}")
    return out

def check(plan, rendered=None):
    with _CHECK_LOCK: return _check(plan, rendered)

def _check(plan, rendered=None):
    p = []
    PLACEHOLDERS.clear(); PLACEHOLDERS.update(plan.get("placeholders") or {})
    taken = list(plan["taken"])
    tset = set(taken)
    # a student who has already started: these courses are history (completed or in progress before the first planned term)
    DONE = set(plan.get("done") or [])
    DONE_CODES.clear(); DONE_CODES.update(DONE)
    global CREDIT_USED
    CREDIT_USED = {r["implies"]: r["course"] for r in CREDIT_RULES if r["course"] in DONE and r["implies"] not in DONE}
    if any(c in tset - DONE for r in CREDIT_RULES if r["implies"] in CREDIT_USED for c in r["skip_courses"]): p.append("credit: a course waived by completed higher credit is planned again")
    DT = plan.get("done_times") or {}
    DONE_COUNTS.clear(); DONE_COUNTS.update(DT)
    def dn(c): return (DT.get(c, 1) if c in DONE else 0)  # times a completed course was done (more than once only for a repeated course)
    def quarter_item(c): ph = PLACEHOLDERS.get(c); return bool(ph) and c.startswith("MUS ") and "0.25" in ph.get("label", "") and ph["units"] > 0.25
    def done_units(c): return 0.25 * dn(c) if quarter_item(c) else units(c) * dn(c)  # one listed lesson term = 0.25 unit
    START = plan.get("start_index", 0)
    if plan.get("winter_load_unknown") is not (START % 3 == 2) or (rendered is not None and ("Your Winter load is not known to this planner" in rendered) != (START % 3 == 2)): p.append("winter load: Spring/May start must carry the unknown Winter load warning, and other starts must not")
    start_year = START // 3 + 1
    LATE = plan.get("late") or {}
    for c in DONE:
        if c not in tset: p.append(f"done: {c} is completed but not in the course list")
    if len(tset) != len(taken): p.append("a course appears twice in the course list")
    for a, b in CROSS:
        if a in tset and b in tset: p.append(f"{a} and {b} are the same course under two numbers; both are listed")

    for pr in EXCL["pairs"]:
        a_, b_ = pr["courses"]
        if a_ in tset and b_ in tset and not (a_ in DONE and b_ in DONE) and not ("not open" in pr["catalogue"].lower() and pr["entry"] in DONE): p.append(f"pair: {a_} and {b_} cannot both count (catalogue, {pr['entry']}: \"{pr['catalogue']}\")")

    # --- programs ---
    major_spec = json.load(open(os.path.join(ROOT, plan["major_spec"])))
    global PROGS_IN_PLAN
    m2 = plan.get("major2")  # a second major (catalogue p.12: up to two BA majors, 7 courses of each used for no other program)
    m2_spec = json.load(open(os.path.join(ROOT, m2["spec"]))) if m2 else None
    PROGS_IN_PLAN = {major_spec.get("id")} | {json.load(open(os.path.join(ROOT, mm["spec"]))).get("id") for mm in plan.get("minors", [])} | ({m2_spec.get("id")} if m2 else set())
    m_assign = {}
    for c, sid in plan["major_slots"]:
        if c in m_assign: p.append(f"major: {c} fills two requirement lines ('{m_assign[c]}' and '{sid}')")
        m_assign[c] = sid
        if c not in tset: p.append(f"major: {c} is counted but not in the course list")
    named = check_program("major", major_spec, plan.get("track"), m_assign, p)
    if ADDITIONS.get(major_spec.get("id"), {}).get("max_shared") is not None:
        shared = set(m_assign) & {c for mn in plan.get("minors", []) for c, _ in mn["slots"]}
        if len(shared) > ADDITIONS[major_spec["id"]]["max_shared"]: p.append(f"major {major_spec['id']}: too many courses shared with a minor")
    # a condition line ("Students must complete at least one field course", p.109) is met by courses anywhere in the plan
    for s_ in program_slots(major_spec, plan.get("track")):
        if s_.get("condition_only") and sum(1 for c in s_["courses"] if c in tset) < s_.get("n", 1):
            p.append(f"major: condition '{s_['id']}' needs {s_.get('n', 1)} of {', '.join(s_['courses'])} somewhere in the plan ({s_.get('source', '')})")
    allowed_named = set(named)
    allowed_depts = {d for s in program_slots(major_spec, plan.get("track")) for d in (s.get("departments") or ([s["department"]] if s.get("department") else []))}

    # unnamed major courses ("four other appropriate courses"): the plan must carry exactly the number the program data
    # (major-additions.json, for this track) calls for, each with its units, or the unit total is quietly short
    want_ph = [x for x in (ADDITIONS.get(plan["major_id"]) or {}).get("placeholders", []) if not x.get("tracks") or plan.get("track") in x["tracks"]]
    have_ph = [ph for c, ph in PLACEHOLDERS.items() if ph.get("program") == plan["major_id"]]
    if len(have_ph) != len(want_ph) or abs(sum(x["units"] for x in have_ph) - sum(x["units"] for x in want_ph)) > 1e-9:
        p.append(f"major: the program data calls for {len(want_ph)} unnamed course(s) ({sum(x['units'] for x in want_ph):g} units); the plan has {len(have_ph)} ({sum(x['units'] for x in have_ph):g} units)")
    minors = plan.get("minors") or []
    if len(minors) > 2: p.append("more than two minors (catalogue: up to two minors)")
    if len({mn["id"] for mn in minors}) != len(minors): p.append("the same minor twice")
    minor_assigns = []
    for mn in minors:
        spec = json.load(open(os.path.join(ROOT, mn["spec"])))
        lab = f"minor {spec['id']}"
        a = {}
        for c, sid in mn["slots"]:
            if c in a: p.append(f"{lab}: {c} fills two requirement lines")
            a[c] = sid
            if c not in tset: p.append(f"{lab}: {c} is counted but not in the course list")
        allowed_named |= check_program(lab, spec, None, a, p)
        allowed_depts |= {d for s in spec.get("slots", []) for d in (s.get("departments") or ([s["department"]] if s.get("department") else []))}
        minor_assigns.append((spec, a))
        if sum(1 for c, ph in PLACEHOLDERS.items() if ph["program"] == spec["id"]) != len(spec.get("placeholders", [])):
            p.append(f"{lab}: the catalogue requires {len(spec.get('placeholders', []))} unnamed course(s); the plan has a different number")
        if plan["major_id"] in spec.get("not_with_majors", []):
            p.append(f"{lab}: the catalogue does not allow this minor with the {plan['major_id']} major ({spec.get('not_with_majors_source', '')})")
    m2_assign = {}
    if m2:
        lab = f"second major {m2_spec.get('id')}"
        if m2_spec.get("id") == major_spec.get("id"): p.append("two majors: the same major twice")
        if not (str(major_spec.get("id")).endswith("-ba") and str(m2_spec.get("id")).endswith("-ba")):
            p.append("two majors: both must be Bachelor of Arts majors (catalogue p.8: a student pursuing a BS major may not complete two majors)")
        if (major_spec.get("id"), m2_spec.get("id")) in BARRED_PAIRS or (m2_spec.get("id"), major_spec.get("id")) in BARRED_PAIRS or \
           any((a_, t_) in BARRED_TRACKS for a_, t_ in ((major_spec.get("id"), m2.get("track")), (m2_spec.get("id"), plan.get("track")))
               if "environmental-science-ba" in (major_spec.get("id"), m2_spec.get("id"))):
            p.append("two majors: the catalogue does not allow this pair (Environmental Science, p.108)")
        if "education-secondary-ba" in (major_spec.get("id"), m2_spec.get("id")):  # the 33X methods course of the teaching subject
            subj = m2_spec.get("id") if major_spec.get("id") == "education-secondary-ba" else major_spec.get("id")
            want_m = next((c for c, ms in METHODS_FOR.items() if subj in ms), None)
            have_m = [c for c in tset if c in METHODS_FOR]
            if want_m and have_m != [want_m]: p.append(f"two majors: the Secondary Education methods course for {subj} is {want_m}; the plan has {', '.join(have_m) or 'none'}")
        for c, sid in m2["slots"]:
            if c in m2_assign: p.append(f"{lab}: {c} fills two requirement lines")
            m2_assign[c] = sid
            if c not in tset: p.append(f"{lab}: {c} is counted but not in the course list")
        allowed_named |= check_program(lab, m2_spec, m2.get("track"), m2_assign, p)
        for s_ in program_slots(m2_spec, m2.get("track")):
            if s_.get("condition_only") and sum(1 for c in s_["courses"] if c in tset) < s_.get("n", 1):
                p.append(f"{lab}: condition '{s_['id']}' needs {s_.get('n', 1)} of {', '.join(s_['courses'])} somewhere in the plan")
        allowed_depts |= {d for s in program_slots(m2_spec, m2.get("track")) for d in (s.get("departments") or ([s["department"]] if s.get("department") else []))}
        want2 = [x for x in (ADDITIONS.get(m2_spec.get("id")) or {}).get("placeholders", []) if not x.get("tracks") or m2.get("track") in x["tracks"]]
        have2 = [ph for c, ph in PLACEHOLDERS.items() if ph.get("program") == m2_spec.get("id")]
        if len(have2) != len(want2): p.append(f"{lab}: the program data calls for {len(want2)} unnamed course(s); the plan has {len(have2)}")
        others2 = set(m_assign) | set(plan.get("major_extra", [])) | {c for _, b in minor_assigns for c in b}
        # an extra course only comes from the second major's own department(s): a slot's declared department(s), the department
        # of a course in a required ("all") slot, or a department every option of a choice slot is in (a cross-listed course is
        # in both); one option among several departments is not its own (Dec 7 2026, PSY 111 fix: Economics' statistics slot offers ECO 257, MAT 217 or PSY 217)
        m2_own_depts = {d for s in program_slots(m2_spec, m2.get("track")) for d in (s.get("departments") or ([s["department"]] if s.get("department") else []))}
        m2_own_depts |= {d for s in program_slots(m2_spec, m2.get("track")) for d in slot_own_depts(s)}
        if not m2_own_depts: m2_own_depts = {dept(c) for sl in program_slots(m2_spec, m2.get("track")) for c in sl.get("courses", [])}
        for c in m2.get("extra", []):
            if c in FILLER_RESTRICTED or GENERIC.search((CAT.get(c) or {}).get("title", "")): p.append(f"{lab}: extra course {c} is restricted; fillers must be open to anyone")
            if c not in tset: p.append(f"{lab}: extra course {c} not in the course list")
            if c in others2 or c in m2_assign: p.append(f"{lab}: extra course {c} is also used elsewhere")
            if dept(c) not in m2_own_depts: p.append(f"{lab}: extra course {c} is not from the second major's own department")
        uq2 = [c for c in m2_assign if c not in others2] + [c for c in m2.get("extra", []) if c not in others2] + [c for c, ph in PLACEHOLDERS.items() if ph["program"] == m2_spec.get("id")]
        if len(uq2) < 7: p.append(f"{lab}: only {len(uq2)} course(s) used for no other program; the catalogue requires 7 (Completing Multiple Programs, p.12)")
        for spec, _ in minor_assigns:
            if m2_spec.get("id") in spec.get("not_with_majors", []): p.append(f"minor {spec['id']}: the catalogue does not allow this minor with the {m2_spec.get('id')} major")
    c_assign = {}
    cert = plan.get("certificate")
    if cert:
        cspec = json.load(open(os.path.join(ROOT, cert["spec"])))
        if cspec.get("kind") != "certificate": p.append(f"certificate: {cert['spec']} is not a certificate")
        for c, sid in cert["slots"]:
            if c in c_assign: p.append(f"certificate: {c} fills two requirement lines")
            c_assign[c] = sid
            if c not in tset: p.append(f"certificate: {c} is counted but not in the course list")
        allowed_named |= check_program("certificate", cspec, None, c_assign, p)
    for spec, a in minor_assigns:  # a minor line that bars the major's own department (Environmental Science minor, p.109)
        sl = {s_["id"]: s_ for s_ in spec.get("slots", [])}
        for c, sid in a.items():
            bar = (sl.get(sid, {}).get("exclude_departments_for_majors") or {}).get(major_spec.get("id"), []) + ((sl.get(sid, {}).get("exclude_departments_for_majors") or {}).get(m2_spec.get("id"), []) if m2 else [])
            if dept(c) in bar: p.append(f"minor {spec['id']}: {c} is from the major's own department, which '{sid}' does not allow")
    _only = {k: v for k, v in load("majors-only.json").items() if not k.startswith("_")}
    _progs = {major_spec.get("id")} | {sp.get("id") for sp, _ in minor_assigns} | ({m2_spec.get("id")} if m2 else set())
    for c in tset:
        if c in _only and not (_progs & set(_only[c]["programs"])):
            if c not in DONE: p.append(f"eligibility: {c} is limited to {', '.join(_only[c]['programs'])} ({_only[c]['catalogue']})")
    if minor_assigns or m2:  # catalogue p.12: at least 7 of the major's courses used for no other program
        in_minors = {c for _, b in minor_assigns for c in b} | set(m2_assign)
        extra = plan.get("major_extra", [])
        own = {d for sl in program_slots(major_spec, plan.get("track")) for d in [*slot_own_depts(sl), *sl.get("departments", []), *([sl["department"]] if sl.get("department") else [])]}
        if not own: own = {dept(c) for sl in program_slots(major_spec, plan.get("track")) for c in sl.get("courses", [])}
        for c in extra:
            if c not in tset or c in in_minors or c in {v for pr in [*minors, m2 or {}] for v in pr.get("extra", [])} or c in m_assign or dept(c) not in own or c in FILLER_RESTRICTED or GENERIC.search((CAT.get(c) or {}).get("title", "")): p.append(f"major: extra course {c} is missing, shared, outside its departments or restricted")
        uq_major = [c for c in m_assign if c not in in_minors] + extra + [c for c, ph in PLACEHOLDERS.items() if ph["program"] == major_spec.get("id")]
        if len(uq_major) < 7: p.append(f"major: only {len(uq_major)} course(s) used for no minor; the catalogue requires 7 (Completing Multiple Programs, p.12)")
    for i, (spec, a) in enumerate(minor_assigns):
        others = set(m_assign) | set(plan.get("major_extra", [])) | set(m2_assign) | {c for j, (_, b) in enumerate(minor_assigns) if j != i for c in b}
        extra = minors[i].get("extra", [])
        # same own-department rule as the second major, above
        minor_own_depts = {d for s in spec.get("slots", []) for d in (s.get("departments") or ([s["department"]] if s.get("department") else []))}
        minor_own_depts |= {d for s in spec.get("slots", []) for d in slot_own_depts(s)}
        if not minor_own_depts: minor_own_depts = {dept(c) for sl in spec.get("slots", []) for c in sl.get("courses", [])}
        for c in extra:
            if c in FILLER_RESTRICTED or GENERIC.search((CAT.get(c) or {}).get("title", "")): p.append(f"minor {spec['id']}: extra course {c} is restricted; fillers must be open to anyone")
            if c not in tset: p.append(f"minor {spec['id']}: extra course {c} not in the course list")
            if c in others or c in a: p.append(f"minor {spec['id']}: extra course {c} is also used elsewhere")
            if dept(c) not in minor_own_depts: p.append(f"minor {spec['id']}: extra course {c} is not from the minor's own department")
        unique = [c for c in a if c not in others] + [c for c in extra if c not in others] + [c for c, ph in PLACEHOLDERS.items() if ph["program"] == spec["id"]]
        if len(unique) < 3: p.append(f"minor {spec['id']}: only {len(unique)} course(s) used for no other program; the catalogue requires 3 (Completing Multiple Programs)")
        lim = spec.get("max_shared")
        if lim is not None:
            req_by_major = named_courses([s for s in program_slots(major_spec, plan.get("track")) if s["type"] == "all"])
            pool = set(m_assign) if spec.get("max_shared_with") == "major" else others
            exempt = req_by_major if spec.get("shared_limit_exempts_major_required", True) else set()
            shared = [c for c in a if c in pool and c not in exempt]
            if len(shared) > lim: p.append(f"minor {spec['id']}: {len(shared)} courses shared with another program; its catalogue sentence allows {lim} ({spec.get('max_shared_source', '')})")

    # --- Core ---
    kn = {}
    for c, ar in plan["knowledge"]:
        kn.setdefault(c, []).append(ar)
        if c not in tset: p.append(f"Core: {c} is counted for {ar} but not in the course list")
        ok = ("SM" in areas(c) or "SL" in areas(c)) if ar == "SMSL" else ar in areas(c)
        if not ok: p.append(f"Core: {c} does not carry {ar} (core-map.json)")
        music = {"MUS 101", "MUS 102", "MUS 103", "MUS 104", "MUS 071", "MUS 073", "MUS 074", "MUS 301", "MUS 303", "MUS 304"}
        if units(c) < 1 and not (ar == "LA" and c in music and sum(units(m) * min(DT.get(m, 1), 4) for m in DONE & music) >= 1): p.append(f"Core: {c} is a {units(c):g}-unit course; one alone cannot fill a Knowledge course")
    if not plan.get("multi_knowledge"):
        for c, ars in kn.items():
            if len(ars) > 1: p.append(f"Core: {c} counted for two Knowledge areas {ars}")
    if not plan.get("major_knowledge_overlap"):
        for c in kn:
            if c in m_assign or c in plan.get("major_extra", []): p.append(f"Core: {c} counted for both the major and the Core (plan says no overlap)")
            if m2 and (c in m2_assign or c in m2.get("extra", [])): p.append(f"Core: {c} counted for both the second major and the Core (plan says no overlap)")
            for i_, (spec_, a_) in enumerate(minor_assigns):
                if c in a_ or c in minors[i_].get("extra", []): p.append(f"Core: {c} counted for both the {spec_['id']} minor and the Core (plan says no overlap)")
            if c in c_assign: p.append(f"Core: {c} counted for both the certificate and the Core (plan says no overlap)")
    from collections import Counter
    TC = Counter(plan.get("transfer_core") or [])  # transfer credit accepted for a Core area, one code per unit
    need = {"LA": 2, "HS": 2, "PP": 1, "RP": 1, "SMSL": 3, "WL": 2}
    for ar in need:
        need[ar] = max(0, need[ar] - (TC["SM"] + TC["SL"] if ar == "SMSL" else TC[ar]))
    if TC["WL"] == 1: need["WL"] = 2  # one transferred unit does not finish the two-course sequence
    for ar, n in need.items():
        cs = [c for c, ars in kn.items() if ar in ars]
        if len(cs) < n: p.append(f"Core: {ar} needs {n}, has {len(cs)}")
        if ar in ("LA", "HS", "SMSL"):
            seen = {}
            for c in cs:
                for d in depts(c):
                    if d in seen: p.append(f"Core: {ar} courses {seen[d]} and {c} are from the same discipline ({d})")
                    seen[d] = c
    if not TC["SL"] and not any("SL" in areas(c) for c, ars in kn.items() if "SMSL" in ars): p.append("Core: no lab science (SL) among the Scientific courses")
    wl = [c for c, ars in kn.items() if "WL" in ars]
    if wl and (len({dept(c) for c in wl}) != 1 or sorted(c.split()[1] for c in wl) != (["116", "217"] if f"{dept(wl[0])} 116" in DONE and f"{dept(wl[0])} 115" not in DONE else ["115", "116"])):
        p.append(f"Core: World Language should be a two-course sequence in one language, got {wl} (planner assumption A4; catalogue: two-course sequence)")
    for sk in ["W1", "W2", "S", "CP", "QL", "HW"]:
        if not TC[sk] and not any(sk in areas(c) for c in taken): p.append(f"Core: no course meets {sk}")

    # Catalogue lines 1306-1307: a full college term before Hanover waives the seminar.
    if "hanover_start" in plan:
        arrived = (plan["hanover_start"], plan.get("hanover_start_term", "Fall") == "Winter")
        waived = plan.get("start_index",0)>0 and arrived > (plan["entry_year"], False)
        if plan.get("fy_units",.5) != (0 if waived else .5): p.append("First-Year Seminar: waiver disagrees with the first Hanover term (catalogue p.28)")
    # --- units ---
    # repeated courses, from the program data: a one-course line carrying more units than the course itself
    repeats = {}
    for sl in program_slots(major_spec, plan.get("track")) + (program_slots(m2_spec, m2.get("track")) if m2 else []) + [s for mn in minors for s in json.load(open(os.path.join(ROOT, mn["spec"]))).get("slots", [])]:
        if sl.get("total_units") and len(sl.get("courses") or []) == 1 and sl["courses"][0] in tset:
            c = sl["courses"][0]; repeats[c] = max(repeats.get(c, 1), round(sl["total_units"] / units(c)))
    if major_spec.get("id") == "latin-ba":
        latin = [c for c, sid in m_assign.items() if sid == "latin-upper"]
        left = max(0, 4 - len(latin))
        for c in sorted(latin, key=lambda c: -dn(c)):
            extra = min(left, max(0, min(dn(c), 2) - 1) if c in ("LAT 321", "LAT 324") else 0)
            if extra: repeats[c] = 1 + extra; left -= extra
        for c in latin:
            if left and c in ("LAT 321", "LAT 324") and c not in repeats: repeats[c] = 2; left -= 1
        if left: p.append("Latin: four 300-level Latin units cannot be met by these courses and repeat limits")
    rep_extra = sum(units(c) * (n - 1) for c, n in repeats.items())
    # a completed course counted more often than the program requires: only a course the catalogue says "may be repeated" (BUSN 305)
    again = {c: dn(c) - repeats.get(c, 1) for c in DONE if c not in PLACEHOLDERS and dn(c) > repeats.get(c, 1)}
    for c in again:
        if c not in {"MUS 101", "MUS 102", "MUS 103", "MUS 104", "MUS 071", "MUS 073", "MUS 074", "MUS 301", "MUS 303", "MUS 304"} and "may be repeated" not in ((DESC.get(c) or {}).get("description") or "").lower(): p.append(f"units: {c} is counted {dn(c)} times, but the catalogue does not say it may be repeated")
    used = sum(units(c) for c in taken) + plan.get("fy_units", 0.5) + plan.get("extra_units", 0) + plan.get("transfer_units", 0) + sum(units(c) * n for c, n in again.items())
    if abs(used - plan["units_used"]) > 1e-6: p.append(f"units: oracle counts {used:g}, plan says {plan['units_used']:g}")
    if abs(plan.get("extra_units", 0) - rep_extra - major_spec.get("extra_units", 0)) > 1e-6:
        p.append(f"units: the plan adds {plan.get('extra_units', 0):g} extra units; the program data gives {rep_extra + major_spec.get('extra_units', 0):g} (repeated courses plus the program's own extra units)")

    # --- prerequisites (whole plan) ---
    plc = {"placement:precalc": plan["math"] in ("precalc", "calc"), "placement:calc": plan["math"] == "calc"}
    plc.update({c: True for c in CREDIT_USED})
    for c in taken:
        if c in DONE: continue  # taken already: a missing prerequisite is history (the plan's notes flag it)
        for g in (PRE.get(c) or {}).get("all_of", []):
            if any(plc.get(o) for o in g): continue
            if not any(o in tset for o in g): p.append(f"prerequisite: {c} needs one of {g}, none is in the plan")

    # --- choices the student cannot simply make ---
    for c in (c for c in taken if c not in DONE):
        if c in RESTRICTED and c not in allowed_named and dept(c) not in allowed_depts:
            p.append(f"choice: {c} needs permission, travel, off-campus study or another language, and no program names it")
        o = OFF.get(c) or {}
        if o.get("pattern") == "rare" and c not in allowed_named: p.append(f"choice: {c} is rarely offered and no program names it")
        # topic-varies and placement courses (Special Topics 160/260/360, Directed or Independent Study, internships, theses,
        # practica, student teaching, tutorials) need a topic or a placement: only when a program names them
        if c not in allowed_named and c not in PLACEHOLDERS and TOPIC.search((CAT.get(c) or CORE.get(c) or {}).get("title") or ""):
            p.append(f"choice: {c} ({(CAT.get(c) or CORE.get(c))['title']}) is a special-topics, directed-study or placement course and no program names it")

    # 2026-27 terms: one listed section per course, the lab that goes with it, and no two classes at the same time
    # Nursing's Hanover terms are checked the same way (Dec 5 2026, ChatGPT review: the early return below skipped them)
    def check_sections(tlist):
        def clash(m1, m2): return any(set(d1) & set(d2) and a1 < b2 and a2 < b1 for d1, a1, b1 in m1 for d2, a2, b2 in m2)
        for t in tlist:
            ay = t["calendar"] if t["kind"] == "Fall" else t["calendar"] - 1
            if ay != 2026: continue
            kind = {"Fall": "FALL", "Winter": "WINTER", "Spring/May": "MAY"}[t["kind"]]
            chosen = {}
            for e in t.get("sections") or []:
                if e["course"] in chosen: p.append(f"sections: {e['course']} has two sections in {t['kind']} {t['calendar']}")
                chosen[e["course"]] = e
            meets = []
            for c in t["courses"]:
                pm = re.match(r"^(.*) \((\d+)/(\d+)\)$", c)
                b = pm.group(1) if pm else c
                if int(re.search(r"\d{3}", b).group()) >= 900: continue
                if b not in S26 and "Comprehensive Evaluation" in (CAT.get(b) or {}).get("title", ""): continue
                e = chosen.get(c)
                if not e:
                    p.append(f"sections: {c} is in {t['kind']} {t['calendar']} with no section from the 2026-27 schedule")
                    continue
                sec = next((x for x in SCH["sections"].get(b, []) if x["term"] == kind and x["sec"] == e["section"]), None)
                if not sec:
                    p.append(f"sections: {c} section {e['section']} is not on the 2026-27 schedule for {t['kind']}")
                    continue
                tl = [l for l in SCH["labs"].get(b, []) if l["term"] == kind]
                compat = [l for l in tl if l["parent"] == sec["sec"]] or [l for l in tl if l["parent"] is None]
                lab = next((l for l in compat if l["sec"] == e.get("lab")), None)
                if compat and not lab: p.append(f"sections: {c} section {sec['sec']} needs one of its lab sections {[l['sec'] for l in compat]}; plan has {e.get('lab')}")
                if not compat and e.get("lab"): p.append(f"sections: {c} lab {e['lab']} does not go with section {sec['sec']}")
                meets.append((c, sec["meet"] + (lab["meet"] if lab else [])))
            for i in range(len(meets)):
                for j in range(i + 1, len(meets)):
                    if clash(meets[i][1], meets[j][1]): p.append(f"class times: {meets[i][0]} and {meets[j][0]} meet at the same time in {t['kind']} {t['calendar']}")
            extra = set(chosen) - set(t["courses"])
            if extra: p.append(f"sections: {sorted(extra)} have sections in {t['kind']} {t['calendar']} but are not planned there")

    # --- a program partly at another school (Nursing 1+2+1, catalogue: Year 1 and Year 4 at Hanover, Years 2-3 at Ivy Tech) ---
    pw = plan.get("pathway")
    if pw is not None:
        if major_spec.get("id") != "nursing-bs": p.append("pathway: only the Nursing 1+2+1 program is taken partly at another school")
        nm = {"FALL": "Fall", "WINTER": "Winter", "MAY": "Spring/May"}
        seen = {}
        for t in pw["terms"]:
            ti_ = (t["year"] - 1) * 3 + ["Fall", "Winter", "Spring/May"].index(t["kind"])
            if t["year"] in (2, 3): p.append(f"pathway: {t['kind']} Year {t['year']} is a year at Ivy Tech, but Hanover courses are placed in it")
            if ti_ < START: p.append(f"pathway: {t['kind']} Year {t['year']} is before the first term to plan")
            tload = sum(units(c) for c in t["courses"] if not extra_load(c)) + t.get("free", 0)  # p.14: the First-Year Seminar and own-choice units count; only activity and music go on top
            ov = (t["kind"], t["calendar"]) in load_record(plan)[0]  # p.14: up to 5.25 (Fall, Winter) and 1.25 (Spring) with the advisor's approval, only in a term the plan names as needing it
            lim = (1.25 if t["kind"] == "Spring/May" else 5.25) if ov else (1 if t["kind"] == "Spring/May" else 4)
            if tload > lim + 1e-9: p.append(f"pathway: {t['kind']} Year {t['year']} holds {tload:g} units, above {'the most the catalogue allows with the advisor' + chr(39) + 's approval' if ov else 'the normal load'} ({lim:g})")
            for c in t["courses"]:
                if c in seen: p.append(f"pathway: {c} is placed twice")
                seen[c] = ti_
                if c == "FY 101": continue
                if c in ("APHY 201", "BIOL 201", "BIOL 211"): p.append(f"pathway: {c} is an Ivy Tech course but is placed in a Hanover term")
                yrs = [S26] if plan.get("entry_year", 2026) + ti_ // 3 == 2026 else [S25, S26]
                if any(c in y for y in (S25, S26)) and not any(t["kind"] in {nm[k] for k in y.get(c, [])} for y in yrs):
                    p.append(f"pathway: {c} is placed in {t['kind']}, a term it did not run in (Registrar schedule{'' if len(yrs) == 1 else 's'})")
                if "post-licensure" in ((PRE.get(c) or {}).get("text") or "").replace("post- licensure", "post-licensure").lower() and t["year"] != 4:
                    p.append(f"pathway: {c} needs admission to the post-licensure program, so it belongs in Year 4")
                if c.startswith("HFA ") and t["year"] != 4: p.append(f"owner rule: Core HFA course {c} should be in Year 3, or Year 4 when Year 3 is at Ivy Tech; it is in Year {t['year']}")
        p += load_mismatch(pw["terms"], plan)
        for c in seen:
            for g in (PRE.get(c) or {}).get("all_of", []):
                inplan = [o for o in g if o in seen]
                if inplan and all(o in tset for o in g) and not any(seen[o] < seen[c] for o in inplan):
                    p.append(f"pathway: {c} comes before its prerequisite ({', '.join(inplan)})")
        hanover = [c for c in taken if c not in DONE and c not in ("APHY 201", "BIOL 201", "BIOL 211")]
        for c in hanover:
            if c not in seen and c not in pw.get("not_placed", []): p.append(f"pathway: {c} is neither placed in a Hanover term nor listed as not placed")
        for c in pw.get("not_placed", []):
            if c in seen: p.append(f"pathway: {c} is listed as not placed but is placed")
        # an entering student's first Fall holds the First-Year Seminar whenever its half unit is counted (p.28)
        # (Dec 5 2026, ChatGPT review: removing FY 101 while keeping its 0.5 unit in the total was accepted)
        if START == 0 and plan.get("fy_units", 0.5) > 0 and not any(t["kind"] == "Fall" and t["year"] == 1 and "FY 101" in t["courses"] for t in pw["terms"]):
            p.append("pathway: the First-Year Seminar (FY 101) is counted but not in the first Fall")

    # --- term plan ---
    terms = plan.get("terms")
    if terms is None:
        for key in (("two_theses",) if pw and pw.get("terms") else ("two_theses", "load_approval", "load_tuition")):
            if plan.get(key) != []: p.append(f"no timetable: {key} must be empty")
        if not plan.get("no_term_plan") and not plan.get("over_four_years") and not plan.get("no_schedule_fit"): p.append("term plan: missing")
        if pw is not None: check_sections(pw.get("terms") or [])
        return p
    # catalogue p.15: two Senior Thesis courses in one term need the Student Academic Assistance Committee. The plan's record of those
    # terms must match the terms EXACTLY (Dec 6 2026, ChatGPT review: a record with an extra, empty, repeated or non-thesis course used to pass):
    # one record for each term that holds two or more theses, naming exactly those theses and that term, none twice, none for any other
    # term. Student wording is built from these checked fields after this check passes.
    def theses_in(t): return tuple(sorted(c for c in t["courses"] if "senior thesis" in (CAT.get(re.sub(r" \(\d+/\d+\)$", "", c)) or {}).get("title", "").lower()))
    want = sorted((t["kind"], t["calendar"], th) for t in terms for th in [theses_in(t)] if len(th) > 1)
    records = plan.get("two_theses") or []
    if not isinstance(records, list):
        p.append("two theses: records must be a list")
        records = []
    valid = []
    for r in records:
        if (not isinstance(r, dict) or set(r) != {"kind", "calendar", "courses"} or r.get("kind") not in ("Fall", "Winter", "Spring/May")
                or not isinstance(r.get("calendar"), int) or not isinstance(r.get("courses"), list)
                or len(r["courses"]) < 2 or any(not isinstance(c, str) for c in r["courses"]) or len(set(r["courses"])) != len(r["courses"])):
            p.append("two theses: record needs only the checked term and thesis courses")
        else: valid.append(r)
    got = sorted((r["kind"], r["calendar"], tuple(sorted(r["courses"]))) for r in valid)
    for k, cal, th in want:
        if (k, cal, th) not in got: p.append(f"two theses: {', '.join(th)} are both in {k} {cal} and the plan does not say they need the committee's permission (catalogue p.15)")
    for k, cal, th in sorted(set(got)):
        if (k, cal, th) not in want: p.append(f"two theses: the plan says {', '.join(th) or 'no courses'} share {k} {cal}, but that is not what the terms hold (the two or more theses of that term)")
    for k, cal, th in sorted(x for x in set(got) if got.count(x) > 1): p.append(f"two theses: the plan records {', '.join(th)} in {k} {cal} more than once")
    abroad = set(plan.get("study_abroad", []))
    final_year = 3 if plan.get("early_graduation") else 4
    for t in terms:
        ti = (t["year"] - 1) * 3 + ["Fall", "Winter", "Spring/May"].index(t["kind"])
        if ti in abroad and (t["courses"] or t["free"] != (1 if t["kind"] == "Spring/May" else 4)):
            p.append(f"study abroad: {t['kind']} Year {t['year']} must hold only a normal load of approved abroad credit")
        if plan.get("early_graduation") and t["year"] > 3:
            p.append(f"early graduation: {t['kind']} Year {t['year']} is after May {plan['entry_year'] + 3}")
    when, piece_terms = {}, {}
    for c in DONE: when[c] = (-1, {"kind": "done", "year": 0, "calendar": 0, "courses": [], "free": 0})  # earlier than any planned term
    for t in terms:
        if (t["year"] - 1) * 3 + ["Fall", "Winter", "Spring/May"].index(t["kind"]) < START: p.append(f"term plan: {t['kind']} Year {t['year']} is before the first term to plan")
    for i, t in enumerate(terms):
        for c in t["courses"]:
            pm = PIECE.match(c)
            if pm:  # applied lessons / ensembles: n terms of 0.25 unit, one per term, all n present
                base, k, n = pm.group(1), int(pm.group(2)), int(pm.group(3))
                piece_terms.setdefault(base, []).append((k, n, i, t["kind"]))
                continue
            if c in DONE and c not in repeats and when.get(c, (0,))[0] == -1: p.append(f"term plan: {c} is planned again although it is already completed")
            elif c in when and when[c][0] != -1: p.append(f"term plan: {c} placed twice")
            when[c] = (i, t)
    later_times = []  # (course, term index) for the second and later times of a repeated course: checked like any placement
    for base, ps in piece_terms.items():
        n = ps[0][1]
        if base in repeats:
            if n != repeats[base] - dn(base): p.append(f"term plan: {base} is planned {n} times; the program requires it {repeats[base]} times")
        elif base not in PLACEHOLDERS: p.append(f"term plan: {base} is split into terms but is neither an unnamed item nor a course the program requires more than once")
        elif abs(n * 0.25 - PLACEHOLDERS[base]["units"]) > 1e-9: p.append(f"term plan: {base} split into {n} quarter-unit terms but is {PLACEHOLDERS[base]['units']} units")
        if sorted(k for k, _, _, _ in ps) != list(range((dn(base) if base in PLACEHOLDERS else 0) + 1, n + 1)): p.append(f"term plan: {base} pieces missing or repeated")
        if len({i for _, _, i, _ in ps}) != len(ps): p.append(f"term plan: two terms of {base} in the same term")
        if base in PLACEHOLDERS and any(kind == "Spring/May" for _, _, _, kind in ps): p.append(f"term plan: {base} placed in a Spring/May term")
        first_i = min(i for _, _, i, _ in ps)
        if base in when and when[base][0] != -1: p.append(f"term plan: {base} placed twice")
        when[base] = (first_i, terms[first_i])
        if base not in PLACEHOLDERS: later_times += [(base, i) for _, _, i, _ in ps if i != first_i]
    for c, n in repeats.items():
        if c in when and c not in piece_terms and n - dn(c) > 1: p.append(f"term plan: the program requires {c} {n} times; the term plan has it once")
    for c in taken + (["FY 101"] if START == 0 else []):
        if c not in when: p.append(f"term plan: {c} is not placed in any term")
    for c in when:
        if c not in tset and c != "FY 101": p.append(f"term plan: {c} is placed but not in the course list")
    # catalogue (EDU 403): "Course work is done in conjunction with student teaching" -> same term; that 0.5 unit sits on top
    # of the 4-unit student-teaching course (flagged for the Education Department in the plan's notes)
    with_st = set()
    for e in ORDER_RULES["same_term"]:
        part = [o for o in e["with_any"] if o in when]
        if e["course"] in when and part:
            if not any(when[o][0] == when[e["course"]][0] for o in part): p.append(f"same term: {e['course']} is not in the same term as student teaching {part} (catalogue)")
            else: with_st.add(e["course"])
    bst = ORDER_RULES["before_student_teaching"]  # catalogue Decision Point 2: 300-level methods courses before student teaching
    for st in (o for o in bst["student_teaching"] if o in when):
        for c in when:
            if dept(c) == bst["department"] and level(c) == bst["level"] * 100 and when[c][0] >= when[st][0] and c not in DONE:
                p.append(f"order: {c} must be finished before student teaching {st} (catalogue Decision Point 2)")
    # EVEN LOAD (owner rule, Nov 30, 2026; judged as written before the run): Fall/Winter totals, extras and free units included.
    #   E1 Years 2-4: heaviest term minus lightest term at most 1 unit.
    #   E2 Year 1: neither Fall nor Winter is heavier than the heaviest term of Years 2-4 (the first year is never the heaviest).
    #   E3 every "Major Comprehensive Evaluation" in the final Winter term (2026-27 calendar: senior comprehensive exams
    #      February 13 and March 13, both in the Winter term).
    fw = [(t["year"] if "year" in t else None, sum(units(c) for c in t["courses"]) + t["free"], t) for t in terms if t["kind"] != "Spring/May" and (t["year"] - 1) * 3 + (t["kind"] == "Winter") not in abroad]
    if fw:
        later = [x for x in fw if x[0] >= 2]
        lv = [x[1] for x in later]
        if lv and max(lv) - min(lv) > 1 + 1e-9:
            p.append(f"even load: Years 2-4 Fall/Winter terms range from {min(lv):g} to {max(lv):g} units (more than 1 apart)")
        for x in (x for x in fw if x[0] == 1):
            if lv and x[1] - (0.5 if "FY 101" in x[2]["courses"] else 0) > max(lv) + 1e-9:
                p.append(f"even load: Year 1 {x[2]['kind']} has {x[1]:g} units, heavier than any later term ({max(lv):g}) even after allowing the First-Year Seminar")
        lw = max(i for i, t in enumerate(terms) if t["kind"] == "Winter")
        for c, (i, t) in when.items():
            if "Comprehensive Evaluation" in (CAT.get(c) or {}).get("title", "") and i != lw:
                p.append(f"exam: {c} is not in the final Winter term (senior comprehensive exams are in Winter)")
    free_total = 0.0
    # the approval and extra-tuition terms are matched to the plan's record by load_mismatch below
    ap_rec, tu_rec = load_record(plan)
    for i, t in enumerate(terms):
        here = t["courses"]; free = t["free"]; free_total += free
        core_units = sum(units(c) for c in here if not extra_load(c) and c not in with_st)
        all_units = sum(units(c) for c in here)
        if t["kind"] == "Spring/May":
            mlim = 1.25 if (t["kind"], t["calendar"]) in ap_rec else 1  # p.14: up to 1.25 in Spring with the advisor's approval, in a term the plan names; own-choice units count too
            if core_units + free > mlim + 1e-9: p.append(f"load: {t['kind']} {t['calendar']} has {core_units + free:g} units (limit {mlim:g})")
            if core_units + free < 1 - 1e-9: p.append(f"load: {t['kind']} {t['calendar']} is not planned (every May term has 1 unit)")
        else:
            lim, limc = (5.25, 5) if (t["kind"], t["calendar"]) in ap_rec else (4, 4)  # p.14: up to 5.25 with the advisor's approval, only in a term the plan names
            if core_units + free > lim + 1e-9: p.append(f"load: {t['kind']} {t['calendar']} has {core_units + free:g} units (limit {lim:g})")
            if sum(1 for c in here if units(c) >= 1 and not extra_load(c)) > limc: p.append(f"load: {t['kind']} {t['calendar']} has more than {limc} full courses")
            if all_units + free < 3 - 1e-9: p.append(f"load: {t['kind']} {t['calendar']} has {all_units + free:g} units (full time needs 3)")
        if t["kind"] == "Winter" and i + 1 < len(terms) and terms[i + 1]["kind"] == "Spring/May":
            nx = terms[i + 1]
    p += load_mismatch(terms, plan, with_st)
    placed_units = sum(units(c) for t in terms for c in t["courses"]) + sum(done_units(c) for c in DONE) + plan.get("transfer_units", 0) + (plan.get("fy_units", 0.5) if START > 0 else 0)  # every placed time counts; done courses and the First-Year Seminar too
    target = 35 - plan.get("extra_units", 0) + rep_extra
    if (free_total + placed_units) < target - 0.01:
        p.append(f"term plan: courses plus free units add to {free_total + placed_units:g}, less than {target:g}")
    if "FY 101" in when and when["FY 101"][0] != 0: p.append("term plan: First-Year Seminar is not in the first Fall")
    names = {"FALL": "Fall", "WINTER": "Winter", "MAY": "Spring/May"}
    # catalogue line 386: "All majors must, during their senior year, complete a senior culminating experience"
    culm = lambda s_: s_.get("id") == "culminating" or "culminating experience" in (s_.get("label") or "").lower()
    CAPSTONE = {c for sp_, tr_, as_ in [(major_spec, plan.get("track"), m_assign)] + ([(m2_spec, m2.get("track"), m2_assign)] if m2 else []) for s_ in program_slots(sp_, tr_) if culm(s_) for c, sid in as_.items() if sid == s_["id"] and c not in DONE}
    def late_ok(c, D):  # a "by Year D" rule broken only because its window closed before the first planned term, or no term left in it offers the course (and flagged)
        return c in LATE and (start_year > D or closed(c, D))
    def closed(c, D=1):  # no term left in Years 1..D offers the course (2026-27 schedule or stated terms)
        nm = {"FALL": "Fall", "WINTER": "Winter", "MAY": "Spring/May"}
        for i in range(START, 3 * D):
            kind = ("Fall", "Winter", "Spring/May")[i % 3]
            if plan.get("entry_year", 2026) + i // 3 == 2026: ok = kind in {nm[x] for x in S26.get(c, [])}
            else:
                lim = (OFF.get(c) or {}).get("terms")
                ok = kind in {nm[x] for x in lim} if lim else kind != "Spring/May"
            if ok: return False
        return True
    for c, i, t in [(c, i, t) for c, (i, t) in when.items()] + [(c, i, terms[i]) for c, i in later_times]:
        if c == "FY 101" or i < 0: continue
        o = OFF.get(c) or {}
        ay = t["calendar"] if t["kind"] == "Fall" else t["calendar"] - 1
        if ay > 2026 and t["kind"] != "Spring/May":
            for c2 in t["courses"]:
                if c < c2 and opposite_pair(c, c2): p.append(f"offering pattern: {c} and {c2} ran in opposite terms in both schedule years; both are in {t['kind']} {t['calendar']}")
        real = int(re.search(r"\d{3}", c).group()) < 900
        exam = "Comprehensive Evaluation" in (CAT.get(c) or {}).get("title", "")
        if ay == 2026 and real and not (exam and c not in S26):  # owner rule: the final 2026-27 schedule decides the term (an omitted comprehensive exam is dated by the catalogue calendar)
            if t["kind"] not in {names[x] for x in S26.get(c, [])}: p.append(f"term: {c} is in {t['kind']} {t['calendar']} but the final 2026-27 schedule lists it in {S26.get(c) or 'no term'}")
        elif o.get("terms"):
            if t["kind"] not in {names[x] for x in o["terms"]}: p.append(f"term: {c} is in {t['kind']} but the catalogue limits it to {o['terms']} ('{o.get('text', '').strip()}')")
        elif t["kind"] == "Spring/May" and "MAY" not in set(S25.get(c, [])) | set(S26.get(c, [])):
            p.append(f"term: {c} is in Spring/May but the catalogue names no term for it and no schedule shows it in May (planner rule: Fall or Winter)")
        if o.get("parity") and t["kind"] == "Spring/May" and (t["calendar"] % 2 == 0) != (o["parity"] == "even"):
            p.append(f"term: {c} runs only in {o['parity']}-numbered years; placed in {t['calendar']}")
        if o.get("standing") == "senior" and t["year"] < final_year: p.append(f"term: {c} needs senior standing; placed in Year {t['year']}")
        if o.get("standing") == "junior" and t["year"] < 3: p.append(f"term: {c} is open only to juniors and seniors; placed in Year {t['year']}")
        if o.get("by_year") and t["year"] > o["by_year"] and not late_ok(c, o["by_year"]): p.append(f"term: {c} must be taken by Year {o['by_year']} (catalogue: '{o.get('text', '').strip()}'); placed in Year {t['year']}")
        for piece in (PRE.get(c) or {}).get("unparsed", []):
            low = piece.strip().lower()
            perm = bool(re.match(r"^(sophomore|junior|senior)\b.*\bor (instructor )?permission", low))  # standing, or permission instead
            if re.search(r"permission|\bor a\b|\bor above or\b|major", low) and low not in ("senior major status", "senior major standing") and not perm: continue
            for word, yr in (("senior", final_year), ("junior", 3), ("sophomore", 2)):
                if low.startswith(word) and t["year"] < yr and c not in (plan.get("early_standing") or []):  # allowed only as a flagged last resort
                    if perm: p.append(f"term: {c} needs {word} standing or permission, which the plan must flag; placed in Year {t['year']}")
                    else: p.append(f"term: {c} needs {word} standing; placed in Year {t['year']}")
        for g in (PRE.get(c) or {}).get("all_of", []):
            if any(plc.get(o2) for o2 in g): continue
            opts = [o2 for o2 in g if o2 in when]
            conc = {f"{a.upper()} {b}" for a, b in re.findall(r"concurrent enrollment in ([A-Za-z]{2,5}) ?(\d{3})", (PRE.get(c) or {}).get("text", ""), re.I)}
            if opts and not any(when[o2][0] < i or (o2 in conc and when[o2][0] == i) for o2 in opts):
                p.append(f"prerequisite order: {c} ({t['kind']} {t['calendar']}) comes before or with its prerequisite {opts}")
        if c.startswith("HFA ") and c not in m_assign and t["year"] != 3 and not late_ok(c, 3): p.append(f"owner rule: Core HFA course {c} should be in Year 3, is in Year {t['year']}")
        if c in kn and "WL" in kn[c] and level(c) == 100 and t["year"] > 2 and not late_ok(c, 2) and c not in (plan.get("language_late") or []): p.append(f"owner rule: language course {c} should be in Years 1-2, is in Year {t['year']}")
        if c in {e["course"] for e in EXCL["first_year"]} and t["year"] != 1 and not late_ok(c, 1) and not (c in LATE and START < 3 and closed(c) and t["year"] == 2): p.append(f"term: {c} is open only to first-year students; placed in Year {t['year']}")
        if c in NOT_OPEN:
            for y in sorted(NOT_OPEN[c][0]):
                if ((y in when and when[y][0] < i) or y in DONE) and not (y in DONE and c in (plan.get("closed_flagged") or [])): p.append(f"order: {c} comes after {y}, but the catalogue says it is not open to students with credit in {y}")
        if re.match(r"Senior ", (CAT.get(c) or {}).get("title", "")) and t["year"] < final_year: p.append(f"term: {c} ({CAT[c]['title']}) is placed in Year {t['year']}; a Senior course belongs in Year {final_year}")
        if c in CAPSTONE and t["year"] < final_year: p.append(f"term: {c} is the major's senior culminating experience (catalogue: 'during their senior year'); placed in Year {t['year']}")
        if plan.get("math") == "calc" and c in ("MAT 101", "MAT 113"): p.append(f"placement: {c} is planned for a student placed into calculus")
        for e in EXCL["before"]:
            if c == e["first"] and e["then"] in when and when[e["then"]][0] <= i: p.append(f"order: {c} may not be taken after {e['then']} (catalogue)")
        for r_ in ORDER_RULES.get("program_before", []):
            if c in r_["then"] and r_["first"] in when and when[r_["first"]][0] >= i and set(r_["programs"]) & PROGS_IN_PLAN:
                p.append(f"order: {c} must come after {r_['first']} for this program ({r_['catalogue']})")
        for r_ in ORDER_RULES.get("count_before", []):
            if c == r_["course"]:
                for nd in r_["needs"]:
                    k_ = sum(1 for o, w in when.items() if o != c and dept(o) in nd["departments"] and w[0] < i)  # done courses sit at -1
                    if k_ < nd["n"]: p.append(f"prerequisite count: {c} needs {nd['n']} earlier {'/'.join(nd['departments'])} courses, has {k_} ({r_['catalogue'][:50]})")
        if c == "PSY 220" and t["year"] > 2 and not late_ok(c, 2): p.append("term: PSY 220 should be completed before junior year (catalogue)")
        for r_ in ORDER_RULES.get("major_deadlines", []):
            if c in r_["courses"] and ({plan["major_id"]} | ({plan["major2"]["id"]} if plan.get("major2") else set()) | PROGS_IN_PLAN) & set(r_["majors"]) and t["year"] > r_["by_year"] and not late_ok(c, r_["by_year"]):
                p.append(f"term: {c} must be done by the end of Year {r_['by_year']} for this major ({r_['catalogue'][:60]})")
        if c in ("ECO 113", "ECO 114") and t["year"] > 2 and not late_ok(c, 2): p.append(f"term: {c} should be done by the end of Year 2 (catalogue: 'highly recommended by the end of sophomore year')")
        if c == "EDU 221" and t["year"] > 1 and not late_ok(c, 1): p.append("term: EDU 221 (Education gateway) should be in Year 1")
    check_sections(terms)
    return p

if __name__ == "__main__":
    probs = check(json.load(open(sys.argv[1])))
    for x in probs: print(x)
    print("OK" if not probs else f"{len(probs)} problem(s)")
    sys.exit(1 if probs else 0)
