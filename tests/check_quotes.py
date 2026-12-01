"""Check that every quoted catalogue passage appears, word for word, on the catalogue page it cites.

What it reads
  - HCplanner data (data/2026-27/**/*.json): every text that names a catalogue page ("p.93", "pp.92-93") and holds a
    quotation in double quotes (straight or curly).
  - HC-PF program cards (optional first argument: the cards folder): "[catalogue]" and "Totals:" lines that cite
    "catalogue p.N" (other card lines quote students or misconceptions, not the catalogue).
How it judges (written before the first run)
  - The quote and the page text are compared after joining lines, undoing end-of-line hyphenation, folding curly quotes
    and dashes, and ignoring case and runs of spaces. "..." in a quote splits it into parts that must each be found.
  - FOUND: on a cited page. FOUND ELSEWHERE: not on a cited page but on another page (wrong page number).
    NOT FOUND: on no page (misquoted or paraphrased inside quotation marks).
  - Quotes under 4 words are skipped (too short to tie to one page). A quote that is a course code list is skipped.
  The test fails if any quote in HCplanner's own data is FOUND ELSEWHERE or NOT FOUND, unless
  data/2026-27/quote-notes.json explains it. Card findings are reported (results/quote-check-cards.md), not failed on:
  cards belong to HC-PF, and many card lines put a misconception in quotation marks next to the catalogue page that
  answers it, which only a person can tell apart from a misquote.
Usage: python3 tests/check_quotes.py [HC-PF cards folder]          writes results/quote-check.json
"""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace("–", "-").replace("—", "-").replace(" ", " ")
    s = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", s)          # end-of-line hyphenation
    s = re.sub(r"\s+", " ", s).strip().lower()
    return s

# Prefer the block-structured catalogue (same PDF, sha 2dbd9518...; paragraphs re-joined with real hyphens kept, each
# block with an id and position), checked word-for-word against the pdftotext copy on Dec 1 2026 (only differences:
# line-break hyphens the plain text loses). Fall back to the plain text.
_J = "data/2026-27/catalogue-2026-27.json"
if os.path.exists(_J):
    _cat = json.load(open(_J))
    BLOCKS = {pg["pdf_page"]: [(b["id"], norm(b.get("text") or " | ".join(b.get("cells") or []))) for b in pg["blocks"]] for pg in _cat["pages"]}
    PAGE = {n: " ".join(t for _, t in bl) for n, bl in BLOCKS.items()}
else:
    pages = open("data/2026-27/catalogue-2026-27.txt").read().split("\f")
    PAGE = {i + 1: norm(p) for i, p in enumerate(pages)}
    BLOCKS = {}
# a hyphenated word broken across a line ("cross-\ncultural", "300-\nlevel") loses its hyphen in norm(), so compare
# without hyphens too; a passage that runs onto the next page counts for the page it starts on
NOHY = {i: re.sub(r"-\s?", "", t + " " + PAGE.get(i + 1, "")[:400]) for i, t in PAGE.items()}

def find(part):
    p = norm(part)
    ph = re.sub(r"-\s?", "", p)
    return [n for n in PAGE if p in PAGE[n] or ph in NOHY[n]]

def cited_pages(text):
    out = set()
    for m in re.finditer(r"pp?\.\s*(\d+(?:\s*[-–]\s*\d+)?(?:\s*(?:,|and)\s*\d+(?:\s*[-–]\s*\d+)?)*)", text):
        for a, b in re.findall(r"(\d+)(?:\s*[-–]\s*(\d+))?", m.group(1)):
            out.update(range(int(a), int(b or a) + 1))
    return out

QUOTE = re.compile(r"[\"\u201c]([^\"\u201c\u201d]{3,}?)[\"\u201d]|(?<![\w])'([^']{3,}?)'(?![\w])")

def quotes_in(text):
    for a, b in QUOTE.findall(text):
        q = (a or b).strip(" .,;:")
        if len(q.split()) < 4: continue
        if re.fullmatch(r"[A-Z]{2,4} ?\d{3}[\w ,;/or]*", q): continue
        yield q

