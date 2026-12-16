Repository: ae47250/HCplanner. Continue on branch codex/round4, draft PR #60. Add commits to that branch; do not open a new pull request; do not merge.
Reply in English only.

USER PROBLEM
Round 4 improved spread, Explore and the layout, but it cannot be released:
- It breaks plans that work on main.
- It parks an existing reviewer test as a known failure.
- It gives generic refusals for Nursing.
- Swapping two majors changes free units.
- The full checks never ran on the final commit, and the move sweep stopped at its 4-hour limit.
This pass fixes exactly those things. Do not add new features.

OWNER DECISIONS FOR THIS PASS
- A4 is done as "identical on Linux". The live site and all checks run on Linux. Mac differences (Art History 111/112, English 246/252) are accepted. Record this in docs/round4-results.md and docs/todo.md item AH, and remove the Mac comparison from the acceptance checks.
- Speed: a correct plan comes before a fast one.
  - Typical plans should still finish within 20 seconds; the form shows a spinner.
  - The hard limit is 45 seconds, under the site's 60-second limit (vercel.json maxDuration). Today it is 18 to 19 seconds, set in several places that all count from _t0. Change them together: api/_common.py lines 312 (--budget), 317 and 420 (message text that says 18-second), 321 (subprocess timeout min(19, ...)), and engine/optimize.py line 33. The 15 seconds left go to the checker and the text.
  - The fixed work limits also apply: mip_max_nodes=10000 in engine/optimize.py lines 811-860 and engine/termsched.py line 693. Raise or remove whichever ones cost correct plans.
  - Any input that gets a checked plan on main must get a checked plan on this branch, within 45 seconds on Linux.
  - Report every case between 20 and 45 seconds.
  - tests/check_generated.py line 84 and tests/check_round4.py line 37 fail any case over 20 seconds. Owner-approved change: both report 20-45 seconds as a timing line and fail only above 45 seconds.

FIXES
1. Regressions against main (the rule above). At least these:
   - check_if_no.py: Economics + Business Finance under the cautious Core reading returns a work-limit response; main gives a plan.
   - Reviewer case entry-2025-continuing (tests/edge_cases_combinations.json line 3665): remove it from tests/known_failures.json (line 63) and make it pass again on Linux within 45 seconds. Parking an existing test is not allowed. Main takes 57 seconds locally (known_failures.json line 64), so first time main on Linux (GitHub). If the branch cannot get it under 45 seconds on Linux, finish everything else, then report its Linux times on main and on the branch and stop on this one case for the owner's decision. Do not park it.
   - The 8 C1 "search limit" cases: art-history-ba pict-012, classical-studies-ba pict-039, gender-studies-ba pict-017, health-and-movement-studies-ba pict-000, history-ba pict-000, kinesiology-integrative-physiology-ba pict-034, political-science-ba pict-032, spanish-ba pict-039. For each one, run main. If main gives a plan, the branch must too; remove it from known_failures.json. If main also fails, keep it listed, with main's result as evidence.
   - Music + Classical Studies + Communication minor (C1 music-ba pict-029 and pict-035): the same rule.
   - The three Biochemistry BA moves (basic math, entry 2026, Balanced) that time out at 18 seconds:
     - BIO 335 to Year 4 Spring;
     - CHE 342 to Year 2 Winter;
     - THR 115 to Year 4 Fall.

     Each must give a checked plan or a specific refusal, and every suggested term must work when replayed.
   - While you are there, check the time-out message: it must not suggest "one major at a time" to a student who has only one major.
2. Nursing generic refusals (the 17 C1 Nursing cases in known_failures.json). Every refusal names the one specific reason and what would work. Most likely this is the fixed 1+2+1 pathway, so name it and the pathway rule; this is a guess, not checked. Then remove these cases from known_failures.json.
3. Swapping the majors (C1 classical-studies-ba swap-relation, latin-ba swap-relation): the same two majors in either order must give the same free units. Find the cause, fix it, and remove both cases from known_failures.json.
4. The 26 refusals under the seven-unique-courses rule (Business, Data Science, Education Studies; listed in known_failures.json). For each case, decide with evidence from the catalogue rule (catalogue p.12: at least 7 courses unique to each major, 3 to each minor):
   - (a) the combination really cannot meet the rule: then the refusal is correct. It must name the rule and how many unique courses are possible. Change that generated case's expected result to "refused with that reason" (this is a correction to the new generator, not loosening an existing test), and remove it from known_failures.json;
   - (b) a valid plan exists: then the planner is wrong. Fix it.

   Report how many fell into (a) and (b), with one example of each.
5. Elementary Education K-6 + Economics + Business minor (the 30 C2 cases): the message must lead with the binding reason, the units needed against the units that fit (as the 50-unit pair already does), and then what would work. Keep the other constraints after it, or drop them. These 30 cases stay in known_failures.json afterwards (no four-year timetable exists), each with main's result as evidence.
6. C1 education-elementary-ba add-minor-relation: free units rise 0 to 1 when a real minor replaces the five unnamed minor places. Decide with evidence whether that is correct (the placeholders are not a real minor). If it is correct, keep the relation test strict for every other major, and keep only this case listed, with the reason. If it is not correct, fix it.

CHECKS, ONCE, ON THE FINAL COMMIT (no [skip ci] on the final commit)
- While fixing, run only the cases above plus the 25-case Round 4 sample (tests/check_round4.py: 12 spread, 6 Explore, 2 AD, 5 speed).
- At the end, run once each:
  - all standard GitHub checks on the final commit;
  - the 49-major run (job generated-all in plan-checks.yml);
  - C2 (job generated-moves);
  - the move sweep (job exhaustive-moves).
- Split the move sweep into parallel jobs so that each finishes under the 4-hour job limit. Today tests/check_editing.py always runs both parts: --sweep alone still samples every 50th subject move (line 348), and --departments alone still runs every 27th Economics move (line 315). Add a flag that skips the other part, and a --subjects=K/4 option that runs slice K of 4 of the 43 subjects. Then run one job for Economics (--sweep only) and four for --departments (slices 1/4 to 4/4). Together they must cover all 12,216 moves. Report passes, failures and run time per job.
- Done looks like:
  1. Every input that passes on main passes on the branch (show the check).
  2. No existing test is in known_failures.json.
  3. Nursing and swap-relation cases pass.
  4. The 26 seven-unique cases are resolved as (a) or (b).
  5. All four runs above are green, or each remaining failure has main's result proving it is not new.
- Do not loosen any test. Any expected-value change needs file, line, old value, new value and reason.

LINE BUDGET
About +80 net code lines, excluding data and generated files. Edit in place. Delete what you replace. Report git diff --stat against the current head of codex/round4.

REPORT (short, plain English; the reader is not a programmer)
- A table: each regression case, main result, branch result, seconds.
- Nursing: one refusal message, pasted exactly.
- Swap: the cause, in one sentence.
- Seven-unique: the (a) and (b) counts, with one example each.
- The Elementary Education message, pasted exactly.
- The four final runs: links, passes, failures, time.
- Every test change.
- What is left in known_failures.json, and why.
- Update docs/round4-results.md and docs/todo.md.
