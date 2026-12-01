"""Build the requirements map: every major (and track), every minor, the Hanover Core and the college-wide rules, each
requirement in plain words with its catalogue page and how the planner handles it.

Writes data/2026-27/requirements-map.json (read by the get_requirements tool) and docs/requirements-map.md (for people).
Status of each line:
  counted      the planner checks it exactly
  approximated the planner checks a stated simplification (the note says what)
  unnamed      the catalogue names no courses; the plan holds a place for them ("course chosen with the department")
  not counted  the planner cannot check it yet; the free-course number is then an upper limit ("at most")
Usage: python3 scripts/build-requirements-map.py /path/to/HC-PF   (reads the HC-PF program cards and page list)
"""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "data", "2026-27")
HCPF = sys.argv[1]
CARDS = os.path.join(HCPF, "data", "hanover-source", "cards")
PAGES = json.load(open(os.path.join(HCPF, "data", "display-content", "catalogue-requirement-pages.json")))
# HC-PF cards that cite a wrong page for the major's requirement lines (GPT review 3-F36/41/48/53, Dec 1 2026: the
# Geology major is on PDF p.115, German on p.118, German Studies on p.119; the cards say p.43, p.44 or p.66).
CARD_PAGE_WRONG = {"geology-ba": {"43"}, "geology-bs": {"43", "66"}, "german-ba": {"44"}, "german-studies-ba": {"44"}}
ADD = json.load(open(os.path.join(D, "major-additions.json")))
TOTALS = {(r["major"], r["track"]): r for r in json.load(open(os.path.join(ROOT, "results", "totals-check.json")))} if os.path.exists(os.path.join(ROOT, "results", "totals-check.json")) else {}
auto = {os.path.basename(f)[:-5]: f for f in glob.glob(os.path.join(D, "majors-auto", "*.json"))}
hand = {os.path.basename(f)[:-5]: f for f in glob.glob(os.path.join(D, "majors", "*.json"))}

def card_line(ref):
    m = re.match(r"([\w-]+):(\d+)", ref or "")
    if not m: return None, None
    path = os.path.join(CARDS, m.group(1) + ".md")
    if not os.path.exists(path): return None, None
    ln = open(path).read().split("\n")[int(m.group(2)) - 1]
    page = re.search(r"catalogue pp?\.\s*([\d][\d,–\- ]*)", ln)
    text = re.sub(r"\s*<!--.*$", "", ln)
    text = re.sub(r"\s*\(source:[^)]*\)\s*$", "", text)
    text = re.sub(r"^- \[[^\]]*\]\s*", "", text).strip()
    return text, (page.group(1).strip(" ,") if page else None)

def plain(s, approx_ids):
    if s.get("courses") and s["type"] == "all" and s.get("total_units") and len(s["courses"]) == 1:
        what = f"{s['courses'][0]}, taken repeatedly to {s['total_units']:g} unit(s)"  # repeated course (GPT review 4-F1/F30/F68)
    elif s.get("courses") and s["type"] == "all": what = "all of " + ", ".join(s["courses"])
    elif s.get("courses") and s["type"] == "choose": what = f"{s['n']} of " + ", ".join(s["courses"][:14]) + (" …" if len(s["courses"]) > 14 else "")
    elif s.get("departments") or s.get("department"): what = f"{s['n']} {'/'.join(s.get('departments') or [s['department']])} course(s)" + (f" at the {s['only_level']} level" if s.get("only_level") is not None else "") + (f", not {', '.join(s['exclude'])}" if s.get("exclude") else "")
    elif s["type"] == "choose_group": what = "one of: " + " | ".join(" + ".join("/".join(t) for t in g) for g in s["groups"])
    else: what = s.get("label", "")
    rules = []
    if s.get("max_100_level") is not None: rules.append(f"at most {s['max_100_level']} at the 100 level")
    for ml in s.get("min_at_level", []): rules.append(f"at least {ml['n']} at the {ml['level']} level or above" + (f", counting the course on line {', '.join(ml['with'])} too" if ml.get("with") else ""))
    for ml in s.get("min_at_exact_level", []): rules.append(f"at least {ml['n']} at the {ml['level']} level")
    if s.get("min_each_level"): rules.append(f"each at the {s['min_each_level']} level or above")
    if s.get("min_outside_department"): rules.append(f"at least {s['min_outside_department']['n']} outside {s['min_outside_department']['department']}")
    if s.get("max_per_department"): rules.append(f"at most {s['max_per_department']} from one department")
    if s.get("min_departments"): rules.append(f"from at least {s['min_departments']} departments")
    if s.get("max_from"): rules.append(f"at most {s['max_from']['n']} of {', '.join(s['max_from']['courses'])}")
    return what + (" (" + "; ".join(rules) + ")" if rules else "")

