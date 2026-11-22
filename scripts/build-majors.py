"""Convert HC-PF program-card requirement lines (section 3) into HCplanner major specs.

Every requirement line is either MODELLED or listed under "unparsed" with a reason (never silently
dropped). A spec with unparsed lines gives an OVERESTIMATE of free courses (missing requirements add
units). "approximations" lists lines modelled loosely.
Usage: python3 build-majors.py <cards dir> <catalogue-courses.json> <printed-codes.json> <out dir>
"""
import re, sys, json, glob, os, collections
cards, courses_path, printed_path, outdir = sys.argv[1:5]
CAT = json.load(open(courses_path)); PRINTED = set(json.load(open(printed_path))); os.makedirs(outdir, exist_ok=True)
NUM = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8}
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
    for w, d in WORD_DEPT.items():
        if w in low: return [d], False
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

def parse_pool(full, body, primary):
    note = []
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
    if n is None: return None, "cannot read how many courses", note
    deps, assumed = find_dept(text if re.search(r"[A-Z]{2,4}\b|"+"|".join(WORD_DEPT), text, re.I) else "", primary)
    if assumed and re.search(r"another department|other department|outside", full, re.I): return None, "course from another department but the department is not named", note
    if assumed: note.append("department assumed to be the major's own")
    slot = {"type": "choose", "n": n, "departments": deps}
    rest = low
    m = re.search(r"no more than (\w+)(?: of which)?(?: may be)?(?: at the)? (?:one )?100[- ]level|none at the 100 level|only one of which can be at the 100[- ]level", low)
    if m:
        k = NUM.get(m.group(1), 0) if m.group(1) else 1
        slot["max_100_level"] = 0 if "none" in m.group(0) else (k or 1)
        rest = rest.replace(m.group(0), "")
    for mm in re.finditer(r"(?:not including|excluding|but not|except)\s+([\d, ]+(?:,? (?:or|and) \d{3})?)", low):
        slot.setdefault("exclude", []).extend(f"{deps[0]} {num}" for num in re.findall(r"\d{3}", mm.group(1)))
        rest = rest.replace(mm.group(0), "")
    for mm in re.finditer(r"(\w+) (?:of which )?(?:must be )?at (?:or above )?(?:the )?(\d)00[- ]?level(?: or (?:above|higher))?|(\w+) at or above the (\d)00[- ]?level", low):
        w, lv = (mm.group(1), mm.group(2)) if mm.group(1) else (mm.group(3), mm.group(4))
        if w in ("least", "one", "two", "three", "four") or NUM.get(w):
            k = NUM.get(w)
            if w == "least": continue
            slot.setdefault("min_at_level", []).append({"level": int(lv) * 100, "n": k})
            rest = rest.replace(mm.group(0), "")
    ml = re.search(r"(?:at or above the |^| )(\d)00[- ]level (?:\w+ )?(?:elective|course|credit)", low)
    ml2 = re.search(r"at or above the (\d)00[- ]level|at the (\d)00[- ]level or (?:above|higher)|(\d)00[- ]level or (?:above|higher)", low)
    if ml2: lvl = next(g for g in ml2.groups() if g)
    if ml2 and "min_at_level" not in slot:
        slot["min_each_level"] = int(lvl) * 100; rest = rest.replace(ml2.group(0), "")
    elif ml2:
        slot["min_each_level"] = int(lvl) * 100; rest = rest.replace(ml2.group(0), "")
    elif re.search(r"\b(\d)00[- ]level (?:\w+ )?(?:elective|course)", low):
        lv = re.search(r"\b(\d)00[- ]level", low).group(1); slot["min_each_level"] = int(lv) * 100
    rest = re.sub(r"(?:with |including )?at least\s*", "", rest)
    if re.search(r"\blevel\b", re.sub(r"\(.*?\)", "", rest)) and not (slot.get("min_each_level") and not slot.get("min_at_level") and "level" in rest and rest.count("level") == 1):
        extra = re.sub(r"\b(\d)00[- ]level", "", rest)
        if re.search(r"\blevel\b", extra): return None, "level condition the engine could not read", note
    return slot, None, note

