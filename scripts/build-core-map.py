"""Build the course-to-Hanover-Core table from the 2026-27 catalogue.

Two sources inside the catalogue are read and compared:
  A. the Core section's per-area course lists
  B. each course description's "Satisfies / Partially satisfies X in the Hanover Core"
A course counts for an area if EITHER source says so. Disagreements are marked
"catalogue_conflict" so plans can say "confirm with Registrar".
Usage: python3 build-core-map.py catalog.txt out.json  (catalog.txt = pdftotext -layout)
"""
import re, sys, json, hashlib

raw = open(sys.argv[1]).read()
text = raw.replace("\f", "")  # drop page breaks (form feeds): the first entry on a page starts with one, and "^" patterns missed it (FY 101, HFA 045, ID 370)
lines = text.split("\n")
AREAS = ["LA", "HS", "PP", "RP", "SM", "SL", "WL", "W1", "W2", "S", "CP", "QL", "HW"]
code_re = re.compile(r"^\s*([A-Z]{2,4}) (\d{3}[A-Z]?)\b")

# --- A: Core section lists ---------------------------------------------------
start = next(i for i, l in enumerate(lines) if l.strip() == "THE HANOVER CORE CURRICULUM" and "Starting in the Fall Term of 2026" in lines[i + 1])
end = next(i for i in range(start, len(lines)) if lines[i].startswith("GENERAL EDUCATION REQUIREMENTS: CORE CURRICULUM"))
headers = [
    (re.compile(r"^\d\.\s+Literary and Artistic Perspectives \(LA\)"), "LA"),
    (re.compile(r"^\d\.\s+Historical and Social Perspectives \(HS\)"), "HS"),
    (re.compile(r"^\d\.\s+Philosophical Perspectives \(PP\)"), "PP"),
    (re.compile(r"^\d\.\s+Religious Perspectives \(RP\)"), "RP"),
    (re.compile(r"^\d\.\s+Scientific, Mathematical and Algorithmic Methods"), "SM/SL"),
    (re.compile(r"^\d\.\s+World Languages and Cultures \(WL\)"), "WL"),
    (re.compile(r"^Writing 1 \(W1\)\s*$"), "W1"),
    (re.compile(r"^Speaking \(S\)\s*$"), "S"),
    (re.compile(r"^Writing 2 \(W2\)\s*$"), "W2"),
    (re.compile(r"^\d\.\s+Cultural Perspectives \(CP\)"), "CP"),
    (re.compile(r"^\d\.\s+Quantitative Literacy \(QL\)"), "QL"),
    (re.compile(r"^\d\.\s+Health and Wellness \(HW\)"), "HW"),
]
listed = {}
area = None
for l in lines[start:end]:
    s = l.strip()
    if area in ("SM/SL", "SM", "SL") and re.match(r"^(SM|SL) courses\b", s):
        area = s[:2]
    for rx, a in headers:
        if rx.match(s):
            area = a
            break
    m = code_re.match(l)
    if m and area:
        listed.setdefault(f"{m.group(1)} {m.group(2)}", set()).add(area)

# --- B: course descriptions --------------------------------------------------
entry_re = re.compile(r"^\s*([A-Z]{2,4}) (\d{3}[A-Z]?) ([^\n]*?) - ", re.M)
ms = list(entry_re.finditer(text))
courses = {}
for i, m in enumerate(ms):
    stop = ms[i + 1].start() if i + 1 < len(ms) else len(text)
    para = text.find("\n\n", m.start())  # an entry is one paragraph; stop before the next section
    if 0 <= para < stop:
        stop = para
    body = " ".join(text[m.start(): stop].split())
    code = f"{m.group(1)} {m.group(2)}"
    tags = {}
    for kind, a in re.findall(r"(Partially satisfies|Satisfies) (?:the )?([A-Z][A-Z0-9]?) (?:Knowledge|Skills) in the Hanover Core", body):
        if a in AREAS:
            tags[a] = "partial" if kind.startswith("Partially") else "full"
    units = (list(re.finditer(r"(?:^|[.] )(0?\.\d+|\d) units?\.", body)) or [None])[-1] or re.search(r"(?<![\d.])(0?\.\d+|\d) units?\b", body)  # standalone "0.25 unit." wins
    courses[code] = {"title": m.group(3).strip(), "dept": m.group(1), "description_tags": tags,
                     "units": float(units.group(1)) if units else 1.0}
# Short-form entries, e.g. "HFA 074. Weight Conditioning. .25 unit."
for m in re.finditer(r"^([A-Z]{2,4}) (\d{3}[A-Z]?)\. ([^.\n]+)\. (0?\.\d+|\d) units?\.", text, re.M):
    code = f"{m.group(1)} {m.group(2)}"
    courses.setdefault(code, {"title": m.group(3).strip(), "dept": m.group(1), "description_tags": {},
                              "units": float(m.group(4)), "short_entry": True})

# --- merge ---------------------------------------------------------------------
out = {}
for code in sorted(set(courses) | set(listed)):
    desc = set(courses.get(code, {}).get("description_tags", {}))
    lst = set()
    for a in listed.get(code, set()):
        lst |= (({"SM", "SL"} & desc) or {"SM"}) if a == "SM/SL" else (({"SM", "SL"} & desc) if "SL" in desc else {"SL"}) if a == "SL" else {a}
    areas = sorted(desc | lst)
    if not areas:
        continue
    conflicts = sorted(a for a in areas if (a in desc) != (a in lst)) if code in courses and not courses[code].get("short_entry") else []
    out[code] = {
        "title": courses.get(code, {}).get("title"),
        "department": code.split()[0],
        "areas": areas,
        "in_core_list": sorted(lst),
        "in_description": sorted(desc),
        "catalogue_conflict": conflicts,
        "has_2026_27_description": code in courses,
        "units": courses.get(code, {}).get("units"),
    }

meta = {"catalogue": "Hanover College 2026-27 catalogue",
        "catalogue_text_sha256": hashlib.sha256(raw.encode()).hexdigest(),
        "rule": "course counts for an area if the Core list OR its description says so; disagreements listed in catalogue_conflict; courses with no 2026-27 description rely on the Core list alone (has_2026_27_description false)",
        "applies_to": "students entering Fall 2026 or later"}
json.dump({"meta": meta, "courses": out}, open(sys.argv[2], "w"), indent=2)
from collections import Counter
print(len(out), "courses with a Core area")
print("per area:", dict(sorted(Counter(a for v in out.values() for a in v["areas"]).items())))
print("courses with a conflict:", sum(1 for v in out.values() if v["catalogue_conflict"]))
