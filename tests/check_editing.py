"""Real solver and independent-oracle checks for compared and edited plans (synthetic Economics choices)."""
import sys
sys.path.insert(0, "api")
from _common import run_plan

base = dict(major="economics-ba", math="basic", entry_year=2026, language="FRE", language_year=2)
plans = []
for strategy in ("balanced", "explore"):
    status, plan = run_plan(**base, strategy=strategy)
    assert status == 200 and plan["checked_by_oracle"], (strategy, status, plan)
    assert {c for t in plan["terms"] if t["year"] == 2 for c in t["courses"]} >= {"FRE 115", "FRE 116"}
    assert all("SPA 115" not in t["courses"] and "SPA 116" not in t["courses"] for t in plan["terms"])
    plans.append(plan)
assert [(t["courses"], t["free"]) for t in plans[0]["terms"]] != [(t["courses"], t["free"]) for t in plans[1]["terms"]]
major_codes = {c for p in plans for pr in p["programs"] if pr["role"] == "M1" for g in pr["groups"] for c in g["courses"]}
first_year = lambda p: sum(c in major_codes for t in p["terms"] if t["year"] == 1 for c in t["courses"])
assert first_year(plans[1]) < first_year(plans[0]), (first_year(plans[0]), first_year(plans[1]))
assert sum(t["free"] for t in plans[1]["terms"] if t["year"] <= 2) > sum(t["free"] for t in plans[0]["terms"] if t["year"] <= 2)

def signature(plan):
    return [f"{c}@{t['year']}:{'Spring' if t['kind'] == 'Spring/May' else t['kind']}" for t in plan["terms"] for c in t["courses"]]

for strategy, first in zip(("balanced", "explore"), plans):
    status, second = run_plan(**base, strategy=strategy, avoid_schedules=[signature(first)])
    assert status == 200 and second["checked_by_oracle"] and signature(second) != signature(first), (strategy, status, second)
    if strategy == "balanced":
        status, third = run_plan(**base, strategy=strategy, avoid_schedules=[signature(first), signature(second)])
        assert status == 200 and third["checked_by_oracle"] and signature(third) not in (signature(first), signature(second)), (status, third)

for strategy in ("balanced", "explore"):
    status, history = run_plan("history-ba", math="basic", entry_year=2026, strategy=strategy)
    assert status == 200 and history["checked_by_oracle"], (strategy, status, history)
    if strategy == "balanced": history_balanced = history
    else:
        hcodes = {c for g in history["programs"][0]["groups"] for c in g["courses"]}
        count = lambda p: sum(c in hcodes for t in p["terms"] if t["year"] == 1 for c in t["courses"])
        assert count(history) < count(history_balanced), (count(history_balanced), count(history))

status, moved = run_plan(**base, move_course="ECO 213", move_term="2:Fall")
assert status == 200 and moved["checked_by_oracle"], (status, moved)
assert "ECO 213" in next(t["courses"] for t in moved["terms"] if t["year"] == 2 and t["kind"] == "Fall")
status, twice = run_plan(**base, edits=[{"move_course": "ECO 213", "move_term": "2:Fall"}, {"move_course": "ECO 221", "move_term": "3:Winter"}])
assert status == 200 and twice["checked_by_oracle"], (status, twice)
assert "ECO 213" in next(t["courses"] for t in twice["terms"] if t["year"] == 2 and t["kind"] == "Fall")
assert "ECO 221" in next(t["courses"] for t in twice["terms"] if t["year"] == 3 and t["kind"] == "Winter")

status, replaced = run_plan("economics-ba", math="basic", entry_year=2026, replace_course="SPA 115", with_course="FRE 115")
assert status == 200 and replaced["checked_by_oracle"], (status, replaced)
assert "FRE 115" in replaced["course_units"] and "SPA 115" not in replaced["course_units"]

status, conflict = run_plan(**base, move_course="FRE 115", move_term="1:Fall")
assert status == 422 and "previous plan" in conflict["error"], (status, conflict)
assert "Year 2 for beginning language" in conflict["reason"], conflict
status, prereq = run_plan("economics-ba", math="basic", entry_year=2026, move_course="ECO 213", move_term="1:Fall")
assert status == 422 and "needs ECO 113 in an earlier term" in prereq["reason"], (status, prereq)
status, deadline = run_plan("economics-ba", major2="psychology-ba", math="basic", entry_year=2026, move_course="PSY 244", move_term="4:Fall")
assert status == 422 and "end of Year 3" in deadline["reason"], (status, deadline)
print("PASS compared plans, Year 2 French, checked move and replacement, and preserved-plan conflict")

