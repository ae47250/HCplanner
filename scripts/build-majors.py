"""Convert HC-PF program-card requirement lines (section 3) into HCplanner major specs.

Every requirement line is either MODELLED or listed under "unparsed" with a reason (never silently
dropped). A spec with unparsed lines gives an OVERESTIMATE of free courses (missing requirements add
units). "approximations" lists lines modelled loosely.
Usage: python3 build-majors.py <cards dir> <catalogue-courses.json> <printed-codes.json> <out dir>
"""
import re, sys, json, glob, os, collections, itertools
cards, courses_path, printed_path, outdir = sys.argv[1:5]
CAT = json.load(open(courses_path)); PRINTED = set(json.load(open(printed_path))); os.makedirs(outdir, exist_ok=True)
# hand corrections: each one names the card line it replaces (text must still start the same way) and cites why
OVERRIDES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(courses_path)), "slot-overrides.json")))
USED_OVERRIDES = set()
# version names that mislead when shown (data/2026-27/track-renames.json)
RENAMES = {k: v for k, v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(courses_path)), "track-renames.json"))).items() if not k.startswith("_")}
def label_of(txt):
    """Short readable name of a requirement line: the words before the first colon (or the start of the line)."""
    txt = re.sub(r"\((?:[^()]|\([^()]*\))*\)", lambda m: m[0] if re.fullmatch(r"\((?:choose|any) \d+\)", m[0]) else "", txt)
    head = txt.split(":", 1)[0] if ":" in txt[:160] else txt
    head = re.sub(r"\s+", " ", head).strip(" .")
    return head if len(head) <= 90 else head[:91].rsplit(" ", 1)[0].rstrip(",;") + "…"
