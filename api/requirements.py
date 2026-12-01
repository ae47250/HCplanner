"""GET /api/requirements?program=<major, minor or certificate id or name, or "core" / "college">&track=<optional>
Returns the program's requirements from data/2026-27/requirements-map.json: each line in the catalogue's words, how the
planner reads it, the catalogue page and its status (counted / approximated / unnamed / not counted)."""
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAP = json.load(open(os.path.join(ROOT, "data/2026-27/requirements-map.json")))
import glob
CERTS = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(ROOT, "data/2026-27/certificates/*.json")))]

def cert_lines(c):
    """A certificate's lines in the catalogue's words, from its own data file (data/2026-27/certificates/)."""
    def reads(s):
        if s["type"] == "all": return "all of " + ", ".join(s["courses"])
        return f"{s['n']} units from {len(s['courses'])} listed courses" + (", at most one per department" if s.get("max_per_department") == 1 else "")
    return [{"requirement": s["label"], "planner_reads_it_as": reads(s), "page": s["source"].split("p.")[-1] if "p." in s["source"] else str(c["page"]),
             "status": "counted"} for s in c["slots"]]

def norm(s): return re.sub(r"\s+", " ", re.sub(r"\(.*?\)|[^a-z0-9& ]", " ", str(s).lower()).replace(" minor", " ").replace(" major", " ")).strip()

def find(program, track):
    q = norm(program)
    if q in ("core", "hanover core", "general education"): return {"kind": "core", "lines": MAP["core"]}
    if q in ("college", "college wide", "graduation", "college rules"): return {"kind": "college", "lines": MAP["college"]}
    for c in CERTS:  # "Social Justice Leadership certificate", "SJLP", the id
        if program == c["id"] or q in (norm(c["name"]), norm(c["id"].replace("-", " ")), "sjlp", "social justice leadership", "social justice leadership program"):
            return {"kind": "certificate", "id": c["id"], "name": c["name"], "page": c["page"], "catalogue_text": c["quote"],
                    "lines": cert_lines(c), "notes": c.get("notes", []), "catalogue": MAP["catalogue"]}
    want_minor = "minor" in str(program).lower()
    pools = ([("minor", m) for m in MAP["minors"]] + [("major", m) for m in MAP["majors"]]) if want_minor else ([("major", m) for m in MAP["majors"]] + [("minor", m) for m in MAP["minors"]])
    hits = [(k, m) for k, m in pools if m["id"] == program or norm(m["name"]) == q or norm(m["id"].replace("-", " ")) == q]
    if not hits: hits = [(k, m) for k, m in pools if norm(m["name"]).startswith(q) or q in norm(m["name"])]
    if not hits: return {"error": f"No major or minor matches '{program}'.", "majors": [m["name"] for m in MAP["majors"]], "minors": [m["name"] for m in MAP["minors"]]}
    if len({m["id"] for _, m in hits}) > 1 and not any(norm(m["name"]) == q for _, m in hits):
        return {"error": f"'{program}' matches several programs; say which.", "matches": [f"{m['name']} ({k})" for k, m in hits][:8]}
    kind, m = hits[0]
    if kind == "minor": return {"kind": "minor", **m, "catalogue": MAP["catalogue"]}
    trs = m["tracks"]
    if track:
        sel = [t for t in trs if t["track"] and norm(track) in norm(t["track"])]
        if sel: trs = sel
    return {"kind": "major", "id": m["id"], "name": m["name"], "pages": m["pages"], "tracks": trs, "catalogue": MAP["catalogue"]}

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        q = {k: v[0] for k, v in parse_qs(urlparse(self.path).query).items()}
        body = find(q.get("program", ""), q.get("track")) if q.get("program") else {"error": "Say which program, e.g. program=Economics minor"}
        data = json.dumps(body).encode()
        self.send_response(400 if "error" in body else 200)
        self.send_header("content-type", "application/json")
        self.send_header("cache-control", "public, s-maxage=3600")
        self.end_headers()
        self.wfile.write(data)