# Move explanations: catalogue-backed examples, real solver, then independent oracle.
import json
import re
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
from pathlib import Path
catalogue = json.loads(Path('data/2026-27/catalogue-courses.json').read_text())
assert all(c in catalogue for c in ('ECO 214', 'ECO 213', 'ECO 114', 'MAT 121', 'CHE 161'))
assert 'ZZZ 999' not in catalogue
status, absent = run_plan(major='business-ba', track='Business (no track)', minors=['art-history-minor'], math='basic', edits=[{'move_course': 'ECO 214', 'move_term': '1:Winter'}])
assert status == 422 and absent['error'] == absent['reason'] == "ECO 214 isn't in your plan, so there is nothing to move.", (status, absent)
status, absent = run_plan('economics-ba', math='basic', move_course='CHE 161', move_term='1:Fall')
assert status == 422 and absent['reason'] == "CHE 161 isn't in your plan, so there is nothing to move.", (status, absent)
status, invalid = run_plan('economics-ba', math='basic', move_course='ZZZ 999', move_term='1:Fall')
assert status == 400, (status, invalid)

def suggested(reason):
    found = re.search(r'The earliest term that works is Year ([1-4]) (Fall|Winter|Spring)\.', reason)
    return ':'.join(found.groups()) if found else None

def verify_move(args, code, target):
    status, plan = run_plan(**{**args, 'edits': [*args.get('edits', []), {'move_course': code, 'move_term': target}]})
    assert status == 200 and plan['checked_by_oracle'], (code, target, status, plan)
    assert any(code in t['courses'] and target == f"{t['year']}:{t['kind'].replace('/May', '')}" for t in plan['terms']), (code, target, plan)
    return plan

prior = [{'move_course': 'ECO 114', 'move_term': '2:Fall'}]
status, conflict = run_plan('economics-ba', math='calc', edits=[*prior, {'move_course': 'ECO 214', 'move_term': '1:Winter'}])
assert status == 422 and all(s in conflict['reason'] for s in ('ECO 114', 'Year 2 Fall', 'earliest term that works is Year')), (status, conflict)
assert suggested(conflict['reason'])
replayed = verify_move(dict(major='economics-ba', math='calc', edits=prior), 'ECO 214', suggested(conflict['reason']))
assert 'ECO 114' in next(t['courses'] for t in replayed['terms'] if t['year'] == 2 and t['kind'] == 'Fall')
assert suggested(prereq['reason']), prereq
verify_move(dict(major='economics-ba', math='basic'), 'ECO 213', suggested(prereq['reason']))

sweep = []
for math in ('basic', 'calc'):
    status, plan = run_plan('economics-ba', math=math, entry_year=2026, strategy='balanced')
    assert status == 200 and plan['checked_by_oracle'], (status, plan)
    codes = sorted({c for t in plan['terms'] for c in t['courses']} - {'FY 101'})
    assert codes and all(c in catalogue for c in codes)
    if math == 'calc':
        own = next(t for t in plan['terms'] if 'MAT 121' in t['courses'])
        verify_move(dict(major='economics-ba', math=math), 'MAT 121', f"{own['year']}:{own['kind'].replace('/May', '')}")
    else:
        assert 'CHE 161' not in codes
    status, invalid = run_plan('economics-ba', math=math, move_course='FY 101', move_term='1:Fall')
    assert status == 400, (status, invalid)
    sweep.extend((math, c, f'{year}:{kind}') for c in codes for year in range(1, 5) for kind in ('Fall', 'Winter', 'Spring'))
print('PASS absent courses, moved prerequisites and earliest-term replays, placement prerequisite, FY 101 validation', flush=True)

# These three combined-rule failures must use the chain only after specific checks fail.
for math, code in [('basic', 'MAT 101'), ('basic', 'MAT 113'), ('calc', 'MAT 121')]:
    status, body = run_plan('economics-ba', math=math, move_course=code, move_term='3:Winter')
    assert status == 422 and body['reason'].startswith(f'Moving {code} to Year 3 Winter leaves too little time'), (status, body)
    assert 'ECO 213, ECO 214, ECO 461 (latest allowed term: Year 4 Winter)' in body['reason'], body
    assert body['reason'].endswith('Its current term works.'), body
for math, code, target in [('basic', 'MAT 101', '4:Fall'), ('basic', 'MAT 101', '4:Winter'), ('basic', 'MAT 113', '4:Fall'), ('calc', 'MAT 121', '4:Fall')]:
    status, body = run_plan('economics-ba', math=math, move_course=code, move_term=target)
    assert status == 422 and 'no later term offers' in body['reason'] and not body['reason'].startswith('Moving '), (status, body)
    assert suggested(body['reason']), body
    verify_move(dict(major='economics-ba', math=math), code, suggested(body['reason']))
