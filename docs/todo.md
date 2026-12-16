# HCplanner to-do list

Goal: make HCplanner as trustworthy and accurate as it can be, apart from the questions only the Registrar can answer (docs/registrar-questions.md, on hold). Items come from what worked in EconPlanner and PathFinder (review of Dec 1, 2026).
Updated Dec 16, 2026. One row per item. When an item is done, move its row to docs/done.md; do not add a second line.
Full earlier detail of every item, and all finished work: docs/done.md.

## Now

- **In progress:** Round 4 (Codex), pull request #60, draft, not merged. Standard checks fail (run 49789939002) and the all-49-majors check fails (run 49789932218); C2 and the move sweep pass.
- **What is wrong in #60 (checked Dec 16):** main passes S21, T3, R12 and D6; #60 fails them. D6 now returns a plan with negative free units (-1.5; -5.5 cautious) where main correctly refuses. R12 loses the "Heavy terms" and "Chemistry (BA)" notes. S21 and T3 (Economics only, 8 terms left) get no term plan, only a claim that the courses do not fit; main gives a full plan. Largest double-major PDF has a nearly empty page 7. History + International Studies + Communication minor times out (504 at 45 s). The music-returner test is out of date (the course it moves now starts in another term), not a planner fault. Test changes: tests/check_if_no.py timing change was approved in the Round 4 prompt; the International Studies label change loosens nothing; tests/check_presentation.mjs now compares form and print only after removing page scripts, which no approval names. The final report dropped the explanations an earlier version gave.
- **Waiting on Agust:** chat reply opening (O); delete branches (AI).
- **Next:** Codex fixes #60 (prompt by Claude), then Claude releases it with the Guide update for form v49.

## Open

