"""Build data/2026-27/instructors.json: who teaches each lecture section, from the Registrar's course schedules.

Usage:  python3 scripts/build-instructors.py <2025-26 csv> <2026-27 csv>
Source: "All_depts_2025-2026_registrar.csv" and "All_depts_2026-2027_registrar.csv" from the Hanover Registrar, supplied by the
faculty advisor again on Dec 16, 2026. Owner decision that day: HCplanner may keep course, term, section and instructor
(nothing else), as EconPlanner does. The CSVs themselves stay out of the repository.
Lab sections ("BIO 161L") and study-abroad or program codes are left out, as in scripts/build-schedule.py.
"""
import csv, json, sys

TERM = {"F": "Fall", "W": "Winter", "S": "Spring (May)"}

def read(path):
    out = {}
    for r in csv.DictReader(open(path, encoding="utf-8-sig")):
        num = r["course_number"].strip()
        if not num.isdigit(): continue
        names = [n.strip() for n in (r["instructor_name"], r["secondary_instr_name"]) if n.strip()]
        row = {"term": TERM[r["term"].strip()], "section": r["course_section"].strip(), "instructors": names}
        rows = out.setdefault(f"{r['dept_prefix'].strip()} {num}", [])
        if row not in rows: rows.append(row)  # a section that meets twice has two CSV rows
    return out

if __name__ == "__main__":
    years = {"2025-26": read(sys.argv[1]), "2026-27": read(sys.argv[2])}
    json.dump({"_note": "Built by scripts/build-instructors.py from the Registrar's schedules; course, term, section and instructor only.",
               **years}, open("data/2026-27/instructors.json", "w"), indent=0, sort_keys=True)
    print({y: len(v) for y, v in years.items()}, "courses")
