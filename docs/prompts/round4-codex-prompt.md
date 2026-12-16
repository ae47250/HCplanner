Repository: ae47250/HCplanner, branch main. Create a branch codex/round4 and open ONE pull request for everything below. Do not merge.
Reply in English only.

WHY ONE BIG ROUND
The owner wants fewer, larger rounds. This round has three parts: A (how plans are built), B (what people see), C (tests).
- Do the parts in that order. Inside Part A, do A4 (tie-break) first, then A1, A2, A3, A5, with ONE COMMIT PER ITEM. After each commit, rerun the DONE A sample, so a broken test points to one change. A1, A2 and A4 all change the term-placer's costs.
- Each part has its own "done" checks. Pass them before you start the next part.
- If one item cannot be finished, write down why, finish the rest, and report it. Do not stop the whole round for one item.

GROUND RULES (all parts)
- Edit files in place; do not regenerate whole files. When you replace code, delete the old code in the same change, and report the lines removed.
- Every message a student sees for a refusal, an error or a time-out names the specific reason and what would work instead. Never a generic "try again".
- Judge plans on Linux (GitHub checks or a Linux container), never only on a Mac: the two can break ties differently (to-do AH).
- Tests read terms from the plan; never hard-code a term a test did not set.
- Install only this repository's own declared dependencies (pip install -r requirements.txt, npm ci, poppler-utils), plus PICT for Part C (instructions there).
- Test runs:
  - While fixing, run only the failing cases plus a small fixed sample.
  - Run the long sweeps exactly once, at the end of the round: the full plan checks, the move sweep and the 49-major test.
- Do not delete or loosen any test. If a test's expected value must change because a plan legitimately improved, list each change with file, line, old value, new value and the reason.
- docs/todo.md: at the end, mark each item below as "Built in PR #<n>, awaiting review", or as "Not done: <reason>". Add codex/round4 to item AI's list of branches to delete after merge.

FILES TO START FROM
- engine/termsched.py:
  - 146: schedule().
  - 480-535: major-course pacing for Balanced and Explore.
  - 272: the refusal for term, year or standing.
- engine/optimize.py:
  - 34: the 12-second limit per variant.
  - 50-52, 66: the second look rejects variants with more OVERLOAD or EXTRA TUITION (_cost).
  - 70-90: second-look search with its 25-second limit.
  - 988-996: overload and tuition runs, tried only when the normal schedule fails.
  - 491-537: the unique-course rule and extra courses.
  - 886: the "extra course" note.
  - 971: _major_set, which today holds both majors only, not minors.
  - 1113, 1253-1255: notes.
  - 1399-1575: note kinds and groups.
- api/_common.py:
  - 256-262: hanover_start (an integer fall year).
  - 281: the Explore guard.
  - 283-313: engine command; 55-second limit; generic time-out message at 313.
- web/plan-view.js:
  - 70: combo colour.
  - 78-89: form-only card rules.
  - 111-153: the ".document" layout rules (111 sets a fixed width of 7.9in).
  - 157: renderPlan.
  - 201: combo class.
  - 243: legend.
  - 283: planDocument.
- web/planner-widget.js:
  - 58: the title "HCplanner".
  - The form itself.
- app/api/mcp/route.js: FORM_URI is planner-v48 now. Part B changes the form, so set it to planner-v49.
- tests/: check_print.mjs, check_reply.mjs (lines 76 and 390 require planner-v48; 279 pins the form SHA-256), check_plans.py, check_edge_cases.py, sweep.py, known_failures.json (holds FY03), edge_cases_histories.json, check_if_no.py.
- .github/workflows/plan-checks.yml: the 8 check jobs.
- data/2026-27/: requirements-map.json, majors-auto/, minors/, schedule.json, offerings.json, offering-overrides.json, prerequisites.json, restricted-courses.json, catalogue-2026-27.txt.

======================================================================
PART A - HOW PLANS ARE BUILT (engine)
======================================================================
User problem: plans bunch major and minor courses into some years; Explore often gives the same plan as Balanced; some plans take too long or time out with a generic message; the same input can give a different plan on another machine; a few cases fail for reasons the student is never told.

