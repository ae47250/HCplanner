# HCplanner to-do list

Goal: make HCplanner as trustworthy and accurate as it can be, apart from the questions only the Registrar can answer (docs/registrar-questions.md, on hold). Items come from what worked in EconPlanner and PathFinder (review of Dec 1, 2026).
Updated Dec 16, 2026. One row per item. When an item is done, move its row to docs/done.md; do not add a second line.
Full earlier detail of every item, and all finished work: docs/done.md.

## Now

- **Released Dec 16, 2026:** Round 4 (PR #60, merge d583c5d; form planner-v49). All four final check runs passed on b00c0d4: standard 14 jobs, all 49 majors (3,027 passed), generated moves (440 passed), every course moved to every term (12,216 moves, 0 failures). Live check: Economics BA and Psychology BA + Business minor (Explore) plans passed the independent check (4.3 s, 2.9 s); ChatGPT tools refreshed. 31 generated cases stay on tests/known_failures.json.
- **Waiting on Agust:** delete branches (AI); ask the Engineering Director question 52 (H).
- **Next:** one last small code round: O, AP, R3, B, P leftovers.

## Open

| # | Item | Who | Status |
|---|---|---|---|
| O | Move the Registrar line out of the chat reply's opening to one line near the end pointing to the advisor notes, so chat, form and PDF match (app/api/mcp/route.js, search "Ask the Registrar") | Codex | Decided Dec 16 (Agust); last small code round |
| AI | Delete merged branches (GitHub refuses branch deletion from Claude's workspace). HCplanner: claude/agents-md, claude/fixpass-prompt, claude/round3-mockups, claude/round4-prompt-fix, claude/todo-aj-done, claude/todo-ak-done, claude/todo-al1, claude/todo-ao-onelayout, claude/todo-bundle, claude/todo-core-lookup, claude/todo-display, claude/todo-explore, claude/todo-hc-plugin, claude/todo-round3-done, claude/todo-round3b-done, claude/todo-round4, claude/econ-todo, codex/core-lookup, codex/round3-presentation, codex/round3b-document, codex/hc-readonly-stage3 (PR #20 closed Dec 16), claude/todo-rewrite, claude/todo-fix, codex/round4, docs/agents-no-fingerprint, and claude/todo-round4-released once this change is merged. HanoverGuide: claude/agents-md, codex/econ-card-door, codex/hc-readonly-stage3 (its PR #1 closed unmerged), claude/accept-v47, claude/trim-v47, claude/accept-v48, claude/trim-v48, codex/econ-form-door. Agust decides: whole-elective-slots and claude/project-thread-cvetjj (closed unmerged, replaced later) | Agust | Waiting on Agust |
| AP | When the student clicks "Change your choices", clear the chat's copy of the old plan (idea from closed PR #20) | Codex | After Round 4 |
| P | Leftovers of the PDF: the printed HCplanner sample for the Vice Provost meeting; check that the PDF prints every warning the card prints | Claude | Open |
| R3 | Round 3 leftover: web/econ-guide.js still has a thick left bar (.resume, border-left 4px) | Codex | Open |
| 16R | Ask the Registrar: does MAT 113 count in Economics' 7 courses of its own? (not yet in docs/registrar-questions.md) | Agust (Registrar) | Open |
| H | Engineering BS: language pair stays in Year 2 (class times clash with MAT 122 and PHY 186) | Agust asks the Engineering Director (question 52 in docs/registrar-questions.md) | Decided Dec 16 (Agust): leave the planner as is; waiting on the Director |
| B | Physics BA could keep its language pair together with German or Latin (choose the language by class time) | Codex | Open |
| AG | Does the Registrar's one-shared-course rule govern, or the catalogue? | Agust (Registrar) | Open |
| 8 | Registrar and department questions (docs/registrar-questions.md) | Agust | On hold |
| AE | One button fills the Registrar's major and minor declaration forms | Agust gets the minor form, then Codex | Last |
| 1 | Compare about 10 plans with real MyHanover degree audits | Agust | Not started |
| 7 | An advisor checks plans for 3-4 majors; a small student pilot | Agust | Not started |

## Working rules

AGENTS.md (in this repository) holds the rules for coding agents. Also: Claude reviews every test change in an agent pull request; every element of an approved prototype goes on the build checklist; long sweeps run once, at the end; every refusal says why and what works; a reviewer checks the wording of reports to Agust.
