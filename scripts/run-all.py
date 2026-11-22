"""Run the optimizer on every major spec and write results/free-courses.csv and a readable table.
Hand-written specs in data/2026-27/majors/ replace the auto-converted ones of the same id.
Usage: python3 scripts/run-all.py"""
import json, glob, os, re, subprocess, csv
auto = {os.path.basename(f)[:-5]: f for f in glob.glob("data/2026-27/majors-auto/*.json")}
hand = {os.path.basename(f)[:-5]: f for f in glob.glob("data/2026-27/majors/*.json")}
rows = []
SCHED = [True]
def run(spec, track, math, overlap, multi=False):
    cmd = ["python3", "engine/optimize.py", spec, f"--math={math}"] + ([f"--track={track}"] if track else []) + ([] if overlap else ["--no-major-knowledge-overlap"]) + (["--multi-knowledge"] if multi else [])
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    SCHED[0] = "no four-year placement" not in r.stdout
    m = re.search(r"units used = ([\d.]+).*FREE COURSES = ([\d.-]+)", r.stdout)
    return (float(m.group(2)) if m else None, r.stderr.strip().split("\n")[-1][:90] if not m else "")
for mid in sorted(auto):
    spec = hand.get(mid, auto[mid]); d = json.load(open(spec))
    tracks = list((d.get("tracks") or {}).keys()) or [None]
    unparsed = len(json.load(open(auto[mid])).get("unparsed", [])) if mid not in hand else 0
    for t in tracks:
        res = {}
        for math in ("basic", "precalc", "calc"):
            for ov in (True, False):
                res[(math, ov)] = run(spec, t, math, ov)
        run(spec, t, "precalc", True); sched_ok = SCHED[0]
        multi_pre = run(spec, t, "precalc", True, True)
        err = next((v[1] for v in res.values() if v[1]), "")
        rows.append({"major": mid, "track": t or "", "source": "hand" if mid in hand else "auto", "unmodelled_lines": unparsed,
                     "free_overlap_basic": res[("basic", True)][0], "free_overlap_precalc": res[("precalc", True)][0], "free_overlap_calc": res[("calc", True)][0],
                     "free_noverlap_basic": res[("basic", False)][0], "free_noverlap_precalc": res[("precalc", False)][0], "free_noverlap_calc": res[("calc", False)][0], "free_multiknowledge_precalc": multi_pre[0], "schedulable": sched_ok, "error": err})
with open("results/free-courses.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(len(rows), "rows;", sum(1 for r in rows if r["error"]), "errors;", sum(1 for r in rows if r["unmodelled_lines"] == 0 and not r["error"]), "fully modelled and solved")
