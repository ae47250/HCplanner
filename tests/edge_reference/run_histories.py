"""Runs /home/claude/edge-cases-histories.json through api/_common.run_plan, one fresh process per case, 2 at a time."""
import json, os, re, sys, time
from multiprocessing import Pool
REPO = "/home/claude/hcplanner"
CASES = "/home/claude/edge-cases-histories.json"

def kind_name(k): return "Spring" if k == "Spring/May" else k
def base(c): return re.sub(r" \(\d+/\d+\)$", "", c)
def positions(b):
    out = {}
    for t in b.get("terms") or []:
        for c in t["courses"]:
            out.setdefault(base(c), []).append(f"{t['year']}:{kind_name(t['kind'])}")
    return {c: ",".join(v) for c, v in out.items()}
def signature(b): return [f"{c}@{t['year']}:{kind_name(t['kind'])}" for t in b.get("terms") or [] for c in t["courses"]]

def run_one(case):
    os.chdir(REPO); sys.path.insert(0, REPO); sys.path.insert(0, os.path.join(REPO, "api"))
    from _common import run_plan
    steps = case.get("steps") or [case["input"]]
    bodies, statuses, used_inputs = [], [], []
    t0 = time.time()
    for s in steps:
        inp = {k: v for k, v in s.items() if not k.startswith("_")}
        if s.get("_completed_from_step") is not None:
            pb = bodies[s["_completed_from_step"]]; upto = s["_through_year"]
            got, free = [], 0.0
            for t in pb.get("terms") or []:
                if t["year"] > upto: continue
                free += t["free"]
                for c in t["courses"]:
                    rep = bool(re.search(r"\(\d+/\d+\)$", c)); c0 = base(c)
                    if rep or c0 not in got: got.append(c0)
            inp["completed"] = ", ".join(got); inp["transfer_units"] = free
        if s.get("_avoid_from_steps"):
            inp["avoid_schedules"] = [signature(bodies[k]) for k in s["_avoid_from_steps"]]
        st, b = run_plan(**inp)
        statuses.append(st); bodies.append(b); used_inputs.append(inp)
    st, b, e = statuses[-1], bodies[-1], case["expect"]
    probs = []
    want = e["status"] if isinstance(e["status"], list) else [e["status"]]
    if st not in want: probs.append(f"status {st}, expected {want}")
    err = " ".join(str(b.get(k) or "") for k in ("error", "reason", "detail")) + " " + " ".join(b.get("checker_problems") or [])
    if st != 200:
        if e.get("error_contains") and e["error_contains"] not in err: probs.append(f"error lacks '{e['error_contains']}'")
        if e.get("error_not_contains") and e["error_not_contains"] in err: probs.append(f"error has '{e['error_not_contains']}'")
    pos = positions(b) if st == 200 else {}
    text = b.get("plan_text", "") if st == 200 else ""
    done = set(b.get("completed") or [])
    if st == 200:
        for item in e.get("plan_must_include", []):
            c, _, term = item.partition("@")
            if c not in pos: probs.append(f"{c} not in the term plan")
            elif term and term not in pos[c].split(","): probs.append(f"{c} in {pos[c]}, expected {term}")
        for c in e.get("plan_must_not_include", []):
            if c in pos: probs.append(f"{c} is planned ({pos[c]})")
        for item in e.get("plan_must_not_include_at", []):
            c, _, term = item.partition("@")
            if term in pos.get(c, "").split(","): probs.append(f"{c} still in {term}")
        for f in e.get("notes_contain", []) + e.get("notes_contain_if_200", []):
            if f not in text: probs.append(f"note missing: '{f}'")
        for f in e.get("notes_not_contain", []):
            if f in text: probs.append(f"note present: '{f}'")
        if e.get("first_term"):
            tt = [f"{t['year']}:{kind_name(t['kind'])}" for t in b.get("terms") or []]
            if not tt or tt[0] != e["first_term"]: probs.append(f"first term {tt[:1]}, expected {e['first_term']}")
        for lab, n in (e.get("group_size") or {}).items():
            g = [g_ for p in b.get("programs", []) if p.get("role") in ("M", "M1") for g_ in p["groups"] if g_.get("label") == lab]
            if not g or len(g[0]["courses"]) != n: probs.append(f"group {lab} = {g[0]['courses'] if g else None}, expected {n} courses")
        for a, c in e.get("order", []):
            if c not in pos: probs.append(f"order: {c} not planned")
            elif a not in done:
                key = lambda s_: (int(s_[0]), ["Fall", "Winter", "Spring"].index(s_[2:]))
                if a not in pos or key(pos[a].split(",")[0]) >= key(pos[c].split(",")[0]): probs.append(f"order: {a} ({pos.get(a)}) not before {c} ({pos[c]})")
        if e.get("no_named_courses") and pos: probs.append(f"courses still planned: {pos}")
        if e.get("core_area_planned"):
            cs = [c for g in b.get("core_groups", []) if g["area"] == e["core_area_planned"] for c in g["courses"] if c not in done]
            if not cs: probs.append(f"no {e['core_area_planned']} course planned")
        if e.get("core_area_planned_not"):
            cs = [c for g in b.get("core_groups", []) if g["area"] == e["core_area_planned_not"] for c in g["courses"] if c not in done]
            if cs: probs.append(f"{e['core_area_planned_not']} course planned: {cs}")
        if e.get("not_finishable_flagged"):
            if not (b.get("no_schedule_fit") or b.get("over_four_years") or (b.get("unplaced") or {}).get("required_units") or (b.get("unplaced") or {}).get("free_units")):
                probs.append("plan not flagged as unable to finish in four years")
    moved_others = None
    if "unchanged_except" in e and st == 200 and len(bodies) >= 2 and statuses[-2] == 200:
        prev = positions(bodies[-2]); start = b.get("next_term", "1:Fall")
        key = lambda s_: (int(s_[0]), ["Fall", "Winter", "Spring"].index(s_[2:]))
        prev = {c: p for c, p in prev.items() if key(p.split(",")[0]) >= key(start)}
        changed = sorted(c for c in set(prev) | set(pos) if prev.get(c) != pos.get(c))
        edited = {c for ed in (used_inputs[-1].get("edits") or []) for c in ed.values() if isinstance(c, str) and " " in c} | {used_inputs[-1].get(k) for k in ("move_course", "replace_course", "with_course") if used_inputs[-1].get(k)}
        moved_others = [f"{c}: {prev.get(c, '-')} -> {pos.get(c, '-')}" for c in changed if c not in edited]
        bad = [c for c in changed if c not in e["unchanged_except"]]
        if bad: probs.append(f"{len(bad)} other course(s) changed: " + "; ".join(f"{c} {prev.get(c, '-')}->{pos.get(c, '-')}" for c in bad))
    if "same_course_set_as_step" in e and st == 200:
        k = e["same_course_set_as_step"]
        if set(positions(bodies[k])) != set(pos): probs.append(f"course set differs: +{sorted(set(pos) - set(positions(bodies[k])))} -{sorted(set(positions(bodies[k])) - set(pos))}")
    if "schedule_differs_from_step" in e and st == 200 and signature(bodies[e["schedule_differs_from_step"]]) == signature(b): probs.append("schedule identical to the earlier one")
    actual = {"status": st, "step_statuses": statuses, "seconds": round(time.time() - t0, 1)}
    if st != 200: actual["error"] = err.strip()[:200]
    else:
        actual["free_courses"] = b.get("free_courses"); actual["no_schedule_fit"] = b.get("no_schedule_fit"); actual["over_four_years"] = b.get("over_four_years")
        actual["terms"] = {f"{t['year']}:{kind_name(t['kind'])}": t["courses"] for t in b.get("terms") or [] if t["courses"]}
    if moved_others is not None: actual["other_courses_moved"] = len(moved_others); actual["moved"] = moved_others
    return case["id"], actual, probs

if __name__ == "__main__":
    cases = json.load(open(CASES))
    only = set(sys.argv[1:])
    todo = [c for c in cases if not only or c["id"] in only]
    res = {}
    with Pool(2, maxtasksperchild=1) as pool:
        for cid, actual, probs in pool.imap_unordered(run_one, todo):
            res[cid] = (actual, probs)
            print(("agree   " if not probs else "DISAGREE"), cid, actual["status"], "|", "; ".join(probs)[:300], flush=True)
    json.dump(res, open("/tmp/hcwork/results.json" if not only else "/tmp/hcwork/results-partial.json", "w"), indent=1)
