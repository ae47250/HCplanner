"""Compare each major's planned size with the total the catalogue prints ("Total of 13 units").

A planned major that is smaller than the catalogue total usually means a requirement line is missing from the data,
so the free-course number would be too high. Bigger can mean an overlap the planner does not use, or a catalogue
count that leaves something out. Every difference must be explained in data/2026-27/totals-notes.json with its
catalogue reason (exact amount); any other difference, or an explained one whose amount changed, fails the test.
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

NOTES = json.load(open("data/2026-27/totals-notes.json"))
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
        key = f"{mid}|{t or ''}"
        cat = tot.get(t) or tot.get(None) or (list(tot.values())[0] if len(tot) == 1 else None)
        if key in NOTES["extra_totals"]:
            e = NOTES["extra_totals"][key]; cat = (float(e["total"]), e["text"], e["page"])
        if key in NOTES["no_printed_total"]: cat = None
        rows.append({"major": mid, "track": t, "planned_units": planned,
                     "catalogue_total": cat[0] if cat else None, "catalogue_text": cat[1] if cat else None, "page": cat[2] if cat else None,
                     "difference": round(planned - cat[0], 2) if cat else None})
os.makedirs("results", exist_ok=True)
json.dump(rows, open("results/totals-check.json", "w"), indent=1)
diff = [r for r in rows if r.get("difference") not in (None, 0, 0.0)]
print(f"{len(rows)} majors/tracks; {len(diff)} differ from the catalogue total; {sum(1 for r in rows if r.get('catalogue_total') is None)} with no printed total")
bad = []
for r in diff:
    a = NOTES["allowed"].get(f"{r['major']}|{r['track'] or ''}")
    ok = a is not None and abs(a["difference"] - r["difference"]) < 1e-9
    if not ok: bad.append(r)
    print(f"  {'explained' if ok else 'NOT EXPLAINED'}: {r['major']}{' / ' + r['track'] if r['track'] else ''}: planned {r['planned_units']:g}, catalogue {r['catalogue_total']:g} ('{r['catalogue_text'][:60]}', p.{r['page']})" + (f" -- {a['reason'][:90]}" if ok else ""))
missing = [r for r in rows if r.get("catalogue_total") is None and f"{r['major']}|{r['track'] or ''}" not in NOTES["no_printed_total"]]
for r in missing: print(f"  NO TOTAL FOUND: {r['major']} {r['track'] or ''} (add it to extra_totals or no_printed_total)")
for r in rows:
    if r.get("error"): print(f"  ENGINE FAILED: {r['major']} {r['track'] or ''}")
fails = len(bad) + len(missing) + sum(1 for r in rows if r.get("error"))
print("RESULT:", "PASS" if not fails else f"FAIL ({fails})")
sys.exit(1 if fails else 0)
