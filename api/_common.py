"""Shared helpers for the web API. Files starting with an underscore are not served as endpoints."""
import glob, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUTO = {os.path.basename(f)[:-5]: f for f in glob.glob(os.path.join(ROOT, "data/2026-27/majors-auto/*.json"))}
HAND = {os.path.basename(f)[:-5]: f for f in glob.glob(os.path.join(ROOT, "data/2026-27/majors/*.json"))}
MATH = ("basic", "precalc", "calc")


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
        unmodelled = 0 if mid in HAND else len(auto.get("unparsed", []))
        out.append({"id": mid, "name": spec.get("name", mid), "tracks": list((spec.get("tracks") or {}).keys()),
                    "requirement_lines_not_modelled": unmodelled, "fully_modelled": unmodelled == 0})
    return out


LANG_NOTES = {
    "some": "LANGUAGE PLACEMENT: you studied a language in high school. To continue that language you MUST take the Modern Languages placement test before enrolling, and you may place above the first course (catalogue: French, German, Spanish sections). The plan shows the first two courses as an example; your real starting course comes from the test. Starting a new language at 115 also meets the requirement.",
    "three_plus": "LANGUAGE PLACEMENT: with three or more years of one language in high school, the catalogue says you must start that language at 116 or above, set by the placement test (French, German, Spanish sections). The plan's 115 course does not apply if you continue that language; the placement test decides your two courses. Starting a new language at 115 also meets the requirement.",
}


def run_plan(major, track=None, math="basic", major_knowledge_overlap=True, multi_knowledge=False, entry_year=2026, schedule=True, hs_language=None):
    """Run the engine for one major. Returns (http_status, dict). Every input is checked against a fixed list before it reaches the engine."""
    if major not in AUTO:
        return 400, {"error": f"Unknown major '{major}'. Call the majors list for valid ids."}
    spec = json.load(open(spec_path(major)))
    tracks = list((spec.get("tracks") or {}).keys())
    if tracks and track not in tracks:
        return 400, {"error": f"'{major}' has several versions; choose one of: {tracks}", "tracks": tracks}
    if not tracks:
        track = None
    if math not in MATH:
        return 400, {"error": f"math must be one of {list(MATH)}"}
    try:
        entry_year = int(entry_year)
    except (TypeError, ValueError):
        return 400, {"error": "entry_year must be a year such as 2026"}
    if not 2026 <= entry_year <= 2030:
        return 400, {"error": "entry_year must be between 2026 and 2030 (the 2026-27 catalogue rules apply)"}
    cmd = [sys.executable, "engine/optimize.py", spec_path(major), f"--math={math}", f"--entry-year={entry_year}"]
    if track: cmd.append(f"--track={track}")
    if not major_knowledge_overlap: cmd.append("--no-major-knowledge-overlap")
    if multi_knowledge: cmd.append("--multi-knowledge")
    if not schedule: cmd.append("--no-schedule")
    try:
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=55, env={**os.environ, "PYTHONHASHSEED": "0"})  # same inputs -> same plan every time
    except subprocess.TimeoutExpired:
        return 504, {"error": "The planner took too long for this major. Try again."}
    m = re.search(r"units used = ([\d.]+).*FREE COURSES = ([\d.-]+)", r.stdout)
    if not m:
        return 500, {"error": "The planner could not solve this major.", "detail": r.stderr.strip().split("\n")[-1][:200]}
    auto = json.load(open(AUTO[major]))
    unmodelled = 0 if major in HAND else len(auto.get("unparsed", []))
    titles = course_titles(re.findall(r"^([A-Z]{2,5} \d{3}[A-Z]?)\s", r.stdout, re.M))
    plan_text = "\n".join(l for l in r.stdout.split("\n") if not l.startswith(("Running HiGHS", "Includes third-party")))
    if hs_language in LANG_NOTES and re.search(r"^ADVISOR NOTES\s*$", plan_text, re.M):
        n = len(re.findall(r"^ \d+\. ", plan_text, re.M)) + 1
        plan_text = plan_text.rstrip("\n") + f"\n {n}. {LANG_NOTES[hs_language]}\n"
    plan_text = plan_text.replace("re-run with --no-major-knowledge-overlap", "ask again with major_knowledge_overlap = false").replace("--multi-knowledge", "multi_knowledge = true")
    return 200, {"major": major, "name": spec.get("name", major), "track": track, "math_placement": math,
                 "units_used": float(m.group(1)), "free_courses": float(m.group(2)),
                 "requirement_lines_not_modelled": unmodelled,
                 "requires_second_major": major == "education-secondary-ba",
                 "free_courses_is_overestimate": unmodelled > 0 or major == "education-secondary-ba",
                 "titles": titles, "hs_language": hs_language if hs_language in LANG_NOTES else None, "plan_text": plan_text}