NUM = {"nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8}
WORD_DEPT = {"history": "HIS", "economics": "ECO", "biology": "BIO", "psychology": "PSY", "communication": "COM", "english": "ENG",
    "sociology": "SOC", "political science": "PLS", "philosophy": "PHI", "mathematics": "MAT", "chemistry": "CHE", "physics": "PHY",
    "anthropology": "ANTH", "music": "MUS", "theatre": "THR", "spanish": "SPA", "french": "FRE", "german": "GER", "latin": "LAT",
    "greek": "GRE", "geology": "GEO", "computer science": "CS", "kinesiology": "KIP", "engineering": "ENGR", "business": "BUSN",
    "art history": "ARTH", "art and design": "ARTD", "education": "EDU", "religious": "THS", "theological": "THS", "biochemistry": "BCH", "classical": "CLA"}
code_re = re.compile(r"\b([A-Z]{2,4}) (\d{3}[A-Z]?)\b")
DEPTS = {c.split()[0] for c in PRINTED}

def expand_codes(text):
    """codes in order, expanding shorthand 'GER 457 or 471' / 'MAT 461, 471' to full codes."""
    out, cur = [], None
    for tok in re.finditer(r"\b([A-Z]{2,4}) (\d{3}[A-Z]?)\b|(?<=or )(\d{3})\b(?![- ]?(?:level|credit))|(?<=, )(\d{3})\b(?![- ]?(?:level|credit))|(?<=and )(\d{3})\b(?![- ]?(?:level|credit))|(?<=\+ )(\d{3})\b", text):
        if tok.group(1): cur = tok.group(1); out.append(f"{cur} {tok.group(2)}")
        else:
            n = next(g for g in tok.groups()[2:] if g)
            if cur: out.append(f"{cur} {n}")
    return out

def find_dept(text, primary):
    toks = [d for d in re.findall(r"\b([A-Z]{2,4})\b", text) if d in DEPTS]
    if toks: return list(dict.fromkeys(toks)), False
    low = text.lower()
    for w, d in sorted(WORD_DEPT.items(), key=lambda kv: -len(kv[0])):  # longest first: "biochemistry" before "chemistry"
        if re.search(r"\b" + re.escape(w), low): return [d], False
    return [primary], True

def parse_groups(body):
    groups = []
    for g in re.split(r";", body):
        terms = []
        for t in g.split("+"):
            t = t.strip(" .")
            alts = expand_codes(t)
            if not alts or re.search(r"\blevel\b|\b\d{2}x\b|two of", t, re.I): return None
            terms.append(alts)
        groups.append(terms)
    return groups

W = r"(one|two|three|four|five|six|\d)"
def _w(x): return NUM.get(x.lower()) or int(x)

def exclusions(low, default_dept):
    """'not including 115, 116, or 222' / 'but not 307, 308 or 380' / 'except PLS 160' -> full course codes."""
    out, rest = [], low
    for mm in re.finditer(r"(?:not including|excluding|but not|except)\s+((?:(?:[a-z]{2,4}\s+)?\d{3}[a-z]?[,\s]*(?:or\s+|and\s+)?)+)", low):
        d = default_dept
        for tok in re.finditer(r"(?:\b(?!or\b|and\b)([a-z]{2,4})\s+)?(\d{3}[a-z]?)", mm.group(1)):
            if tok.group(1): d = tok.group(1).upper()
            out.append(f"{d} {tok.group(2).upper()}")
        rest = rest.replace(mm.group(0), " ")
    return out, rest

def level_rules(low):
    """Read every level condition. Returns (rules, notes, residual); a leftover level word in residual means 'could not read'."""
    r, notes, rest = {}, [], low
    def cut(m):
        nonlocal rest; rest = rest.replace(m.group(0), " ", 1)
    m = re.search(r"none at the 100[- ]?level", rest)
    if m: r["max_100_level"] = 0; cut(m)
    m = re.search(r"(?:no more than|not more than|at most|only) " + W + r"\b[^.;]*?\b100[- ]?level(?: course)?(?: may count toward the major)?", rest)
    if m: r["max_100_level"] = _w(m.group(1)); cut(m)
    m = re.search(r"\b" + W + r" at the (\d)00[- ]?level(?! or)\s+and\s+" + W + r" at the (\d)00[- ]?level or (?:above|higher)", rest)
    if m:
        r.setdefault("min_at_exact_level", []).append({"level": int(m.group(2)) * 100, "n": _w(m.group(1))})
        r.setdefault("min_at_level", []).append({"level": int(m.group(4)) * 100, "n": _w(m.group(3))}); cut(m)
    for m in list(re.finditer(r"(?:at least )?" + W + r"(?: of which)?(?: (?:must|may|are) be)? at (?:or above )?(?:the )?(\d)00(?:/400)?(\+|[- ]?level)(?: or (?:above|higher))?", rest)):
        at_or_above = bool(re.search(r"or above|or higher|at or above|\+|/400", m.group(0)))
        key = "min_at_level" if at_or_above else "min_at_exact_level"  # "two at the 300 level" = courses numbered 300-399
        r.setdefault(key, []).append({"level": int(m.group(2)) * 100, "n": _w(m.group(1))})
        cut(m)
    for pat in (r"at or above the (\d)00[- ]?level", r"at (?:the )?(\d)00[- ]?level or (?:above|higher)", r"(\d)00[- ]?level or (?:above|higher)"):
        for m in list(re.finditer(pat, rest)):
            r["min_each_level"] = int(m.group(1)) * 100; cut(m)
    for m in list(re.finditer(r"\b(any|an?|one|the)?\s*(\d)00[- ]?level (?:\w+ ){0,3}?(?:elective|course|credit)s?", rest)):
        r["only_level"] = int(m.group(2)) * 100  # "a 300-level elective" = numbered 300-399
        cut(m)
    for m in list(re.finditer(r"(?:elective|course|credit)s? at (?:the )?(\d)00[- ]?level", rest)):
        r["only_level"] = int(m.group(1)) * 100; cut(m)
    resid = re.sub(r"\b[a-z]{2,4} \d{3}[a-z]?\b", " ", rest)
    unread = bool(re.search(r"\blevel\b|\b[1-4]00\b|\d00\+", resid))
    return r, notes, unread

def parse_pool(full, body, primary, extra_exclude=()):
    note = []
    core = re.sub(r"\s+Note:.*", "", full)
    text = re.sub(r"\s+Note:.*", "", body)
    low = text.lower()
    if re.search(r"in all|total|to reach|to make a total|a minimum of|number of courses|appropriate courses|approved|determined by", re.sub(r"\([^)]*\)", "", full), re.I):
        return None, "total-count or department-judgement wording", note
    n = None
    mm = re.match(r"^(?:any |an? )?(?:additional |other )?(\w+)\b", text.strip(), re.I)
    if mm and NUM.get(mm.group(1).lower()): n = NUM[mm.group(1).lower()]
    if n is None:
        mm = re.search(r"\((?:choose|any) (\w+)\)|\bchoose (\w+)\b", full, re.I)
        if mm and NUM.get((mm.group(1) or mm.group(2)).lower()): n = NUM[(mm.group(1) or mm.group(2)).lower()]
    if n is None and re.match(r"^(?:any|an?) ", text.strip(), re.I) and re.search(r"\bcourse\b", text.split(".")[0], re.I): n = 1
    if n is None: return None, "cannot read how many courses", note
    deps, assumed = find_dept(core, primary)
    if assumed and re.search(r"another department|other department|outside", full, re.I): return None, "course from another department but the department is not named", note
    if assumed: note.append("department assumed to be the major's own")
    slot = {"type": "choose", "n": n, "departments": deps}
    ex, rest = exclusions(core.lower(), deps[0])
    ex = ex + [c for c in extra_exclude if c not in ex]
    if ex: slot["exclude"] = ex
    bare = re.sub(r"\b[1-4]00[- ]?level|\b[1-4]00\+|[1-4]00/400|(?:above|at) the [1-4]00|\b[a-z]{2,4} \d{3}[a-z]?\b", " ", rest)
    if re.search(r"\b\d{3}\b", bare): return None, "the line names specific courses by bare number alongside a pool", note
    rules, lnotes, unread = level_rules(rest)
    if unread: return None, "level condition the engine could not read", note
    slot.update(rules); note += lnotes
    return slot, None, note

def parse_line(rtype, line, primary):
    full = re.sub(r"\s+", " ", line)
    label, _, body = full.partition(": ")
    if not body: return None, "no body", []
    text = re.split(r"\s+Note:", body)[0]
    notes_extra = []
    # explanatory sentences after the list (they quote typos or mention other courses) are not part of the requirement
    _first = re.split(r"\.\s+(?=(?:The|This|These|Our|Catalogue|It|Both|Each|If|Only|Not|Taking|Students|Either|Because|See|Ask|Other|Another|Geochemistry)\b|[A-Z]{2,4} \d{3}\b)", text)[0]
    if expand_codes(re.sub(r"\b(?:after|following|beyond)\s+[A-Z]{2,4}\s?\d{3}[A-Z]?", " ", _first)): text = _first  # only cut when the first sentence still names the courses
    # a course the text says does NOT count is an exclusion, not an option
    nc = re.findall(r"([A-Z]{2,4} \d{3}[A-Z]?)[^.]{0,80}?(?:does not|do not|doesn't) count", body)
    nc_codes = list(dict.fromkeys(nc))
    if nc_codes: text = re.sub(r"[^.]*(?:does not|do not|doesn't) count[^.]*\.?", " ", text)
    text = re.sub(r"\b(?:after|following|beyond)\s+[A-Z]{2,4}\s?\d{3}[A-Z]?", " ", text)  # a prerequisite named in passing is not an option
    if re.search(r"does not specify a list|prints no list|no list of (?:eligible|specific)|from the list below|catalogue prints no", full, re.I):
        return None, "the catalogue gives no list of eligible courses", []
    if re.search(r"different (?:languages|disciplines|departments|areas|fields)|at least two (?:disciplines|departments|areas)", full, re.I):
        return None, "needs a different-department/language condition the engine does not have", []
    if re.search(r"applies to the .{0,40}(?:route|track|licensure)|ties the placement", full, re.I):
        return None, "requirement differs by licensure route/track within one line", []
    if re.search(r"unresolved|conflict", label, re.I):
        return None, "the card marks the count as unresolved", []
    codes = expand_codes(text)
    if re.search(r"dual major|paired content|minor of|\bminor\b.*courses", full, re.I): return None, "needs a second major or minor chosen by the student", []
    if re.search(r"at least one (outside|from)", full, re.I): return None, "mixed-department condition (hand-written spec needed)", []
    if re.search(r"choose (?:\w+ )?(?:pair|sequence|route)|one pair", full, re.I) or ("+" in text and ";" in text):
        gtxt = re.sub(r"^.*?(?:pair|sequence|route)\)?:\s*", "", text) if re.search(r"pair|sequence|route", text, re.I) else text
        groups = parse_groups(gtxt)
        if groups is None:  # keep the groups we can read, record the rest
            keep, dropped = [], []
            for g in re.split(r";", gtxt):
                pg = parse_groups(g)
                (keep.append(pg[0]) if pg else dropped.append(g.strip()))
            if not keep: return None, "no readable group", []
            return {"type": "choose_group", "groups": keep}, None, [f"dropped unreadable group(s): {dropped}"]
        return {"type": "choose_group", "groups": groups}, None, []
    if not codes or re.search(r"\bany [1-4]00[- ]?level\b", text, re.I):  # "any 100-level PLS course except PLS 160" is a pool, not the printed list
        slot, why, note = parse_pool(full, body, primary, nc_codes)
        return slot, why, note
    if re.search(r"\b16x\b|\b\d{2}x\b", full, re.I): return None, "course family written as 16X", []
    unknown = [c for c in codes if c not in PRINTED]
    if unknown: return None, f"course not printed anywhere in the 2026-27 catalogue: {unknown}", []
    if re.search(r"\bcourses?\b.*\b(any|other)\b|any other .* courses", text) and not re.search(r"\bone of\b|choose", full, re.I) and re.search(r"any (?:other )?\w+ (?:other )?[A-Z]{2,4} courses", text):
        return None, "course list plus an open pool in one line", []
    lrules, lnotes, lunread = level_rules(re.sub(r"\s+Note:.*", "", full).lower())
    if lunread: return None, "level condition the engine could not read", []
    alt_notes = []
    if re.search(r"or (?:some|any) other|or equivalent|or another|or any college-level|also any |may instead|instead take|alternatively", full, re.I):
        alt_notes.append("the text also allows something outside the listed courses (e.g. 'or equivalent', 'also any ...', 'may instead take ...'); only the listed courses are modelled, so this plan may be stricter than needed")
    if rtype == "choice" or re.search(r"\b(one|two|three|four) of\b|choose \w+", full, re.I):
        n = 1
        mm = re.search(r"choose (?:at least )?(\w+)", full, re.I) or re.search(r"\b(one|two|three|four) of\b", full, re.I)
        if mm and NUM.get(mm.group(1).lower()): n = NUM[mm.group(1).lower()]
        uniq = list(dict.fromkeys(codes))
        if n > len(uniq): return None, "choose-N larger than the list", []
        core_low = re.sub(r"\s+Note:.*", "", full).lower()
        vals = {NUM.get(x) or int(x) for x in re.findall(r"\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\d{1,2})\b\s+(?:additional\s+|other\s+|more\s+)?(?:units|courses|credits)\b", core_low)}
        if vals and n not in vals: return None, f"the count in the text {sorted(vals)} differs from the count read ({n})", []
        mo = re.search(r"([A-Z]{2,4} \d{3}[A-Z]?) or ([A-Z]{2,4} \d{3}[A-Z]?) counts? as one", full)
        if mo and mo.group(1) in uniq and mo.group(2) in uniq:
            choices = [[c] for c in uniq if c not in mo.groups()] + [[mo.group(1), mo.group(2)]]
            if n < len(choices):
                return {"type": "choose_group", "groups": [list(cb) for cb in itertools.combinations(choices, n)]}, None, lnotes + alt_notes
        return {"type": "choose", "n": n, "courses": uniq, **lrules}, None, lnotes + alt_notes
    if re.search(r"\b[A-Z]{2,4} \d{3}[A-Z]? or \d{3}\b", text) or (" or " in f" {text} " and "," not in text):
        return {"type": "choose", "n": 1, "courses": list(dict.fromkeys(codes)), **lrules}, None, lnotes + alt_notes
    slot = {"type": "all", "courses": list(dict.fromkeys(codes)), **lrules}
    mt = re.search(r"taken (\w+) times for ([\d.]+) unit", full) 
    if mt: slot["total_units"] = float(mt.group(2))
    mt = re.search(r"\((\w+) terms?; ([\d.]+) unit each\)", full)
    if mt and NUM.get(mt.group(1).lower()): slot["total_units"] = NUM[mt.group(1).lower()] * float(mt.group(2))
    if slot.get("total_units") and len(slot["courses"]) != 1: slot.pop("total_units")
    return slot, None, lnotes + alt_notes

summary = []
for f in sorted(glob.glob(os.path.join(cards, "*.md"))):
    cid = os.path.basename(f)[:-3]
    if cid == "college-wide" or cid.endswith("-minor"): continue
    raw = open(f).read().split("\n"); name = raw[1].lstrip("# ").split(", Hanover")[0]
    sec3 = []; sec = None
    for ln in raw:
        if ln.startswith("## "): sec = ln
        m = re.search(r"<!-- HC-PF:(\{.*\}) -->\s*$", ln)
        if sec and sec.startswith("## 3") and m and '"requirement"' in m.group(1): sec3.append((ln, json.loads(m.group(1))["requirement"]))
    cnt = collections.Counter(c.split()[0] for ln, _ in sec3 for c in expand_codes(re.sub(r"\(source:[^)]*\)", "", re.sub(r"<!--.*", "", ln))))
    primary = cnt.most_common(1)[0][0] if cnt else "?"
    base, tracks, unparsed, approx, seen = [], {}, [], [], set()
    extras = {}
    for ln, mk in sec3:
        txt = re.sub(r"\s*<!--.*$", "", ln).strip()
        txt = re.sub(r"\s*\(source:[^)]*\)\s*$", "", txt).replace("- [catalogue] ", "").strip()
        txt = re.sub(r"^- \[\w+[^\]]*\]\s*", "", txt)
        if mk["type"] == "optional": continue
        if isinstance(mk["tracks"], list):
            for t in mk["tracks"]: tracks.setdefault(t, [])  # a track exists even if all its own lines are unmodelled
        key = (mk["groupId"], json.dumps(mk["tracks"]))
        if key in seen: continue
        seen.add(key)
        ov = OVERRIDES.get(mk["groupId"])
        if ov:
            if not txt.startswith(ov["starts"]): sys.exit(f"slot-overrides.json: {mk['groupId']} no longer matches the card text; review it")
            USED_OVERRIDES.add(mk["groupId"])
            approx.append({"groupId": mk["groupId"], "notes": ["HAND CORRECTION (not read by the converter): " + ov["note"]]})
            if ov.get("extra_units"): extras["extra_units"] = extras.get("extra_units", 0) + ov["extra_units"]
            if ov.get("no_term_plan"): extras["no_term_plan"] = True
            if ov.get("still_unmodelled"):
                unparsed.append({"groupId": mk["groupId"], "text": txt[:300], "reason": ov["still_unmodelled"]})
            gid = mk["groupId"].split(":")[1]; sls = ov.get("slots", [])
            for i, sl in enumerate(sls):
                sl = dict(sl); sl["id"] = gid + (chr(97 + i) if len(sls) > 1 else ""); sl["source"] = mk["groupId"]; sl["_ov"] = True; sl["label"] = sl.get("label") or label_of(txt)
                if isinstance(mk["tracks"], list):
                    for t in mk["tracks"]: tracks.setdefault(t, []).append(dict(sl))
                else: base.append(sl)
            for t, tsls in (ov.get("tracks") or {}).items():
                for i, sl in enumerate(tsls):
                    sl = dict(sl); sl["id"] = gid + "-" + re.sub(r"\W+", "", t)[:6] + (chr(97 + i) if len(tsls) > 1 else ""); sl["source"] = mk["groupId"]; sl["_ov"] = True; sl["label"] = sl.get("label") or label_of(txt)
                    tracks.setdefault(t, []).append(sl)
            continue
        if "[gap in the source]" in ln:
            unparsed.append({"groupId": mk["groupId"], "text": txt[:300], "reason": "the card marks this line as a gap in the source (catalogue text unclear); not guessed"}); continue
        slot, why, note = parse_line(mk["type"], txt, primary)
        if slot is None: unparsed.append({"groupId": mk["groupId"], "text": txt[:300], "reason": why}); continue
        slot["id"] = mk["groupId"].split(":")[1]; slot["source"] = mk["groupId"]; slot["_text"] = txt; slot["label"] = label_of(txt)
        if note: approx.append({"groupId": mk["groupId"], "notes": note})
        if ln.lstrip().startswith("- [website]"): approx.append({"groupId": mk["groupId"], "notes": ["the course list comes from the department web page, not the catalogue requirement"]})
        mnote = re.search(r"\bNote:\s*(.+?)\s*(?:\(source:|$)", txt)
        if mnote and re.search(r"no 2026-27|not in the|does not|do not|conflict|unclear|differs|disagree|ambiguous|cannot|unable", mnote.group(1), re.I):
            approx.append({"groupId": mk["groupId"], "notes": ["CARD NOTE: " + mnote.group(1)[:300]]})
        if re.search(r"our interpretation|our reading", txt): approx.append({"groupId": mk["groupId"], "notes": ["the card itself says this line rests on its own interpretation of the catalogue (see the line text)"]})
        if isinstance(mk["tracks"], list):
            for t in mk["tracks"]: tracks.setdefault(t, []).append(slot)
        else: base.append(slot)
    named_depts = {c.split()[0] for sl in base + [x for v in tracks.values() for x in v] for c in (sl.get("courses") or [])}
    for group in [base] + list(tracks.values()):
        for sl in list(group):
            if "departments" in sl and not sl.get("_ov") and set(sl["departments"]) & named_depts and not re.search(r"\bany [1-4]00", sl["_text"], re.I) and not re.search(r"other|additional|more|further|elective", sl["_text"], re.I):
                group.remove(sl)
                unparsed.append({"groupId": sl["source"], "text": sl["_text"][:300], "reason": "unclear whether the count includes courses named elsewhere in the major"})
    for group in [base] + list(tracks.values()):
        for sl in group: sl.pop("_text", None); sl.pop("_ov", None)
    if cid in RENAMES and tracks:
        tracks = {RENAMES[cid].get(t, t): v for t, v in tracks.items()}
    spec = {"id": cid, "name": name, "auto": True, "source": f"HC-PF card {cid}, section 3", "slots": base,
            "tracks": tracks or None, "unparsed": unparsed, "approximations": approx, **extras}
    json.dump(spec, open(os.path.join(outdir, cid + ".json"), "w"), indent=1)
    summary.append((cid, len(unparsed)))
clean = sum(1 for s in summary if s[1] == 0)
_stale = set(OVERRIDES) - USED_OVERRIDES
if _stale: sys.exit(f"slot-overrides.json has entries that matched no card line: {sorted(_stale)}")
print(len(summary), "majors;", clean, "fully modelled;", sum(s[1] for s in summary), "unparsed lines in", len(summary) - clean, "majors")
