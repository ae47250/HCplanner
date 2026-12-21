"""Unit check: every course's unit value as the catalogue states it, against the value the engine uses.

Pass rule (written before the first run, Dec 21, 2026):
  Catalogue value of a course =
    1. the unit value its own entry states ("0.50 unit", ".50 unit", "0.25 unit", "One unit", "1/2 unit", ...); else
    2. 0.5 for a 307 Directed Study and 1 for a 370 Directed Study (catalogue line 2597); else
    3. 1 unit ("Unless otherwise stated, courses listed carry one unit of credit", line 2591).
  Engine value = data/2026-27/unit-overrides.json if it names the course, else data/2026-27/catalogue-courses.json.
  A course PASSES when the two are equal. Every other course is listed as a mismatch, with both values and sources.
  A course in the catalogue text with no engine entry, or an engine course with no catalogue entry, is listed separately.

Run from the repository root: python3 scripts/claude_plan_check/check_units.py [out.md]
"""
import json, re, sys
from fractions import Fraction

CAT = "data/2026-27/catalogue-2026-27.txt"
lines = [l.replace("\f", "") for l in open(CAT, encoding="utf-8").read().split("\n")]
START = 2580  # course descriptions start after the general rules (line 2591)
HEAD = re.compile(r"^([A-Z]{2,5}) ?(\d{3})[A-Z]?(?:[ .]|$)")
UNIT = re.compile(r"(?<![\w.])(\d*\.\d+|\d+/\d+|\d+|one-half|one half|one-quarter|one quarter|one|two|¼|½)\s+(?:full\s+)?(?:course\s+)?units?\b", re.I)
WORD = {"four": 4, "one-half": 0.5, "one half": 0.5, "one-quarter": 0.25, "one quarter": 0.25, "one": 1, "two": 2, "¼": 0.25, "½": 0.5}

def val(s):
    s = s.lower()
    if s in WORD: return float(WORD[s])
    return float(Fraction(s)) if "/" in s else float(s)

entries = {}  # code -> (line, text)
i = START
while i < len(lines):
    m = HEAD.match(lines[i])
    rest = lines[i][m.end():].strip() if m else ""
    if m and (rest[:1].isupper() or rest[:1].isdigit() or rest == "") and not re.match(r"^(or|and|with|is|are)\b", rest):
        code = f"{m.group(1)} {m.group(2)}"
        j, text = i, lines[i]
        while j + 1 < len(lines) and lines[j + 1].strip() and not HEAD.match(lines[j + 1]):
            j += 1; text += " " + lines[j]
        if code not in entries: entries[code] = (i + 1, text)
        i = j + 1
    else:
        i += 1

eng = json.load(open("data/2026-27/catalogue-courses.json"))
ovr = {k: v for k, v in json.load(open("data/2026-27/unit-overrides.json")).items() if not k.startswith("_")}

rows, nocat = [], []
for code, (ln, text) in sorted(entries.items()):
    found = [val(x) for x in UNIT.findall(text.split(" - ", 1)[-1])]
    # "Prerequisite: 2 units of ..." and similar are not the course's own value: keep the last stated value only when
    # the sentence reads as the course's credit ("0.50 unit." at the end of a clause)
    text = re.sub(r"(?i)(?:up to|maximum of|no more than|at most) [\w.]+ (?:full )?units?", "", text)  # a limit on repeats, not the course's own value
    own = [val(x) for x in re.findall(r"(?<![\w.])(\d*\.\d+|\d+/\d+|\d+|one-half|one half|one|two|four|¼|½)\s+(?:full\s+)?(?:units?|credits?)\b(?!\s+(?:of|in|from)\s+[A-Z])(?!\s+toward)", text, re.I)]
    if own: cv, why = own[-1], f"entry, line {ln}"
    elif code.endswith(" 307"): cv, why = 0.5, "307 Directed Study rule, line 2597"
    elif code.endswith(" 370"): cv, why = 1.0, "370 Directed Study rule, line 2597"
    else: cv, why = 1.0, "default one unit, line 2591"
    if code in ovr: ev, src = ovr[code]["units"], "unit-overrides.json"
    elif code in eng: ev, src = eng[code].get("units"), "catalogue-courses.json"
    else:
        nocat.append((code, ln)); continue
    other = sorted(set(found) - {cv}) if found else []
    rows.append((code, cv, why, ev, src, ok := (ev is not None and abs(float(ev) - cv) < 1e-9), other))

bad = [r for r in rows if not r[5]]
extra = sorted(set(eng) - set(entries))
out = [f"# Unit check: catalogue vs engine (Dec 21, 2026)", "", __doc__.split("Run from")[0].strip(), "",
       f"Courses compared: {len(rows)}. Pass: {len(rows) - len(bad)}. Mismatch: {len(bad)}.", "",
       "| Course | Catalogue | Where | Engine | Engine file | Other unit numbers in the entry |", "|---|---|---|---|---|---|"]
out += [f"| {c} | {cv:g} | {w} | {ev} | {s} | {', '.join(f'{x:g}' for x in o)} |" for c, cv, w, ev, s, ok, o in bad]
out += ["", f"Course entries in the catalogue text with no engine record ({len(nocat)}): " + ", ".join(f"{c} (line {l})" for c, l in nocat),
        "", f"Engine courses with no entry found in the catalogue text ({len(extra)}): " + ", ".join(extra)]
open(sys.argv[1] if sys.argv[1:] else "/dev/stdout", "w").write("\n".join(out) + "\n")
print(f"compared {len(rows)}, mismatches {len(bad)}, no engine record {len(nocat)}, engine-only {len(extra)}", file=sys.stderr)