print('PASS three chain fallbacks and four specific propagated explanations', flush=True)

# Catalogue-backed regressions from the full subject sweep; check the actual API reply.
for major, track, code, target, expected in [
    ('classical-studies-ba', 'Classics: Archaeology and History', 'CLA 499', '1:Fall', "is the senior comprehensive exam, which is always in Winter of Year 4, so it can't be moved."),
    ('education-secondary-ba', '5-12 licensure', 'EDU 499', '3:Winter', 'senior comprehensive exam'),
    ('mathematics-ba', None, 'MAT 496', '2:Spring', 'senior comprehensive exam'),
    ('geology-ba', None, 'GEO 496', '4:Fall', 'senior comprehensive exam'),
    ('music-ba', None, 'MUS 499', '1:Winter', 'senior comprehensive exam'),
    ('education-elementary-ba', 'K-6 licensure', 'EDU 310', '4:Winter', 'must come before student teaching'),
    ('education-elementary-ba', 'K-6 licensure', 'EDU 403', '1:Fall', 'must be taken in the same term as student teaching'),
    ('education-secondary-ba', '5-12 licensure', 'EDU 455', '1:Fall', 'must come before student teaching'),
    ('education-elementary-ba', 'K-6 licensure', 'EDU 203', '2:Spring', 'is half a unit, and no other half-unit course in your plan can fill the rest of that term.'),
    ('nursing-bs', None, 'NUR 310', '1:Winter', "follows a fixed course sequence set by the program, so its courses can't be moved here."),
]:
    assert code in catalogue and expected
    status, body = run_plan(major, track=track, math='basic', move_course=code, move_term=target)
    assert status == 422 and expected in body['reason'], (major, code, target, status, body)
    if 'comprehensive exam' in expected or 'fixed course sequence' in expected: assert not suggested(body['reason']), body
    elif suggested(body['reason']): verify_move(dict(major=major, track=track, math='basic'), code, suggested(body['reason']))
verify_move(dict(major='mathematics-ba', math='basic'), 'MAT 496', '4:Winter')

# A candidate is never advertised when its real run fails or is not independently checked.
from unittest.mock import patch
for trial_result in [(422, {'reason': 'synthetic refused candidate'}), (200, {'checked_by_oracle': False})]:
    trials = []
    def trial_response(*args, **kwargs):
        if kwargs.get('_check_suggestion') is False:
            trials.append(kwargs)
            return trial_result
        return run_plan(*args, **kwargs)
    with patch('_common.run_plan', side_effect=trial_response):
        status, body = run_plan('economics-ba', math='calc', edits=[*prior, {'move_course': 'ECO 214', 'move_term': '1:Winter'}])
    assert status == 422 and 'ECO 114' in body['reason'] and not suggested(body['reason']), body
    assert len(trials) == 1 and trials[0]['edits'] == [*prior, {'move_course': 'ECO 214', 'move_term': '2:Winter'}], trials
print('PASS pinned exams, Education order and same term, half-unit Spring, fixed pathways, and verified suggestions', flush=True)

# Fixed Economics order: basic then calc; sorted course codes; Year 1-4, Fall/Winter/Spring.
# CI runs entries 27, 54, ...; --sweep runs every Economics entry.
def sweep_move(case):
    args, code, target = case
    started = time.monotonic()
    status, body = run_plan(**args, edits=[{'move_course': code, 'move_term': target}])
    elapsed = time.monotonic() - started
    reason = body.get('reason', body.get('error', ''))
    failure = []
    if status not in (200, 422) and not (status == 400 and code not in catalogue): failure.append(f'unexpected status {status}: {body}')
    if status == 200 and (not body.get('checked_by_oracle') or not any(code in t['courses'] and target == f"{t['year']}:{t['kind'].replace('/May', '')}" for t in body['terms'])): failure.append('accepted move absent from checked plan')
    if status == 422 and (not reason or 'no single blocking rule' in reason): failure.append('generic reason')
    replay = suggested(reason)
    if replay:
        try: verify_move(args, code, replay)
        except AssertionError as e: failure.append(f'earliest replay failed: {e}')
    category = ('not in plan' if "isn't in your plan" in reason else 'chain' if reason.startswith('Moving ') and 'courses that must follow it' in reason else 'specific rule' if any(s in reason for s in ('needs ', 'not offered', 'class-standing', 'end of Year', 'beginning language', 'not in the remaining plan', 'before the next term', 'senior comprehensive exam', 'must come before student teaching', 'same term as student teaching', 'half a unit', 'fixed course sequence')) else 'other')
    return dict(major=args['major'], track=args.get('track'), math=args['math'], course=code, target=target, status=status, reason=reason, category=category, seconds=round(elapsed, 3), failure=failure)

