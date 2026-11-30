# Copy degree requirements from a college catalogue

Source: `/tmp/indep/catalog.pdf` (Hanover College Academic Catalog 2026-27, 226 pages). Read it with the Read tool, at most 20 pages per call. Use only this PDF. Do not open, list, or search any other file or folder on this machine, and do not use the web.

Task: find every major, minor, track, concentration, emphasis or licensure option whose requirement statement begins on a page in YOUR PAGE RANGE (given in your task), and copy its requirements exactly as the catalogue states them. First list everything you find (neutral pass), then copy each one. Do not skip a program because it looks unusual (interdisciplinary programs, BS/BA versions, tracks).

Write one JSON file (path given in your task): a list of objects, one per program or track:

```
{
  "program": "name exactly as printed, e.g. 'Economics' ",
  "kind": "major | minor | track | other",
  "degree": "BA | BS | null",
  "parent": "for a track: the major it belongs to, else null",
  "page": 123,
  "quote": "the full requirement text, word for word, as printed",
  "requirements": [
    {"type": "all", "courses": ["ECO 113", "ECO 114"]},
    {"type": "choose", "count": 1, "unit": "courses | units", "courses": ["ECO 213", "ECO 214"]},
    {"type": "choose", "count": 3, "unit": "courses", "courses": [], "from": "any other Economics courses", "except": ["ECO 257"], "conditions": "at most one at the 100 level"}
  ],
  "cognates": [ same shape as requirements, for courses outside the department the catalogue calls cognates or required supporting courses ],
  "total_stated": "e.g. 'Total of 11 major courses' or null",
  "other_rules": ["anything else that limits the program: grade minimums, overlap limits with other programs, 'not open to majors in X', sequencing like 'by end of sophomore year', exams, portfolios, recitals"],
  "unclear": ["anything you could not pin down, with why"]
}
```

Rules:
- Course codes: department prefix + number, e.g. 'BIO 161'. When the catalogue writes "Biology courses – 161; 185", write 'BIO 161', 'BIO 185'. Use the prefix printed in the course listings of that department.
- "161 or 162" is a choose-1 line. "two of 221, 222, 225" is choose-2.
- Copy what is printed. Do not add courses or rules from your own knowledge. If something is ambiguous, put it in "unclear" rather than guessing.
- Fractional units (0.25, 0.5) matter: record them where the catalogue gives them.
- Check your JSON parses before finishing (python3 -c "import json;json.load(open('PATH'))").

Final reply: just the number of programs written and the list of "unclear" items, one line each.