A1. Even spread of major and minor courses (owner decisions, Dec 15 2026)
- Applies to every plan with a second major or at least one minor. Spread majors and minors together (all program courses: M1, M2, minors), not each major alone. Today the pacing in termsched.py counts only the majors (optimize.py line 971 builds _major_set from the majors).
- Measure: program units per year (major + minor courses; Core-only and free courses excluded). Spread = heaviest year minus lightest year. Target: 2 or less.
- Allowed, to make room: a 200-level Core course, also in Year 1. Prefer introductory major or minor courses that also count for the Core in Years 1-2.
- Free units must not go down compared with main. No new 100-level course in Years 3-4.
- Order of tries:
  1. a spread of 2 or less at a normal load;
  2. if impossible, a spread of 2 or less with an overload or extra tuition. Show that plan with the warning and one sentence saying why: "Spreading your major and minor courses evenly needs <the overload or extra tuition> in <term>." Today the second look rejects any variant with more overload or tuition (optimize.py _cost, 50-52 and 66), so this needs a deliberate exception for the spread;
  3. only if both fail, keep the best spread at a normal load. The advisor notes then say so in one sentence with the number, for example "Major and minor units by year: 4 / 8 / 7 / 5; the catalogue order does not allow a more even spread."
- Every plan must pass every existing check.

A2. Explore really is lighter in Year 1 (to-do AM, reproduced on the live site)
- Psychology BA + Business minor, start Fall 2026, math basic: Balanced and Explore both put the same 3 major courses in Year 1 (PSY 111, BIO 165, MAT 217), with 9.75 free units. Counting minor courses too, Explore's Year 1 is 4 program units and Balanced's is 3, because Explore adds ECO 113 (measured on main).
- Moving BIO 165 to Year 2 Fall or Winter, or MAT 217 to Year 2 Fall, is accepted with free units unchanged, and leaves 2 major courses in Year 1. So a lighter Year 1 exists, and the Explore search misses it.
- Same pattern for Psychology BS + Business minor (Explore 4 units in Year 1, Balanced 4), and for Psychology BA + Biology minor (4 against 4).
- Owner definition: Explore = lighter Year 1, then rising (for example program units 5 / 6 / 6 / 7). Explore must put fewer program units (major, supporting courses from other departments, and minors) in Year 1 than Balanced, whenever a valid plan with the same free units allows it.
- Where to look: termsched.py lines 498-523, where Explore's Year 1 target sits. This is a guess, not checked: the cause may be that the target counts only intro courses, or that the weights let other costs win. Find the real cause and fix it.

A3. Speed and time-outs (to-do AD 1-2, G)
- Every plan should come back within 20 seconds; the form shows a spinner. Today the second look may run 25 seconds (optimize.py lines 74 and 83) and the site stops at 55 (api/_common.py 311).
- Measure first, on Linux: time the 12 spread cases listed under DONE A, the two AD cases, and the Balanced, basic-math plan of each of the 5 majors named in C1. Then fix: a faster search, a tighter cap on the second look, or both. The 12-second limit per variant is at optimize.py line 34.
  - AD case 1 (Economics + Sports Management + Business minor + Geology minor, calculus, entry 2027): measured on main at 50.5 seconds, returning free units of -2.75, so the programs need more than 35 units. The message must say that, with the number, and what would work.
  - AD case 2 (the same with a World Religions minor, precalculus, Explore): measured at 32 seconds earlier and at 7.1 seconds on main now; confirm it.
- A plan must not depend on how busy the server is (to-do G: Geology BA + Engineering Science gave extra tuition only when the machine was busy). Prefer limits counted in solver work, not seconds of the clock, where the solver allows it.
- When a plan cannot be finished in time, replace "The planner took too long for this major. Try again." (api/_common.py 313) with the specific reason and what would work. For example, name the combination and suggest dropping a minor, or say how many more seconds it needs.

A4. Same plan on every machine (to-do AH)
- Economics BA, basic math, entry 2026: on a Mac, PHI 165 and THS 173 both land in Year 2 Winter. On Linux, PHI 165 lands in Year 2 Fall. Plans of equal quality exist, and the two machines break the tie differently.
- Add a fixed tie-break so that equal plans are always ordered the same way on every machine. For example, a tiny cost that prefers earlier terms and then alphabetical course codes, small enough never to change free units or any warning.
- Show it: the same input twice gives the identical schedule, and the tie-break never changes the free-unit count of any plan in tests/check_plans.py.

