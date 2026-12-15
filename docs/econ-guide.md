# Economics guide: what it is and how it works

Plain-language notes for the "Eco 114: Should I major in Economics" ChatGPT plugin and its printable guide. Last updated December 15, 2026.

Status: live and tested. Students get the guide in the chat and can print it as 3 pages.

## The goal

Show a Hanover student in any major what economics adds to that major, for the jobs they want. The guide names the skills employers ask for that the student's own major doesn't give them, and shows how economics courses would strengthen a job application.

It is a recruiting piece for the economics minor, second major or single courses. It is honest and sourced. It is not a course planner. HCplanner does exact courses and counts.

## How it works, in four steps

1. **The student answers two questions in ChatGPT**: their major, and the kind of job they want. A student who says "not sure yet" gets one more question. An advisor can skip the questions by typing everything in one line.
2. **ChatGPT writes the guide in the chat.** It picks two or three "gains" (economics courses that fit the student's jobs) from a fixed list of seven.
3. **The student asks for the printable guide.** ChatGPT calls the `open_econ_guide` tool. A small card appears with one button: "Open printable guide."
4. **The button opens a print page** with a "Print / Save as PDF" button. The student saves the PDF or prints it.

Nothing is stored. The tool checks the input and hands it straight back. The student's answers travel to the print page inside the link itself, after the `#`, so they never reach the server.

## Is there a fixed template for the PDF? Yes

The PDF is always three Letter pages with the same layout. Most of the words are fixed too.

**Fixed, the same for every student** (kept in `web/econ-guide.js`, checked against the original sources on December 13, 2026):

- Page 1: what you learn in economics, where Hanover economics graduates have worked, the three New York Fed figures, and the line that these are group averages.
- Page 2: for each gain, the title, the paragraph on what you learn, the "Builds on" line and the résumé line.
- Page 3: the internship paragraph, the "what it takes" paragraph, next steps 1 and 2, the sources, and the footer.

**Changes per student** (sent by ChatGPT, each with a length limit):

| What | Limit |
|---|---|
| The student's major | 60 characters |
| Business track: finance, other, or not a Business major | one of three |
| What the student said they want | 220 characters |
| Which 2 or 3 gains, each with a "For you" line | 240 characters each |
| Up to 2 other electives | from the same list of seven |
| The third next step | 170 characters |

ChatGPT cannot reword the checked facts, because it never sends them. It only sends choices and the short personal lines. If anything is over a limit, the tool refuses and says exactly which field and why.

## What the student sees on the screen

1. **In the chat:** a greeting, then the two questions. The jobs question is a numbered list, and the student can answer with numbers or their own words.
2. **In the chat:** the guide in three parts.
   - "Economics and your [major] major"
   - "What economics adds for the jobs you want"
   - "More ways to stand out, and your next steps"
3. **A card** titled "Your economics guide" with the button "Open printable guide."
4. **The print page:** the same guide laid out as three pages, with a "Print / Save as PDF" button on top and a hint for iPhone and Android. The button and hint do not print.

The student never sees tables, lists of course numbers, salary figures for themselves, or job openings.

## Have we researched what students look for when choosing a major or minor?

Partly. Here is what we have, and what we don't.

**What the research says about choosing a major:**

- **Taste comes first.** In Wiswall and Zafar's study, what students enjoy was the biggest factor in their choice of major. Expected pay and ability mattered, but much less. So the guide starts from the student's own interests and jobs, not from pay.
- **Students get pay wrong.** Conlon's field experiment found undergraduates were "substantially misinformed" about salaries by major. So the guide shows real figures with the comparison group next to them, and never promises a salary to one person.
- **People like them, from their own school, matter.** Porter and Serra brought successful economics graduates of the same university into intro classes, and more women went on to major in economics. So the guide names real employers of Hanover economics graduates and sends the student to talk to a Hanover alum.
- **Plain, neutral writing works better than sales talk.** Nielsen Norman Group measured the same web page in different styles. The neutral version scored 27% better than the promotional one. Their research on college students found students are goal-driven and skip anything that looks like a wall of text. So the guide uses short paragraphs, clear headings and no hype.
- **Length loses young readers more than hard words do, and two tones fail: talking down and trying to sound cool.** That is from the same Nielsen Norman Group research on college students and young adults, as read by our reviewer on December 15.

**What we have not researched:** how students choose a *minor* or a second major specifically. We found no study on that. The guide's treatment of the minor rests on the research about majors plus our own judgement. We also have not tested the guide with real Hanover students yet. That is on the to-do list.

## The language rule

Everything a student reads, on the screen and in the PDF, is written for an 18 or 19-year-old college student who is not an economics major. Many are in their first year and don't know college terms yet.

- Short sentences and everyday words.
- Explain a college term the first time, in a few words: minor, double major, elective, internship.
- Plain words first, the course code small after.
- No jargon. Not "prerequisite," not "intermediate," not "econometric," not "consumers and firms."
- Say "double major," not "second major."
- No hype and no brochure talk. Not "build your edge," not "valued across many careers."
- Don't try to sound young. No slang.

**How it is checked**

1. **Automatically, every time the code changes.** `tests/check_econ_guide.mjs` reads all the fixed text and fails if any sentence is over 22 words, if the average is over 15, if the reading level is above grade 9 (Flesch-Kincaid, a standard formula based on sentence and word length), or if a word from the jargon list appears. Result on December 15: longest sentence 20 words, reading level about grade 7. Headings count as short sentences, so the true level is a little higher.
2. **By a reader.** A reviewer read the printed guide as a college sophomore and listed every stiff or unclear phrase. All 12 phrases and 4 long sentences it found were rewritten on December 15.

**What the checks do not cover:** the lines ChatGPT writes itself (the "For you" lines, the third next step, and everything in the chat). Those follow the plugin's instructions, which still say "20 to 22-year-old." Fixing that is the second item on the to-do list. The résumé lines are left more formal on purpose, because a résumé should sound professional.

## To-do list

Updated December 15, 2026.

**Done**
- [x] Print tool and print page built, tested and merged (pull request #26). Live at `/api/econ-mcp` and `/econ-print`.
- [x] Plugin wording for 18 and 19-year-olds, using the same checked text as the PDF (plugin version 0.19.4).
- [x] Set up like the Career Advisor: TWO plugins. (1) "EcoMinorMajor? PRINT SERVER" (renamed December 15; was "Eco 114: Should I major in Economics"), link https://chatgpt.com/plugins/plugin_asdk_app_6b21752dd8248191a6d6da9402b62b8e, is the print app itself (ChatGPT made the app and this plugin together). It holds no skill since version 1.2.2, and its description says it is a print server only. Keep it: deleting it would likely delete the print app. Edit the skill only in plugin (2). (2) "Eco 114: Econ Major or Minor?" (version 1.2.2), link https://chatgpt.com/plugins/plugins_6b21820dda50819194e580f09a3bfe15, is the one students use: the same skill (copied word for word), the print app attached, and 3 example prompts (finance, sports management, environment). ChatGPT allows at most 3 example prompts of up to 128 characters, so "Econ Major . . . . or Minor ?" was dropped. Mistake on December 15: the old plugin "…migr", which had the example prompt, was deleted when the two were merged into one; plugin (2) replaces it.
- [x] Rule added to the plugin: if the print tool is not available, it must not make its own PDF.
- [x] Four live tests passed on December 15 (sports and marketing, finance, Political Science, "not sure yet"), plus one after the merge and one on plugin (2) using the sports example prompt, and one after the print plugin lost its skill and was renamed (finance example prompt). Each printed 3 Letter pages with the same courses as the chat. All test chats deleted.

**Waiting on Agust**
- [ ] Delete the temporary branch `claude/econ-print` on GitHub (fully merged; Claude's deletion was blocked by its safety settings). GitHub, Branches page, trash icon.
- [ ] Delete the unchecked PDF "Sports_Ticket_Sales_Economics.pdf" from the ChatGPT Library (left over from the failed print test).
- [ ] Update the plugin link anywhere students or the AI Tools Tracker use it. Give students the "Eco 114: Econ Major or Minor?" link: https://chatgpt.com/plugins/plugins_6b21820dda50819194e580f09a3bfe15

**To do, can be done together**
- [ ] Make the card's "Open printable guide" button bigger and clearer. In testing, ChatGPT itself suggested "Where's the button to open the printable guide?" as the next reply. Small change to `web/econ-card.js`; the Career Advisor card has the same plain button.
- [ ] Try it with three to five real first-year students and ask what was unclear.
- [ ] Decide whether page 1 should name employers closer to the student's goal. The list is mostly banks and insurers.
- [ ] Ask the Registrar: does the math course count toward the seven courses a double major needs of its own?

**To do later**
- [ ] Each year: recheck the employer list, the New York Fed figures and the course descriptions, then update the "checked" date in `web/econ-guide.js` and the plugin's instructions.
- [ ] Only when a third plugin needs a print page: move the print tools into one "plugin-connections" project. Until then each plugin keeps its own print app, so no plugin sees another plugin's tool.

## Helpful hints

- **To change any fixed wording,** edit `web/econ-guide.js`, run `npm run build:career`, then run `node tests/check_econ_guide.mjs --print`. The test prints every combination of three gains at the length limits and fails if anything runs past three pages or over the footer.
- **To add a course,** add it to `COURSES` in `web/econ-guide-schema.js` and to `GAINS` in `web/econ-guide.js`, and add it to the plugin's own list in ChatGPT so the two match.
- **Keep the plugin and the print page in step.** The plugin's instructions in ChatGPT and `web/econ-guide.js` hold the same facts. Change one, change the other.
- **Best model for students:** GPT-6.3 Astra at Medium. It took about 25 seconds in testing. Pro took about 3 minutes for the same guide.
- **The "Audit:" line** at the end of Agust's ChatGPT replies comes from his own ChatGPT settings, not the plugin. Students don't see it.
- **Plugin edits** go as one message (ChatGPT no longer shows a separate Work mode as of December 15): `@Plugin Creator edit Eco 114: Should I major in Economics: <what to do>`.
- **Phones:** the print page shows a hint. On iPhone, tap Share on the print screen and choose Save to Files. On Android, choose Save as PDF as the printer.

## Where things are

| Thing | Place |
|---|---|
| The plugin | ChatGPT, "EcoMinorMajor? PRINT SERVER" (print app only) and "Eco 114: Econ Major or Minor?" (what students use: skill, print app, 3 example prompts) |
| Tool that opens the guide | `app/api/econ-mcp/route.js` |
| Input rules and limits | `web/econ-guide-schema.js` |
| Fixed text and page layout | `web/econ-guide.js` (look borrowed from `web/career-guide-template.html`) |
| The card with the button | `web/econ-card.js` |
| The print page | `web/econ-print.js`, served at `/econ-print` |
| Tests | `tests/check_econ_guide.mjs` |

## Sources

- Wiswall and Zafar, "Determinants of College Major Choice," New York Fed Staff Report 500: https://www.newyorkfed.org/research/staff_reports/sr500.html
- Conlon, "Major Malfunction: A Field Experiment Correcting Undergraduates' Beliefs about Salaries," Journal of Human Resources 56(3), 2021: https://jhr.uwpress.org/content/56/3/922
- Porter and Serra, "Gender Differences in the Choice of Major: The Importance of Female Role Models," AEJ: Applied Economics 12(3), 2020: https://www.aeaweb.org/doi/10.1257/app.20180426
- Nielsen Norman Group, "Concise, SCANNABLE, and Objective: How to Write for the Web": https://www.nngroup.com/articles/concise-scannable-and-objective-how-to-write-for-the-web/
- Nielsen Norman Group, "College Students on the Web": https://www.nngroup.com/articles/college-students-on-the-web/
- Digital.gov plain-language guide: https://digital.gov/guides/plain-language/writing
- Hanover economics department page: https://www.hanover.edu/academics/programs/economics/
- New York Fed, The Labor Market for Recent College Graduates: https://www.newyorkfed.org/research/college-labor-market
