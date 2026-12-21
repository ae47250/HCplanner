"""One planted fault per oracle rule (owner request, Nov 30, 2026).

Each fault breaks one rule in an otherwise clean plan and must be caught BY THAT RULE: the oracle's answer has to
contain the rule's own message, not just any complaint. The script then lists every message the oracle can raise
(each p.append in check_plan.py) and says which ones no fault has exercised, so a rule that is never tested shows up.
This is the "mutation testing" idea (Jia and Harman, IEEE TSE 2011): seeded faults measure whether a checker catches faults.

Usage: python3 tests/oracle/faults_per_rule.py      exit 0 = every fault caught by its own rule and every rule exercised
"""
import copy, glob, json, os, re, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tests", "oracle"))
import check_plan
from check_plan import check
tmp = tempfile.mkdtemp()

def plan_for(path, track=None, math="basic", minors=(), cert=None, extra=()):
    out = os.path.join(tmp, "p.json")
    cmd = [sys.executable, "engine/optimize.py", path, f"--math={math}", "--entry-year=2026", "--no-major-knowledge-overlap", f"--plan-json={out}"] + list(extra)
    if track: cmd.append(f"--track={track}")
    for m in minors: cmd.append(f"--minor=data/2026-27/minors/{m}.json")
    if cert: cmd.append(f"--certificate=data/2026-27/certificates/{cert}.json")
    subprocess.run(cmd, capture_output=True, text=True, timeout=300, env={**os.environ, "PYTHONHASHSEED": "0"})
    d = json.load(open(out)); os.remove(out)
    assert not check(d), f"base plan {path} {track} {minors} is not clean: {check(d)[:3]}"
    return d

B = plan_for("data/2026-27/majors/business-ba.json", "Finance")
M = plan_for("data/2026-27/majors/business-ba.json", "Finance", minors=["economics-minor"])
E = plan_for("data/2026-27/majors-auto/education-elementary-ba.json", "K-6 licensure")
MU = plan_for("data/2026-27/majors-auto/music-ba.json")
PS = plan_for("data/2026-27/majors-auto/psychology-bs.json")
CL = plan_for("data/2026-27/majors-auto/classical-studies-ba.json", "Classics: Language and Literature")
AR = plan_for("data/2026-27/majors-auto/history-ba.json", minors=["archaeology-minor"])
MR = plan_for("data/2026-27/majors-auto/history-ba.json", minors=["medieval-renaissance-studies-minor"])
TH = plan_for("data/2026-27/majors-auto/theatre-ba.json")          # THR 051 required four times
EC = plan_for("data/2026-27/majors/economics-ba.json", math="calc")  # placed into calculus
PH = plan_for("data/2026-27/majors-auto/physics-ba.json")          # PHY 301 twice; open to juniors and seniors
SJ = plan_for("data/2026-27/majors-auto/sociology-ba.json", cert="social-justice-leadership-certificate")
EV = plan_for("data/2026-27/majors-auto/environmental-science-ba.json", "Geochemistry")  # ENV 201 by Year 2
# GPT audit rules (Dec 1 2026)
HM = plan_for("data/2026-27/majors-auto/history-ba.json", minors=["asian-studies-minor", "race-and-ethnic-studies-minor"])  # 7 unique major courses
GS = plan_for("data/2026-27/majors-auto/gender-studies-ba.json", minors=["race-and-ethnic-studies-minor"])
LA = plan_for("data/2026-27/majors-auto/latin-ba.json")
EH = plan_for("data/2026-27/majors-auto/english-ba.json", "Literary Studies", extra=("--major2=data/2026-27/majors-auto/history-ba.json",))  # two Senior Theses
def f_theses_together(d, record):  # HIS 471 moved beside ENG 471, swapped with a course from that term (catalogue p.15)
    f = next(t for t in d["terms"] if "ENG 471" in t["courses"]); w = next(t for t in d["terms"] if "HIS 471" in t["courses"])
    out = next(c for c in f["courses"] if c not in ("ENG 471",) and not c.startswith("ENG")) if any(not c.startswith("ENG") for c in f["courses"]) else f["courses"][0]
    f["courses"].remove(out); w["courses"].remove("HIS 471"); f["courses"].append("HIS 471"); w["courses"].append(out)
    if record: d["two_theses"] = [{"kind": f["kind"], "calendar": f["calendar"], "courses": ["ENG 471", "HIS 471"]}]
def f_theses_rec(d, change):  # both theses in one term with a correct record, then a change to the record (Dec 6 2026, ChatGPT review)
    f_theses_together(d, True); change(d["two_theses"], d)
def f_theses_single_term(d, change):  # no term holds two theses, and the plan records some anyway
    d["two_theses"] = []; change(d["two_theses"], d)
SH = plan_for("data/2026-27/majors-auto/education-secondary-ba.json", "5-12 licensure", extra=("--major2=data/2026-27/majors-auto/history-ba.json",))  # EDU 338
def f_wrong_methods(d):
    t = ti(d, "EDU 338"); d["terms"][t]["courses"].remove("EDU 338"); d["terms"][t]["courses"].append("EDU 333")
    d["taken"] = [c if c != "EDU 338" else "EDU 333" for c in d["taken"]]
    d["major_slots"] = [[("EDU 333" if c == "EDU 338" else c), sid] for c, sid in d["major_slots"]]
NU = plan_for("data/2026-27/majors-auto/nursing-bs.json", math="basic")  # 1+2+1 pathway
def f_pw_y1(d):  # a post-licensure course in Year 1 Winter, swapped with a course from there
    w = next(t for t in d["pathway"]["terms"] if t["kind"] == "Winter" and t["year"] == 1)
    out = next(c for c in w["courses"] if not c.startswith("KIP")); w["courses"].remove(out); d["pathway"]["not_placed"].append(out)
    f_pw_move(d, "NUR 314", "Winter", 1)
def f_pw_move(d, c, kind, year):  # move course c into another term (made up if missing)
    pw = d["pathway"]
    for t in pw["terms"]:
        if c in t["courses"]: t["courses"].remove(c)
    t = next((t for t in pw["terms"] if t["kind"] == kind and t["year"] == year), None)
    if t is None: t = {"kind": kind, "year": year, "calendar": 2026 + year, "courses": []}; pw["terms"].append(t)
    t["courses"].append(c)
DM = plan_for("data/2026-27/majors-auto/history-ba.json", math="calc", extra=("--major2=data/2026-27/majors/economics-ba.json",))  # two majors
def f_m2(d, **kw): d["major2"].update(kw)
def f_m2_barred(d):
    d["major_spec"], d["major_id"] = "data/2026-27/majors-auto/chemistry-ba.json", "chemistry-ba"
    d["major2"].update(spec="data/2026-27/majors-auto/environmental-science-ba.json", track="Geochemistry")
