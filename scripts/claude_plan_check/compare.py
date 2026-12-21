"""Compare each HCplanner plan (results/claude-plan-check/plans.json, from run_plans.py)
with Claude's card for that program (card_key.py) and write one pass/fail table.

Rule, fixed before the run: a program PASSES when
 1. the planner produced a plan;
 2. every course the card names as required is in the program's plan;
 3. every "one of" list has at least one course in the plan, and every "k of" list at least k;
 4. the program's planned units equal one of the card's totals (to 0.01 unit).
Anything else FAILS, with every reason listed. Courses counted twice, Core slots and
free units are reported for each row but do not decide pass or fail.
Cross-listed twins count as the same course (data/2026-27/cross-listed.json).
A total given as ('range', low, high) passes anywhere in that range.
Preparation courses a program needs first (LAT 115-116 before LAT 217) sit in the program's
plan; the comparison counts them, so such a row fails on units and is settled by hand.
"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))
from card_key import KEY
rows = json.loads((ROOT/'results/claude-plan-check/plans.json').read_text())
twins = {}
xl = ROOT/'data/2026-27/cross-listed.json'
for entry in json.loads(xl.read_text()):
    for a in entry['courses']: twins.setdefault(a, set()).update(set(entry['courses']) - {a})
def has(course, plan): return course in plan or bool(twins.get(course, set()) & plan)
out = []
for r in rows:
    k = KEY[(r['id'], r['track'])]; why = []
    if 'error' in r:
        why.append('planner failed: ' + r['error'].strip().splitlines()[-1][:160])
    else:
        plan = set(r['course_units'])
        miss = [x for x in k.get('req', []) if not has(x, plan)]
        if miss: why.append('required course missing: ' + ', '.join(miss))
        for grp in k.get('one', []):
            if not any(has(x, plan) for x in grp): why.append('none of: ' + ' / '.join(grp))
        for need, grp in k.get('n', []):
            got = sum(has(x, plan) for x in grp)
            if got < need: why.append(f'{got} of {need} needed from: ' + ' / '.join(grp))
        tot = k.get('total'); tots = tot if isinstance(tot, list) else [tot]
        if isinstance(tot, tuple): ok = tot[1] - 0.01 <= r['program_units'] <= tot[2] + 0.01; tots = [f'{tot[1]} to {tot[2]}']
        else: ok = tot is None or any(abs(r['program_units'] - t) < 0.01 for t in tots)
        if not ok:
            why.append(f"units: plan {r['program_units']}, card {' or '.join(str(t) for t in tots)}")
    out.append(dict(id=r['id'], track=r['track'], kind=r['kind'], card=k['card'], result='FAIL' if why else 'PASS', reasons=why,
                    plan_units=r.get('program_units'), card_total=k.get('total'), free_units=r.get('free_units'),
                    core_areas_filled=sorted(a for a, v in (r.get('core_groups') or {}).items() if v)))
dest = ROOT/'results/claude-plan-check'
(dest/'comparison.json').write_text(json.dumps(out, indent=1)+'\n')
lines = ['| # | Program | Track | Result | Plan units | Card units | Free units | Why it fails |', '|---|---|---|---|---|---|---|---|']
for i, o in enumerate(out, 1):
    lines.append(f"| {i} | {o['id']} | {o['track'] or ''} | {o['result']} | {o['plan_units']} | {o['card_total']} | {o['free_units']} | {'; '.join(o['reasons'])} |")
(dest/'comparison.md').write_text('\n'.join(lines)+'\n')
print(sum(o['result'] == 'PASS' for o in out), 'pass,', sum(o['result'] == 'FAIL' for o in out), 'fail of', len(out))
