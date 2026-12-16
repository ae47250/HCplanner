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

def load(name): return json.load(open(os.path.join(ROOT, "data/2026-27/" + name + ".json")))
TERM_NAMES = {"FALL": "Fall", "WINTER": "Winter", "MAY": "Spring (May)"}
def terms(ts): return [v for k, v in TERM_NAMES.items() if k in (ts or [])]
def clock(m): return f"{m // 60}:{m % 60:02d}"
def sections(sched, code):
    return [{"term": TERM_NAMES[x["term"]], "section": x["sec"], "times": "; ".join(f"{d.replace('R', 'Th')} {clock(a)}-{clock(b)}" for d, a, b in x["meet"]) or "time not listed"} for x in sched["sections"].get(code, [])]

CORE_NAMES = dict(zip("LA HS PP RP SM SL WL W1 W2 S CP QL HW".split(), ["Literary and Artistic Perspectives", "Historical and Social Perspectives", "Philosophical Perspectives", "Religious Perspectives", "Scientific, Mathematical and Algorithmic Methods", "Scientific, Mathematical and Algorithmic Methods", "World Languages", "Writing 1", "Writing 2", "Speaking", "Cultural Perspectives", "Quantitative Literacy", "Health and Wellness"]))
def core_lookup(area=None, course=None):
    if (area is None) == (course is None) or not str(area if area is not None else course).strip():
        return {"error": "Give exactly one of core_area or course: an area such as RP, or a course such as THS 173, not both."}
    core, catalogue = load("core-map"), load("catalogue-courses")
    courses = core["courses"]; course = re.sub(r"\s+", " ", course.strip().upper()) if course is not None else None
    valid = "; ".join(f"{k} {v}" for k, v in CORE_NAMES.items())
    if course is not None:
        if course not in catalogue: return {"error": f"{course} is not in the 2026-27 catalogue. Use a catalogue course code such as THS 173, or look up a Core area such as RP."}
        selected = courses.get(course, {}).get("areas", [])
        if not selected:
            alternatives = [f"{c} {v['title']} ({', '.join(v['areas'])})" for c, v in sorted(courses.items()) if c.split()[0] == course.split()[0] and v["areas"]]
            return {"error": f"{course} is in the 2026-27 catalogue but counts for no Hanover Core area. " + ("Its department's Core courses are: " + "; ".join(alternatives) + ". Look up one of those course codes." if alternatives else "Its department has no Core courses listed. Look up a Core area such as RP instead.")}
    else:
        area = re.sub(r"\s+", " ", area.strip())
        selected = [k for k, v in CORE_NAMES.items() if area.upper() == k or (k not in ("W1", "W2") and area.casefold() == v.casefold())]
        if area.casefold() == "writing": selected = ["W1", "W2"]
        if not selected: return {"error": f"Unknown Core area '{area}'. Use a valid code or name: {valid}. Writing returns W1 and W2; use those codes separately for one writing area."}
    # Same merge as termsched.py; avoid its planner globals, solver import and working-directory-relative file reads.
    offer, sched, prereq, restricted, closed = (load(n) for n in ["offerings", "schedule", "prerequisites", "restricted-courses", "not-open"])
    offer.update({k: v for k, v in load("offering-overrides").items() if not k.startswith("_")})
    rows = []
    for code, c in courses.items():
        if not set(selected).intersection(c["areas"]): continue
        t25, t26 = (sched["terms"][year].get(code, []) for year in ["2025-26", "2026-27"])
        o, pre = offer.get(code, {}), prereq.get(code, {})
        seen = terms(set(t25) | set(t26)); later = terms(o.get("terms")) or seen
        estimate = "estimate: " + o.get("text", "no pattern in the catalogue") + "; terms: " + (", ".join(later) if later else "Fall or Winter assumed by the planner")
        if bool(t25) != bool(t26) and o.get("pattern") != "rare": estimate += "; may run every other year after " + ("2025-26" if t25 else "2026-27")
        limits = list(restricted.get(code, {}).get("why", {}).values()) + ([closed["rules"][code]["catalogue"]] if code in closed["rules"] else [])
        rows.append({"code": code, "title": c["title"], "units": c["units"], "level": int(re.search(r"\d", code)[0]), "areas": c["areas"],
                     "terms_2026_27": terms(t26), "sections_2026_27": sections(sched, code), "terms_2025_26": terms(t25), "later_years_estimate": estimate,
                     "prerequisites": pre.get("text", "none stated"), "assumed": pre.get("assumed", []), "restrictions": limits,
                     "catalogue_conflict": c["catalogue_conflict"], "has_2026_27_description": c["has_2026_27_description"]})
    return {"course": course, "areas": selected, "area_names": {a: CORE_NAMES[a] for a in selected}, "rule": core["meta"]["rule"],
            "schedule_status": sched["_final"], "courses": sorted(rows, key=lambda c: (not c["terms_2026_27"], c["level"], c["code"]))}

