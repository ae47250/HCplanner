"""GET /api/catalogue?q=<a student's question>
Searches the 2026-27 catalogue (data/2026-27/catalogue-2026-27.json) for the question's words and returns the best few passages,
each a paragraph or a numbered rule, with its PDF page. Ranking: BM25 over the question's words (common words ignored, a student's
word also matched by the catalogue's word for it), with the calendar, academic-regulation, off-campus and fee pages favoured, since
rule questions are answered there. A question whose words the best passage barely covers gets "no clear rule" instead of guesses."""
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json, math, os, re
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULE_PAGES = set(range(1, 5)) | set(range(7, 22)) | {26} | set(range(183, 190)) | set(range(207, 211))  # calendar, regulations, records, off-campus, fees
STOP = set("a an and are as at be by can could do does for from how i if in into is it its may me might my of on or so than that the "
           "their them there these they this to was what when where which who why will with would you your about any many get rule rules "
           "take need have has make happen happens there college student students much".split())
# a student's word -> the catalogue's words for it (general pairs, not tuned to one question)
ALSO = {"overload": "excess additional", "much": "tuition charged rate", "deadline": "last week", "cost": "tuition charged rate", "price": "tuition charged rate",
        "pay": "tuition charged", "credits": "units unit", "credit": "unit units", "hours": "units", "class": "course", "classes": "courses",
        "drop": "add", "quit": "withdraw withdrawal", "fail": "repeat", "failed": "repeat", "retake": "repeat repeating", "summer": "transfer approval",
        "abroad": "off-campus", "gpa": "grade point average", "ap": "advanced placement", "years": "four", "dropped": "add", "take": "taken", "taking": "taken",
        "required": "must", "require": "must", "limit": "maximum most load", "max": "maximum most load",
        "exam": "examination", "exams": "examination", "final": "examination", "cheating": "dishonesty plagiarism", "cheat": "dishonesty plagiarism"}
PHRASES = {"may term": "spring term", "another college": "transfer credit", "other college": "transfer credit", "credit hours": "units"}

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
    s = s.lower()
    for a, b in PHRASES.items(): s = s.replace(a, b)
    ws = list(dict.fromkeys(re.findall(r"[a-z0-9]+", s)))
    # a common word drops out, unless it stands for a catalogue word ("much" -> tuition, "take" -> taken)
    return [{stem(x) for x in ([] if w in STOP else [w]) + ALSO.get(w, "").split()} for w in ws if (w not in STOP or w in ALSO) and len(w) > 1]

def name(text):
    """A passage's own name: its words up to the first full stop when that is short ("3. Pass-fail option."), else its first three words."""
    t = re.sub(r"^(?:\d{1,2}|[A-Ha-h])\. ", "", text).lower()
    first = t.split(". ")[0]
    return first if len(first.split()) <= 8 else " ".join(t.split()[:3])

def passages():
    out, section = [], ""
    for p in json.load(open(os.path.join(ROOT, "data/2026-27/catalogue-2026-27.json")))["pages"]:
        head = ""
        for block in re.split(r"\n\s*\n|\n(?=\s*(?:\d{1,2}|[A-H])\.\s+[A-Z])", p["raw_text"]):  # a paragraph or one numbered rule
            text = (head + " " + re.sub(r"\s+", " ", block)).strip()
            if len(text) <= 60: head = text; continue  # a short heading stays with the paragraph below it
            head = ""
            item = re.match(r"(?:\d{1,2}|[a-h])\. ", text)
            if not item: section = text[:200]  # a numbered rule is also found by the words of the lead-in above its list
            words = [stem(w) for w in re.findall(r"[a-z0-9]+|\$", (((section + " ") if item else "") + text).lower())]
            title = re.findall(r"[a-z0-9]+", (name(section) + " " if item else "") + name(text))  # the rule's own name and its list's heading
            out.append({"page": p["pdf_page"], "text": text, "words": Counter(words), "length": len(words), "title": {stem(w) for w in title}})
    return out

PASSAGES = passages()
DF, AVG = {}, sum(x["length"] for x in PASSAGES) / len(PASSAGES)
for x in PASSAGES:
    for w in x["words"]: DF[w] = DF.get(w, 0) + 1

def search(q, limit=1900):
    want = concepts(q or "")
    if not want: return {"error": "Ask a question in words, such as \"Can I take a course pass/fail?\"."}
    # BM25 (Robertson and Zaragoza 2009): sum over query words of idf(w) * tf*(k1+1) / (tf + k1*(1 - b + b*len/avglen)),
    # idf(w) = ln((N - df + 0.5) / (df + 0.5) + 1), k1 = 1.2, b = 0.75. Each question word counts once, by its best catalogue form,
    # plus idf(w) once more when it is in the rule's name (a title field, as in BM25F).
    N, k1, b = len(PASSAGES), 1.2, 0.75
    idf = lambda w: math.log((N - DF[w] + 0.5) / (DF[w] + 0.5) + 1)
    def bm25(x):
        norm = k1 * (1 - b + b * x["length"] / AVG)
        return sum(max([idf(w) * (x["words"][w] * (k1 + 1) / (x["words"][w] + norm) + (w in x["title"])) for w in c if w in x["words"]], default=0) for c in want)
    scored = [(s * (1.5 if x["page"] in RULE_PAGES else 1), x) for x in PASSAGES for s in [bm25(x)] if s]
    scored.sort(key=lambda t: -t[0])
    best = scored[0][0] if scored else 0
    # weak match: the best passage covers less than a third of the question's word weight
    weight = sum(max([idf(w) for w in c if w in DF], default=0) for c in want)
    if not scored or sum(max([idf(w) for w in c if w in scored[0][1]["words"]], default=0) for c in want) < weight / 3: scored = []
    # the chat reply (route.js search_catalogue) is its heading plus "(PDF page N) passage" blocks; all of it stays within the limit
    found, used = [], len(f'2026-27 Academic Catalog passages for "{q[:120]}":\n\n')
    for s, x in scored[:8]:
        if s < best * 0.5 or used > limit - 150: break
        same = next((f for f in found if f["text"][:40] == x["text"][:40]), None)
        if same:  # the same line for another term (calendar deadlines): one passage
            cut = os.path.commonprefix([same["text"], x["text"]]).rfind(" ")
            more = f" | {x['text'][cut + 1:]} (p.{x['page']})"
            if used + len(more) <= limit: same["text"] += more; used += len(more)
            continue
        room = min(limit - used - 24, 1000 if not found else 450)  # the best passage nearly whole, the others shortened so more fit
        text = x["text"] if len(x["text"]) <= room else x["text"][:room].rsplit(" ", 1)[0] + " ..."
        found.append({"page": x["page"], "text": text}); used += len(text) + len(f"(PDF page {x['page']}) \n\n")
    if not found: return {"question": q, "passages": [], "note": "No clear rule found in the 2026-27 catalogue for this question. Ask the Registrar (registrar@hanover.edu)."}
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
