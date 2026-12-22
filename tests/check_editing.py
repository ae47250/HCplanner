"""Real solver and independent-oracle checks for compared and edited plans (synthetic Economics choices)."""
import sys
sys.path.insert(0, "api")
from _common import run_plan
real_run_plan = run_plan
import time
edit_times = []
def run_plan(*args, **kwargs):
    started = time.monotonic(); result = real_run_plan(*args, **kwargs); elapsed = time.monotonic() - started
    if any(kwargs.get(k) for k in ("edits", "move_course", "replace_course")):
        edit_times.append((elapsed, bool(kwargs.get("major2")), args, kwargs))
        assert elapsed < 57, ("edit exceeded server limit", elapsed, args, kwargs)
    return result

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
# Owner decision Dec 18 2026: Explore keeps Balanced's courses; fewer major units through Year 2 Winter (the declaration deadline), Year 1 no heavier
by_deadline = lambda p: sum(c in major_codes for t in p["terms"] if t["year"] == 1 or (t["year"] == 2 and t["kind"] != "Spring/May") for c in t["courses"])
assert by_deadline(plans[1]) < by_deadline(plans[0]) and first_year(plans[1]) <= first_year(plans[0]), (by_deadline(plans[0]), by_deadline(plans[1]), first_year(plans[0]), first_year(plans[1]))
assert sorted(c for t in plans[1]["terms"] for c in t["courses"]) == sorted(c for t in plans[0]["terms"] for c in t["courses"])
assert sum(t["free"] for t in plans[1]["terms"] if t["year"] == 1 or (t["year"] == 2 and t["kind"] != "Spring/May")) > sum(t["free"] for t in plans[0]["terms"] if t["year"] == 1 or (t["year"] == 2 and t["kind"] != "Spring/May"))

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
        through_w2 = lambda p: sum(c in hcodes for t in p["terms"] if t["year"] == 1 or (t["year"] == 2 and t["kind"] != "Spring/May") for c in t["courses"])
        # Owner decision Dec 18 2026 (as for Economics above): fewer through Year 2 Winter, Year 1 no heavier
        assert through_w2(history) < through_w2(history_balanced) and count(history) <= count(history_balanced), (through_w2(history_balanced), through_w2(history), count(history_balanced), count(history))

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
assert status == 422 and "Your plan hasn't changed." in conflict["error"], (status, conflict)
assert "you chose Year 2 to start your language" in conflict["reason"], conflict
status, prereq = run_plan("economics-ba", math="basic", entry_year=2026, move_course="ECO 213", move_term="1:Fall")
assert status == 422 and "needs ECO 113 in an earlier term" in prereq["reason"], (status, prereq)
status, deadline = run_plan("economics-ba", major2="psychology-ba", math="basic", entry_year=2026, move_course="PSY 244", move_term="4:Fall")
assert status == 422 and "end of Year 3" in deadline["reason"], (status, deadline)
print("PASS compared plans, Year 2 French, checked move and replacement, and preserved-plan conflict")

# Repair tests use the actual plan on screen, with the independent checker still active.
from check_edge_cases import positions, signature
repair_args = dict(major="economics-ba", math="basic", entry_year=2026)
st, original = run_plan(**repair_args)
assert st == 200 and original["checked_by_oracle"]
original_pos = positions(original)
import json
from pathlib import Path
term_key = lambda t: f"{t['year']}:{t['kind'].replace('/May', '')}"
load = lambda plan, t: sum(plan["course_units"][c] for c in t["courses"])
capacity = lambda t: 1 if t["kind"] == "Spring/May" else 4

def pick_move(plan, destinations, courses, args=repair_args):
    pos = positions(plan)
    assert destinations and courses, "No courses/terms for the requested move scenario"
    for destination in destinations:
        for course in courses:
            if pos[course] == term_key(destination): continue
            st, result = run_plan(**args, current_schedule=signature(plan), move_course=course, move_term=term_key(destination))
            assert st in (200, 422), (course, destination, st, result)
            if st == 200: return course, term_key(destination), result
    raise AssertionError("No accepted move for the requested scenario in the generated plan")

