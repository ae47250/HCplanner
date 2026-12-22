"""HCplanner prototype optimizer: fewest units to finish one major + the Hanover Core.

Free courses = 35 - units used (incl. 0.5-unit First-Year Seminar).
Assumptions (switchable, all labelled in output):
  A1 a course may count toward the major AND a Core Knowledge area   (unconfirmed; Registrar)
  A2 a course counts toward at most ONE Knowledge area               (conservative default; --multi-knowledge relaxes it; catalogue silent, ask Registrar)
  A3 Skills (W1,W2,S,CP,QL,HW) overlap with anything                 (catalogue: Skills are met "in conjunction with Knowledge courses or their major requirements")
  A4 no placement/transfer credit: World Language = the first two courses (115, 116) of one language
  A5 in "any N other X courses" slots only full-unit courses count (the catalogue does not say whether
     half- and quarter-unit courses count; ask the department). Courses a requirement names outright count as written.
  A6 a cross-listed course ("Identical to ...", or same number and title in two departments) is one course: it can be taken once, and for the
     "different disciplines" rule it counts as BOTH departments (conservative)
  A8 "any N other X courses" pools skip internships, directed/independent study, special topics,
     senior thesis, research and student teaching (they need permission or a topic decision)
  A7 prerequisites from the catalogue are enforced (scripts/build-prerequisites.py); class standing,
     instructor permission and "a 100-level X course" style pieces are not enforced and are flagged.
     Math placement: --math=basic (default; the catalogue places students who skip the test here),
     --math=precalc or --math=calc.
  Tie-break: when two plans use the same units, prefer courses with no catalogue conflict.
Usage: python3 engine/optimize.py data/2026-27/majors/economics-ba.json
"""
import json, sys, re, pulp, time
from canon_solver import CanonicalHiGHS  # rows in a fixed order: the same plan whatever order the model was built in (DET)
BASELINE = dict(item.split("@") for item in json.loads(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--current-schedule=")), "[]")))

# --- Second look at late 100-level Core courses (Dec 3 2026) -----------------------------------------------------------
# The catalogue (Enrollment in 100-level courses) lets juniors and seniors take 100-level courses only when no 200/300-level
# option is possible. Whether a 100-level Core choice lands in Years 3-4 is known only after the term plan is made, so the
# planner runs once, and if the plan has warnings it tries a few variants: without the preference for free choices that ran in
# both schedule years (--single-year-ok), and asking for fewer 100-level free choices (--fewer-free-100=N: same units, same
# penalties). A variant replaces the plan in hand only if it has the same free units and a lower warning cost (_cost).
if "--inner" not in sys.argv:
    import subprocess, os, shutil, tempfile
    _deadline = time.monotonic() + float(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--budget=")), "45"))
    def _run(extra, pj=None):
        args = [a_ for a_ in sys.argv[1:] if not (pj and a_.startswith("--plan-json="))] + (["--plan-json=" + pj] if pj else [])
        try:  # clock exhaustion returns an error; it never selects a different plan
            return subprocess.run([sys.executable, sys.argv[0]] + args + ["--inner"] + extra, capture_output=True, text=True, timeout=max(.01, _deadline-time.monotonic()))
        except subprocess.TimeoutExpired as e:
            sys.stdout.write((e.stdout or b"").decode() if isinstance(e.stdout, bytes) else (e.stdout or ""))
            sys.stderr.write("HC_SEARCH_LIMIT: term search did not finish within the request budget"); sys.exit(124)
    def _score(r_):  # scored on the notes as written before they are grouped and merged (the inner run sends them on stderr)
        raw = next((l_[9:] for l_ in r_.stderr.split("\n") if l_.startswith("RAWNOTES ")), "")
        out = (r_.stdout.split("\nADVISOR NOTES\n")[0] if raw else r_.stdout) + "\n" + "\n".join(json.loads(raw) if raw else [])  # each note counted once
        late = re.search(r"100-LEVEL IN YEAR 3-4: (.*?)\. The catalogue", out)
        spread = re.search(r"Major and minor units by year: ([\d. /]+);", out)
        years = [float(v) for v in spread.group(1).split(" / ")] if spread else [0]
        free = re.search(r"FREE COURSES = (-?[\d.]+)", out)
        placements = {c.strip(): f"{y}:{k.replace('/May', '')}" for y, k, cs in re.findall(r"^  Year (\d) (\S+) +\d+: (.*?) +[\d.]+ required", out, re.M) for c in cs.split(", ")}
        return {"spread": max(years) - min(years), "changed": sum(placements.get(c) != t for c, t in BASELINE.items()), "late": len(late.group(1).split(", ")) if late else 0, "free": free.group(1) if free else None,
                "plan": bool(re.search(r"^  Year \d ", out, re.M)),
                "worse": [len(re.findall(pat, out)) for pat in (r"TERM ESTIMATE:", r"which is not the expected year", r"OVERLOAD", r"EXTRA TUITION",
                          r"CATALOGUE CONFLICT", r"MORE THAN 35 UNITS", r"check prereq", r"not on the 2025-26 or 2026-27 schedule")]}
    _pj = next((a_.split("=", 1)[1] for a_ in sys.argv if a_.startswith("--plan-json="))  , None)
    def _cost(sc):  # lower is better: schedule and catalogue warnings weigh 3, a late 100-level course or an off-year placement 1
        w = sc["worse"]
        return 3 * (w[0] + sum(w[2:])) + w[1] + sc["late"]
    _r = _run([])
    _s = _score(_r) if _r.returncode == 0 else None
    if _s and _s["plan"] and _s["late"] and _cost(_s) and "--no-second-look" not in sys.argv:  # the free-class count is preserved; course choices, warnings and four-year fit may change
        _first, _best_extra, _tried = _s, [], set()
        def _try(extra):
            global _r, _s, _best_extra
            if tuple(extra) in _tried or len(_tried) >= 4: return False
            _tried.add(tuple(extra))
            _tmp = tempfile.mktemp(suffix=".json") if _pj else None
            _r2 = _run(extra, _tmp)
            _s2 = _score(_r2) if _r2.returncode == 0 else None
            if _s2 and _s2["plan"] and _s2["free"] == _first["free"] and (_s2["spread"] < _s["spread"] or _s2["spread"] == _s["spread"] and _cost(_s2) < _cost(_s)) and _s2["changed"] <= _s["changed"]:
                if _tmp: shutil.move(_tmp, _pj)
                _r, _s, _best_extra = _r2, _s2, extra
            elif _tmp and os.path.exists(_tmp): os.remove(_tmp)
            return _r2.returncode == 0
        _try([f"--fewer-free-100={_s['late']}"])  # first keep the two-year offering preference while removing the late introductory choices
        _try(["--single-year-ok"])  # without the preference for free choices that ran in both schedule years
        _base, _late = [e_ for e_ in _best_extra if e_ == "--single-year-ok"], _s["late"]
        # ask for that many fewer; if that cannot be had, ask for fewer than that; if it can and warnings remain, ask for more
        # Other choices shift too. Four variants at most, with fixed solver-node limits.
        _n, _step, _tries = _late, 0, 0
        while _late and 0 < _n <= _late + 3 and _tries < 4 and _cost(_s) and len(_tried) < 4:  # fixed work count, independent of server load
            _ok = _try(_base + [f"--fewer-free-100={_n}"]); _tries += 1
            if _step == 0: _step = 1 if _ok else -1
            elif (_step == 1) != _ok: break  # going up and it failed, or going down and it worked: done
            _n += _step
        # then other counts, with and without the single-year preference, within the same four-attempt limit (Dec 4 2026:
        # the stepping above missed the plan with no late 100-level course whenever an unrelated change moved its starting point)
        for _b in ([], ["--single-year-ok"]):
            for _n in range(1, _late + 4):
                if _late and _cost(_s) and len(_tried) < 4: _try(_b + [f"--fewer-free-100={_n}"])
    sys.stdout.write(_r.stdout); sys.stderr.write("\n".join(l_ for l_ in _r.stderr.split("\n") if not l_.startswith("RAWNOTES "))); sys.exit(_r.returncode)

CORE = json.load(open("data/2026-27/core-map.json"))["courses"]
CATALOGUE_COURSES = json.load(open("data/2026-27/catalogue-courses.json"))
def _load_major(path, track):
    """A major's requirement lines for one version (track), with the hand additions merged in. Used for both majors."""
    major = json.load(open(path))
    if major.get("tracks"):  # a major with tracks: common slots + the chosen track's slots
        track = track or next(iter(major["tracks"]))
        base = major.get("common") if "common" in major else major.get("slots", [])
        major = {**major, "name": f"{major['name']} - {track}", "slots": base + major["tracks"][track]}
    # hand additions for lines the converter left unmodelled (data/2026-27/major-additions.json): extra slots and unnamed courses
    _ADD = json.load(open("data/2026-27/major-additions.json")).get(major.get("id"), {})
    if _ADD and (not _ADD.get("tracks") or track in _ADD["tracks"]):
        _ok = lambda o: not o.get("tracks") or track in o["tracks"]
        _new = [s_ for s_ in _ADD.get("slots", []) if _ok(s_)]
        _gone = {r for s_ in _new for r in (s_["replaces"] if isinstance(s_.get("replaces"), list) else [s_["replaces"]] if s_.get("replaces") else [])}  # card lines replaced for this track
        major = {**major, **({"max_shared": _ADD["max_shared"]} if "max_shared" in _ADD else {}), "slots": [s_ for s_ in major["slots"] if s_["id"] not in _gone] + _new,
                 "placeholders": [ph for ph in _ADD.get("placeholders", []) if _ok(ph)],
                 "unparsed": [u for u in major.get("unparsed", []) if u.get("groupId") not in _ADD.get("covers", [])],
                 # hand-added notes print in every plan of this major (before Nov 30, 2026 they printed only when the entry also
                 # had "covers", so Secondary Education's PSY 244 and literacy notes never reached a student); track_notes print
                 # only in the named version
                 "approximations": major.get("approximations", [])
                                   + ([{"groupId": (_ADD.get("covers") or [f"{major.get('id')} (hand additions)"])[0], "notes": _ADD["approximations"]}] if _ADD.get("approximations") else [])
                                   + ([{"groupId": f"{major.get('id')} / {track}", "notes": _ADD["track_notes"][track]}] if track in (_ADD.get("track_notes") or {}) else [])}
    return major, track
major, track = _load_major(sys.argv[1], next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--track=")), None))
# a line left unmodelled for the major as a whole is met in a version that models it (Elementary Education's minor line is
# replaced by the Teaching Diverse Learners courses in those versions): drop it when this version has a slot from that line
major = {**major, "unparsed": [u for u in major.get("unparsed", []) if not any(s_.get("source") == u.get("groupId") for s_ in major["slots"])]}
# A SECOND MAJOR (Dec 3 2026): --major2=<spec file> [--track2=<version>]. Catalogue, Completing Multiple Programs (p.12): up
# to two Bachelor of Arts majors, each with at least 7 courses used for no other program; Academic Majors (p.8): a culminating
# experience in each. It is planned like a minor (its lines are met from the same course list) with 7 unique courses in
# place of 3 and none of the minor-only rules. BS majors are not accepted (p.8 bars them; Registrar question 22).
_M2P = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--major2=")), None)
MAJOR2 = None
if _M2P:
    MAJOR2, _track2 = _load_major(_M2P, next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--track2=")), None))
    MAJOR2 = {**MAJOR2, "is_major": True, "track": _track2,
              "unparsed": [u for u in MAJOR2.get("unparsed", []) if not any(s_.get("source") == u.get("groupId") for s_ in MAJOR2["slots"])]}
    assert MAJOR2.get("id") != major.get("id"), "the same major twice"
    _DM = json.load(open("data/2026-27/double-majors.json"))
    assert str(major.get("id")).endswith("-ba") and str(MAJOR2.get("id")).endswith("-ba"), "two majors: both must be Bachelor of Arts majors"
    assert not any(set(b["majors"]) == {major["id"], MAJOR2["id"]} for b in _DM["barred_pairs"]), "two majors: Biochemistry cannot be combined with Chemistry or Biology (p.65)"
    assert not any({b_["major"], b_["with"]} == {major.get("id"), MAJOR2.get("id")} and b_["track"] in (track, _track2) for b_ in _DM["barred_tracks"]), "two majors: the catalogue does not allow this pair"
METHODS = None  # Secondary Education: the 33X methods course that goes with the second (teaching content) major
if MAJOR2 and "education-secondary-ba" in (major.get("id"), MAJOR2.get("id")):
    _other = MAJOR2.get("id") if major.get("id") == "education-secondary-ba" else major.get("id")
    METHODS = next((c for c, ms_ in _DM["secondary_methods"].items() if _other in ms_), None)
    for prog in (major, MAJOR2):
        if prog["id"] == _other and _DM["secondary_required"].get(_other): prog["slots"].append({"id": "teaching-required", "type": "all", "courses": _DM["secondary_required"][_other], "label": "Teaching certification", "source": _DM["secondary_required_source"]})
    if METHODS:
        _fix = lambda sl: [{**s_, "courses": [METHODS]} if set(_DM["secondary_methods"]) <= set(s_.get("courses") or []) else s_ for s_ in sl]
        major = {**major, "slots": _fix(major["slots"])}; MAJOR2 = {**MAJOR2, "slots": _fix(MAJOR2["slots"])}
def _waived(u):  # lines of one major that the other program meets: the catalogue waives Elementary Education's minor for a
    t = u.get("text", "").lower()  # second major (p.93), and Secondary Education's paired content major is the second major
    return (t.startswith("minor") and (MAJOR2 or any(a.startswith("--minor=") for a in sys.argv))) or (t.startswith("paired content major") and MAJOR2)
major = {**major, "unparsed": [u for u in major.get("unparsed", []) if not _waived(u)]}
# A minor the major requires and the student has not chosen (Elementary Education, catalogue p.93: "Minor in an additional
# approved liberal arts area is also required (5-6 courses depending on area selected)"): the plan holds 5 places for it
# (the smallest minor), so the free-course figure is not too high (Dec 4 2026: K-6 licensure showed 5 free classes and no minor)
MINOR_TO_CHOOSE = next((u for u in major["unparsed"] if u.get("text", "").lower().startswith("minor")), None)
if MINOR_TO_CHOOSE:
    major = {**major, "unparsed": [u for u in major["unparsed"] if u is not MINOR_TO_CHOOSE],
             "placeholders": major.get("placeholders", []) + [{"dept": "MINOR", "label": "one course of the minor you choose (5-6 courses)", "short": "Minor course", "units": 1.0, "minor_to_choose": True}] * 5}
if MAJOR2: MAJOR2 = {**MAJOR2, "unparsed": [u for u in MAJOR2["unparsed"] if not (u.get("text", "").lower().startswith(("minor", "paired content major")))]}
A1 = "--no-major-knowledge-overlap" not in sys.argv
A2 = "--multi-knowledge" not in sys.argv  # default: one Knowledge area per course; --multi-knowledge lets one course fill two (e.g. LA and HS)
MATH = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--math=")), "basic")  # basic | precalc | calc
assert MATH in ("basic", "precalc", "calc")
PLACEMENT_OK = {"placement:precalc": MATH in ("precalc", "calc"), "placement:calc": MATH == "calc"}
PREREQ = json.load(open("data/2026-27/prerequisites.json"))
for code, o in json.load(open("data/2026-27/prerequisite-overrides.json")).items():
    if code.startswith("_"): continue
    for g in PREREQ[code]["all_of"]:
        if o["add_option_to_group_containing"] in g and o["option"] not in g:
            g.append(o["option"])

# catalogue: PHY 408 and 409 are each "a two-semester equivalent of 471" - the two halves of one thesis, so 409 follows 408
PREREQ.setdefault("PHY 409", {"text": "PHY 408 (two-semester thesis)", "all_of": [["PHY 408"]], "unparsed": [], "assumed": ["PHY 408 and PHY 409 are the two halves of a two-semester thesis (catalogue: 'a two-semester equivalent of 471'), so 409 is planned in a later term than 408."]})
# catalogue p.109: ENV 408 and 409 (0.50 unit each) are one senior thesis, each "combined with" the other -> 409 follows 408
PREREQ.setdefault("ENV 409", {"text": "ENV 408 (two-term thesis)", "all_of": [["ENV 408"]], "unparsed": [], "assumed": ["ENV 408 and ENV 409 are the two halves of one senior thesis (catalogue: each 'combined with' the other), so 409 is planned in a later term than 408."]})
# A STUDENT WHO HAS ALREADY STARTED (Dec 1 2026; EconPlanner's standing / completed / taking-now inputs):
#   --done=ECO 113,MAT 121   courses completed or in progress before the next term to plan, as Hanover codes (AP, dual and
#                            transfer credit as the Hanover course it was accepted as; the Registrar decides those)
#   --transfer-units=2       other accepted credit with no Hanover course number (counts toward the 35 only)
#   --start=2:Fall           the next term to plan (Year 1-4 of the entry year; Fall, Winter or Spring)
_DONE_RAW = [c.strip().upper() for a in sys.argv if a.startswith("--done=") for c in a.split("=", 1)[1].split(",") if c.strip() and c.strip().upper() != "FY 101"]
DONE = sorted(set(_DONE_RAW))  # the First-Year Seminar is handled by the start term
DONE_TIMES = {c: _DONE_RAW.count(c) for c in DONE}  # a course the program requires several times (Theatre Laboratory) may be listed once per time done
DONE_SET = set(DONE)
CREDIT = [r for r in json.load(open("data/2026-27/credit-implications.json")) if r["course"] in DONE_SET and r["implies"] not in DONE_SET]
IMPLIED = {r["implies"]: r["course"] for r in CREDIT}
PLACEMENT_OK.update({c: True for c in IMPLIED})
TRANSFER = float(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--transfer-units=")), 0) or 0)
# transfer credit accepted for a Core area: one code per unit (e.g. HS,HS,SM,W1); it fills that area and counts toward the 35
TCORE = [a for a_ in sys.argv if a_.startswith("--transfer-core=") for a in a_.split("=", 1)[1].split(",") if a]
from collections import Counter as _Counter
TC = _Counter(TCORE)
TRANSFER += len(TCORE)
# completed courses taken elsewhere (for the catalogue rule: at least half of a major's or minor's courses at Hanover)
T_TIMES = _Counter(c.strip().upper() for a_ in sys.argv if a_.startswith("--transfer-courses=") for c in a_.split("=", 1)[1].split(",") if c.strip())  # times each was listed
TCOURSES = set(T_TIMES)
HSTART = int(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--hanover-start=")), 0) or 0)  # fall of first Hanover term
HSTART_TERM = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--hanover-start-term=")), "Fall")
_st = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--start=")), "1:Fall")
START = (int(_st.split(":")[0]) - 1) * 3 + {"Fall": 0, "Winter": 1, "Spring": 2, "Spring/May": 2}[_st.split(":")[1]]  # term index 0-11
# catalogue p.28: the First-Year Seminar is waived for a transfer student with a full-time college term elsewhere (C- or above),
# so a transfer student starting after Year 1 Fall earns no seminar half-unit (Dec 5 2026, ChatGPT review: counted 0.5 anyway)
# Dec 11 2026 fix: the waiver was keyed on "has any transfer_units/transfer_courses", which also fires for a native (non-transfer)
# student who simply has AP or dual-enrollment credit from high school, wrongly waiving a seminar they actually sat and paid for
# (found running a real continuing student's plan). hanover_start > entry_year is the real transfer signal: it means the student's
# first year of college was somewhere other than Hanover. HSTART is 0 (its "not passed" default) for every student whose Hanover
# start equals their entry year, i.e. every non-transfer student, so this is also false for them.
_FY_ENTRY = int(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--entry-year=")), 2026))
FY_U = 0.0 if START > 0 and (HSTART > _FY_ENTRY or HSTART == _FY_ENTRY and HSTART_TERM == "Winter") else 0.5
# minors (up to two): --minor=data/2026-27/minors/<id>.json
MINOR_PATHS = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--minor=")]
MINORS = [json.load(open(p_)) for p_ in MINOR_PATHS]
N_MINORS = len(MINORS)  # the real minors; a second major is added after them and shares their machinery
if MAJOR2: MINORS.append(MAJOR2); MINOR_PATHS.append(_M2P)
def _kind(mn): return "major" if mn.get("is_major") else "minor"
# an optional certificate (Social Justice Leadership): --certificate=data/2026-27/certificates/<id>.json. It is not a minor:
# the catalogue's minor rules (3 courses of its own, overlap limits, at most two minors) do not apply to it
CERT_PATH = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--certificate=")), None)
CERT = json.load(open(CERT_PATH)) if CERT_PATH else None
# placeholders: courses a program requires but does not name ("three others drawn from the list below"); each becomes
# an item like "INS 901" so it is counted in the units and shown in the term plan
PH = {}
for prog in [major] + MINORS:
    for i_, ph in enumerate(prog.get("placeholders", [])):
        code_ = f"{ph['dept']} {901 + sum(1 for c_ in PH if c_.startswith(ph['dept'] + ' '))}"
        PH[code_] = {**ph, "program": "you choose" if ph.get("minor_to_choose") else prog["id"]}
UNIT_FIX = {k: v["units"] for k, v in json.load(open("data/2026-27/unit-overrides.json")).items() if not k.startswith("_")}
def units(c):
    if c in PH: return PH[c]["units"]
    if c in UNIT_FIX: return UNIT_FIX[c]  # exam units worked out from the program's stated total (unit-overrides.json)
    u = (CORE.get(c) or {}).get("units") or CATALOGUE_COURSES.get(c, {}).get("units")
    return u if u else 1.0
CROSS = [p["courses"] for p in json.load(open("data/2026-27/cross-listed.json"))]  # one course, two codes
TWIN = {}
for a, b in CROSS:
    TWIN.setdefault(a, set()).add(b); TWIN.setdefault(b, set()).add(a)
def completed_code(c): return next((d for d in DONE if d in TWIN.get(c, ())), c) if c not in DONE_SET else c
for _a, _b in CROSS:  # the catalogue prints a cross-listed course's prerequisite under one code only; both codes share it
    for _x, _y in ((_a, _b), (_b, _a)):
        if _x not in PREREQ and _y in PREREQ: PREREQ[_x] = PREREQ[_y]
def dept(c): return c.split()[0]
def depts(c): return {dept(c)} | {dept(t) for t in TWIN.get(c, ())}  # a cross-listed course belongs to both
def level(c): return int(re.match(r"\d", c.split()[1]).group()) * 100

# course universe: every Core-tagged course + every course a major slot can use
universe = set(CORE) | set(CATALOGUE_COURSES) | set(PH)  # any course may be needed as a prerequisite
ALL_SLOTS = major["slots"] + [s_ for mn in MINORS for s_ in mn["slots"]] + (CERT["slots"] if CERT else [])
for s in ALL_SLOTS:
    if s.get("courses"): s["courses"] = list(dict.fromkeys(completed_code(IMPLIED.get(c, c)) for c in s["courses"]))
    if s.get("groups"): s["groups"] = [[[completed_code(IMPLIED.get(c, c)) for c in term] for term in g] for g in s["groups"]]
    universe |= set(s.get("courses", []))
    universe |= set(s.get("include", []))
    for g in s.get("groups", []):
        universe |= {c for term in g for c in term}
universe.discard("FY 101")  # FY 101 is planned outside the model (first term, 0.5 unit); its catalogue entry is read since the page-break fix
universe = sorted(universe)
def vid(c): return re.sub(r"\W", "_", c)  # a variable is named by its course code, never its position in the course list (DET)
PATHWAY = json.load(open("data/2026-27/pathways.json")).get(major.get("id"))  # a program partly at another school (Nursing 1+2+1)
_AWAY = set(PATHWAY["away_courses"]) if PATHWAY else set()  # courses taken at the other school: not on Hanover's schedule
_unknown = [c for c in DONE if c not in set(universe)]
if _unknown:  # not in this catalogue: an older Hanover course, or a typo. Counted as 1 unit toward the 35 only, with a note
    DONE = [c for c in DONE if c not in _unknown]; DONE_SET = set(DONE)
    for c in _unknown: DONE_TIMES.pop(c, None)
    TRANSFER += len(_unknown)
areas = lambda c: (CORE.get(c) or {}).get("areas", [])

P = pulp.LpProblem("hcplanner", pulp.LpMinimize)
x = {c: pulp.LpVariable(f"x_{vid(c)}", cat="Binary") for c in universe}
for c in {c for r in CREDIT for c in r["skip_courses"]} - DONE_SET: P += x[c] == 0
for _force in (a.split("=", 1)[1] for a in sys.argv if a.startswith("--force-course=")): P += x[_force] == 1
for _exclude in (a.split("=", 1)[1] for a in sys.argv if a.startswith("--exclude-course=")): P += x[_exclude] == 0
def conflicted(c): return bool((CORE.get(c) or {}).get("catalogue_conflict"))
P += pulp.lpSum(units(c) * x[c] for c in universe) + 0.001 * pulp.lpSum(x[c] for c in universe if conflicted(c))
for c in PH: P += x[c] == 1  # placeholders are required units
for c in DONE_SET:
    if c in x: P += x[c] == 1  # already completed: part of the plan, used wherever it counts

# rarely offered courses ("on demand", "every third year", "trial basis") are never chosen unless a major slot names them
OFFER = json.load(open("data/2026-27/offerings.json"))
_named_all = {c for t in ALL_SLOTS for c in (t.get("courses") or [])}
_named_all |= {c for t in ALL_SLOTS for c in t.get("include", [])}
_named_all |= {c for t in ALL_SLOTS if t["type"] == "choose_group" for g in t["groups"] for term in g for c in term}
for c in universe:
    if (OFFER.get(c) or {}).get("pattern") == "rare" and c not in _named_all:
        if c not in DONE_SET: P += x[c] == 0  # a course already taken stays in the plan

# courses a student cannot simply sign up for (instructor's permission, taught abroad or off campus, travel, done in another
# language; data/2026-27/restricted-courses.json, built from the catalogue) are never chosen unless a major slot names them
# or comes from their department
GENERIC_CHOICE = re.compile(r"directed study|internship|special topics|senior thesis|independent study|practicum|student teaching|tutorial", re.I)
_RJ = json.load(open("data/2026-27/restricted-courses.json"))
RESTRICTED = {c for c in _RJ if not c.startswith("_")}
OFFCAMPUS = {c for c in RESTRICTED if set(_RJ[c]["why"]) & {"off_campus", "travel"}}
_major_depts = {d for t in ALL_SLOTS for d in (t.get("departments") or ([t["department"]] if t.get("department") else []))}
for c in universe:  # a course in a department the major draws from stays allowed (a German major takes courses taught in German)
    if c in RESTRICTED and c not in _named_all and dept(c) not in _major_depts:
        if c not in DONE_SET: P += x[c] == 0  # a course already taken stays in the plan
# courses limited to students in a given major or minor (data/2026-27/majors-only.json)
_ONLY = {k: v for k, v in json.load(open("data/2026-27/majors-only.json")).items() if not k.startswith("_")}
_mine = {major.get("id")} | {mn.get("id") for mn in MINORS}
_forced = {a.split("=", 1)[1] for a in sys.argv if a.startswith("--force-course=")}
for c, v in _ONLY.items():
    if c in x and not (_mine & set(v["programs"])):
        if c not in DONE_SET and c not in _forced: P += x[c] == 0  # an already taken or explicitly chosen course stays in the plan
# tie-break: among courses that cost the same, prefer lower-level ones for the Core and other open choices
# (a first-year student is better served by a 100-level Core course than a 300-level one; tiny weight, never changes the units used)
P.setObjective(P.objective + 0.0002 * pulp.lpSum((level(c) // 100 - 1) * x[c] for c in universe if c not in _named_all and c not in PH))
# a student planning from Year 2 or later will take most remaining Core courses as a junior or senior: the catalogue (Enrollment in 100-level courses, PDF p.15)
# lets juniors and seniors take 100-level courses only when no 200/300-level option is possible, so for a free choice
# (a Core area, not a course a program names) prefer a 200/300-level option of the same cost
if START >= 3 or MINORS:  # combinations need early room for all programs; equally costly 200-level Core choices can also start in Year 1
    P.setObjective(P.objective + 0.004 * pulp.lpSum(x[c] for c in universe if c not in _named_all and c not in PH and c not in DONE_SET and level(c) < 200 and c != "FY 101"))
# keep_open (up to three programs the student wants to keep open): among plans with the same units, prefer Core and own-choice
# courses those programs also name. 0.005 a course: even twenty such courses (0.1) stay below the smallest unit step (0.25).
def _named(prog):  # course -> the program's versions (tracks) that name it; an empty set: every version
    out, tr_ = {}, prog.get("tracks") or {}
    for t_, sls in [(None, prog.get("common") or prog.get("slots") or [])] + list(tr_.items()):
        for sl in sls:
            for c in (sl.get("courses") or []) + [c for g in sl.get("groups", []) for o in g for c in o]:
                out[c] = set() if t_ is None or out.get(c) == set() else out.get(c, set()) | {t_}
    return {c: (set() if len(v) == len(tr_) else v) for c, v in out.items()}
KEEP = [(p_, _named(p_)) for p_ in (json.load(open(a.split("=", 1)[1])) for a in sys.argv if a.startswith("--keep-open="))]
# tie-break: a course a program names but that is restricted, or missing from the 2026-27 catalogue, is used only when no
# same-cost alternative exists (e.g. a Film Studies minor prefers a course taught in English over FRE 312)
P.setObjective(P.objective + 0.0005 * pulp.lpSum(x[c] for c in universe if c in _named_all and (c in RESTRICTED or (c not in CATALOGUE_COURSES and c not in PH))))
# tie-break: prefer an option open to everyone over one with a permission, GPA or admission condition (e.g. BUSN 329 over BUSN 357)
_COND = re.compile(r"permission|gpa|admission|admitted|consent|approval|scholar", re.I)
P.setObjective(P.objective + 0.0003 * pulp.lpSum(x[c] for c in universe if any(_COND.search(u_) for u_ in (PREREQ.get(c) or {}).get("unparsed", []))))
# a course that is a prerequisite of one already completed (MAT 113 after MAT 121) is planned only if nothing else will do
BELOW_DONE = {o: c for c in DONE_SET for g in (PREREQ.get(c) or {}).get("all_of", []) for o in g if isinstance(o, str) and o in x and o not in DONE_SET}
P.setObjective(P.objective + 0.002 * pulp.lpSum(x[o] for o in BELOW_DONE))
# a student placed into calculus does not take precalculus or basic math (MAT 113 is "a review of the precalculus topics"; MAT 101
# is "not open to students with prior credit in MAT113 or MAT121"). Tie-break above the others; it never changes the units used.
# Found Dec 1 2026: an Economics student placed into calculus got MAT 113 and MAT 121 in the same term.
# a student who has started: avoid a first-year-only course (it can only be planned LATE) when another course fills the same need
# (found Dec 2 2026: Engineering student from Winter 2027 got BIO 161 for a science elective although CHE 185 and others fit)
# a course the catalogue says is "not open to students with credit in" a course already done: used only when nothing else fills
# its place (weighted near one unit), and then flagged CATALOGUE CONFLICT (found Dec 2 2026: PHY 161 done, PHY 162 planned)
_NOT_OPEN = {c: set(r["not_after"]) for c, r in json.load(open("data/2026-27/not-open.json"))["rules"].items()}
CLOSED = {c for c in universe if c in _NOT_OPEN and _NOT_OPEN[c] & DONE_SET and c not in DONE_SET}
P.setObjective(P.objective + 0.9 * pulp.lpSum(x[c] for c in CLOSED))
if START >= 1:
    _FYO = {e["course"] for e in json.load(open("data/2026-27/exclusions.json"))["first_year"]}
    P.setObjective(P.objective + 0.003 * pulp.lpSum(x[c] for c in _FYO if c in x and c not in DONE_SET))
if MATH == "calc":
    P.setObjective(P.objective + 0.003 * pulp.lpSum(x[c] for c in ("MAT 101", "MAT 113") if c in x and c not in DONE_SET))
# keep_open bonus (above): never for a course that would bring a warning (a 100-level course for a junior or senior, a restricted,
# closed, first-year-only or permission course, or one below a course already done)
_quiet = lambda c: not (START >= 3 and level(c) < 200) and c not in RESTRICTED and c not in BELOW_DONE and c not in CLOSED and not (START >= 1 and c in _FYO) and not any(_COND.search(u_) for u_ in (PREREQ.get(c) or {}).get("unparsed", []))
if KEEP: P.setObjective(P.objective - 0.005 * pulp.lpSum(x[c] for c in universe if c not in _named_all and _quiet(c) and any(c in n_ for _, n_ in KEEP)))

# BIO 161 is "For prospective pre-health-profession students and natural science majors" (catalogue p.66): it is not
# picked to fill a Core area unless a program names it; it can still be taken as a prerequisite (e.g. for BIO 221)
MAJORS_ONLY = {"BIO 161"} - _named_all - DONE_SET

# special topics, directed study, internships and similar courses need a topic or a placement: never chosen unless a program names them
for c in universe:
    if c not in _named_all and c not in PH and GENERIC_CHOICE.search((CATALOGUE_COURSES.get(c) or CORE.get(c) or {}).get("title") or ""):
        if c not in DONE_SET: P += x[c] == 0  # a course already taken stays in the plan

# a course that appears in a Core list but has no 2026-27 catalogue entry cannot be shown to be offered: never chosen unless a major slot names it
NODESC = {c for c, v in CORE.items() if not v.get("has_2026_27_description") and c not in CATALOGUE_COURSES}
NOMAJOR = json.load(open("data/2026-27/not-for-major.json"))  # "Does not count toward the major": never used to fill an open department slot
for c in universe:
    if c in NODESC and c not in _named_all:
        if c not in DONE_SET: P += x[c] == 0  # a course already taken stays in the plan

# --- Low math placement: no math-heavy free choices (owner decisions, Dec 3 2026) ---------------------------------------
# For a student placed below calculus (--math=basic or precalc) who has not finished MAT 121 or a higher Math course:
#   * a Math, Computer Science, Physics or Data Science course, a course with a calculus prerequisite, a statistics course
#     (PSY 217, PSY 220, ECO 257, SOC 320) or Formal Logic (PHI 321) is not picked as a free Core choice, even when that costs
#     a unit (penalty 5, more than any course); courses a program names, courses in a department a program draws from, and
#     the prerequisites of those are never removed;
#   * where a program offers a choice, the lighter option is preferred at the same cost (0.01, or 0.02 for calculus and
#     courses built on it; above every other tie-break).
_STATS_LOGIC = {"PSY 217", "PSY 220", "ECO 257", "SOC 320", "PHI 321"}
def _matnum(c): return int(re.search(r"\d{3}", c).group()) if c.startswith("MAT ") and re.search(r"\d{3}", c) else 0
LOWMATH = MATH in ("basic", "precalc") and not any(_matnum(c) >= 121 for c in DONE_SET)
HEAVY_FREE = []
if LOWMATH:
    def _needs_calc(c):  # a prerequisite that only calculus (or a course above it) meets; "MAT 101 or MAT 121" is not one
        return any(g and all(_matnum(o) >= 121 or o == "placement:calc" for o in g) for g in (PREREQ.get(c) or {}).get("all_of", []))
    def _calc(c):  # calculus itself or anything built on it: the heaviest kind (MAT 122 is heavier than MAT 217 or DSCI 110)
        return _matnum(c) >= 121 and c != "MAT 217" or _needs_calc(c)
    def _heavy(c):
        return dept(c) in ("MAT", "CS", "PHY", "DSCI") or c in _STATS_LOGIC or _needs_calc(c)
    _need = {c for c in universe if c in _named_all or c in PH or dept(c) in _major_depts}
    _stack = list(_need)
    while _stack:  # every course that could be a prerequisite of a program course
        for g in (PREREQ.get(_stack.pop()) or {}).get("all_of", []):
            for o in g:
                if o in x and o not in _need: _need.add(o); _stack.append(o)
    # Chemistry is avoided as a free pick too (owner decision, Dec 3 2026: lighter lab sciences meet the same Core area);
    # it is not ranked as heavier among a program's own choices.
    HEAVY_FREE = [c for c in universe if (_heavy(c) or dept(c) == "CHE") and c not in _need and c not in DONE_SET]
    P.setObjective(P.objective + 5 * pulp.lpSum(x[c] for c in HEAVY_FREE)
                   + 0.01 * pulp.lpSum((2 if _calc(c) else 1) * x[c] for c in universe if _heavy(c) and c in _need and c not in DONE_SET and c not in PH))

# --- prerequisites (A7) ---------------------------------------------------------
for c in universe:
    if c in DONE_SET: continue  # already taken: its prerequisites are history (a missing one is flagged in the notes)
    for group in (PREREQ.get(c) or {}).get("all_of", []):
        if any(PLACEMENT_OK.get(o) for o in group):
            continue  # the student's math placement satisfies this group
        opts = [o for o in group if o in x]
        P += x[c] <= pulp.lpSum(x[o] for o in opts)  # no options available -> course cannot be taken

# --- program requirement slots (major, then each minor) ---------------------------------------
GENERIC_TITLE = re.compile(r"directed study|internship|special topics|senior thesis|independent study|research|practicum|student teaching|tutorial", re.I)  # "topics in" removed Dec 2 2026: CLA 224, 345, 353, CS 320, HIS 353 are regular courses
gy = {}
SLOT_REPEATS = {}
DROPPED = []  # courses left out of a choice because a real, on-campus alternative exists
def build_slots(slots, tag):
    """One binary per (course, slot): the course counts toward that requirement line. Returns {(course, slot id): var}."""
    global P
    m = {}
    named = {c for t in slots if not t.get("pool_only") for c in (t.get("courses") or [])}
    named |= {c for t in slots if t["type"] == "choose_group" for g in t["groups"] for term in g for c in term}
    for s in slots:
        if s["type"] == "choose_group":  # "choose one pair / sequence": all terms of ONE group
            ys = [pulp.LpVariable(f"y_{tag}_{s['id']}_{i}", cat="Binary") for i in range(len(s["groups"]))]
            P += pulp.lpSum(ys) == 1
            for g, y in zip(s["groups"], ys):
                for term in g:
                    for c in term:
                        if (c, s["id"]) not in m:
                            m[(c, s["id"])] = pulp.LpVariable(f"m_{tag}_{s['id']}_{vid(c)}", cat="Binary")
                            P += m[(c, s["id"])] <= x[c]
                    P += pulp.lpSum(m[(c, s["id"])] for c in term) >= y
            continue
        if "departments" in s or "department" in s:
            ds = s.get("departments") or [s["department"]]
            pool = [c for c in universe if dept(c) in ds and c not in PH]
            # A course another line names may fill an "any N other" pool when that line does not use it: each course still fills
            # one line only. Before Dec 2 2026 named courses were always left out, so a student with three area and three topics
            # Anthropology courses was told to take two more (blind slot review). An owner rule that keeps a course out of a pool
            # is written as that slot's "exclude" (Economics: ECO 257 statistics only, ECO 321 finance only).
            pool = [c for c in pool if (not s.get("exclude_named") or c not in named) and (units(c) >= 1 or c in {"COM 049", "COM 101"} and re.search(r"\bunits?\b", s.get("label", ""), re.I))  # A5, A8
                    and not GENERIC_TITLE.search((CATALOGUE_COURSES.get(c) or {}).get("title") or "")
                    and c not in NOMAJOR and c not in s.get("exclude", []) and level(c) >= s.get("min_each_level", 0)
                    and (c not in _ONLY or bool(_mine & set(_ONLY[c]["programs"])))
                    and dept(c) not in (s.get("exclude_departments_for_majors") or {}).get(major.get("id"), [])
                    and dept(c) not in ((s.get("exclude_departments_for_majors") or {}).get(MAJOR2.get("id"), []) if MAJOR2 else [])
                    and (s.get("only_level") is None or level(c) == s["only_level"])
                    and (CATALOGUE_COURSES.get(c) or CORE.get(c))]
            pool = list(dict.fromkeys(pool + [c for c in s.get("include", []) if c in universe]))
        else:
            pool = list(s["courses"])
        if s["type"] != "all":  # level filters apply to list slots too ("one 300-level course from the list")
            pool = [c for c in pool if level(c) >= s.get("min_each_level", 0) and (s.get("only_level") is None or level(c) == s["only_level"])]
            # a course with no 2026-27 catalogue entry, or one taught off campus / with travel, is used only when the line
            # cannot be met without it
            # ("does not count toward the major" notes are not used here: a list that names the course outright wins, e.g.
            # MAT 217's note means the Mathematics major only; rulings.md 2026-11-21)
            # (never a course the student has done: it counts where the program names it; nor a course the program takes at
            # its partner school: Dec 4 2026, a returning Nursing student's APHY 201 was ignored and KIP 230 planned)
            hard = [c for c in pool if ((c not in CATALOGUE_COURSES and c not in PH) or c in OFFCAMPUS) and c not in DONE_SET and c not in _AWAY]
            if hard and len(pool) - len(hard) >= s.get("n", 1) and "--keep-hard" not in sys.argv:
                pool = [c for c in pool if c not in hard]
                DROPPED.extend(hard)
        for c in pool:
            m[(c, s["id"])] = pulp.LpVariable(f"m_{tag}_{s['id']}_{vid(c)}", cat="Binary")
            P += m[(c, s["id"])] <= x[c]
        need = len(pool) if s["type"] == "all" else s["n"]
        if s["type"] == "choose" and re.search(r"\bunits?\b", s.get("label", ""), re.I):
            # the catalogue counts this line in units ("four units from ..."), so a 0.25-unit course is a quarter of one
            extra = {c: pulp.LpVariable(f"repeat_{tag}_{s['id']}_{i}", lowBound=0, upBound=cap-1, cat="Integer") for i, (c, cap) in enumerate(s.get("repeat_max", {}).items()) if c in pool}
            for c, v in extra.items(): P += v <= (s["repeat_max"][c] - 1) * m[(c, s["id"])]
            SLOT_REPEATS.update({(tag, s["id"], c): v for c, v in extra.items()})
            P += pulp.lpSum(units(c) * (min(DONE_TIMES.get(c, 1), 4 if c == "COM 049" else 2) if c in ("COM 049", "COM 101") else 1) * m[(c, s["id"])] for c in pool) + pulp.lpSum(units(c) * v for c, v in extra.items()) >= need
        elif s["type"] == "choose":  # exactly n courses count toward a "choose n" line (extra courses are not labelled as filling it)
            P += pulp.lpSum(m[(c, s["id"])] for c in pool) == need
        else:
            P += pulp.lpSum(m[(c, s["id"])] for c in pool) >= need
        if s.get("min_outside_department"):
            o = s["min_outside_department"]
            P += pulp.lpSum(m[(c, s["id"])] for c in pool if dept(c) != o["department"]) >= o["n"]
        if s.get("max_100_level") is not None:
            P += pulp.lpSum(m[(c, s["id"])] for c in pool if level(c) == 100) <= s["max_100_level"]
        for ml in s.get("min_at_level", []):  # at least n courses at level L or above
            # "with": also count courses filling these other lines ("four of the six elective units", Engineering Science)
            _with = [v for (c, sid), v in m.items() if sid in ml.get("with", []) and level(c) >= ml["level"]]
            P += pulp.lpSum(m[(c, s["id"])] for c in pool if level(c) >= ml["level"]) + pulp.lpSum(_with) >= ml["n"]
        for ml in s.get("min_at_exact_level", []):  # at least n courses at exactly level L ("two at the 200 level")
            P += pulp.lpSum(m[(c, s["id"])] for c in pool if level(c) == ml["level"]) >= ml["n"]
        if s.get("max_per_department"):  # "no more than two of which can be from the same department"
            for d_ in {dept(c) for c in pool}:
                P += pulp.lpSum(m[(c, s["id"])] for c in pool if dept(c) == d_) <= s["max_per_department"]
        if s.get("min_departments"):  # "in three different disciplines"
            dz = {d_: pulp.LpVariable(f"dz_{tag}_{s['id']}_{d_}", cat="Binary") for d_ in {dept(c) for c in pool}}
            for d_, z_ in dz.items():
                P += z_ <= pulp.lpSum(m[(c, s["id"])] for c in pool if dept(c) == d_)
            P += pulp.lpSum(dz.values()) >= s["min_departments"]
        if s.get("max_from"):  # "Either 243 or 220 (not both)"
            P += pulp.lpSum(m[(c, s["id"])] for c in pool if c in s["max_from"]["courses"]) <= s["max_from"]["n"]
    for c in universe:  # one course fills at most one line of this program
        vs = [v for (cc, _), v in m.items() if cc == c]
        if len(vs) > 1: P += pulp.lpSum(vs) <= 1
    return m

# a "condition" line (e.g. "Students must complete at least one field course", Environmental Science p.109) takes no
# course of its own: it is met when n of its courses are anywhere in the plan (the catalogue's track totals leave no room
# for a separate course; judges' ruling F29, Nov 30 2026)
for _s in (s_ for s_ in major["slots"] + (MAJOR2["slots"] if MAJOR2 else []) if s_.get("condition_only")):
    P += pulp.lpSum(x[c] for c in _s["courses"] if c in x) >= _s.get("n", 1)
m = build_slots([s_ for s_ in major["slots"] if not s_.get("condition_only")], "M")
MM = [build_slots([s_ for s_ in mn["slots"] if not s_.get("condition_only")], f"N{i}") for i, mn in enumerate(MINORS)]
CM = build_slots(CERT["slots"], "C") if CERT else {}
P.setObjective(P.objective + pulp.lpSum(units(c) * v for (_, _, c), v in SLOT_REPEATS.items()))
if major.get("id") == "engineering-bs":
    _science = set(next(s["max_from"]["courses"] for s in major["slots"] if s["id"] == "add-engineering-units"))
    if not (_science & (DONE_SET | _forced)):
        for (c, sid), v in m.items():
            if sid == "add-engineering-units" and c in _science: P += v == 0
EXCL = json.load(open("data/2026-27/exclusions.json"))
for pr in EXCL["pairs"]:  # catalogue "Not open to students with prior credit in ..." / "cannot receive credit for both"
    a_, b_ = pr["courses"]
    # "Not open to students with prior credit in X" closes the entry course once X is done, not the other way round: a student
    # who already took the entry course may still take X (e.g. PHY 161 done, then PHY 162). "Cannot receive credit for both" is mutual.
    _one_way_done = "not open" in pr["catalogue"].lower() and pr["entry"] in DONE_SET
    if a_ in x and b_ in x and not (a_ in DONE_SET and b_ in DONE_SET) and not _one_way_done: P += x[a_] + x[b_] <= 1
for e_ in EXCL["before"]:  # "may not be taken after X": once X is done, the other course is closed
    if e_["then"] in DONE_SET and e_["first"] not in DONE_SET and e_["first"] in x: P += x[e_["first"]] == 0
for a, b in CROSS:  # the same course under two numbers can be taken only once
    if a in x and b in x:
        P += x[a] + x[b] <= 1
in_major = {c: pulp.lpSum(v for (cc, _), v in m.items() if cc == c) for c in universe}
in_minor = [{c: pulp.lpSum(v for (cc, _), v in mm.items() if cc == c) for c in universe} for mm in MM]
HALF = "--half-at-hanover" in sys.argv  # on the student's request: count at least half of each major's and minor's courses at Hanover (catalogue p.8, p.11)
# The rule's rows are added after a first solve without them (below, "HALF AT HANOVER"), so the plan can then change as little
# as possible and the courses it adds are the ones the rule needs, not a tie broken another way (Dec 22 2026, DET round).
# --half-direct adds them at once (the old way), used only when the plan without them is not possible either.
_HALF_ROWS = []
if HALF:
    for _pg in [in_major, *in_minor]: _HALF_ROWS.append(2 * pulp.lpSum(_pg[c] for c in universe if c in TCOURSES) <= pulp.lpSum(_pg[c] for c in universe))
    for _sl, _mm in [(s_, m) for s_ in major["slots"]] + [(s_, mm) for mn, mm in zip(MINORS, MM) for s_ in mn["slots"]]:
        if _sl.get("type") == "choose" and _sl.get("n", 1) == 1 and set(_sl.get("courses") or []) & TCOURSES & DONE_SET and any("tatist" in (CATALOGUE_COURSES.get(c) or {}).get("title", "") for c in _sl["courses"]):  # never a second statistics course for a student who transferred one
            for c in _sl["courses"]:
                if c not in DONE_SET and (c, _sl["id"]) in _mm: _HALF_ROWS.append(_mm[(c, _sl["id"])] == 0)
    if "--half-direct" in sys.argv:
        for _r in _HALF_ROWS: P += _r
        _HALF_ROWS = []
in_cert = {c: pulp.lpSum(v for (cc, _), v in CM.items() if cc == c) for c in universe}
# Completing Multiple Programs (catalogue p.12): at least 3 courses of each minor are used for no other program
_major_required = {c for s_ in major["slots"] if s_["type"] == "all" for c in s_["courses"]}
_required_by = lambda p_: {c for s_ in p_["slots"] if s_["type"] == "all" for c in s_["courses"]}
_MAJ_VECS = [(in_major, _major_required)] + [(in_minor[j], _required_by(mn_)) for j, mn_ in enumerate(MINORS) if mn_.get("is_major")]  # every major the student has
EXTRA_MINOR = []  # per minor: extra courses added only to meet the 3-unique rule
_EXQ = []  # per program, in the same order: what the rule counts (its courses, the other programs, how many it needs)
_twin_depts = lambda c: {dept(c)} | {dept(o) for p in CROSS if c in p for o in p}  # one course under two codes is in both departments
for i, mn in enumerate([*MINORS, {**major, "is_major": True}] if MINORS else []):
    own = in_minor[i] if i < len(MINORS) else in_major
    others = [v for j,v in enumerate([*in_minor, in_major]) if j != i]
    mine = {cc for (cc, _) in (MM[i] if i < len(MINORS) else m)}
    uq = {}
    for c in mine:
        uq[c] = pulp.LpVariable(f"uq_{i}_{vid(c)}", cat="Binary")
        P += uq[c] <= own[c]
        for other in others: P += uq[c] <= 1 - other[c]
    # catalogue p.12: if a minor overlaps too much, the student "will be expected to complete sufficient extra coursework";
    # extra courses come from the minor's own departments and count only for the minor
    mdepts = {d_ for s_ in mn["slots"] for d_ in (s_.get("departments") or ([s_["department"]] if s_.get("department") else []))}
    mdepts |= {d_ for s_ in mn["slots"] if s_.get("courses") for d_ in (set().union(*map(_twin_depts, s_["courses"])) if s_.get("type") == "all" else set.intersection(*map(_twin_depts, s_["courses"])))}  # a department is the program's own when a required slot names it or every option of a choice slot is in it (a cross-listed course, ENG/COM 251, is in both); one option among several departments (Economics' statistics slot: ECO 257, MAT 217 or PSY 217) is not (Dec 7 2026, PSY 111 fix)
    if not mdepts: mdepts = {dept(c) for c in mine}  # interdisciplinary programs use departments in their own course lists
    ex = {}
    for c in universe:
        if dept(c) in mdepts and c not in PH and units(c) >= 1 and c not in NOMAJOR and c not in RESTRICTED and c not in _ONLY \
                and c not in {"EDU 221", "EDU 255"} and not (dept(c) == "EDU" and level(c) >= 300) \
                and (CATALOGUE_COURSES.get(c) or {}).get("title") and not GENERIC_CHOICE.search(CATALOGUE_COURSES[c]["title"]):
            ex[c] = pulp.LpVariable(f"ex_{i}_{vid(c)}", cat="Binary")
            P += ex[c] <= x[c]
            for other in [own, *others]: P += ex[c] <= 1 - other[c]
    EXTRA_MINOR.append(ex)
    _EXQ.append((own, others, mine, (7 if mn.get("is_major") else 3) - sum(1 for ph in PH.values() if ph["program"] == mn["id"])))
    count = pulp.lpSum(uq.values()) + pulp.lpSum(ex.values()) + sum(1 for ph in PH.values() if ph["program"] == mn["id"])
    P += count >= (7 if mn.get("is_major") else 3)
    if mn.get("max_shared") is not None:  # a program's own limit on courses it shares (Gender Studies, Latin, Greek, ... minors; Gender Studies major)
        # A major's cap counts its courses shared with each minor; a minor's cap counts its courses shared with EACH major (first and
        # second: "the student's major" is either one) and, unless the cap is on the major only, with the other minors. A course that
        # major requires is exempt from that major's pair where the minor says so ("With the exception of courses specifically
        # required for a student's major", Latin and Greek minors).
        sh = []
        for c in mine:
            if mn.get("is_major"):
                pairs = [im for j, im in enumerate(in_minor) if not MINORS[j].get("is_major")]
            else:
                pairs = [vec for vec, req in _MAJ_VECS if not (c in req and mn.get("shared_limit_exempts_major_required", True))]
                if mn.get("max_shared_with") != "major":
                    pairs += [in_minor[j] for j in range(len(MINORS)) if j != i and not MINORS[j].get("is_major")]
            if not pairs: continue
            v_ = pulp.LpVariable(f"sh_{i}_{vid(c)}", cat="Binary")
            for vec in pairs: P += v_ >= own[c] + vec[c] - 1
            sh.append(v_)
        P += pulp.lpSum(sh) <= mn["max_shared"]
EXTRA_MAJOR = EXTRA_MINOR.pop() if MINORS else {}
_EXQ_MAJOR = _EXQ.pop() if MINORS else None
# Tie-breaks among equally good choices (tiny weights: they never change the number of units used):
#  - prefer courses the major's catalogue entry lists as "Recommended" (data/2026-27/major-recommended.json);
#  - avoid filling a major slot with a course offered only in the one-course May term (advisor preference, Nov 2026).
_REC_ALL = json.load(open("data/2026-27/major-recommended.json"))
_REC = _REC_ALL.get(major.get("id", ""), {}).get("courses", [])
_REC_BOTH = sorted(set(_REC) | set(_REC_ALL.get((MAJOR2 or {}).get("id", ""), {}).get("courses", [])))  # both majors' "Recommended" courses
_OFF = json.load(open("data/2026-27/offerings.json"))
_OFF.update({kk_: vv_ for kk_, vv_ in json.load(open("data/2026-27/offering-overrides.json")).items() if not kk_.startswith("_")})
_may_only = {c for c, o in _OFF.items() if isinstance(o, dict) and (o.get("terms") or []) == ["MAY"]}
P.setObjective(P.objective - 0.0004 * pulp.lpSum(x[c] for c in _REC_BOTH if c in x) + 0.0003 * pulp.lpSum(v for alloc in [m] + [MM[i_] for i_, mn_ in enumerate(MINORS) if mn_.get("is_major")] for (cc, _), v in alloc.items() if cc in _may_only))
# Two theses (catalogue p.15: two Senior Thesis courses in one term need the Student Academic Assistance Committee): when the
# student has another thesis, prefer a one-term thesis option (ENGR 471) to a two-part one (ENGR 408 + 409), which takes a
# term on each side and can land beside the other thesis (Dec 5 2026, ChatGPT review: Geology + Engineering Science put
# ENGR 409 beside GEO 471, although ENGR 471 would keep them apart, p.99)
_THES = [c for c in universe if "senior thesis" in ((CATALOGUE_COURSES.get(c) or {}).get("title") or "").lower()]
_tpen = []
for s_ in [c for c in _THES if units(c) < 1]:
    for o_ in [c for c in _THES if dept(c) != dept(s_)]:
        y_ = pulp.LpVariable(f"thes2_{vid(s_)}_{vid(o_)}", lowBound=0); P += y_ >= x[s_] + x[o_] - 1; _tpen.append(y_)
if _tpen: P.setObjective(P.objective + 0.05 * pulp.lpSum(_tpen))
# - avoid a course on neither the 2025-26 nor the 2026-27 Registrar schedule: weighted above one unit, so the plan uses a course that
#   actually runs even when that costs one free elective (owner decision, Dec 1 2026, after a blind review found PSY 348 and CS 263
#   planned although neither had run in two years); a program that names such a course with no alternative still gets it
_SCH = json.load(open("data/2026-27/schedule.json"))
_S25, _S26 = _SCH["terms"]["2025-26"], _SCH["terms"]["2026-27"]
def _real(c): return bool(re.search(r"\d{3}", c)) and int(re.search(r"\d{3}", c).group()) < 900
UNRUN = {c for c in universe if _real(c) and c not in _S25 and c not in _S26 and c not in DONE_SET and c not in _AWAY}
P.setObjective(P.objective + 1.1 * pulp.lpSum(x[c] for c in UNRUN) + .006 * pulp.lpSum(v for ex in [*EXTRA_MINOR, EXTRA_MAJOR] for c,v in ex.items() if c not in _S25 or c not in _S26))
# tie-break: for a free choice (no program names it), prefer a course that ran in both schedule years over one that ran in
# only one, which may run every other year and can land in its off year (Dec 3 2026: off-year placements rose when the Core
# examples changed). 0.006: above the other tie-breaks, far below a quarter unit.
if "--single-year-ok" not in sys.argv:
    P.setObjective(P.objective + 0.006 * pulp.lpSum(x[c] for c in universe if _real(c) and c not in _named_all and c not in PH and c not in DONE_SET and ((c in _S25) != (c in _S26))))
# - a student starting in Fall 2026: prefer a W1 course the 2026-27 schedule runs in Fall (catalogue: W1 in the first semester
#   "if at all possible"; tie-break only)
if START == 0 and int(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--entry-year=")), 2026)) == 2026:
    P.setObjective(P.objective - 0.0001 * pulp.lpSum(x[c] for c in universe if "W1" in areas(c) and "FALL" in _S26.get(c, [])))
# Owner rule (Dec 1 2026): known offerings MUST be used. When every term left is in 2026-27 (final schedule), a course can be
# chosen only if that schedule lists it in one of those terms.
_ENTRY0 = int(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--entry-year=")), 2026))
_left = list(range(START, 12))
SCHED_CONS, SCHED_WHY = [], {}  # named constraints from the 2026-27 schedule, and why each course is limited
_EXAMS_T = {c for c, v in json.load(open("data/2026-27/catalogue-courses.json")).items() if "Comprehensive Evaluation" in v.get("title", "")}  # dated by the catalogue calendar even when the schedule omits them
_KN = ("FALL", "WINTER", "MAY")
_KNAME = {"FALL": "Fall 2026", "WINTER": "Winter 2027", "MAY": "Spring/May 2027"}
if not major.get("no_term_plan") and _left and all(_ENTRY0 + t_ // 3 == 2026 for t_ in _left):
    _kinds = {_KN[t_ % 3] for t_ in _left}
    def _avail(c):  # the terms left in which the final 2026-27 schedule offers c
        if c in _EXAMS_T or not _real(c): return [t_ for t_ in _left if _KN[t_ % 3] != "MAY"]
        return [t_ for t_ in _left if _KN[t_ % 3] in set(_S26.get(c, []))]
    def _con(expr, name, why=None):
        P.addConstraint(expr, name); SCHED_CONS.append(name)
    for c in universe:  # (1) not offered in any term left
        if _real(c) and c not in DONE_SET and c != "FY 101" and not _avail(c):
            _con(x[c] == 0, f"sched_block_{vid(c)}"); SCHED_WHY[c] = "not offered in the terms left"
    # (2) a prerequisite must run in an earlier term left than the course ("or concurrent enrollment" allows the same term)
    for c in universe:
        if c in DONE_SET or c in SCHED_WHY or not _real(c) or c not in PREREQ: continue
        last = max(_avail(c))
        conc = {f"{a_.upper()} {b_}" for a_, b_ in re.findall(r"concurrent enrollment in ([A-Za-z]{2,5}) ?(\d{3})", PREREQ[c].get("text", ""), re.I)}
        for gi, g in enumerate(PREREQ[c].get("all_of", [])):
            if any(o in DONE_SET or PLACEMENT_OK.get(o) for o in g): continue
            ok = [o for o in g if o in x and o not in SCHED_WHY and _avail(o) and (min(_avail(o)) < last or (o in conc and min(_avail(o)) <= last))]
            if not ok:
                _con(x[c] == 0, f"sched_pre_{vid(c)}_{gi}")
                SCHED_WHY[c] = "its prerequisite (" + " or ".join(g) + ") is not completed and does not run in an earlier term left"
                break
            _con(x[c] <= pulp.lpSum(x[o] for o in ok), f"sched_pre_{vid(c)}_{gi}")
    # (3) room: courses offered only in some of the terms left must fit in those terms (4 units a Fall/Winter, 1 a Spring/May)
    _cap = {k_: (1.0 if k_ == "MAY" else 4.0) * sum(1 for t_ in _left if _KN[t_ % 3] == k_) for k_ in _kinds}
    _cap_over = {k_: v_ * (1.25 if k_ == "MAY" else 5.25 / 4) for k_, v_ in _cap.items()}  # with the advisor's approval (catalogue p.14)
    from itertools import combinations as _comb
    for n_ in range(1, len(_kinds)):
        for S_ in _comb(sorted(_kinds), n_):
            only = [c for c in universe if c not in DONE_SET and c not in SCHED_WHY and units(c) >= 1 and not (c.startswith("HFA ") or (c.startswith("MUS ") and units(c) < 1))
                    and {_KN[t_ % 3] for t_ in _avail(c)} <= set(S_)]
            if only: _con(pulp.lpSum(units(c) * x[c] for c in only) <= sum(_cap[k_] for k_ in S_), "sched_room_" + "_".join(S_))
    # (4) two courses that can only go in the same single term and clash at every section (and lab) choice: not both
    def _opts(c, k_):  # each way to take c in term kind k_: the meetings of a section plus one lab that goes with it
        out = []
        for sec in (e for e in _SCH["sections"].get(c, []) if e["term"] == k_):
            labs_ = [l for l in _SCH["labs"].get(c, []) if l["term"] == k_]
            own = [l for l in labs_ if l["parent"] == sec["sec"]] or [l for l in labs_ if l["parent"] is None]
            out += [sec["meet"] + l["meet"] for l in own] or [sec["meet"]]
        return out
    def _clash(m1, m2): return any(set(d1) & set(d2) and a1 < b2 and a2 < b1 for d1, a1, b1 in m1 for d2, a2, b2 in m2)
    _single = {}
    for c in universe:
        if c in DONE_SET or c in SCHED_WHY or not _real(c) or c not in _S26: continue
        ks = {_KN[t_ % 3] for t_ in _avail(c)}
        if len(ks) == 1 and sum(1 for t_ in _left if _KN[t_ % 3] in ks) == 1: _single.setdefault(ks.pop(), []).append(c)
    for k_, cs in _single.items():
        for i_ in range(len(cs)):
            for j_ in range(i_ + 1, len(cs)):
                oa, ob = _opts(cs[i_], k_), _opts(cs[j_], k_)
                if oa and ob and all(m1 and m2 and _clash(m1, m2) for m1 in oa for m2 in ob):
                    _con(x[cs[i_]] + x[cs[j_]] <= 1, f"sched_pair_{universe.index(cs[i_])}_{universe.index(cs[j_])}")


for c in universe:
    vs_ = [ex[c] for ex in [*EXTRA_MINOR, EXTRA_MAJOR] if c in ex]
    if len(vs_) > 1: P += pulp.lpSum(vs_) <= 1
# (4) at most one of the interchangeable intro statistics courses unless a program needs more (tie-break, never changes units)
_STATS = [c for c in ("MAT 217", "PSY 217", "ECO 257") if c in x]
_st_extra = pulp.LpVariable("stats_extra", lowBound=0)
P += _st_extra >= pulp.lpSum(x[c] for c in _STATS) - 1
P.setObjective(P.objective + 0.002 * _st_extra)

# --- Core Knowledge ----------------------------------------------------------
K = ["LA", "HS", "PP", "RP", "SMSL", "WL"]
def k_ok(c, a):
    t = areas(c)
    return ("SM" in t or "SL" in t) if a == "SMSL" else a in t
# a part-unit course (e.g. 0.25-unit applied music) cannot fill a Knowledge course on its own: the catalogue needs
# "a unit's worth" of them; combining them is not modelled, so they are left out of Knowledge areas (cautious)
MUSIC_LA = {"MUS 101", "MUS 102", "MUS 103", "MUS 104", "MUS 071", "MUS 073", "MUS 074", "MUS 301", "MUS 303", "MUS 304"}
_music_done = sorted(MUSIC_LA & DONE_SET)
_music_la = _music_done[0] if sum(units(c) * min(DONE_TIMES[c], 4) for c in _music_done) >= 1 else None
k = {(c, a): pulp.LpVariable(f"k_{vid(c)}_{a}", cat="Binary") for c in universe for a in K if k_ok(c, a) and (units(c) >= 1 or (a == "LA" and c == _music_la)) and c not in MAJORS_ONLY}
for (c, a), v in k.items():
    P += v <= x[c]
    if not A1:
        P += v + in_major[c] <= 1
        for im in in_minor: P += v + im[c] <= 1  # same cautious rule for minor courses
        if CERT: P += v + in_cert[c] <= 1  # and for certificate courses (planner judgement; the catalogue is silent)
        for ex in [*EXTRA_MINOR, EXTRA_MAJOR]:
            if c in ex: P += v + ex[c] <= 1
for c in universe:  # A2
    if A2: P += pulp.lpSum(v for (cc, _), v in k.items() if cc == c) <= 1
def kk(a): return [(c, v) for (c, aa), v in k.items() if aa == a]
for a, n in [("LA", 2), ("HS", 2), ("PP", 1), ("RP", 1), ("SMSL", 3)]:
    n = max(0, n - (TC["SM"] + TC["SL"] if a == "SMSL" else TC[a]))  # units already filled by accepted transfer credit
    P += pulp.lpSum(v for _, v in kk(a)) >= n
for a in ["LA", "HS", "SMSL"]:  # different disciplines
    for d in {dd for c, _ in kk(a) for dd in depts(c)}:  # cross-listed courses block both departments
        P += pulp.lpSum(v for c, v in kk(a) if d in depts(c)) <= 1
if not TC["SL"]: P += pulp.lpSum(v for c, v in kk("SMSL") if "SL" in areas(c)) >= 1
langs = sorted({dept(c) for c, _ in kk("WL")})
seq = {d: [f"{d} {n}" for n in ((116, 217) if f"{d} 116" in DONE_SET and f"{d} 115" not in DONE_SET else (115, 116))] for d in langs if all(f"{d} {n}" in x for n in ("115", "116"))}
z = {d: pulp.LpVariable(f"z_{d}", cat="Binary") for d in seq}
P += pulp.lpSum(z.values()) == (0 if TC["WL"] >= 2 else 1)  # A4 (a two-course sequence accepted in transfer fills World Languages)
_lang = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--language=")), None)
if _lang and TC["WL"] < 2:
    if _lang not in z:
        print(f"LANGUAGE-BLOCKED: {_lang} has no available 115-116 pair", file=sys.stderr); sys.exit(2)
    P += z[_lang] == 1
for d, pair in seq.items():
    for c in pair:
        P += k[(c, "WL")] >= z[d]
P += pulp.lpSum(v for c, v in kk("WL")) <= 2

# --- Core Skills -------------------------------------------------------------
for sk in ["W1", "W2", "S", "CP", "QL", "HW"]:
    if not TC[sk]: P += pulp.lpSum(x[c] for c in universe if sk in areas(c)) >= 1

# --- A program partly at another school (owner decision Dec 4 2026; data/2026-27/pathways.json) -------------------------
# Nursing 1+2+1: Year 1 at Hanover, Years 2-3 at Ivy Tech, Year 4 at Hanover. The Hanover courses are placed in the Hanover
# terms here, inside the chooser, so the Core choices can follow the terms: a term holds 4 units (the First-Year Seminar and
# Health and Fitness activity courses are on top, catalogue Course Load), a course goes only in a term kind it ran in (Year 1
# of 2026-27 uses the final schedule, other years either schedule year), a prerequisite named in the plan comes in an earlier
# term, and the post-licensure courses go in the last Hanover year. What does not fit is listed, not hidden (penalty 0.5).
PW_Z, PW_OVER, PW_TERMS = {}, {}, []
if PATHWAY:
    _away = {3 * (y_ - 1) + k_ for y_ in PATHWAY["away_years"] for k_ in range(3)}
    PW_TERMS = [t_ for t_ in range(START, 12) if t_ not in _away]
    _hfa_y = next(y_ for y_ in (2, 3) if y_ + 1 not in PATHWAY["away_years"])
    def _pw_kinds(t_):
        yrs = [_S26] if _ENTRY0 + t_ // 3 == 2026 else [_S25, _S26]
        return yrs
    def _pw_ok(c, t_):
        if not _real(c): return _KN[t_ % 3] != "MAY"
        if c in UNRUN: return _KN[t_ % 3] != "MAY"  # never on either schedule: Fall or Winter (estimate)
        return any(_KN[t_ % 3] in yr_.get(c, []) for yr_ in _pw_kinds(t_))
    # catalogue p.14: only Health and Fitness activity and music courses go on top of the normal load; the First-Year Seminar and
    # other part-unit courses count (Dec 5 2026, ChatGPT review: Fall 2026 was 4.5 units with no approval; ordinary plans already count FY 101)
    from termsched import extra_load as _xl
    def _extra_load(c): return _xl(c, units(c))
    for c in universe:
        if c in DONE_SET or c in _AWAY or c == "FY 101": continue
        for t_ in PW_TERMS:
            if c in PATHWAY["last_year"] and t_ // 3 != 3: continue
            if dept(c) == "HFA" and t_ // 3 != _hfa_y: continue  # owner rule: the HFA course goes in Year 3, or the first Hanover year after it
            if _pw_ok(c, t_): PW_Z[c, t_] = pulp.LpVariable(f"pw_{vid(c)}_{t_}", cat="Binary")
        PW_OVER[c] = pulp.LpVariable(f"pw_over_{vid(c)}", lowBound=0, upBound=1)
        P += pulp.lpSum(v for (cc, _), v in PW_Z.items() if cc == c) + PW_OVER[c] == x[c]
    for c in [c for c in PW_OVER if c.endswith(" 115") and c[:-3] + "116" in PW_OVER]:  # a beginning language pair gets terms together or not at all
        P += PW_OVER[c] == PW_OVER[c[:-3] + "116"]
    for t_ in PW_TERMS:
        P += pulp.lpSum(units(c) * v for (c, tt_), v in PW_Z.items() if tt_ == t_ and not _extra_load(c)) + (0.5 if t_ == 0 == START else 0) <= (1 if t_ % 3 == 2 else 4)
    # 2026-27 class times (Dec 5 2026, ChatGPT review: Fall 2026 put ENG 186 with KIP 162, whose lecture and only lab take both
    # ENG 186 times): each course gets one section and the lab that goes with it, and no two chosen classes meet at once.
    from termsched import SECTIONS as _SECS, LABS as _LABS, clash as _clash, meet_text as _meet_text
    _pwit = {}
    def _pw_secs(c, t_, on):  # section (and lab) choices for c in term t_; exactly one when `on` is 1
        k_ = _KN[t_ % 3]; labs = [l for l in _LABS.get(c, []) if l["term"] == k_]; sv = []
        for i, s in enumerate(s_ for s_ in _SECS.get(c, []) if s_["term"] == k_):
            w = pulp.LpVariable(f"pws_{c.replace(' ', '')}_{t_}_{i}", cat="Binary"); sv.append(w)
            lw = [(pulp.LpVariable(f"pwl_{c.replace(' ', '')}_{t_}_{i}_{j}", cat="Binary"), l) for j, l in enumerate([l for l in labs if l.get("parent") == s["sec"]] or [l for l in labs if l.get("parent") is None])]
            if lw: P.addConstraint(pulp.lpSum(a for a, _ in lw) == w)
            _pwit.setdefault(t_, []).append((c, w, s["meet"], s, lw))
            _pwit[t_] += [(c, a, l["meet"], None, None) for a, l in lw]
        if sv: P.addConstraint(pulp.lpSum(sv) == on)
    for (c, t_), v in PW_Z.items():
        if _ENTRY0 + t_ // 3 == 2026: _pw_secs(c, t_, v)
    if START == 0 and _ENTRY0 == 2026: _pw_secs("FY 101", 0, 1)
    for its in _pwit.values():
        for i in range(len(its)):
            for j in range(i + 1, len(its)):
                if its[i][0] != its[j][0] and _clash(its[i][2], its[j][2]): P += its[i][1] + its[j][1] <= 1
    for c in universe:  # a prerequisite in the plan comes first (a course at the other school counts as before the last year)
        for g in (PREREQ.get(c) or {}).get("all_of", []):
            opts = [o for o in g if o in x]
            if not opts or any(o in DONE_SET for o in g) or len(opts) < len(g): continue
            for t_ in PW_TERMS:
                if (c, t_) in PW_Z:
                    P += PW_Z[c, t_] <= pulp.lpSum(v for (o, tt_), v in PW_Z.items() if o in opts and tt_ < t_) + pulp.lpSum(x[o] for o in opts if o in _AWAY and t_ // 3 == 3)
    # a course the program names must get a term before a Core example does (3 against 0.5 per unit left out)
    P.setObjective(P.objective + pulp.lpSum((3 if c in _named_all else 0.5) * units(c) * v for c, v in PW_OVER.items())
                   + 0.3 * pulp.lpSum(v for (c, t_), v in PW_Z.items() if c in PATHWAY["first_year_suggested"] and t_ // 3 != 0)
                   + 0.01 * pulp.lpSum(v for (c, t_), v in PW_Z.items() if level(c) < 200 and t_ // 3 != 0))

# --- May-term room (Dec 3 2026) --------------------------------------------------------------------------------------
# Each Spring/May term holds one course. A course the catalogue limits to Spring Term, or that ran only in Spring/May on the
# 2025-26 and 2026-27 schedules, needs one of the May terms left (Spring 2027 only if the final 2026-27 schedule lists it then).
# Found: Computer Science BA with Math and Business minors chose four catalogue May-only courses (BUSN 328, ENG 219, HIS 226,
# THS 111) with three usable May terms, so no term plan existed; Elementary Education and Psychology BS chose May-only Core
# courses, pushing a May-only major course into Fall or Winter. Catalogue May-only: hard unless the programs leave no choice
# (heavy penalty); seen only in May: strong preference.
_SEEN_IN_MAY = 0
if not major.get("no_term_plan"):
    _ENTRY_M = int(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--entry-year=")), 2026))
    _mays = [t_ for t_ in range(START, 12) if t_ % 3 == 2]
    def _usable_mays(c):
        return {t_ for t_ in _mays if _ENTRY_M + t_ // 3 != 2026 or "MAY" in _S26.get(c, [])}
    _cat_may = {c for c in universe if c not in DONE_SET and (_OFF.get(c) or {}).get("terms") == ["MAY"]}
    _seen_may = {c for c in universe if c not in DONE_SET and c not in _cat_may and _real(c) and not (_OFF.get(c) or {}).get("terms")
                 and {*_S25.get(c, []), *_S26.get(c, [])} == {"MAY"}}
    # each chosen May-only course claims one May term it can run in; a May term holds one course (exact matching)
    _yq = {(c, t_): pulp.LpVariable(f"may_{vid(c)}_{t_}", cat="Binary") for c in _cat_may | _seen_may for t_ in _usable_mays(c)}
    _miss = {c: pulp.LpVariable(f"may_miss_{vid(c)}", lowBound=0) for c in _cat_may | _seen_may}
    for c in _cat_may | _seen_may:
        P += pulp.lpSum(v for (cc, _), v in _yq.items() if cc == c) + _miss[c] >= x[c]
    for t_ in _mays:
        P += pulp.lpSum(v for (_, tt_), v in _yq.items() if tt_ == t_) <= 1
    P.setObjective(P.objective + 100 * pulp.lpSum(_miss[c] for c in _cat_may) + 3 * pulp.lpSum(_miss[c] for c in _seen_may))  # 3: above a free unit, so a May-only course is not pushed out of May by a Core example (blind review Dec 3 2026: EDU 310 in Fall)
    # a course seen only in May that gets a May term does not take Fall/Winter room (used by the four-year room limit below)
    _SEEN_IN_MAY = pulp.lpSum(units(c) * v for (c, _), v in _yq.items() if c in _seen_may)
# --- Term capacity --------------------------------------------------------------
# Courses the catalogue does not list for the one-course May term can only go in Fall or Winter terms. If they take
# more room than the plan leaves there, no four-year schedule exists (the scheduler then fails).
# Source: catalogue Course Load (4 units Fall/Winter, 1 unit Spring); May-term offerings from data/2026-27/offerings.json.
OVER = None
if not major.get("no_term_plan"):
    _OFFER = json.load(open("data/2026-27/offerings.json"))
    _OFFER.update({kk_: vv_ for kk_, vv_ in json.load(open("data/2026-27/offering-overrides.json")).items() if not kk_.startswith("_")})
    def _may_ok(c):
        o = _OFFER.get(c)
        return bool(o and "MAY" in (o.get("terms") or []))
    # 35 units in all; the four May terms take exactly 1 unit each (advisor decision), the First-Year Seminar takes 0.5,
    # so non-May courses plus the extras (which also sit in Fall/Winter terms) get at most 35 - 4 - 0.5 = 30.5 units.
    # Repeated courses (e.g. a 0.5-unit course taken for 2.0 units) and pathway extra units also take room.
    _rep = sum(sl["total_units"] - units(sl["courses"][0]) for sl in ALL_SLOTS if sl.get("total_units") and len(sl.get("courses") or []) == 1) + major.get("extra_units", 0)
    # soft limit: if the programs need more than fits in four years, plan anyway and say so (heavy penalty per unit over)
    OVER = pulp.LpVariable("over_four_years", lowBound=0)
    if START == 0:
        P += pulp.lpSum(units(c) * x[c] for c in universe if not _may_ok(c)) - _SEEN_IN_MAY <= 30.5 - _rep + OVER
    else:  # a student who has started: only the remaining Fall/Winter terms have room (4 units each), done courses need none
        _fw_left = sum(1 for t_ in range(START, 12) if t_ % 3 != 2)
        P += pulp.lpSum(units(c) * x[c] for c in universe if not _may_ok(c) and c not in DONE_SET) - _SEEN_IN_MAY <= 4 * _fw_left - _rep + OVER
    P.setObjective(P.objective + 100 * OVER)

P.solve(CanonicalHiGHS(msg=False, gapRel=0, threads=1, parallel="off", random_seed=0, mip_max_nodes=1000000))  # threads=1: same plan on every machine; gapRel=0: solve to the true best, so the small tie-breaks are honoured
if pulp.LpStatus[P.status] != "Optimal" and DROPPED and "--keep-hard" not in sys.argv:
    # leaving those courses out made the plan impossible (e.g. Nursing needs APHY 201 because KIP 230 clashes with KIP 162):
    # plan again with them allowed; they are then flagged in the notes
    import os as _os
    _os.execv(sys.executable, [sys.executable] + sys.argv + ["--keep-hard"])
if pulp.LpStatus[P.status] != "Optimal" and SCHED_CONS and "--no-overload-retry" not in sys.argv:  # no room at normal loads: allow the approved overload (catalogue p.14: 5.25 Fall/Winter, 1.25 Spring) before refusing
    for n_ in SCHED_CONS:
        if n_.startswith("sched_room_"): P.constraints[n_].changeRHS(sum(_cap_over[k_] for k_ in n_[len("sched_room_"):].split("_")))
    P.solve(CanonicalHiGHS(msg=False, gapRel=0, threads=1, parallel="off", random_seed=0, mip_max_nodes=1000000))
    print("OVERLOAD-ROOM-RETRY", file=sys.stderr)  # api/_common.py plans again without this step if no term plan follows
if pulp.LpStatus[P.status] != "Optimal" and SCHED_CONS:  # the 2026-27 schedule made it impossible: find out why, and say so
    for n_ in SCHED_CONS: del P.constraints[n_]
    P.setObjective(P.objective + 100 * pulp.lpSum(x[c] for c in SCHED_WHY))  # use a blocked course only when nothing else can fill its place
    P.solve(CanonicalHiGHS(msg=False, gapRel=0, threads=1, parallel="off", random_seed=0, mip_max_nodes=1000000))
    if pulp.LpStatus[P.status] == "Optimal":
        why_ = [f"{c} ({SCHED_WHY[c]})" for c in universe if c in SCHED_WHY and x[c].value() > 0.5]
        for S_ in sorted({n_[len("sched_room_"):] for n_ in SCHED_CONS if n_.startswith("sched_room_")}, key=len):
            ks = S_.split("_")
            only = [c for c in universe if x[c].value() > 0.5 and c not in DONE_SET and c not in SCHED_WHY and units(c) >= 1 and not c.startswith("HFA ")
                    and {_KN[t_ % 3] for t_ in _avail(c)} <= set(ks)]
            if sum(units(c) for c in only) > sum(_cap[k_] for k_ in ks) + 1e-9:
                why_.append(f"{', '.join(only)} (offered only in {' and '.join(_KNAME[k_] for k_ in ks)}: {sum(units(c) for c in only):g} units, room for {sum(_cap[k_] for k_ in ks):g}, or {sum(_cap_over[k_] for k_ in ks):g} with the advisor's approval)")
        print("SCHEDULE-BLOCKED: these programs need " + "; ".join(why_ or ["courses the 2026-27 schedule does not fit"]) + ", which the final 2026-27 schedule cannot fit in the terms left. Infeasible", file=sys.stderr)
        sys.exit(1)
assert pulp.LpStatus[P.status] == "Optimal", pulp.LpStatus[P.status]
HALF_ADDED = None  # the courses the 50 percent rule added to a program, by program (None: not asked, or added the old way)
if _HALF_ROWS:  # HALF AT HANOVER: the plan without the rule, then the rule, then as few changes to that plan as the same cost allows
    _vecs = [in_major, *in_minor]
    _S0 = [{c for c in universe if (pulp.value(v[c]) or 0) > 0.5} for v in _vecs]
    _X0 = {c for c in universe if x[c].value() > 0.5}
    for j_, _r in enumerate(_HALF_ROWS): P += _r, f"half_{j_}"
    P.solve(CanonicalHiGHS(msg=False, gapRel=0, threads=1, parallel="off", random_seed=0, mip_max_nodes=1000000))
    if pulp.LpStatus[P.status] != "Optimal":
        import os as _os
        _os.execv(sys.executable, [sys.executable] + sys.argv + ["--half-direct"])
    _OBJ = P.objective
    P += _OBJ <= pulp.value(_OBJ) + 0.05, "half_cost"  # units come in quarters, so 0.05 allows only tie-break changes
    P.setObjective(pulp.lpSum(1 - v[c] for v, S0 in zip(_vecs, _S0) for c in sorted(S0)) + pulp.lpSum(v[c] for v, S0 in zip(_vecs, _S0) for c in universe if c not in S0)
                   + pulp.lpSum(1 - x[c] for c in sorted(_X0)) + pulp.lpSum(x[c] for c in universe if c not in _X0))
    P.solve(CanonicalHiGHS(msg=False, gapRel=0, threads=1, parallel="off", random_seed=0, mip_max_nodes=1000000))
    assert pulp.LpStatus[P.status] == "Optimal", pulp.LpStatus[P.status]
    P.setObjective(_OBJ)
    HALF_ADDED = [sorted(c for c in universe if (pulp.value(v[c]) or 0) > 0.5 and c not in S0) for v, S0 in zip(_vecs, _S0)]
_FEWER = int(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--fewer-free-100=")), 0))
if _FEWER:  # see "Second look at late 100-level Core courses" at the top
    _F100 = [c for c in universe if c not in _named_all and c not in PH and c not in DONE_SET and c != "FY 101" and re.search(r"\d{3}", c)
             and level(c) < 200 and "WL" not in areas(c) and c not in ("MAT 101", "MAT 113")]
    _cur = sum(1 for c in _F100 if x[c].value() > 0.5)
    P += P.objective <= pulp.value(P.objective) + 0.05, "same_cost"  # units come in quarters, so 0.05 allows only tie-break changes
    # exactly this many fewer, or stop: the outer pass asks for each number in turn, so nothing is gained by trying fewer here.
    # 5 seconds at most: with two majors this search can take a minute (Education Studies with Business), and the site allows 55.
    P += pulp.lpSum(x[c] for c in _F100) <= _cur - _FEWER, "fewer100"
    P.solve(CanonicalHiGHS(msg=False, gapRel=0, threads=1, mip_max_nodes=1000))
    if pulp.LpStatus[P.status] != "Optimal" or P.sol_status != pulp.LpSolutionOptimal: sys.exit(3)  # the outer pass keeps the plan it has
_AVOID = []
if "--same-courses" not in sys.argv:
    for arg in (a.split("=", 1)[1] for a in sys.argv if a.startswith("--avoid-schedule=")):
        cs = {c for item in json.loads(arg) for c in [re.sub(r" \(\d+/\d+\)$", "", item.split("@", 1)[0])] if c in x and c not in DONE_SET and c not in PH and not c.startswith("HFA ")}
        if cs: _AVOID.append(cs)
if _AVOID and any(all(x[c].value() > 0.5 for c in cs) for cs in _AVOID):
    P += P.objective <= pulp.value(P.objective) + 0.05, "regen_cost"
    for j, cs in enumerate(_AVOID): P += pulp.lpSum(x[c] for c in cs) <= len(cs) - 1, f"regen_{j}"
    P.solve(CanonicalHiGHS(msg=False, gapRel=0, threads=1, mip_max_nodes=1000))
    if pulp.LpStatus[P.status] != "Optimal" or P.sol_status != pulp.LpSolutionOptimal:
        if _FEWER or "--single-year-ok" in sys.argv: sys.exit(3)
        for name in ["regen_cost", *(f"regen_{j}" for j in range(len(_AVOID)))]: del P.constraints[name]
        P.solve(CanonicalHiGHS(msg=False, gapRel=0, threads=1, parallel="off", random_seed=0, mip_max_nodes=1000000))
        assert pulp.LpStatus[P.status] == "Optimal" and P.sol_status == pulp.LpSolutionOptimal
if BASELINE:
    P += P.objective <= pulp.value(P.objective) + 0.05, "edit_cost"
    P.setObjective(pulp.lpSum(1 - x[c] for c in {re.sub(r" \(\d+/\d+\)$", "", c) for c in BASELINE} if c in x and c not in DONE_SET))
    P.solve(CanonicalHiGHS(msg=False, gapRel=0, threads=1, parallel="off", random_seed=0, mip_max_nodes=1000000))
    assert pulp.LpStatus[P.status] == "Optimal"
taken = [c for c in universe if x[c].value() > 0.5]
# DET: an "extra course" mark costs nothing once a program already has its 3 (7 for a major) courses counted for no other
# program, so the solver may switch it on for any course the plan takes anyway (Biochemistry minor: BIO 185, CHE 161, CHE 185
# shown as "Additional courses required"). Keep only as many as the rule needs, the first by course code, so the answer is the
# same whichever tied solution came back and whatever the last solve's objective was.
class _Fixed:
    def __init__(self, v): self.v = v
    def value(self): return self.v
def _settle_extra(ex, q):
    if not ex or q is None: return ex
    own, others, mine, need = q
    val = lambda e: pulp.value(e) or 0
    alone = sum(1 for c in mine if val(own[c]) > 0.5 and all(val(o[c]) < 0.5 for o in others))
    keep = set(sorted(c for c, v in ex.items() if v.value() > 0.5)[:max(0, need - alone)])
    return {c: _Fixed(1.0 if c in keep else 0.0) for c in ex}
EXTRA_MINOR = [_settle_extra(ex, q) for ex, q in zip(EXTRA_MINOR, _EXQ)]
EXTRA_MAJOR = _settle_extra(EXTRA_MAJOR, _EXQ_MAJOR)
# a course taken more than once (e.g. a 0.25-unit seminar for two terms) adds its extra units
EXTRA = sum(sl["total_units"] - units(sl["courses"][0]) for sl in ALL_SLOTS if sl.get("total_units") and len(sl.get("courses") or []) == 1)
EXTRA += sum(units(c) * v.value() for (_, _, c), v in SLOT_REPEATS.items())
EXTRA += major.get("extra_units", 0)
# times each such course is taken (the term plan places each time in its own term)
REPEAT = {}
def _quarters(c): return round(PH[c]["units"] / 0.25) if c in PH and c.startswith("MUS ") and "0.25" in PH[c]["label"] and PH[c]["units"] > 0.25 else 0  # lesson/ensemble terms
_DESC = json.load(open("data/2026-27/course-descriptions.json"))
def _repeatable(c):  # times a course counts for credit, from its catalogue entry ("May be repeated once for credit": BUSN 305 counts twice)
    t = ((_DESC.get(c) or {}).get("description") or "").lower()
    up = re.search(r"may be repeated for up to ([\d.]+) (?:unit|credit)", t)
    return 2 if re.search(r"may be repeated (?:once|one time)", t) else round(float(up[1]) / units(c)) if up else DONE_TIMES.get(c, 1) if "may be repeated" in t else 1
def _done_times(c): return min(DONE_TIMES.get(c, 0), 4 if c in MUSIC_LA else _quarters(c) or max(REPEAT.get(c, 1), _repeatable(c)))  # times done that count
def _done_units(): return sum((0.25 if _quarters(c_) else units(c_)) * _done_times(c_) for c_ in DONE_SET)  # each listed lesson or ensemble term counts once
for sl in ALL_SLOTS:
    if sl.get("total_units") and len(sl.get("courses") or []) == 1 and sl["courses"][0] in taken:
        REPEAT[sl["courses"][0]] = max(REPEAT.get(sl["courses"][0], 1), round(sl["total_units"] / units(sl["courses"][0])))
for (_, _, c), v in SLOT_REPEATS.items():
    if v.value() and v.value() > .5: REPEAT[c] = max(REPEAT.get(c, 1), 1 + round(v.value()))
used = sum(units(c) for c in taken) + FY_U + EXTRA + TRANSFER + sum(units(c) * (_done_times(c) - REPEAT.get(c, 1)) for c in DONE_SET if not _quarters(c) and _done_times(c) > REPEAT.get(c, 1))  # a completed course repeated for credit (BUSN 305 twice)
LABEL = {sl["id"]: sl.get("label", sl["id"]) for sl in major["slots"]}
rows = []
from termsched import standing_floor as _standing_floor
def _met_by_plan(pu, ms):
    """A condition the plan itself meets, so there is nothing for the student to confirm: a class standing, with or without
    "or permission" (the term plan places the course in that year or later, or warns under BEFORE CLASS STANDING), and
    "Biology major" on a course this plan counts toward that major."""
    if _standing_floor(pu)[0] is not None and ("major" not in pu.lower() or ms): return True
    return bool(ms) and bool(re.fullmatch(r"(?i)[a-z ]+ major", pu.strip(". ")))

for c in taken:
    ms = [(f"major {major['name']}: " if MAJOR2 else "") + LABEL.get(s, s) for (cc, s), v in m.items() if cc == c and v.value() > 0.5]
    for i_, mn in enumerate(MINORS):
        lab_ = {sl["id"]: sl.get("label", sl["id"]) for sl in mn["slots"]}
        ms += [f"{_kind(mn)} {mn['name']}: {lab_.get(s, s)}" for (cc, s), v in MM[i_].items() if cc == c and v.value() > 0.5]
    if c in EXTRA_MAJOR and EXTRA_MAJOR[c].value() > .5: ms.append("major: extra course so 7 count only for this major (catalogue p.12)")
    for i_, mn in enumerate(MINORS):
        if c in EXTRA_MINOR[i_] and EXTRA_MINOR[i_][c].value() > 0.5:
            ms.append(f"{_kind(mn)} {mn['name']}: extra course so {7 if mn.get('is_major') else 3} count only for this {_kind(mn)} (catalogue p.12)")
    if CERT:
        lab_ = {sl["id"]: sl.get("label", sl["id"]) for sl in CERT["slots"]}
        ms += [f"certificate {CERT['name']}: {lab_.get(s, s)}" for (cc, s), v in CM.items() if cc == c and v.value() > 0.5]
    if c in PH: ms.append(("" if PH[c]["program"] == major.get("id") else "major " if MAJOR2 and PH[c]["program"] == MAJOR2.get("id") else "minor ") + f"{PH[c]['program']}: {PH[c]['label']}")
    ks = [a for (cc, a), v in k.items() if cc == c and v.value() > 0.5]
    sk = [s for s in ["W1", "W2", "S", "CP", "QL", "HW"] if s in areas(c)]
    conf = (CORE.get(c) or {}).get("catalogue_conflict", [])
    _open = [pu for pu in (PREREQ.get(c) or {}).get("unparsed", []) if not _met_by_plan(pu, ms)]
    if _open: conf = conf + ["check prereq: " + "; ".join(_open)]
    rows.append((c, units(c), ms, ks, sk, conf))
HEAVY_MSG = None
if OVER is not None and OVER.value() and OVER.value() > 1e-6:
    HEAVY_MSG = f"HEAVY: these programs need about {OVER.value():g} more Fall/Winter units than fit in " + ("four years" if START == 0 else "the terms left before the end of Year 4") + " at the normal load of 4 units a term."
_NM2 = len((MAJOR2 or {}).get("unparsed", []))  # the second major's own lines count too (they are listed under ADVISOR NOTES)
if major.get("unparsed") or _NM2:
    print(f"WARNING: {len(major.get('unparsed', [])) + _NM2} requirement line(s) of {'your majors' if _NM2 else 'this major'} are NOT modelled, so the free-course figure below is an UPPER LIMIT, not an estimate. Details under ADVISOR NOTES.")
if major.get("id") == "education-secondary-ba" and not MAJOR2:
    print("WARNING: the catalogue requires a second major in a liberal arts teaching subject for Secondary Education. That second major is NOT included, so the free-course figure below is an UPPER LIMIT for the education courses alone (a second major of about 10 courses would reduce it, less any overlap).")
print(f"MAJOR: {major['name']}   a major course may also count for a Core Knowledge area: {'yes (open Registrar question)' if A1 else 'no'}   math placement = {MATH}")
for mn in MINORS: print(f"{'SECOND MAJOR' if mn.get('is_major') else 'MINOR'}: {mn['name']}")
if CERT: print(f"CERTIFICATE: {CERT['name']}")
for c_, ph in PH.items(): print(f"PLACEHOLDER {c_}: {ph['label']}")
print("(Knowledge and Skills columns use the catalogue's Hanover Core area codes, listed in the catalogue, PDF p.28; SM/SL = science and mathematics.)")
print(f"{'course':10} {'units':5} {'counts toward (major or minor)':36} Knowledge  Skills            conflict")
for c, u, ms, ks, sk, conf in sorted(rows, key=lambda r: (not r[2], r[0])):
    print(f"{c:10} {u:<5} {','.join(ms)[:35]:36} {','.join('SM/SL' if k_ == 'SMSL' else k_ for k_ in ks):10} {','.join(sk):17} {','.join(conf)}")
NOTMOD = len(major.get("unparsed", [])) + _NM2
print(f"units used = {used:g}" + (" (incl. First-Year Seminar 0.5)" if FY_U else " (First-Year Seminar waived)") + f"   FREE COURSES = {35 - used:g}" + (f"  (AT MOST: {NOTMOD} requirement line(s) of {'your majors' if _NM2 else 'this major'} are NOT modelled - see ADVISOR NOTES)" if NOTMOD else ""), flush=True)

_TERM_TOTALS = []  # (units shown, normal load) of each printed term
LOAD_OUT = {}  # the terms that need the advisor's approval and the terms that cost extra tuition, written by the pass that found the plan
# --- Term schedule (engine/termsched.py) ---
sys.path.insert(0, "engine")
sched_rows, sched_notes, SECS = None, [], {}
LATE = {}  # course -> deadline rule whose window had passed before the start term (filled by the scheduler)
PW_ROWS, PW_LEFT = [], []
if PATHWAY:
    _KL = {"FALL": "Fall", "WINTER": "Winter", "MAY": "Spring/May"}
    print("\nTERM PLAN (a program partly at another school: Hanover terms are filled; the years away are one block; Year 1 is a suggested order)")
    _shown_away = False
    # Pass 1: each Hanover term's courses and its 2026-27 sections (as for every other major)
    _pw_terms = []
    for t_ in range(START, 12):
        if t_ // 3 + 1 in PATHWAY["away_years"]: _pw_terms.append((t_, None, None)); continue
        here = ([] if t_ else ["FY 101"]) * (START == 0) + [c for c in taken if (c, t_) in PW_Z and PW_Z[c, t_].value() > 0.5]
        _sx = []
        for c_, w_, m_, s_, lw_ in _pwit.get(t_, []):
            if s_ is None or (w_.value() or 0) < 0.5: continue
            l_ = next((l for a, l in lw_ if (a.value() or 0) > 0.5), None)
            _sx.append({"course": c_, "section": s_["sec"], "lab": l_["sec"] if l_ else None, "meet": m_,
                        "text": f"{c_} {s_['sec']} {_meet_text(m_)}" + (f" + lab {l_['sec']} {_meet_text(l_['meet'])}" if l_ else "")})
        _pw_terms.append((t_, here, _sx))
    PW_LEFT = [c for c in taken if c in PW_OVER and (PW_OVER[c].value() or 0) > 0.5]
    # Pass 2: own-choice units fill the room each Hanover term has left at a normal load, earliest term first; what is left has
    # no term (Dec 5 2026, ChatGPT review: the card said the overlap reading "fits in four years" with 3 required and 3.5
    # own-choice units unplaced, and a student starting in Spring was shown no Spring term)
    _fleft = max(0.0, 35 - sum(units(c) for c in taken) - FY_U - EXTRA - TRANSFER)
    for t_, here, _sx in _pw_terms:
        if here is None:
            if not _shown_away:
                _ac = [c for c in taken if c in _AWAY]
                ys = PATHWAY["away_years"]
                print(f"  Years {ys[0]}-{ys[-1]} {PATHWAY['away_label']} {_ENTRY0 + ys[0] - 1}-{str(_ENTRY0 + ys[-1])[2:]}: {PATHWAY['away_text']}" + (f"; also {', '.join(_ac)} (counts toward the major)" if _ac else ""))
                _shown_away = True
            continue
        cap = 1.0 if t_ % 3 == 2 else 4.0
        u = sum(0.5 if c == "FY 101" else units(c) for c in here)
        fr = min(_fleft, max(0.0, cap - sum(0.5 if c == "FY 101" else units(c) for c in here if not _extra_load(c))))
        fr = min(__import__("math").ceil(_fleft), int(max(0.0, cap - sum(0.5 if c == "FY 101" else units(c) for c in here if not _extra_load(c))) + 1e-9)); _fleft = max(0, _fleft - fr)
        if not here and not fr: continue
        cal = _ENTRY0 + t_ // 3 + (0 if t_ % 3 == 0 else 1)
        PW_ROWS.append({"kind": _KL[_KN[t_ % 3]], "year": t_ // 3 + 1, "calendar": cal, "courses": here, "free": fr, "sections": [{k_: e_[k_] for k_ in ("course", "section", "lab")} for e_ in _sx], "_sx": _sx})
        print(f"  Year {t_ // 3 + 1} {_KL[_KN[t_ % 3]]:10} {cal}: {', '.join(here) or '-':58}  {u:g} required + {fr:g} free = {u + fr:g} units" + (f" (normal load is {cap:g})" if u + fr > cap + 1e-9 else "")); _TERM_TOTALS.append((u + fr, cap))
        if _sx: print("      sections: " + " | ".join(e_["text"] for e_ in _sx))
    PW_FREE_NOTERM = _fleft
    print(f"PATHWAY UNPLACED: {sum(units(c) for c in PW_LEFT):g} required units ({', '.join(PW_LEFT)}); {PW_FREE_NOTERM:g} free units")
    from termsched import evidence_notes as _evidence
    for r_ in PW_ROWS:  # what the schedules say about the Hanover courses in the later years (Dec 4 2026: NUR courses ran only in 2026-27)
        for c in r_["courses"]:
            if c != "FY 101": sched_notes += _evidence(c, r_["kind"], r_["calendar"], r_["calendar"] - (0 if r_["kind"] == "Fall" else 1))
    if PW_LEFT: print(f"  Not placed in a Hanover term: {', '.join(PW_LEFT)} (see 'Courses that do not fit yet' in ADVISOR NOTES)")
elif major.get("no_term_plan"): print("\n(No term plan: this pathway has its own sequence; see ADVISOR NOTES.)")
_usual = 4 * sum(1 for t_ in range(START) if t_ % 3 != 2 and not (PATHWAY and t_ // 3 + 1 in PATHWAY["away_years"]))  # normal Fall/Winter load already past
_usual_hi = _usual + sum(1 for t_ in range(START) if t_ % 3 == 2 and not (PATHWAY and t_ // 3 + 1 in PATHWAY["away_years"]))
_entered_units = _done_units() + TRANSFER
_few_courses_entered = START > 0 and _entered_units < _usual - 2
if "--no-schedule" not in sys.argv and not major.get("no_term_plan"):
    from termsched import schedule as _schedule, LANG_LATE as _LANG_LATE
    ENTRY = int(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--entry-year=")), 2026))
    _major_set = [c for c in taken if sum(v.value() for (cc, _), v in list(m.items()) + [item for alloc in MM for item in alloc.items()] if cc == c) > 0.5 or c in PH and PH[c]["program"] in {major["id"], *(mn["id"] for mn in MINORS)} or any(c in ex and ex[c].value() > .5 for ex in [*EXTRA_MINOR, EXTRA_MAJOR])]  # all major and minor courses, including extras
    _dual_core = [c for c, u, ms, ks, sk, conf in rows if c in _major_set and (ks or sk)]  # actual selected major + Core roles, not merely catalogue eligibility
    _core_only = [c for c, u, ms, ks, sk, conf in rows if c not in _major_set and (ks or sk)]
    _major_ids = [major.get("id")] + ([MAJOR2.get("id")] if MAJOR2 else [])
    _rec2 = json.load(open("data/2026-27/major-recommended.json")).get(MAJOR2.get("id"), {}).get("courses", []) if MAJOR2 else []
    _schedule_rec = [c for c in set(_REC + _rec2) if c in _major_set]
    _wl = [cc for (cc, a), v in k.items() if a == "WL" and v.value() > 0.5]
    _w1 = [cc for cc in taken if "W1" in areas(cc)]
    # unnamed items that are several 0.25-unit terms (applied lessons, ensembles; catalogue p.142) are spread one term at a time
    _spread = {c_: round(ph["units"] / 0.25) for c_, ph in PH.items() if c_.startswith("MUS ") and "0.25" in ph["label"] and ph["units"] > 0.25}
    _mlessons = [c_ for c_ in _spread if "major area" in PH[c_]["label"]]
    # a named course the program requires more than once (THR 051 four times, PHY 301 twice) is planned once per time, each in
    # its own term, so its extra units sit in real terms instead of being taken out of the 35
    _total = 35 - EXTRA + sum(units(c_) * (n_ - 1) for c_, n_ in REPEAT.items())
    from termsched import HAS_LAB as _HAS_LAB
    SECS = {}  # 2026-27 terms: the chosen section (and lab) of each course, no two at the same time
    _abroad = [int(a.split("=", 1)[1]) for a in sys.argv if a.startswith("--abroad=")]
    # catalogue line 386: "All majors must, during their senior year, complete a senior culminating experience" -> Year 4 only
    _culm = lambda sl: sl.get("id") == "culminating" or "culminating experience" in (sl.get("label") or "").lower()
    _capstones = {cc for prog, alloc in [(major, m)] + [(mn, MM[i_]) for i_, mn in enumerate(MINORS) if mn.get("is_major")] for sl in prog["slots"] if _culm(sl) for (cc, sid), v in alloc.items() if sid == sl["id"] and v.value() > .5}
    _edit = dict(capstones=_capstones, abroad=_abroad, early_graduation="--early-graduation" in sys.argv, current_schedule=BASELINE, explore_cap=json.loads(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--explore-cap=")), "null")), language_year=int(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--language-year=")), 1)), moves=[a.split("=", 1)[1] for a in sys.argv if a.startswith("--move=")], dual_core=_dual_core, core=_core_only, major_ids=_major_ids, avoid_schedules=[json.loads(a.split("=", 1)[1]) for a in sys.argv if a.startswith("--avoid-schedule=")])
    # Try even pacing with fixed work; standard placement keeps the chosen pace when that work is exhausted.
    _pace_work, _pace_limited = [100], False
    _trials = [(g, load) for load in (False, True, "tuition") for g in ([2, "best", False] if MINORS and START == 0 and not BASELINE and "--no-second-look" not in sys.argv else [None, False])]
    for _goal, _load in _trials:
        if _pace_limited and _goal is not False: continue
        SECS = {}
        sched_rows, sched_notes = _schedule(taken, units, PREREQ, PLACEMENT_OK, ENTRY, _total, _major_set, _schedule_rec, _wl, _w1, overload=_load, program_spread=_goal, pace_work=_pace_work, spread=_spread, major_lessons=_mlessons, repeat=REPEAT, major_id=major.get("id"), programs=[mn.get("id") for mn in MINORS], done=DONE_SET, start=START, done_units=_done_units() + TRANSFER - (0.5 - FY_U), late_out=LATE, done_times=DONE_TIMES, sections_out=SECS, load_out=LOAD_OUT, few_courses_entered=_few_courses_entered, **_edit)
        if sched_notes == ["PACE LIMIT"]: _pace_limited = True
        if sched_rows is not None: break
    if sched_rows and (_pace_limited or MINORS and _goal == "best"):
        _years = [sum(units(c.split(" (")[0]) if " (" not in c or c.split(" (")[0] in REPEAT else .25 for (k,y,cal),cs,fr in sched_rows if y == yr for c in cs if c.split(" (")[0] in _major_set) for yr in range(4)]
        sched_notes.append("PROGRAM SPREAD: Major and minor units by year: " + " / ".join(f"{u:g}" for u in _years) + "; " + ("A more even plan was not found in time; this plan uses the standard order for your pace." if _pace_limited else "The required course order, offered terms and load limits do not allow a spread of 2 or less without adding a late 100-level course. Ask your advisor about another course choice."))
    print("\nTERM PLAN (courses by term; where a Core area has many options the course shown is one example choice; 'free' = units left for the student's own choices, spread so each Fall and Winter has at least 3 units)")
    if sched_rows:
        for (kind, yr, cal), here, fr in sched_rows:
            cap = 1.0 if kind == "Spring/May" else 4.0
            u = sum(0.5 if c == "FY 101" else units(c.rsplit(" (", 1)[0]) if c.endswith(")") and c.rsplit(" (", 1)[0] in REPEAT else 0.25 if c.endswith(")") else units(c) for c in here)
            print(f"  Year {yr + 1} {kind:10} {cal}: {', '.join(here) or '-':58}  {u:g} required + {fr:g} free = {u + fr:g} units" + (f" (normal load is {cap:g})" if u + fr > cap + 1e-9 else "") + (" · Study abroad" if yr * 3 + ["Fall", "Winter", "Spring/May"].index(kind) in _abroad else "")); _TERM_TOTALS.append((u + fr, cap))
            if SECS.get((kind, yr, cal)):  # 2026-27: the Registrar's final schedule
                print("      sections: " + " | ".join(e_["text"] for e_ in SECS[(kind, yr, cal)]))
            else:
                _lc = [c_ for c_ in here if c_.rsplit(" (", 1)[0] in _HAS_LAB]
                if _lc: print("      lab: " + ", ".join(_lc) + " (register for one lab section that goes with your lecture section)")
    else:  # say why right under the heading, not only in the notes
        print("  (none: " + next((n_.replace("SCHEDULE: ", "") for n_ in (sched_notes or []) if n_.startswith("SCHEDULE:")), "no four-year placement fits; see ADVISOR NOTES") + ")")

# --- Machine-readable plan for the independent oracle (tests/oracle/check_plan.py) ---
# Same-term Senior Theses: the record holds only courses and the term; plan_text builds the student sentence from those fields.
TWO_THESES = [{"kind": k_, "calendar": cal_, "courses": th_} for (k_, yr_, cal_), here_, fr_ in (sched_rows or [])
              for th_ in [[c_ for c_ in here_ if "senior thesis" in ((CATALOGUE_COURSES.get(re.sub(r" \(\d+/\d+\)$", "", c_)) or {}).get("title") or "").lower()]] if len(th_) > 1]
_PJ = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--plan-json=")), None)
if _PJ:
    def requirement_need(sl):
        n = len(sl.get("courses", [])) if sl["type"] == "all" else sl.get("n")
        if sl["type"] == "choose_group" and n is None:
            sizes = {len(g) for g in sl.get("groups", [])}
            n = sizes.pop() if len(sizes) == 1 else None
        if n is None: return None
        pool = sl.get("departments") or ([sl["department"]] if sl.get("department") else [])
        level = sl.get("only_level") or sl.get("min_each_level")
        return f"{n} course{'s' if n != 1 else ''}" + (" from " + ", ".join(pool) if pool else "") + (f" at the {level}-level" + (" or above" if not sl.get("only_level") else "") if level else "")
    def display_program(prog, allocations, role, extra=()):
        groups = [{"label": sl.get("label") or sl["id"].replace("-", " "),
                   "need": requirement_need(sl), "courses": [c for (c, slot), value in allocations.items() if slot == sl["id"] and value.value() > .5]}
                  for sl in prog["slots"]]
        if extra: groups.append({"label": "Additional courses required for this program", "need": f"{len(extra)} course{'s' if len(extra) != 1 else ''}", "courses": list(extra)})
        placeholders = [c for c, ph in PH.items() if ph["program"] == prog["id"] and c in taken]
        if placeholders: groups.append({"label": "Required choices", "need": f"{len(placeholders)} course{'s' if len(placeholders) != 1 else ''}", "courses": placeholders})
        return {"role": role, "name": prog["name"], "groups": [g for g in groups if g["courses"]]}
    programs = [display_program(major, m, "M1", [c for c,v in EXTRA_MAJOR.items() if v.value() > .5])]
    for i_, mn in enumerate(MINORS):
        role = "M2" if mn.get("is_major") else ("MI" if N_MINORS == 1 else f"MI{i_ + 1}")
        programs.append(display_program(mn, MM[i_], role, [c for c, v in EXTRA_MINOR[i_].items() if v.value() > .5]))
    if CERT: programs.append(display_program(CERT, CM, "CT"))
    json.dump({
        "early_graduation": "--early-graduation" in sys.argv,
        "study_abroad": [int(a.split("=", 1)[1]) for a in sys.argv if a.startswith("--abroad=")],
        "programs": programs,
        "replacement_choices": {c: sorted({n for allocation in [m, *MM, CM] for code, slot in allocation if code == c for (n, sid), v in allocation.items() if sid == slot and v.value() > .5}) for c in BASELINE if c not in taken},
        "course_units": {**{c: units(c) for c in taken}, "FY 101": .5},
        "core_groups": [{"area": a, "courses": [c for c, u, ms, ks, sk, conf in rows if a in ks + sk]} for a in ["LA", "HS", "PP", "RP", "SMSL", "WL", "W1", "W2", "S", "CP", "QL", "HW"]],

        "major_spec": sys.argv[1], "major_id": major.get("id"), "track": track, "math": MATH,
        "major_knowledge_overlap": A1, "multi_knowledge": not A2,
        "entry_year": int(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--entry-year=")), 2026)),
        "taken": taken,
        "major_extra": [c for c,v in EXTRA_MAJOR.items() if v.value() > .5],
        "half_added": sorted({c for cs in HALF_ADDED for c in cs}) if HALF_ADDED is not None else None,
        "major_slots": [[cc, s] for (cc, s), v in m.items() if v.value() > 0.5],
        "minors": [{"spec": MINOR_PATHS[i_], "id": mn["id"], "slots": [[cc, s] for (cc, s), v in MM[i_].items() if v.value() > 0.5],
                    "extra": [cc for cc, v in EXTRA_MINOR[i_].items() if v.value() > 0.5]} for i_, mn in enumerate(MINORS) if not mn.get("is_major")],
        "major2": {"spec": _M2P, "id": MAJOR2["id"], "track": MAJOR2["track"], "slots": [[cc, s] for (cc, s), v in MM[-1].items() if v.value() > 0.5],
                   "extra": [cc for cc, v in EXTRA_MINOR[-1].items() if v.value() > 0.5]} if MAJOR2 else None,
        "certificate": {"spec": CERT_PATH, "id": CERT["id"], "slots": [[cc, s] for (cc, s), v in CM.items() if v.value() > 0.5]} if CERT else None,
        "placeholders": {c_: ph for c_, ph in PH.items()},
        "knowledge": [[cc, a] for (cc, a), v in k.items() if v.value() > 0.5],
        "baseline_free": 35 - TRANSFER - FY_U - _done_units() - sum((units(c.split(" (")[0]) if c.split(" (")[0] in REPEAT else .25) if " (" in c else units(c) for c, t in BASELINE.items() if c != "FY 101" and c not in DONE_SET and (int(t[0])-1)*3 + ["Fall", "Winter", "Spring"].index(t[2:]) >= START) if BASELINE else None,
        "units_used": used, "extra_units": EXTRA,
        "terms": None if sched_rows is None else [{"kind": kind, "year": yr + 1, "calendar": cal, "courses": here, "free": fr,
                                                    "sections": [{k_: e_[k_] for k_ in ("course", "section", "lab")} for e_ in SECS.get((kind, yr, cal), [])]} for (kind, yr, cal), here, fr in sched_rows],
        "no_term_plan": bool(major.get("no_term_plan")) or "--no-schedule" in sys.argv,
        "two_theses": TWO_THESES, "pathway": {"terms": [{k_: v_ for k_, v_ in r_.items() if k_ != "_sx"} for r_ in PW_ROWS], "not_placed": PW_LEFT, "away": [c for c in taken if c in _AWAY]} if PATHWAY else None,
        "over_four_years": ((OVER.value() or 0) if OVER is not None else 0) if sched_rows is None else 0,
        "load_approval": LOAD_OUT.get("approval", []), "load_tuition": LOAD_OUT.get("tuition", []),  # [{"kind","calendar"}]; the checker recomputes both from the terms
        "winter_load_unknown": START % 3 == 2,
        "closed_flagged": [c for c in CLOSED if x[c].value() > 0.5],
        # the course set is valid but no four-year term placement exists (the plan says so and shows no terms)
        "no_schedule_fit": sched_rows is None and not major.get("no_term_plan") and "--no-schedule" not in sys.argv,
        "schedule_failure": next((n_.split(": ",1)[1] for n_ in sched_notes if n_.startswith(("MOVE: ","SCHEDULE: "))), "") if sched_rows is None else "",
        "hanover_start": HSTART or _FY_ENTRY, "hanover_start_term": HSTART_TERM,
        "transfer_core": TCORE, "done": DONE, "done_times": {c_: _done_times(c_) for c_ in DONE if _done_times(c_) > 1}, "transfer_units": TRANSFER, "start_index": START, "fy_units": FY_U,
        "late": LATE, "language_late": [c for c, w in LATE.items() if w == _LANG_LATE],
        "early_standing": [n_.split(": ", 1)[1].split(" is planned in ")[0] for n_ in (sched_notes or []) if n_.startswith("BEFORE CLASS STANDING: ")],  # placed before the class standing, flagged (last resort)
    }, open(_PJ, "w"), indent=1)

# --- Advisor notes: everything in this plan that rests on an assumption or an open question ---
AREA_NAME = {"LA": "Literary and Artistic Perspectives (LA)", "HS": "Historical and Social Perspectives (HS)", "PP": "Philosophical Perspectives (PP)",
             "RP": "Religious Perspectives (RP)", "SM": "Scientific, Mathematical and Algorithmic Methods (SM)", "SL": "science with a lab (SL)",
             "WL": "World Languages (WL)", "W1": "first-level Writing (W1)", "W2": "second-level Writing (W2)", "S": "Speaking (S)",
             "CP": "Cultural Perspectives (CP)", "QL": "Quantitative Literacy (QL)", "HW": "Health and Wellness (HW)"}  # catalogue PDF p.28 Core list
notes = []
_ALLOC = [(major, m)] + [(mn, MM[i_]) for i_, mn in enumerate(MINORS) if mn.get("is_major")]  # each major with its own allocation (first and second)
if any(p_.get("id") == "economics-ba" and any(c == "PSY 217" and v.value() > .5 for (c, _), v in a_.items()) for p_, a_ in _ALLOC):
    # rulings.md 2026-11-21 (Agust, Economics faculty): the department accepts PSY 217 as the statistics prerequisite for ECO 461
    notes.append("OTHER CONDITIONS: PSY 217 counts for the statistics requirement. The ECO 461 entry lists ECO 257 or MAT 217, but the Economics department accepts PSY 217 as its statistics prerequisite (department ruling, Nov 21, 2026).")
_PETITION = {"german-ba", "german-studies-ba", "gender-studies-ba", "gender-studies-minor", "film-studies-minor", "environmental-studies-minor", "race-and-ethnic-studies-minor", "world-religions-minor", "sustainability-studies-ba"}
for prog in [major, *MINORS]:
    if prog.get("id") in _PETITION: notes.append(f"OTHER CONDITIONS: {prog['name']}. Other courses by petition are not planned.")
for _ths in (p_ for p_ in (major, MAJOR2) if p_ and p_.get("id") == "theological-studies-ba"):  # first or second major (Codex, PR 94)
    for sl in _ths["slots"]:
        if sl["id"] in {"49", "50", "51", "52"}: notes.append(f"OTHER CONDITIONS: {sl['label']}. Special Topics courses THS 260 and 360 may fill this area if the department designates them (catalogue p.177). Ask the department.")
    # THS 471 is required: its entry says "Required of majors" (p.182); it is one of the major's "four others" (p.177), so the total stays 9
    notes.append("OTHER CONDITIONS: THS 471 Senior Thesis is planned because its course entry says it is required of majors (catalogue p.182). It counts as one of the major's four other courses, so the major is still 9 courses.")
for codes, subject in [({"BIO 308", "BIO 309", "BIO 380"}, "BIO 308, 309 and 380"), ({"CHE 308", "CHE 309"}, "CHE 308 and 309")]:
    if codes & set(taken): notes.append(f"OTHER CONDITIONS: No more than 1 unit in total from {subject} counts toward graduation (catalogue). Ask your advisor before adding more.")
_BYPASS = [("CHE 185", "CHE 161", 73), ("CS 223", "CS 220", 84), ("FRE 218", "FRE 217", 112), ("GER 218", "GER 217", 118), ("SPA 219", "SPA 217", 168), ("MAT 122", "MAT 121", 139), ("PHY 185", "PHY 161", 151), ("PHY 186", "PHY 162", 151)]
_required_codes = {c for prog in [major, *MINORS] for sl in prog["slots"] for c in sl.get("courses", [])}
for higher, lower, page in _BYPASS:
    if lower in _required_codes: notes.append(f"BY-PASS CREDIT: if you place directly into {higher} and earn a B or better, you can get credit for {lower} from the Registrar (catalogue p.{page}). Enter it as a completed course.")
if "GER 218" in _required_codes: notes.append("BY-PASS CREDIT: if you place directly into a German course above GER 218 and earn a B or better, you can get credit for GER 218 from the Registrar (catalogue p.118). Enter it as a completed course.")
if {major.get("id"), (MAJOR2 or {}).get("id")} & {"engineering-bs", "engineering-science-ba"} and {"PHY 161", "PHY 185"} & DONE_SET:
    notes.append("OTHER CONDITIONS: Late-entry Engineering students can petition SAAC to substitute PHY 161 and PHY 185 for PHY 162 and PHY 186 (catalogue p.99). This plan does not assume the petition is approved.")
if used > 35: notes.append(f"MORE THAN 35 UNITS: Your selected programs need {used:g} units, {used-35:g} more than the 35-unit degree minimum. {'Remove a minor' if N_MINORS else 'Choose one major' if MAJOR2 else 'Review the required courses with your advisor'} to reduce the required units, or ask your advisor about overload approval, summer courses or a later graduation term.")
if START % 3 == 2:
    from plan_text import WINTER_LOAD_NOTE
    notes.append("WINTER LOAD UNKNOWN: " + WINTER_LOAD_NOTE)
if LOWMATH:
    _hf = sorted(c for c in HEAVY_FREE if x[c].value() > 0.5)
    notes.append("MATH PLACEMENT: the placement is below calculus, so this plan does not use Math, Computer Science, Physics, Chemistry, Data Science, statistics or logic courses as Hanover Core choices; courses the major or a minor requires stay."
                 + (f" Kept because nothing else fits: {', '.join(_hf)}." if _hf else ""))
    # Heavy terms (owner decision, Dec 3 2026): a student placed below calculus starts calculus late, so a major that needs it
    # can stack calculus with other required math and science courses in one term. The courses are required and stay; the
    # plan says so, and names the BA version of the major when its requirements list fewer calculus-level Math courses.
    if sched_rows:
        _q = lambda c: dept(c) in ("MAT", "PHY", "CHE", "CS", "ENGR", "DSCI") and c != "MAT 101"
        _hv = [(f"Year {yr + 1} {kind} {cal}", [c for c in here if _q(c)]) for (kind, yr, cal), here, fr in sched_rows
               if kind != "Spring/May" and any(c in ("MAT 121", "MAT 122") for c in here) and sum(1 for c in here if _q(c)) >= 3]  # calculus itself, not every term of a math major
        if _hv:
            import os as _os2
            _alt = ""
            if major.get("id", "").endswith("-bs"):
                _bid = major["id"][:-3] + "-ba"
                _bp = next((f_ for f_ in (f"data/2026-27/majors/{_bid}.json", f"data/2026-27/majors-auto/{_bid}.json") if _os2.path.exists(f_)), None)
                _cm = lambda d_: {c for c in re.findall(r"MAT \d{3}", json.dumps(d_.get("slots", []))) if _matnum(c) >= 121}
                if _bp:
                    _ba = json.load(open(_bp))
                    if len(_cm(_ba)) < len(_cm(major)):
                        _alt = f" The {_ba['name']} lists fewer calculus-level Math courses; ask your advisor whether it is a better fit."
            notes.append("HEAVY TERMS: because the math placement is below calculus, calculus starts late and lands in the same term as other required math and science courses: "
                         + "; ".join(f"{lab} ({', '.join(cs)})" for lab, cs in _hv[:3]) + ". These courses are required, so the plan keeps them; talk to your advisor before registering." + _alt)
ENTRY = int(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--entry-year=")), 2026))
_CY = HSTART or ENTRY  # the catalogue year is the year of the first term AT HANOVER (a transfer student's later)
if _CY < 2026:
    notes.append(f"CATALOGUE YEAR: you first enrolled at Hanover in Fall {_CY}. The catalogue says the Hanover Core and degree requirements that apply to you are those of the catalogue for the year you first enrolled ({_CY}-{str(_CY + 1)[2:]}), and the major's requirements are those of the catalogue in effect when the major was declared (catalogue p.1). This plan uses the 2026-27 catalogue only. Check every difference with your advisor or the Registrar.")
for c_ in sorted(c for c in CLOSED if x[c].value() > 0.5):
    _r = json.load(open("data/2026-27/not-open.json"))["rules"][c_]
    notes.append(f"CATALOGUE CONFLICT: {c_} is planned because these programs require it, but the catalogue says \"{_r['catalogue']}\" and the student has done {', '.join(sorted(_NOT_OPEN[c_] & DONE_SET))}. Ask the department whether the completed course counts in its place or whether {c_} may be taken.")
if TCORE:
    notes.append("TRANSFER CREDIT FOR THE CORE: " + ", ".join(f"{AREA_NAME.get(a_, a_)}" + (f" x{n_}" if n_ > 1 else "") for a_, n_ in sorted(TC.items()))
                 + f" ({len(TCORE)} unit(s), counted toward the 35). The plan does not schedule another course for an area already filled this way."
                 + (" One World Languages unit does not finish the two-course sequence, so the plan still schedules both courses; ask the Registrar whether the transfer course counts as the first." if TC["WL"] == 1 else ""))
_progs = [("major", major["name"], {c for c in universe if pulp.value(in_major[c]) and pulp.value(in_major[c]) > 0.5})]
_progs += [(_kind(mn), mn["name"], {c for c in universe if pulp.value(im[c]) and pulp.value(im[c]) > 0.5}) for mn, im in zip(MINORS, in_minor)]
for kind_, name_, cs_ in _progs:
    tr_ = sorted(cs_ & TCOURSES)
    need_ = -(-len(cs_) // 2); here_ = len(cs_) - len(tr_)
    if cs_ and here_ < need_:
        notes.append(f"AT LEAST HALF AT HANOVER: the {name_} {kind_} needs at least {need_} of its {len(cs_)} courses taken at Hanover (catalogue p.{8 if kind_ == 'major' else 11}: at least 50 percent). "
                     f"This plan has {here_}, because {len(tr_)} were taken elsewhere ({', '.join(tr_)}). At least {need_ - here_} more must be taken at Hanover in place of {'a transferred one' if need_ - here_ == 1 else 'transferred ones'}. "
                     f"Ask the Registrar and the department which, or ask the chat to add the Hanover course{'s' if need_ - here_ > 1 else ''} you need and see how many classes of your own choice that uses up.")
    elif HALF and tr_:
        notes.append(f"HANOVER COURSES ADDED: this plan counts {here_} of the {len(cs_)} {name_} {kind_} courses at Hanover ({', '.join(sorted(cs_ - TCOURSES))}), which meets the catalogue's 50 percent rule (p.{8 if kind_ == 'major' else 11}). "
                     f"A transferred course that no longer counts toward the {kind_} still counts toward the 35 units needed to graduate. Confirm the choice of courses with the Registrar and the department.")
if DONE or TRANSFER or START:
    _T = ["Fall", "Winter", "Spring/May"]
    _counts = {c: (ms or ks) for c, u, ms, ks, sk, conf in rows}
    _only35 = [c for c in DONE if c in _counts and not _counts[c] and not any(s_ in areas(c) for s_ in ("W1", "W2", "S", "CP", "QL", "HW"))]
    notes.append(f"ALREADY STARTED: planning from {_T[START % 3]} of Year {START // 3 + 1}. Completed or in progress ({len(DONE)} course(s), "
                 f"{_done_units():g} {'unit' if _done_units() == 1 else 'units'}): {', '.join(c_ + (f' ({_done_times(c_)} times)' if _done_times(c_) > 1 else '') for c_ in DONE) or 'none'}" + (f"; plus {TRANSFER:g} unit(s) of other accepted credit" if TRANSFER else "")
                 + ". Each counts wherever it fits best; the term plan shows only the courses still to take."
                 + (" The First-Year Seminar is assumed done (or waived for a transfer student)." if START > 0 else ""))
    if _few_courses_entered:
        _start_term = {"Fall": "Fall Term", "Winter": "Winter Term", "Spring/May": "Spring Term"}[_T[START % 3]]
        _usual_range = f"{_usual}–{_usual_hi} units, 4 in each Fall and Winter Term and a 1-unit course in each Spring Term" if _usual_hi > _usual else f"{_usual} units, 4 in each Fall and Winter Term"
        notes.append(f"FEW COURSES ENTERED: {_entered_units:g} units were entered. A student starting {_start_term} of Year {START // 3 + 1} with a normal load has usually finished {_usual_range} (catalogue p.14). "
                     "If you have taken courses you did not list, add them: every course counts toward the 35 units you need to graduate. If your list is already complete, the rest may not fit by the end of Year 4. Ask your advisor.")
    if _only35: notes.append("COUNTS ONLY TOWARD THE 35 UNITS: " + ", ".join(_only35) + " (already taken; no requirement of these programs or the Core uses it). It is one of the student's free choices.")
    _nopre = []
    for c in DONE:
        for g in (PREREQ.get(c) or {}).get("all_of", []):
            if not any(o in DONE_SET or PLACEMENT_OK.get(o) for o in g): _nopre.append(f"{c} (listed prerequisite: {' or '.join(g)})"); break
    if _unknown: notes.append("NOT IN THE 2026-27 CATALOGUE: " + ", ".join(_unknown) + f" (counted as {len(_unknown)} unit(s) toward the 35 only; it fills no requirement here). "
                              "If it is a typo, correct it. If it is a Hanover course from an earlier catalogue, ask the Registrar what it counts as now.")
    _below = sorted(o for o in BELOW_DONE if x[o].value() > 0.5)
    if _below: notes.append("PLANNED BELOW A COMPLETED COURSE: " + "; ".join(f"{o} is a prerequisite of {BELOW_DONE[o]}, which is already done" for o in _below) + ". No other course fills its requirement in this plan; ask the advisor whether the completed course can count instead.")
    if _nopre: notes.append("TAKEN WITHOUT THE LISTED PREREQUISITE: " + "; ".join(_nopre) + ". Not a problem for the plan (the course is done), but check with the advisor that later courses that build on it are fine.")
def _prog_of(ms):  # which programs a course counts toward, from its requirement labels
    out = []
    for lab in ms:
        nm = "a minor" if lab.startswith("minor ") else "the certificate" if lab.startswith("certificate ") else "the major"
        if nm not in out: out.append(nm)
    return " and ".join(out)
used_a1 = [(c, _prog_of(ms)) for c, u, ms, ks, sk, conf in rows if ms and ks]
if used_a1:
    notes.append("OPEN RULE (Registrar): this plan counts " + ", ".join(f"{c} (toward {p_})" for c, p_ in used_a1) + " AND a Core Knowledge area. "
                 "The catalogue does not say whether that is allowed. If it is not, those courses cannot fill the Core areas, other Core courses are needed, and fewer classes are left for your own choice.")
used_a2 = [c for c, u, ms, ks, sk, conf in rows if len(ks) > 1]
if used_a2:
    notes.append("OPEN RULE (Registrar): this plan counts " + ", ".join(used_a2) + " toward TWO Knowledge areas at once. "
                 "The catalogue lists such courses under both areas but never says one course may fill both.")
elif not A2:
    notes.append("Switch --multi-knowledge was on, but this plan did not need it.")
tagfix = [(c, (CORE.get(c) or {}).get("catalogue_conflict")) for c, *_ in rows if (CORE.get(c) or {}).get("catalogue_conflict")]
for c, a in tagfix:
    notes.append(f"CATALOGUE CONFLICT: {c} - the catalogue's Core list and its course description disagree about {', '.join(AREA_NAME.get(x_, x_) for x_ in a)}. Confirm with the Registrar before relying on it.")
_mj_wl = {dept(c) for c, u, ms, ks, sk, conf in rows if ms and "WL" in areas(c)}
_pl_wl = {dept(c) for c, u, ms, ks, sk, conf in rows if "WL" in ks}
if _mj_wl and _pl_wl and not (_pl_wl & _mj_wl):
    notes.append(f"OPEN RULE (Registrar): this plan meets the Core World Language with {', '.join(sorted(_pl_wl))} 115 and 116, a language that is not the major's. "
                 f"The catalogue also lists {', '.join(sorted(_mj_wl))} courses beyond 116 as World Language courses, so a two-course sequence in the major's own language may count. "
                 "If it does, the free-course figure is up to 2 courses higher. The catalogue does not say which pairs form a sequence.")
for _d in sorted(_mj_wl):
    _lv = sorted(level(c) for c, *_ in rows if dept(c) == _d and "WL" in areas(c))
    if _lv and _lv[0] >= 200 and not any(c == f"{_d} 115" for c, *_ in rows):
        notes.append(f"PLACEMENT ASSUMED: the {_d} courses in this plan start at the {_lv[0]}-level. The catalogue sets a student's starting {_d} course by placement test. A student who places lower must add beginning or intermediate {_d} courses, which lowers the free-course figure.")
_pick = {}  # unnamed courses to choose, by the name the student sees and the catalogue's wording
for c in (c for c, *_ in rows if c in PH and not PH[c].get("minor_to_choose")):  # the minor's places are explained in MINOR TO CHOOSE
    _pick.setdefault((PH[c]["short"], PH[c]["label"]), []).append(c)
if _pick:
    notes.append("COURSE TO CHOOSE: the catalogue names no course number for these; choose each one with the department: "
                 + "; ".join(f"{len(cs)} courses shown as '{sh}' ({lb})" if len(cs) > 1 else f"'{sh}' ({lb})" for (sh, lb), cs in _pick.items()) + ".")
for c, u, ms, ks, sk, conf in rows:
    if c in PH: continue
    if c in _AWAY:
        notes.append(f"COURSE AT IVY TECH: {c} is an Ivy Tech course the catalogue names as a cognate for this major; it is taken there and has no Hanover course description.")
    elif c == "PHY 499":
        continue  # the Physics department question and its zero-unit reading are stated above
    elif c in NODESC or (c not in CATALOGUE_COURSES and c != "FY 101"):
        notes.append(f"NO CATALOGUE ENTRY: {c} is named by a program in this plan but has no course description in the 2026-27 catalogue (units assumed 1.0). Confirm with the Registrar that it is offered.")
for c, u, ms, ks, sk, conf in rows:
    if c in OFFCAMPUS and c not in DONE_SET:  # a completed course needs no travel warning
        notes.append(f"OFF-CAMPUS / TRAVEL: {c} - catalogue: \"{'; '.join(_RJ[c]['why'].values())[:180]}\". It costs travel and may need an application; the program names it and no campus course fills the same line.")
for c, u, ms, ks, sk, conf in rows:
    for pu in ((PREREQ.get(c) or {}).get("unparsed", []) if c not in DONE_SET else []):  # already taken: nothing to confirm
        if _met_by_plan(pu, ms): continue
        notes.append(f"PREREQUISITE NOT CHECKED: {c} - {pu}. Student must confirm they qualify.")
for c, u, ms, ks, sk, conf in rows:
    for a in (PREREQ.get(c) or {}).get("assumed", []):
        notes.append(f"PREREQUISITE ASSUMED: {c} - {a}")
if MAJOR2 and "education-secondary-ba" in (major.get("id"), MAJOR2.get("id")):
    teaching = MAJOR2 if major.get("id") == "education-secondary-ba" else major
    notes.append(f"TEACHING CONTENT MAJOR: this plan pairs Secondary Education with {teaching['name']} as the required liberal arts teaching content major (pp.92-93). "
                 + (f"The methods course for that subject, {METHODS}, is in the plan. " if METHODS else "The plan does not know which 33X methods course goes with that subject; the one shown is an example. ")
                 + ("" if teaching.get("id") in _DM["approved_teaching_majors"] else f"{teaching['name']} is not in the catalogue's list of approved teaching majors (Teacher Licensure Certification section). ")
                 + "Confirm the teaching requirements with the Education Department.")
notes.extend(r["note"] for r in CREDIT)
if major.get("id") == "education-secondary-ba" and not MAJOR2:
    notes.append("SECOND MAJOR REQUIRED: the catalogue says 'A dual major in a liberal arts teaching content is required' for Secondary Education (p.93) and for certification (p.92). Choose it as the second major on the form: it is not in this plan, and its own teaching requirements are not either (for example, Mathematics candidates must include MAT 339, p.138). HCplanner plans the licensure versions of this major only.")
if MINOR_TO_CHOOSE:
    notes.append(f"MINOR TO CHOOSE: this major requires a minor in an approved liberal arts area, 5-6 courses depending on the area (catalogue p.93). "
                 "This plan holds 5 places for it, shown as 'Minor course', so the classes of your own choice are already reduced. "
                 "Choose the minor on the form to see its real courses; a 6-course minor needs one more class. "
                 "No minor is needed with a second major or the Teaching Diverse Learners courses (other versions of this major on the form).")
for u in major.get("unparsed", []):
    notes.append(f"MAJOR REQUIREMENT NOT MODELLED: {u['text']} (reason: {u['reason']}). Free-course figure is an OVERESTIMATE until this is added.")
# Educator Preparation Program checkpoints (catalogue pp.91-94), printed in every Elementary and Secondary Education plan
if {major.get("id"), (MAJOR2 or {}).get("id")} & {"education-elementary-ba", "education-secondary-ba"}:  # first or second major
    notes += [  # catalogue pp.91 and 93, as three steps in the order they happen (Dec 5 2026: one long paragraph before)
        "EDUCATION STEP: 1 of 3, admission to the Educator Preparation Program. Apply from Winter of Year 1; the deadline is October 1 of Year 2 (p.91). "
        "You need it before you declare the major and before any 300- or 400-level EDU course. It asks for a GPA of at least 2.67, EDU 221 completed with "
        "'level one dispositional feedback' (the catalogue's words; ask the Education Department what it means), two interviews, and passing scores on the "
        "Praxis Core tests in Reading, Writing and Mathematics (p.93). Field experience also needs a current background check (p.91).",
        "EDUCATION STEP: 2 of 3, approval to student teach. It asks for a GPA of at least 3.0 in the major, the 300-level methods courses with a final evaluation "
        "at level two (80% effectiveness), an interview with Clinical Educators, and passing scores on the Praxis tests for your teaching subject (p.93).",
        "EDUCATION STEP: 3 of 3, licence. Student teaching completed, an interview, the major completed, and the Praxis pedagogy test 'Principles of Learning and Teaching' (p.93). "
        "The licence also needs CPR and suicide prevention training certificates (p.94)."]
if major.get("id") == "education-elementary-ba" and N_MINORS and not MAJOR2:  # "except for students who complete a second major" (catalogue-2026-27.txt line 4598)
    notes.append("APPROVED MINOR: the catalogue requires an approved content-area minor for this major (pp.91, 93); the approved list is on the program's advising sheets, not in the catalogue. Confirm the " + " and ".join(mn["name"] for mn in MINORS) + " minor with the Education Department.")
for n_ in (CERT or {}).get("notes", []):
    notes.append(f"CERTIFICATE {n_}")
if PATHWAY:
    _hu = sum(0.5 if c == "FY 101" else units(c) for c in taken + (["FY 101"] if START == 0 else []) if c not in _AWAY and c not in DONE_SET)
    _room = sum(4 if t_ % 3 != 2 else 1 for t_ in PW_TERMS)
    notes.append("PATHWAY: Nursing is 1+2+1: Year 1 at Hanover, Years 2-3 at Ivy Tech for the Associate of Science in Nursing, then Year 4 at Hanover (catalogue, Nursing). "
                 "Before Ivy Tech: at least two semesters at Hanover, and Ivy Tech's own admission requirements for its nursing degree (ask Ivy Tech; this plan does not check them). "
                 f"Year 4 is post-licensure coursework: {', '.join(PATHWAY['last_year'])} need admission to the post-licensure program, so the Ivy Tech degree and nursing licensure come first. "
                 + ("The order in Year 1 is a suggestion: the catalogue lists the cognates but not when to take them; confirm it with the Nursing director. " if START < 3 else "")
                 + ("KIP 162 needs the Nursing director's permission: ask before registering for it. " if "KIP 162" in taken and "KIP 162" not in DONE_SET else "")
                 + "The catalogue requires at least 17 units at Hanover. The 2026-27 terms use class times that do not clash on the Registrar's final schedule; register for the lab that goes with each lab course.")
    if PW_LEFT:
        _lu = sum(units(c) for c in PW_LEFT)
        notes.append(f"PATHWAY ROOM: the Hanover courses in this plan come to {_hu:g} units, but the Hanover terms left in this plan hold {_room:g} at a normal load (4 units each Fall and Winter, 1 in Spring, "
                     f"First-Year Seminar included; only activity and music courses go on top, catalogue p.14). Not placed: {', '.join(PW_LEFT)} ({_lu:g} units), which this plan still needs: without one of these options it does not finish on time. Options: a heavier term (up to 5.25 units with your advisor's approval; above 4.5 in Fall "
                     "or 5.5 in Winter and Spring together costs extra tuition), a summer course, or credit from Ivy Tech courses that transfer. Ask the Nursing director which applies.")
    if PW_FREE_NOTERM > 0:
        _nl = sum(units(c) for c in PW_LEFT)
        notes.append(f"PATHWAY FREE UNITS: {PW_FREE_NOTERM:g} units of your own choice have no term"
                     + (f"; with the {_nl:g} required units not placed, {PW_FREE_NOTERM + _nl:g} of the 35 units have no term yet" if PW_LEFT else "")
                     + ". They can come from Ivy Tech courses that transfer to Hanover, a summer course or extra Hanover courses; ask the Nursing director.")
if MAJOR2:
    notes.append(f"TWO MAJORS: {major['name']} and {MAJOR2['name']}. The catalogue allows two Bachelor of Arts majors when at least 7 courses of each count for no other program "
                 "(Completing Multiple Programs, p.12; this plan meets that) and requires a senior culminating experience in each major (p.8). "
                 "The first major must be declared no later than the Friday before Winter Term Break of the sophomore year (p.8); declare both with the Registrar.")
# Notes found missing by the Dec 3 2026 review of two-major plans (they apply to any plan):
if "ENG 471" in taken and "ENG 471" not in DONE_SET:
    notes.append("THESIS DEADLINE: ENG 471 Senior Thesis needs a proposal, with your preferred director, submitted to the English chair for approval before Winter Term registration "
                 "of your junior year (catalogue, ENG 471; due dates are announced each year).")
if sched_rows:
    # NO ROOM TO SLIP: a run of courses, each needing the one before, that fills every Fall and Winter term from its first
    # course to the end of the plan (a Spanish major starting at SPA 115: eight courses in eight terms).
    _fw = [(lab_k, here) for (lab_k, here, fr) in sched_rows if lab_k[0] != "Spring/May"]
    _pos = {c: i for i, (_, here) in enumerate(_fw) for c in here}
    _best = {}
    for c in sorted(_pos, key=_pos.get):
        _pre = [o for g in (PREREQ.get(c) or {}).get("all_of", []) for o in g if o in _pos and _pos[o] < _pos[c]]
        _best[c] = max(([*_best[o], c] for o in _pre if o in _best), key=len, default=[c])
    _ch = max(_best.values(), key=len, default=[])
    if len(_ch) >= 5 and len(_ch) >= len(_fw) - _pos[_ch[0]]:
        _k0 = _fw[_pos[_ch[0]]][0]
        notes.append(f"NO ROOM TO SLIP: {', '.join(_ch)} must be taken one after another, and they fill every Fall and Winter term from Year {_k0[1] + 1} {_k0[0]} to the end of this plan. "
                     "Failing, dropping or missing one of them pushes graduation past the last term shown."
                     + (" If you have studied this language before, take the department's placement test: starting above the first course frees a term (catalogue, language placement)." if "WL" in areas(_ch[0]) else ""))

for a in major.get("approximations", []):
    notes.append("APPROXIMATION in the major's requirements: " + "; ".join(a["notes"]).replace(" The planner does not know your teaching subject, so the course shown is an example (all are 1 unit)." if METHODS else "\0", ""))
for mn in MINORS:  # minor notes never printed before Dec 1 2026 (found while checking GPT review 6/judge case 5)
    for u in mn.get("unparsed", []):
        notes.append(f"{_kind(mn).upper()} REQUIREMENT NOT MODELLED ({mn['name']}): {u['text']} (reason: {u['reason']}). The free-course figure is an upper limit until the advisor checks this.")
    for a_ in mn.get("approximations", []):
        notes.append(f"APPROXIMATION in the {mn['name']} {_kind(mn)}: {a_ if isinstance(a_, str) else '; '.join(a_.get('notes') or []) if isinstance(a_.get('notes'), list) else a_.get('notes') or a_}")
if sched_rows is None:
    for c_, n_ in REPEAT.items():
        notes.append(f"REPEATED COURSE: the program requires {c_} {n_} times ({units(c_) * n_:g} units in total); all {n_} times are counted in the units.")
notes += [n for n in sched_notes if "EDU GATEWAY" not in n or str(major.get("id", "")).startswith("education-")]
if sched_rows is not None: notes.append("TERM PLAN assumptions: terms for later years are guesses from the 2025-26 and 2026-27 schedules (a course that ran in only one of them is expected every other year; the notes name any course placed against that); a course that ran in neither is used only when nothing else fits, even when that costs one free elective; a course with no stated term that never ran in Spring/May is planned in Fall or Winter. Check each year's schedule before registering.")
if sched_rows is None and HEAVY_MSG and not major.get("no_term_plan"):
    print("\n" + HEAVY_MSG.replace("HEAVY:", "WARNING:") + " No four-year schedule was found even with heavier terms. Need more Fall/Winter units than fit in four years: talk to the advisor.")
if any(tot_ > cap_ + 1e-9 for tot_, cap_ in _TERM_TOTALS) and not any(n.startswith(("OVERLOAD", "EXTRA TUITION")) for n in notes):
    notes.append("TERM TOTALS: a term can show more than 4 units (or more than 1 in Spring/May) because activity courses (0.25) and music lessons or ensembles (0.25) are taken on top of the normal load (catalogue p.14). The First-Year Seminar counts toward the 4.")
if FY_U == 0: notes.append("SEMINAR WAIVED: the catalogue waives the First-Year Seminar for a transfer student who finished at least one full-time college term with C- or above (catalogue p.28), so this plan counts no seminar unit. If that does not describe you, ask the Registrar.")
_here = max(used, 35) - TRANSFER + sum(1 for c in _unknown if c not in TCOURSES) - sum(units(c) * min(T_TIMES[c], max(1, _done_times(c))) for c in TCOURSES if c in DONE_SET)  # unknown courses already sit in TRANSFER
_base = lambda c_: re.sub(r" \(\d+/\d+\)$", "", c_)
_risky = sorted({_base(c_) for (k_, yr_, cal_), h_, f_ in (sched_rows or []) if yr_ == max(r_[0][1] for r_ in sched_rows) for c_ in h_ if _base(c_) in _major_set
                 and any(n_.split(": ", 1)[-1].startswith(_base(c_) + " ") for n_ in sched_notes if n_.startswith(("TERM ESTIMATE", "YEAR ESTIMATE", "NOT ON RECENT SCHEDULES", "ALTERNATE YEARS", "CONFIRM YEAR", "RARELY OFFERED")))})
if _risky: notes.append(f"LAST YEAR RISK: {', '.join(_risky)} {'is' if len(_risky) == 1 else 'are'} required and planned in your last year, in a term or year {'it' if len(_risky) == 1 else 'they'} may not run. If {'it does' if len(_risky) == 1 else 'they do'} not run then, your graduation could slip. Ask the department when {'it runs' if len(_risky) == 1 else 'they run'} next.")
if abs(TRANSFER + sum(units(c) * T_TIMES[c] for c in TCOURSES) - 18) < 1e-9: notes.append("TRANSFER LIMIT: You're at the limit: 18 of your 35 units come from other schools, the most that can count, because at least 17 must be earned at Hanover (catalogue p.7). Credit from another school, including a summer course there, would not count toward the 35. Hanover's own summer courses do.")
if _here < 17 - 1e-9: notes.append(f"AT LEAST 17 AT HANOVER: this plan has {_here:g} units earned at Hanover, {17 - _here:g} short of the 17 of 35 the catalogue requires (p.7). Ask the Registrar which credit counts before you register.")
for r_ in TWO_THESES:
    from plan_text import thesis_text
    notes.append(("TWO THESES: " if len(r_["courses"]) == 2 else "THREE THESES: ") + thesis_text(r_))
# a 2026-27 section the plan names but whose meeting time the Registrar has not published: a clash cannot be ruled out
# (Dec 5 2026, ChatGPT review: 153 sections on the 2026-27 schedule have no time; the time check passed them silently)
# Only when the term has another class it could clash with (a May term with one course cannot clash).
_untimed = sorted({e_["course"] for g_ in list(SECS.values()) + [r_.get("_sx", []) for r_ in PW_ROWS] if len(g_) > 1 for e_ in g_ if not e_.get("meet")})
if _untimed: notes.append(f"TIME NOT PUBLISHED: {', '.join(_untimed)} {'has' if len(_untimed) == 1 else 'have'} no class time on the Registrar's 2026-27 schedule yet, so a clash with your other classes cannot be ruled out. Check the schedule again before you register.")
# The next registration in the 2026-27 calendar (catalogue pp.2-3), the courses this plan puts in the terms it covers, and what
# to do for them first (Dec 5 2026: the advisor reviewer's first request was a dated "do this before you register" list)
import datetime as _dt
_CAL = json.load(open("data/2026-27/calendar.json"))
_today = _dt.date.today()
_trows = [(k_, cal_, here_) for (k_, yr_, cal_), here_, fr_ in (sched_rows or [])] + [(r_["kind"], r_["calendar"], r_["courses"]) for r_ in PW_ROWS]
from plan_text import next_registration
_first, _win, _late_reg = next_registration(_trows, _today, _CAL)
if _win:
    _then = list(dict.fromkeys(re.sub(r" \(\d+/\d+\)$", "", c_) for k_, cal_, here_ in _trows if [k_, cal_] in _win["terms"] for c_ in here_ if c_ != "FY 101"))
    _todo = [f"{c_}: {pu_.strip().rstrip('.')}" for c_ in _then for pu_ in (PREREQ.get(c_) or {}).get("unparsed", [])
             if re.search(r"(?i)permission|consent|admission", pu_) and not _met_by_plan(pu_, c_ in _named_all)]
    _decl = _CAL["declare_by"] if ENTRY == 2025 and _today <= _dt.date.fromisoformat(_CAL["declare_by"]["date"]) else None
    if _then:
        notes.append(f"NEXT REGISTRATION: register for {_win['for']}. " + (f"The regular online registration for it ({_win['online']}) is over, so ask your advisor or the Registrar how to register now. " if _late_reg else f"Online registration is {_win['online']}; see your advisor in the advising period, {_win['advising']} (catalogue calendar, p.{_win['page']}). ") +
                     f"Take {', '.join(_then[:-1]) + ' and ' + _then[-1] if len(_then) > 1 else _then[0]}."
                     + (f" Before you register, arrange: {'; '.join(_todo)}." if _todo else "")
                     + (f" Sophomores must declare a major by {_decl['text']} (calendar, p.{_decl['page']})." if _decl else ""))
_hfa = [c for c, *_ in rows if dept(c) == "HFA" and c not in DONE_SET]
if _hfa:  # catalogue p.123: one year of a varsity sport earns a 0.25-unit HFA credit; p.52 lists only fitness courses for HW
    notes.append(f"VARSITY SPORT: one year of a varsity sport earns a 0.25-unit activity credit once you register for that sport's HFA course (HFA 028-040, catalogue p.123). "
                 f"The Core's Health and Wellness list (pp.52-53) names only the fitness activity courses, not the varsity ones, so ask the Registrar whether a varsity credit meets Health and Wellness. If it does, you do not need {', '.join(_hfa)} in this plan.")
_DECL = json.load(open("data/2026-27/declare-requirements.json"))
for _p in [major] + ([MAJOR2] if MAJOR2 else []):
    if _p.get("id") in _DECL:
        notes.append(f"BEFORE DECLARING: to declare the {_p['name']} major the student must {_DECL[_p['id']]['text']} (catalogue).")

notes.append("PROGRAM GRADES: Each major and minor needs a GPA of at least 2.0, with no more than two courses in the D range (Registrar's Major/Minor Declaration page). This plan cannot check grades.")
if any(not mn.get("is_major") for mn in MINORS): notes.append("DECLARE MINORS: Declare each minor with the Registrar before you graduate (Registrar's Major/Minor Declaration page).")
_own_core = {a_ for c, u, ms, ks, sk, conf in rows if not ms for a_ in ks}  # Core areas filled by courses that count for none of your programs
_area = lambda a_: AREA_NAME["SM" if a_ == "SMSL" else a_].split(" (")[0]
_mine_for = lambda c: [f"your {p_['name'].split(' (')[0].split(' - ')[0]} {'major' if p_ is major or p_.get('is_major') else 'minor'}" for p_, al_ in [(major, m)] + list(zip(MINORS, MM)) if any(v.value() > .5 for (cc, _), v in al_.items() if cc == c)]
for prog, named_ in KEEP:
    _nm = prog["name"].split(" (")[0]
    _trk = lambda c: f" ({' and '.join(sorted(named_[c]))} track{'s' if len(named_[c]) > 1 else ''} only)" if named_[c] else ""
    shared = [f"{c} counts for {_nm}{_trk(c)}" + "".join(f" and {w_}" for w_ in _mine_for(c) + [f"your {_area(a_)} Core" for a_ in ks]) for c, u, ms, ks, sk, conf in rows if c in named_]
    _need = (_own_core - {"SMSL"}) | ({"SM", "SL"} if "SMSL" in _own_core else set())
    more = sorted((c for c in named_ if c not in taken and c in x and _quiet(c) and set(areas(c)) & _need), key=lambda c: (level(c), c))[:2]
    notes.append(f"KEEP OPEN: {_nm}: " + (". ".join(shared) + "." if shared else f"none of your planned courses also counts for {_nm}.")
                 + "".join(f" {c}{_trk(c)} would also count for {_nm}, in place of the course that now fills your {_area(sorted(set(areas(c)) & _need)[0])} Core." for c in more)
                 + (f" {'Each' if len(more) > 1 else 'It'} may cost one class of your own choice. You can ask to swap {'one' if len(more) > 1 else 'it'} in to see." if more else ""))
if MAJOR2 and {major['id'], MAJOR2['id']} == {'business-ba', 'economics-ba'} and 'Finance' in (track, MAJOR2.get('track')) and 'MAT 113' in taken:
    notes.append("ECONOMICS UNIQUE COURSES: This plan counts the MAT 113 math cognate toward the 7 unique Economics courses; the catalogue lists it separately from the 11 major courses (p.89). Ask the Registrar whether it counts. If it does not, this plan needs one additional unique Economics course, reducing your free units by one.")

# --- Advisor notes, grouped (owner decision Dec 4 2026, after two blind advisor reviews) --------------------------------
# Notes of one kind that differ only in the course are merged into one note with a list.
def _label(n):  # the note's leading capitalised words, e.g. "ALTERNATE YEARS (ESTIMATE)", "OFF-CAMPUS / TRAVEL"
    if n.startswith("TERM PLAN assumptions"): return "TERM PLAN assumptions"
    if n.startswith("APPROXIMATION"): return "APPROXIMATION"
    w_ = r"(?:[A-Z0-9][A-Z0-9/\-]*|\((?:ESTIMATE|Registrar|2026-27)\)|/)"
    m_ = re.match(w_ + r"(?: " + w_ + r")*", n)
    return m_.group(0) if m_ else ""
# Headings and labels the reader sees (Dec 4 2026, after a student, an advisor and a plain-language editor each read the notes
# against the federal plain language guides and the CDC Clear Communication Index): four headings in the order a reader acts,
# labels in plain words, "you" for the student, every question with a named office, nothing written for the planner's builders.
_H = ['What to do, and by when', 'Risks to your degree, time and money', 'When courses are offered', 'How this plan reads the rules']
_KIND = {  # In reader order: (group, existing reader label).
    "NEXT REGISTRATION": (0, "Next registration"),
    "PATHWAY": (0, "Nursing pathway"),
    "TWO MAJORS": (0, "Two majors"),
    "PROGRAM GRADES": (0, "Program grades"),
    "DECLARE MINORS": (0, "Declare minors"),
    "ECONOMICS UNIQUE COURSES": (3, "Ask the Registrar"),
    "BEFORE DECLARING": (0, "Before you declare"),
    "SECOND MAJOR REQUIRED": (0, "Second major required"),
    "EDU GATEWAY": (0, "Start Education in Year 1"),
    "THESIS DEADLINE": (0, "Thesis deadline"),
    "NEEDS PERMISSION": (0, "Needs permission"),
    "EDUCATION STEP": (0, "Education step"),
    "OTHER CONDITIONS": (0, "Other conditions"),
    "BY-PASS CREDIT": (0, "By-pass credit"),
    "COURSE TO CHOOSE": (0, "Courses to choose"),
    "MINOR TO CHOOSE": (0, "Minor to choose"),
    "PLACEMENT ASSUMED": (0, "Language placement"),
    "APPROVED MINOR": (0, "Approved minor"),
    "TEACHING CONTENT MAJOR": (0, "Teaching content major"),
    "ALREADY STARTED": (0, "Already started"),
    "FEW COURSES ENTERED": (0, "Few courses entered"),
    "TAKEN WITHOUT THE LISTED PREREQUISITE": (0, "Taken without the listed prerequisite"),
    "PLANNED BELOW A COMPLETED COURSE": (0, "Planned below a completed course"),
    "MAJOR REQUIREMENT NOT MODELLED": (1, "Not in this plan yet (major)"),
    "MINOR REQUIREMENT NOT MODELLED": (1, "Not in this plan yet (minor)"),
    "CERTIFICATE REQUIREMENT NOT MODELLED": (1, "Not in this plan yet (certificate)"),
    "OPEN RULE (Registrar)": (1, "Ask the Registrar"),
    "OPEN RULE": (1, "Ask the Registrar"),
    "CATALOGUE CONFLICT": (1, "The catalogue disagrees with itself"),
    "NO CATALOGUE ENTRY": (1, "No catalogue entry"),
    "NOT IN THE 2026-27 CATALOGUE": (1, "Not in the 2026-27 catalogue"),
    "OPEN QUESTION": (1, "Open question"),
    "ASK EDUCATION": (1, "Ask the Education Department"),
    "CATALOGUE YEAR": (1, "Catalogue year"),
    "EXTRA TUITION": (1, "Extra tuition"),
    "WINTER LOAD UNKNOWN": (1, "Winter and May tuition"),
    "NO ROOM TO SLIP": (1, "No spare term"),
    "LATE": (1, "Planned late"),
    "PATHWAY ROOM": (1, "Courses that do not fit yet"),
    "PATHWAY FREE UNITS": (1, "Units with no term yet"),
    "OVERLOAD": (1, "More than 4 units in a term"),
    "HEAVY TERMS": (1, "Heavy terms"),
    "THREE THESES": (1, "Three theses in one term"),
    "TWO THESES": (1, "Two theses in one term"),
    "MORE THAN 35 UNITS": (1, "More than 35 units"),
    "SAME TERM": (1, "With student teaching"),
    "BEFORE CLASS STANDING": (1, "Before class standing"),
    "100-LEVEL IN YEAR 3-4": (1, "100-level course in Year 3 or 4"),
    "TIME NOT PUBLISHED": (1, "Class time not published yet"),
    "LANGUAGE GAP": (1, "Language courses apart"),
    "AT LEAST HALF AT HANOVER": (1, "At least half at Hanover"),
    "HANOVER COURSES ADDED": (3, "Hanover courses added at your request"),
    "KEEP OPEN": (0, "Keeping other fields open"),
    "AT LEAST 17 AT HANOVER": (1, "At least 17 units at Hanover"),
    "TRANSFER LIMIT": (1, "Transfer credit"),
    "LAST YEAR RISK": (1, "Required course in your last year"),
    "SEMINAR WAIVED": (1, "First-Year Seminar"),
    "VARSITY SPORT": (1, "If you play a varsity sport"),
    "RARELY OFFERED": (2, "Rarely offered"),
    "NOT ON RECENT SCHEDULES": (2, "Not on the last two schedules"),
    "CONFIRM YEAR": (2, "Runs every other year, year unknown"),
    "YEAR ESTIMATE": (2, "Ran in only one of the last two years"),
    "ALTERNATE YEARS (ESTIMATE)": (2, "Runs every other year"),
    "TERM ESTIMATE": (2, "Term is an estimate"),
    "OPPOSITE TERMS": (2, "Offered in opposite terms"),
    "TERM-LIMITED": (2, "Offered in one term only"),
    "EVERY TERM": (2, "Every term"),
    "HOW A REQUIREMENT WAS READ": (3, "How we read the catalogue"),
    "PREREQUISITE ASSUMED": (3, "Courses to take first"),
    "MATH PLACEMENT": (3, "Math placement"),
    "EXAM": (3, "Senior exam"),
    "REPEATED COURSE": (3, "Repeated course"),
    "OFF-CAMPUS / TRAVEL": (3, "Off campus"),
    "COURSE AT IVY TECH": (3, "Courses at Ivy Tech"),
    "COUNTS ONLY TOWARD THE 35 UNITS": (3, "Counts only toward the 35 units"),
    "TRANSFER CREDIT FOR THE CORE": (3, "Transfer credit for the Core"),
    "LAB": (3, "Labs"),
    "LAB NOT LISTED": (3, "Lab not listed"),
    "PROGRAM SPREAD": (3, "Major and minor spread"),
    "TERM TOTALS": (3, "Term totals"),
    "TOTAL PLANNED UNITS": (3, "Total planned units"),
    "TERM PLAN assumptions": (3, "How we chose terms"),
    "CLASS TIMES (2026-27)": (3, "Class times for 2026-27"),
    "CERTIFICATE ACCEPTANCE": (3, "Certificate acceptance"),
    "CERTIFICATE NOT IN THE PLAN": (3, "Certificate not in the plan"),
    "CERTIFICATE SJ 402 AND SJ 403": (3, "Certificate sj 402 and sj 403"),
    "CERTIFICATE SHARED COURSES": (3, "Certificate shared courses"),
    "CERTIFICATE ELECTIVES": (3, "Certificate electives"),
    "SCHEDULE": (3, "SCHEDULE"),
}
_OFFER_SUBGROUPS = ["May not run when planned: check each year's schedule", "Runs only in set terms: already built into this plan"]
_DROP = {"APPROXIMATION", "ALTERNATE YEARS"}  # for the planner's builders only, or a report that nothing is wrong
_REWRITE = [  # (pattern, replacement): the reader's wording
    (r"this plan counts (.+?) AND a Core Knowledge area\. The catalogue does not say whether that is allowed\. If it is not, those courses cannot fill the Core areas, other Core courses are needed, and fewer classes are left for your own choice\.",
     lambda m_: "may one course count for both your major" + (", minor or certificate" if CERT else " or minor") + " and a Hanover Core area? The catalogue does not say. This plan assumes yes for " + re.sub(r" \(toward [^)]*\)", "", m_.group(1))
                + ". If the answer is no, you need other Core courses and have fewer classes left for your own choice."),
    (r"this plan counts (.+?) toward TWO Knowledge areas at once\. The catalogue lists such courses under both areas but never says one course may fill both\.",
     r"may one course fill two Hanover Core areas at once? The catalogue lists such courses under both areas but never says so. This plan assumes yes for \1. If the answer is no, you need one more Core course for each."),
    (r"If it does, the free-course figure is up to 2 courses higher\. The catalogue does not say which pairs form a sequence\.", "If it does, you have up to 2 more free classes. The catalogue does not say which pairs form a sequence, so ask the Registrar."),
    (r"the placement is below calculus, so this plan does not use Math, Computer Science, Physics, Chemistry, Data Science, statistics or logic courses as Hanover Core choices; courses the major or a minor requires stay\.",
     "your math placement is below calculus, so this plan avoids adding math-heavy courses just for the Core. Courses required by your major or minor, including MAT 217 when required, may still count toward the Core. Tell your advisor if your placement changes."),
    (r"terms for later years are guesses from the 2025-26 and 2026-27 schedules \(.*?\); a course that ran in neither is used only when nothing else fits, even when that costs one free elective; a course with no stated term that never ran in Spring/May is planned in Fall or Winter\. Check each year's schedule before registering\.",
     "terms after 2026-27 are estimates from the last two Registrar schedules; check each year's schedule before you register."),
    (r"the student must meet these before registering; the plan cannot check them\.", "you must meet these before you register; the plan cannot check them. If you are not sure you qualify, ask the department that offers the course."),
    (r"Free-course figure is an OVERESTIMATE until this is added\.", "The plan leaves this out, so you have fewer free classes than it shows. Choose it with your advisor and count its courses against your free classes."),
    (r" \(reason: [^()]*(?:\([^()]*\)[^()]*)*\)", ""),
    (r"only the listed courses are modelled, so this plan may be stricter than needed", "the plan uses only the listed courses. Ask your advisor if you want to use another course"),
    (r"It costs travel and may need an application; the program names it and no campus course fills the same line\.", "Your program requires it and no campus course replaces it. Budget for travel, and ask the department that offers it whether you must apply."),
    (r"A student who places lower must add", "If you place lower, you must add"), (r"sets a student's starting", "sets your starting"),
    (r", which lowers the free-course figure\.", ", which leaves fewer free classes. Take the department's placement test before you register."),
    (r"\b[Tt]he student must\b", "you must"), (r"\bAsk the advisor\b", "Ask your advisor"), (r"\bthe advisor's approval\b", "your advisor's approval"), (r"\btalk to the advisor\b", "talk to your advisor"),
    (r" It is not on the 2026-27 Registrar schedule, so the department may have dropped it \(Economics dropped its exam\)\. The plan keeps it because the catalogue still requires it; if it is gone, this unit becomes one more free choice\. Confirm with the department\.",
     " It is not on the 2026-27 Registrar schedule. Ask the department whether it still holds this exam; if not, this unit becomes one more free choice."),
    (r"Confirm with the Registrar before relying on it\.", "Ask the Registrar which is right before you count on it for the Core."),
    (r"Other ways out: summer courses elsewhere, or a later graduation term\.", "Other ways out: summer courses elsewhere, or a later graduation term. Ask your advisor which fits you."),
    (r"the sections shown for 2026-27 are one choice with no time clashes .*?Times for later years are not checked\.", "the 2026-27 sections have no known time clashes; confirm seats and fit your choices around them. Times for later years are not checked."),
    (r" Source: the Economics Department\.", ""),
    (r" Source: the catalogue\.", ""), (r" Source: (the [^.]+)\.", r" (\1)."), (r'Offered Fall Term of senior year, 0\."', 'Offered Fall Term of senior year."'),
    (r"\s*\((?:Registrar question \d+|L\d+|catalogue line \d+|planner judgement|slot audit[^)]*|blind slot review[^)]*|GPT review[^)]*)\)", ""), (r"\s*Registrar question \d+\.", ""),
    (r"; the card's parse dropped it", ""), (r"\bCARD NOTE: ", ""), (r"\bJudgement: ", ""), (r"\bThis plan plans\b", "This plan uses"), (r"\bbecause the math placement\b", "because your math placement"), (r" See Conflicts and gaps\.", ""),
    (r"\b[Tt]he card says it is unclear and the converter does not guess", "ask the Education Department which course it means"),
    (r"\bthe card\b", "the program's requirement list"), (r"\bThe card\b", "The program's requirement list"), (r"\bthe planner\b", "this plan"), (r"\bThe planner\b", "This plan"),
    (r"\bHCplanner plans\b", "This plan covers"), (r"\bHCplanner\b", "this planner"), (r"\bnot modelled\b", "not in this plan"), (r"\bmodelled as\b", "planned as"), (r"\bModelled as\b", "Planned as"),
    (r"\bPlanner judgement: ", ""), (r"\(planner judgement; ", "("), (r"\bASSUMED\b", "assumed"), (r"\bORDER: ", "Order: "), (r"\bthe advisor\b", "your advisor"),
    (r"\b[A-Z]{2,}(?: [A-Z]{2,})+(?=[ :(])", lambda m_: m_.group(0).capitalize()), (r"\bcognates\b", "required courses from other departments"), (r"\bas a cognate\b", "as a required course from another department"),
    (r"\bthe 400-level\b", "the 400 level"), (r"\.;", "."), (r"(?<!\.)\.\.(?!\.)", "."), (r"\bRead by hand: ", ""), (r"\bEach set above is\b", "Each three-course sequence in this plan is"), (r" Drawing starts with ARTD 126, which every$", ""),  # the program data cut this sentence short
    (r"(use another course)$", r"\1."), (r"\b[Tt]hese programs fit\b", "this plan fits"), (r"choose a 200/300-level course for that Core area or ask\.", "choose a 200/300-level course for that Core area, or ask the instructor and your advisor."), (r"\bis garbled\b", "is unclear"),
    (r"\bIndependent catalogue check \([^)]*\): ", ""), (r"^\((catalogue[^)]*)\): ", r"(\1) "),
]
def _reader(n, lab_):
    """One merged note in the reader's words: plain label, 'you', no builders' wording."""
    if lab_.startswith("CERTIFICATE "): lab_ = ""  # preserve the existing certificate wording
    body = n[len(lab_):].lstrip(":").strip() if lab_ in _KIND and n.startswith(lab_) else n
    for pat, rep in _REWRITE: body = re.sub(pat, rep, body)
    body = re.sub(r"\s+", " ", body).strip()
    return f"{_KIND[lab_][1]}: {body}" if lab_ in _KIND else body
def _builder(n):  # only notes with nothing for an advisor beyond how the program data was built
    return n.startswith("Switch --") or ("converter" in n and "NOT MODELLED" not in n) or any(w_ in n for w_ in ("see the line text", "assumed to be the major's own", "card line (", "Reason corrected only"))
def _plain(n):  # a requirement note keeps its advice but loses the builders' wording
    n = re.sub(r"^APPROXIMATION in the [^:]+?: ", "HOW A REQUIREMENT WAS READ: ", n)
    n = n.replace("HAND CORRECTION (not read by the converter): ", "").replace("Card line: ", "")
    n = re.sub(r"The card marks this line '[^']*' and lists ([^.]*)\. ", r"The catalogue line lists \1. ", n)
    return re.sub(r"\s+", " ", n.replace("post- licensure", "post-licensure"))
notes = [n if _builder(_plain(n)) else _plain(n) for n in notes]
_C = r"([A-Z]{2,5} \d{3}[A-Z]?)"
_MERGE = {  # label: (pattern for one note's body: course and detail, opening of the merged note)
    "YEAR ESTIMATE": (_C + r" is on the \S+ schedule but not the \S+ one, so it may run every other year; this plan places it in (.+?), (the expected year|which is not the expected year)",
                      "these may run every other year; check each year's schedule before you register, and ask the department if one is missing"),
    "ALTERNATE YEARS (ESTIMATE)": (_C + r" is offered in alternate years .*?places it in (.+?)\. Confirm", "the planned year is an estimate from the last two schedules; check each year's schedule"),
    "CONFIRM YEAR": (_C + r" is offered in alternate years .*?Placed in (.+?)\. Confirm", "the catalogue says every other year, but the schedules do not show which; if one is not offered in the planned year, move it one year"),
    "NOT ON RECENT SCHEDULES": (_C + r" is on neither the 2025-26 nor the 2026-27 Registrar schedule; this plan places it in (.+?)\. Confirm", "ask the department that offers each one whether it still runs"),
    "COURSE AT IVY TECH": (_C + r" is an Ivy Tech course()", "the catalogue names these Ivy Tech courses for this major; you take them there"),
    "CATALOGUE CONFLICT": (_C + r" - the catalogue's Core list and its course description disagree about (.+?)\. Confirm", "the catalogue's Core list and the course description disagree; ask the Registrar which is right before you count on them for the Core"),
    "COURSE TO CHOOSE": (_C + r" stands for '(.+?)'; the catalogue names no course", "the catalogue names no course number for these; choose each one with the department"),
    "PREREQUISITE ASSUMED": (_C + r" - (.+)", ""),
    "TERM-LIMITED": (_C + r" - (.+)", ""),
}
def _merge(label, ns_):
    if len(ns_) < 2 and label != "PREREQUISITE NOT CHECKED": return ns_
    bodies = [n_[len(label) + 2:] if n_.startswith(label + ": ") else n_ for n_ in ns_]
    if label == "PREREQUISITE NOT CHECKED":  # permissions grouped by who gives them, then the other conditions
        who_, other, rest = {}, {}, []
        for b_ in bodies:
            m_ = re.match(_C + r" - (.+)", b_)
            if not m_: rest.append(label + ": " + b_); continue
            c_, cond = m_.group(1), re.sub(r"\s*Student must confirm they qualify\.?\s*$", "", m_.group(2)).strip().rstrip(".").strip()
            cond = re.sub(r"(?i)^admission to the (program|educator preparation program|epp)( required)?$", "admission to the Educator Preparation Program", cond)  # the catalogue spells it five ways
            m2 = re.match(r"(?i)(.*?)\s*(?:\bor\b\s*)?\b(?:(?:permission|consent)(?: (?:of|from) (?:the )?(.+))?|(instructor) permission)$", cond)
            if not m2: other.setdefault(cond, []).append(c_); continue
            by_, unless = (m2.group(2) or m2.group(3) or "").strip(), m2.group(1).strip().rstrip(",")
            by_ = {"instructor": "the instructor teaching the course", "supervising instructor": "the supervising instructor", "department": "the department that offers the course", "director of nursing program": "the Director of the Nursing Program"}.get(by_.lower(), "the " + by_ if by_ else "")
            who_.setdefault(by_, []).append(c_ + (f" (not needed with {unless})" if unless else ""))
        out = []
        if who_:
            out.append("NEEDS PERMISSION: ask for permission before you register. " + " ".join(f"From {w_ or 'someone the catalogue does not name (ask the department)'}: {', '.join(cs)}." for w_, cs in who_.items()))
        if other:
            out.append("OTHER CONDITIONS: the student must meet these before registering; the plan cannot check them. " + " ".join(f"{', '.join(cs)}: {cd}." for cd, cs in other.items()))
        return out + rest
    if label == "EVERY TERM":
        items, tail, rest = [], None, []
        for b_ in bodies:
            m_ = re.match(r"(.+? is \d+ terms of [\d.]+ unit, planned in \d+ back-to-back Fall/Winter terms starting [^(]+?) \((shown as .*? and so on)[^)]*\)\. (.*)$", b_)
            if m_: items.append(f"{m_.group(1)} ({m_.group(2)})"); tail = m_.group(3)
            else: rest.append(label + ": " + b_)
        return ([label + ": " + "; ".join(items) + ". " + (tail or "")] if items else []) + rest
    if label not in _MERGE: return ns_
    pat, intro = _MERGE[label]
    items, rest = [], []
    for b_ in bodies:
        m_ = re.match(pat, b_)
        if not m_: rest.append(label + ": " + b_); continue
        det = m_.group(2) + (", not the expected year" if len(m_.groups()) > 2 and m_.group(3) == "which is not the expected year" else "")
        if items and items[-1][1] == det and len(det) > 40: items[-1][0].append(m_.group(1))  # the same long explanation: one entry, several courses
        else: items.append(([m_.group(1)], det))
    if not items: return ns_
    return [label + ": " + (intro + ": " if intro else "") + "; ".join(", ".join(cs) + (f" ({det})" if det else "") for cs, det in items) + "."] + rest
print("RAWNOTES " + json.dumps(notes), file=sys.stderr)  # for the second-look pass at the top
_kinds = {}
for n in notes: _kinds.setdefault(_label(n), []).append(n)
_merged = []
for k_, ns_ in _kinds.items(): _merged += _merge(k_, ns_)
_sections = {h_: [] for h_ in _H}
for n in _merged:
    lab_ = _label(n)
    if lab_ in _DROP or _builder(n): continue
    if lab_ == "HOW A REQUIREMENT WAS READ" and re.search(r"\bAsk (the|your)\b", n):
        n = n.replace("HOW A REQUIREMENT WAS READ: ", "OPEN QUESTION: ", 1); lab_ = "OPEN QUESTION"
    _sections[_H[_KIND[lab_][0]] if lab_ in _KIND else _H[3]].append((list(_KIND).index(lab_) if lab_ in _KIND else 999, lab_, _reader(n, lab_)))
    if lab_ not in _KIND: print("UNMAPPED NOTE: " + n, file=sys.stderr)
for h_ in _H: _sections[h_] = sorted(_sections[h_], key=lambda x_: x_[0])  # within a heading, the order of the table above
_RISK = {"LAST YEAR RISK": "a required course in your last year may not run that year", "EXTRA TUITION": "extra tuition", "AT LEAST HALF AT HANOVER": "more than half of a major's or minor's courses taken elsewhere", "AT LEAST 17 AT HANOVER": "fewer than 17 units at Hanover", "TWO THESES": "two theses in one term (needs committee permission)", "THREE THESES": "three or more theses in one term (ask the Registrar)", "BEFORE CLASS STANDING": "a course before its class standing", "OVERLOAD": "terms above the normal load", "MORE THAN 35 UNITS": "more than 35 units", "PATHWAY ROOM": "courses that do not fit", "PATHWAY FREE UNITS": "units of your own choice with no term",
         "NO ROOM TO SLIP": "no term to spare", "100-LEVEL IN YEAR 3-4": "100-level courses in Years 3-4", "HEAVY TERMS": "heavy math and science terms", "LATE": "courses planned late", "SECOND MAJOR REQUIRED": "a second major is missing", "NOT ON RECENT SCHEDULES": "a required course on neither recent schedule",
         "MAJOR REQUIREMENT NOT MODELLED": "a requirement this plan leaves out", "MINOR REQUIREMENT NOT MODELLED": "a requirement this plan leaves out", "CERTIFICATE REQUIREMENT NOT MODELLED": "a requirement this plan leaves out"}
_why = [w_ for k_, w_ in _RISK.items() if k_ in _kinds]
if sched_rows is None and not PATHWAY: _why.insert(0, "no four-year schedule fits")
if 35 - used < 0: _why = [f"{used - 35:g} units over the 35"] + [w_ for w_ in _why if w_ != "more than 35 units"]
if any("not the expected year" in n for n in _merged): _why.append("a course planned in a year it may not run (see 'When courses are offered')")
_todo = [f"'{h_}'" for h_ in _H[:2] if _sections[h_]]
# The name each unnamed course is shown under (Dec 4 2026, owner: Hanover has no INS 901): its short name, numbered in the
# order the plan takes them when a program has several ("Focus course 1 of 4"). The code stays inside the planner.
_when = {}
for i_, ((kind_, yr_, cal_), here_, fr_) in enumerate(sched_rows or []):
    for c_ in here_: _when.setdefault(re.sub(r" \(\d+/\d+\)$", "", c_), i_)
for r_ in PW_ROWS:
    for c_ in r_["courses"]: _when.setdefault(c_, 100 + 3 * r_["year"] + ["Fall", "Winter", "Spring/May"].index(r_["kind"]))
_grp = {}
for c_ in sorted(PH, key=lambda c_: (_when.get(c_, 999), c_)): _grp.setdefault((PH[c_]["program"], PH[c_]["short"]), []).append(c_)
for (_, sh_), cs_ in _grp.items():
    for i_, c_ in enumerate(cs_): print(f"SHOWN AS {c_}: {sh_}" + (f" {i_ + 1} of {len(cs_)}" if len(cs_) > 1 else ""))
print("\nADVISOR NOTES")
print("STATUS: " + ("At risk: " + "; ".join(dict.fromkeys(_why)) + "." if _why else "Nothing blocks this plan.") + (f" Start with the notes under {' and '.join(_todo)}." if _todo else ""))
_i = 0
for h_ in _H:
    if not _sections[h_]: continue
    print(h_)
    subgroup = None
    for _, key, n in _sections[h_]:
        if h_ == _H[2]:
            sub = int(key in {"TERM-LIMITED", "EVERY TERM"})
            if sub != subgroup: print("  " + _OFFER_SUBGROUPS[sub]); subgroup = sub
        _i += 1
        print(f" {_i}. {n}")