def f_m2_shared(d):  # count all but six of the second major's courses for the first major too, so fewer than 7 stay its own
    sid = d["major_slots"][0][1]
    d["major_slots"] += [[c, sid] for c, _ in d["major2"]["slots"][:len(d["major2"]["slots"]) - 6]]
def f_m2_core(d):
    c = next(c for c, _ in d["major2"]["slots"] if areas(c) & {"HS", "LA", "PP", "RP"})
    d["knowledge"].append([c, next(iter(areas(c) & {"HS", "LA", "PP", "RP"}))])
def f_m2_wrong_dept(d):  # PSY 111 fix (Dec 7 2026): Economics' statistics slot offers PSY 217 as an alternative, but Psychology
    d["major2"].setdefault("extra", []).append("PSY 111")              # is not Economics' own department
    add_course(d, "PSY 111", yr(d, 4, "Spring/May"))
JN = plan_for("data/2026-27/majors-auto/communication-ba.json", "Communication (general)", minors=["journalism-minor"])  # its extra course is ENG: ENG/COM 251 is one course in both departments
GE = plan_for("data/2026-27/majors-auto/geology-ba.json", minors=["environmental-science-minor"])  # minor science outside GEO
BC = plan_for("data/2026-27/majors-auto/biochemistry-ba.json")       # BCH 412 after four CHE and four BIO
IN = plan_for("data/2026-27/majors-auto/international-studies-ba.json")  # ECO 114 before the international economics course
ES = plan_for("data/2026-27/majors-auto/engineering-science-ba.json")    # ENGR 408 before ENGR 409
# a student who has already started (Dec 1 2026)
ST = plan_for("data/2026-27/majors-auto/economics-ba.json", extra=["--done=ECO 113,MAT 101,ENG 176,PSY 111,SPA 115,SPA 116,HIS 215", "--start=2:Fall"])
def f_past_term(d):  # put a remaining course into Year 1 Winter, before the first term to plan
    c = next(c for t in d["terms"] for c in t["courses"] if not c.startswith("FY"))
    for t in d["terms"]:
        if c in t["courses"]: t["courses"].remove(c)
    d["terms"].insert(0, {"kind": "Winter", "year": 1, "calendar": 2027, "courses": [c], "free": 3})
def f_done_again(d): d["terms"][0]["courses"].append("ECO 113")
CH = plan_for("data/2026-27/majors-auto/chemistry-ba.json")  # culminating CHE 471/472 (Dec 18 2026)
def f_capstone_early(d):  # move the culminating course into Year 3, swapped with a course from a Year 3 term of the same kind
    c = next(x for x in ("CHE 471", "CHE 472") if any(x in t["courses"] for t in d["terms"])); i = ti(d, c); j = yr(d, 3, d["terms"][i]["kind"])
    o = d["terms"][j]["courses"][0]; d["terms"][i]["courses"].remove(c); d["terms"][j]["courses"].remove(o); d["terms"][j]["courses"].append(c); d["terms"][i]["courses"].append(o)
def f_done_missing(d): d["done"] = d["done"] + ["ART 111"]  # a completed course the plan's course list leaves out
def f_late_not_allowed(d):  # a Year 2 deadline broken while planning starts in Year 2 (window still open): not excusable
    move(d, "ECO 114", yr(d, 3, "Fall")); d["late"] = {"ECO 114": "fake"}
def f_share_major(d):  # count three of the major's own courses for a minor too, so fewer than 7 stay unique
    used = {c for mm in d["minors"] for c, _ in mm["slots"]}
    own = [c for c, _ in d["major_slots"] if c in d["taken"] and c not in used][:3]
    sid = d["minors"][0]["slots"][0][1]
    d["minors"][0]["slots"] += [[c, sid] for c in own]
def f_minor_own_dept(d):
    mm = next(x for x in d["minors"] if "environmental-science" in x["spec"])
    i = yr(d, 3, "Fall"); add_course(d, "GEO 222", i); mm["slots"].append(["GEO 222", "science"])
def f_late_psy(d):
    c = next(c for c in ("PSY 231", "PSY 233", "PSY 234", "PSY 244", "PSY 247") if c in d["taken"]); move(d, c, yr(d, 4, "Fall"))
def f_eco_after(d):
    c = next(c for c in ("ECO 333", "ECO 337") if c in d["taken"]); move(d, "ECO 114", ti(d, c))
def f_no_field(d):  # remove every field course (GEO 168, 240, 337) from the plan: the field-course condition must fail
    gone = [c for c in d["taken"] if c in ("GEO 168", "GEO 240", "GEO 337")]
    d["taken"] = [c for c in d["taken"] if c not in gone]
    d["major_slots"] = [x for x in d["major_slots"] if x[0] not in gone]
    for t in d["terms"]: t["courses"] = [c for c in t["courses"] if c not in gone]

def ti(d, c): return next(i for i, t in enumerate(d["terms"]) if c in t["courses"])
def move(d, c, i): d["terms"][ti(d, c)]["courses"].remove(c); d["terms"][i]["courses"].append(c)
def fw(d): return [i for i, t in enumerate(d["terms"]) if t["kind"] != "Spring/May"]
def may(d): return [i for i, t in enumerate(d["terms"]) if t["kind"] == "Spring/May"]
def yr(d, y, kind): return next(i for i, t in enumerate(d["terms"]) if t["year"] == y and t["kind"] == kind)
def kn(d, area): return [c for c, a in d["knowledge"] if a == area]
def add_course(d, c, i): d["taken"].append(c); d["terms"][i]["courses"].append(c)
CROSS = [tuple(p["courses"]) for p in json.load(open("data/2026-27/cross-listed.json"))]
CORE = json.load(open("data/2026-27/core-map.json"))["courses"]
OFF = check_plan.OFF
def areas(c): return set((CORE.get(c) or {}).get("areas", []))
def first(pred, pool):
    for c in pool:
        if pred(c): return c
    raise LookupError("no course fits")

def f_cross(d):
    a, b = next(p for p in CROSS if p[0] not in d["taken"] and p[1] not in d["taken"])
    add_course(d, a, yr(d, 3, "Fall")); add_course(d, b, yr(d, 3, "Winter"))
def f_two_lines(d):
    c, s = d["major_slots"][0]; d["major_slots"].append([c, s + "-again"])
def f_minor_two_lines(d):
    c, s = d["minors"][0]["slots"][0]; d["minors"][0]["slots"].append([c, s + "-again"])
def f_minor_not_listed(d):
    c = d["minors"][0]["slots"][-1][0]; d["taken"].remove(c)
    for t in d["terms"]:
        if c in t["courses"]: t["courses"].remove(c)
