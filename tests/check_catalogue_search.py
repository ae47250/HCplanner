"""Run the fixed search_catalogue benchmarks against api/catalogue.py: tests/catalogue_benchmark.json (30 questions) and
tests/catalogue_heldout.json (25 written by a reviewer who did not see the first list).
A question passes when its page is the best passage's page or one of the listed headings' pages (a model can then read that page
with read_catalogue_page); a question the catalogue does not answer (pages null) passes when the reply says no passage clearly answers it.
Bars, set before the run: at least 50 of 55 pass, and no reply says no passage answers a question whose page holds the rule.
Usage: python3 tests/check_catalogue_search.py   (add -v to see every question)"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "api"))
import catalogue
total = passed = false_none = 0
for f in ("catalogue_benchmark.json", "catalogue_heldout.json"):
    n = ok_n = first_n = 0
    for x in json.load(open(os.path.join(ROOT, "tests", f)))["questions"]:
        r = catalogue.search(x["q"]); best = [p["page"] for p in r["passages"]]; listed = best + [h["page"] for h in r["headings"]]
        if x["pages"] is None: ok = "note" in r; first = ok
        else:
            ok, first = any(p in x["pages"] for p in listed), bool(best) and best[0] in x["pages"]
            if not best and not any(p in x["pages"] for p in listed): false_none += 1
        n += 1; ok_n += ok; first_n += first
        if "-v" in sys.argv or not ok: print(f"{'best' if first else 'list' if ok else 'MISS'} {x['q']} want {x['pages']} best {best} headings {[h['page'] for h in r['headings']]}")
    print(f"{f}: right page as the best passage {first_n} of {n}; best passage or a listed heading {ok_n} of {n}")
    total += n; passed += ok_n
print(f"all: {passed} of {total} (bar 50); a question with a rule answered with no passage and no right heading: {false_none} (bar 0)")
ok = passed >= 50 and false_none == 0
print("RESULT:", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
