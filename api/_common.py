"""Shared helpers for the web API. Files starting with an underscore are not served as endpoints."""
import glob, json, os, re, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUTO = {os.path.basename(f)[:-5]: f for f in glob.glob(os.path.join(ROOT, "data/2026-27/majors-auto/*.json"))}
HAND = {os.path.basename(f)[:-5]: f for f in glob.glob(os.path.join(ROOT, "data/2026-27/majors/*.json"))}
MINORS = {os.path.basename(f)[:-5]: f for f in glob.glob(os.path.join(ROOT, "data/2026-27/minors/*.json"))}
CERTS = {os.path.basename(f)[:-5]: f for f in glob.glob(os.path.join(ROOT, "data/2026-27/certificates/*.json"))}
MATH = ("basic", "precalc", "calc")
ADDITIONS = json.load(open(os.path.join(ROOT, "data/2026-27/major-additions.json")))
DOUBLE = json.load(open(os.path.join(ROOT, "data/2026-27/double-majors.json")))  # rules for choosing two majors


def unmodelled_lines(mid, track=None, minors=(), other_major=False):
    """Requirement lines the planner still cannot count, after hand additions (a chosen minor meets a 'Minor in ...' line)."""
    if mid in HAND: return 0
    add = ADDITIONS.get(mid, {})
    covered = set(add.get("covers", [])) if (not add.get("tracks") or track is None or track in add["tracks"]) else set()
    spec = json.load(open(AUTO[mid]))
    # a version (track) with its own slot from an unmodelled line meets that line (Teaching Diverse Learners replaces the minor)
    covered |= {s.get("source") for s in ((spec.get("tracks") or {}).get(track) or [])}
    return len([u for u in spec.get("unparsed", []) if u.get("groupId") not in covered
                and not u.get("text", "").lower().startswith("minor")  # a chosen minor meets it; otherwise the plan holds 5 places for it
                and not (other_major and u.get("text", "").lower().startswith("paired content major"))])


_TITLES = None
def course_titles(codes):
    """Catalogue title of each course code, for the student-facing course list (FY 101 is the First-Year Seminar)."""
    global _TITLES
    if _TITLES is None:
        _TITLES = {c: v.get("title") for c, v in json.load(open(os.path.join(ROOT, "data/2026-27/core-map.json")))["courses"].items() if v.get("title")}
        _TITLES.update({c: v["title"] for c, v in json.load(open(os.path.join(ROOT, "data/2026-27/catalogue-courses.json"))).items() if v.get("title")})
        _TITLES["FY 101"] = "First-Year Seminar"
    return {c: _TITLES[c] for c in dict.fromkeys(list(codes) + ["FY 101"]) if c in _TITLES}


def spec_path(major_id):
    return HAND.get(major_id) or AUTO.get(major_id)


def list_majors():
    out = []
    for mid in sorted(AUTO):
        spec = json.load(open(spec_path(mid)))
        auto = json.load(open(AUTO[mid]))
        unmodelled = unmodelled_lines(mid)
        out.append({"id": mid, "name": spec.get("name", mid), "tracks": list((spec.get("tracks") or {}).keys()),
                    "no_term_plan": bool(spec.get("no_term_plan")), "track_labels": ADDITIONS.get(mid, {}).get("track_labels", {}),
                    "requirement_lines_not_modelled": unmodelled, "fully_modelled": unmodelled == 0})
    return out


LANG_NOTES = {
    "some": "Language placement: you studied a language in high school. To continue that language you must take the Modern Languages placement test before enrolling, and you may place above the first course (catalogue: French, German, Spanish sections). The plan shows the first two courses as an example; your real starting course comes from the test. Starting a new language at 115 also meets the requirement.",
    "three_plus": "Language placement: with three or more years of one language in high school, the catalogue says you must start that language at 116 or above, set by the placement test (French, German, Spanish sections). The plan's 115 course does not apply if you continue that language; the placement test decides your two courses. Starting a new language at 115 also meets the requirement.",
}


def list_minors():
    out = []
    for mid in sorted(MINORS):
        d = json.load(open(MINORS[mid]))
        out.append({"id": mid, "name": d["name"], "not_with_majors": d.get("not_with_majors", []),
                    "unmodelled": len(d.get("unparsed", [])), "source": d.get("source")})
    return out


def list_certificates():
    return [{"id": cid, "name": json.load(open(f))["name"], "source": json.load(open(f)).get("source")} for cid, f in sorted(CERTS.items())]


_STOP = {"and", "the", "a", "an", "in", "of", "degree", "program", "programs"}
_DEGREES = {"BA": r"\bb\.? ?a\b\.?|\bbachelor of arts\b", "BS": r"\bb\.? ?s\b\.?|\bbachelor of science\b"}
def _words(s): return " ".join(w for w in re.sub(r"[^a-z0-9]+", " ", str(s).lower()).split() if w not in _STOP)
def _programs():
    majors = [(m["id"], m["name"], m["name"].split(" (")[0], m["id"][-2:].upper()) for m in list_majors()]
    return majors, [(m["id"], m["name"], m["name"], None) for m in list_minors()]
def _either(names): return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " or " + names[-1]
_ALIASES = {_words(k): v for k, v in json.load(open(os.path.join(ROOT, "data/2026-27/program-aliases.json")))["aliases"].items()}

def resolve_program(raw, want=None):
    """One rule for every program name a student gives ("Psychology (BS)", "Economics B.A.", "Nursing minor", "statistics-minor"):
    the degree (BA or BS) and the kind (major or minor) the student said are kept and never swapped for another. want is the kind
    the field takes (major or minor, None for either). Returns {"kind", "id"} or {"error", "choices"}; the error says what exists."""
    s = str(raw or "").strip()
    if s in AUTO: return {"kind": "major", "id": s}
    if s in MINORS: return {"kind": "minor", "id": s}
    low = s.lower().replace("(", " ").replace(")", " ")
    deg = next((d for d, p in _DEGREES.items() if re.search(p, low)), None)
    said = "minor" if re.search(r"\bminors?\b", low) else "major" if re.search(r"\bmajors?\b", low) else None
    for p in [*_DEGREES.values(), r"\bminors?\b", r"\bmajors?\b"]: low = re.sub(p, " ", low)
    base = _words(low)
    if not base: return {"error": "Name a major or minor, such as Economics (BA) or the Statistics minor.", "choices": []}
    if said and want and said != want:
        return {"error": f"'{s}' names a {said}. Give it as a {said}, not as a {want}.", "choices": []}
    kind = said or want or ("major" if deg else None)
    majors, minors = _programs()
    alias = [_words(n) for n in _ALIASES.get(base, [])]  # a student's nickname ("poli sci") for the program's name
    if len(alias) > 1:  # "education": several programs; the student's degree and major/minor words narrow them
        fit = [r for r in (majors if kind != "minor" else []) + (minors if kind != "major" else []) if _words(r[2]) in alias and deg in (None, r[3])]
        if len(fit) == 1: return {"kind": "minor" if fit[0][3] is None else "major", "id": fit[0][0]}
        names = [r[1] + ("" if r[3] else " minor") for r in (fit or [r for r in majors + minors if _words(r[2]) in alias])]
        other = [r[2] for r in (minors if kind == "major" else majors if kind == "minor" else []) if _words(r[2]) == base]  # "Education major": only a minor has that name
        lead = f"No {kind} is called just {other[0]}. Hanover's {other[0].lower()} {kind}s are " if other else f"'{s}' can mean "
        return {"error": (f"{lead}{_either(names)}. Say which." if fit else f"'{s}' can mean {_either(names)}, and none of them is a {' '.join(x for x in (deg, kind) if x)}. Give one of these."), "choices": [r[0] for r in fit]}
    base = alias[0] if alias else base
    same = lambda rows: [r for r in rows if base in (_words(r[2]), _words(re.sub(r"-(ba|bs|minor)$", "", r[0])))]
    M, N = same(majors), same(minors)
    like = lambda rows, skip: [r[1] for r in rows if r not in skip and re.search(rf"\b{re.escape(base)}\b", _words(r[1]))]
    if kind == "minor" or (kind is None and N and not M):
        if N: return {"kind": "minor", "id": N[0][0]}
        if M: return {"error": f"Hanover has no {M[0][2]} minor. {M[0][2]} is offered as a major, {_either([r[1] for r in M])}.", "choices": [r[0] for r in M]}
    elif M or N:
        Md = [r for r in M if deg in (None, r[3])]
        if len(Md) == 1: return {"kind": "major", "id": Md[0][0]}
        if Md: return {"error": f"{Md[0][2]} is offered as {' and '.join(r[1] for r in Md)}. Say which.", "choices": [r[0] for r in Md]}
        if M:
            also = [n for n in like(majors, M) if n.endswith(f"({deg})")]
            return {"error": f"Hanover has no {M[0][2]} ({deg}). {M[0][2]} is offered only as {_either([r[1] for r in M])}." + (f" {deg} majors with a similar name: {', '.join(also)}." if also else ""), "choices": [r[0] for r in M]}
        also = like(majors, [])
        return {"error": f"There is no {N[0][2]} major. Hanover has a{'n' if N[0][2][0] in 'AEIOU' else ''} {N[0][2]} minor." + (f" Majors with a similar name: {', '.join(also)}." if also else ""), "choices": [N[0][0]]}
    pool = [r for r in (minors if kind == "minor" else majors) if deg in (None, r[3])] + (minors if kind is None else [])
    hits = [r for r in pool if f" {base}" in " " + _words(r[1])]  # the words start a word of the name: "econ", "comp sci" does not match
    if not hits and deg:  # "Math BS": the name matches, the degree does not
        other = [r for r in majors if f" {base}" in " " + _words(r[1])]
        if other and len({r[2] for r in other}) == 1:
            return {"error": f"Hanover has no {other[0][2]} ({deg}). {other[0][2]} is offered only as {_either([r[1] for r in other])}.", "choices": [r[0] for r in other]}
        if other: return {"error": f"No {deg} major matches '{s}'. Without the degree it matches {', '.join(r[1] for r in other[:8])}. Say which.", "choices": [r[0] for r in other[:8]]}
    if len(hits) == 1: return {"kind": "minor" if hits[0][3] is None else "major", "id": hits[0][0]}
    if hits: return {"error": f"'{s}' matches several programs: {', '.join(r[1] + ('' if r[3] else ' minor') for r in hits[:8])}. Say which.", "choices": [r[0] for r in hits[:8]]}
    import difflib
    names = {}
    for r in pool: names.setdefault(_words(r[2]), []).append(r)
    near = [n for n in names if any(w.startswith(base[:4]) for w in n.split())] + difflib.get_close_matches(base, list(names), n=3, cutoff=0.75)  # "Theology": Theological Studies
    close = [r for n in dict.fromkeys(near) for r in names[n] if r[3] or len(names[n]) == 1][:6]  # a major before the minor of the same name
    what = {"major": "major", "minor": "minor"}.get(kind, "major or minor")
    return {"error": f"Hanover has no {what} called '{s}'." + (f" Close names: {', '.join(r[1] + ('' if r[3] else ' minor') for r in close)}." if close else " Ask for the list of majors and minors to see every program."), "choices": [r[0] for r in close]}