# Course descriptions as scripts/build-core-map.py reads them: "CODE Title - description" up to the paragraph end, or the
# short form "CODE. Title. .25 unit." The page is the "## PDF page N" heading above the entry.
def _descriptions():
    out, page = {}, None
    lines = open(os.path.join(ROOT, "data/2026-27/catalogue-2026-27.md")).read().split("\n")
    for i, l in enumerate(lines):
        m = re.match(r"^## PDF page (\d+)", l)
        if m: page = int(m[1]); continue
        m = re.match(r"^([A-Z]{2,4} \d{3}[A-Z]?) [^\n]*? - (.+)$", l) or re.match(r"^([A-Z]{2,4} \d{3}[A-Z]?)\. [^.]+\. ((?:0?\.\d+|\d) units?\..*)$", l)
        if m and m[1] not in out: out[m[1]] = {"description": " ".join(m[2].split()), "page": page}
    return out
DESCRIPTIONS = _descriptions()

def course_facts(codes):
    """Catalogue title, description and page, and who teaches each section and when: 2026-27 sections with days and times, and
    2025-26 sections (data/2026-27/instructors.json, from the Registrar's schedules)."""
    codes = [re.sub(r"\s+", " ", c.strip().upper()) for c in codes.split(",") if c.strip()]
    if not codes or len(codes) > 10: return {"error": "Give one to ten course codes separated by commas, such as ECO 213,PSY 217."}
    catalogue, sched, teach = load("catalogue-courses"), load("schedule"), load("instructors")
    rows = []
    for code in codes:
        if code not in catalogue:
            rows.append({"code": code, "known": False}); continue
        d = DESCRIPTIONS.get(code, {})
        rows.append({"code": code, "known": True, "title": catalogue[code]["title"], "units": catalogue[code].get("units"),
                     "description": d.get("description"), "catalogue_page": d.get("page"),
                     "terms_2026_27": terms(sched["terms"]["2026-27"].get(code)),
                     "sections_2026_27": [{**x, "instructors": next((r["instructors"] for r in teach["2026-27"].get(code, []) if (r["term"], r["section"]) == (x["term"], x["section"])), [])} for x in sections(sched, code)],
                     "sections_2025_26": teach["2025-26"].get(code, [])})
    return {"courses": rows, "schedule_status": sched["_final"]}

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        q = {k: v[0] for k, v in parse_qs(urlparse(self.path).query, keep_blank_values=True).items()}
        body = course_facts(q["course_info"]) if "course_info" in q else core_lookup(q.get("core_area"), q.get("core_course")) if "core_area" in q or "core_course" in q else find(q.get("program", ""), q.get("track")) if q.get("program") else {"error": "Say which program, e.g. program=Economics minor"}
        data = json.dumps(body).encode()
        self.send_response(400 if "error" in body else 200)
        self.send_header("content-type", "application/json")
        self.send_header("cache-control", "public, s-maxage=3600")
        self.end_headers()
        self.wfile.write(data)