A5. Smaller engine items
- FY03 (tests/known_failures.json):
  - The case: a transfer student who arrives in Winter of Year 1, after one full-time fall elsewhere. hanover_start can only name a fall today (api/_common.py 256-262), so the First-Year Seminar is not waived.
  - Add a separate field hanover_start_term (Fall by default, or Winter) in the engine, the API, the MCP tool input (route.js 124 and 249) and the form. Keep hanover_start as the fall year (2026 = the 2026-27 year). With Winter, waive FY 101 per catalogue lines 1306-1307.
  - Adding "hanover_start_term": "Winter" to FY03's input in tests/edge_cases_histories.json (line 767) is an approved test change. Make FY03 pass and remove it from known_failures.json.
- The 50-unit pair (to-do bundle 4): Elementary Education K-6 + Mild Interventions with Biochemistry, calculus placement, returns no term schedule and only "See the advisor notes". Give the specific reason (for example the units needed against the units that fit in four years) and what would work.
- Refusal wording (to-do AD 3): Round 3 removed the old "term, year, or class-standing rule" wording. Only confirm that the refusals for ECO 461, PSY 401 and PSY 462 name one rule and the earliest term that works.
- Filler courses (to-do V and 17):
  - A filler (an extra course added only to meet a unique-course rule) must be open to anyone: no admission, no permission of instructor, no field experience, and not a subject teaching-methods course (data/2026-27/restricted-courses.json lists the catalogue reasons). Prefer fillers that ran in both schedule years.
  - Programs with no own department (Asian Studies, Film Studies, Race and Ethnic Studies, World Religions) may take a filler from any department in their own course lists.
- Limits written in the catalogue text (to-do AF part c): where a program's catalogue paragraph states "only one of which can be at the 100-level", "from at least two different disciplines" or "one of those must be 300-level", enforce it as a requirement rule in the planner and in the independent checker (tests/oracle/check_plan.py). Report how many programs gained each rule. List any limit you could not model, with the reason.
- Comment fix (to-do N 1): the comment near engine/optimize.py line 55 says the variants "never change" the numbers. Only the free-class count is guaranteed by the code; reword it.

DONE A (check, then go to Part B)
1. Spread, on these 12 cases (Balanced, basic math unless given):
   - economics-ba
   - psychology-ba
   - economics-ba + business-ba
   - economics-ba + business-ba + art-history-minor
   - psychology-ba + sociology-ba + statistics-minor
   - english-ba + history-ba
   - mathematics-ba + computer-science-ba (calc)
   - biology-ba + chemistry-ba (precalc)
   - political-science-ba + international-studies-ba + spanish-minor
   - economics-ba + mathematics-minor + statistics-minor (calc)
   - history-ba + philosophy-ba + classics-minor
   - communication-ba + business-ba + journalism-minor

   Tracks: business-ba "Business (no track)"; english-ba "Literary Studies"; communication-ba "Communication (general)"; for any other major with tracks, the first listed. On main, all 12 finish in 1.5 to 6.6 seconds. For the 10 with a second major or a minor: spread is 2 or less, or the plan says why not. Free units are not lower than on main. No new 100-level course in Years 3-4. No new warning without its reason sentence. Report a table: case, spread before and after, free units before and after, seconds.
2. Explore: for the three Psychology cases in A2, Explore's Year 1 program units are lower than Balanced's, with equal free units.
3. Speed: every plan in DONE A1, the two AD cases and the Balanced, basic-math plans of the 5 majors named in C1 finish within 20 seconds on Linux, or returns a specific reason. Report the slowest five with seconds.
4. Same plan: each of the 12 cases, run twice, gives an identical schedule, and the GitHub (Linux) run matches.
5. FY03 passes. The 50-unit pair gives a specific reason. Filler and catalogue-limit counts are reported.

======================================================================
PART B - WHAT PEOPLE SEE (form and print view)
======================================================================
User problem: the plan in ChatGPT and the printed plan look different. Owner rule: "they cannot diverge". Several labels, colours and notes are wrong or missing.

