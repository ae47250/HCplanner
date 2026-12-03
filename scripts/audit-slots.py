"""Audit every program's requirement slots against its program card and the 2026-27 catalogue (JSON, which mirrors the PDF page by
page). Written Dec 2 2026 after a blind review found requirement lists that were narrower than the catalogue (Psychology BIO cognate).

For each major (data/2026-27/majors*/), minor and certificate:
  1. CARD    the program card (hc-pf/data/hanover-source/cards/<id>.md, section 3) lists each requirement group with an id.
             Every card group must be a slot (same id), with the same courses and the same "choose N".
  2. QUOTE   the card's catalogue quotes (section 1 summary; the minor file's "quote") must appear word for word in the catalogue
             JSON on the cited PDF page. A quote not found there is reported.
  3. CODES   every course named in the confirmed catalogue requirement text must be in some slot, and every slot course must be
             named in that text (cross-listed twins and course codes the card adds from other catalogue pages are listed for review).
  4. OPEN    catalogue wording that a fixed course list cannot hold ("or some other", "or equivalent", "approved by", "any ...
             course") and the file's own "unparsed"/"approximations" entries are listed: each needs a human decision.
Output: results/slot-audit.md (one section per program) and a summary line. Read-only on the data.
"""
import json, glob, os, re, sys, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/hc-pf/data/hanover-source/cards"
D = os.path.join(ROOT, "data/2026-27")
CAT = json.load(open(os.path.join(D, "catalogue-2026-27.json")))
PAGES = {p["pdf_page"]: " ".join(b.get("text", "") for b in p["blocks"]) for p in CAT["pages"]}
COURSES = json.load(open(os.path.join(D, "catalogue-courses.json")))
CROSS = [set(x["courses"]) for x in json.load(open(os.path.join(D, "cross-listed.json")))]
ADD = json.load(open(os.path.join(D, "major-additions.json")))  # hand additions the planner merges in (engine/optimize.py)

def norm(s):
    s = unicodedata.normalize("NFKC", s).replace("–", "-").replace("—", "-").replace("’", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"\s+", " ", s).strip().lower()
    return re.sub(r"(\w)- (\w)", r"\1-\2", s)  # a word split at a line break ("300- level")
NPAGES = {k: norm(v) for k, v in PAGES.items()}

def find_quote(q, pages):
    """PDF pages (from the cited ones first, then all) where the quote appears; tolerant of whitespace and dash style only."""
    nq = norm(q)
    if len(nq) < 12: return None
    for p in list(pages) + sorted(NPAGES):
        if nq in NPAGES.get(p, ""): return p
    # a quote may run across a page break
    for p in sorted(NPAGES):
        if nq in NPAGES[p] + " " + NPAGES.get(p + 1, ""): return p
    return None

def codes_in(text, default):
    """Course codes in catalogue prose: 'PSY 162', and bare '162' meaning the last department named in the same ';' clause
    (else the program's own department). Numbers followed by 'level' or part of a unit count are skipped."""
    out = set()
    for clause in re.split(r"[;:]", text):
        pref = default
        for m in re.finditer(r"\b([A-Z]{2,4})\s?(\d{3})(L?)\b|\b(\d{3})\b(?![-\s]?level)(?!\.\d)", clause):
            if m.group(1):
                if m.group(1) in ("PDF", "THE", "AND"): continue
                pref = m.group(1); out.add(f"{pref} {m.group(2)}")
            elif pref and not re.search(r"\d\.\d*$", clause[:m.start(4)]):
                out.add(f"{pref} {m.group(4)}")
    return {c for c in out if c in COURSES}

OPEN = re.compile(r"or (some|any) other[^.;]*|or equivalent[^.;]*|approved by[^.;]*|with (the )?(consent|approval|permission)[^.;]*|any (other )?(\w+ )?\d{3}[- ]level[^.;]*|any (other )?(two|three|four|five|one)?\s?[A-Z]{2,4} courses?[^.;]*|may (instead|substitute|replace)[^.;]*", re.I)

