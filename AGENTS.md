# AGENTS.md - standing rules for coding agents in HCplanner

The owner is an economist, not a programmer. He reads your final report, not your progress. Questions in the middle of a task cost him the most, so decide for yourself under these rules and record each decision.

## When to stop and ask
Stop only for one of these two reasons:
1. A step that cannot be undone: merging, releasing, deleting data or branches, or changing anything outside this repository.
2. Missing access: a permission, a secret or a service you cannot reach.

For anything else, decide, carry on, and list the decision under "Decisions I made" in the report, with the reason. If one item cannot be finished, finish the rest and report that item as "Not done: <reason>". Never stop the whole task for one item.

## When the prompt and the repository disagree
Trust the repository: a file, a line number, a field type, or where a script lives. Use what is really there, note the difference under "Decisions I made", and carry on.

## When goals collide, this order wins
1. A correct plan: it passes the independent checker and follows the catalogue.
2. The student's own choice (for example Explore, a chosen course, a move).
3. Free units.
4. Even spread of major and minor courses across years.
5. Speed.

## Tests
Allowed without asking:
- Updating an expected value when the plan or text improved on purpose. List file, line, old value, new value and reason.
- Correcting a test you wrote in this same task.

Never allowed:
- deleting a test;
- widening a tolerance or time limit;
- skipping a case;
- adding an existing test to tests/known_failures.json.

If one of these seems needed, do not do it. Report it as "Not done: <reason>".

Running tests:
- While fixing, run only the failing cases plus a small fixed sample.
- Long sweeps run once, at the end, on Linux (GitHub checks). Never judge results on a Mac.
- The final commit must not use [skip ci].

## Code
- Edit files in place; never regenerate a whole file.
- When you replace code, delete the old code in the same change.
- Report git diff --stat, the lines removed, and the total code lines before and after, against the line budget in the prompt.

## Words students and advisors see
- Every refusal, error or time-out names the specific reason and what would work instead. Never a generic "try again".
- Tool descriptions describe the tool only; they never tell the chat how to word its reply.
- Plain English, written for a 22-year-old college student.

## The form
The Hanover Guide shows the form exactly as this repository sends it, with no fingerprint check, so a form change reaches the Guide by itself. When the form changes (web/planner-widget.js, web/plan-view.js):
- bump FORM_URI in app/api/mcp/route.js, because ChatGPT keeps saved copies of the form by that address;
- then add the new address and fingerprint as the last line of app/api/mcp/form-versions.json (`node tests/check_form_version.mjs` prints the line and fails if the form changed without a bump);
- keep exactly one <head> tag in the form, because the Guide refuses a form without one;
- report frame height only with the standard ui/notifications/size-changed message.

Do not edit the Guide repository.

## Leave the folder clean
Before finishing: delete test output you created that the repository does not track (most of results/ is not tracked), remove working copies (worktrees) you created once their pull request is merged, and run `git status` in the main folder. Report its output. It must show no changes from you.

## Report
Short, plain English. Sections:
- what changed;
- checks with links;
- Decisions I made;
- Not done;
- test changes;
- line counts;
- `git status` output.
