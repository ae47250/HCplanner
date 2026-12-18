"""Run the fixed search_catalogue benchmark (tests/catalogue_benchmark.json) against api/catalogue.py.
Usage: python3 tests/check_catalogue_search.py   (add -v to see every question's pages)"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "api"))
import catalogue
B = json.load(open(os.path.join(ROOT, "tests/catalogue_benchmark.json")))["questions"]
top = anywhere = 0; misses = []
for x in B:
    r = catalogue.search(x["q"]); got = [p["page"] for p in r.get("passages", [])]
    t, a = bool(got) and got[0] in x["pages"], any(g in x["pages"] for g in got)
    top += t; ok = a or bool(x.get("registrar") and not got)
    anywhere += ok
    if not ok: misses.append(x["q"])
    if "-v" in sys.argv or not ok: print(f"{'top ' if t else 'in  ' if a else 'MISS'} {x['q']} want {x['pages']} got {got or r.get('note')}")
print(f"right page on top: {top} of {len(B)} (bar 25); right page in the reply or an honest 'ask the Registrar': {anywhere} of {len(B)} (bar {len(B)})")
ok = top >= 25 and anywhere == len(B)
print("RESULT:", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