def f_part_unit_knowledge(d):
    c = first(lambda c: "LA" in areas(c) and check_plan.units(c) < 1, sorted(CORE))
    add_course(d, c, yr(d, 3, "Fall")); d["knowledge"].append([c, "LA"])
def f_two_areas(d):
    c = first(lambda c: len(areas(c) & {"LA", "HS", "PP", "RP"}) > 1 and c not in d["taken"] and not check_plan.PRE.get(c), sorted(CORE))
    a1, a2 = sorted(areas(c) & {"LA", "HS", "PP", "RP"})[:2]
    add_course(d, c, yr(d, 3, "Fall")); d["knowledge"] += [[c, a1], [c, a2]]
def f_major_and_core(d):
    c = next(c for c, _ in d["major_slots"] if areas(c) & {"LA", "HS", "PP", "RP"})
    d["knowledge"].append([c, sorted(areas(c) & {"LA", "HS", "PP", "RP"})[0]])
def f_no_lab(d):
    sl = [c for c, a in d["knowledge"] if a == "SMSL" and "SL" in areas(c)]
    d["knowledge"] = [x for x in d["knowledge"] if x[0] not in sl]
def f_wl_mixed(d):
    w = sorted(kn(d, "WL")); lang = w[0].split()[0]
    other = first(lambda c: "WL" in areas(c) and c.split()[0] != lang and c.endswith("116"), sorted(CORE))
    d["knowledge"] = [x for x in d["knowledge"] if x[0] != w[1]] + [[other, "WL"]]
    i = ti(d, w[1]); d["terms"][i]["courses"].remove(w[1]); d["terms"][i]["courses"].append(other)
    d["taken"] = [other if c == w[1] else c for c in d["taken"]]
def f_no_skill(d):
    w1 = [c for c in d["taken"] if "W1" in areas(c)]
    for c in w1: d["taken"].remove(c); d["terms"][ti(d, c)]["courses"].remove(c)
    d["knowledge"] = [x for x in d["knowledge"] if x[0] not in w1]; d["major_slots"] = [x for x in d["major_slots"] if x[0] not in w1]
def f_rare(d):
    c = first(lambda c: (OFF.get(c) or {}).get("pattern") == "rare" and c not in d["taken"] and not check_plan.PRE.get(c), sorted(OFF))
    add_course(d, c, yr(d, 3, "Fall"))
def f_placed_twice(d): c = d["terms"][0]["courses"][0]; d["terms"][3]["courses"].append(c)
def f_not_placed(d):
    c = next(c for c in d["terms"][fw(d)[4]]["courses"]); d["terms"][fw(d)[4]]["courses"].remove(c)
def f_placed_not_listed(d): d["terms"][fw(d)[5]]["courses"].append("ECO 461" if "ECO 461" not in d["taken"] else "HIS 264")
def f_piece_base(d):
    for t in d["terms"]: t["courses"] = [c.replace("MUS 901 (", "MUS 121 (") for c in t["courses"]]
def f_piece_units(d):
    for t in d["terms"]: t["courses"] = [re.sub(r"^MUS 901 \((\d+)/8\)$", r"MUS 901 (\1/9)", c) for c in t["courses"]]
    d["terms"][-2]["courses"].append("MUS 901 (9/9)")
def f_piece_may(d):
    c = next(c for t in d["terms"] for c in t["courses"] if c.startswith("MUS 901 (8/"))
    d["terms"][ti(d, c)]["courses"].remove(c); d["terms"][may(d)[-1]]["courses"].append(c)
def f_repeat_count(d):  # THR 051 planned three times instead of four
    for t in d["terms"]: t["courses"] = [re.sub(r"^THR 051 \((\d)/4\)$", r"THR 051 (\1/3)", c) for c in t["courses"] if c != "THR 051 (4/4)"]
def f_repeat_once(d):  # THR 051 placed once, as a plain course
    i = next(i for i, t in enumerate(d["terms"]) if "THR 051 (1/4)" in t["courses"])
    for t in d["terms"]: t["courses"] = [c for c in t["courses"] if not c.startswith("THR 051 (")]
    d["terms"][i]["courses"].append("THR 051")
def f_cert_core(d):  # a certificate course also counted for a Core Knowledge area, though the plan says no double counting
    # a certificate-only course; the area need not fit (the overlap rule must fire whatever else is wrong)
    c = next(c for c, _ in d["certificate"]["slots"] if c not in [x for x, _ in d["major_slots"]])
    d["knowledge"].append([c, (sorted(areas(c) & {"LA", "HS", "PP", "RP"}) or ["HS"])[0]])
def f_minor_core(d):  # the same for a minor course
    c = next(c for c, _ in d["minors"][0]["slots"] if areas(c) & {"LA", "HS", "PP", "RP", "SM", "SL"})
    a = sorted(areas(c) & {"LA", "HS", "PP", "RP"}) or ["SMSL"]
    d["knowledge"].append([c, a[0]])
def f_may_heavy(d):  # two full courses in one May term
    i = may(d)[1]; d["terms"][i]["free"] = 0
    for c in [c for c in d["terms"][fw(d)[5]]["courses"] if check_plan.units(c) == 1 and not (OFF.get(c) or {}).get("terms")][:2]: move(d, c, i)
def f_may_empty(d): d["terms"][may(d)[0]].update(free=0, courses=[])
def f_five_full(d):  # five full courses in one Fall
    i = yr(d, 3, "Fall"); d["terms"][i]["free"] = 0
    pool = [c for j in fw(d) if j != i and d["terms"][j]["year"] >= 3 for c in d["terms"][j]["courses"] if check_plan.units(c) >= 1]
    while sum(1 for c in d["terms"][i]["courses"] if check_plan.units(c) >= 1) <= 4: move(d, pool.pop(), i)
def f_below_full_time(d):
    i = max(fw(d), key=lambda i: d["terms"][i]["free"]); d["terms"][i]["free"] = 0
    while sum(check_plan.units(c) for c in d["terms"][i]["courses"]) >= 3:
        c = d["terms"][i]["courses"][-1]; d["terms"][i]["courses"].remove(c); d["terms"][fw(d)[0]]["courses"].append(c)
def f_fall_tuition(d):  # Year 1 Fall over 4.5 units counting lessons
    i = yr(d, 1, "Fall")
    for item in ("MUS 902 (1/", "MUS 903 (1/"):
        c = next(c for t in d["terms"] for c in t["courses"] if c.startswith(item))
        if c not in d["terms"][i]["courses"]: d["terms"][ti(d, c)]["courses"].remove(c); d["terms"][i]["courses"].append(c)
    d["terms"][i]["free"] += 0.5