def parse_line(rtype, line, primary):
    full = re.sub(r"\s+", " ", line)
    label, _, body = full.partition(": ")
    if not body: return None, "no body", []
    text = re.split(r"\s+Note:", body)[0]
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
    if not codes:
        slot, why, note = parse_pool(full, body, primary)
        return slot, why, note
    if re.search(r"\b16x\b|\b\d{2}x\b", full, re.I): return None, "course family written as 16X", []
    unknown = [c for c in codes if c not in PRINTED]
    if unknown: return None, f"course not printed anywhere in the 2026-27 catalogue: {unknown}", []
    if re.search(r"\bcourses?\b.*\b(any|other)\b|any other .* courses", text) and not re.search(r"\bone of\b|choose", full, re.I) and re.search(r"any (?:other )?\w+ (?:other )?[A-Z]{2,4} courses", text):
        return None, "course list plus an open pool in one line", []
    if rtype == "choice" or re.search(r"\b(one|two|three|four) of\b|choose \w+", full, re.I):
        n = 1
        mm = re.search(r"choose (\w+)", full, re.I) or re.search(r"\b(one|two|three|four) of\b", full, re.I)
        if mm and NUM.get(mm.group(1).lower()): n = NUM[mm.group(1).lower()]
        uniq = list(dict.fromkeys(codes))
        if n > len(uniq): return None, "choose-N larger than the list", []
        return {"type": "choose", "n": n, "courses": uniq}, None, []
    if re.search(r"\b[A-Z]{2,4} \d{3}[A-Z]? or \d{3}\b", text) or (" or " in f" {text} " and "," not in text):
        return {"type": "choose", "n": 1, "courses": list(dict.fromkeys(codes))}, None, []
    return {"type": "all", "courses": list(dict.fromkeys(codes))}, None, []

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
    for ln, mk in sec3:
        txt = re.sub(r"\s*<!--.*$", "", ln).strip()
        txt = re.sub(r"\s*\(source:[^)]*\)\s*$", "", txt).replace("- [catalogue] ", "").strip()
        txt = re.sub(r"^- \[\w+[^\]]*\]\s*", "", txt)
        if mk["type"] == "optional": continue
        key = (mk["groupId"], json.dumps(mk["tracks"]))
        if key in seen: continue
        seen.add(key)
        if "[gap in the source]" in ln:
            unparsed.append({"groupId": mk["groupId"], "text": txt[:300], "reason": "the card marks this line as a gap in the source (catalogue text unclear); not guessed"}); continue
        slot, why, note = parse_line(mk["type"], txt, primary)
        if slot is None: unparsed.append({"groupId": mk["groupId"], "text": txt[:300], "reason": why}); continue
        slot["id"] = mk["groupId"].split(":")[1]; slot["source"] = mk["groupId"]; slot["_text"] = txt
        if note: approx.append({"groupId": mk["groupId"], "notes": note})
        if isinstance(mk["tracks"], list):
            for t in mk["tracks"]: tracks.setdefault(t, []).append(slot)
        else: base.append(slot)
    named_depts = {c.split()[0] for sl in base + [x for v in tracks.values() for x in v] for c in (sl.get("courses") or [])}
    for group in [base] + list(tracks.values()):
        for sl in list(group):
            if "departments" in sl and set(sl["departments"]) & named_depts and not re.search(r"other|additional|more|further|elective", sl["_text"], re.I):
                group.remove(sl)
                unparsed.append({"groupId": sl["source"], "text": sl["_text"][:300], "reason": "unclear whether the count includes courses named elsewhere in the major"})
    for group in [base] + list(tracks.values()):
        for sl in group: sl.pop("_text", None)
    spec = {"id": cid, "name": name, "auto": True, "source": f"HC-PF card {cid}, section 3", "slots": base,
            "tracks": tracks or None, "unparsed": unparsed, "approximations": approx}
    json.dump(spec, open(os.path.join(outdir, cid + ".json"), "w"), indent=1)
    summary.append((cid, len(unparsed)))
clean = sum(1 for s in summary if s[1] == 0)
print(len(summary), "majors;", clean, "fully modelled;", sum(s[1] for s in summary), "unparsed lines in", len(summary) - clean, "majors")
