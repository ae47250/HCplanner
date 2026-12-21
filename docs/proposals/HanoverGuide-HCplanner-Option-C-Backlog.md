# Hanover Guide / HCplanner — Expandable panels and compact catalogue answers

**Backlog proposal · 21 December 2026 · Awaiting owner approval**

Claude, add this as one item to the Hanover Guide to-do list. Record the proposal only. Do not implement it, open a PR, or deploy anything. Keep the source links with the item so you can consult them alongside your own research.

**Visual reference** — `HanoverGuide-Option-C-Four-Templates.html` (standalone mockup). The four example buttons, pixel counters, sample form and preview labels are demonstration controls. Leave them out of production.

## Student experience

A student reading a requirements table may need more room than the conversation column provides. They should be able to enlarge the answer, then return to the same plan, selections and unfinished message in one click.

| Desktop view | Conversation | Planner | Control |
|---|---|---|---|
| Default | One third | Two thirds | Expand chat or Expand planner |
| Reading | Full available width | Hidden | Restore split view |
| Planning | Hidden | Full available width | Restore split view |

- Remove the 1,330 px outer width cap on the HCplanner page. Keep 20 px desktop side padding and the 24 px panel gap. Allow the header and content to align across the window.
- Put a clearly labeled button at the top right of each panel. Keep it accessible while scrolling. Restore with the same button or Escape when the page has focus. Preserve visible keyboard focus and avoid overriding controls inside the planner.
- Hide the inactive panel in place. Keep the planner iframe mounted. Preserve chat history, drafts, selections, generated plan and scroll positions. Switching views should make no new planner or AI request.
- Let tables use the available width. Limit prose to about `68ch` for comfortable reading. This CSS unit approximates text width and does not guarantee a character count. Wrap long text and keep any necessary horizontal scrolling inside the table.
- Retain the stacked layout at 900 px and below. Give both panels the available mobile width. Omit expansion controls where they add no useful distinction.

## Four answer formats

Choose the format from the student's question automatically. Use short headings, one icon, selective bold, at most one useful callout and a compact catalogue year and page reference. Answer narrow factual questions directly.

| Example | Content and order |
|---|---|
| GER 201 | Code and title, credit and grading line, complete description, compact prerequisites and availability table. Distinguish schedule data from catalogue wording. |
| Economics BA | Total and major/cognate breakdown, one table with requirement, courses and number to take, then key restrictions. Distinguish advice from requirements. |
| Environmental Science core | Group common requirements and eligible alternatives. Give each course a bold title, short facts line and complete description. Preserve paired courses and track restrictions. |
| Can I repeat a failed course? | Answer and approval first, then a short consequences table. Preserve exceptions and label any illustrative example. |

**Verbatim rule** — Preserve the full catalogue description for every course in either view, including punctuation, conditions, fees and designations. Only page wrapping may change. Keep explanatory text separate. If the source is incomplete, retrieve the relevant catalogue page or disclose the gap. Never invent missing wording.

## Smallest likely implementation

Check the current [Hanover Guide source](https://github.com/ae47250/HanoverGuide) before coding. These are starting points from the December review.

- [hc.py](https://github.com/ae47250/HanoverGuide/blob/main/hc.py) — inspect the panel CSS and `message()` renderer. Add layout toggles and safe rendering for headings, tables, emphasis and callouts. Keep untrusted text escaped.
- [hc_chat.py](https://github.com/ae47250/HanoverGuide/blob/main/hc_chat.py) — apply the compact answer guidance only to HCplanner. Check what the engine already supplies. The ChatGPT plugin instructions are a reference, not a guarantee of how Hanover Guide renders responses.

Keep the existing planner engine, calculations, catalogue data, EconPlanner and Career Advisor unchanged. No new service is proposed.

## Acceptance criteria if approved later

1. Each example remains readable in split and expanded views. No content disappears or changes wording. No page-wide horizontal scroll.
2. Expand and restore either panel without losing state. Verify with a draft and an existing plan.
3. Check a wide desktop and a narrow phone. Confirm that prose stays readable and tables can use extra space.
4. Compare all eight example descriptions with the 2026–27 catalogue, PDF pp. 110 and 119. Check requirements on pp. 89 and 109 and the repeat policy on p. 15.

## Sources and limits

- [Microsoft VS Code — Maximize Panel size](https://code.visualstudio.com/docs/configure/custom-layout#_maximize-panel-size) documents an upper-right control that maximizes and restores a panel. This is a product precedent.
- [W3C WCAG 2.2 — Visual Presentation, SC 1.4.8](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html) explains long-line reading difficulties and the Level AAA provision for a mechanism to limit line length to 80 characters for Latin text.
- [W3C WAI — Writing for Web Accessibility](https://www.w3.org/WAI/tips/writing/) supports descriptive headings and concise structure.
- [GOV.UK Design System — Tables](https://design-system.service.gov.uk/components/table/) recommends tables for scanning and comparing related information.
- [U.S. Web Design System — Summary box](https://designsystem.digital.gov/components/summary-box/) cautions against redundant summaries on short pages.

The split ratio, removal of the outer cap, 68ch target, Escape shortcut and four formats are Hanover Guide design choices. The sources do not establish that this layout is best for Hanover students. The mockup demonstrates the interaction only.