def card_groups(cid):
    path = os.path.join(CARDS, f"{cid}.md")
    if not os.path.exists(path): return None, [], []
    txt = open(path).read()
    sec3 = txt.split("## 3. Requirements", 1)[1].split("\n## 4.", 1)[0] if "## 3. Requirements" in txt else ""
    groups = []
    for line in sec3.split("\n"):
        m = re.search(r'<!-- HC-PF:(\{.*\}) -->', line)
        if not m: continue
        meta = json.loads(m.group(1)).get("requirement")
        if not meta: continue
        body = line[:m.start()]
        label = re.sub(r"^- \[[^\]]+\]\s*", "", body).split(":", 1)[0]
        n = re.search(r"\(choose (\d+)\)", label)
        groups.append({"id": meta["groupId"], "type": meta.get("type"), "tracks": meta.get("tracks"), "label": label.strip(),
                       "codes": set(re.findall(r"\b[A-Z]{2,4} \d{3}\b", body.split("(source:")[0])), "n": int(n.group(1)) if n else None,
                       "note": (re.search(r"Note: (.*?)(\(source:|$)", body) or [None, ""])[1].strip(),
                       "pages": [int(x) for x in re.findall(r"(?:p\.|pp\.)\s?(\d+)", body)]})
    summ = next((l for l in txt.split("\n") if "Summary: Catalogue" in l), "")
    quotes = re.findall(r'"([^"]{12,})"', summ)
    gaps = [l for l in txt.split("\n") if (l.startswith("- [gap in the source]") or l.startswith("- [sources disagree]"))
            and re.search(r"\b[A-Z]{2,4} \d{3}\b|count|elective|requir|cognate|major line|minor line|choose|any other", l)
            and not re.search(r"Faculty|faculty line|profile page|Scorecard|outcomes page|salary|earnings|Professor of", l)]
    return groups, quotes, gaps

def slot_list(prog):
    out = []
    for s in prog.get("slots") or prog.get("common") or []: out.append(("all", s))
    for tr, ss in (prog.get("tracks") or {}).items():
        for s in ss: out.append((tr, s))
    return out

def slot_codes(s):
    c = set(s.get("courses") or [])
    for g in s.get("groups") or []:  # choose_group: groups -> terms -> courses
        for term in g: c |= set(term)
    for o in s.get("options") or []: c |= set(o.get("courses") or []) if isinstance(o, dict) else set()
    return c

GENERIC = re.compile(r"directed study|internship|special topics|senior thesis|independent study|research|practicum|student teaching|tutorial", re.I)  # "topics in" removed Dec 2 2026: CLA 224, 345, 353, CS 320, HIS 353 are regular courses
NOMAJOR = set(json.load(open(os.path.join(D, "not-for-major.json"))))
def unit_of(c):
    m = re.search(r"(\d?\.\d+|\d) units?\.?\s*$", (COURSES.get(c) or {}).get("text", "") or "")
    return float(m.group(1)) if m else 1.0
def lvl(c): return int(c.split()[1][0]) * 100

def can_fill(c, slots):
    """Could some slot count course c (a listed course, or a department pool that would admit it, as engine/optimize.py builds pools)?"""
    named = {x for _, s in slots if not s.get("pool_only") for x in (s.get("courses") or [])}
    for _, s in slots:
        if c in slot_codes(s): return True
        ds = s.get("departments") or ([s["department"]] if s.get("department") else [])
        if c.split()[0] in ds and c not in s.get("exclude", []) and (s.get("include_named") or c not in named) and c not in NOMAJOR \
           and lvl(c) >= s.get("min_each_level", 0) and (s.get("only_level") is None or lvl(c) == s["only_level"]) \
           and not GENERIC.search((COURSES.get(c) or {}).get("title", "")):
            return True
    return False

EXCL_TRIGGER = re.compile(r"not includ|excluding|but not|except|not to include|not count|other than|not including", re.I)
def split_codes(text, default):
    """(named, excluded): codes in an exclusion phrase ("not including 115 and 116", "excluding 308, 309") are excluded."""
    named, excl = set(), set()
    for clause in re.split(r"[;]", text):
        m = EXCL_TRIGGER.search(clause)
        head, tail = (clause[:m.start()], clause[m.start():]) if m else (clause, "")
        pref = next((x.group(1) for x in re.finditer(r"\b([A-Z]{2,4})\s?\d{3}", head)), default) if not re.search(r"\b[A-Z]{2,4}\s?\d{3}", tail[:12]) else default
        named |= codes_in(head, default); excl |= codes_in(tail, re.findall(r"\b([A-Z]{2,4})\s?\d{3}", head)[-1] if re.findall(r"\b([A-Z]{2,4})\s?\d{3}", head) else default)
    return named - excl, excl

