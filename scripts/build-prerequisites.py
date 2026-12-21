"""Read each course's "Prerequisite:" sentence from the 2026-27 catalogue into a simple structure.

Result per course: {"text": original, "all_of": [[option, option, ...], ...], "unparsed": [...]}
  all_of  = every inner list must be satisfied; an inner list is satisfied by ANY one option.
  option  = a course code, or "placement:precalc" / "placement:calc".
  unparsed = pieces the engine does not enforce (class standing, instructor permission,
             "a 100-level X course", "two of ..."); listed so a plan can flag them.
Instructor-permission alternatives are dropped from an option list (the engine plans
without relying on permission). Usage: python3 build-prerequisites.py catalog.txt out.json
"""
import re, sys, json
text = open(sys.argv[1]).read().replace("\f", "")  # drop page breaks (form feeds): the first entry on a page starts with one, and "^" patterns missed it (FY 101, HFA 045, ID 370)
ms = list(re.finditer(r"^\s*([A-Z]{2,4}) (\d{3}[A-Z]?) ([^\n]*?) - ", text, re.M))
known = set(re.findall(r"\b([A-Z]{2,4} \d{3}[A-Z]?)\b", text))  # every code printed anywhere in the catalogue
PERMISSION = re.compile(r"permission|consent|approval|equivalent|placement via|placement test|placement into|transfer", re.I)  # alternatives a no-transfer, no-permission plan cannot use
SOFT = re.compile(r"admission|admitted|permission|consent|approval|standing|junior|senior|sophomore|first-year|declared|major|minor|gpa|grade|level|gateway|two of|three of|any one of|one of:|equivalent|experience|audition|interview", re.I)

DEPTS = {c.split()[0] for c in known}  # real department prefixes, so words like "of" in "any of 242" are not read as one

def norm_codes(seg, own):
    seg = re.sub(r"\bCHEM\s?(\d{3})", r"CHE \1", seg)  # catalogue typo "CHEM 161" (BIO 223): the prefix is CHE
    seg = re.sub(r"\b([A-Za-z]{2,4})\s?(\d{3})\b", lambda m: f"{m.group(1).upper()} {m.group(2)}" if m.group(1).upper() in DEPTS else m.group(0), seg)
    out, cur = [], own
    for tok in re.finditer(r"\b([A-Z]{2,4}) (\d{3}[A-Z]?)\b|\b(\d{3})\b", seg):
        if tok.group(1):
            cur = tok.group(1); out.append(f"{tok.group(1)} {tok.group(2)}")
        else:
            out.append(f"{cur} {tok.group(3)}")
    return [c for c in out if c in known]