out = {"catalogue": "Hanover College Academic Catalog 2026-27 (HC-PF public/evidence/catalog.pdf)", "majors": [], "minors": [], "core": [], "college": []}

for mid in sorted(auto):
    spec = json.load(open(hand.get(mid, auto[mid])))
    autos = json.load(open(auto[mid]))
    add = ADD.get(mid, {})
    covered = set(add.get("covers", []))
    approx_ids = {a["groupId"] for a in spec.get("approximations", [])}
    tracks = list((spec.get("tracks") or {}).keys()) or [None]
    entry = {"id": mid, "name": spec["name"], "pages": PAGES.get(mid, []), "tracks": []}
    for t in tracks:
        if t: slots = (spec["common"] if "common" in spec else spec.get("slots", [])) + spec["tracks"][t]
        else: slots = list(spec.get("slots", []))
        lines = []
        add_here = [s for s in add.get("slots", []) if not s.get("tracks") or t in s["tracks"]] if add and (not add.get("tracks") or t in add["tracks"]) else []
        gone = {s["replaces"] for s in add_here if s.get("replaces")}  # an added line that takes the place of a card line here
        track_sources = {s.get("source") for s in slots}
        for s in slots:
            if s.get("id") in gone: continue
            text, page = card_line(s.get("source"))
            if page in CARD_PAGE_WRONG.get(mid, set()): page = ",".join(map(str, PAGES.get(mid, [])))
            # a line split by slot-overrides into several pieces carries its own label (e.g. EDU 458 vs EDU 312);
            # show that label next to the card text so each piece says what it is (GPT review 2-F45)
            if text and s.get("label") and re.search(r"(-\w+|\d[a-z])$", str(s.get("id", ""))) and not text.startswith(s["label"][:30]):
                text = f"{s['label']} (from card line: {text[:120]}{'…' if len(text) > 120 else ''})"
            lines.append({"requirement": text or s.get("label", ""), "planner_reads_it_as": plain(s, approx_ids), "page": page or (",".join(map(str, PAGES.get(mid, []))) or None),
                          "status": "approximated" if s.get("source") in approx_ids else "counted", "source": s.get("source")})
        if add and (not add.get("tracks") or t in add["tracks"]):
            for s in add.get("slots", []):
                if s.get("tracks") and t not in s["tracks"]: continue
                text, page = card_line(s.get("source"))
                if page in CARD_PAGE_WRONG.get(mid, set()): page = ",".join(map(str, PAGES.get(mid, [])))
                lines.append({"requirement": text or s["label"], "planner_reads_it_as": plain(s, approx_ids), "page": page, "status": "approximated" if add.get("approximations") else "counted", "source": s.get("source"), "note": " ".join(add.get("approximations", []))})
            phs = [ph for ph in add.get("placeholders", []) if not ph.get("tracks") or t in ph["tracks"]]
            for lab in sorted({ph["label"] for ph in phs}):
                n = sum(1 for ph in phs if ph["label"] == lab)
                lines.append({"requirement": lab, "planner_reads_it_as": f"{n} unnamed course(s), chosen with the department", "page": add.get("source", ""), "status": "unnamed", "note": " ".join(add.get("approximations", []))})
        if mid not in hand:
            for u in autos.get("unparsed", []):
                if u.get("groupId") in covered or u.get("groupId") in track_sources: continue  # met by this version's own line
                text, page = card_line(u.get("groupId"))
                lines.append({"requirement": text or u["text"], "planner_reads_it_as": "", "page": page, "status": "not counted", "note": u["reason"], "source": u.get("groupId")})
        tot = TOTALS.get((mid, t))
        entry["tracks"].append({"track": t, "lines": lines,
                                "catalogue_total": tot.get("catalogue_text") if tot else None, "planned_units": tot.get("planned_units") if tot else None,
                                "total_difference": tot.get("difference") if tot else None})
    out["majors"].append(entry)

