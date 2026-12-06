"""Two students send the same request at the same moment, in one server process. Both must get a plan (ChatGPT review, Dec 6 2026)."""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from api._common import run_plan

def ask(_): return run_plan("economics-ba", None, "precalc", False, False, 2026, True, None, None, None, None, 0, None, None)[0]

bad = 0
for round_ in range(3):
    with ThreadPoolExecutor(2) as ex: got = list(ex.map(ask, range(2)))
    print(f"round {round_ + 1}: statuses {got}")
    bad += got != [200, 200]
print("RESULT: " + ("FAIL" if bad else "PASS"))
sys.exit(1 if bad else 0)
