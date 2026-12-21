"""Read how often / in which term each course is offered, from the catalogue's own wording.

Result per course: {"terms": [...] or null, "pattern": "...", "parity": "even"|null, "standing": "senior"|null, "text": original}
  terms   = subset of FALL, WINTER, MAY the catalogue limits the course to; null = catalogue names no term.
  pattern = "every_term" | "alternate_years" | "rare" | "stated_terms" . Courses with no offering sentence are not listed
            (the engine treats them as: offered at least once a year, term not stated, so FALL or WINTER only).
  parity  = "even"/"odd" calendar year of the Spring term, when the catalogue says so (Florence course).
Alternate-year courses: the catalogue never says WHICH years, so the scheduler can only flag them.
Usage: python3 build-offerings.py catalog.txt out.json
"""
import re, sys, json
text = open(sys.argv[1]).read().replace("\f", "")  # drop page breaks (form feeds): the first entry on a page starts with one, and "^" patterns missed it (FY 101, HFA 045, ID 370)
ms = list(re.finditer(r"^\s*([A-Z]{2,4}) (\d{3}[A-Z]?) ([^\n]*?) - ", text, re.M))
result = {}
for i, m in enumerate(ms):
    code = f"{m.group(1)} {m.group(2)}"
    stop = ms[i + 1].start() if i + 1 < len(ms) else len(text)
    para = text.find("\n\n", m.start())
    if 0 <= para < stop: stop = para
    body = " ".join(text[m.start():stop].split())
    sents = [s for s in re.findall(r"(?:Offered|Taught in Florence|offered)[^.]*(?:\.|$)", body) if re.search(r"offered|Taught in Florence", s, re.I)]
    sents = [s for s in sents if not re.search(r"offered (?:throughout|by |at |in partnership|fully online|primarily|with rotating)|offered in Spanish", s, re.I) and not (re.search(r"taught in", s, re.I) and "Florence" not in s)]
    if not sents: continue
    s = " ".join(sents); low = s.lower()
    terms = []
    if re.search(r"\bfall\b", low): terms.append("FALL")
    if re.search(r"\bwinter\b", low): terms.append("WINTER")
    if re.search(r"\bspring\b|\bmay term\b", low): terms.append("MAY")
    pattern = None
    if re.search(r"third year|three years|on demand|trial basis|every second year", low): pattern = "rare" if not re.search(r"second year", low) else "alternate_years"
    elif re.search(r"alternate", low): pattern = "alternate_years"
    elif "every term" in low: pattern = "every_term"; terms = ["FALL", "WINTER", "MAY"]
    elif terms: pattern = "stated_terms"
    if pattern is None: continue
    r = {"terms": terms or None, "pattern": pattern, "text": s}
    if re.search(r"even-numbered years", low): r["parity"] = "even"
    if re.search(r"odd-numbered years", low): r["parity"] = "odd"
    if re.search(r"senior year", low): r["standing"] = "senior"
    result[code] = r
json.dump(result, open(sys.argv[2], "w"), indent=1)
import collections
print(len(result), "courses with an offering note;", dict(collections.Counter(v["pattern"] for v in result.values())))