def twin(c): return next((g - {c} for g in CROSS if c in g), set())

def audit(path, kind):
    prog = json.load(open(path)); pid = prog["id"]
    rep = {"id": pid, "kind": kind, "issues": [], "open": [], "gaps": []}
    slots = slot_list(prog)
    add = ADD.get(pid, {}) if kind == "major" else {}
    covered = set(add.get("covers", []))
    for s_ in add.get("slots", []):  # hand-added slots, as the planner merges them
        slots.append(("hand", s_)); covered.add(s_.get("source", ""))
        if s_.get("replaces"): slots = [(t, x) for t, x in slots if x.get("id") != s_["replaces"] or t == "hand"]
    for ph in prog.get("placeholders", []) if kind != "major" else []: rep["open"].append(f"placeholder (unnamed course the plan counts): {ph.get('label', '')[:160]} ({ph.get('units')} units)")
    for ph in add.get("placeholders", []): covered.add(ph.get("covers") or ph.get("source", "")); rep["open"].append(f"placeholder (unnamed course the plan counts): {ph.get('label', '')[:160]} ({ph.get('units')} units)")
    prog = {**prog, "unparsed": [u for u in prog.get("unparsed") or [] if not (isinstance(u, dict) and u.get("groupId") in covered)]}
    allcodes = set().union(*[slot_codes(s) for _, s in slots]) if slots else set()
    dept = max(({c.split()[0] for c in allcodes} or {""}), key=lambda p: sum(1 for c in allcodes if c.startswith(p + " "))) if allcodes else ""
    groups, quotes, gaps = card_groups(pid)
    rep["gaps"] = gaps
    if kind != "major" and prog.get("quote"): quotes = [prog["quote"]]
    pages = [prog.get("page")] if prog.get("page") else []
    if groups:
        pages += sorted({p for g in groups for p in g["pages"]})
        by_id = {s.get("source"): (tr, s) for tr, s in slots}
        for g in groups:
            hit = by_id.get(g["id"])
            if not hit and g["id"] in covered: continue
            if not hit:
                if g["type"] not in ("total", "note"): rep["issues"].append(f"CARD GROUP MISSING FROM SLOTS: {g['id']} \"{g['label']}\" courses {sorted(g['codes'])}")
                continue
            tr, s = hit; sc = slot_codes(s)
            if g["codes"] and sc and g["codes"] != sc:
                rep["issues"].append(f"COURSES DIFFER card vs slot {g['id']}: only in card {sorted(g['codes'] - sc)}; only in slot {sorted(sc - g['codes'])}")
            if g["n"] and s.get("n") and g["n"] != s.get("n"): rep["issues"].append(f"COUNT DIFFERS {g['id']}: card choose {g['n']}, slot n={s.get('n')}")
            if g["note"]: rep["open"].append(f"card note on {g['id']}: {g['note'][:220]}")
    elif kind == "major":
        rep["issues"].append("NO PROGRAM CARD FOUND")
    # catalogue confirmation: the card's quotes, else the requirement paragraphs on the cited PDF pages (JSON blocks)
    if not quotes and pages:
        want_bs = pid.endswith("-bs"); want_ba = pid.endswith("-ba")
        for p in pages:
            for b in next((pg["blocks"] for pg in CAT["pages"] if pg["pdf_page"] == p), []):
                t = b.get("text", "")
                if not re.match(r"(Major|Minor|Cognate|Concentration|Track|Required|Core Engineering)", t): continue
                if kind == "major" and t.startswith("Minor"): continue
                if kind == "minor" and t.startswith("Major"): continue
                if want_ba and re.search(r"Bachelor of Science|\bB\.S\.", t[:80]): continue
                if want_bs and re.search(r"Bachelor of Arts|\bB\.A\.", t[:80]): continue
                quotes.append(t)
    text = ""
    for q in quotes:
        p = find_quote(q, pages)
        if p is None: rep["issues"].append(f"QUOTE NOT FOUND IN CATALOGUE JSON: \"{q[:120]}\"")
        else: text += " ; " + q; rep.setdefault("pages", set()).add(p)
    if text:
        cat_codes, cat_excl = split_codes(text, dept)
        miss = sorted(c for c in cat_codes if not can_fill(c, slots) and not any(can_fill(t, slots) for t in twin(c)))
        leak = sorted(c for c in cat_excl if can_fill(c, slots) and c not in set().union(*[set(s_.get("courses") or []) for _, s_ in slots]))
        extra = sorted(c for c in allcodes - cat_codes - cat_excl if not (twin(c) & cat_codes))
        if miss: rep["issues"].append(f"NAMED IN CATALOGUE TEXT, IN NO SLOT: {miss}")
        if leak: rep["issues"].append(f"CATALOGUE EXCLUDES IT, BUT A SLOT COULD COUNT IT: {leak}")
        if extra:
            cited = set(pages) | set(rep.get("pages", set())) | {int(x) for _, s_ in slots for x in re.findall(r"pp?\.\s?(\d+)", str(s_.get("source", "")))}
            for _, s_ in slots:  # "pp.163-166": every page in the range
                for a_, b_ in re.findall(r"pp\.\s?(\d+)-(\d+)", str(s_.get("source", ""))): cited |= set(range(int(a_), int(b_) + 1))
            cited |= {q + 1 for q in cited} | {q - 1 for q in cited}  # lists continue across a page
            # a course counts as found if its code, or its number under its department's own section heading, is on a cited page
            found = lambda c: any(re.search(rf"\b{c.split()[0]}\s?{c.split()[1]}\b|(?<![\d.])\b{c.split()[1]}\b", PAGES.get(q, "")) for q in cited)
            nf = [c for c in extra if not found(c) and not any(found(t) for t in twin(c))]
            if nf: rep["issues"].append(f"SLOT COURSE NOT ON ANY CITED CATALOGUE PAGE {sorted(cited)}: {nf}")
            rep["review"] = f"from lists beyond the main requirement sentence, found on the cited pages: {len(extra) - len(nf)} of {len(extra)}"
        for m in OPEN.finditer(text): rep["open"].append(f"catalogue wording: \"{m.group(0).strip()[:160]}\"")
    for u in prog.get("unparsed") or []: rep["open"].append(f"unparsed: {(u.get('groupId', '') + ': ' + u.get('text', '')) if isinstance(u, dict) else u}"[:240])
    for a in prog.get("approximations") or []: rep["open"].append(f"approximation: {(a.get('groupId', '') + ': ' + '; '.join(a.get('notes', []))) if isinstance(a, dict) else a}"[:240])
    return rep

