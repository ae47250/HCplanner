"""List courses whose catalogue description says they do not count toward a major (e.g. "Does not count toward the major or minor").
The optimizer never fills an open "N courses from department X" slot with these. Usage: python3 build-not-for-major.py catalog.txt out.json"""
import re, sys, json
text = open(sys.argv[1]).read().replace("\f", "")  # drop page breaks (form feeds): the first entry on a page starts with one, and "^" patterns missed it (FY 101, HFA 045, ID 370)
ms = list(re.finditer(r"^\s*([A-Z]{2,4}) (\d{3}[A-Z]?) ([^\n]*?) - ", text, re.M))
out = {}
for i, m in enumerate(ms):
    stop = ms[i + 1].start() if i + 1 < len(ms) else len(text)
    para = text.find("\n\n", m.start())
    if 0 <= para < stop: stop = para
    body = " ".join(text[m.start():stop].split())
    r = re.search(r"[Dd]oes not count (?:towards?|for|in) ([^.]*)\.", body)
    if r: out[f"{m.group(1)} {m.group(2)}"] = r.group(1)
json.dump(out, open(sys.argv[2], "w"), indent=1, sort_keys=True)
print(len(out), "courses that do not count toward a major")
