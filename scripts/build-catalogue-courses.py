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
    u = re.search(r"(?<![\d.])(0?\.\d+|\d) units?\b", body)
    out[f"{m.group(1)} {m.group(2)}"] = {"title": m.group(3).strip(), "units": float(u.group(1)) if u else 1.0}
for m in re.finditer(r"^([A-Z]{2,4}) (\d{3}[A-Z]?)\. ([^.\n]+)\. (0?\.\d+|\d) units?\.", text, re.M):
    out.setdefault(f"{m.group(1)} {m.group(2)}", {"title": m.group(3).strip(), "units": float(m.group(4))})
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(len(out), "courses;", sum(v["units"] != 1 for v in out.values()), "with units other than 1")
