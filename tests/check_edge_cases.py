"""Reviewer catalogue cases, judged by their supplied expectations in isolated processes."""
import json, os, re, sys, time
from pathlib import Path
from multiprocessing import Pool
REPO = str(Path(__file__).resolve().parents[1])
def kind_name(k): return "Spring" if k == "Spring/May" else k
def base(c): return re.sub(r" \(\d+/\d+\)$", "", c)
def positions(b):
    out = {}
    for t in b.get("terms") or []:
        for c in t["courses"]:
            out.setdefault(base(c), []).append(f"{t['year']}:{kind_name(t['kind'])}")
    return {c: ",".join(v) for c, v in out.items()}
def signature(b): return [f"{c}@{t['year']}:{kind_name(t['kind'])}" for t in b.get("terms") or [] for c in t["courses"]]

def run_history(case):
    os.chdir(REPO); sys.path.insert(0, REPO); sys.path.insert(0, os.path.join(REPO, "api"))
    from _common import run_plan
    steps = case.get("steps") or [case["input"]]
    bodies, statuses, used_inputs = [], [], []
    edit_times = []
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
        if s.get("_current_from_step") is not None: inp["current_schedule"] = signature(bodies[s["_current_from_step"]])
        step_started = time.monotonic()
        st, b = run_plan(**inp)
        if any(inp.get(k) for k in ("edits", "move_course", "replace_course")): edit_times.append(time.monotonic() - step_started)
        if st == 200 and bodies and statuses[-1] == 200 and any(inp.get(k) for k in ("edits", "move_course", "replace_course")):
            prior = bodies[s.get("_current_from_step", len(bodies)-1)]
            if all(inp.get(k) == used_inputs[-1].get(k) for k in ("major", "major2", "minors", "certificate", "math", "completed", "transfer_units")) and b["free_courses"] < prior["free_courses"]:
                assert b["free_change"] == prior["free_courses"] - b["free_courses"] and "fewer elective units" in b["change_text"], (case["id"], b)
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
        for f in e.get("notes_contain", []) + e.get("notes_contain_if_200", []) + e.get("plan_text_contains", []):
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
    if "free_courses_each_step" in e:
        if [p.get("free_courses") for p in bodies] != e["free_courses_each_step"]: probs.append("elective units differ from expected before/after totals")
        if b.get("free_change") != 0 or "fewer elective units" in b.get("change_text", ""): probs.append("unchanged plan falsely reports fewer elective units")
    moved_others = None
    if "unchanged_except" in e and st == 200 and len(bodies) >= 2 and statuses[-2] == 200:
        prev = positions(bodies[-2]); start = b.get("next_term", "1:Fall")
        key = lambda s_: (int(s_[0]), ["Fall", "Winter", "Spring"].index(s_[2:]))
        prev = {c: p for c, p in prev.items() if key(p.split(",")[0]) >= key(start)}
        changed = sorted(c for c in set(prev) | set(pos) if prev.get(c) != pos.get(c))
        edited = {c for ed in (used_inputs[-1].get("edits") or []) for c in ed.values() if isinstance(c, str) and " " in c} | {used_inputs[-1].get(k) for k in ("move_course", "replace_course", "with_course") if used_inputs[-1].get(k)}
        moved_others = [f"{c}: {prev.get(c, '-')} -> {pos.get(c, '-')}" for c in changed if c not in edited]
        bad = [c for c in changed if c not in edited and c not in e["unchanged_except"]]
        if bad: probs.append(f"{len(bad)} other course(s) changed: " + "; ".join(f"{c} {prev.get(c, '-')}->{pos.get(c, '-')}" for c in bad))
    if "same_course_set_as_step" in e and st == 200:
        k = e["same_course_set_as_step"]
        if set(positions(bodies[k])) != set(pos): probs.append(f"course set differs: +{sorted(set(pos) - set(positions(bodies[k])))} -{sorted(set(positions(bodies[k])) - set(pos))}")
    if "schedule_differs_from_step" in e and st == 200 and signature(bodies[e["schedule_differs_from_step"]]) == signature(b): probs.append("schedule identical to the earlier one")
    actual = {"status": st, "step_statuses": statuses, "seconds": round(time.time() - t0, 1)}
    actual["slowest_edit_seconds"] = max(edit_times, default=0)
    if st != 200: actual["error"] = err.strip()[:200]
    else:
        actual["also_changed"] = b.get("also_changed"); actual["change_text"] = b.get("change_text")
        actual["free_courses"] = b.get("free_courses"); actual["no_schedule_fit"] = b.get("no_schedule_fit"); actual["over_four_years"] = b.get("over_four_years")
        actual["terms"] = {f"{t['year']}:{kind_name(t['kind'])}": t["courses"] for t in b.get("terms") or [] if t["courses"]}
    if moved_others is not None: actual["other_courses_moved"] = len(moved_others); actual["moved"] = moved_others
    return case["id"], actual, probs

