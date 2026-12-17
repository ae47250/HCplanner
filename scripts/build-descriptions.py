"""Build data/2026-27/course-descriptions.json from data/2026-27/catalogue-2026-27.md: each course's description and PDF page.

Usage:  python3 scripts/build-descriptions.py
Rules as in scripts/build-core-map.py: "CODE Title - description" up to the end of its paragraph, or the short form
"CODE. Title. .25 unit. ..."; the page is the "## PDF page N" heading above the entry. The first entry for a code wins.
"""
import json, re

out, page = {}, None
for l in open("data/2026-27/catalogue-2026-27.md").read().split("\n"):
    m = re.match(r"^## PDF page (\d+)", l)
    if m: page = int(m[1]); continue
    m = re.match(r"^([A-Z]{2,4} \d{3}[A-Z]?) [^\n]*? - (.+)$", l) or re.match(r"^([A-Z]{2,4} \d{3}[A-Z]?)\. [^.]+\. ((?:0?\.\d+|\d) units?\..*)$", l)
    if m and m[1] not in out: out[m[1]] = {"description": " ".join(m[2].split()), "page": page}
json.dump(out, open("data/2026-27/course-descriptions.json", "w"), indent=0, sort_keys=True)
print(len(out), "courses")
