"""GET /api/catalogue?q=<a student's question>
Searches the 2026-27 catalogue (data/2026-27/catalogue-2026-27.json) for the question's words and returns the best few passages,
each a paragraph or a numbered rule, with its PDF page. Ranking: words shared with the question (common words ignored, rarer words
count more), with the calendar, academic-regulation, off-campus and fee pages favoured, since rule questions are answered there."""
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json, math, os, re
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULE_PAGES = set(range(1, 5)) | set(range(7, 22)) | {26} | set(range(183, 190)) | set(range(207, 211))  # calendar, regulations, records, off-campus, fees
STOP = set("a an and are as at be by can could do does for from how i if in into is it its may me might my of on or so than that the "
           "their them there these they this to was what when where which who why will with would you your about any many get rule rules".split())
# a student's word -> the catalogue's words for it
ALSO = {"overload": "excess additional", "much": "tuition charged rate", "deadline": "week", "cost": "tuition charged rate", "price": "tuition charged rate", "pay": "tuition charged",
        "drop": "withdraw withdrawal", "quit": "withdraw withdrawal", "retake": "repeat repeating", "abroad": "off-campus study", "gpa": "grade point average"}

def stem(w):
    """Crude English endings off, so repeat/repeating/repeated or withdraw/withdrawal match."""
    w = w[:-3] + "y" if w.endswith("ies") else w
    while True:
        cut = next((w[:-len(x)] for x in ("ing", "ed", "al", "ion") if w.endswith(x) and len(w) - len(x) >= 4), None)
        if cut is None: break
        w = cut
    if w.endswith("s") and not w.endswith("ss") and len(w) > 4: w = w[:-1]
    return w[:-1] if w.endswith("e") and len(w) > 4 else w
def concepts(s):
    """Each word of the question with the catalogue's words for it: [{stem, ...}, ...]; common words dropped."""
    ws = list(dict.fromkeys(re.findall(r"[a-z0-9]+", s.lower())))
    cost = [{"$"}] if set(ws) & {"much", "cost", "costs", "price", "pay", "fee", "fees", "charge"} else []  # a cost question wants a dollar figure
    return [{stem(x) for x in [w] + ALSO.get(w, "").split()} for w in ws if w not in STOP and len(w) > 1] + cost

def passages():
    out = []
    for p in json.load(open(os.path.join(ROOT, "data/2026-27/catalogue-2026-27.json")))["pages"]:
        for block in re.split(r"\n\s*\n|\n(?=\s*(?:\d{1,2}|[A-H])\.\s+[A-Z])", p["raw_text"]):  # a paragraph or one numbered rule
            text = re.sub(r"\s+", " ", block).strip()
            if len(text) > 40: out.append({"page": p["pdf_page"], "text": text, "words": Counter(stem(w) for w in re.findall(r"[a-z0-9]+|\$", text.lower()))})
    return out

PASSAGES = passages()
DF = {}
for x in PASSAGES:
    for w in x["words"]: DF[w] = DF.get(w, 0) + 1

def search(q, limit=1800):
    want = concepts(q or "")
    if not want: return {"error": "Ask a question in words, such as \"Can I take a course pass/fail?\"."}
    scored = []
    for x in PASSAGES:
        # each question word counts by its rarest catalogue form, a little more when the passage repeats it (BM25's word-count weight)
        s = sum(max([math.log(len(PASSAGES) / DF[w]) * 2.2 * x["words"][w] / (x["words"][w] + 1.2) for w in c if w in x["words"]], default=0) for c in want)
        if s: scored.append((s * (1.5 if x["page"] in RULE_PAGES else 1), x))
    scored.sort(key=lambda t: (-t[0], len(t[1]["text"])))
    best = scored[0][0] if scored else 0
    found, used = [], 0
    for s, x in scored[:8]:
        if s < best * 0.5 or used > limit - 150: break
        same = next((f for f in found if f["text"][:40] == x["text"][:40]), None)
        if same:  # the same line for another term (calendar deadlines): one passage
            cut = os.path.commonprefix([same["text"], x["text"]]).rfind(" ")
            same["text"] += f" | {x['text'][cut + 1:]} (p.{x['page']})"; used += len(x["text"]) - cut; continue
        room = min(limit - used, 1000 if not found else 450)  # the best passage nearly whole, the others shortened so more fit
        text = x["text"] if len(x["text"]) <= room else x["text"][:room].rsplit(" ", 1)[0] + " ..."
        found.append({"page": x["page"], "text": text}); used += len(text) + 30
    if not found: return {"question": q, "passages": [], "note": "No catalogue passage matches these words. The Registrar's Office can answer it."}
    return {"question": q, "passages": found, "catalogue": "Hanover College Academic Catalog 2026-27"}

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = search(parse_qs(urlparse(self.path).query).get("q", [""])[0])
        data = json.dumps(body).encode()
        self.send_response(400 if "error" in body else 200)
        self.send_header("content-type", "application/json")
        self.send_header("cache-control", "public, s-maxage=3600")
        self.end_headers()
        self.wfile.write(data)
