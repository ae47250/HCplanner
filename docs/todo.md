# HCplanner to-do list

Goal: make HCplanner as trustworthy and accurate as it can be, apart from the questions only the Registrar can answer (docs/registrar-questions.md, on hold). Items come from what worked in EconPlanner and PathFinder (review of Dec 1, 2026).
Updated Dec 16, 2026. One row per item. When an item is done, move its row to docs/done.md; do not add a second line.
Full earlier detail of every item, and all finished work: docs/done.md.

## Now

- **Released Dec 16, 2026:** Round 4 (PR #60, form v49) and the last small round (PR #67, form v50: Registrar line moved to the end of the chat reply, "Change your choices" clears the chat's old plan, thin outline on the economics guide). Both checked live; ChatGPT tools refreshed.
- **Waiting on Agust:** delete branches (AI); ask the Engineering Director question 52 (H).
- **Next:** no code round planned. Open: Vice Provost sample PDF (Claude), Registrar and Director questions, people checks, branch cleanup.

## Open

| # | Item | Who | Status |
|---|---|---|---|
| AI | Delete merged branches (GitHub refuses branch deletion from Claude's workspace). HCplanner: claude/agents-md, claude/fixpass-prompt, claude/round3-mockups, claude/round4-prompt-fix, claude/todo-aj-done, claude/todo-ak-done, claude/todo-al1, claude/todo-ao-onelayout, claude/todo-bundle, claude/todo-core-lookup, claude/todo-display, claude/todo-explore, claude/todo-hc-plugin, claude/todo-round3-done, claude/todo-round3b-done, claude/todo-round4, claude/econ-todo, codex/core-lookup, codex/round3-presentation, codex/round3b-document, codex/hc-readonly-stage3 (PR #20 closed Dec 16), claude/todo-rewrite, claude/todo-fix, codex/round4, docs/agents-no-fingerprint, claude/todo-round4-released, codex/round5-small, and claude/todo-round5 once this change is merged. HanoverGuide: claude/agents-md, codex/econ-card-door, codex/hc-readonly-stage3 (its PR #1 closed unmerged), claude/accept-v47, claude/trim-v47, claude/accept-v48, claude/trim-v48, codex/econ-form-door. Agust decides: whole-elective-slots and claude/project-thread-cvetjj (closed unmerged, replaced later) | Agust | Waiting on Agust |
| P | Printed HCplanner sample for the Vice Provost meeting (the PDF-matches-card check is done: form and print must now be identical, PR #60) | Claude | Open |
| 16R | Ask the Registrar: does MAT 113 count in Economics' 7 courses of its own? (not yet in docs/registrar-questions.md) | Agust (Registrar) | Open |
| H | Engineering BS: language pair stays in Year 2 (class times clash with MAT 122 and PHY 186) | Agust asks the Engineering Director (question 52 in docs/registrar-questions.md) | Decided Dec 16 (Agust): leave the planner as is; waiting on the Director |
| AG | Does the Registrar's one-shared-course rule govern, or the catalogue? | Agust (Registrar) | Open |
| 8 | Registrar and department questions (docs/registrar-questions.md) | Agust | On hold |
| AE | One button fills the Registrar's major and minor declaration forms. EconPlanner fills the major form for Economics since Dec 16, 2026 (its `lib/forms/major-declaration.js` holds the form's field names). Before doing it here for every major: the form has a printed Culminating Experience line, and the 2026-27 data marks that course for 41 of 51 majors. Communication's is named in the catalogue (COM 461 or 463) but not marked in its tracks. For Chemistry BA and BS, Data Science, English, Gender Studies, Kinesiology BA and BS and Sports Management the catalogue's requirement sentence does not say which course it is, so the owner or the department must say. | Agust gets the minor form and names those culminating courses, then Codex | Last |
| EP | Make HCplanner do what EconPlanner does (owner, Dec 16, 2026: EconPlanner is a subset of HCplanner and the two behave the same). Chat rules already match since the Dec 16 explore round. To build here, for every major: (1) study abroad in a chosen term, (2) early graduation, (3) who teaches a course and when it meets (a course-facts tool like EconPlanner's `course_info`, from the Registrar schedule files already in this repo), (4) the filled Registrar form (item AE). Copy EconPlanner's behaviour and wording; do not design it again. Each of the four is a round of its own. | Claude or Codex, one round each | To do |
| 1 | Compare about 10 plans with real MyHanover degree audits | Agust | Not started |
| 7 | An advisor checks plans for 3-4 majors; a small student pilot | Agust | Not started |

## Working rules

AGENTS.md (in this repository) holds the rules for coding agents. Also: Claude reviews every test change in an agent pull request; every element of an approved prototype goes on the build checklist; long sweeps run once, at the end; every refusal says why and what works; a reviewer checks the wording of reports to Agust.
