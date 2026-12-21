"""List every course in the 2026-27 catalogue with its units (1 unless the entry says otherwise).
Usage: python3 build-catalogue-courses.py catalog.txt out.json"""
import re, sys, json
text = open(sys.argv[1]).read().replace("\f", "")  # a page break before an entry hid FY 101, HFA 045 and ID 370 (PC1 A2)
entry = re.compile(r"^\s*([A-Z]{2,4}) (\d{3}[A-Z]?) ([^\n]*?) - ", re.M)
ms = list(entry.finditer(text)); out = {}
for i, m in enumerate(ms):
    stop = ms[i + 1].start() if i + 1 < len(ms) else len(text)
    para = text.find("\n\n", m.start())
    if 0 <= para < stop: stop = para
    body = " ".join(text[m.start():stop].split())
    # a standalone sentence "0.25 unit." (or "0.25 credit.", GER 201) states the course's own units; prefer it over
    # "May be repeated for up to 1 unit"
    u = (list(re.finditer(r"(?:^|[.] )(0?\.\d+|\d) (?:units?|credits?)\.", body)) or [None])[-1] or re.search(r"(?<![\d.])(0?\.\d+|\d) units?\b", body)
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
# Third style: a title-only entry in a department's course section ("GEO 471 Senior Thesis", "ECO 260 Special Topics"),
# printed with no description. Kept so a program that names one is not told the course is missing. Only lines within 12
# lines of a described course of the same department count, so course names in lists elsewhere are not picked up.
# Units: p.54 "Unless otherwise stated, courses listed carry one unit"; "Directed Study courses (307, 1/2 unit; 370, one unit)".
_lines = text.split("\n")
_desc = {}
for _i, _l in enumerate(_lines):
    _m = entry.match(_l.replace("\f", ""))
    if _m: _desc.setdefault(_m.group(1), []).append(_i)
for _i, _l in enumerate(_lines):
    _l2 = _l.replace("\f", "")
    _m = re.match(r"^([A-Z]{2,4}) (\d{3}[A-Z]?) ([A-Z][^\n]{2,60})$", _l2)
    if not _m or " - " in _l2: continue
    _code = f"{_m.group(1)} {_m.group(2)}"
    if _code in out or not any(abs(_j - _i) <= 12 for _j in _desc.get(_m.group(1), [])): continue
    out[_code] = {"title": _m.group(3).strip().rstrip(":"), "units": 0.5 if _m.group(2) == "307" else 1.0, "title_only": True}
# FY 101 is planned by its own rule (engine/optimize.py, FY_U: 0.5 unit in Year 1 Fall, waived or assumed done for a
# started student), not as an ordinary catalogue course; listing it changes plans, so it stays out until PC1 A1/A2.
# HFA 045 (0.25 unit) also stays out for now: adding it as a choosable course changes which equally good plan the
# solver picks (Sociology's second full May), so it goes into PC1 A2 with the tests that depend on that plan.
for _c in ("FY 101", "HFA 045"): out.pop(_c, None)
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(len(out), "courses;", sum(v["units"] != 1 for v in out.values()), "with units other than 1")
