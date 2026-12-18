"""Run the fixed search_catalogue benchmarks against api/catalogue.py: tests/catalogue_benchmark.json (30 questions) and
tests/catalogue_heldout.json (25 written by a reviewer who did not see the first list).
A question passes only when the rule sentence that answers it (its "rule" field, catalogue words) is in the best passage, or in
the full text of the best passage's page or of a listed heading's page (a model reads that page with read_catalogue_page); the
right page alone is not enough. A question marked "passage" passes only when the best passage itself holds the rule sentence.
A question the catalogue does not answer (pages null) passes when the reply says no passage clearly answers it.
Bars: at least 50 of the first 55 questions pass (set Dec 18, 2026), every "passage" question passes (added Dec 18, 2026: five
ways to ask whether juniors may take 100-level courses), and no reply says no passage answers a question whose page holds the rule.
Usage: python3 tests/check_catalogue_search.py   (add -v to see every question)"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "api"))
import catalogue
flat = lambda t: re.sub(r"\s+", " ", t)
# a page that ends mid-sentence gives its next page's first block back to it, but never a course entry, a fee row or a staff list
raw = [[b for b in re.split(catalogue.SPLIT, p["raw_text"]) if b.strip()] for p in catalogue.PAGES]
blocks, marked = catalogue.page_blocks()
joined = [catalogue.PAGES[i]["pdf_page"] for i, b in enumerate(blocks[1:]) if len(b) < len(raw[i + 1])]
join_bad = [p for p in (14, 15, 92, 104, 128, 183) if p not in joined] + [p for p in (39, 161, 206, 207, 218, 219, 221, 223, 225) if p in joined]
join_bad += [] if sorted(catalogue.PAGES[i]["pdf_page"] for i in marked) == joined else ["marked joins differ from the joins made"]
print(f"page joins: {len(joined)}; wrong or missing: {join_bad} (bar: none)")
# a passage joined across a page break is cited with both pages (Leuven: the GPA sentence is on p.184, the heading on p.183)
cites = {"What GPA do I need to study at Leuven?": "pp. 183-184", "Which course covers Flannery O'Connor and Zora Neale Hurston?": "pp. 104-105",
         "Tudor and Stuart England course": "pp. 128-129", "What history cognate does the Elementary Education major need?": "pp. 92-93"}
cite_bad = [(q, r["passages"][0]["cite"] if r["passages"] else None) for q, want in cites.items() for r in [catalogue.search(q)] if not r["passages"] or r["passages"][0]["cite"] != want]
# a heading cited "pp. 183-184" is read as both pages: the PECS GPA rule (p.184) reaches the chat for this question (reviewer, final round)
r = catalogue.search("what gpa do i need to study abroad in leuven")
span = next((h["cite"].split()[-1] for h in r["headings"] if h["cite"] == "pp. 183-184"), None)
if not span or "cumulative grade point average of 3.0" not in flat(catalogue.page_text(span)["text"]): cite_bad.append(("Leuven study abroad GPA: pp. 183-184 not listed or not read as both pages", span))
print(f"two-page citations wrong: {cite_bad} (bar: none)")
total = passed = false_none = old_passed = passage_bad = 0
for f in ("catalogue_benchmark.json", "catalogue_heldout.json"):
    n = ok_n = first_n = 0
    for x in json.load(open(os.path.join(ROOT, "tests", f)))["questions"]:
        r = catalogue.search(x["q"]); best = [p["page"] for p in r["passages"]]
        listed = [h["cite"].split()[-1] for h in r["passages"] + r["headings"]]  # what read_catalogue_page gives for each citation: one page, or both pages of a "pp." span
        if x["pages"] is None: ok = "note" in r; first = ok
        else:
            holds = lambda t: any(s in flat(t) for s in x["rule"])
            first = bool(best) and holds(r["passages"][0]["text"])
            ok = first or (not x.get("passage") and any(holds(catalogue.page_text(p)["text"]) for p in listed))
            if not best and not ok: false_none += 1
            if x.get("passage") and not ok: passage_bad += 1
        n += 1; ok_n += ok; first_n += first; old_passed += ok and not x.get("passage")
        if "-v" in sys.argv or not ok: print(f"{'best' if first else 'page' if ok else 'MISS'} {x['q']} want {x['pages']} best {best} headings {[h['page'] for h in r['headings']]}")
    print(f"{f}: rule sentence in the best passage {first_n} of {n}; in the best passage or a page it points to {ok_n} of {n}")
    total += n; passed += ok_n
print(f"all: {passed} of {total}; the first 55: {old_passed} (bar 50); 'passage' questions missed: {passage_bad} (bar 0); a question with a rule answered with no passage and no right page: {false_none} (bar 0)")
ok = old_passed >= 50 and passage_bad == 0 and false_none == 0 and not join_bad and not cite_bad
print("RESULT:", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
