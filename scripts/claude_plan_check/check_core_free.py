"""Second half of the 120-program plan check: Hanover Core slots and free electives (Dec 21, 2026).

Input: results/claude-plan-check/plans.json (run_plans.py). The Core rules are read from the catalogue text itself
(data/2026-27/catalogue-2026-27.txt), not from the planner's own Core data, so the check is independent of it.

Rule, fixed before the run. A program PASSES when:
 Core (catalogue "SUMMARY", lines 1309-1333, and the area lists that follow, lines 1338-2560)
  1. every course the plan uses for a Core area is in that area's printed list, or its own course entry says it
     "satisfies" (or "partially satisfies") that area in the Hanover Core;
  2. LA and HS: at least 2 units each, from at least 2 different disciplines;
  3. PP and RP: at least 1 unit each;
  4. SM and SL together: at least 3 units, each unit from a different discipline (3 disciplines: the cautious
     reading of "3 units in different disciplines"), and at least 1 course from the SL list;
  5. WL: at least 2 courses in the same language;
  6. W1, W2, S, CP, QL, HW: at least 1 course each.
 Free electives
  7. units used + free units = 35;
  8. every planned course has the catalogue's unit value (unit-overrides.json for the 0.25-unit exams), and units used =
     the units of every planned course, each counted once, + 0.5 for FY 101 + the units of a course the program repeats.
A discipline is the course prefix; cross-listed twins (data/2026-27/cross-listed.json) count as the same course.
Output: results/claude-plan-check/core-free.json and core-free.md, one row per program and track.
"""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
D = ROOT/'data/2026-27'
text = (D/'catalogue-2026-27.txt').read_text().split('\n')
CODE = re.compile(r'\b([A-Z]{2,4}) (\d{3})\b')
# printed lists: [start line, end line) of each area, 1-based as in the catalogue file
SPANS = {'LA': (1338, 1530), 'HS': (1530, 1699), 'PP': (1699, 1747), 'RP': (1747, 1787), 'SM': (1787, 1832), 'SL': (1832, 1879),
         'WL': (1879, 1953), 'W1': (1965, 2053), 'S': (2053, 2151), 'W2': (2151, 2311), 'CP': (2311, 2457), 'QL': (2457, 2523), 'HW': (2523, 2560)}
LISTS = {a: {f'{m[0]} {m[1]}' for ln in text[s - 1:e - 1] for m in CODE.findall(ln)} for a, (s, e) in SPANS.items()}
# course entries that say they satisfy an area
entry = re.compile(r'^\s*([A-Z]{2,4}) (\d{3}[A-Z]?) [^\n]*? - ')
body = '\n'.join(text)
SAYS = {}
starts = [(m.start(), f'{m.group(1)} {m.group(2)}') for m in entry.finditer(body.replace('\r', ''))] if False else []
for m in re.finditer(r'(?m)^\s*([A-Z]{2,4}) (\d{3}[A-Z]?) [^\n]*? - ', body):
    starts.append((m.start(), f'{m.group(1)} {m.group(2)}'))
for i, (pos, code) in enumerate(starts):
    end = starts[i + 1][0] if i + 1 < len(starts) else len(body)
    para = ' '.join(body[pos:end].split())
    for a in re.findall(r'[Ss]atisfies (?:the )?(LA|HS|PP|RP|SM|SL|WL|W1|W2|S|CP|QL|HW)(?: and \w+)? (?:Knowledge|Skills)? ?in the Hanover Core', para):
        SAYS.setdefault(code, set()).add(a)
twins = {}
for e in json.loads((D/'cross-listed.json').read_text()):
    for a in e['courses']: twins.setdefault(a, set()).update(set(e['courses']) - {a})
def in_area(c, a):
    names = {c} | twins.get(c, set())
    areas = {a} if a != 'SMSL' else {'SM', 'SL'}
    return any(n in LISTS[x] or x in SAYS.get(n, set()) for n in names for x in areas)
