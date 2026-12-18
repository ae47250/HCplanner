"""GET /api/majors : every major, its versions (tracks), and whether all its requirement lines are modelled; every minor and certificate.
GET /api/majors?resolve={"major": "Psychology (BS)", "minors": ["Statistics"], ...} : each program name turned into its id by
resolve_program (major and major2 take majors, minors take minors, keep_open either), or the reason it matches none."""
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import list_majors, list_minors, list_certificates, resolve_program

WANT = {"major": "major", "major2": "major", "minors": "minor", "keep_open": None}


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try: ask = json.loads(parse_qs(urlparse(self.path).query).get("resolve", ["{}"])[0])
        except ValueError: ask = None
        if not isinstance(ask, dict): ask = {}
        body = {"resolved": {k: [resolve_program(x, WANT[k]) for x in v] if isinstance(v, list) else resolve_program(v, WANT[k]) for k, v in ask.items() if k in WANT}} if ask \
            else {"majors": list_majors(), "minors": list_minors(), "certificates": list_certificates()}
        data = json.dumps(body).encode()
        self.send_response(200)
        self.send_header("content-type", "application/json")
        self.send_header("cache-control", "public, s-maxage=3600")
        self.end_headers()
        self.wfile.write(data)