def f_winter_tuition(d):
    w = yr(d, 2, "Winter"); m = w + 1
    for c in [c for t in d["terms"] for c in t["courses"] if c.startswith("MUS 902 (")][:3]: d["terms"][ti(d, c)]["courses"].remove(c); d["terms"][w]["courses"].append(c)
    d["terms"][w]["free"] += 0.5
def f_unflagged_overload(d):  # a Fall at 4.5 units of required courses and own choice, the plan not naming it as needing the advisor's approval
    i = yr(d, 1, "Fall"); t = d["terms"][i]
    t["free"] = 4.5 - sum(check_plan.units(c) for c in t["courses"] if not check_plan.extra_load(c)); d["load_approval"] = []
def f_short_total(d):
    i = max(fw(d), key=lambda i: d["terms"][i]["free"]); d["terms"][i]["free"] -= 1
def f_term_limit(d):  # a Winter-only course placed in Fall
    c = first(lambda c: (OFF.get(c) or {}).get("terms") == ["WINTER"] and c not in d["taken"] and not check_plan.PRE.get(c), sorted(OFF))
    add_course(d, c, yr(d, 3, "Fall"))
def ti_year(d, c): return d["terms"][ti(d, c)]["year"]
def f_may_unnamed(d):
    c = first(lambda c: c in d["terms"][fw(d)[6]]["courses"] and not (OFF.get(c) or {}).get("terms") and check_plan.units(c) == 1, d["terms"][fw(d)[6]]["courses"])
    move(d, c, may(d)[2])
def f_parity(d):
    c = first(lambda c: (OFF.get(c) or {}).get("parity") and not check_plan.PRE.get(c) and c not in d["taken"], sorted(OFF))
    o = OFF[c]; i = next(i for i in may(d) if (d["terms"][i]["calendar"] % 2 == 0) != (o["parity"] == "even"))
    add_course(d, c, i); d["terms"][i]["free"] = 0
def f_standing_word(d):  # a sophomore-standing course in Year 1
    c = first(lambda c: any(p.strip().lower() == "sophomore standing or above" for p in (check_plan.PRE.get(c) or {}).get("unparsed", [])) and not (check_plan.PRE.get(c) or {}).get("all_of") and c not in d["taken"], sorted(check_plan.PRE))
    add_course(d, c, 0)
def f_prereq_order(d):
    c = first(lambda c: (check_plan.PRE.get(c) or {}).get("all_of") and ti(d, c) > 1 and not c.startswith("FY"), d["taken"]); move(d, c, 0)
def f_lang_late(d): move(d, sorted(kn(d, "WL"))[1], yr(d, 3, "Winter"))
def f_psy220(d): move(d, "PSY 220", yr(d, 3, "Fall"))
def f_eco_late(d): move(d, "ECO 113", yr(d, 3, "Fall"))
def f_edu221(d): move(d, "EDU 221", yr(d, 2, "Fall"))
def f_shared(d):  # two archaeology-minor courses also counted for the major (limit: one)
    sid = d["major_slots"][-1][1]
    for c in [c for c, _ in d["minors"][0]["slots"]][:2]: d["major_slots"].append([c, sid])
def f_same_disc(d):  # two HS courses from one department
    free_hs = [c for c in sorted(CORE) if "HS" in areas(c) and c not in d["taken"] and not check_plan.PRE.get(c)]
    dep = next(x.split()[0] for x in free_hs if sum(1 for y in free_hs if y.split()[0] == x.split()[0]) >= 2)
    a, b = [x for x in free_hs if x.split()[0] == dep][:2]
    d["knowledge"] = [x for x in d["knowledge"] if x[1] != "HS"] + [[a, "HS"], [b, "HS"]]
    add_course(d, a, yr(d, 3, "Fall")); add_course(d, b, yr(d, 3, "Winter"))
def f_placeholder_missing(d):
    k = next(k for k, v in d["placeholders"].items() if v["program"] == "classical-studies-ba"); del d["placeholders"][k]
def f_minor_extra_unlisted(d): d["minors"][0].setdefault("extra", []).append("ECO 999")
def f_minor_extra_shared(d): d["minors"][0].setdefault("extra", []).append(d["major_slots"][0][0])
def f_minor_wrong_dept(d):  # the economics-minor's own department is ECO only; PSY is not, even as a planted "extra" pick
    d["minors"][0].setdefault("extra", []).append("PSY 111")
    add_course(d, "PSY 111", yr(d, 4, "Spring/May"))


# 2026-27 sections (schedule.json): the base plans start in Fall 2026, so Year 1 is 2026-27
SCH = check_plan.SCH
def t26(d): return [t for t in (d.get("terms") or []) + ((d.get("pathway") or {}).get("terms") or []) if (t["calendar"] if t["kind"] == "Fall" else t["calendar"] - 1) == 2026 and t.get("sections")]
def nu_fall(d): return next(t for t in d["pathway"]["terms"] if t["kind"] == "Fall" and t["year"] == 1)
def nu_sec(d, c): return next(e for e in nu_fall(d)["sections"] if e["course"] == c)
def nu_fixed_fall(d, che_sec, che_lab):  # first Fall = FY 101, CHE 161, KIP 162, NUR 111 with the given CHE 161 section (fixed case, not solver ties)
    pw = d["pathway"]; t = nu_fall(d)
    for u in pw["terms"]:
        if u is not t and "CHE 161" in u["courses"]: u["courses"].remove("CHE 161"); u["sections"] = [e for e in u.get("sections", []) if e["course"] != "CHE 161"]
    pw["not_placed"] = [c for c in pw["not_placed"] if c != "CHE 161"] + [c for c in t["courses"] if c not in ("FY 101", "KIP 162", "NUR 111", "CHE 161")]
    t["courses"], t["free"] = ["FY 101", "CHE 161", "KIP 162", "NUR 111"], 0
    meet = lambda c, sec: next(x["meet"] for x in SCH["sections"][c] if x["term"] == "FALL" and x["sec"] == sec)
    lab = lambda c, sec: next(x["meet"] for x in SCH["labs"][c] if x["term"] == "FALL" and x["sec"] == sec)
    fixed = [meet("CHE 161", che_sec), lab("CHE 161", che_lab), meet("KIP 162", "A"), lab("KIP 162", "A1"), meet("NUR 111", "A")]
    fy = next(x["sec"] for x in SCH["sections"]["FY 101"] if x["term"] == "FALL" and x["meet"] and not any(check_plan_clash(x["meet"], m) for m in fixed))
    t["sections"] = [{"course": "FY 101", "section": fy, "lab": None}, {"course": "CHE 161", "section": che_sec, "lab": che_lab},
                     {"course": "KIP 162", "section": "A", "lab": "A1"}, {"course": "NUR 111", "section": "A", "lab": None}]
