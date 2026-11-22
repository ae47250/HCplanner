"""GET /api/majors : every major, its versions (tracks), and whether all its requirement lines are modelled."""
from http.server import BaseHTTPRequestHandler
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import list_majors


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        data = json.dumps({"majors": list_majors()}).encode()
        self.send_response(200)
        self.send_header("content-type", "application/json")
        self.send_header("cache-control", "public, s-maxage=3600")
        self.end_headers()
        self.wfile.write(data)
