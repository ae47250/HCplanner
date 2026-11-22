"""List every requirement line that mentions a course level next to what the spec enforces for it.
Usage: python3 scripts/audit-levels.py <cards dir> <specs dir>"""
import re, glob, json, os, sys
cards, specs = sys.argv[1:3]
n = 0
for f in sorted(glob.glob(os.path.join(cards, "*.md"))):
    cid = os.path.basename(f)[:-3]
    if cid == "college-wide" or cid.endswith("-minor"): continue
    d = json.load(open(os.path.join(specs, cid + ".json")))
    sl = list(d.get("slots") or []) + [x for v in (d.get("tracks") or {}).values() for x in v]
    by = {s.get("source"): s for s in sl}; seen = set(); sec = None
    for ln in open(f).read().split("\n"):
        if ln.startswith("## "): sec = ln
        m = re.search(r"<!-- HC-PF:(\{.*\}) -->\s*$", ln)
        if not (sec and sec.startswith("## 3") and m and '"requirement"' in m.group(1)): continue
        gid = json.loads(m.group(1))["requirement"]["groupId"]
        txt = re.sub(r"\s*\(source:[^)]*\)\s*$", "", re.sub(r"\s*<!--.*$", "", ln)).replace("- [catalogue] ", "")
        if gid in seen or not re.search(r"\blevel\b|\b[1-4]00\b|100-|200-|300-|above the", txt, re.I): continue
        seen.add(gid); n += 1
        s = by.get(gid); un = [u for u in d.get("unparsed", []) if u["groupId"] == gid]
        rules = {k: v for k, v in (s or {}).items() if k in ("n", "departments", "exclude", "max_100_level", "only_level", "min_each_level", "min_at_level", "min_at_exact_level")}
        print(f"{cid} {gid.split(':')[1]}  {'NOT MODELLED: ' + un[0]['reason'][:55] if un else rules}\n    {txt[:210]}")
print(n, "lines")
