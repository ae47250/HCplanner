"""Run every case in /home/claude/edge-cases-combinations.json through run_plan (2 processes) and record actual + verdict."""
import json, os, sys, glob
from multiprocessing import Pool
REPO = "/home/claude/hcplanner"
OUT = "/home/claude/edge-cases-combinations.json"

def _setup():
    os.chdir(REPO); sys.path.insert(0, REPO); sys.path.insert(0, os.path.join(REPO, "api"))

def required_all(major_id, track):
    from api._common import spec_path
    d = json.load(open(spec_path(major_id)))
    sl = list(d.get("slots") or []) + list(((d.get("tracks") or {}).get(track) or []))
    return {c for s in sl if s.get("type") == "all" for c in (s.get("courses") or [])}

def checks(c, st, b):
    e = c["expect"]; why = []
    want = e["status"] if isinstance(e["status"], list) else [e["status"]]
    if st not in want: why.append(f"status {st} not in {want}")
    err = str(b.get("error") or "")
    if e.get("error_contains") and e["error_contains"].lower() not in err.lower(): why.append(f"error lacks '{e['error_contains']}'")
    if st != 200: return why
    cu = set(b.get("course_units") or {})
    miss = [x for x in e.get("plan_must_include", []) if x not in cu]
    if miss: why.append(f"plan lacks {miss}")
    bad = [x for x in e.get("plan_must_not_include", []) if x in cu]
    if bad: why.append(f"plan has {bad}")
    pt = b.get("plan_text") or ""
    if e.get("plan_text_contains") and e["plan_text_contains"] not in pt: why.append(f"plan text lacks '{e['plan_text_contains']}'")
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
        from api._common import MINORS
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

def run(c):
    _setup()
    from api._common import run_plan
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

if __name__ == "__main__":
    cases = json.load(open(OUT))
    only = sys.argv[1:]
    todo = [c for c in cases if not only or c["id"] in only]
    res = {}
    with Pool(2) as pool:
        for i, (cid, actual, why) in enumerate(pool.imap_unordered(run, todo), 1):
            res[cid] = (actual, why)
            print(f"{i}/{len(todo)} {cid}: {actual['status']} {'agree' if not why else 'DISAGREE ' + '; '.join(why)}", flush=True)
    for c in cases:
        if c["id"] in res:
            a, why = res[c["id"]]
            c["actual"] = a; c["verdict"] = "agree" if not why else "DISAGREE"; c["mismatch"] = why
    json.dump(cases, open(OUT, "w"), indent=1)