def main():
    files = [(f, "major") for f in sorted(glob.glob(os.path.join(D, "majors-auto/*.json")))]
    hand = {os.path.basename(f): f for f in glob.glob(os.path.join(D, "majors/*.json"))}
    files = [(hand.get(os.path.basename(f), f), k) for f, k in files]
    files += [(f, "minor") for f in sorted(glob.glob(os.path.join(D, "minors/*.json")))]
    files += [(f, "certificate") for f in sorted(glob.glob(os.path.join(D, "certificates/*.json")))]
    reps = [audit(f, k) for f, k in files]
    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    with open(os.path.join(ROOT, "results/slot-audit.md"), "w") as out:
        for r in reps:
            out.write(f"\n## {r['id']} ({r['kind']}) PDF p.{sorted(r.get('pages', []))}\n")
            for i in r["issues"]: out.write(f"- ISSUE {i}\n")
            if r.get("review"): out.write(f"- REVIEW {r['review']}\n")
            for o in r["open"]: out.write(f"- OPEN {o}\n")
            for g in r["gaps"]: out.write(f"- CARD {g[:260]}\n")
    n_i = sum(len(r["issues"]) for r in reps); n_o = sum(len(r["open"]) for r in reps)
    print(f"{len(reps)} programs; {sum(1 for r in reps if r['issues'])} with issues ({n_i} issues); {sum(1 for r in reps if r.get('review'))} to review; {n_o} open-wording items; {sum(len(r['gaps']) for r in reps)} card gap/conflict notes")
    from collections import Counter
    print(Counter(i.split(":")[0].split(" card")[0].split(" {")[0][:40] for r in reps for i in r["issues"]))

if __name__ == "__main__":
    main()
