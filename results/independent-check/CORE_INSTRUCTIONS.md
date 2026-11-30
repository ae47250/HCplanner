# Copy the college-wide requirements from a college catalogue

Source: `/tmp/indep/catalog.pdf` (Hanover College Academic Catalog 2026-27). Read it with the Read tool, at most 20 pages per call. Use only this PDF. Do not open, list or search any other file or folder on this machine, and do not use the web.

Task: in pages 1-53, find and copy every college-wide requirement a student must meet to graduate: the general-education ("Core") curriculum and the graduation requirements (total units, residence, grade point, writing, etc.), plus the rules about course load per term, overloads, 100-level courses for upperclass students, double counting between programs, and minors.

Write `/tmp/indep/claude/core.json`: a list of objects:
```
{"rule": "short name as printed", "page": 15, "quote": "the text word for word",
 "requirement": "plain restatement: what must be taken, how many, any limits (e.g. 'two courses from two different disciplines')",
 "unclear": ["anything ambiguous, with why"]}
```
One object per distinct requirement (each Core area, each skill/competency requirement, each graduation rule). Copy what is printed; do not add rules from your own knowledge. Check the JSON parses before finishing.

Final reply: number of rules written and the "unclear" list, one line each.
