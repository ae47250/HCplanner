"""Build data/2026-27/schedule.json from the Registrar's course schedules (CSV, one row per section meeting).

Usage:  python3 scripts/build-schedule.py <2025-26 csv> <2026-27 csv>
Source: "All_depts_2025-2026_registrar.csv" and "All_depts_2026-2027_registrar.csv" from the Hanover Registrar, supplied by the
faculty advisor on Dec 1, 2026, who confirmed the 2026-27 schedule is final. The CSVs are not kept in the repository (they name
instructors); only what the planner needs is written: terms, sections, meeting days and times, and lab sections.
Instructors go to data/2026-27/instructors.json (scripts/build-instructors.py, owner decision Dec 16, 2026).

What the file says and how the planner uses it:
  terms      the terms each course runs in each year (lab sections fold into their course: "BIO 161L" -> "BIO 161").
  sections   2026-27 only: each lecture section and its meetings (a section can meet more than once, one CSV row per meeting).
             A section with no days or times (internships, theses, varsity sports, some others) has no meetings: "time not listed".
  labs       2026-27 only: lab sections ("BIO 161L A1") with the lecture section they go with. The lab's letter names its lecture
             section (A1 -> A; D1 and D2 -> D). Planner rule (advisor agreed, Dec 1 2026): a student takes one lab section that goes
             with the lecture section. A lab whose letter matches no lecture section (CHE 161L E1) has parent null.
  has_lab    courses with a lab section in either year. The catalogue says such courses include "integrated laboratory
             experience" and lists no separate lab course, so the lab adds no unit.
Term letters: F = Fall, W = Winter, S = Spring (May) term (checked: every course the catalogue limits to Spring Term is S).
"""
import csv, json, re, sys
from collections import defaultdict

TERM = {"F": "FALL", "W": "WINTER", "S": "MAY"}

def mins(hm):
    h, m = hm.split(":")
    return int(h) * 60 + int(m)

def read(path):
    rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
    terms, secs, labs, has_lab = defaultdict(set), defaultdict(dict), defaultdict(dict), set()
    for r in rows:
        num, sec, t = r["course_number"].strip(), r["course_section"].strip(), TERM[r["term"].strip()]
        dept = r["dept_prefix"].strip()
        lab = num.endswith("L") and num[:-1].isdigit()
        base = f"{dept} {num[:-1] if lab else num}"
        if not lab and not num.isdigit(): continue  # study-abroad and program codes (ID BEL, ID NURS): not catalogue courses
        terms[base].add(t)
        meet = None
        if r["days"].strip() and r["times"].strip():
            a, b = r["times"].strip().split("-")
            meet = [r["days"].strip(), mins(a), mins(b)]
        target = labs if lab else secs
        if lab: has_lab.add(base)
        key = (t, sec)
        e = target[base].setdefault(key, {"term": t, "sec": sec, "meet": []})
        if meet and meet not in e["meet"]: e["meet"].append(meet)
    return terms, secs, labs, has_lab

def main(p25, p26):
    t25, _, _, l25 = read(p25)
    t26, s26, b26, l26 = read(p26)
    labs = {}
    for base, d in b26.items():
        out = []
        for (t, sec), e in sorted(d.items()):
            parent = re.sub(r"\d+$", "", sec)
            e["parent"] = parent if (t, parent) in s26.get(base, {}) else None
            out.append(e)
        labs[base] = out
    data = {
        "_note": __doc__.strip().split("\n\n")[0] + " See scripts/build-schedule.py for the rules.",
        "_final": "2026-27 schedule confirmed final by the faculty advisor (Dec 1, 2026).",
        "terms": {"2025-26": {c: sorted(v) for c, v in sorted(t25.items())},
                  "2026-27": {c: sorted(v) for c, v in sorted(t26.items())}},
        "sections": {c: [e for _, e in sorted(d.items())] for c, d in sorted(s26.items())},
        "labs": dict(sorted(labs.items())),
        "has_lab": sorted(l25 | l26),
    }
    json.dump(data, open("data/2026-27/schedule.json", "w"), indent=1)
    print(f"schedule.json: {len(t26)} courses in 2026-27, {len(t25)} in 2025-26, {sum(len(v) for v in s26.values())} lecture sections, "
          f"{sum(len(v) for v in labs.values())} lab sections, {len(data['has_lab'])} courses with a lab")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