cc = json.loads((D/'catalogue-courses.json').read_text())
fix = {k: v['units'] for k, v in json.loads((D/'unit-overrides.json').read_text()).items() if not k.startswith('_')}
CAT_EXTRA = {}  # FY 101 (0.5, catalogue line 5573) is in catalogue-courses.json since the page-break reader fix
def units(c, plan): return plan.get(c) if c in plan else CAT_EXTRA.get(c, fix.get(c, (cc.get(c) or {}).get('units', 1.0)))
dept = lambda c: c.split()[0]
rows = json.loads((ROOT/'results/claude-plan-check/plans.json').read_text())
out = []
for r in rows:
    why = []; g = r.get('core_groups') or {}; pu = r.get('course_units') or {}
    for a, cs in g.items():
        bad = [c for c in cs if not in_area(c, a)]
        if bad: why.append(f'{a}: not a {a} course in the catalogue: ' + ', '.join(bad))
    u = lambda a: sum(units(c, pu) for c in g.get(a, []))
    for a in ('LA', 'HS'):
        if u(a) < 2 - 1e-6 or len({dept(c) for c in g.get(a, [])}) < 2: why.append(f'{a}: {u(a):g} units from {len({dept(c) for c in g.get(a, [])})} discipline(s), needs 2 units from 2')
    for a in ('PP', 'RP'):
        if u(a) < 1 - 1e-6: why.append(f'{a}: {u(a):g} units, needs 1')
    sm = g.get('SMSL', [])
    if u('SMSL') < 3 - 1e-6: why.append(f'SM/SL: {u("SMSL"):g} units, needs 3')
    if len({dept(c) for c in sm}) < 3: why.append(f'SM/SL: {len({dept(c) for c in sm})} discipline(s) ({", ".join(sm)}), cautious reading needs 3')
    if not any(c in LISTS['SL'] or 'SL' in SAYS.get(c, set()) for c in sm): why.append('SM/SL: no SL (laboratory) course')
    wl = g.get('WL', [])
    if not any(sum(dept(c) == d for c in wl) >= 2 for d in {dept(c) for c in wl}): why.append(f'WL: no 2-course sequence in one language ({", ".join(wl)})')
    for a in ('W1', 'W2', 'S', 'CP', 'QL', 'HW'):
        if not g.get(a): why.append(f'{a}: no course')
    if r.get('units_used') is None or abs(r['units_used'] + r['free_units'] - 35) > .01: why.append(f"free units: {r.get('units_used')} used + {r.get('free_units')} free is not 35")
    allu = r.get('all_course_units') or {}
    missing = sorted({c for cs in g.values() for c in cs} - set(allu))
    if missing: why.append('Core course not in the plan\'s course list: ' + ', '.join(missing))
    recount = sum(allu[c] if re.match(r'[A-Z]+ 9\d\d', c) else units(c, {}) for c in allu) + (0 if 'FY 101' in allu else 0.5) + (r.get('extra_units') or 0)
    wrong_u = sorted(c for c in allu if not re.match(r'[A-Z]+ 9\d\d', c) and abs(allu[c] - units(c, {})) > .001)
    if wrong_u: why.append('unit value differs from the catalogue: ' + ', '.join(f'{c} plan {allu[c]:g}, catalogue {units(c, {}):g}' for c in wrong_u))
    if r.get('units_used') is not None and abs(recount - r['units_used']) > .01: why.append(f"units used: plan says {r['units_used']}, recount of its courses gives {recount:g}")
    out.append(dict(id=r['id'], track=r['track'], result='FAIL' if why else 'PASS', reasons=why, units_used=r.get('units_used'), free_units=r.get('free_units')))
dest = ROOT/'results/claude-plan-check'
(dest/'core-free.json').write_text(json.dumps(out, indent=1) + '\n')
lines = ['| # | Program | Track | Core and free units | Units used | Free units | Why it fails |', '|---|---|---|---|---|---|---|']
lines += [f"| {i} | {o['id']} | {o['track'] or ''} | {o['result']} | {o['units_used']} | {o['free_units']} | {'; '.join(o['reasons'])} |" for i, o in enumerate(out, 1)]
(dest/'core-free.md').write_text('\n'.join(lines) + '\n')
print(sum(o['result'] == 'PASS' for o in out), 'pass,', sum(o['result'] == 'FAIL' for o in out), 'fail of', len(out))
print({a: len(v) for a, v in LISTS.items()}, len(SAYS), 'course entries name a Core area')
