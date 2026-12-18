"""GET /api/catalogue?q=<a student's question>   or   GET /api/catalogue?page=<PDF page>
Searches the 2026-27 catalogue (data/2026-27/catalogue-2026-27.json) for the question's words and returns the best passage (a
paragraph or a numbered rule) with its PDF page, plus up to 5 more matching headings with their pages; ?page= returns one page's text. Ranking: BM25 over the question's words (common words ignored, a student's
word also matched by the catalogue's word for it), with the calendar, academic-regulation, off-campus and fee pages favoured, since
rule questions are answered there. A question whose words the best passage barely covers gets only the headings, marked as no clear answer."""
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

def label(text, short=12):
    """A heading to list: the rule's number and its words up to the first full stop when that is short, else its first ten words
    ("" when short is smaller and the first sentence is longer, as for a list's lead-in paragraph)."""
    num, rest = re.match(r"((?:\d{1,2}|[A-Ha-h])\. )?(.*)", text).groups()
    first = re.sub(r" \d{1,2}$", "", rest.split(". ")[0])  # "B. Academic Probation and Dismissal 1. Term GPA" -> its heading
    if len(first.split()) > short: return "" if short < 12 else (num or "") + " ".join(rest.split()[:10]) + " ..."
    return (num or "") + first

PAGES = json.load(open(os.path.join(ROOT, "data/2026-27/catalogue-2026-27.json")))["pages"]
SPLIT = r"\n\s*\n|\n(?=\s*(?:\d{1,2}|[A-H])\.\s+[A-Z])"  # a paragraph or one numbered rule
def page_blocks():
    """Each page's blocks. A page that ends inside a sentence (its last line runs to the margin with no full stop) passes the
    next page's first block back to that sentence, so the fragment ("Registrar.") is not read as the heading of the next rule.
    Not joined: a next block that is a numbered rule or a course entry (unless a list of codes runs on after a comma), a fee row
    ending in a dollar amount, a staff line ("Title: Name") followed by a capital. Returns the blocks and the indexes of the pages
    whose last block runs on to the next page."""
    pages, joined = [[b for b in re.split(SPLIT, p["raw_text"]) if b.strip()] for p in PAGES], set()
    for i, (prev, nxt) in enumerate(zip(pages, pages[1:])):
        last = prev[-1].rstrip() if prev else ""
        line = last.split("\n")[-1]
        if (nxt and len(line.strip()) >= 76 and not re.search(r"[.?!:;]$|\$[\d,.]+$", last)  # a full prose line, not a sentence end or a fee row
                and not re.match(r"\s*(?:\d{1,2}|[A-H])\.\s", nxt[0])  # nor a numbered rule next
                and not (re.match(r"\s*[A-Z]{2,4} \d{3}", nxt[0]) and not last.endswith(","))  # nor a course entry next
                and not (":" in line and re.search(r"\b[A-Z]\S*$", last) and re.match(r"\s*[A-Z]", nxt[0]))):  # nor a staff line and a capital next
            prev[-1] = last + " " + nxt.pop(0); joined.add(i)
    return pages, joined
def passages():
    out, section = [], ""
    pages, joined = page_blocks()
    for i, (p, blocks) in enumerate(zip(PAGES, pages)):
        head = ""
        for j, block in enumerate(blocks):
            text = (head + " " + re.sub(r"\s+", " ", block)).strip()
            if len(text) <= 60: head = text; continue  # a short heading stays with the paragraph below it
            head = ""
            item = re.match(r"(?:\d{1,2}|[a-h])\. ", text)
            if not item: section = text[:200]  # a numbered rule is also found by the words of the lead-in above its list
            words = [stem(w) for w in re.findall(r"[a-z0-9]+|\$", (((section + " ") if item else "") + text).lower())]
            title = re.findall(r"[a-z0-9]+", (name(section) + " " if item else "") + name(text))  # the rule's own name and its list's heading
            out.append({"page": p["pdf_page"], "end": p["pdf_page"] + (i in joined and j == len(blocks) - 1), "text": text, "words": Counter(words), "length": len(words), "title": {stem(w) for w in title},
                        "heading": ((label(section, 8) + ": ") if item and label(section, 8) else "") + label(text)})
    return out

PASSAGES = passages()
DF, AVG = {}, sum(x["length"] for x in PASSAGES) / len(PASSAGES)
for x in PASSAGES:
    for w in x["words"]: DF[w] = DF.get(w, 0) + 1

span = lambda x: set(range(x["page"], x["end"] + 1))  # the PDF pages a passage runs over (two when it crosses a page break)
cite = lambda x: f"pp. {x['page']}-{x['end']}" if x["end"] > x["page"] else f"p. {x['page']}"
def search(q):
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
    scored = [(s * (1.5 if RULE_PAGES & span(x) else 1), x) for x in PASSAGES for s in [bm25(x)] if s]
    scored.sort(key=lambda t: -t[0])
    if not scored: return {"question": q, "passages": [], "headings": [], "note": "No passage in the 2026-27 catalogue shares a word with this question. Ask the Registrar (registrar@hanover.edu)."}
    # clear match: the best passage covers at least a third of the question's word weight; otherwise only the headings are given
    weight = sum(max([idf(w) for w in c if w in DF], default=0) for c in want)
    clear = sum(max([idf(w) for w in c if w in scored[0][1]["words"]], default=0) for c in want) >= weight / 3
    best = scored[0][1]
    passage = [{"page": best["page"], "cite": cite(best), "text": best["text"] if len(best["text"]) <= 1000 else best["text"][:1000].rsplit(" ", 1)[0] + " ..."}] if clear else []
    headings, pages = [], span(best) if clear else set()
    for _, x in scored:  # the next best passages, one per page or page span, so a model can read the page that holds the rule
        if len(headings) == (5 if clear else 6): break
        if not span(x) <= pages: pages |= span(x); headings.append({"page": x["page"], "cite": cite(x), "heading": x["heading"][:110]})
    out = {"question": q, "passages": passage, "headings": headings, "catalogue": "Hanover College Academic Catalog 2026-27"}
    if not clear: out["note"] = "No passage clearly answers this question; these sections share some of its words."
    return out

def page_text(n):
    """One PDF page of the catalogue, or two in a row ("183-184", as search_catalogue cites a passage that runs over a page
    break), its layout spaces collapsed."""
    m = re.fullmatch(r"(\d{1,3})(?: ?[-–] ?(\d{1,3}))?", str(n).strip())
    if not m or not 1 <= int(m[1]) <= len(PAGES):
        return {"error": f"Page {n} is not in the 2026-27 catalogue. Give a PDF page from 1 to {len(PAGES)}."}
    a, b = int(m[1]), int(m[2] or m[1])
    if b not in (a, a + 1) or b > len(PAGES):
        return {"error": f"Pages {n} are not two pages in a row of the 2026-27 catalogue. Give one page, or two in a row such as 183-184."}
    one = lambda p: "\n".join(re.sub(r"[ \t]+", " ", l).strip() for l in p["raw_text"].split("\n")).strip()
    return {"page": a, "end": b, "text": one(PAGES[a - 1]) if a == b else f"PDF page {a}:\n{one(PAGES[a - 1])}\n\nPDF page {b}:\n{one(PAGES[b - 1])}"}

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        q = parse_qs(urlparse(self.path).query)
        body = page_text(q["page"][0]) if "page" in q else search(q.get("q", [""])[0])
        data = json.dumps(body).encode()
        self.send_response(400 if "error" in body else 200)
        self.send_header("content-type", "application/json")
        self.send_header("cache-control", "public, s-maxage=3600")
        self.end_headers()
        self.wfile.write(data)