import os
workers = min(12, os.cpu_count() or 1) if '--sweep' in sys.argv or '--departments' in sys.argv else 4
started = time.monotonic()
with ProcessPoolExecutor(max_workers=workers, mp_context=get_context('fork')) as pool:
    rows = list(pool.map(sweep_move, [(dict(major='economics-ba', math=math, entry_year=2026, strategy='balanced'), code, target) for math, code, target in (sweep if '--sweep' in sys.argv else sweep[26::27])]))
failures = [r for r in rows if r['failure']]
print('ECONOMICS ' + json.dumps(dict(moves_tried=len(rows), accepted=sum(r['status'] == 200 for r in rows), refused_by_reason=dict(Counter(r['category'] for r in rows if r['status'] == 422)), seconds=round(time.monotonic()-started, 2), failures=failures)), flush=True)

# Owner-approved selection: majors-auto has no department field. Group BA/BS versions
# by filename stem, then choose the first filename and first track alphabetically.
from _common import spec_path
subjects = {}
for path in sorted(Path('data/2026-27/majors-auto').glob('*.json')):
    subjects.setdefault(re.sub(r'-(ba|bs)$', '', path.stem), path.stem)
assert subjects and len(subjects) == 43

def subject_plan(major):
    spec = json.loads(Path(spec_path(major)).read_text())
    args = dict(major=major, math='basic', entry_year=2026, strategy='balanced')
    if spec.get('tracks'): args['track'] = sorted(spec['tracks'])[0]
    status, body = run_plan(**args)
    return args, status, body

with ProcessPoolExecutor(max_workers=workers, mp_context=get_context('fork')) as pool:
    baselines = list(pool.map(subject_plan, subjects.values()))
wide_cases, baseline_failures = [], []
for args, status, body in baselines:
    if status != 200 or not body.get('checked_by_oracle') or not body.get('terms'):
        baseline_failures.append(dict(major=args['major'], track=args.get('track'), status=status, error=body.get('error', 'No checked term plan for the requested basic-math inputs')))
        continue
    codes = sorted({c for t in body['terms'] for c in t['courses']} - {'FY 101'})
    assert codes and all(c in catalogue or c in body['course_units'] or c.split(' (')[0] in body['course_units'] for c in codes), (args, codes)
    wide_cases.extend((args, code, f'{year}:{kind}') for code in codes for year in range(1, 5) for kind in ('Fall', 'Winter', 'Spring'))
print('SUBJECT BASELINES ' + json.dumps(dict(selected=list(subjects.values()), moves_available=len(wide_cases), failures=baseline_failures)), flush=True)
wide_rows = []
started = time.monotonic()
with ProcessPoolExecutor(max_workers=workers, mp_context=get_context('fork')) as pool:
    for row in pool.map(sweep_move, wide_cases if '--departments' in sys.argv else wide_cases[49::50]):
        wide_rows.append(row)
        if '--departments' in sys.argv: print('MOVE ' + json.dumps(row), flush=True)
wide_failures = [r for r in wide_rows if r['failure']]
for major in subjects.values():
    part = [r for r in wide_rows if r['major'] == major]
    print('SUBJECT ' + json.dumps(dict(major=major, moves_tried=len(part), accepted=sum(r['status'] == 200 for r in part), refused_by_reason=dict(Counter(r['category'] for r in part if r['status'] == 422)), other_statuses=dict(Counter(r['status'] for r in part if r['status'] not in (200, 422))), seconds_per_move=round(sum(r['seconds'] for r in part)/len(part), 3) if part else None, failures=sum(bool(r['failure']) for r in part))), flush=True)
print('SUBJECT RESULT ' + json.dumps(dict(moves_tried=len(wide_rows), seconds=round(time.monotonic()-started, 2), generic_reasons=[r for r in wide_rows if 'no single blocking rule' in r['reason']], failures=wide_failures, baseline_failures=baseline_failures)), flush=True)
assert not failures and not wide_failures and not baseline_failures, 'Sweep failures listed above'
print('PASS full Economics sweep' if '--sweep' in sys.argv else 'PASS every 27th Economics move')
print('PASS full subject sweep' if '--departments' in sys.argv else 'PASS every 50th subject move')
