"""Insider wording must not reach students.

Runs a plan for every major (plus a few started and minor students) and scans the advisor notes, the
form's warning lines and the plan header for words a student cannot be expected to know.

Judging rule (fixed before running): FAIL if any note or header contains
  - a file name or path (".json", ".py", "econplanner/", "policy/", "data/2026"),
  - an internal id ("groupId", a major id such as "economics-ba:12"),
  - an engine flag ("--", "major_knowledge_overlap", "A1 ", "A2 ", "major-slot", "SMSL", "oracle", "solver"),
  - a bare Core area code (LA, HS, PP, RP, SM, SL, WL, W1, W2, CP, QL, HW) not inside brackets after its name.
Course codes (ECO 113) are allowed: students see them in the catalogue. Area codes are also allowed in the course
table, whose legend points to the catalogue's list; the bare-code rule applies to notes and header lines.
"""
import glob, os, re, sys
from multiprocessing import Pool
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from api._common import run_plan

BAD = [r"\.json", r"\.py\b", r"econplanner/", r"policy/", r"data/2026", r"groupId", r"\b[a-z]+-[a-z]+(?:-[a-z]+)*:\d+",
       r"--[a-z]", r"major_knowledge_overlap", r"\bA1\b", r"\bA2\b", r"major-slot", r"SMSL", r"oracle", r"solver"]
CODES = r"\b(LA|HS|PP|RP|SM|SL|WL|W1|W2|CP|QL|HW)\b"

def clean(line):  # a lab section code ("lab A1") is the Registrar's section name, not the internal ruling code A1
    return re.sub(r"\blab [A-Z]\d+\b", "lab", line)

def bare_code(line):
    """An area code is fine only as '(XX)' right after its name, or as a course code part like 'HS 101' (none exist)."""
    for m in re.finditer(CODES, line):
        if line[max(0, m.start() - 1):m.start()] == "(" and line[m.end():m.end() + 1] == ")": continue
        return m.group(0)
    return None

def cases():
    out = [dict(major=os.path.basename(p)[:-5]) for p in sorted(glob.glob("data/2026-27/majors-auto/*.json"))]
    out += [dict(major="economics-ba", completed="ECO 113, MAT 101, ECO 215", entry_year=2025, next_year=2, next_term="Winter"),
            dict(major="history-ba", minors=["economics-minor"]), dict(major="music-ba", completed="MUS 901, MUS 901", next_year=2, next_term="Fall")]
    return out

def lines(c):
    st, b = run_plan(**c)
    t = b.get("plan_text", "") if st == 200 else ""
    i = t.find("ADVISOR NOTES")
    ns = re.findall(r"^\s*\d+\. (.*)$", t[i:], re.M) if i >= 0 else []
    head = [l for l in t.split("\n") if l.startswith(("MAJOR:", "MINOR:", "CERTIFICATE:", "WARNING:"))]
    whole = [l for l in t.split("\n") if any(re.search(b_, clean(l)) for b_ in BAD)]  # flags, paths and ids are banned anywhere in the text
    return c, st, ns + head + whole

def label_lookups():
    """The form and the ChatGPT reply look for some notes by label (banners such as 'Planned late'). Every label they look for
    must be one the planner prints (Dec 4 2026: renaming the labels silently removed four banners)."""
    eng = open("engine/optimize.py").read()
    printed = set(re.findall(r'": \(\d, "([^"]+)"\)', eng))
    out = []
    for f in ("web/planner-widget.js", "app/api/mcp/route.js"):
        for lab in re.findall(r"/\^(?:\\s\*\\d\+\\\. )?([A-Z][A-Za-z][^:/]*): ", open(f).read()) + re.findall(r"/([A-Z][A-Za-z][^:/]*): \[A-Z\]", open(f).read()):
            if lab not in printed and lab != "STATUS": out.append(f"{f} looks for notes labelled '{lab}', but the planner prints no such label")
    return out

def main():
    probs = label_lookups()
    print("label lookups checked:", "problems" if probs else "all found")
    with Pool(2) as p:
        for c, st, ls in p.imap_unordered(lines, cases()):
            for l in map(clean, ls):
                hit = next((b for b in BAD if re.search(b, l)), None) or bare_code(l)
                if hit: probs.append(f"{c.get('major')}: '{hit}' in: {l[:160]}")
    for x in sorted(set(probs)): print("FAIL", x)
    print("RESULT:", "PASS" if not probs else f"FAIL ({len(set(probs))})")
    sys.exit(1 if probs else 0)

if __name__ == "__main__":
    main()