def f_nu_collision(d): nu_fixed_fall(d, "C", "C1")  # fixed case (Dec 5 2026, ChatGPT review): CHE 161 lab C1 Tue 10:40-1:10 against KIP 162 lab A1 Tue/Thu 10:00-11:45
def f_nu_no_lecture(d): t = nu_fall(d); t["sections"] = [e for e in t["sections"] if e["course"] != "KIP 162"]
def f_nu_bad_section(d): nu_sec(d, "KIP 162")["section"] = "ZZ"
def f_nu_no_lab(d): nu_sec(d, "KIP 162")["lab"] = None
def f_nu_load(d, kind, year, total, approved):  # set a Hanover term's own-choice units so it holds `total` units; `approved` records the approval and any extra tuition
    tt = d["pathway"]["terms"]
    t = next(t for t in tt if t["kind"] == kind and t["year"] == year)
    t["free"] = total - sum(check_plan.units(c) for c in t["courses"] if not check_plan.extra_load(c))
    d["load_approval"] = [{"kind": kind, "calendar": t["calendar"]}] if approved else []
    spring = next((u for u in tt if u["year"] == year and u["kind"] == "Spring/May"), None)
    over = (kind == "Fall" and total > 4.5) or (kind == "Winter" and spring is not None and total + sum(check_plan.units(c) for c in spring["courses"]) + spring["free"] > 5.5)
    d["load_tuition"] = [{"kind": kind, "calendar": t["calendar"]}] if over else []  # written out by hand here, not by the checker's own function
def f_pw_no_fy(d):  # the First-Year Seminar removed from the first Fall while its half unit stays counted
    t = next(t for t in d["pathway"]["terms"] if t["kind"] == "Fall" and t["year"] == 1)
    t["courses"].remove("FY 101"); t["sections"] = [e for e in t["sections"] if e["course"] != "FY 101"]
def f_no_section(d): t = t26(d)[0]; t["sections"].pop(0)
def f_bad_section(d): t = t26(d)[0]; t["sections"][0]["section"] = "ZZ"
def f_lab_missing(d):
    for t in t26(d):
        for e in t["sections"]:
            if e["lab"]: e["lab"] = None; return
    raise ValueError("no lab course in 2026-27")
def f_lab_wrong(d):
    for t in t26(d):
        for e in t["sections"]:
            if not e["lab"] and not SCH["labs"].get(e["course"]): e["lab"] = "A1"; return
def f_clash(d):
    kinds = {"Fall": "FALL", "Winter": "WINTER", "Spring/May": "MAY"}
    for t in t26(d):
        k = kinds[t["kind"]]
        for e in t["sections"]:
            m = next(x for x in SCH["sections"][e["course"].split(" (")[0]] if x["term"] == k and x["sec"] == e["section"])["meet"]
            for c, secs in SCH["sections"].items():
                if c in d["taken"] or SCH["labs"].get(c): continue
                for x in secs:
                    if x["term"] == k and x["meet"] and check_plan_clash(m, x["meet"]):
                        t["courses"].append(c); t["sections"].append({"course": c, "section": x["sec"], "lab": None}); return
def check_plan_clash(m1, m2): return any(set(a) & set(b) and s1 < e2 and s2 < e1 for a, s1, e1 in m1 for b, s2, e2 in m2)
def f_extra_section(d): t = t26(d)[0]; t["sections"].append({"course": "ECO 999", "section": "A", "lab": None})