| # | Item | Who | Status |
|---|---|---|---|
| Spread | Even spread of major and minor courses across the four years, all programs together: heaviest year minus lightest at most 2 program units; when the even plan adds a warning, show it with the reason in plain words; a 200-level Core course may go in Year 1 (owner decisions Dec 15, docs/done.md) | Codex | Asked in Round 4 Part A (#60); not yet checked |
| Speed | Cap the second look so no plan exceeds a set time (owner: up to 20 s with a spinner); report the slowest of the full panel | Codex | Asked in Round 4 Part A (#60); not yet checked |
| AM | Explore must give a lighter Year 1 than Balanced when one exists (Psychology BA + Business minor, Psychology BS, Psychology BA + Biology minor) | Codex | Asked in Round 4 Part A (#60); not yet checked |
| AD | (1) Economics + Sports Management + Business and Geology minors, calculus, 2027: no plan in 55 s and a generic message. (2) Same with World Religions minor, precalculus, Explore: 32 s. (3) Leftover: a refusal names the one rule (part 3 itself released in PR #46) | Codex | Asked in Round 4 Part A (#60); not yet checked |
| G | (1) Plan can depend on server speed (Geology BA + Engineering Science). (2) Engineering with the cautious reading took 42.5 s live. (3) Not known how many plans take over 12 s alone | Codex | Asked in Round 4 Part A (#60); not yet checked |
| FY03 | Winter start for transfer students | Codex | Asked in Round 4 Part A (#60); not yet checked |
| AF | Enforce the limits in the catalogue text ("only one at the 100-level" and the like); the checker itself is done (PR #46). Hand-check the programs where the planner schedules fewer courses than the catalogue: Latin, Sustainability Studies (both still "unresolved" in tests/catalogue_disagreements.json, 12 unresolved entries in all) | Codex | Asked in Round 4 Part A (#60); not yet checked |
| V, 17 | Filler courses open to anyone; programs with no own department | Codex | Asked in Round 4 Part A (#60); not yet checked |
| Edu | Elementary Education K-6 + Mild Interventions with Biochemistry, calculus: 50 units, no schedule; give the specific reason and a checked alternative | Codex | Asked in Round 4 Part A (#60); not yet checked |
| AO | One layout for the in-chat form and the print view ("they cannot diverge") | Codex | Asked in Round 4 Part B (#60); not yet checked |
| AN | Shared colours for any course that counts twice (Mi+C, M1+C) and three colours for three | Codex | Asked in Round 4 Part B (#60); not yet checked |
| AL | Form title "HC - Planner" (part 1, the chat reply, is done) | Codex | Asked in Round 4 Part B (#60); not yet checked |
| M | Card shows an "extra course" chip, not "Major" | Codex | Asked in Round 4 Part B (#60); not yet checked |
| E, 16 | Note wording: ECO 461 heading and source named twice; MAT 113 counted in Economics' 7 own courses | Codex | Asked in Round 4 Part B (#60); not yet checked |
| GPA | Two advisor notes from the Registrar declaration page: major/minor GPA 2.0 and at most two D grades; declare a minor before graduating | Codex | Asked in Round 4 Part B (#60); not yet checked |
| Tests | Every pair of majors; a screen = PDF check; a release check after each merge | Codex | Asked in Round 4 Part C (#60); not yet checked |
| AC, AA | Per-major tests for all 49 majors with Microsoft PICT 3-way combinations (replaces the ACTS plan) | Codex | Asked in Round 4 Part C (#60); not yet checked |
| N | Reword the "never change" comment in engine/optimize.py; add students to tests/check_if_no.py; report timing separately instead of failing when one run is slow | Codex | Asked in Round 4 (comment: Part A5; students: Part C3) (#60); not yet checked |
| AH | Same input gave a different plan on a Mac and on Linux. The live site runs on Linux. Fix steps: final sweeps on Linux; tests read starting terms from the plan; later a fixed tie-break. Decided Dec 16 in the approved Round 4 fix-pass prompt: identical on Linux, Mac differences accepted (Agust can revisit) | Codex | In #60 |
| O | The chat reply still opens with the Registrar paragraph (app/api/mcp/route.js, search "Ask the Registrar"). Agust said Dec 7 to look again once the PDF exists; it now does | Agust decides | Waiting on Agust |
| AI | Delete merged branches (GitHub refuses branch deletion from Claude's workspace). HCplanner: claude/agents-md, claude/fixpass-prompt, claude/round3-mockups, claude/round4-prompt-fix, claude/todo-aj-done, claude/todo-ak-done, claude/todo-al1, claude/todo-ao-onelayout, claude/todo-bundle, claude/todo-core-lookup, claude/todo-display, claude/todo-explore, claude/todo-hc-plugin, claude/todo-round3-done, claude/todo-round3b-done, claude/todo-round4, claude/econ-todo, codex/core-lookup, codex/round3-presentation, codex/round3b-document, codex/hc-readonly-stage3 (PR #20 closed Dec 16), and claude/todo-rewrite once this change is merged. HanoverGuide: claude/agents-md, codex/econ-card-door, codex/hc-readonly-stage3 (its PR #1 closed unmerged), claude/accept-v47, claude/trim-v47, claude/accept-v48, claude/trim-v48, codex/econ-form-door. Agust decides: whole-elective-slots and claude/project-thread-cvetjj (closed unmerged, replaced later) | Agust | Waiting on Agust |
| AP | When the student clicks "Change your choices", clear the chat's copy of the old plan (idea from closed PR #20) | Codex | After Round 4 |
| P | Leftovers of the PDF: the printed HCplanner sample for the Vice Provost meeting; check that the PDF prints every warning the card prints | Claude | Open |
| R3 | Round 3 leftover: web/econ-guide.js still has a thick left bar (.resume, border-left 4px) | Codex | Open |
| 16R | Ask the Registrar: does MAT 113 count in Economics' 7 courses of its own? (not yet in docs/registrar-questions.md) | Agust (Registrar) | Open |
| H | Engineering BS: put the language pair in Year 1, or ask the Engineering Director | Agust decides | Open |
| B | Physics BA could keep its language pair together with German or Latin (choose the language by class time) | Codex | Open |
| AG | Does the Registrar's one-shared-course rule govern, or the catalogue? | Agust (Registrar) | Open |
| 8 | Registrar and department questions (docs/registrar-questions.md) | Agust | On hold |
| AE | One button fills the Registrar's major and minor declaration forms | Agust gets the minor form, then Codex | Last |
| 1 | Compare about 10 plans with real MyHanover degree audits | Agust | Not started |
| 7 | An advisor checks plans for 3-4 majors; a small student pilot | Agust | Not started |

## Working rules

AGENTS.md (in this repository) holds the rules for coding agents. Also: Claude reviews every test change in an agent pull request; every element of an approved prototype goes on the build checklist; long sweeps run once, at the end; every refusal says why and what works; a reviewer checks the wording of reports to Agust.