B1. One layout (to-do AO)
- Both views draw the same HTML from renderPlan (web/plan-view.js 157). The print view wraps it in <div class="document"> (planDocument, 283), and only inside that wrapper do the Round 3b rules apply (lines 111-153): tall page-1 boxes, compact colourless list, majors side by side.
- The form (web/planner-widget.js) has no wrapper, so it still shows bordered cards (lines 78-89).
- Make the form use the same wrapper and rules. The form adds only its own buttons and move/replace controls. Delete the form-only rules this replaces.
- On screen, .document gets max-width:100% (the fixed 7.9in width applies in print only). Otherwise the form overflows a 760px ChatGPT window, because the form adds 16px padding on each side (planner-widget.js line 7).
- On a phone (narrower than 650px) both views show one column.
- The page breaks, the footer and the print colours stay under @media print only.

B2. Shared colours (to-do AN)
- Today only a course counting for both majors gets a split colour (line 201 adds "combo" only for M1+M2; line 70 draws two colours on a diagonal).
- Make every course that counts for two things split its card into both colours (M1+C, M2+C, Mi+C, M1+Mi, etc.), and a course that counts for three (M1+M2+C) split into three.
- Use the same colours as the legend.
- The legend explains the split in one line, for example "Split colour: counts for more than one".
- Text must keep at least 4.5:1 contrast on every colour (WCAG 2.2, success criterion 1.4.3).

B3. Smaller display items
- Title (to-do AL 2): the form says "HCplanner" at the top (web/planner-widget.js 58). Change it to "HC - Planner", the plugin's name.
- Extra course chip (to-do M): a filler course shows the ordinary "Major" chip on its card. Show "extra course" instead, as the plan text already says (optimize.py 886).
- Notes (to-do E and 16):
  - Check that ECO 461 ("Winter term only, senior standing") sits under "Runs only in set terms: already built into this plan" and that the note no longer names the Economics Department twice; fix what is left.
  - For Business Finance + Economics, the advisor note on the 7 unique Economics courses must say that it counts the MAT 113 math cognate, which the catalogue lists apart from the 11 major courses (p.89), and what the plan would need if it does not count.
- Two advisor notes from the Registrar's Major/Minor Declaration page (to-do AG), for every plan with a major or minor:
  - "Each major and minor needs a GPA of at least 2.0, with no more than two courses in the D range (Registrar's Major/Minor Declaration page). This plan cannot check grades."
  - "Declare each minor with the Registrar before you graduate (Registrar's Major/Minor Declaration page)."

  Put them in group 0, next to BEFORE DECLARING (optimize.py 1345). Do NOT add the page's one-shared-course limit: that waits for the Registrar.
- The new hanover_start term from A5 appears on the form as a choice (Fall or Winter) next to the existing year.

DONE B (check, then go to Part C)
1. For the same plan, the form HTML and the print view HTML both carry class="document", and the form shows the compact list. Add this check to tests/check_print.mjs or tests/check_presentation.mjs.
2. A course that counts for M1+C, one for Mi+C and one for M1+M2+C each carry the right split, checked in a test. The contrast check passes.
3. The title reads "HC - Planner". The extra-course chip, the two Registrar-page notes and the MAT 113 note are found in real output of a real plan (not only in code).
4. FORM_URI is planner-v49. Updating tests/check_reply.mjs lines 76 and 390 to planner-v49, and line 279 to the new hash, is an approved test change; list them. FORM_URI must be v49, the build check passes (npm run build:widget, then git diff on the built files), and you report the new form SHA-256.
5. The Round 3b print checks still pass (one-page list, side by side, complete headings).

======================================================================
PART C - TESTS
======================================================================
User problem: today 100 of the 189 reviewer edge cases are Economics, and 18 majors have none. The 12,000-move sweep varies only course and term. Most majors are barely tested.

C1. Per-major test for all 49 majors (to-do AC)
Generate one test set per major from that major's own data files, with no cases written by hand.
- Known-good plan, plus a separate prerequisite check. This check must know "concurrent enrollment" (MAT 113 with MAT 101, catalogue text line 6970).
- Edge cases that break exactly ONE rule each:
  - prerequisite: the same term is refused, naming the prerequisite; the next offered term is accepted;
  - offering;
  - class standing;
  - full term;
  - late start: Year 3 works, and Year 4 is flagged when the prerequisite chain is longer than the terms left.