FAULTS = [
    ("study abroad:", EC, lambda d: d.update(study_abroad=[next((t["year"]-1)*3+["Fall","Winter","Spring/May"].index(t["kind"]) for t in d["terms"] if t["year"]==3 and t["courses"])])),
    ("early graduation:", EC, lambda d: d.update(early_graduation=True)),  # (message the oracle must give, base plan, how to break the rule)
    ("major: extra course EDU 221 is missing, shared, outside its departments or restricted", DM, lambda d: d.update(major_extra=["EDU 221"])),
    ("credit: a course waived by completed higher credit is planned again", PH, lambda d: d.update(done=[*d.get("done", []), "MAT 122"])),
    ("a course appears twice in the course list", B, lambda d: d["taken"].append(d["taken"][0])),
    ("are the same course under two numbers", B, f_cross),
    ("pair:", B, lambda d: (add_course(d, "BIO 161", yr(d, 1, "Fall")), add_course(d, "BIO 165", yr(d, 1, "Winter")))),
    ("fills two requirement lines", B, f_two_lines),
    ("is counted but not in the course list", B, lambda d: d["major_slots"].append(["ECO 461", "track-three"])),
    ("more than two minors", M, lambda d: d.update(minors=d["minors"] * 3)),
    ("the same minor twice", M, lambda d: d.update(minors=d["minors"] * 2)),
    ("minor economics-minor", M, f_minor_two_lines),
    ("is counted but not in the course list", M, f_minor_not_listed),
    ("major: the program data calls for", CL, f_placeholder_missing),
    ("minor medieval-renaissance-studies-minor: the catalogue requires", MR, lambda d: d["placeholders"].pop(next(k for k, v in d["placeholders"].items() if v["program"] == "medieval-renaissance-studies-minor"))),
    ("does not allow this minor with", M, lambda d: d.update(major_id="economics-ba")),
    ("extra course ECO 999 not in the course list", M, f_minor_extra_unlisted),
    ("minor economics-minor: extra course EDU 221 is restricted; fillers must be open to anyone", M, lambda d: d["minors"][0].setdefault("extra", []).append("EDU 221")),
    ("First-Year Seminar: waiver disagrees with the first Hanover term (catalogue p.28)", B, lambda d: d.update(hanover_start=d["entry_year"], hanover_start_term="Winter", start_index=1, fy_units=.5)),
    ("is also used elsewhere", M, f_minor_extra_shared),
    ("is not from the minor's own department", M, f_minor_wrong_dept),
    ("course(s) used for no other program", M, lambda d: d["minors"][0].update(slots=[x for x in d["minors"][0]["slots"] if x[0] in {c for c, _ in d["major_slots"]}] + [x for x in d["minors"][0]["slots"] if x[0] not in {c for c, _ in d["major_slots"]}][:1])),
    ("courses shared with another program", AR, f_shared),
    ("but not in the course list", B, lambda d: d["knowledge"].append(["HIS 264", "HS"])),
    ("does not carry", B, lambda d: d["knowledge"].append(["BUSN 211", "LA"])),
    ("one alone cannot fill a Knowledge", B, f_part_unit_knowledge),
    ("counted for two Knowledge areas", B, f_two_areas),
    ("counted for both the major and the Core", B, f_major_and_core),
    ("Core: LA needs 2", B, lambda d: d.update(knowledge=[x for x in d["knowledge"] if x[0] != kn(d, "LA")[0]])),
    ("from the same discipline", B, f_same_disc),
    ("no lab science", B, f_no_lab),
    ("World Language should be", B, f_wl_mixed),
    ("no course meets W1", B, f_no_skill),
    ("units: oracle counts", B, lambda d: d.update(units_used=d["units_used"] - 1)),
    ("prerequisite:", B, lambda d: d.update(taken=[c for c in d["taken"] if c != "BUSN 211"])),
    ("needs permission, travel", B, lambda d: add_course(d, "ENG 350", yr(d, 3, "Fall"))),
    ("is rarely offered", B, f_rare),
    ("is a special-topics, directed-study or placement course", B, lambda d: add_course(d, "ECO 260", yr(d, 3, "Fall"))),
    ("term plan: missing", B, lambda d: d.update(terms=None)),
    ("placed twice", B, f_placed_twice),
    ("is not placed in any term", B, f_not_placed),
    ("is placed but not in the course list", B, f_placed_not_listed),
    ("is split into terms but is neither an unnamed item", MU, f_piece_base),
    ("is not a certificate", SJ, lambda d: d["certificate"].update(spec="data/2026-27/minors/sociology-minor.json")),
    ("certificate: SJ 161 fills two requirement lines", SJ, lambda d: d["certificate"]["slots"].append(["SJ 161", "defining"])),
    ("certificate: SJ 402 is counted but not in the course list", SJ, lambda d: (d.update(taken=[c for c in d["taken"] if c != "SJ 402"]), [t.update(courses=[c for c in t["courses"] if c != "SJ 402"]) for t in d["terms"]])),
    ("certificate: requirement 'required' needs SJ 403", SJ, lambda d: d["certificate"].update(slots=[x for x in d["certificate"]["slots"] if x[0] != "SJ 403"])),
    ("counted for both the certificate and the Core", SJ, f_cert_core),
    ("minor and the Core (plan says no overlap)", M, f_minor_core),
    ("is planned 3 times; the program requires it 4 times", TH, f_repeat_count),
    ("the term plan has it once", TH, f_repeat_once),
    ("PHY 301 is in Spring/May but the catalogue names no term", PH, lambda d: move(d, "PHY 301 (2/2)", may(d)[-1])),  # a later time is checked too (THR 051 ran in a May term in 2025-26, so May is now allowed for it)
    ("units: the plan adds", TH, lambda d: d.update(extra_units=d["extra_units"] + 1, units_used=d["units_used"] + 1)),
    ("is open only to juniors and seniors", PH, lambda d: move(d, "PHY 301 (1/2)", yr(d, 2, "Fall"))),
    ("must be taken by Year 2", EV, lambda d: move(d, "ENV 201", yr(d, 3, "Winter"))),
    ("somewhere in the plan", EV, f_no_field),
    ("before the first term to plan", ST, f_past_term),
    ("already completed", ST, f_done_again),
    ("but the catalogue does not say it may be repeated", ST, lambda d: d.update(done_times={"ECO 113": 2})),  # Dec 18 2026: a completed course counted twice
    ("senior culminating experience", CH, f_capstone_early),  # Dec 18 2026: capstone before the final year
    ("is completed but not in the course list", ST, f_done_missing),
    ("should be done by the end of Year 2", ST, f_late_not_allowed),
    ("used for no minor", HM, f_share_major),
    ("too many courses shared with a minor", GS, lambda d: d["minors"][0]["slots"].extend([[c, "five"] for c, _ in d["major_slots"][2:4]])),
    ("Latin: four 300-level Latin units cannot be met", LA, lambda d: d["major_slots"].remove(["LAT 324", "latin-upper"])),
    ("the Secondary Education methods course for", SH, f_wrong_methods),
    ("is a year at Ivy Tech, but Hanover courses are placed in it", NU, lambda d: f_pw_move(d, "PSY 111", "Fall", 2)),
    ("above the normal load", NU, lambda d: f_pw_move(d, "PSY 111", "Fall", 4)),
    ("is placed twice", NU, lambda d: d["pathway"]["terms"][1]["courses"].append(d["pathway"]["terms"][0]["courses"][1])),
    ("is an Ivy Tech course but is placed in a Hanover term", NU, lambda d: f_pw_move(d, "APHY 201", "Spring/May", 1) or d["pathway"]["terms"][2]["courses"].pop(0)),
    ("a term it did not run in", NU, lambda d: f_pw_move(d, "NUR 462", "Fall", 4) or next(t for t in d["pathway"]["terms"] if t["kind"] == "Fall" and t["year"] == 4)["courses"].remove("COM 327") or d["pathway"]["not_placed"].append("COM 327")),
    ("belongs in Year 4", NU, f_pw_y1),
    ("when Year 3 is at Ivy Tech", NU, lambda d: f_pw_move(d, "HFA 066", "Fall", 1)),
    ("is before the first term to plan", NU, lambda d: d.__setitem__("start_index", 1)),
    ("comes before its prerequisite", NU, lambda d: (lambda w, f: (w["courses"].remove("KIP 186"), f["courses"].remove("KIP 162"), w["courses"].append("KIP 162"), f["courses"].append("KIP 186")))(next(t for t in d["pathway"]["terms"] if t["kind"] == "Winter" and t["year"] == 1), next(t for t in d["pathway"]["terms"] if t["kind"] == "Fall" and t["year"] == 1))),
    ("is neither placed in a Hanover term nor listed as not placed", NU, lambda d: d["pathway"]["not_placed"].pop()),
    ("is listed as not placed but is placed", NU, lambda d: d["pathway"]["not_placed"].append("PSY 111")),
    ("only the Nursing 1+2+1 program is taken partly at another school", HM, lambda d: d.__setitem__("pathway", {"terms": [], "not_placed": [], "away": []})),
    ("the same major twice", DM, lambda d: f_m2(d, spec=d["major_spec"])),
    ("both must be Bachelor of Arts majors", DM, lambda d: f_m2(d, spec="data/2026-27/majors-auto/biology-bs.json")),
    ("the catalogue does not allow this pair", DM, f_m2_barred),
    ("the program data calls for", DM, lambda d: f_m2(d, spec="data/2026-27/majors-auto/international-studies-ba.json")),
    ("used for no other program; the catalogue requires 7", DM, f_m2_shared),
    ("counted for both the second major and the Core", DM, f_m2_core),
    ("is not from the second major's own department", DM, f_m2_wrong_dept),
    ("extra course EDU 221 is restricted; fillers must be open to anyone", DM, lambda d: d["major2"].setdefault("extra", []).append("EDU 221")),
    ("from the major's own department", GE, f_minor_own_dept),
    ("eligibility: BIO 462", B, lambda d: add_course(d, "BIO 462", yr(d, 4, "Fall"))),
    ("prerequisite count: BCH 412", BC, lambda d: move(d, "BCH 412", yr(d, 2, "Fall"))),
    ("must come after ECO 114", IN, f_eco_after),
    ("must be done by the end of Year 3 for this major", PS, f_late_psy),
    ("prerequisite order: ENGR 409", ES, lambda d: move(d, "ENGR 409", ti(d, "ENGR 408"))),
    ("needs senior standing", TH, lambda d: move(d, "THR 471", yr(d, 3, "Fall"))),
    ("quarter-unit terms but is", MU, f_piece_units),
    ("pieces missing or repeated", MU, lambda d: [t.update(courses=[c for c in t["courses"] if not c.startswith("MUS 902 (1/")]) for t in d["terms"]]),
    ("two terms of", MU, lambda d: (lambda c: (d["terms"][ti(d, c)]["courses"].remove(c), d["terms"][ti(d, "MUS 901 (1/8)")]["courses"].append(c)))("MUS 901 (2/8)")),
    ("placed in a Spring/May term", MU, f_piece_may),
    ("is not in the same term as student teaching", E, lambda d: move(d, "EDU 403", 0 if ti(d, "EDU 456") != 0 else 1)),
    ("must be finished before student teaching", E, lambda d: move(d, "EDU 302", min(ti(d, "EDU 456") + 1, len(d["terms"]) - 2))),
    ("even load: Years 2-4", MU, lambda d: (d["terms"][fw(d)[2]].update(free=d["terms"][fw(d)[2]]["free"] + 1.25), d["terms"][fw(d)[7]].update(free=d["terms"][fw(d)[7]]["free"] - 1.25))),
    ("even load: Year 1", MU, lambda d: (d["terms"][0].update(free=d["terms"][0]["free"] + 2), d["terms"][fw(d)[7]].update(free=d["terms"][fw(d)[7]]["free"] - 2))),
    ("exam:", MU, lambda d: move(d, "MUS 499", fw(d)[-2])),
    ("(limit 1)", B, f_may_heavy),
    ("is not planned", B, f_may_empty),
    ("units (limit", B, lambda d: d["terms"][0].update(free=d["terms"][0]["free"] + 2)),
    ("full courses", B, f_five_full),
    ("full time needs 3", B, f_below_full_time),
    ("the terms costing extra tuition are", MU, f_fall_tuition),
    ("the terms costing extra tuition are", MU, f_winter_tuition),
    ("the terms needing the advisor's approval are", MU, f_unflagged_overload),
    ("courses plus free units add to", B, f_short_total),
    ("First-Year Seminar is not in the first Fall", B, lambda d: move(d, "FY 101", 1)),
    ("but the catalogue limits it to", B, f_term_limit),
    ("but the catalogue names no term", B, f_may_unnamed),
    ("-numbered years", B, f_parity),
    ("needs senior standing", B, lambda d: move(d, "BUSN 411", 3)),
    ("needs sophomore standing", B, f_standing_word),
    ("ran in opposite terms in both schedule years", EC, lambda d: move(d, "ECO 214", ti(d, "ECO 213"))),
    ("standing or permission, which the plan must flag", B, lambda d: add_course(d, "COM 210" if "COM 210" not in d["taken"] else "ARTD 210", 0)),
    ("prerequisite order:", B, f_prereq_order),
    ("Core HFA course", B, lambda d: move(d, next(c for c in d["taken"] if c.startswith("HFA ")), 0)),
    ("language course", B, f_lang_late),
    ("open only to first-year students", B, lambda d: add_course(d, "BIO 161", yr(d, 2, "Fall"))),
    ("may not be taken after", B, lambda d: (add_course(d, "FRE 227", yr(d, 3, "Fall")), add_course(d, "FRE 228", yr(d, 4, "Fall")))),
    ("PSY 220 should be completed", PS, f_psy220),
    ("should be done by the end of Year 2", B, f_eco_late),
    ("EDU 221 (Education gateway)", E, f_edu221),
    ("with no section from the 2026-27 schedule", B, f_no_section),
    ("is not on the 2026-27 schedule for", B, f_bad_section),
    ("needs one of its lab sections", EV, f_lab_missing),
    ("does not go with section", B, f_lab_wrong),
    ("meet at the same time", B, f_clash),
    # Nursing's 2026-27 Hanover terms: the exact lecture and lab named (Dec 5 2026, ChatGPT review)
    ("class times: CHE 161 and KIP 162 meet at the same time", NU, f_nu_collision),
    # two Senior Theses in one term (catalogue p.15; Dec 5 2026, ChatGPT review, Batch 2)
    ("and the plan does not say they need the committee's permission", EH, lambda d: f_theses_together(d, False)),
    ("but that is not what the terms hold", EH, lambda d: d.__setitem__("two_theses", [{"kind": "Fall", "calendar": 2029, "courses": ["ENG 471", "HIS 471"]}])),
    ("two theses: record needs only the checked term and thesis courses", EH, lambda d: f_theses_single_term(d, lambda r, d: r.append({"kind": "Fall", "calendar": 2026, "courses": ["ENG 471"]}))),
    ("two theses: record needs only the checked term and thesis courses", EH, lambda d: f_theses_rec(d, lambda r, d: r.append({"kind": r[0]["kind"], "calendar": r[0]["calendar"], "courses": []}))),
    ("but that is not what the terms hold", EH, lambda d: f_theses_rec(d, lambda r, d: r[0].update(courses=["ENG 471", "HIS 471", "ENG 240"]))),  # a course that is not a thesis in the record
    ("but that is not what the terms hold", EH, lambda d: f_theses_rec(d, lambda r, d: r[0].update(courses=["ENG 471", "GEO 471"]))),
    ("more than once", EH, lambda d: f_theses_rec(d, lambda r, d: r.append(dict(r[0])))),  # the same record twice
    ("two theses: record needs only the checked term and thesis courses", EH, lambda d: f_theses_rec(d, lambda r, d: r[0].update(text="Permission already granted by Student Academic Assistance Committee for ENG 471 and HIS 471 in Fall 2026."))),
    ("two theses: record needs only the checked term and thesis courses", EH, lambda d: f_theses_rec(d, lambda r, d: r[0].update(text=["Permission already granted"]))),
    ("two theses: records must be a list", EH, lambda d: d.update(two_theses=4)),
    ("no timetable: two_theses must be empty", B, lambda d: d.update(terms=None, no_term_plan=True, two_theses=[{"kind": "Fall", "calendar": 2029, "courses": ["ENG 471", "HIS 471"]}])),
    ("no timetable: load_approval must be empty", B, lambda d: d.update(terms=None, no_term_plan=True, load_approval=[{"kind": "Fall", "calendar": 2029}])),
    ("no timetable: load_tuition must be empty", B, lambda d: d.update(terms=None, no_term_plan=True, load_tuition=[{"kind": "Fall", "calendar": 2029}])),
    ("winter load: Spring/May start must carry", B, lambda d: d.update(start_index=2, winter_load_unknown=False)),
    ("winter load: Spring/May start must carry", B, lambda d: d.update(winter_load_unknown=True)),

    ("sections: KIP 162 is in Fall 2026 with no section from the 2026-27 schedule", NU, f_nu_no_lecture),
    ("sections: KIP 162 section ZZ is not on the 2026-27 schedule for Fall", NU, f_nu_bad_section),
    ("sections: KIP 162 section A needs one of its lab sections", NU, f_nu_no_lab),
    ("above the normal load (4)", NU, lambda d: f_nu_load(d, "Winter", 1, 4.25, False)),
    ("above the most the catalogue allows with the advisor's approval (5.25)", NU, lambda d: f_nu_load(d, "Fall", 1, 5.5, True)),
    ("above the most the catalogue allows with the advisor's approval (1.25)", NU, lambda d: f_nu_load(d, "Spring/May", 1, 1.5, True)),
    ("the First-Year Seminar (FY 101) is counted but not in the first Fall", NU, f_pw_no_fy),
    ("units (limit 1)", B, lambda d: next(t for t in d["terms"] if t["kind"] == "Spring/May").update(free=1.5 - sum(check_plan.units(c) for c in next(t for t in d["terms"] if t["kind"] == "Spring/May")["courses"] if not check_plan.extra_load(c)))),
    ("but are not planned there", B, f_extra_section),
    ("but the catalogue says it is not open to students with credit in", PH, lambda d: move(d, "MAT 101", fw(d)[-1])),
    ("a Senior course belongs in Year 4", EC, lambda d: move(d, "ECO 461", yr(d, 2, "Winter"))),
    ("is planned for a student placed into calculus", EC, lambda d: add_course(d, "MAT 113", yr(d, 3, "Fall"))),
    ("has two sections in", B, lambda d: t26(d)[0]["sections"].append(dict(t26(d)[0]["sections"][0]))),
    ("but the final 2026-27 schedule lists it in", B, lambda d: move(d, next(e["course"] for e in t26(d)[0]["sections"] if e["course"] != "FY 101" and "WINTER" not in SCH["terms"]["2026-27"].get(e["course"], [])), 1)),
]

