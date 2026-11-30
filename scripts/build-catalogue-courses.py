"""List every course in the 2026-27 catalogue with its units (1 unless the entry says otherwise).
Usage: python3 build-catalogue-courses.py catalog.txt out.json"""
import re, sys, json
text = open(sys.argv[1]).read()
entry = re.compile(r"^\s*([A-Z]{2,4}) (\d{3}[A-Z]?) ([^\n]*?) - ", re.M)
ms = list(entry.finditer(text)); out = {}
for i, m in enumerate(ms):
    stop = ms[i + 1].start() if i + 1 < len(ms) else len(text)
    para = text.find("\n\n", m.start())
    if 0 <= para < stop: stop = para
    body = " ".join(text[m.start():stop].split())
    # a standalone sentence "0.25 unit." states the course's own units; prefer it over "May be repeated for up to 1 unit"
    u = (list(re.finditer(r"(?:^|[.] )(0?\.\d+|\d) units?\.", body)) or [None])[-1] or re.search(r"(?<![\d.])(0?\.\d+|\d) units?\b", body)
    out[f"{m.group(1)} {m.group(2)}"] = {"title": m.group(3).strip(), "units": float(u.group(1)) if u else 1.0}
# Second entry style, e.g. "HF 101. Lifetime Health and Fitness. Examines ... .5 credit." (units may come at the end of
# the paragraph and may be written "credit" instead of "unit"). Read the paragraph up to the next entry or blank line.
alt = list(re.finditer(r"^([A-Z]{2,4}) (\d{3}[A-Z]?)\. ([^.\n]+)\.", text, re.M))
for i, m in enumerate(alt):
    stop = alt[i + 1].start() if i + 1 < len(alt) else len(text)
    para = text.find("\n\n", m.start())
    if 0 <= para < stop: stop = para
    body = " ".join(text[m.start():stop].split())
    u = re.search(r"(?<![\d.])(0?\.\d+|\d) (?:units?|credits?)\b", body)
    if re.match(r"(Offered|Prerequisite|Partially|Satisfies)\b", m.group(3).strip()): continue  # a note line ("PLS 160. Offered in alternate years."), not a title
    out.setdefault(f"{m.group(1)} {m.group(2)}", {"title": m.group(3).strip(), "units": float(u.group(1)) if u else 1.0})
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(len(out), "courses;", sum(v["units"] != 1 for v in out.values()), "with units other than 1")
