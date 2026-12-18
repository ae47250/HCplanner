"""Student wording assembled only after the thesis term and courses are checked."""
import datetime

WINTER_LOAD_NOTE = "Your Winter load is not known to this planner, so it cannot tell whether Winter and May together go over 5.50 units, which costs extra tuition. Ask Student Accounts."

def thesis_text(record):
    courses = record["courses"]
    term = f"{record['kind']} {record['calendar']}"
    if len(courses) == 2:
        return f"{' and '.join(courses)} are both in {term}. You need permission from the Student Academic Assistance Committee to take both theses in the same term (catalogue p.15). Ask your advisor how to request it before you register for {term}."
    return f"{', '.join(courses)} are in {term}. The catalogue addresses only two theses in one term. Ask the Registrar to confirm whether this plan is allowed before you register."

def next_registration(terms, today, cal):
    """terms: the plan's (kind, calendar year, courses) in order; today: a date; cal: data/2026-27/calendar.json.
    Returns (first planned term not yet begun, its registration window or the next one, True when that window is over).
    Classes-begin dates come from the catalogue calendar; a term after 2026-27 has none there and has not begun."""
    begins = {tuple(b["term"]): datetime.date.fromisoformat(b["date"]) for b in cal["classes_begin"]}
    first = next(([k, c] for k, c, here in terms if here and begins.get((k, c), datetime.date.max) > today), None)
    win = next((w for w in cal["registration"] if first in w["terms"]), None) or next((w for w in cal["registration"] if datetime.date.fromisoformat(w["ends"]) >= today), None)
    return first, win, bool(win) and datetime.date.fromisoformat(win["ends"]) < today