for f in sorted(glob.glob(os.path.join(D, "minors", "*.json"))):
    mn = json.load(open(f))
    lines = [{"requirement": s["label"], "planner_reads_it_as": plain(s, set()), "page": str(mn["page"]), "status": "counted"} for s in mn["slots"]]
    for lab in sorted({ph["label"] for ph in mn.get("placeholders", [])}):
        n = sum(1 for ph in mn["placeholders"] if ph["label"] == lab)
        lines.append({"requirement": lab, "planner_reads_it_as": f"{n} unnamed course(s)", "page": str(mn["page"]), "status": "unnamed"})
    for u in mn.get("unparsed", []):
        lines.append({"requirement": u["text"], "planner_reads_it_as": "", "page": str(mn["page"]), "status": "not counted", "note": u["reason"]})
    out["minors"].append({"id": mn["id"], "name": mn["name"], "page": mn["page"], "catalogue_text": mn["quote"], "lines": lines,
                          "overlap_limit": mn.get("max_shared_source"), "not_with_majors": mn.get("not_with_majors", []),
                          "approximations": mn.get("approximations", []), "courses_not_in_catalogue": mn.get("courses_not_in_catalogue", [])})

out["core"] = [
    {"requirement": "First-Year Seminar (FY 101), 0.5 unit, in the first semester", "page": "27-28", "status": "counted"},
    {"requirement": "Literary and Artistic Perspectives (LA): 2 units, different disciplines", "page": "28", "status": "counted"},
    {"requirement": "Historical and Social Perspectives (HS): 2 units, different disciplines", "page": "28", "status": "counted"},
    {"requirement": "Philosophical Perspectives (PP): 1 unit", "page": "28", "status": "counted"},
    {"requirement": "Religious Perspectives (RP): 1 unit", "page": "28", "status": "counted"},
    {"requirement": "Scientific, Mathematical and Algorithmic Methods (SM and SL): 3 units, different disciplines, at least 1 SL", "page": "28", "status": "counted"},
    {"requirement": "World Languages (WL): a 2-course sequence in one language", "page": "28", "status": "approximated", "note": "Planned as 115 and 116 of one language; placement may change the starting course (the form asks about high-school language)."},
    {"requirement": "Writing: one W1 and one W2 course", "page": "28", "status": "counted"},
    {"requirement": "Speaking (S), Cultural Perspectives (CP), Quantitative Literacy (QL), Health and Wellness (HW): one course each", "page": "28", "status": "counted"},
    {"requirement": "Whether one course may count for both the major and a Core Knowledge area", "page": "", "status": "not counted", "note": "The catalogue does not say. The form plans the cautious way (no double counting); ask the Registrar."},
]
out["college"] = [
    {"requirement": "At least 35 course units to graduate, at least 17 at Hanover", "page": "7", "status": "counted", "note": "Transfer credit is not handled; units at Hanover are assumed."},
    {"requirement": "Up to two BA majors and up to two minors; at least 7 courses of a major and 3 of a minor must be unique to it", "page": "12", "status": "counted", "note": "Minors: counted. Double majors are not planned."},
    {"requirement": "A student may not elect a minor in the discipline of the major", "page": "12", "status": "counted", "note": "Which majors share a discipline with a minor is a judgement, listed per minor."},
    {"requirement": "Normal load: 4 units in Fall and Winter, 1 in Spring Term; full time needs 3 in Fall and Winter", "page": "14", "status": "counted"},
    {"requirement": "At least half of the major and of each minor taken at Hanover; 2.0 GPA in the major and minor", "page": "7, 11-12", "status": "not counted", "note": "Grades and transfer credit are outside the planner."},
]
json.dump(out, open(os.path.join(D, "requirements-map.json"), "w"), indent=1, ensure_ascii=False)

