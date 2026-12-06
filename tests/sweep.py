"""Full input sweep: run many input combinations through the same path the live site uses (api/_common.run_plan, which
runs the engine and then the independent checker) and record every result.

Judging rule (written before the first run, Dec 1 2026):
  PASS     run_plan returns 200: the plan was made and the independent checker found nothing.
  FAIL     run_plan returns 500 with checker_problems (the checker rejected the plan), 500 "could not solve", or 504.
  REJECTED run_plan returns 400: the input is not allowed. Expected only for a minor in the major's own discipline
           (catalogue p.12) or a minor listed twice; any other 400 is a FAIL.
A FAIL is a defect until shown otherwise (for "could not solve": shown that the catalogue makes the combination impossible).

Combinations (about 1,500; seed 20261201 for the random part):
  A  every major and version x math basic/precalc/calc x Core overlap off/on x entry 2026/2027
  B  every minor with 8 majors spread across the list (basic, 2026)
  C  the certificate with every major and version (basic, 2026)
  D  150 random mixes: two minors, sometimes the certificate, random math, entry year 2026-2030, overlap, language
  E  every major and version, as a student who followed the planner's own plan: plan it, take the courses the plan puts
     in Year 1 (and, a second time, Years 1-2) as completed, and plan again from Year 2 Fall (Year 3 Fall). The second
     plan must exist and pass the checker; a student who did what the planner said must never be told it cannot work.
     The free units the first plan leaves in those years count as other credit (the student took courses of their own).
     Only majors whose first plan has a term plan are used (others have no Year 1 to follow).
Usage: python3 tests/sweep.py [--quick]        writes results/sweep.jsonl and prints a summary; exit 1 on any FAIL
"""
import glob, json, os, random, sys
from multiprocessing import Pool
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT); sys.path.insert(0, ROOT)
from api._common import run_plan, AUTO, MINORS, CERTS, spec_path

def versions(mid):
    return list((json.load(open(spec_path(mid))).get("tracks") or {}).keys()) or [None]

