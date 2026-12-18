"""POST /api/plan  {major, track?, math?, major_knowledge_overlap?, multi_knowledge?, entry_year?, hs_language? ("none"|"some"|"three_plus"), minors? (up to two minor ids), certificate? (certificate id), completed? (course codes already done or in progress), transfer_units?, next_year? (1-4), next_term? (Fall|Winter|Spring), hanover_start? (fall of first Hanover term), transfer_core? (Core area codes, one per transfer unit), half_at_hanover? (true: add the Hanover courses a transfer student needs for the 50 percent rule), transfer_courses? (completed courses taken elsewhere), numbers_only? (true: free courses, units and fit only; the advisor note's other-reading number is left out)}  (GET with the same names as query parameters also works)."""
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import glob, hashlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import ROOT, run_plan
# a fingerprint of the planning data (the catalogue text files are left out: they are not deployed), so a plan_ref made before a data change is refused
DATA_VERSION = hashlib.sha256(b"".join(open(f, "rb").read() for f in sorted(glob.glob(os.path.join(ROOT, "data/**/*.*"), recursive=True)) if "catalogue-2026-27." not in f)).hexdigest()[:8]


def _bool(v, default):
    if v is None: return default
    return v if isinstance(v, bool) else str(v).lower() in ("1", "true", "yes")


class handler(BaseHTTPRequestHandler):
    def _send(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("content-type", "application/json")
        self.send_header("cache-control", "public, s-maxage=3600")
        self.end_headers()
        self.wfile.write(data)

    def _run(self, p):
        status, body = run_plan(p.get("major"), p.get("track"), p.get("math") or "basic",
                                _bool(p.get("major_knowledge_overlap"), True), _bool(p.get("multi_knowledge"), False),
                                2026 if p.get("entry_year") in (None, "") else p["entry_year"], _bool(p.get("schedule"), True), p.get("hs_language"), p.get("minors"), p.get("certificate"),
                                p.get("completed"), p.get("transfer_units") or 0, p.get("next_year"), p.get("next_term"),
                                hanover_start=p.get("hanover_start"), hanover_start_term=p.get("hanover_start_term") or "Fall", transfer_core=p.get("transfer_core"), transfer_courses=p.get("transfer_courses"),
                                major2=p.get("major2"), track2=p.get("track2"), language=p.get("language"), language_year=p.get("language_year"),
                                study_abroad_term=p.get("study_abroad_term"), early_graduation=_bool(p.get("early_graduation"), False), half_at_hanover=_bool(p.get("half_at_hanover"), False),
                                strategy=p.get("strategy") or "balanced", move_course=p.get("move_course"), move_term=p.get("move_term"),
                                replace_course=p.get("replace_course"), with_course=p.get("with_course"), edits=p.get("edits"),
                                current_schedule=p.get("current_schedule"), avoid_schedules=p.get("avoid_schedules"), same_courses=_bool(p.get("same_courses"), False), keep_open=p.get("keep_open"),
                                _inner=_bool(p.get("numbers_only"), False) and _bool(p.get("major_knowledge_overlap"), True))  # numbers_only (rankings): skip the cautious-reading run that only words an advisor note
        if status == 200: body["data_version"] = DATA_VERSION
        self._send(status, body)

    def do_GET(self):
        qs = parse_qs(urlparse(self.path).query)
        q = {k: v[0] for k, v in qs.items()}
        if "minors" in qs: q["minors"] = [m for v in qs["minors"] for m in v.split(",") if m]
        self._run(q)

    def do_POST(self):
        try:
            n = int(self.headers.get("content-length") or 0)
            p = json.loads(self.rfile.read(n) or b"{}")
            if not isinstance(p, dict): raise ValueError
        except ValueError:
            return self._send(400, {"error": "Send a JSON object."})
        self._run(p)