def check(src, text, rows):
    cps = cited_pages(text)
    if not cps: return
    for q in quotes_in(text):
        parts = [x for x in re.split(r"\s*(?:\.\.\.|…)\s*", q) if len(x.split()) >= 2] or [q]
        hits = [set(find(x)) for x in parts]
        common = set.intersection(*hits) if hits else set()
        anywhere = set.union(*hits) if hits else set()
        if common & cps: st = "FOUND"
        elif all(h & cps for h in hits): st = "FOUND"            # parts on different cited pages
        elif anywhere: st = "FOUND ELSEWHERE"
        else: st = "NOT FOUND"
        blk = [bid for n in sorted(common & cps or anywhere) for bid, t in BLOCKS.get(n, []) if norm(parts[0]) in t][:3]
        rows.append({"source": src, "quote": q, "cited": sorted(cps), "status": st, "found_on": sorted(anywhere), "blocks": blk})

def walk(obj, path, rows, src):
    if isinstance(obj, dict):
        for k, v in obj.items(): walk(v, f"{path}.{k}", rows, src)
    elif isinstance(obj, list):
        for i, v in enumerate(obj): walk(v, f"{path}[{i}]", rows, src)
    elif isinstance(obj, str):
        check(f"{src}{path}", obj, rows)

rows = []
for f in sorted(glob.glob("data/2026-27/**/*.json", recursive=True)):
    if os.path.basename(f) in ("catalogue-courses.json", "printed-codes.json", "quote-notes.json"): continue
    walk(json.load(open(f)), "", rows, f)
if len(sys.argv) > 1:
    for f in sorted(glob.glob(os.path.join(sys.argv[1], "*.md"))):
        for i, ln in enumerate(open(f).read().split("\n"), 1):
            # only lines that present catalogue wording: "[catalogue]" facts and "Totals:" lines (other card lines put
            # student phrasings and misconceptions in quotation marks, which are not catalogue quotes)
            if re.search(r"catalogue,? pp?\.", ln) and re.search(r"\[catalogue\]|Totals: ", ln): check(f"cards/{os.path.basename(f)}:{i}", re.sub(r"\s*<!--.*?-->", "", ln), rows)  # not the machine marker

# one row per (source, quote)
seen, uniq = set(), []
for r in rows:
    k = (r["source"], r["quote"])
    if k not in seen: seen.add(k); uniq.append(r)
notes = json.load(open("data/2026-27/quote-notes.json")) if os.path.exists("data/2026-27/quote-notes.json") else {}
os.makedirs("results", exist_ok=True)
json.dump(uniq, open("results/quote-check.json", "w"), indent=1)
bad = [r for r in uniq if r["status"] != "FOUND" and r["quote"] not in notes and not r["source"].startswith("cards/")]
cards = [r for r in uniq if r["status"] != "FOUND" and r["source"].startswith("cards/")]
with open("results/quote-check-cards.md", "w") as fh:
    fh.write("# HC-PF card quotes not found on the cited catalogue page\n\nWritten by tests/check_quotes.py. FOUND ELSEWHERE = right words, wrong page. NOT FOUND = words not in the catalogue (a misquote, or a misconception quoted on purpose).\n\n")
    for r in cards: fh.write(f"- {r['status']}: `{r['source'][6:]}` cites p.{r['cited']}, found on {r['found_on'] or '-'}: \"{r['quote'][:200]}\"\n")
from collections import Counter
print(len(uniq), "quotes checked:", dict(Counter(r["status"] for r in uniq)))
print(f"HC-PF cards: {len(cards)} quotes not on the cited page (listed in results/quote-check-cards.md)")
for r in bad:
    print(f"  {r['status']}: {r['source'][:70]}  cited p.{r['cited']}  found on {r['found_on'] or '-'}\n      \"{r['quote'][:150]}\"")
print("RESULT:", "PASS" if not bad else f"FAIL ({len(bad)})")
sys.exit(1 if bad else 0)
