"""Courses that cannot both count, courses that must come in a set order, and courses only first-year students may take,
read from the catalogue's own course entries.

  pairs       "Not open to students with prior credit in BIO 161" / "Students cannot receive credit for both 222 and 312":
              a plan holds at most one course of each pair (prior credit in one closes the other)
  before      "May precede Fre 227, but may not be taken after Fre 227": if both are planned, the first comes earlier
  first_year  "This class is open only to first-year students": planned in Year 1
Each entry keeps the catalogue words. Usage: python3 scripts/build-exclusions.py
"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "data", "2026-27")
text = open(os.path.join(D, "catalogue-2026-27.txt")).read()
CAT = json.load(open(os.path.join(D, "catalogue-courses.json")))
ms = list(re.finditer(r"^\s*([A-Z]{2,4}) (\d{3}[A-Z]?) ([^\n]*?) - ", text, re.M))
alt = list(re.finditer(r"^([A-Z]{2,4}) (\d{3}[A-Z]?)\. ([^.\n]+)\.", text, re.M))

def entries():
    for lst in (ms, alt):
        for i, m in enumerate(lst):
            stop = lst[i + 1].start() if i + 1 < len(lst) else len(text)
            para = text.find("\n\n", m.start())
            if 0 <= para < stop: stop = para
            yield f"{m.group(1)} {m.group(2)}", " ".join(text[m.start():stop].split())

def codes(fragment, home):
    """Course codes in a fragment such as 'Bio 161 or equivalent', '220 or the equivalent', 'KIP 215 or KIP 230', 'a Geo16X course'."""
    out, cur = [], home
    for tok in re.finditer(r"\b([A-Za-z]{2,4})\s?(\d{2}[0-9Xx])\b|\b(\d{3})\b", fragment):
        if tok.group(1):
            cur = tok.group(1).upper().replace("CHEM", "CHE")
            num = tok.group(2).upper()
            if num.endswith("X"): out += [c for c in CAT if c.startswith(f"{cur} {num[:2]}")]
            else: out.append(f"{cur} {num}")
        else:
            out.append(f"{cur} {tok.group(3)}")
    return [c for c in dict.fromkeys(out) if c in CAT]

pairs, before, first_year = [], [], []
for code, body in entries():
    home = code.split()[0]
    for m in re.finditer(r"Not open to students with (?:prior )?credit in ([^.]*)\.", body, re.I):
        for other in codes(m.group(1).split("Does not")[0], home):
            if other != code: pairs.append({"courses": sorted([code, other]), "catalogue": m.group(0), "entry": code})
    for m in re.finditer(r"cannot receive credit for both (\d{3}) and (\d{3})", body, re.I):
        a, b = f"{home} {m.group(1)}", f"{home} {m.group(2)}"
        if a in CAT and b in CAT: pairs.append({"courses": sorted([a, b]), "catalogue": m.group(0), "entry": code})
    for m in re.finditer(r"may not be taken after ([A-Za-z]{2,4}) ?(\d{3})", body, re.I):
        later = f"{m.group(1).upper()} {m.group(2)}"
        if later in CAT: before.append({"first": code, "then": later, "catalogue": m.group(0)})
    if re.search(r"open only to first-year students", body, re.I):
        first_year.append({"course": code, "catalogue": re.search(r"[^.]*open only to first-year students[^.]*\.", body, re.I).group(0).strip()})
# "Not open to students with prior credit in X" closes A only AFTER X. When A leads to X through prerequisites
# (MAT 101 -> MAT 113 -> MAT 121), taking A first is the normal path, so the pair is dropped; otherwise A and X are
# alternatives and a plan holds only one (the cautious reading; taking A first and then X is not planned).
PRE = json.load(open(os.path.join(D, "prerequisites.json")))
def leads_to(a, x, depth=0):
    """True when A is a required step to X: some prerequisite group of X can only be met through A
    (placement options do not count as alternatives, since a student placed lower must take the course)."""
    if depth > 8: return False
    for g in (PRE.get(x) or {}).get("all_of", []):
        real = [o for o in g if not o.startswith("placement:")]
        if real and all(o == a or leads_to(a, o, depth + 1) for o in real): return True
    return False
implied = []
kept = []
for p in pairs:
    a, b = p["courses"]
    if leads_to(a, b) or leads_to(b, a): implied.append(p)
    else: kept.append(p)
pairs = kept
seen, uniq = set(), []
for p in pairs:
    k = tuple(p["courses"])
    if k not in seen: seen.add(k); uniq.append(p)
json.dump({"_note": "Built by scripts/build-exclusions.py from the 2026-27 catalogue. Engine and oracle: at most one course of each pair; 'before' order; 'first_year' courses in Year 1.",
           "pairs": uniq, "before": before, "first_year": first_year,
           "dropped_because_one_leads_to_the_other": implied}, open(os.path.join(D, "exclusions.json"), "w"), indent=1)
print(len(implied), "pairs dropped (one is a prerequisite step to the other);", len(uniq), "pairs;", len(before), "order rules;", len(first_year), "first-year-only courses")
