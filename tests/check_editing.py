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