# Controls (Dec 5 2026, ChatGPT review): plans that must pass. A checker that rejects these is wrong in the other direction.
EA = plan_for("data/2026-27/majors/economics-ba.json", extra=["--early-graduation", "--done=ECO 113,ECO 114,SPA 115,SPA 116,HIS 215,HIS 216,AST 166,THS 173"])
CONTROLS = [
    ("valid early plan with final-Winter senior seminar", EA, lambda d: None),
    ("valid Nursing plan as made", NU, lambda d: None),
    ("Journalism minor with an English extra course (ENG/COM 251 is cross-listed, so English is its own department)", JN, lambda d: None),
    ("English + History with both theses in one term, recorded so the committee note prints (p.15)", EH, lambda d: f_theses_together(d, True)),
    ("two theses with checked fields only", EH, lambda d: f_theses_together(d, True)),
    ("no timetable and empty records", B, lambda d: d.update(terms=None, no_term_plan=True)),
    ("Nursing Fall at 5.25 units with an approved overload (p.14)", NU, lambda d: f_nu_load(d, "Fall", 1, 5.25, True)),
    ("Nursing Winter at 5.25 units with an approved overload (p.14)", NU, lambda d: f_nu_load(d, "Winter", 1, 5.25, True)),
    ("Nursing Spring at 1.25 units with an approved overload (p.14)", NU, lambda d: f_nu_load(d, "Spring/May", 1, 1.25, True)),
    ("Nursing Fall with CHE 161 B, lab B1 beside KIP 162 A, lab A1 (no clash)", NU, lambda d: nu_fixed_fall(d, "B", "B1")),
]
bad_controls = []
for name, base, f in CONTROLS:
    d = copy.deepcopy(base); f(d); got = check(d)
    if got: bad_controls.append(f"{name}: rejected: {got[:2]}")
