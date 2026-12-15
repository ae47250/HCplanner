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
# Different majors exercise different per-plan placeholders; make overlap likely and observe isolation.
import check_plan
from unittest.mock import patch
from threading import Lock
import time
original = check_plan._check
active = peak = 0
counter = Lock()
def observed_check(*args, **kwargs):
    global active, peak
    with counter: active += 1; peak = max(peak, active)
    try:
        time.sleep(0.03)
        return original(*args, **kwargs)
    finally:
        with counter: active -= 1
def mixed(args):
    st, body = run_plan(**args)
    return st, body.get("checked_by_oracle")
with patch.object(check_plan, "_check", observed_check):
    for round_ in range(3):
        with ThreadPoolExecutor(2) as ex:
            got = list(ex.map(mixed, [dict(major="classical-studies-ba", track="Classics: Archaeology and History"), dict(major="economics-ba")]))
        print(f"mixed-major round {round_ + 1}: {got}")
        bad += got != [(200, True), (200, True)]
bad += peak != 1
print(f"Maximum simultaneous checker calls: {peak} (expected 1)")
print("RESULT: " + ("FAIL" if bad else "PASS"))
sys.exit(1 if bad else 0)