# two full Mays swap their courses. Final round (Dec 18, 2026): the Economics plan no longer has two full Mays, because ECO 224
# (May only) left the final May on purpose; Sociology (calc) has two, so the same swap is checked on that plan
swap_args = dict(major="sociology-ba", math="calc", entry_year=2026)
st, swap_plan = run_plan(**swap_args); swap_pos = positions(swap_plan)
springs = [t for t in swap_plan["terms"] if t["kind"] == "Spring/May" and load(swap_plan, t) == capacity(t)]
spring_courses = [c for t in springs for c in t["courses"] if swap_plan["course_units"][c] == 1]
swap_code, swap_target, swapped = pick_move(swap_plan, springs, spring_courses, swap_args)
assert swapped["checked_by_oracle"] and positions(swapped)[swap_code] == swap_target, swapped
assert len(swapped["also_changed"]) == 1, swapped["also_changed"]
displaced = swapped["also_changed"][0]
assert displaced["from"] == [swap_target] and displaced["to"] == [swap_pos[swap_code]], displaced
assert swapped["change_text"] == f"To make room, {displaced['course']} moved from Year {swap_target.replace(':', ' ')} to Year {swap_pos[swap_code].replace(':', ' ')}.", swapped["change_text"]

# Evaluate the actual solver expression: one swap earns one discount, even with a shared origin.
import ast, pulp
from pathlib import Path
score = next(n.value for n in ast.walk(ast.parse(Path("engine/termsched.py").read_text())) if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "preservation" for t in n.targets))
score_codes = sorted(c for c in original_pos if original["course_units"][c] == 1)[:3]
assert len(score_codes) == 3
first, second, displaced_code = score_codes
for old, swapped_back, expected in [(1, 0, 0), (0, 1, .9), (0, 0, 1)]:
    inputs = dict(pulp=pulp, z={(displaced_code, 1):old, (displaced_code, 0):swapped_back}, baseline={first:0, second:0, displaced_code:1}, move_targets={first:1, second:1}, courses=set(score_codes), start=0, done=set())
    assert abs(pulp.value(eval(compile(ast.Expression(score), "production preservation objective", "eval"), inputs)) - expected) < 1e-9
from itertools import combinations
# final round (Dec 18, 2026): the Economics basic plan has no Fall or Winter term with 3 units in Years 2-4 since ECO 224 left the
# final May on purpose; the same shared-origin move is checked on the Economics precalc plan, which has them
so_args = dict(repair_args, math="precalc")
st, so_plan = run_plan(**so_args); so_pos = positions(so_plan)
shared_origin = None
for source in so_plan["terms"]:
    if source["year"] < 2 or source["kind"] == "Spring/May": continue
    origin = f"{source['year']}:{source['kind']}"
    for destination in so_plan["terms"]:
        target = f"{destination['year']}:{destination['kind']}"
        if destination["year"] != source["year"] or destination["kind"] == "Spring/May" or target == origin: continue
        if sum(so_plan["course_units"][c] for c in destination["courses"]) != 3: continue
        for pair in combinations(sorted(c for c in source["courses"] if so_plan["course_units"][c] == 1), 2):
            assert all(so_pos[c] == origin for c in pair)
            st, candidate = run_plan(**so_args, current_schedule=signature(so_plan), edits=[{"move_course":c, "move_term":target} for c in pair])
            assert st in (200, 422), (pair, origin, target, st, candidate)
            if st == 200: shared_origin = candidate; break
        if shared_origin: break
    if shared_origin: break
assert shared_origin and shared_origin["checked_by_oracle"], "No accepted shared-origin move from the generated plan"
assert all(positions(shared_origin)[c] == target for c in pair)
assert len(shared_origin["also_changed"]) == 1 and shared_origin["also_changed"][0]["from"] == [target] and shared_origin["also_changed"][0]["to"] == [origin], shared_origin["also_changed"]
assert shared_origin["change_text"].startswith("To make room, "), shared_origin["change_text"]
print("PASS shared-origin swap costs exactly 0.9 and both live moves preserve every other course except the swap", flush=True)

# First observe who would leave; keep that course and explicitly move a different one to make room.
full = [t for t in original["terms"] if t["year"] > original["terms"][0]["year"] and t["kind"] != "Spring/May" and load(original, t) == capacity(t)]
move_courses = sorted(c for c in original_pos if original["course_units"][c] == 1)
keep_move, keep_target, unkept = pick_move(original, full, move_courses)
assert unkept["checked_by_oracle"] and len(unkept["also_changed"]) == 1, unkept
kept = unkept["also_changed"][0]["course"]
assert original_pos[kept] == keep_target
choices = [c for c, term in original_pos.items() if term == keep_target and c != kept]
assert choices, "No other course to move while keeping the displaced course"
success = None
for other in choices:
    edits = [{"move_course":keep_move, "move_term":keep_target}, {"move_course":other, "move_term":original_pos[keep_move]}, {"move_course":kept, "move_term":original_pos[kept]}]
    st, candidate = run_plan(**repair_args, current_schedule=signature(original), edits=edits)
    if st == 200 and not candidate["also_changed"]: success = candidate, edits; break