from engine.plan_text import thesis_text
three = thesis_text({"kind": "Winter", "calendar": 2029, "courses": ["ARTD 471", "ENG 471", "HIS 471"]})
if "Registrar" not in three or "both" in three or "permission already" in three: bad_controls.append("three theses: wording does not ask the Registrar to confirm")
missed, setup = [], []
spring = copy.deepcopy(B); spring.update(start_index=2, winter_load_unknown=True)
if not any("winter load:" in x for x in check(spring, "")): missed.append("Spring-start warning missing from printed plan was not caught")
if any("winter load:" in x for x in check(B, "")): bad_controls.append("ordinary start wrongly needs the Spring warning")
caught_msgs = []
for want, base, f in FAULTS:
    d = copy.deepcopy(base)
    try: f(d)
    except Exception as e: setup.append(f"{want}: could not plant ({type(e).__name__}: {e})"); continue
    got = check(d)
    if any(want in x for x in got): caught_msgs += [x for x in got if want in x]
    else: missed.append(f"{want}: NOT caught by its rule; oracle said {got[:2]}")

# coverage: every message site in check_plan.py must have at least one fault whose message matched it
src = open(os.path.join(ROOT, "tests/oracle/check_plan.py")).read().split("\n")
sites = []
for n, line in enumerate(src, 1):
    m = re.search(r'p\.append\(f?"(.*?)"\)?\s*$', line) or re.search(r'p\.append\(f?"(.*)', line)
    if not m: continue
    lit = re.split(r"\{[^}]*\}", m.group(1).replace('\\"', '"'))
    parts = [x for x in lit if len(x.strip()) >= 6]
    sites.append((n, parts, line.strip()[:90]))
uncovered = [(n, txt) for n, parts, txt in sites if not any(all(p in msg for p in parts) for msg in caught_msgs)]

print(f"{len(FAULTS)} planted faults: {len(FAULTS) - len(missed) - len(setup)} caught by their own rule, {len(missed)} missed, {len(setup)} could not be planted")
for x in missed + setup: print("  " + x)
print(f"{len(CONTROLS)} controls that must pass: {len(CONTROLS) - len(bad_controls)} passed")
for x in bad_controls: print("  " + x)
print(f"{len(sites)} oracle messages; {len(sites) - len(uncovered)} exercised by a fault; {len(uncovered)} not exercised:")
for n, txt in uncovered: print(f"  line {n}: {txt}")
sys.exit(1 if missed or setup or uncovered or bad_controls else 0)