def required_all(major_id, track):
    from _common import spec_path
    d = json.load(open(spec_path(major_id)))
    sl = list(d.get("slots") or []) + list(((d.get("tracks") or {}).get(track) or []))
    return {c for s in sl if s.get("type") == "all" for c in (s.get("courses") or [])}

def checks(c, st, b):
    e = c["expect"]; why = []
    want = e.get("status", e.get("status_in")) if isinstance(e.get("status", e.get("status_in")), list) else [e["status"]]
    if st not in want: why.append(f"status {st} not in {want}")
    err = str(b.get("error") or "")
    if e.get("error_contains") and e["error_contains"].lower() not in err.lower(): why.append(f"error lacks '{e['error_contains']}'")
    if e.get("error_or_note_contains") and e["error_or_note_contains"] not in (err if st != 200 else b.get("plan_text", "")): why.append(f"error/note lacks {e['error_or_note_contains']!r}")
    if st != 200: return why
    cu = set(b.get("course_units") or {})
    miss = [x for x in e.get("plan_must_include", []) if x not in cu]
    if miss: why.append(f"plan lacks {miss}")
    bad = [x for x in e.get("plan_must_not_include", []) if x in cu]
    if bad: why.append(f"plan has {bad}")
    pt = b.get("plan_text") or ""
    if e.get("plan_text_contains") and e["plan_text_contains"] not in pt: why.append(f"plan text lacks '{e['plan_text_contains']}'")
    if e.get("note_contains") and e["note_contains"] not in pt: why.append(f"plan text lacks {e['note_contains']!r}")
    if e.get("plan_text_not_contains") and e["plan_text_not_contains"] in pt: why.append(f"plan text has '{e['plan_text_not_contains']}'")
    for k, v in (e.get("field_equals") or {}).items():
        if b.get(k) != v: why.append(f"{k}={b.get(k)!r}, expected {v!r}")
    progs = [p for p in (b.get("programs") or []) if p["role"] != "CT"]  # the certificate is not a minor (catalogue rules for minors do not apply)
    sets = {p["role"]: {x for g in p["groups"] for x in g["courses"]} for p in progs}
    if e.get("unique_rule"):
        for p in progs:
            others = set().union(*[s for r, s in sets.items() if r != p["role"]]) if len(sets) > 1 else set()
            own = sets[p["role"]] - others
            need = 7 if p["role"] in ("M1", "M2") else 3
            if len(progs) > 1 and len(own) < need: why.append(f"{p['name']}: only {len(own)} unique courses (needs {need})")
    if e.get("max_shared"):
        ms = e["max_shared"]
        from _common import MINORS
        name = json.load(open(MINORS[ms["minor"]]))["name"]
        p = next((p for p in progs if p["name"] == name and p["role"].startswith("MI")), None)
        if not p: why.append(f"minor {name} not in programs")
        else:
            roles = ["M1", "M2"] if ms["with"] == "major" else [r for r in sets if r != p["role"]]
            others = set().union(*[sets[r] for r in roles if r in sets])
            shared = sets[p["role"]] & others
            if ms["exempt_major_required"]:
                shared -= required_all(b["major"], b.get("track"))
                if b.get("major2"): shared -= required_all(b["major2"], b.get("track2"))
            if len(shared) > ms["n"]: why.append(f"{name} shares {sorted(shared)} (limit {ms['n']})")
    return why

def run_combination(c):
    os.chdir(REPO); sys.path.insert(0, str(Path(REPO) / "api"))
    from _common import run_plan
    try:
        st, b = run_plan(**c["input"])
    except Exception as ex:
        st, b = "exception", {"error": f"{type(ex).__name__}: {ex}"}
    actual = {"status": st}
    if st == 200:
        actual["courses"] = sorted(b.get("course_units") or {})
        actual["free_courses"] = b.get("free_courses")
    else:
        actual["error"] = str(b.get("error") or "")[:200]
        if b.get("detail"): actual["detail"] = str(b["detail"])[:200]
        if b.get("checker_problems"): actual["checker_problems"] = [str(x)[:200] for x in b["checker_problems"][:3]]
    why = checks(c, st, b) if st != "exception" else ["exception"]
    return c["id"], actual, why