assert success, (kept, choices)
candidate, edits = success
assert candidate["checked_by_oracle"] and all(positions(candidate)[e["move_course"]] == e["move_term"] for e in edits)
assert not candidate["change_text"]
# Replace the prior keep, rather than silently pinning it forever.
release_target = unkept["also_changed"][0]["to"][0]
changed_keep = [{**e, "move_term":release_target} if e["move_course"] == kept else e for e in edits]
st, released = run_plan(**repair_args, current_schedule=signature(candidate), edits=changed_keep)
assert st == 200 and released["checked_by_oracle"] and positions(released)[kept] == release_target, (st, released)
room = [t for t in original["terms"] if t["kind"] != "Spring/May" and load(original, t) + 1 <= capacity(t)]
first_term=term_key(original["terms"][0])
w1={c for g in original["core_groups"] if g["area"]=="W1" for c in g["courses"]}
plain_courses=[c for c in move_courses if c not in w1 or original_pos[c]!=first_term or any(o!=c and original_pos.get(o)==first_term for o in w1)]
plain_code, plain_target, plain = pick_move(original, room, plain_courses)
assert plain["checked_by_oracle"] and not plain["also_changed"], plain
catalogue_codes = json.loads(Path("data/2026-27/catalogue-courses.json").read_text())
absent_code = next((c for c in sorted(catalogue_codes) if c not in original_pos), None)
assert absent_code and plain_code in original_pos
st, absent = run_plan(**repair_args, current_schedule=signature(original), edits=[{"move_course":absent_code, "move_term":plain_target}, {"move_course":plain_code, "move_term":plain_target}])
assert absent_code not in original_pos
assert st == 422 and absent["reason"] == f"{absent_code} isn't in your plan, so there is nothing to move.", (st, absent)
st, regenerated = run_plan(**repair_args, avoid_schedules=[signature(original)])
assert st == 200 and regenerated["checked_by_oracle"] and signature(regenerated) != signature(original)
# A plain move after Regenerate must preserve the generated plan's other courses.
regen_room = [t for t in regenerated["terms"] if t["kind"] != "Spring/May" and load(regenerated, t) + 1 <= capacity(t)]
# the same rule as the plain move above: moving the W1 course out of the first Fall pulls the other W1 course in (catalogue
# line 1974), which is a correct second change, so that course is not used for an isolated move (Dec 22 2026, DET round:
# the regenerated plan now has ARTD 171 as its first-Fall W1 course and ENG 172 as a second W1 course in Year 2)
regen_pos = positions(regenerated); regen_first = term_key(regenerated["terms"][0])
regen_w1 = {c for g in regenerated["core_groups"] if g["area"] == "W1" for c in g["courses"]}
code, target, success = pick_move(regenerated, regen_room, sorted(c for c in regen_pos if regenerated["course_units"][c] == 1 and (c not in regen_w1 or regen_pos[c] != regen_first or any(o != c and regen_pos.get(o) == regen_first for o in regen_w1))))
assert success["checked_by_oracle"] and not success["also_changed"], "No isolated move after Regenerate"
assert all(positions(success).get(c) == term for c, term in positions(regenerated).items() if c != code)
st, latest_keep = run_plan(**repair_args, current_schedule=signature(original), edits=[{"move_course":plain_code, "move_term":original_pos[plain_code]}, {"move_course":plain_code, "move_term":plain_target}])
assert st == 200 and latest_keep["checked_by_oracle"] and positions(latest_keep)[plain_code] == plain_target, (st, latest_keep)
duplicate_target = next((term_key(t) for t in room if term_key(t) not in (original_pos[plain_code], plain_target)), None)
assert duplicate_target, "No second distinct term with room for the duplicate-move test"
st, duplicate = run_plan(**repair_args, current_schedule=signature(original), edits=[{"move_course":plain_code, "move_term":plain_target}, {"move_course":plain_code, "move_term":duplicate_target}])
assert st == 422 and "moved twice" in duplicate["reason"], (st, duplicate)
prerequisites = json.loads(Path("data/2026-27/prerequisites.json").read_text())
term_order = {term_key(t): i for i, t in enumerate(original["terms"])}
# the target is a term the dependent course runs in (2026-27 schedule for 2026-27, either recent schedule later), so the only
# thing against the move is the kept prerequisite (final round: the first term picked used to be refused for its schedule instead)
sched = json.loads(Path("data/2026-27/schedule.json").read_text())["terms"]
runs = lambda c, t: {"Fall": "FALL", "Winter": "WINTER", "Spring/May": "MAY"}[t["kind"]] in (sched["2026-27"].get(c, []) if t["year"] == 1 else sched["2025-26"].get(c, []) + sched["2026-27"].get(c, []))
conflict = next(((c, group[0], term_key(t)) for c in sorted(original_pos) for group in prerequisites.get(c, {}).get("all_of", []) if len(group) == 1 and group[0] in original_pos for t in original["terms"] if term_order[term_key(t)] < term_order[original_pos[group[0]]] and runs(c, t)), None)
assert conflict, "No planned prerequisite with an earlier term for the conflict test"
dependent, prerequisite, conflict_target = conflict
st, kept_conflict = run_plan(**repair_args, current_schedule=signature(original), edits=[{"move_course":dependent, "move_term":conflict_target}, {"move_course":prerequisite, "move_term":original_pos[prerequisite]}])
assert st == 422 and f"You kept {prerequisite} in Year {original_pos[prerequisite].replace(':', ' ')}" in kept_conflict["reason"], (st, kept_conflict)
assert not kept_conflict["reason"].startswith("It leaves too little time") and kept_conflict["error"].startswith(f"Can't move {dependent} to "), kept_conflict
print("PASS swap, two moves plus a keep, replacing a keep, absent-first edit, and edit after Regenerate", flush=True)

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

