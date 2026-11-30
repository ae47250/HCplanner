"""Compare each major's planned size with the total the catalogue prints ("Total of 13 units").

A planned major that is smaller than the catalogue total usually means a requirement line is missing from the data,
so the free-course number would be too high. Bigger can mean an overlap the planner does not use, or a catalogue
count that leaves something out. Every difference is listed for a person to check; nothing is changed automatically.
The catalogue totals are read from the HC-PF program cards ("Totals:" lines, each quoting the catalogue).
Usage: python3 tests/check_totals.py /path/to/HC-PF/data/hanover-source/cards     writes results/totals-check.json
"""
import glob, json, os, re, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
CARDS = sys.argv[1]
auto = {os.path.basename(f)[:-5]: f for f in glob.glob("data/2026-27/majors-auto/*.json")}
hand = {os.path.basename(f)[:-5]: f for f in glob.glob("data/2026-27/majors/*.json")}
sys.path.insert(0, os.path.join(ROOT, "tests", "oracle"))
import check_plan as O

def card_totals(mid):
    """{track or None: (number, quoted text, page)} from the card's Totals lines."""
    out, track = {}, None
    path = os.path.join(CARDS, mid + ".md")
    if not os.path.exists(path): return out
    for ln in open(path).read().split("\n"):
        mt = re.match(r"### Track: (.*)", ln)
        if mt: track = mt.group(1).strip()
        if ln.startswith("## ") and not ln.startswith("## 3"): track = None if ln.startswith("## 4") else track
        m = re.search(r"Totals: \"(.*?)\"", ln)
        if m:
            q = m.group(1)
            nums = [n.rstrip(".") for n in re.findall(r"(?:Total of|=)\s*(\d+(?:\.\d+)?)", q)]
            page = (re.search(r"catalogue p\.?\s*([\d, -–]+)", ln) or [None, ""])[1].strip(" ,")
            if nums: out[track] = (float(nums[-1]), q, page)
    return out

rows = []
tmp = tempfile.mkdtemp()
for mid in sorted(auto):
    path = hand.get(mid, auto[mid]); spec = json.load(open(path))
    tot = card_totals(mid)
    for t in (list((spec.get("tracks") or {}).keys()) or [None]):
        out = os.path.join(tmp, "p.json")
        cmd = [sys.executable, "engine/optimize.py", path, "--math=calc", "--entry-year=2026", "--no-major-knowledge-overlap", "--no-schedule", f"--plan-json={out}"] + ([f"--track={t}"] if t else [])
        subprocess.run(cmd, capture_output=True, text=True, timeout=120, env={**os.environ, "PYTHONHASHSEED": "0"})
        if not os.path.exists(out): rows.append({"major": mid, "track": t, "error": "engine failed"}); continue
        d = json.load(open(out)); os.remove(out)
        O.PLACEHOLDERS.clear(); O.PLACEHOLDERS.update(d.get("placeholders") or {})
        mc = {c for c, _ in d["major_slots"]}
        planned = sum(O.units(c) for c in mc) + sum(ph["units"] for c, ph in O.PLACEHOLDERS.items() if ph["program"] == mid) + d.get("extra_units", 0)
        cat = tot.get(t) or tot.get(None) or (list(tot.values())[0] if len(tot) == 1 else None)
        rows.append({"major": mid, "track": t, "planned_units": planned,
                     "catalogue_total": cat[0] if cat else None, "catalogue_text": cat[1] if cat else None, "page": cat[2] if cat else None,
                     "difference": round(planned - cat[0], 2) if cat else None})
os.makedirs("results", exist_ok=True)
json.dump(rows, open("results/totals-check.json", "w"), indent=1)
diff = [r for r in rows if r.get("difference") not in (None, 0, 0.0)]
print(f"{len(rows)} majors/tracks; {len(diff)} differ from the catalogue total; {sum(1 for r in rows if r.get('catalogue_total') is None)} with no printed total")
for r in diff: print(f"  {r['major']}{' / ' + r['track'] if r['track'] else ''}: planned {r['planned_units']:g}, catalogue {r['catalogue_total']:g} ('{r['catalogue_text'][:70]}', p.{r['page']})")
