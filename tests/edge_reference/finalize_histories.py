import json, os, re, sys
REPO = "/home/claude/hcplanner"
os.chdir(REPO); sys.path.insert(0, REPO); sys.path.insert(0, os.path.join(REPO, "api"))
from _common import run_plan
cases = json.load(open("/home/claude/edge-cases-histories.json"))
res = json.load(open("/tmp/hcwork/results.json"))
res.update(json.load(open("/tmp/hcwork/results-partial.json")))
def kn(k): return "Spring" if k == "Spring/May" else k
def pos_of(terms):  # terms: {"Y:T": [courses]}
    out = {}
    for t, cs in terms.items():
        for c in cs: out.setdefault(re.sub(r" \(\d+/\d+\)$", "", c), []).append(t)
    return {c: ",".join(v) for c, v in out.items()}
bases = {}
def base_terms(inp):
    k = json.dumps(inp, sort_keys=True)
    if k not in bases:
        st, b = run_plan(**inp)
        bases[k] = {f"{t['year']}:{kn(t['kind'])}": t["courses"] for t in b.get("terms") or [] if t["courses"]}
    return bases[k]
EDIT_KEYS = ("move_course", "move_term", "replace_course", "with_course", "edits")
VERDICT = {
 "TR07": ("planner bug", "api/_common.py:221,226 sums every listed transfer course, so a course typed twice counts twice (19 units) and the student is refused; catalogue 'Repeating courses' (txt:698-701): one course unit for all attempts. Fix: de-duplicate transfer_courses before summing."),
 "FY03": ("planner gap", "catalogue p.28 (txt:1306-1307) waives the seminar for a college-level transfer with one full-time term; hanover_start can name only a fall, so a Winter arrival with hanover_start = entry_year is treated as a native student who already sat the seminar (engine/optimize.py:193). Fix: allow a term for hanover_start, or a 'transfer' flag."),
 "FY04": ("planner bug", "api/_common.py:233 only checks entry_year <= hanover_start <= entry_year+3; with hanover_start 2027 and next term Year 2 Fall 2026 it plans four Hanover courses in 2026-27, a year before the student enrols. Rule: the first Hanover term cannot be after the next term to plan. Fix: refuse when entry_year + next_year - 1 < hanover_start."),
 "CH06": ("planner bug", "catalogue MAT 101 (txt:6964): 'Not open to students with prior credit in MAT113 or MAT121 or above'; data/2026-27/not-open.json lists only MAT 113 and MAT 121, so a Calculus II (MAT 122) student is planned MAT 101 and MAT 113 in Year 2 Fall. Fix: add MAT 122 and higher MAT courses to MAT 101's not_after list (or read 'or above')."),
 "CH09": ("planner gap (assumption A4)", "engine/optimize.py:8 (A4: World Language = 115 + 116 of one language) plans SPA 115 after SPA 116 is done; catalogue Core 'WL: 2-course sequence' (txt:1321) and SPA 217 'Prerequisite: SPA 116' (txt:8476-8480) allow 116 + 217. The plan does flag it as 'planned below a completed course'. Fix: let a done 116 pair with 217 of the same language."),
 "CH10": ("planner bug (error wording)", "listing both codes of one cross-listed course (ARTH 225 / CLA 225) makes the course-choice model infeasible (engine/optimize.py:472-474 x[a]+x[b]<=1 with both forced to 1 at :251-252); the student gets the generic 'a completed course may close one the program requires' message, which names neither course. Owner rule (memory, Dec 14 2026): every refusal states the specific reason. Fix: drop the twin from completed (count once) or name the pair in a 400."),
 "ED16": ("planner bug (error wording)", "two moves of ECO 221 to different terms: refused correctly, but the reason says 'no single blocking rule was identified' (engine/termsched.py:244-263 checks each move alone). Owner rule (memory): state the specific reason. Fix: refuse two moves of one course in api/_common.py with a message naming it."),
 "ED20": ("planner bug", "edits [move ECO 221, replace ECO 221 with ECO 333] become --force-course=ECO 221 and --exclude-course=ECO 221 (api/_common.py:267-269), so the course model is contradictory and the engine fails with an AssertionError (the 'detail'); the chat tool sends edits 'to preserve' (app/api/mcp/route.js:224), while the form drops an earlier edit of the same course (web/planner-widget.js checkEdit). Fix: in run_plan, let a later edit of a course replace an earlier one, as the form does."),
 "ED35": ("planner bug (error wording)", "replacing a completed course (ECO 113) is refused with the completed-list message (api/_common.py:295-298 fires before the edit message at :299-300) instead of 'ECO 113 is already completed'. Fix: refuse replace_course in completed with a 400 naming it."),
}
STABLE = ("planner gap (no stability rule)", "An edit or a replan re-solves the whole plan: the move or replacement is one more constraint (api/_common.py:267-269; engine/termsched.py:244-263) and nothing keeps other courses in place, so Core choices and terms change elsewhere, sometimes in Year 1 Fall 2026 (next registration). The form then says only '<course> moved to Year N ... Requirements checked.' (web/planner-widget.js checkEdit). No file in the repo promises stability, so this is a product gap, not a catalogue rule. Fix: a small penalty in both solvers for each course whose choice or term differs from the plan on screen, and list in the status message every other course that moved.")
for c in cases:
    a, probs = res[c["id"]]
    c["actual"] = a
    c["result"] = "agree" if not probs else "DISAGREE"
    if probs: c["disagreements"] = probs
    steps = c.get("steps") or [c["input"]]
    last = steps[-1]
    if any(last.get(k) for k in EDIT_KEYS) and a["status"] == 200 and "other_courses_moved" not in a:
        bi = {k: v for k, v in last.items() if k not in EDIT_KEYS and not k.startswith("_")}
        bp, ap = pos_of(base_terms(bi)), pos_of(a["terms"])
        ed = {e_.get(k) for e_ in (last.get("edits") or []) for k in ("move_course", "replace_course", "with_course")} | {last.get(k) for k in ("move_course", "replace_course", "with_course")}
        mv = [f"{x}: {bp.get(x, '-')} -> {ap.get(x, '-')}" for x in sorted(set(bp) | set(ap)) if bp.get(x) != ap.get(x) and x not in ed]
        a["other_courses_moved"] = len(mv); a["moved"] = mv; a["moved_compared_with"] = "the same input without the edits"
    if probs:
        kind, why = VERDICT.get(c["id"], STABLE if any("other course(s) changed" in p for p in probs) else ("?", "?"))
        c["known_failure"] = True; c["resolution"] = kind; c["explanation"] = why
    if c["id"] == "ED31": c["note"] = "Expectation corrected after the first run (was: accept lower case, 200). No source requires lower case in edits, and the refusal says what works; left as a minor inconsistency with the completed list."
json.dump(cases, open("/home/claude/edge-cases-histories.json", "w"), indent=1)
from collections import Counter
print(Counter(c["result"] for c in cases), Counter(c["confidence"] for c in cases))
for c in cases:
    if "other_courses_moved" in c["actual"]: print(c["id"], c["result"], c["actual"]["status"], "others moved:", c["actual"]["other_courses_moved"])
for c in cases:
    if c.get("known_failure"): print("KF", c["id"], c["resolution"])