# ---- readable version ----
L = ["# Hanover requirements map (2026-27 catalogue)", "",
     "Generated by `scripts/build-requirements-map.py` from the planner's data. Each line gives the requirement, how the planner reads it, the catalogue page, and its status: **counted** (checked exactly), **approximated** (checked with a stated simplification), **unnamed** (the catalogue names no courses; the plan holds a place), **not counted** (the free-course number is then an upper limit).", "",
     "## College-wide rules", "", "| Requirement | Page | Status | Note |", "|---|---|---|---|"]
L += [f"| {r['requirement']} | {r['page']} | {r['status']} | {r.get('note', '')} |" for r in out["college"]]
L += ["", "## Hanover Core", "", "| Requirement | Page | Status | Note |", "|---|---|---|---|"]
L += [f"| {r['requirement']} | {r['page']} | {r['status']} | {r.get('note', '')} |" for r in out["core"]]
L += ["", "## Majors", ""]
for mj in out["majors"]:
    for tr in mj["tracks"]:
        L += [f"### {mj['name']}{' – ' + tr['track'] if tr['track'] else ''}", ""]
        if tr["catalogue_total"]:
            d = tr["total_difference"]
            L += [f"Catalogue total: \"{tr['catalogue_total']}\" · planned: {tr['planned_units']:g} units" + ("" if not d else f" · **differs by {d:+g}; check**"), ""]
        L += ["| Requirement (catalogue) | Planner reads it as | Page | Status |", "|---|---|---|---|"]
        for ln in tr["lines"]:
            req = ln["requirement"].replace("|", "/")
            L.append(f"| {req[:300]} | {ln['planner_reads_it_as'].replace('|', '/')[:200]} | {ln['page'] or ''} | {ln['status']}{' — ' + ln['note'][:160] if ln.get('note') else ''} |")
        L.append("")
L += ["## Minors", ""]
for mn in out["minors"]:
    L += [f"### {mn['name']} minor (p.{mn['page']})", "", f"> {mn['catalogue_text']}", ""]
    L += ["| Requirement | Planner reads it as | Status |", "|---|---|---|"]
    L += [f"| {ln['requirement']} | {ln['planner_reads_it_as'][:200]} | {ln['status']}{' — ' + ln['note'] if ln.get('note') else ''} |" for ln in mn["lines"]]
    extra = []
    if mn["overlap_limit"]: extra.append(f"Overlap limit: {mn['overlap_limit']}")
    if mn["not_with_majors"]: extra.append(f"Not offered with: {', '.join(mn['not_with_majors'])}")
    extra += [f"Approximation: {a}" for a in mn["approximations"]]
    if mn["courses_not_in_catalogue"]: extra.append(f"Listed courses with no 2026-27 catalogue entry (kept, flagged in plans): {', '.join(mn['courses_not_in_catalogue'])}")
    L += [""] + [f"- {e}" for e in extra] + [""]
os.makedirs(os.path.join(ROOT, "docs"), exist_ok=True)
open(os.path.join(ROOT, "docs", "requirements-map.md"), "w").write("\n".join(L) + "\n")
n = lambda st: sum(1 for mj in out["majors"] for tr in mj["tracks"] for ln in tr["lines"] if ln["status"] == st) + sum(1 for mn in out["minors"] for ln in mn["lines"] if ln["status"] == st)
print(f"{len(out['majors'])} majors, {len(out['minors'])} minors; lines counted {n('counted')}, approximated {n('approximated')}, unnamed {n('unnamed')}, not counted {n('not counted')}")