TERMS = {"fall": "Fall", "winter": "Winter", "spring": "Spring", "spring/may": "Spring", "may": "Spring"}
CODE = re.compile(r"^[A-Z]{2,5} \d{3}[A-Z]?$")


def course_code(s):
    """A course code as a student types it (BIO165, bio 165, Bio-165, ECO  213) in the catalogue's form (BIO 165). Every course code
    that comes in goes through this one function; anything that is not letters then digits comes back cleaned up but unchanged."""
    t = re.sub(r"[\s_-]+", " ", re.sub(r"[.,;:!?]+$", "", str(s).strip().upper())).strip()
    t = re.sub(r"^([A-Z]{2,5}) ?(\d{3}[A-Z]?)(?: LAB)?$", r"\1 \2", t)  # "ECO 213 lab" is ECO 213
    m = re.fullmatch(r"([A-Z]{2,5}) ?(\d{3}) ([A-Z])", t)  # "eco 213 a": a section letter, unless the catalogue has that suffix code
    return t if not m else f"{m[1]} {m[2]}{m[3]}" if f"{m[1]} {m[2]}{m[3]}" in _catalogue_codes() else f"{m[1]} {m[2]}"

_CODES = None
def _catalogue_codes():
    global _CODES
    if _CODES is None: _CODES = set(json.load(open(os.path.join(ROOT, "data/2026-27/catalogue-courses.json"))))
    return _CODES


def parse_courses(v):
    """A list of Hanover course codes from a list or a comma/semicolon/newline-separated string ("eco113, MAT-121")."""
    if v is None: return []
    items = v if isinstance(v, list) else re.split(r"[,;\n]+", str(v))
    return [t for t in map(course_code, items) if t]


CORE_CODES = {"LA", "HS", "PP", "RP", "SM", "SL", "WL", "W1", "W2", "S", "CP", "QL", "HW"}  # catalogue PDF p.28

def add_note(plan_text, heading, text):
    """Put a note under a heading of the ADVISOR NOTES (making the heading first if missing) and renumber the notes."""
    head, sep, tail = plan_text.partition("\nADVISOR NOTES\n")
    if not sep: return plan_text
    ls = tail.rstrip("\n").split("\n")
    if heading in ls:
        j = ls.index(heading) + 1
        while j < len(ls) and re.match(r"^ \d+\. ", ls[j]): j += 1
        ls.insert(j, " 0. " + text)
    else:
        j = 1 if ls and ls[0].startswith("STATUS: ") else 0
        ls[j:j] = [heading, " 0. " + text]
        if j:  # the status line names the headings to start with: add this one
            st, _, rest = ls[0].partition(" Start with the notes under ")
            ls[0] = st + f" Start with the notes under '{heading}'" + (" and " + rest if rest else ".")
    k = 0
    for i, l in enumerate(ls):
        if re.match(r"^ \d+\. ", l):
            k += 1; ls[i] = re.sub(r"^ \d+\. ", f" {k}. ", l)
    return head + sep + "\n".join(ls) + "\n"

def _whole(x):  # a year must be a whole number: 2026, not 2026.5 (int() would cut the fraction off without a word)
    return x in (None, "") or (isinstance(x, int) and not isinstance(x, bool)) or (isinstance(x, float) and x.is_integer()) or (isinstance(x, str) and x.strip().isdigit())


def _opening(edits, baseline):  # the first sentence of a refused change: the newest change that is not a "keep" (a course left in its own term)
    edit = next((e for e in reversed(edits) if not (e.get("move_course") and baseline.get(e["move_course"]) == e.get("move_term"))), edits[-1])
    if edit.get("move_course"): return f"Can't move {edit['move_course']} to {_term_words(edit['move_term'])}."
    if edit.get("replace_course"): return f"Can't swap {edit['replace_course']} for {edit['with_course']}."
    return ""


def _program_units(p, upto):  # major and minor units a plan puts in its terms before term index `upto` (Year 1 Fall = 0)
    codes = {c for pr in p["programs"] if pr["role"].startswith("M") for g in pr["groups"] for c in g["courses"]}
    total = 0
    for t in p["terms"]:
        if (t["year"] - 1) * 3 + ["Fall", "Winter", "Spring/May"].index(t["kind"]) < upto:
            for c in t["courses"]:
                base, n = re.sub(r" \(\d+/\d+\)$", "", c), re.search(r" \(\d+/(\d+)\)$", c)
                if base in codes: total += p["course_units"].get(base, 1) / (int(n[1]) if n and re.search(r" 9\d\d$", base) else 1)
    return total


def _term_words(term):
    year, _, kind = str(term).partition(":")
    return f"Year {year} {kind}"


