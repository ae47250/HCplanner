"""Runs plans with the data files the live site leaves out (vercel.json excludeFiles) hidden, so a planner or checker that reads
one of them fails here instead of on the live site. Found Dec 2 2026: the checker read catalogue-2026-27.md, which the live site
does not ship, and every live plan was rejected."""
import json, os, re, shutil, sys, tempfile
sys.path.insert(0, ".")
ex = json.load(open("vercel.json"))
pat = next(v["excludeFiles"] for v in ex["functions"].values())
files = [f for f in re.findall(r"(data/[^,{}]+)", pat) if os.path.exists(f)]
tmp = tempfile.mkdtemp()
moved = []
try:
    for f in files: shutil.move(f, os.path.join(tmp, os.path.basename(f))); moved.append(f)
    from api._common import run_plan
    bad = []
    for major, math, kw in (("economics-ba", "calc", {}), ("biology-ba", "basic", dict(entry_year=2026, next_year=1, next_term="Winter", completed="ECO 113, ECO 114, MAT 113, FY 101")), ("music-ba", "basic", {})):
        st, b = run_plan(major, None, math, major_knowledge_overlap=False, **kw)
        if st != 200: bad.append(f"{major}: {st} {b.get('error')} {b.get('checker_problems')}")
    print(f"hidden: {moved}"); print("\n".join(bad) or "all plans made without them")
    print("RESULT:", "FAIL" if bad else "PASS"); code = 1 if bad else 0
finally:
    for f in moved: shutil.move(os.path.join(tmp, os.path.basename(f)), f)
sys.exit(code)
