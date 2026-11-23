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
text = open(sys.argv[1]).read()
ms = list(re.finditer(r"^\s*([A-Z]{2,4}) (\d{3}[A-Z]?) ([^\n]*?) - ", text, re.M))
known = set(re.findall(r"\b([A-Z]{2,4} \d{3}[A-Z]?)\b", text))  # every code printed anywhere in the catalogue
PERMISSION = re.compile(r"permission|consent|approval|equivalent|placement via|placement test|transfer", re.I)  # alternatives a no-transfer, no-permission plan cannot use
SOFT = re.compile(r"permission|consent|approval|standing|junior|senior|sophomore|first-year|declared|major|minor|gpa|grade|level|gateway|two of|three of|any one of|one of:|equivalent|experience|audition|interview", re.I)

def norm_codes(seg, own):
    seg = re.sub(r"\b([A-Za-z]{2,4})\s?(\d{3})\b", lambda m: f"{m.group(1).upper()} {m.group(2)}", seg)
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
    r = re.search(r"Prerequisites?(?::|(?=\s+(?:[A-Z]{2,4}\s)?\d{3}))\s*(.*?)(?:\.\s+(?=[A-Z])|\.$|$)", body)  # also "Prerequisite CHE 341." printed without a colon
    if not r: continue
    raw = r.group(1)
    raw = re.sub(r"(?:\ba ?)?(\d00)[- ]*e?vel\b|(\d00)- level", lambda m: f"a {m.group(1) or m.group(2)}-level", raw)  # typos: "100 evel", "100- level"
    clean = re.sub(r"\((?:except|or above)[^)]*\)", "", raw)  # "(except PLS 160)", "(or above)"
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
        if re.search(r"two of|three of", part, re.I) or (re.search(r"\blevel\b|gateway", part, re.I) and not norm_codes(part, own)):
            unparsed.append(part); continue
        alts = re.split(r"\bor\b", part) if has_or else [part]
        soft_alt = False
        for alt in alts:
            if re.search(r"Ready for (Pre)?calculus", alt, re.I) and not norm_codes(alt, own):
                continue  # placement option already recorded above
            if PERMISSION.search(alt) and not norm_codes(alt, own):
                continue  # "or permission of instructor": the engine does not rely on permission
            if SOFT.search(alt) and not norm_codes(alt, own):
                soft_alt = True; continue  # e.g. "or a 100-level PLS course": can't enforce this part
            if re.search(r"\blevel\b|gateway|\(or above\)", alt, re.I) and not norm_codes(alt, own):
                soft_alt = True; continue
            codes = norm_codes(alt, own)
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
json.dump(result, open(sys.argv[2], "w"), indent=1)
n_un = sum(1 for v in result.values() if v["unparsed"])
print(len(result), "courses with a prerequisite;", n_un, "with a piece not enforced (standing/permission/etc.)")