def run_plan(major, track=None, math="basic", major_knowledge_overlap=True, multi_knowledge=False, entry_year=2026, schedule=True, hs_language=None, minors=None, certificate=None,
             completed=None, transfer_units=0, next_year=None, next_term=None, hanover_start=None, transfer_core=None, transfer_courses=None,
             major2=None, track2=None, _inner=False, _t0=None, language=None, language_year=None, strategy="balanced",
             move_course=None, move_term=None, replace_course=None, with_course=None, edits=None, avoid_schedules=None, same_courses=False, current_schedule=None, _check_move=True, _check_suggestion=True, hanover_start_term="Fall", study_abroad_term=None, early_graduation=False, half_at_hanover=False, keep_open=None, _explore=None):
    """Run the engine for one major (and an optional second major). Returns (http_status, dict). Every input is checked against a fixed list before it reaches the engine."""
    request = dict(locals())
    current = None
    _t0 = _t0 or time.time()  # the second (inner) run gets only what is left of the function's 60 seconds (Dec 7 2026, ChatGPT review of PR #2)
    if major not in AUTO:
        return 400, {"error": f"There is no major called '{major}' in the 2026-27 catalogue. Choose a major from the list."}
    spec = json.load(open(spec_path(major)))
    tracks = list((spec.get("tracks") or {}).keys())
    if tracks and track not in tracks:
        return 400, {"error": f"{spec['name']} has several concentrations (tracks); choose one of: {', '.join(tracks)}.", "tracks": tracks}
    if not tracks:
        track = None
    if math not in MATH:
        return 400, {"error": "Math placement must be one of: not taken or not sure, Precalculus, Calculus."}
    if hs_language not in (None, "", "none", *LANG_NOTES):
        return 400, {"error": "Years of one language in high school must be 0 or 1, 2, or 3 or more."}
    if strategy not in ("balanced", "explore", "early"):
        return 400, {"error": "Choose a plan type: Balanced, Explore the major or One year early."}
    if strategy == "explore" and _explore is None and not _inner and not (edits or move_course or replace_course) and current_schedule is None:
        # Explore (owner decision Dec 18 2026): the Balanced plan's own courses, re-timed so that fewer major and minor units fall
        # before the declaration deadline (catalogue: the Friday before Winter Term break of sophomore year) and Year 1 is no heavier
        st, bal = run_plan(**{**request, "strategy": "balanced", "avoid_schedules": None, "_inner": True, "_t0": _t0})
        if st == 200 and int(bal["next_term"][0]) >= 3: return 422, {"error": "Explore the Major is for a student planning from Year 1 or 2. For your remaining years, use Balanced."}
        if st != 200 or bal.get("no_schedule_fit") or not bal.get("terms"): return st, bal
        by_deadline, year1 = _program_units(bal, 5), _program_units(bal, 3)
        if by_deadline < 1: return 422, {"error": "Explore isn't shown: your plan has no major or minor courses left through Year 2 Winter (the declaration deadline is the Friday before Winter Term break in Year 2" + (", February 26, 2027" if str(entry_year) == "2025" else "") + "), so there is nothing to make lighter. Use Balanced."}
        st, exp = run_plan(**{**request, "current_schedule": bal["current_schedule"], "same_courses": True, "_explore": [by_deadline - 1, year1], "_t0": _t0})  # Regenerate: another timing of the same courses
        if st != 200: return st, exp
        same = sorted(re.sub(r"@.*", "", c) for c in exp.get("current_schedule", [])) == sorted(re.sub(r"@.*", "", c) for c in bal["current_schedule"])
        # Explore never costs more than Balanced: no new extra-tuition or approval term, no new "may not run then" warning
        risk = lambda p: set(re.findall(r"[A-Z]{2,5} \d{3}", " ".join(l for l in p["plan_text"].split("\n") if re.match(r"\s*\d+\. (Term is an estimate|Ran in only one of the last two years|Not on the last two schedules|Runs every other year, year unknown):", l) or "not the expected year" in l)))
        new = {k: [t for t in exp[k] if t not in bal[k]] for k in ("tuition_terms", "approval_terms")}
        why = ("a lighter start here would mean extra tuition in " + ", ".join(new["tuition_terms"]) if new["tuition_terms"] else
               "a lighter start here would need your advisor's approval for an overload in " + ", ".join(new["approval_terms"]) if new["approval_terms"] else
               "a lighter start here would put " + ", ".join(sorted(risk(exp) - risk(bal))) + " in a term or year it may not run" if risk(exp) - risk(bal) else
               f"these programs' prerequisites leave no plan with fewer major and minor units through Year 2 Winter than the {by_deadline:g} in Balanced" if exp.get("no_schedule_fit") or not same or _program_units(exp, 5) > by_deadline - 1 + 1e-9 or _program_units(exp, 3) > year1 + 1e-9 else None)
        if why: return 422, {"error": f"Explore isn't shown: {why}. Use Balanced."}
        words = lambda t: f"Year {t[0]} {'May' if t[2:] == 'Spring' else t[2:]}"
        was, now = dict(c.split("@") for c in bal["current_schedule"]), dict(c.split("@") for c in exp["current_schedule"])
        moves = [f"{c} from {words(was[c])} to {words(now[c])}" for c in now if c in was and was[c] != now[c]]
        if not moves: return 422, {"error": "Explore isn't shown: it leaves every course in the same term, so there is no lighter schedule to show. Use Balanced."}
        exp["plan_text"] = add_note(exp["plan_text"], "What to do, and by when", "Explore moves " + (", ".join(moves[:-1]) + " and " if len(moves) > 1 else "") + moves[-1] + f". That leaves {_program_units(exp, 5):g} major and minor units through Year 2 Winter, against {by_deadline:g} in Balanced.")
        return st, exp
    if study_abroad_term not in (None, "", "3:Fall", "3:Winter"):
        return 400, {"error": "Study abroad is a junior-year term: Year 3, Fall or Winter. Spring is not an option, because students abroad in Winter stay through that May, which the plan keeps free."}
    if type(early_graduation) is not bool:
        return 400, {"error": "The one-year-early choice must be yes or no."}
    # Owner decision Dec 17, 2026: Hanover students abroad in Winter do not come back for May.
    study_abroad_may = study_abroad_term == "3:Winter"
    abroad = ([6 + ["Fall", "Winter", "Spring"].index(study_abroad_term[2:])] + ([8] if study_abroad_may else [])) if study_abroad_term else []
    if spec.get("no_term_plan") and (abroad or early_graduation or strategy == "early"):
        return 422, {"error": f"{spec['name']} follows a fixed course sequence set by the program, so its courses can't be moved here."}
    if language not in (None, "", "FRE", "GER", "SPA", "LAT", "GRE"):
        return 400, {"error": "Choose French, German, Spanish, Latin, Greek, or let the planner choose a language."}
    if language_year not in (None, "", 1, 2, "1", "2"):
        return 400, {"error": "The language sequence starts in Year 1 or 2."}
    if bool(move_course) != bool(move_term) or bool(replace_course) != bool(with_course) or (move_course and replace_course):
        return 400, {"error": "To edit a plan, give one course and its new term, or one course and its replacement."}
    if edits is not None and not isinstance(edits, list):
        return 400, {"error": "Send course edits as a list."}
    edits = list(edits or []) + ([{"move_course": move_course, "move_term": move_term}] if move_course else []) + ([{"replace_course": replace_course, "with_course": with_course}] if replace_course else [])
    if len(edits) > 20 or any(not isinstance(e, dict) for e in edits):
        return 400, {"error": "Send up to 20 course edits."}
    edits = [{k: course_code(v) if k in ("move_course", "replace_course", "with_course") and isinstance(v, str) else v for k, v in e.items()} for e in edits]
    move_course, replace_course, with_course = (course_code(c) if isinstance(c, str) else c for c in (move_course, replace_course, with_course))
    if any((bool(e.get("move_course")) == bool(e.get("move_term")) and bool(e.get("replace_course")) == bool(e.get("with_course"))) is False for e in edits):
        return 400, {"error": "Each edit needs a course and its new term, or a course and its replacement."}
    if any(bool(e.get("move_course")) == bool(e.get("replace_course")) for e in edits):
        return 400, {"error": "Each edit must be a move or a replacement."}
    if any(e.get("replace_course") == e.get("with_course") for e in edits if e.get("replace_course")):
        return 400, {"error": "Choose a different replacement course."}
    if any(e.get("move_term") and (not isinstance(e["move_term"], str) or not re.fullmatch(r"[1-4]:(Fall|Winter|Spring)", e["move_term"])) for e in edits):
        return 400, {"error": "Choose a year and term, such as Year 2 Fall, Winter or Spring."}
    for e in edits:
        t = e.get("move_term")
        if t and (int(t[0]) - 1) * 3 + ["Fall", "Winter", "Spring"].index(t[2:]) in abroad:
            return 422, {"error": f"{_term_words(t)} is set aside for study abroad, so no Hanover course can move there. Choose another term."}
        if t and strategy == "early" and t.startswith("4:"):
            return 422, {"error": "Year 4 is after the one-year-early target. Choose a term through Year 3 May."}
    edited_courses = [c for e in edits for c in (e.get("move_course"), e.get("replace_course"), e.get("with_course")) if c]
    catalogue = json.load(open(os.path.join(ROOT, "data/2026-27/catalogue-courses.json")))
    if "FY 101" in edited_courses:  # its catalogue entry is read since Dec 22 2026, so it is a known code; it is still not editable
        return 400, {"error": "FY 101, the First-Year Seminar, is always in your first term at Hanover, so it can't be moved, swapped or added. Choose another course from your plan."}
    unknown = next((c for c in edited_courses if not isinstance(c, str) or c not in catalogue), None)
    if unknown is not None:
        return 400, {"error": f"{unknown} is not a course in Hanover's 2026-27 catalogue. Use a listed Hanover course code such as ECO 113 for an edit."}
    avoid_schedules = [] if avoid_schedules is None else avoid_schedules
    if not isinstance(avoid_schedules, list) or len(avoid_schedules) > 12 or any(not isinstance(row, list) or not 1 <= len(row) <= 80 or any(not isinstance(item, str) or not re.fullmatch(r"[A-Z]{2,5} \d{3}[A-Z]?(?: \(\d+/\d+\))?@[1-4]:(Fall|Winter|Spring)", item) for item in row) for row in [*avoid_schedules, *([] if current_schedule is None else [current_schedule])]):
        return 400, {"error": "Send up to 12 prior schedules and the current schedule, each as a list of courses with their terms."}
    if avoid_schedules and not _explore: current_schedule = None  # Regenerate deliberately chooses a different plan.
    if spec.get("no_term_plan") and any(e.get("move_course") for e in edits):
        reason = f"{spec['name']} follows a fixed course sequence set by the program, so its courses can't be moved here."
        return 422, {"error": reason, "reason": reason, "earliest_term": None}
    if current_schedule is None and _check_move and not _inner and edits and not avoid_schedules:
        status, current = run_plan(**{**request, "edits": edits[:-1], "move_course": None, "move_term": None, "replace_course": None, "with_course": None, "_check_move": False, "early_graduation": False, "_t0": _t0})
        if status != 200: return status, current
        current_schedule = current["current_schedule"]
    baseline = dict(item.split("@") for item in current_schedule or [])
    moved = [e["move_course"] for e in edits if e.get("move_course")]
    duplicate = next((c for c in moved if moved.count(c) > 1 and not (request.get("current_schedule") and any(e.get("move_course") == c and e.get("move_term") == baseline.get(c) for e in edits))), None)
    if duplicate:
        reason = f"{duplicate} is moved twice in one request; keep one move."
        return 422, {"error": reason, "reason": reason, "earliest_term": None}
    edits = [e for i, e in enumerate(edits) if not any((e.get("move_course") or e.get("replace_course")) == (later.get("move_course") or later.get("replace_course")) for later in edits[i + 1:])]
    if _check_move and baseline:
        code = next((c for c in moved if c not in baseline and c not in {e.get("with_course") for e in edits}), None)
        if code:
            reason = f"{code} isn't in your plan, so there is nothing to move."
            return 422, {"error": reason, "reason": reason, **({"detail": f"{code} is not in the remaining plan: it is already completed."} if code in (current or {}).get("completed", []) else {})}
    last = edits[-1] if edits else {}
    if _check_move and baseline and last.get("replace_course"):
        if last["with_course"] in baseline:
            reason = f"{last['with_course']} is already in your plan, in {_term_words(baseline[last['with_course']])}. Choose a different course."
            return 422, {"error": reason, "reason": reason, "change_refused": True}
        if last["replace_course"] not in baseline:
            reason = f"{last['replace_course']} isn't in your plan, so there is nothing to swap. Choose a course from your plan."
            return 422, {"error": reason, "reason": reason, "change_refused": True}
    if replace_course and replace_course == with_course:
        return 400, {"error": "Choose a different replacement course."}
    if move_term and not re.fullmatch(r"[1-4]:(Fall|Winter|Spring)", move_term):
        return 400, {"error": "Choose a year and term, such as Year 2 Fall, Winter or Spring."}
    # a second major (catalogue p.12: up to two Bachelor of Arts majors; rules in data/2026-27/double-majors.json)
    major2 = major2 or None
    spec2 = None
    if major2 is not None:
        if major2 not in AUTO:
            return 400, {"error": f"There is no second major called '{major2}' in the 2026-27 catalogue. Choose a major from the list."}
        if major2 == major:
            return 400, {"error": "The second major is the same as the first. Choose a different one, or leave it empty."}
        if not (major.endswith("-ba") and major2.endswith("-ba")):
            return 400, {"error": "Two majors are planned only when both are Bachelor of Arts majors. The catalogue says students pursuing a BS major will not be allowed "
                                  "to complete two majors (p.8), while another page mentions dual BA/BS degrees (p.12); ask the Registrar which applies."}
        spec2 = json.load(open(spec_path(major2)))
        tracks2 = list((spec2.get("tracks") or {}).keys())
        if tracks2 and track2 not in tracks2:
            return 400, {"error": f"The second major, {spec2['name']}, has several concentrations (tracks); choose one of: {', '.join(tracks2)}.", "tracks2": tracks2}
        if not tracks2: track2 = None
        if any(set(b["majors"]) == {major, major2} for b in DOUBLE["barred_pairs"]):
            return 400, {"error": "The catalogue does not allow a Biochemistry major together with a Chemistry or Biology major (catalogue p.65). Choose a different second major for Biochemistry, or take Chemistry or Biology without Biochemistry."}
        if any({b["major"], b["with"]} == {major, major2} and b["track"] in (track, track2) for b in DOUBLE["barred_tracks"]):
            return 400, {"error": "The catalogue does not allow this pair of majors: students cannot double major in Biology, Biochemistry, Geology, Chemistry or Physics "
                                  "and a correlated Environmental Science track (p.108). Choose a different Environmental Science track or a different major."}
    else:
        track2 = None
    if not _whole(entry_year): return 400, {"error": "The start year must be a fall such as Fall 2026."}
    try:
        entry_year = int(entry_year)
    except (TypeError, ValueError):
        return 400, {"error": "The start year must be a fall such as Fall 2026."}
    if not 2022 <= entry_year <= 2030:
        return 400, {"error": "The start year must be a fall between 2022 and 2030."}
    if isinstance(minors, str): minors = [minors]
    minors = [m for m in (minors or []) if m]
    if len(minors) > 2:
        return 400, {"error": "The catalogue allows up to two minors."}
    if len(set(minors)) != len(minors):
        return 400, {"error": "The same minor was chosen twice."}
    for mn in minors:
        if mn not in MINORS:
            return 400, {"error": f"There is no minor called '{mn}' in the 2026-27 catalogue. Choose a minor from the list."}
        d = json.load(open(MINORS[mn]))
        if major2 in d.get("not_with_majors", []):
            return 400, {"error": f"The {d['name']} minor cannot go with the second major (same discipline, or a rule in the catalogue). Choose a different minor."}
        if major in d.get("not_with_majors", []):
            if major == "biochemistry-ba" and d.get("not_with_majors_source"):  # a stated rule, not the same-discipline rule
                return 400, {"error": f"The {d['name']} minor cannot go with the Biochemistry major. {d['not_with_majors_source']}"}
            return 400, {"error": f"The {d['name']} minor is in the same discipline as this major. The catalogue says: \"A student may not elect a minor in the discipline in which he or she is majoring.\" (p.12)"}
    # keep_open: up to three majors or minors the student wants to keep open (Core choices that also count for them, same free count)
    keep_open = [str(k).strip() for k in (keep_open if isinstance(keep_open, list) else str(keep_open or "").split(",")) if str(k).strip()]
    _pname = lambda k: json.load(open(spec_path(k) if k in AUTO else MINORS[k]))["name"].split(" (")[0] if k in AUTO or k in MINORS else k
    if len(keep_open) > 3:
        return 400, {"error": f"The planner can keep up to three fields open at once. You named {(['four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'] + [str(n) for n in range(11, 100)])[len(keep_open) - 4]}: {', '.join(_pname(k) for k in keep_open)}. Which three matter most to you right now?"}
    for k in keep_open:
        if k not in AUTO and k not in MINORS: return 400, {"error": f"There is no major or minor called '{k}' in the 2026-27 catalogue. Choose a major or minor from the list."}
        if k in (major, major2, *minors): return 400, {"error": f"{_pname(k)} is already one of your programs. Name a different major or minor."}
    certificate = certificate or None
    if certificate is not None and certificate not in CERTS:
        return 400, {"error": f"Unknown certificate '{certificate}'. Choose the certificate from the list."}
    # a student who has already started: completed (or in-progress) courses, other accepted credit, and the next term to plan
    done = parse_courses(completed)
    for e in edits:
        if e.get("replace_course") in done: return 422, {"error": f"{e['replace_course']} is already completed, so it cannot be replaced."}
    for pair in json.load(open(os.path.join(ROOT, "data/2026-27/cross-listed.json"))):
        if set(pair["courses"]) <= set(done): return 400, {"error": f"{' and '.join(pair['courses'])} are the same course; list it once."}
    bad = [c for c in done if not CODE.match(c)]
    if bad:
        return 400, {"error": f"These are not course codes like ECO 113: {', '.join(bad)}. Enter credit with no Hanover course number as other credit, in units."}
    # a department Hanover does not have (ZZZ 999) is a typo, not credit; an older-catalogue course of a real department still counts
    depts = {k.split()[0] for k in catalogue} | set(re.findall(r'"([A-Z]{2,5}) \d{3}', open(os.path.join(ROOT, "data/2026-27/pathways.json")).read())) | {"FY"}
    unknown = [c for c in dict.fromkeys(done) if c.split()[0] not in depts]
    if unknown:
        return 400, {"error": f"{', '.join(unknown)} {'is not a Hanover course' if len(unknown) == 1 else 'are not Hanover courses'} in the 2026-27 catalogue. Check the code. If it's credit from another school with no Hanover number, enter it as other credit, in units."}
    try:
        transfer_units = float(transfer_units or 0)
    except (TypeError, ValueError):
        return 400, {"error": "Other credit must be a number of course units, such as 2 or 1.5."}
    if transfer_units < 0: return 400, {"error": "Other credit can't be less than 0 units. Enter 0 if there is none."}
    # transfer students: Core areas their accepted transfer credit fills (1 unit each), which completed courses were taken
    # elsewhere (for the half-at-Hanover rule), and the fall they first enrolled at Hanover (their catalogue year)
    tcore = [a.strip().upper() for a in (transfer_core if isinstance(transfer_core, list) else str(transfer_core or "").split(",")) if a.strip()]
    badc = [a for a in tcore if a not in CORE_CODES]
    if badc:
        return 400, {"error": f"These are not Hanover Core area codes: {', '.join(badc)}. Use {', '.join(sorted(CORE_CODES))} (catalogue PDF p.28), one per unit of transferred credit."}
    _cu = json.load(open(os.path.join(ROOT, "data/2026-27/catalogue-courses.json")))
    given = parse_courses(transfer_courses)  # a part-unit course (a practicum, 0.25) counts each time it was taken elsewhere; a full course counts once (catalogue p.15)
    tcourses = [c for i, c in enumerate(given) if given[:i].count(c) < (done.count(c) if (_cu.get(c) or {}).get("units", 1.0) < 1 else 1)]
    if [c for c in tcourses if c not in done]:
        return 400, {"error": f"These transferred courses must also be in the list of completed courses (enter each as the Hanover course it was accepted as): {', '.join(c for c in tcourses if c not in done)}."}
    # named courses taken elsewhere count too (Dec 5 2026, ChatGPT review: 12 units plus 8 named courses left 15.25 at Hanover)
    away = transfer_units + len(tcore) + sum((_cu.get(c) or {}).get("units", 1.0) for c in tcourses)
    if not 0 <= away <= 18:
        return 400, {"error": f"Credit from other schools comes to {away:g} units (other credit, transferred Core areas and transferred courses together); at most 18 can count, because Hanover requires at least 17 of the 35 units to be earned at Hanover (catalogue p.7). Ask the Registrar which 18 units will count, then plan again with that number."}
    if not _whole(hanover_start): return 400, {"error": "The first fall at Hanover must be a year such as 2026."}
    try:
        hanover_start = int(hanover_start) if hanover_start not in (None, "") else entry_year
    except (TypeError, ValueError):
        return 400, {"error": "The first fall at Hanover must be a year such as 2026."}
    if hanover_start_term not in ("Fall", "Winter"): return 400, {"error": "The first term at Hanover must be Fall or Winter. Give the fall of that school year as the first fall at Hanover."}
    if not entry_year <= hanover_start <= entry_year + 3:
        return 400, {"error": f"The first fall at Hanover ({hanover_start}) must be between the fall the student started college ({entry_year}) and three years later."}
    if next_year is None and next_term is None and not done and not transfer_units and not tcore:
        start = "1:Fall"
    else:
        if not _whole(next_year) or next_year in (0, "0"): return 400, {"error": "The next term to plan must be in Year 1, 2, 3 or 4."}
        try:
            ny = int(next_year or 1)
        except (TypeError, ValueError):
            return 400, {"error": "The next term to plan must be in Year 1, 2, 3 or 4."}
        nt = TERMS.get(str(next_term or "fall").strip().lower())
        if ny not in (1, 2, 3, 4) or not nt:
            return 400, {"error": "The next term to plan needs a year (1 to 4) and a term: Fall, Winter or Spring."}
        start = f"{ny}:{nt}"
    if entry_year < 2026:  # a student already at Hanover: the next term to plan must be in 2026-27 or later
        if start == "1:Fall":
            return 400, {"error": f"A student who started in Fall {entry_year} has already begun: give the next term to plan and the courses completed."}
        if entry_year + int(start.split(":")[0]) - 1 < 2026:
            return 400, {"error": f"Year {start.split(':')[0]} of a Fall {entry_year} start is before 2026-27, so it has passed. Choose the next term the student has not started."}
    if (entry_year + int(start.split(":")[0]) - 1, {"Fall":0,"Winter":1,"Spring":2}[start.split(":")[1]]) < (hanover_start, 1 if hanover_start_term == "Winter" else 0):
        return 400, {"error": "The first term at Hanover cannot be later than the next term to plan."}
    if strategy == "explore" and int(start.split(":")[0]) >= 3:
        return 422, {"error": "Explore the Major is for a student planning from Year 1 or 2. For your remaining years, use Balanced."}
    start_index = (int(start[0]) - 1) * 3 + ["Fall", "Winter", "Spring"].index(start[2:])
    if abroad and min(abroad) < start_index:
        return 400, {"error": f"Study abroad in {_term_words(study_abroad_term)} is before the next term to plan ({_term_words(start)}). Choose a junior-year term still ahead."}
    # Owner decision Dec 17, 2026: transfer students may ask for the one-year-early plan too.
    early_reason = "One Year Early is available through junior standing. This senior request will use the standard graduation timeline." if start_index >= 9 else None
    if strategy == "early" and early_reason: return 422, {"error": early_reason}
    cmd = [sys.executable, "engine/optimize.py", spec_path(major), f"--math={math}", f"--entry-year={entry_year}"] + [f"--minor={MINORS[m]}" for m in minors]
    if done: cmd.append("--done=" + ",".join(done))
    if transfer_units: cmd.append(f"--transfer-units={transfer_units:g}")
    if tcore: cmd.append("--transfer-core=" + ",".join(tcore))
    if tcourses: cmd.append("--transfer-courses=" + ",".join(tcourses))
    if half_at_hanover and tcourses: cmd.append("--half-at-hanover")
    if hanover_start != entry_year or hanover_start_term == "Winter": cmd.append(f"--hanover-start={hanover_start}")
    cmd.append(f"--hanover-start-term={hanover_start_term}")
    if start != "1:Fall": cmd.append(f"--start={start}")
    if certificate: cmd.append(f"--certificate={CERTS[certificate]}")
    cmd += [f"--keep-open={spec_path(k) if k in AUTO else MINORS[k]}" for k in keep_open]
    if track: cmd.append(f"--track={track}")
    if major2: cmd.append(f"--major2={spec_path(major2)}")
    if track2: cmd.append(f"--track2={track2}")
    if language: cmd.append(f"--language={language}")
    if language_year: cmd.append(f"--language-year={language_year}")
    if _explore: cmd += ["--explore-cap=" + json.dumps(_explore), "--no-second-look"]
    if strategy == "early": cmd.append("--early-graduation")
    cmd += [f"--abroad={t}" for t in abroad]
    for edit in edits:
        if edit.get("move_course"): cmd += [f"--force-course={edit['move_course']}", f"--move={edit['move_course']}@{edit['move_term']}"]
        if edit.get("replace_course"): cmd += [f"--exclude-course={edit['replace_course']}", f"--force-course={edit['with_course']}"]
    for row in avoid_schedules: cmd.append("--avoid-schedule=" + json.dumps(row, separators=(",", ":")))
    if current_schedule: cmd.append("--current-schedule=" + json.dumps(current_schedule))
    if same_courses: cmd.append("--same-courses")
    if not major_knowledge_overlap: cmd.append("--no-major-knowledge-overlap")
    if multi_knowledge: cmd.append("--multi-knowledge")
    if _inner and not major_knowledge_overlap: cmd.append("--no-second-look")  # the "if the answer is no" run gives only numbers (free classes, fit, units without a term; never the course names); the search for a better order would take the same time again
    if not schedule: cmd.append("--no-schedule")
    import tempfile, uuid
    plan_json = os.path.join(tempfile.gettempdir(), f"hcplan-{uuid.uuid4().hex}.json")  # one file per request: two identical requests at once must not share it
    cmd.append(f"--plan-json={plan_json}")
    cmd.append(f"--budget={max(.1, 45 - (time.time() - _t0) - .5)}")
    def search_timeout(output="", work_limit=False):
        names = [spec["name"]] + ([spec2["name"]] if spec2 else []) + [json.load(open(MINORS[m]))["name"] for m in minors]
        total = re.search(r"units used = ([\d.]+)", output)
        extra = f" These programs need {float(total[1]):g} units, {float(total[1])-35:g} more than the 35-unit degree minimum." if total and float(total[1])>35 else ""
        limit = "the fixed search-work limit" if work_limit else "the 45-second request budget"
        return 504, {"error": "The term search for " + " + ".join(names) + " reached " + limit + " before it could verify a timetable." + extra + " " + ("Remove one minor and plan again, or ask your advisor about a summer course or a later graduation term." if minors else "Try one major at a time, or ask your advisor to check a summer course or later graduation term." if major2 else "Ask your advisor to check the remaining course sequence, summer courses or a later graduation term.")}

    try:
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=max(1, min(45, 45 - (time.time() - _t0))), env={**os.environ, "PYTHONHASHSEED": "0"})  # same inputs -> same plan every time
    except subprocess.TimeoutExpired:
        return search_timeout()
    if r.returncode == 0 and "OVERLOAD-ROOM-RETRY" in r.stderr and os.path.exists(plan_json) and json.load(open(plan_json)).get("no_schedule_fit"):
        left = 45 - (time.time() - _t0)  # the retry gets only what is left of the same 45 seconds, so one request stays inside Vercel's 60
        try: retry = subprocess.run([x for x in cmd if not x.startswith(("--budget=", "--plan-json="))] + [f"--budget={max(.1, left - .5)}", f"--plan-json={plan_json}.retry", "--no-overload-retry"], cwd=ROOT, capture_output=True, text=True, timeout=left, env={**os.environ, "PYTHONHASHSEED": "0"}) if left >= 1 else None  # the heavier load found no term plan either: give the plain refusal
        except subprocess.TimeoutExpired: retry = None
        if retry and retry.returncode != 124 and "HC_SEARCH_LIMIT:" not in retry.stderr:  # the retry finished: its answer (a plan, or the plain refusal) replaces the first run's
            r = retry
            if os.path.exists(plan_json + ".retry"): os.replace(plan_json + ".retry", plan_json)
        elif os.path.exists(plan_json + ".retry"): os.remove(plan_json + ".retry")  # out of time for the retry: the first run's own answer (its reason why no plan fits) stands, not a time-out
    if r.returncode == 124 or "HC_SEARCH_LIMIT:" in r.stderr: return search_timeout(r.stdout)
    if "HighsModelStatus.kSolutionLimit" in r.stderr: return search_timeout(r.stdout, work_limit=True)
    m = re.search(r"units used = ([\d.]+).*FREE COURSES = ([\d.-]+)", r.stdout)
    if m and r.returncode != 0:  # the engine stopped part-way: the plan text would be cut off (no notes), so it is not shown
        return 500, {"error": "The planner stopped before finishing this plan. Please tell your advisor or try another choice.", "detail": r.stderr.strip().split("\n")[-1][:200]}
    if not m:
        required = set(done) | {c for sp, tr in [(spec, track), *([(spec2, track2)] if spec2 else []), *[(json.load(open(MINORS[mn])), None) for mn in minors]] for sl in (sp.get("common") or sp.get("slots") or []) + (sp.get("tracks") or {}).get(tr, []) if sl.get("type") == "all" for c in sl.get("courses", [])}
        dependencies = json.load(open(os.path.join(ROOT, "data/2026-27/prerequisites.json"))); implied = {}
        while True:
            extra = {g[0]:c for c in required for g in dependencies.get(c, {}).get("all_of", []) if len(g) == 1 and g[0] not in required and not g[0].startswith("placement:")}
            if not extra: break
            required.update(extra); implied.update(extra)
        conflict = next((r for r in json.load(open(os.path.join(ROOT, "data/2026-27/exclusions.json")))["pairs"] if set(r["courses"]) <= required and not set(r["courses"]) <= set(done) and not ("not open" in r["catalogue"].lower() and r["entry"] in done)), None)
        if conflict: return 422, {"error": " ".join(f"{implied[c]} requires {c}." for c in conflict["courses"] if c in implied) + " " + f"The required courses {' and '.join(conflict['courses'])} conflict: {conflict['entry']} — {conflict['catalogue']} Choose a different minor or ask the Registrar whether the stated prior-credit restriction permits these courses in the opposite order."}
        sb = re.search(r"SCHEDULE-BLOCKED: these programs need (.*?), which", r.stderr)
        if sb:  # owner rule (Dec 1 2026): the final 2026-27 schedule is a hard limit
            return 422, {"error": f"Every term left is in 2026-27, and with the Registrar's final 2026-27 schedule this program cannot be finished by the end "
                                  f"of 2026-27. The courses that do not fit: {sb.group(1)}. Ask the advisor and the department about a substitute, "
                                  "a course elsewhere, or a later graduation term."}
        if half_at_hanover and tcourses and "Infeasible" in r.stderr:
            return 422, {"error": "The planner can't get half of each major's and minor's courses to Hanover by adding courses. Too many of the courses taken elsewhere are required by name, and the planner won't plan a second statistics course for a student who transferred one. Ask the Registrar and the department how the 50 percent rule applies to you."}
        if major2 and "Infeasible" in r.stderr and not (done or transfer_units):  # the solver proved these two majors cannot both be met
            return 422, {"error": "The planner finds no way to complete both of these majors together: each must have at least 7 courses that count for no other "
                                  "program (catalogue p.12), and these two share too much or use courses that cannot both count. Choose a different second major, or ask the advisor."}
        if (done or transfer_units) and "Infeasible" in r.stderr:  # the solver proved there is no plan; any other stop is our fault, not the student's
            return 422, {"error": "With these completed courses the planner finds no way to finish this major (and the Core and any chosen minor). "
                                  "A completed course may close one the program requires (for example \"not open to students with credit in ...\"), "
                                  "or the requirements cannot all be met. Check the completed list with the advisor.", "detail": r.stderr.strip().split("\n")[-1][:200]}
        if edits:
            why = "That change doesn't fit with your required courses, prerequisites and terms. Ask your advisor whether another course can count instead."
            return 422, {"error": f"{_opening(edits, baseline)} {why} Your plan hasn't changed.", "reason": why, "change_refused": True, "detail": r.stderr.strip().split("\n")[-1][:200]}
        if language and ("Infeasible" in r.stderr or "LANGUAGE-BLOCKED" in r.stderr):  # only when the solver proved it; any other stop is a failure, not a reason
            return 422, {"error": "The planner finds no plan that fits your required courses, prerequisites and terms with these choices. Try another language or minor, or ask your advisor.", "detail": r.stderr.strip().split("\n")[-1][:200]}
        return 500, {"error": "The planner could not solve this major.", "detail": r.stderr.strip().split("\n")[-1][:200]}
    # independent oracle (tests/oracle/check_plan.py): every plan is re-checked from the data before a student sees it
    oracle_problems = None
    plan_rec = {}
    try:
        sys.path.insert(0, os.path.join(ROOT, "tests", "oracle"))
        from check_plan import check as oracle_check
        plan_rec = json.load(open(plan_json))
        oracle_problems = oracle_check(plan_rec, r.stdout)
        os.remove(plan_json)
    except Exception as e:  # the oracle itself failed: say so rather than pass the plan silently
        oracle_problems = [f"oracle could not run: {type(e).__name__}: {e}"]
    if oracle_problems:
        return 500, {"error": "The planner made a plan that the independent checker rejects, so it is not shown. Please tell your advisor or try another choice.",
                     "checker_problems": oracle_problems[:10]}
    if plan_rec.get("no_schedule_fit") and plan_rec.get("schedule_failure", "").startswith("These courses cannot be finished"):
        return 422, {"error": plan_rec["schedule_failure"]}
    if (abroad or strategy == "early") and plan_rec.get("no_schedule_fit") and not edits:  # a refused change is explained below, with its checked earliest term
        reason = plan_rec.get("schedule_failure")
        if abroad and _check_suggestion:
            status, plain = run_plan(**{**request, "study_abroad_term": None, "early_graduation": False, "_t0": _t0, "_inner": True})
            if status == 200 and not plain.get("no_schedule_fit"):
                labels = " and ".join(f"{['Fall', 'Winter', 'May'][t % 3]} {entry_year + t // 3 + (t % 3 != 0)}" for t in abroad)
                reason = f"Study abroad leaves no room for major courses in {labels}. Change your graduation term or study-abroad choice and try again."
                for term in ("3:Fall", "3:Winter"):
                    if term == study_abroad_term or time.time() - _t0 >= 43: continue
                    st, alternative = run_plan(**{**request, "study_abroad_term": term, "early_graduation": False, "_t0": _t0, "_inner": True, "_check_suggestion": False})
                    if st == 200 and not alternative.get("no_schedule_fit"):
                        reason += f" Study abroad in Year 3 {term[2:]} works."
                        break
            elif plain.get("error"): reason = plain["error"]
            elif plain.get("no_schedule_fit"): reason = plain.get("schedule_failure") or reason
        if strategy == "early": reason = reason.replace("four-year", "three-year").replace("four years", "three years")
        return 422, {"error": reason, "reason": reason}
    if avoid_schedules and plan_rec.get("no_schedule_fit"):
        return 422, {"error": "No different valid term plan was found for this option. The plan already shown is unchanged."}
    if (edits or language_year == 2 or language_year == "2") and plan_rec.get("no_schedule_fit"):
        reason = plan_rec.get("schedule_failure") or "Several course rules (terms offered, prerequisites, class times or term loads) conflict together, so no single rule can be named."
        earliest_term = None
        suggestion = re.search(r" The earliest term that works is Year ([1-4]) (Fall|Winter|Spring)\.", reason)
        if suggestion and edits and edits[-1].get("move_course") and baseline.get(edits[-1]["move_course"]) == ":".join(suggestion.groups()):
            reason = reason.replace(suggestion.group(), " Its current term is the earliest that works."); suggestion = None  # no button that moves it where it already is
        if suggestion and _check_suggestion and edits and edits[-1].get("move_course") and baseline.get(edits[-1]["move_course"]) != edits[-1]["move_term"]:
            trial = [*edits[:-1], {**edits[-1], "move_term": ":".join(suggestion.groups())}]
            status, checked = run_plan(**{**request, "edits": trial, "move_course": None, "move_term": None, "replace_course": None, "with_course": None, "_check_move": False, "_check_suggestion": False, "_t0": _t0})
            if status != 200 or not checked.get("checked_by_oracle"): reason = reason.replace(suggestion.group(), "")
            else: earliest_term = ":".join(suggestion.groups())
        elif suggestion: reason = reason.replace(suggestion.group(), "")
        if reason.startswith("It leaves too little time") and edits and edits[-1].get("move_course") in baseline: reason += " Its current term works."
        if strategy == "early": reason = reason.replace("four-year", "three-year").replace("four years", "three years")
        if not edits: return 422, {"error": reason, "reason": reason}
        return 422, {"error": f"{_opening(edits, baseline)} {reason} Your plan hasn't changed.", "reason": reason, "earliest_term": earliest_term, "change_refused": True}
    sys.path.insert(0, os.path.join(ROOT, "engine"))
    from plan_text import thesis_text, WINTER_LOAD_NOTE
    thesis_records = [{**r_, "text": thesis_text(r_)} for r_ in plan_rec.get("two_theses", [])]
    auto = json.load(open(AUTO[major]))
    unmodelled = unmodelled_lines(major, track, minors, bool(major2)) + (unmodelled_lines(major2, track2, minors, True) if major2 else 0)
    # a chosen minor's own lines the planner does not check also make the free count an upper limit (GPT audit Dec 1 2026)
    minor_unmodelled = sum(len(json.load(open(MINORS[mm])).get("unparsed", [])) for mm in minors)
    titles = course_titles(re.findall(r"^([A-Z]{2,5} \d{3}[A-Z]?)\s", r.stdout, re.M))
    for code, lab in re.findall(r"^PLACEHOLDER ([A-Z]{2,5} \d{3}): (.*)$", r.stdout, re.M):
        titles[code] = lab
    labels = dict(re.findall(r"^SHOWN AS ([A-Z]{2,5} \d{3}): (.*)$", r.stdout, re.M))  # unnamed courses: the name a reader sees ("Focus course 1 of 4")
    over = re.search(r"need about ([\d.]+) more Fall/Winter units", r.stdout)
    # the terms that need the advisor's approval and the terms that cost extra tuition: the plan's own record, which the checker
    # has just matched against the term totals (Dec 6 2026, ChatGPT review: this was read from one exact sentence of the plan text)
    approval_terms = [f"{r_['kind']} {r_['calendar']}" for r_ in plan_rec.get("load_approval", [])]
    tuition_terms = [f"Winter and Spring {r_['calendar']}" if r_["kind"] == "Winter" else f"{r_['kind']} {r_['calendar']}" for r_ in plan_rec.get("load_tuition", [])]  # a Winter entry means that Winter and the Spring after it
    # Nursing 1+2+1: what still has no term (Dec 5 2026, ChatGPT review: the overlap reading was said to fit with 3 required and 3.5 own-choice units unplaced)
    up = re.search(r"^PATHWAY UNPLACED: ([\d.]+) required units \((.*?)\); ([\d.]+) free units$", r.stdout, re.M)
    unplaced = {"required_units": float(up.group(1)), "required": [c for c in up.group(2).split(", ") if c], "free_units": float(up.group(3))} if up else None
    has_terms = bool(re.search(r"^\s+Year 1 Fall", r.stdout, re.M))
    if approval_terms or tuition_terms or has_terms: over = None  # a four-year term plan exists (perhaps with heavier terms or a few units past 35)
    beyond35 = re.search(r"this plan totals about ([\d.]+) units", r.stdout)
    minor_names = [json.load(open(MINORS[m]))["name"] for m in minors]
    plan_text = "\n".join(l for l in r.stdout.split("\n") if not l.startswith(("Running HiGHS", "Includes third-party", "PLACEHOLDER ", "SHOWN AS ", "PATHWAY UNPLACED: ")))
    for mn in minors:
        md = json.load(open(MINORS[mn]))
        for mid, sp in ((major, spec), (major2, spec2)):
            if mid in md.get("same_discipline_question_majors", []): plan_text = add_note(plan_text, "What to do, and by when", f"The catalogue does not allow a minor in the same discipline as the major. Whether the {md['name']} minor and the {sp['name']} major count as the same discipline needs the Registrar's confirmation. Ask before you declare the minor.")
    if hs_language in LANG_NOTES and re.search(r"^ADVISOR NOTES\s*$", plan_text, re.M):
        plan_text = add_note(plan_text, "What to do, and by when", LANG_NOTES[hs_language])
    plan_text = plan_text.replace("--multi-knowledge", "multi_knowledge = true")
    alt = None
    free_now = float(m.group(2)); over_now = float(over.group(1)) if over else 0
    _args = (completed, transfer_units, next_year, next_term, hanover_start, transfer_core, transfer_courses, major2, track2)
    _gap = "If the answer is no, you need other Core courses and have fewer classes left for your own choice."
    if major_knowledge_overlap and not _inner and _gap in plan_text:
        # put the other reading's number in the note itself (Dec 4 2026: the note pointed to "the figure" for that case, which was nowhere)
        st3, b3 = run_plan(major, track, math, False, multi_knowledge, entry_year, schedule, hs_language, minors, certificate, *_args, _inner=True, _t0=_t0, hanover_start_term=hanover_start_term, language=language, language_year=language_year, strategy=strategy, edits=edits, study_abroad_term=study_abroad_term, half_at_hanover=half_at_hanover)
        if st3 == 200:
            f3 = b3["free_courses"]
            plan_text = plan_text.replace(_gap, f"If the answer is no, you need other Core courses: this plan would leave "
                                          + (f"{f3:g} elective units instead of {free_now:g}" if f3 >= 0 else f"no elective units (it would need {-f3:g} more than the 35), instead of {free_now:g}")
                                          + ("" if b3["over_four_years"] == 0 and not ((b3.get("unplaced") or {}).get("required_units") or (b3.get("unplaced") or {}).get("free_units")) else ", and it would not fit in four years at a normal load") + ".")
        else:  # the other reading's run failed or ran out of time: say so instead of leaving the question without a number
            plan_text = plan_text.replace(_gap, _gap + " The alternative Core reading could not be calculated just now within the remaining 45-second request budget; ask your advisor to check that reading separately.")
    if (free_now < 0 or over_now > 0) and not major_knowledge_overlap and not _inner:
        # the cautious reading does not fit: also show what happens if the Registrar lets courses count for both
        st2, b2 = run_plan(major, track, math, True, multi_knowledge, entry_year, schedule, hs_language, minors, certificate,
                           *_args, _inner=True, _t0=_t0, hanover_start_term=hanover_start_term, language=language, language_year=language_year, strategy=strategy, edits=edits, study_abroad_term=study_abroad_term, half_at_hanover=half_at_hanover)  # same student, only the overlap reading changes
        if st2 == 200:
            u2 = b2.get("unplaced") or {"required_units": 0, "required": [], "free_units": 0}
            alt = {"free_courses": b2["free_courses"], "unplaced": b2.get("unplaced"),
                   "fits_four_years": not b2.get("no_schedule_fit") and b2["over_four_years"] == 0 and b2["free_courses"] >= 0 and u2["required_units"] == 0 and u2["free_units"] == 0}
    terms = plan_rec.get("terms") or (plan_rec.get("pathway") or {}).get("terms") or []
    signature = [f"{c}@{t['year']}:{t['kind'].replace('/May', '')}" for t in terms for c in t["courses"]]
    def positions(items):
        out = {}
        for item in items:
            c, t = item.split("@"); c = re.sub(r" \(\d+/\d+\)$", "", c)
            if c not in done and (int(t[0]), ["Fall", "Winter", "Spring"].index(t[2:])) >= (int(start[0]), ["Fall", "Winter", "Spring"].index(start[2:])): out.setdefault(c, []).append(t)
        return {c: sorted(ts) for c, ts in out.items()}
    before, after = positions(current_schedule or []), positions(signature)
    also_changed = [{"course": c, "from": before.get(c, []), "to": after.get(c, [])} for c in sorted(before.keys() | after.keys()) if current_schedule and not _explore and c not in edited_courses and before.get(c) != after.get(c)]
    label = lambda c: labels.get(c, (plan_rec.get("placeholders", {}).get(c) or {}).get("label", c))
    term_label = lambda ts: ", ".join(f"Year {t[0]} {t[2:]}" for t in ts)
    messages, dropped, added, parts = [], [], [], []  # parts: the same changes as phrases, for the one-sentence swap confirmation
    targets = {e.get("move_term") for e in edits if baseline.get(e.get("move_course")) != e.get("move_term")}
    for change in also_changed:
        c, old, new = change["course"], change["from"], change["to"]
        if old and new: messages.append((f"To make room, {label(c)} moved" if targets.intersection(old) else f"Also moved: {label(c)}") + f" from {term_label(old)} to {term_label(new)}."); parts.append(f"{label(c)} moved from {term_label(old)} to {term_label(new)}")
        elif old: dropped.append(c)
        else: added.append(c)
    core = json.load(open(os.path.join(ROOT, "data/2026-27/core-map.json")))["courses"]
    replacements = plan_rec.get("replacement_choices", {})
    for c in list(dropped):
        replacement = next((n for n in added if n in replacements.get(c, []) or any(set(["SM", "SL"] if g["area"] == "SMSL" else [g["area"]]).intersection(core.get(c, {}).get("areas", [])) and n in g["courses"] for g in plan_rec.get("core_groups", []))), None)
        if replacement: messages.append(f"{label(c)} was swapped for {label(replacement)}."); parts.append(f"{label(c)} was swapped for {label(replacement)}"); dropped.remove(c); added.remove(replacement)
    if dropped or added: messages.append("Also changed: " + ", ".join([*(f"{label(c)} dropped" for c in dropped), *(f"{label(c)} added" for c in added)]) + ".")
    free_before = current["free_courses"] if current else plan_rec.get("baseline_free")
    free_change = max(0, free_before - free_now) if free_before is not None else 0
    if free_change: messages.append(f"This change leaves you {free_change:g} fewer elective units ({free_before:g} → {free_now:g}).")
    swap = edits[-1] if edits and edits[-1].get("replace_course") and after.get(edits[-1]["with_course"]) else None
    if swap:  # one sentence: the swap, what moved to make it fit, and what it costs
        parts += [f"{label(c)} was dropped" for c in dropped] + [f"{label(c)} was added" for c in added]
        cost = f"{free_change:g} fewer class{'es' if free_change != 1 else ''} of your own choice ({free_before:g} → {free_now:g})" if free_change else ""
        messages = [f"{label(swap['with_course'])} replaces {label(swap['replace_course'])} in {term_label(after[swap['with_course']])}."
                    + (" To fit it, " + (", ".join(parts[:-1]) + " and " if len(parts) > 1 else "") + parts[-1] + (f", which leaves you {cost}" if free_change else "") + "." if parts else f" This leaves you {cost}." if free_change else "")]
    minor_ids = iter(minors)
    for program in plan_rec["programs"]:
        pid = {"M1": major, "M2": major2, "CT": certificate}.get(program["role"]) or next(minor_ids)
        source = json.load(open(({**AUTO, **HAND, **MINORS, **CERTS})[pid]))
        program.update(id=pid, quote=source.get("quote", ""), page=source.get("page"))
    result = {"current_schedule": signature, "also_changed": also_changed, "change_text": " ".join(messages), "free_change": free_change, "major": major, "name": spec.get("name", major), "track": track, "math_placement": math, "if_core_overlap_allowed": alt,
                 "units_used": float(m.group(1)), "free_courses": float(m.group(2)),
                 "course_units": plan_rec["course_units"], "programs": plan_rec["programs"], "core_groups": plan_rec["core_groups"], "half_added": plan_rec.get("half_added"),
                 "terms": plan_rec.get("terms") or (plan_rec.get("pathway") or {}).get("terms", []),
                 "requirement_lines_not_modelled": unmodelled, "minor_lines_not_modelled": minor_unmodelled,
                 "major2": major2, "major2_name": spec2.get("name", major2) if spec2 else None, "track2": track2,
                 "requires_second_major": major == "education-secondary-ba" and not major2,
                 "free_courses_is_overestimate": unmodelled > 0 or minor_unmodelled > 0 or (major == "education-secondary-ba" and not major2),
                 "titles": titles, "labels": labels, "checked_by_oracle": True, "minors": minors, "minor_names": minor_names,
                 "certificate": certificate, "certificate_name": json.load(open(CERTS[certificate]))["name"] if certificate else None,
                 "over_four_years": float(over.group(1)) if over else 0, "unplaced": unplaced, "schedule_failure": plan_rec.get("schedule_failure"), "no_schedule_fit": plan_rec.get("no_schedule_fit", False), "approval_terms": approval_terms, "tuition_terms": tuition_terms, "two_theses": thesis_records, "winter_load_note": WINTER_LOAD_NOTE if plan_rec["winter_load_unknown"] else None,
                 "needs_minor": (not minors) and (not major2) and major in AUTO and major not in HAND and any(u.get("text", "").lower().startswith("minor") and u.get("groupId") not in {sl.get("source") for sl in ((json.load(open(AUTO[major])).get("tracks") or {}).get(track) or [])} for u in json.load(open(AUTO[major])).get("unparsed", [])), "total_units_beyond_35": float(beyond35.group(1)) if beyond35 else None, "hs_language": hs_language if hs_language in LANG_NOTES else None,
                 "completed": done, "transfer_units": transfer_units, "transfer_core": tcore, "transfer_courses": tcourses, "hanover_start": hanover_start, "hanover_start_term": hanover_start_term, "next_term": start, "plan_text": plan_text,
                 "study_abroad_term": study_abroad_term, "study_abroad_may": study_abroad_may, "early_graduation": strategy == "early",
                 "strategy": strategy, "language": language or next((c.split()[0] for c, a in plan_rec.get("knowledge", []) if a == "WL"), None), "language_year": int(language_year or 1)}

    if early_graduation and strategy != "early" and not _inner:
        if early_reason: result["early_plan"] = {"error": early_reason}
        else:  # the comparison is the plain One Year Early plan; the student's moves and swaps are tested in that plan itself (strategy early)
            st_e, result["early_plan"] = (504, {}) if time.time() - _t0 >= 44 else run_plan(**{**request, "strategy": "early", "early_graduation": False, "_t0": _t0, "edits": [], "current_schedule": None, "move_course": None, "move_term": None, "replace_course": None, "with_course": None, "avoid_schedules": None})
            if st_e == 504 or st_e >= 500:  # out of time or a planner failure: the answer is unknown, not "not possible"
                result["early_plan"] = {"error": "The one-year-early comparison could not finish in the time the planner has for one request, so whether you can finish a year early is not known yet. Ask again for the One Year Early plan on its own.", "unknown": True}
            if edits: result["early_plan"]["edits_not_included"] = True
    return 200, result