only = '--only' in sys.argv
assert not only or (('--sweep' in sys.argv) != ('--departments' in sys.argv)), '--only requires exactly one sweep kind'
sweep = []
for math in (() if only and '--departments' in sys.argv else ('basic', 'calc')):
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
    assert status == 422 and body['reason'].startswith('It leaves too little time') and body['error'].startswith(f"Can't move {code} to Year 3 Winter."), (status, body)
    assert 'ECO 213, ECO 214, ECO 461. ECO 461 can go no later than Year 4 Winter.' in body['reason'], body
    assert body['reason'].endswith('Its current term works.'), body
for math, code, target in [('basic', 'MAT 101', '4:Fall'), ('basic', 'MAT 101', '4:Winter'), ('basic', 'MAT 113', '4:Fall'), ('calc', 'MAT 121', '4:Fall')]:
    status, body = run_plan('economics-ba', math=math, move_course=code, move_term=target)
    assert status == 422 and 'No later term offers' in body['reason'] and not body['reason'].startswith('It leaves too little time'), (status, body)
    # Dec 17, 2026: when the earliest term that works is the course's own term, the planner says so instead of offering a move to where it already is
    if "Its current term is the earliest that works." in body['reason']: assert not body.get('earliest_term') and not suggested(body['reason']), body
    else: assert suggested(body['reason']), body; verify_move(dict(major='economics-ba', math=math), code, suggested(body['reason']))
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
    if status == 422 and (not reason or 'so no single rule can be named' in reason): failure.append('generic reason')
    replay = suggested(reason)
    if replay:
        try: verify_move(args, code, replay)
        except AssertionError as e: failure.append(f'earliest replay failed: {e}')
    category = ('not in plan' if "isn't in your plan" in reason else 'chain' if reason.startswith('It leaves too little time') and 'courses that must follow it' in reason else 'specific rule' if any(s in reason for s in ('needs ', 'not offered', 'class schedule', 'open only to', 'or later', 'class-standing', 'end of Year', 'Education program', 'Health and Wellness', 'runs only in Spring', 'First-Year Seminar', 'offered only in', 'last two class schedules', 'belongs in Year 2', 'beginning language', 'not in the remaining plan', 'before the next term', 'senior comprehensive exam', 'must come before student teaching', 'same term as student teaching', 'half a unit', 'fixed course sequence')) else 'other')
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
shard = next((a.split('=',1)[1] for a in sys.argv if a.startswith('--subjects=')),None)
if shard:
    part,total=map(int,shard.split('/')); assert total==4 and 1<=part<=total and '--departments' in sys.argv
    subjects=dict(list(subjects.items())[part-1::total])
if only and '--sweep' in sys.argv: subjects={}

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
if not (only and '--departments' in sys.argv): print('PASS full Economics sweep' if '--sweep' in sys.argv else 'PASS every 27th Economics move')
if subjects: print('PASS full subject sweep' if '--departments' in sys.argv else 'PASS every 50th subject move')

print("EDIT TIMINGS", {"slowest_seconds":max(t[0] for t in edit_times), "slowest_two_major_seconds":max(t[0] for t in edit_times if t[1])}, flush=True)