result = {}
for i, m in enumerate(ms):
    code, own = f"{m.group(1)} {m.group(2)}", m.group(1)
    stop = ms[i + 1].start() if i + 1 < len(ms) else len(text)
    para = text.find("\n\n", m.start())
    if 0 <= para < stop: stop = para
    body = " ".join(text[m.start():stop].split())
    r = re.search(r"Pre-?requisites?(?::|(?=\s+(?:[A-Z]{2,4}\s)?\d{3}))\s*(.*?)(?:\.\s+(?=[A-Z])|\.$|$)", body)  # also "Prerequisite CHE 341." printed without a colon
    if not r: continue
    raw = re.sub(r"\.?\s*\d?\.\d+ units?\.?$", "", r.group(1)).strip()  # the course's own credit ("0.50 unit") is not a condition
    raw = re.sub(r"(?:\ba ?)?(\d00)[- ]*e?vel\b|(\d00)- level", lambda m: f"a {m.group(1) or m.group(2)}-level", raw)  # typos: "100 evel", "100- level"
    raw_np = re.sub(r"\s*\bor\s+placement into\s+\d{3}\b", "", raw, flags=re.I)  # "Fre 115 or placement into 116": placement is not planned
    clean = re.sub(r"\((?:except|or above)[^)]*\)", "", raw_np)  # "(except PLS 160)", "(or above)"
    clean = re.sub(r"\bexcept\s+(?:[A-Za-z]{2,4}\s+)?\d{3}\b", "", clean)  # "except Pls 160": a course that does NOT qualify, not one that is required
    all_of, unparsed = [], []
    if re.search(r";\s*or\b", raw):  # "X; or Y" = two whole alternatives: too complex, flag it
        result[code] = {"text": raw, "all_of": [], "unparsed": [raw]}; continue
    for part in re.split(r";|\band\b(?![^()]*\))", clean):
        part = part.strip(" ,")
        if not part: continue
        options = []
        if re.search(r"Ready for Calculus", part, re.I): options.append("placement:calc")
        if re.search(r"Ready for Precalculus", part, re.I): options.append("placement:precalc")
        has_or = " or " in f" {part} "
        if re.search(r"at least one more|one more upper|additional \d00-level|one additional", part, re.I):
            unparsed.append(part); continue  # "one more 200-level course above 218": a level rule, not a named course
        if re.search(r"two of|three of", part, re.I) or (re.search(r"\blevel\b|gateway", part, re.I) and not norm_codes(part, own)):
            unparsed.append(part); continue
        alts = re.split(r"\bor\b", part) if has_or else [part]
        soft_alt = False
        prev = own  # "PLS 115, 117, or 161": the department named last carries across "or"
        for alt in alts:
            if re.search(r"Ready for (Pre)?calculus", alt, re.I) and not norm_codes(alt, own):
                continue  # placement option already recorded above
            if PERMISSION.search(alt) and not norm_codes(alt, own):
                continue  # "or permission of instructor": the engine does not rely on permission
            if SOFT.search(alt) and not norm_codes(alt, own):
                soft_alt = True; continue  # e.g. "or a 100-level PLS course": can't enforce this part
            if re.search(r"\blevel\b|gateway|\(or above\)", alt, re.I) and not norm_codes(alt, own):
                soft_alt = True; continue
            codes = norm_codes(alt, prev)
            if codes: prev = codes[-1].split()[0]
            if has_or:
                options += codes  # "A, B or C" -> any one
            elif codes:
                all_of += [[c] for c in codes[1:]]  # "A, B, C" with no "or" -> all of them
                options.append(codes[0])
        if soft_alt and has_or:
            unparsed.append(part)  # an alternative we can't check exists, so don't force the listed ones
        elif options:
            all_of.append(sorted(set(options)))
        elif SOFT.search(part):
            unparsed.append(part)
    result[code] = {"text": raw, "all_of": all_of, "unparsed": unparsed}

# Two kinds of "or a gateway/100-level course" alternatives CAN be handled without guessing:
#  - "ANTH 162 or a sociology gateway course": any gateway course costs one unit, the same as ANTH 162, so ANTH 162 is required (note recorded);
#  - "a 100-level Political Science course (except PLS 160) [or INS 161]": any full-unit PLS 100-level course will do.
CAT = json.load(open("data/2026-27/catalogue-courses.json"))
pls100 = sorted(c for c, v in CAT.items() if c.startswith("PLS 1") and c != "PLS 160" and float(v.get("units", 1)) >= 1 and not re.search(r"special topics|independent|internship", v.get("title", ""), re.I))
for code, v in result.items():
    keep, assumed = [], v.get("assumed", [])
    for u in v["unparsed"]:
        if re.search(r"\b162 or an? (?:soc|sociology) gateway course", u, re.I) and "ANTH 162" in CAT:
            v["all_of"].append(["ANTH 162"])
            assumed.append("The catalogue also allows 'a sociology gateway course' instead of ANTH 162; both cost one unit, so ANTH 162 is planned.")
        elif re.search(r"100-?level Political Science course", u, re.I) and pls100:
            opts = pls100 + (["INS 161"] if "INS 161" in u and "INS 161" in CAT else [])
            v["all_of"].append(sorted(set(opts)))
            if re.search(r"gateway", u, re.I): assumed.append("A sociology gateway course is also allowed instead; it costs the same one unit, so a PLS 100-level course is planned.")
        else:
            keep.append(u)
    v["unparsed"] = keep
    if assumed: v["assumed"] = assumed
# One catalogue paragraph is garbled: MAT 212 prints ". : EDU 221." where the prerequisite belongs.
# Two entries word the prerequisite without the usual pattern (checked by hand against the catalogue text):
#   EDU 213: "Prerequisite Mat 212."   THR 233: "Prerequisite of THR125."
for _code, _pre in (("EDU 213", "MAT 212"), ("THR 233", "THR 125")):
    if _code in CAT and _code not in result:
        result[_code] = {"text": _pre, "all_of": [[_pre]], "unparsed": [], "assumed": [f"Read by hand: the catalogue entry for {_code} names {_pre} as its prerequisite in nonstandard wording."]}