def run_case(item):
    family, case = item
    try: return run_history(case) if family == "histories" else run_combination(case)
    except Exception as e: return case["id"], {"status": "exception"}, [f"{type(e).__name__}: {e}"]

if __name__ == "__main__":
    os.chdir(REPO)
    cases = [(family, c) for family in ("histories", "combinations") for c in json.load(open(f"tests/edge_cases_{family}.json"))]
    assert len(cases) == 189 and len({c["id"] for _, c in cases}) == 189
    completed_math = "EDU 221, MAT 101, MAT 113, SPA 115, FY 101, CS 220, MAT 121, SPA 116, THS 173, MAT 220, AST 166, ENG 178, INS 161, ARTD 171, MAT 122, MAT 224, PHI 165, MAT 343"
    cases.append(("combinations", {
        "id": "math-year3-completed-calculus", "source": "tests/sweep.py Year 3 Mathematics returner; owner decision 2026-12-15: completed MAT 121 keeps its assignment",
        "input": {"major": "mathematics-ba", "completed": completed_math, "transfer_units": 1.0, "next_year": 3, "next_term": "Fall"},
        "expect": {"status": 200, "plan_must_include": ["MAT 121", "MAT 122"],
                   "field_equals": {"completed": completed_math.split(", "), "checked_by_oracle": True},
                   "plan_text_not_contains": "MAT 122 (Calculus II) is counted for the MAT 113 or MAT 121 requirement"}
    }))
    music = next(s["input"] for s in json.load(open("tests/students.json"))["students"] if s["id"] == "S17")
    cases.append(("histories", {"id": "music-returner-keep-lessons", "source": "Synthetic S17 returning Music student; unfinished lesson pieces still count",
        "steps": [music, {**music, "_current_from_step": 0, "edits": [{"move_course": "ENV 265", "move_term": "2:Fall"}]}],
        "expect": {"status": 200, "free_courses_each_step": [10.75, 10.75], "unchanged_except": [], "plan_must_include": ["ENV 265@2:Fall"]}}))
    assert len(cases) == len({c["id"] for _, c in cases}) == 191
    catalogue = json.load(open("data/2026-27/catalogue-courses.json"))
    named = set(catalogue) | {code for path in Path('data/2026-27').rglob('*.json') for code in re.findall(r'"([A-Z]{2,5} \d{3}[A-Z]?)"', path.read_text())}
    for family, c in cases:
        e = c["expect"]
        assert e and e.get("status", e.get("status_in")) and c.get("source"), c["id"]
        for key in ("plan_must_include", "plan_must_not_include", "plan_must_not_include_at", "unchanged_except"):
            for item in e.get(key, []):
                code = item.split("@")[0]
                assert code in named or code == "FY 101" or re.fullmatch(r"[A-Z]+ 9\d\d", code), (c["id"], code)
    known = json.load(open("tests/known_failures.json"))
    assert all(k.get("id") and k.get("reason") for k in known)
    generated = [k for k in known if k["id"].startswith(("C1:", "C2:"))]
    assert all(k.get("input") and k.get("expected") and k.get("evidence") for k in generated)
    known = {k["id"]: k["reason"] for k in known if k not in generated}
    assert set(known) <= {c["id"] for _, c in cases}
    only = set(sys.argv[1:])
    assert not only or only <= {c["id"] for _, c in cases}, only
    todo = [(f, c) for f, c in cases if not only or c["id"] in only]
    failed = passed = expected = 0
    with Pool(4, maxtasksperchild=1) as pool:
        for cid, actual, problems in pool.imap_unordered(run_case, todo):
            label = "KNOWN" if cid in known and problems else "FAIL" if problems or cid in known else "PASS"
            if cid in known and not problems: problems = ["known failure now passes; remove it from the registry"]
            failed += label == "FAIL"; passed += label == "PASS"; expected += label == "KNOWN"
            print(json.dumps(dict(id=cid, result=label, actual=actual, problems=problems)), flush=True)
    print(f"RESULT: {passed} passed, {expected} known failures, {failed} unexpected failures; {len(todo)} cases")
    sys.exit(bool(failed))
