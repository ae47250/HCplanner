"""Find courses that are one course under two department codes.
Two signals: the description says "Identical to X 123", or two departments print the same
number with the same title (e.g. ARTH 225 / CLA 225 "Intro Classical Art & Archaeology").
Usage: python3 build-cross-listed.py catalog.txt out.json"""
import re, sys, json
text = open(sys.argv[1]).read().replace("\f", "")  # drop page breaks (form feeds): the first entry on a page starts with one, and "^" patterns missed it (FY 101, HFA 045, ID 370)
ms = list(re.finditer(r"^\s*([A-Z]{2,4}) (\d{3}[A-Z]?) ([^\n]*?) - ", text, re.M))
pairs, by_num_title = {}, {}
for i, m in enumerate(ms):
    code = f"{m.group(1)} {m.group(2)}"
    stop = ms[i + 1].start() if i + 1 < len(ms) else len(text)
    para = text.find("\n\n", m.start())
    if 0 <= para < stop: stop = para
    body = " ".join(text[m.start():stop].split())
    for d, n in re.findall(r"Identical to ([A-Z]{2,4}) (\d{3})", body):
        pairs[tuple(sorted([code, f"{d} {n}"]))] = "description says Identical to"
    key = (m.group(2), re.sub(r"[^a-z]", "", m.group(3).lower()))
    by_num_title.setdefault(key, set()).add(code)
GENERIC = re.compile(r"directedstudy|internship|specialtopics|seniorthesis|seniorseminar|independent|research|capstone|practicum|studentteaching|honors|tutorial|fieldwork|topics")
for (num, title), codes in by_num_title.items():
    # generic titles (Directed Study, Internship...) repeat across departments but are different courses
    if len(codes) != 2 or GENERIC.search(title):
        continue
    codes = sorted(codes)
    for i in range(len(codes)):
        for j in range(i + 1, len(codes)):
            pairs.setdefault((codes[i], codes[j]), "same number and title")
out = [{"courses": list(k), "evidence": v} for k, v in sorted(pairs.items())]
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(len(out), "pairs;", sum(v == "same number and title" for v in pairs.values()), "found only by same number and title")
