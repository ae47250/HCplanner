"""List courses a student cannot simply sign up for, from the catalogue's own course entries.

A course is listed when its entry says it needs the instructor's permission, is taught off campus or abroad,
involves travel, or is done in a language other than English (for example "Students will write papers in French").
Not listed: permission given only as an alternative to a prerequisite ("ECO 113 or permission of instructor"), and optional or
occasional wording ("may include off-campus travel", "in some years", "may choose to write papers in German").
The engine never picks a listed course to fill a Core slot on its own; a course the major names outright is still used.
Each entry keeps the catalogue words that caused it, so a person can check it.
Usage: python3 scripts/build-restricted.py data/2026-27/catalogue-2026-27.txt data/2026-27/restricted-courses.json
"""
import re, sys, json
text = open(sys.argv[1]).read().replace("\f", "")  # drop page breaks (form feeds): the first entry on a page starts with one, and "^" patterns missed it (FY 101, HFA 045, ID 370)
ms = list(re.finditer(r"^\s*([A-Z]{2,4}) (\d{3}[A-Z]?) ([^\n]*?) - ", text, re.M))
RULES = [
    ("permission", r"[^.]*\bpermission of (?:the )?instructor[^.]*\.?|[^.]*\binstructor(?:'s|’s) permission[^.]*\.?|[^.]*\bpermission is required[^.]*\.?"),
    ("off_campus", r"[^.]*\b(?:off-campus|off campus|abroad|taught in Florence|in Florence, Italy|conducted in a [^.]*country|immersion experience in a)[^.]*\.?"),
    ("travel", r"[^.]*\b(?:travels? to|off-campus travel|include travel|involve travel|week field trip)[^.]*\.?"),
    ("other_language", r"[^.]*\b(?:write papers|written|taught|conducted|discussions?) in (?:French|Spanish|German|Latin|Greek|Italian)\b[^.]*\.?"),
]
out = {"_note": "Built by scripts/build-restricted.py from the 2026-27 catalogue text. The engine does not choose these courses for Core slots unless the major names them. 'why' quotes the catalogue."}
for i, m in enumerate(ms):
    code = f"{m.group(1)} {m.group(2)}"
    stop = ms[i + 1].start() if i + 1 < len(ms) else len(text)
    para = text.find("\n\n", m.start())
    if 0 <= para < stop: stop = para
    body = " ".join(text[m.start():stop].split())
    hits = {}
    for kind, rx in RULES:
        f = re.search(rx, body, re.I)
        if not f: continue
        w = f.group(0).strip()
        if re.search(r"\bmay include|\bin some years|\bmay choose", w, re.I): continue  # optional or occasional: the student can still take it on campus
        if kind == "permission" and re.search(r"\bor (?:the )?permission|\bor (?:the )?instructor|permission of (?:the )?instructor,? or\b", w, re.I): continue  # permission is only an alternative to a prerequisite the engine already checks
        hits[kind] = w
    if hits and code not in out:
        out[code] = {"title": m.group(3).strip(), "why": hits}
# entries whose wording implies study abroad without saying "off-campus" (judgement, recorded as such)
MANUAL = {"BIO 214": "Belizean biodiversity ... immerse students in the cultural aspects of Belizean living (judgement: the course is taught in Belize)"}
for code, why in MANUAL.items():
    out.setdefault(code, {"title": "", "why": {}})["why"]["off_campus"] = why
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(len(out) - 1, "courses listed;", {k: sum(1 for c, v in out.items() if not c.startswith("_") and k in v["why"]) for k, _ in RULES})
