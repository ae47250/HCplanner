"""Build data/2026-27/course-descriptions.json from data/2026-27/catalogue-2026-27.md: each course's description and PDF page.

Usage:  python3 scripts/build-descriptions.py
Rules as in scripts/build-core-map.py: "CODE Title - description" up to the end of its paragraph, or the short form
"CODE. Title. .25 unit. ..."; the page is the "## PDF page N" heading above the entry. The first entry for a code wins.
An entry that is the last paragraph of its page continues with the next page's first paragraph unless that paragraph is a heading,
a new course entry or a short line (a department name). A short part after the title's dash that is followed by another dash
("Senior Seminar - Econometrics - Application ...") belongs to the title, not the description.
"""
import json, re

ENTRY = re.compile(r"^[A-Z]{2,4} \d{3}[A-Z]?[ .]")
out, page, last, ended = {}, None, None, False  # last: the code whose entry was the paragraph just read; ended: a page heading came after it
for l in open("data/2026-27/catalogue-2026-27.md").read().split("\n"):
    m = re.match(r"^## PDF page (\d+)", l)
    if m: page, ended = int(m[1]), last is not None; continue
    if not l.strip() or l.startswith("[Open original PDF page"): continue
    if ended and not l.startswith("#") and not ENTRY.match(l) and len(l.split()) > 4:
        out[last]["description"] += " " + " ".join(l.split()); ended = False; continue
    last, ended = None, False
    m = re.match(r"^([A-Z]{2,4} \d{3}[A-Z]?) [^\n]*? - (.+)$", l) or re.match(r"^([A-Z]{2,4} \d{3}[A-Z]?)\. [^.]+\. ((?:0?\.\d+|\d) units?\..*)$", l)
    if m and m[1] not in out:
        text = re.sub(r"^(?:[A-Z][^.\-]*?\s){0,3}[A-Z][^.\-\s]*? - (?=[A-Z])", "", m[2]) if re.match(r"^(?:\S+ ){0,3}\S+ - [A-Z]", m[2]) else m[2]
        out[m[1]] = {"description": " ".join(text.split()), "page": page}; last = m[1]
json.dump(out, open("data/2026-27/course-descriptions.json", "w"), indent=0, sort_keys=True)
print(len(out), "courses")
