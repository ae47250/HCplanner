"""Student wording assembled only after the thesis term and courses are checked."""

WINTER_LOAD_NOTE = "Your Winter load is not known to this planner, so it cannot tell whether Winter and May together go over 5.50 units, which costs extra tuition. Ask Student Accounts."

def thesis_text(record):
    courses = record["courses"]
    term = f"{record['kind']} {record['calendar']}"
    if len(courses) == 2:
        return f"{' and '.join(courses)} are both in {term}. You need permission from the Student Academic Assistance Committee to take both theses in the same term (catalogue p.15). Ask your advisor how to request it before you register for {term}."
    return f"{', '.join(courses)} are in {term}. The catalogue addresses only two theses in one term. Ask the Registrar to confirm whether this plan is allowed before you register."
