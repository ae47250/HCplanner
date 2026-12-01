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
    return out

def run(c):
    status, body = run_plan(**c)
    r = {"case": c, "status": status}
    if status == 200:
        r["verdict"] = "PASS"; r["free"] = body.get("free_courses"); r["upper"] = body.get("free_courses_is_overestimate")
        r["over_four_years"] = body.get("over_four_years"); r["needs_overload"] = body.get("needs_overload")
    elif status == 400:
        e = body.get("error", "")
        r["verdict"] = "REJECTED" if ("same discipline" in e or "chosen twice" in e) else "FAIL"; r["error"] = e
    else:
        r["verdict"] = "FAIL"; r["error"] = body.get("error"); r["problems"] = body.get("checker_problems"); r["detail"] = body.get("detail")
    return r

if __name__ == "__main__":
    cs = cases()
    if "--quick" in sys.argv: cs = cs[::25]
    os.makedirs("results", exist_ok=True)
    from collections import Counter
    n = Counter()
    with open("results/sweep.jsonl", "w") as fh, Pool(2) as pool:
        for i, r in enumerate(pool.imap_unordered(run, cs, chunksize=4), 1):
            fh.write(json.dumps(r) + "\n"); fh.flush(); n[r["verdict"]] += 1
            if i % 100 == 0: print(f"{i}/{len(cs)} {dict(n)}", flush=True)
    print(f"{len(cs)} combinations: {dict(n)}")
    sys.exit(1 if n["FAIL"] else 0)