def cases():
    out = []
    majors = sorted(AUTO)
    mv = [(m, t) for m in majors for t in versions(m)]
    for m, t in mv:
        for math in ("basic", "precalc", "calc"):
            for ov in (False, True):
                for yr in (2026, 2027):
                    out.append(dict(major=m, track=t, math=math, major_knowledge_overlap=ov, entry_year=yr))
    for i, mn in enumerate(sorted(MINORS)):
        for k in range(8):
            m, t = mv[(i * 7 + k * len(mv) // 8) % len(mv)]
            out.append(dict(major=m, track=t, minors=[mn]))
    for c in sorted(CERTS):
        for m, t in mv: out.append(dict(major=m, track=t, certificate=c))
    rnd = random.Random(20261201)
    mins = sorted(MINORS)
    for _ in range(150):
        m, t = rnd.choice(mv)
        out.append(dict(major=m, track=t, minors=rnd.sample(mins, 2), certificate=rnd.choice([None, None, None] + sorted(CERTS)),
                        math=rnd.choice(["basic", "precalc", "calc"]), entry_year=rnd.randint(2026, 2030),
                        major_knowledge_overlap=rnd.random() < 0.3, hs_language=rnd.choice([None, "none", "some", "three_plus"])))
    for m, t in mv:
        for upto in (1, 2): out.append(dict(major=m, track=t, _follow=upto))
    # E  two majors (Dec 3 2026): every Secondary Education version with every other BA major, and 120 random BA pairs
    ba = [(m, t) for m, t in mv if m.endswith("-ba")]
    first = {}
    for m, t in ba: first.setdefault(m, t)
    for m, t in ba:
        if m != "education-secondary-ba": continue
        for m2, t2 in first.items():
            if m2 != m: out.append(dict(major=m, track=t, major2=m2, track2=t2))
    for _ in range(120):
        (m, t), (m2, t2) = rnd.sample(ba, 2)
        if m == m2: continue
        out.append(dict(major=m, track=t, major2=m2, track2=t2, math=rnd.choice(["basic", "precalc", "calc"]),
                        minors=[rnd.choice(mins)] if rnd.random() < 0.25 else None, major_knowledge_overlap=rnd.random() < 0.3))
    if "--only-double" in sys.argv: out = [c_ for c_ in out if c_.get("major2")]
    return out

import re
ROW = re.compile(r"^\s*Year (\d) (Fall|Winter|Spring/May)\s+\d{4}: (.*?)(?:\s{2,}|$)", re.M)
FREE = re.compile(r"^\s*Year (\d) (?:Fall|Winter|Spring/May)\s+\d{4}: .*?\+ ([\d.]+) free", re.M)
def followed(body, upto):
    """Courses the plan puts in Years 1..upto, one entry per time for a repeated course or lesson/ensemble term (MUS 901),
    and the free units it leaves in those years (the student fills them with courses of their own: other credit)."""
    got = []
    for y, _, cs in ROW.findall(body.get("plan_text", "")):
        if int(y) > upto: continue
        for c in cs.split(","):
            c = c.strip(); rep = bool(re.search(r"\(\d+/\d+\)$", c)); c = re.sub(r"\s*\(\d+/\d+\)$", "", c)
            if re.fullmatch(r"[A-Z]{2,5} \d{3}", c) and (rep or c not in got): got.append(c)
    free = sum(float(f) for y, f in FREE.findall(body.get("plan_text", "")) if int(y) <= upto)
    return got, free

def run(c):
    if "_follow" in c:
        upto = c["_follow"]; base = {k: v for k, v in c.items() if k != "_follow"}
        st0, b0 = run_plan(**base)
        done, free = followed(b0, upto) if st0 == 200 else ([], 0)
        if st0 != 200 or not done:
            return {"case": c, "status": st0, "verdict": "SKIPPED", "error": "first plan has no term plan to follow"}
        c = dict(base, completed=", ".join(done), transfer_units=free, next_year=upto + 1, next_term="Fall")
    status, body = run_plan(**c)
    r = {"case": c, "status": status}
    if status == 200:
        r["verdict"] = "PASS"; r["free"] = body.get("free_courses"); r["upper"] = body.get("free_courses_is_overestimate")
        r["over_four_years"] = body.get("over_four_years"); r["approval_terms"] = body.get("approval_terms"); r["tuition_terms"] = body.get("tuition_terms")
        if any(len(t["courses"]) >= 3 for t in body.get("two_theses", [])): r["three_theses"] = True
        if c.get("completed") and body.get("no_schedule_fit"):  # the first plan had a schedule and the student followed it
            r["verdict"] = "FAIL"; r["error"] = "student followed the planner's own plan, and the rest no longer fits a schedule"
        if c.get("completed") and "FEW COURSES ENTERED" in body.get("plan_text", ""):  # false alarm: the student entered everything the plan had
            r["verdict"] = "FAIL"; r["error"] = "student followed the planner's own plan, but is told too few courses were entered"
    elif status == 400:
        e = body.get("error", "")
        r["verdict"] = "REJECTED" if ("same discipline" in e or "chosen twice" in e or "does not allow this pair" in e) else "FAIL"; r["error"] = e
    elif status == 422 and c.get("major2") and "no way to complete both" in body.get("error", ""):
        r["verdict"] = "REJECTED"; r["error"] = body["error"]  # the two majors cannot both be met (said plainly)
    else:
        r["verdict"] = "FAIL"; r["error"] = body.get("error"); r["problems"] = body.get("checker_problems"); r["detail"] = body.get("detail")
    return r

if __name__ == "__main__":
    cs = cases()
    if "--quick" in sys.argv: cs = cs[::25]
    os.makedirs("results", exist_ok=True)
    from collections import Counter
    n = Counter()
    three = 0
    with open("results/sweep-double.jsonl" if "--only-double" in sys.argv else "results/sweep.jsonl", "w") as fh, Pool(2) as pool:
        for i, r in enumerate(pool.imap_unordered(run, cs, chunksize=4), 1):
            fh.write(json.dumps(r) + "\n"); fh.flush(); n[r["verdict"]] += 1
            three += bool(r.get("three_theses"))
            if i % 100 == 0: print(f"{i}/{len(cs)} {dict(n)}", flush=True)
    print(f"{len(cs)} combinations: {dict(n)}")
    print(f"Plans with three or more theses in one term: {three}")
    sys.exit(1 if n["FAIL"] else 0)