- Combinations, 3-way, with VALID values only. For BS majors the second-major factor is "none" only (data/2026-27/double-majors.json, "ba_only"). Factors: second major (none, most shared courses, none shared and heavy, none shared and light), minor 1, minor 2, math, pacing, entry year, language.
  - Generate them with Microsoft PICT (github.com/microsoft/pict, MIT licence; 3-way with /o:3; constraints keep forbidden pairs out).
  - Install it in the test job by building from source (cmake and make), or from a release binary if one exists for Linux.
  - Each forbidden item also gets one case of its own: a BS second major, and a minor in the major's own field. It must be refused with that reason.
- Relations that need no known answer:
  - adding a minor never raises free units;
  - a higher math placement never lowers them;
  - swapping the two majors gives the same free units;
  - Balanced and Explore give the same free units;
  - the same input twice gives the same plan.
- Pass rules: as in tests/sweep.py, plus every plan within 20 seconds and every refusal naming one specific reason.
- Run 5 fixed majors on every pull request: economics-ba, psychology-ba, biology-bs, music-ba, education-elementary-ba.
- Run all 49 once, at the end of this round. A manual workflow can only be started for a workflow that exists on the default branch, and plan-checks.yml is already there with workflow_dispatch. So add the 49-major job to .github/workflows/plan-checks.yml with `if: github.event_name == 'workflow_dispatch'` and timeout-minutes: 240, then start it with `gh workflow run plan-checks.yml --ref codex/round4`. If you lack GitHub access to start it, say so, and the owner's reviewer will start it. Report its result and run time.

C2. Combinatorial test over plan inputs and moves (to-do AA)
Use PICT for this too (PICT supports constraints, which ACTS Basic does not, so the owner's ACTS request is not needed).
- Factors: major, second major, minor, math placement, entry year, earlier moves, course, term. 3-way.
- Run each case through run_plan with the same pass rules as the move sweep:
  - every plan passes the checker;
  - every refusal names its reason;
  - every suggested term works.
- Keep the full move sweep as an end-of-round check only.

C3. Test follow-ups (to-do N 2-3)
- tests/check_if_no.py: add student N2, a transfer student (T18), a certificate profile, Nursing N1a and N1e, and Economics + Business Finance.
- Report timing separately instead of failing a test when one run is slow, except the new 20-second rule in C1. Turning check_if_no.py's speed failure ("PASS if same and faster", line 30) into a printed timing line is an approved test change.

DONE C
1. The per-major generator, the PICT models and the 5-major job are in the GitHub checks and pass.
2. The manual 49-major workflow ran once on Linux. Report passes, failures and run time. Each failure is either fixed, or listed in tests/known_failures.json with a specific reason.
3. C2 runs, and its failures are fixed or listed the same way.
4. All existing checks pass in the single full run at the end.

======================================================================
LINE BUDGET
======================================================================
- Part A: about +250 net code lines.
- Part B: about +40 net (B1 deletes the card rules, so it may come out lower).
- Part C: about +450 net test lines.
- Data-file changes do not count.
- Report git diff --stat, lines removed, and total code lines before and after. Give a reason for anything over budget.

======================================================================
REPORT (short, plain English; the reader is not a programmer)
======================================================================
- Part A:
  - the DONE A1 table;
  - the three Explore cases (Year 1 units, Balanced vs Explore);
  - the slowest five plans with seconds;
  - FY03;
  - the 50-unit pair message, pasted exactly;
  - filler and catalogue-limit counts.
- Part B:
  - what changed, in five lines or fewer;
  - the new form SHA-256.
- Part C:
  - per-PR results;
  - the 49-major run (passes, failures, time);
  - every new entry in known_failures.json with its reason.
- Every test change, with file, line and reason.
- Items not done, with the reason.
- Attach as PDF printouts: Economics + Business + Art History minor; Psychology BA + Business minor, Explore; the 28-row plan (kinesiology-integrative-physiology-ba + music-ba + physics-minor + classics-minor, calc). Attach also one screenshot of the form in a ChatGPT-sized window (about 760px wide) for the first plan.