if "MAT 212" in CAT and "MAT 212" not in result:
    result["MAT 212"] = {"text": "EDU 221", "all_of": [["EDU 221"]], "unparsed": [], "assumed": ["The catalogue paragraph for MAT 212 is garbled; its only course code in the prerequisite spot is EDU 221, which is used."]}
# --- Hand corrections, each checked against the catalogue text (line numbers in the 2026-27 catalogue text file) ---
# Found by four blind reviews (Nov 2026). Each replaces or completes what the reader could not get from the wording.
def _above(prefix, low, high, exclude=("Directed Study", "Internship", "Special Topics", "Immersion")):
    return sorted(c for c, v in CAT.items() if c.startswith(prefix + " ") and low < int(c.split()[1][:3]) < high and not any(x.lower() in v.get("title", "").lower() for x in exclude))
GEO16X = _above("GEO", 159, 170)
HAND = {
    # "a 16X course" (L5802 GEO 225, L5838 GEO 321, L5845 GEO 324, L5852 GEO 328, L5858 GEO 335, L5864 GEO 337)
    **{c: {"all_of": [GEO16X], "unparsed_add": []} for c in ["GEO 225", "GEO 321", "GEO 324", "GEO 335"]},
    **{c: {"all_of": [GEO16X], "unparsed_add": ["permission of instructor"]} for c in ["GEO 328", "GEO 337"]},
    "BIO 221": {"all_of": [["BIO 185"], ["CHE 161"]], "assumed": ["Catalogue (L3236) allows CHE 161 at the same time; the plan puts it earlier."]},
    "CHE 409": {"all_of": [["CHE 309"]], "unparsed_add": ["senior standing"], "assumed": ["Catalogue: '0.50 unit of either 308 or 309'. CHE 309 is 0.5 unit; CHE 308 is 0.25, so it would take two terms of 308. The planner plans CHE 309."]},
    "CHE 472": {"unparsed_add": ["senior standing"]},
    # Judgement (Dec 1 2026 sweep): the Chemistry majors accept PHY 185 or 186 as the second physics course (p.73), but
    # CHE 311/312 name only PHY 185, which made a Chemistry major with the Physics minor impossible (every 300-level
    # physics course needs PHY 186, and 185 and 186 cannot both be taken). Read as either; Registrar question 41.
    "CHE 311": {"all_of": [["PHY 185", "PHY 186"], ["MAT 121"], ["CHE 185"]], "assumed": ["The catalogue names PHY 185; the planner also accepts PHY 186 (the calculus-based course the Chemistry majors allow instead). Registrar question 41."]},
    "CHE 312": {"all_of": [["PHY 185", "PHY 186"], ["MAT 121"], ["CHE 185"]], "assumed": ["The catalogue names PHY 185; the planner also accepts PHY 186 (the calculus-based course the Chemistry majors allow instead). Registrar question 41."]},
    # two-term theses: the second half follows the first in a later term (GPT audit Dec 1 2026: same-term halves passed)
    "PHY 409": {"all_of": [["PHY 408"]], "assumed": ["PHY 408 and 409 are 'a two-semester equivalent of 471', so 409 comes in a later term."]},
    "ENV 409": {"all_of": [["ENV 408"]], "assumed": ["ENV 408 and 409 are the two halves of one senior thesis, so 409 comes in a later term."]},
    "ENGR 409": {"all_of": [["ENGR 408"]], "assumed": ["ENGR 408 and 409 are the two halves of the senior project ('408-409 or 471'), so 409 comes in a later term."]},
    # GPT audit Dec 1 2026: the oracle accepted COM 463 before any qualifying course and CHE 409 after one 0.25-unit CHE 308
    "COM 463": {"all_of": [["COM 342", "COM 345", "COM 351"]], "assumed": ["Catalogue: 'two of 210, 242, 243, 244, 246 and 352; or one of: 342, 345, or 351'. The planner uses the one-course route (COM 351 is required in the tracks that take COM 463); two of the first list also qualify."]},
    # L4371: "Second part of a two-course sequence, with DSCI 451" (GPT review 2-F18, Dec 1 2026)
    "DSCI 452": {"all_of": [["DSCI 451"]], "assumed": ["Catalogue: DSCI 452 is the 'Second part of a two-course sequence, with DSCI 451', so 451 is planned in an earlier term."]},
    "ANTH 360": {"unparsed_add": ["one other anthropology course"]},
    "BCH 412": {"unparsed_add": ["four courses each in Chemistry and Biology"]},
    "COM 461": {"unparsed_add": ["Communication major"]},
    "ENGR 250": {"unparsed_add": ["grade of C or higher in MAT 122 and PHY 186"]},
    "SOC 357": {"all_of": [], "unparsed_add": ["four sociology courses"]},
    "SOC 238": {"text": "SOC 164", "all_of": [["SOC 164"]]},   # "Pre-requisite: SOC 164" (L8140)
    "SOC 241": {"text": "SOC 164", "all_of": [["SOC 164"]]},   # (L8144)
    "THS 326": {"text": "One previous THS course and sophomore standing", "all_of": [], "unparsed_add": ["one previous THS course", "sophomore standing"]},  # (L9133)
    # "one more 200-level course above GER 218" / "one additional 300-level course in Spanish above 320"
    **{c: {"all_of": [["GER 218"], _above("GER", 218, 300)]} for c in ["GER 323", "GER 326", "GER 328", "GER 341", "GER 344", "GER 345", "GER 348"]},
    **{c: {"all_of": [["SPA 320"], _above("SPA", 320, 400)]} for c in ["SPA 430", "SPA 431", "SPA 436"]},
    # The catalogue names a course that has no entry anywhere in it; the plan cannot use it.
    "ECO 335": {"assumed": ["Catalogue (L4469) also allows MAT 112, which has no entry in this catalogue."]},
    "ENGR 325": {"assumed": ["Catalogue (L5036) also names ENGR 305, which has no entry in this catalogue; only ENGR 316 is required."]},
    "EDU 440": {"all_of": [], "unparsed_add": ["EDU 340 (named by the catalogue, L4861, but it has no catalogue entry: confirm with the department)"], "assumed": ["EDU 340 has no entry in this catalogue, so it cannot be planned; shown as a note instead."]},
    "PHI 338": {"all_of": [["PLS 118", "PLS 161"]], "assumed": ["Catalogue (L7562) also names PLS 115 and PLS 117, which have no entry in this catalogue."]},
    # Permission-only entries, listed so a plan flags them
    **{c: {"text": "permission of instructor", "all_of": [], "unparsed_add": ["permission of instructor"]} for c in ["ID 101", "SJ 161", "SJ 257", "SJ 412", "THR 348"]},
    "THR 051": {"text": "permission of instructor; taking part in an official Theatre Department production", "all_of": [], "unparsed_add": ["permission of instructor", "taking part in an official Hanover Theatre Department production that term"]},  # (p.173)
    # entries with no "Prerequisite:" sentence that still require admission ("Admission to program required.", p.96)
    "EDU 308": {"text": "Admission to program required", "all_of": [], "unparsed_add": ["admission to the Educator Preparation Program"]},
    "EDU 310": {"text": "Admission to teacher education program required", "all_of": [], "unparsed_add": ["admission to the Educator Preparation Program"]},
}
for code, h in HAND.items():
    if code not in CAT: continue
    v = result.setdefault(code, {"text": h.get("text", ""), "all_of": [], "unparsed": []})
    if "text" in h and not v.get("text"): v["text"] = h["text"]
    if "all_of" in h: v["all_of"] = [g for g in h["all_of"] if g]
    v["unparsed"] = [u for u in v["unparsed"] if not re.search(r"one more|one additional|^one other|four ", u, re.I)] + [u for u in h.get("unparsed_add", []) if not any(re.sub(r"\bthe\b|\s+", "", u.lower()) == re.sub(r"\bthe\b|\s+", "", x.lower()) for x in v["unparsed"])]
    if h.get("assumed"): v["assumed"] = v.get("assumed", []) + h["assumed"]
    if code.startswith(("GEO 2", "GEO 3")) or code in ("GER 323", "GER 326", "GER 328", "GER 341", "GER 344", "GER 345", "GER 348", "SPA 430", "SPA 431", "SPA 436"):
        v["assumed"] = v.get("assumed", []) + ["Special Topics, Internship and Directed Study courses also satisfy this wording but are not planned for a new student."]
    v["hand_checked"] = True

json.dump(result, open(sys.argv[2], "w"), indent=1)
n_un = sum(1 for v in result.values() if v["unparsed"])
print(len(result), "courses with a prerequisite;", n_un, "with a piece not enforced (standing/permission/etc.)")
