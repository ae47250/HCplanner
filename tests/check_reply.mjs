import { createServer } from "node:http";
// What the student actually receives (Dec 5 2026, ChatGPT review of Batch 1): the ChatGPT tool reply and the form with the
// advisor notes closed, both produced by the real code (app/api/mcp/route.js and web/planner-widget.js) on the local planner.
// Judging rule, written before the first run:
//   a. when the plan has required or own-choice units with no term, the tool reply and the form (above the advisor notes) say
//      "Not yet in a term" and name every unplaced required course and the own-choice units;
//   b. when the other overlap reading still leaves units with no term, neither says that reading "fits in four years",
//      and both say what would still have no term;
//   c. when nothing lacks a term, neither shows "Not yet in a term" (controls: Economics BA precalc, Nursing Year 4 returner);
//   d. the plan's own unplaced amounts equal the units of the courses it names (catalogue units).
//   e. (Dec 6 2026, ChatGPT Batch 2 review) when two Senior Theses share a term, the committee-permission sentence from the plan's
//      own record is in the tool reply BEFORE the term plan and in the form above the advisor notes, with both courses and the term;
//   f. the terms that need the advisor's approval and the terms that cost extra tuition equal the expected lists, and each is named
//      in the tool reply (before the term plan) and in the form above the advisor notes, the approval ones with "advisor's approval"
//      and the tuition ones with "extra tuition";
//   g. controls (a plan with neither): the lists are empty and none of those phrases is in the reply head or the form.
//   i. (Dec 6 2026, owner decision: a major's courses also count toward the Core) a request that sends no overlap setting gets the
//      same free-course number as one that sends true and a different one from one that sends false (Business Finance: 13.25, 13.25, 10.25);
//      when the plan counts a course twice, the tool reply (in the advisor notes after the term plan; Dec 16 owner decision) says "This plan assumes yes for" with the courses and the
//      number if the answer is no; in the form that sentence is the FIRST advisor note inside the advisor notes (Dec 7 2026, owner: not on top
//      of the card, nothing about it above the advisor notes); the cautious request has no such sentence.
// Usage: node tests/check_reply.mjs     (needs Python with the planner's packages; starts a local copy of the API)
import { readFileSync } from "node:fs";
import { spawn, execFileSync } from "node:child_process";
import vm from "node:vm";
import { createHash } from "node:crypto";
import {renderPlan} from "../web/plan-view.js";

const PORT = 8765 + Math.floor(Math.random() * 1000);
const CASES = [
  { name: "Nursing, default", args: { major: "nursing-bs", math_placement: "basic", entry_year: 2026 }, expectUnplaced: true },
  { name: "Nursing, overlap on", args: { major: "nursing-bs", math_placement: "basic", entry_year: 2026, major_knowledge_overlap: true }, expectUnplaced: true },
  { name: "Nursing, precalculus", args: { major: "nursing-bs", math_placement: "precalc", entry_year: 2026 }, expectUnplaced: null },
  { name: "Nursing, Year 4 returner (control)", args: { major: "nursing-bs", math_placement: "basic", entry_year: 2023, next_year: 4, next_term: "Fall",
      completed: "NUR 111, KIP 162, KIP 186, CHE 161, PSY 111, PSY 164, BIO 165, AST 166, PHI 165, ENG 186, SPA 115, SPA 116, THS 173, ARTH 111, HIS 172, ANTH 162, ENG 181, THR 115, COM 211" }, expectUnplaced: null },
  { name: "Nursing, only own-choice units lack a term", args: { major: "nursing-bs", math_placement: "basic", entry_year: 2026, major_knowledge_overlap: true, next_year: 1, next_term: "Spring",
      completed: "NUR 111, KIP 162, CHE 161, PSY 111, KIP 186, PSY 164, BIO 165, AST 166, PHI 165, ENG 186, SPA 115, SPA 116, THS 173, ARTH 111" }, expectUnplaced: true },
  { name: "Spring-start Nursing, precalculus: Winter load unknown", args: { major: "nursing-bs", math_placement: "precalc", entry_year: 2026, major_knowledge_overlap: true, next_year: 1, next_term: "Spring",
      completed: "NUR 111, KIP 162, CHE 161, PSY 111, KIP 186, PSY 164, BIO 165, AST 166, PHI 165, ENG 186, SPA 115, SPA 116, THS 173, ARTH 111" }, expectUnplaced: true },
  { name: "Nursing, everything has a term (control)", args: { major: "nursing-bs", math_placement: "basic", entry_year: 2026, major_knowledge_overlap: true, next_year: 1, next_term: "Winter",
      completed: "NUR 111, KIP 162, CHE 161, PSY 111, KIP 186, PSY 164, BIO 165, AST 166, PHI 165, ENG 186, SPA 115, SPA 116" }, expectUnplaced: false },
  { name: "Economics BA, precalculus (control)", args: { major: "economics-ba", math_placement: "precalc", entry_year: 2026 }, expectUnplaced: false, quiet: true },
  { name: "English + History, both theses in Fall 2026 (committee permission)", args: { major: "english-ba", track: "Literary Studies", major2: "history-ba", math_placement: "basic", entry_year: 2023, next_year: 4, next_term: "Fall",
      completed: "AST 166, BIO 165, COM 164, ENG 172, ENG 175, ENG 240, ENG 243, ENG 244, ENG 245, ENG 246, ENG 251, ENG 354, ENG 461, HFA 096, HIS 172, HIS 217, HIS 231, HIS 232, HIS 242, HIS 252, HIS 264, HIS 334, HIS 372, PHI 167, PSY 162, SPA 115, SPA 116, THR 115, THS 173" },
    expectUnplaced: false, theses: [{ kind: "Fall", calendar: 2026, courses: ["ENG 471", "HIS 471"] }], approval: [], tuition: [] },
  { name: "English + History, first year: theses in different terms (control)", args: { major: "english-ba", track: "Literary Studies", major2: "history-ba", math_placement: "basic", entry_year: 2026 }, expectUnplaced: false, theses: [] },
  { name: "Geology + Engineering Science: no extra tuition", args: { major: "geology-ba", major2: "engineering-science-ba", math_placement: "calc", entry_year: 2026, major_knowledge_overlap: false }, expectUnplaced: false, theses: [], approval: ["Fall 2026", "Winter 2030"], approvalAlso: [["Fall 2026", "Fall 2028", "Winter 2030"]], tuition: [] },
  { name: "Engineering BS from Winter: extra tuition and approval, named separately", args: { major: "engineering-bs", math_placement: "basic", entry_year: 2026, next_year: 1, next_term: "Winter", completed: "FY 101, ENG 172, SPA 115, HIS 172" }, expectUnplaced: false, tuitionSome: true, approvalSome: true },
  // Dec 22 2026 (DET round): ECO 113 and ECO 114 are both required and both in the same Core area (HS); which one the plan counts for the Core is a tie, now broken the same way every time (ECO 113). Same free units and the same "if no" number.
  { name: "Business Finance, no overlap setting sent (the default reading)", args: { major: "business-ba", track: "Finance", math_placement: "basic", entry_year: 2026 }, expectUnplaced: false, free: 13.25, assumes: ["ECO 113", "ECO 234", "MAT 217"], noAnswer: "10.25" },
  { name: "Business Finance, overlap true sent", args: { major: "business-ba", track: "Finance", math_placement: "basic", entry_year: 2026, major_knowledge_overlap: true }, expectUnplaced: false, free: 13.25, assumes: ["ECO 113", "ECO 234", "MAT 217"], noAnswer: "10.25" },
  { name: "Economics + Business Finance, calculus (the case ChatGPT reviewed): 6.25, 3.25 if no", args: { major: "economics-ba", major2: "business-ba", track2: "Finance", math_placement: "calc", entry_year: 2026 }, expectUnplaced: false, free: 6.25, assumes: [], noAnswer: "3.25" },
  { name: "Engineering BS, calculus: 0.75, and if no it needs 2.25 more than the 35", args: { major: "engineering-bs", math_placement: "calc", entry_year: 2026 }, expectUnplaced: false, free: 0.75, assumes: [], noText: "it would need 2.25 more than the 35", approvalSome: true },
  { name: "Business Finance, cautious reading asked for", args: { major: "business-ba", track: "Finance", math_placement: "basic", entry_year: 2026, major_knowledge_overlap: false }, expectUnplaced: false, free: 10.25, assumes: false },
];

// a local copy of the API: the same Python handlers the live site runs
const server = spawn(process.env.PYTHON || "python3", ["-c", `
import sys; sys.path.insert(0, "api")
from http.server import ThreadingHTTPServer
import plan, majors, requirements, catalogue
class R(plan.handler):
    def do_GET(self):
        if self.path.startswith("/api/requirements"): return requirements.handler.do_GET(self)
        if self.path.startswith("/api/catalogue"): return catalogue.handler.do_GET(self)
        return majors.handler.do_GET(self) if self.path.startswith("/api/majors") else plan.handler.do_GET(self)
ThreadingHTTPServer(("127.0.0.1", ${PORT}), R).serve_forever()`], { env: { ...process.env, PYTHONHASHSEED: "0" }, stdio: "ignore" });
for (let i = 0; i < 50; i++) { try { await fetch(`http://127.0.0.1:${PORT}/api/majors`); break; } catch { await new Promise(r => setTimeout(r, 200)); } }

const { POST } = await import("../app/api/mcp/route.js");
async function tool(args) {
  const req = new Request(`http://127.0.0.1:${PORT}/api/mcp`, { method: "POST", headers: { "content-type": "application/json", accept: "application/json, text/event-stream" },
    body: JSON.stringify({ jsonrpc: "2.0", id: 1, method: "tools/call", params: { name: "plan_major", arguments: args } }) });
  const raw = await (await POST(req)).text();
  const data = raw.split("\n").filter(l => l.startsWith("data: ")).map(l => JSON.parse(l.slice(6))).find(x => x.result || x.error) || JSON.parse(raw);
  return data.result;
}
const src = readFileSync(new URL("../web/planner-widget.js", import.meta.url), "utf8").split("\n");
const formVersionOk = readFileSync(new URL("../app/api/mcp/route.js", import.meta.url), "utf8").includes("planner-v65.html");
const from = src.findIndex(l => l.startsWith("function esc(")), to = src.findIndex(l => l.startsWith("const app = new App("));
function formHtml(result, args) {
  const els = {}; const el = id => (els[id] ??= { innerHTML: "", hidden: false, value: "", onclick: null, classList:{add(){},remove(){}}, addEventListener() {}, querySelectorAll: () => [] });
  const ctx = { root: { querySelectorAll: () => [], querySelector: q => el(q.slice(1)) }, majors: [], document: {}, renderPlan }; ctx.$ = id => el(id);
  vm.createContext(ctx);
  vm.runInContext(src.slice(from, to).join("\n") + "\noptions=[__r.structuredContent,__r.structuredContent]; baseArgs=__a; render();", Object.assign(ctx, { __r: result, __a: args }));
  return els.out.innerHTML;
}
const plain = h => h.replace(/<[^>]+>/g, " ").replace(/&amp;/g, "&").replace(/\s+/g, " ");
const formAboveNotes = (r, a) => plain(formHtml(r, a).replace(/<section class="notes">[\s\S]*?<\/section>/, ""));  // the card as the student first sees it
// Round 3b: the Registrar sentence belongs to the risks group, with its page-one number.
const formRegistrarNote = (r,a) => { const m=formHtml(r,a).match(/<h3>Risks to your degree, time and money<\/h3>[\s\S]*?<li[^>]*>(Ask the Registrar:[\s\S]*?)<\/li>/);return m?plain(m[1]):""; };
const UNITS = JSON.parse(readFileSync(new URL("../data/2026-27/catalogue-courses.json", import.meta.url), "utf8"));

let bad = 0;
for (const c of CASES) {
  const p = [];
  const R = await tool(c.args);
  if (!R || R.isError) { p.push(`tool error: ${R && R.content && R.content[0].text.slice(0, 120)}`); }
  else {
    const b = R.structuredContent, txt = R.content[0].text, form = formAboveNotes(R, { ...c.args, math_placement: c.args.math_placement });
    const u = b.unplaced, has = u && (u.required_units || u.free_units);
    if (c.expectUnplaced === true && !has) p.push("expected units with no term, the plan reports none");
    if (c.expectUnplaced === false && has) p.push(`expected no units without a term, the plan reports ${JSON.stringify(u)}`);
    if (has) {  // a, d
      const sum = u.required.reduce((s, x) => s + ((UNITS[x] || {}).units ?? 1), 0);
      if (Math.abs(sum - u.required_units) > 1e-9) p.push(`d: required_units ${u.required_units} but the named courses add to ${sum}`);
      for (const [where, t] of [["tool reply", txt], ["form", form]]) {
        if (!t.includes("Not yet in a term")) p.push(`a: ${where} does not say "Not yet in a term"`);
        for (const x of u.required) if (!t.includes(x)) p.push(`a: ${where} does not name ${x}`);
        if (u.free_units && !new RegExp(`${u.free_units} unit`).test(t)) p.push(`a: ${where} does not give the ${u.free_units} own-choice units`);
      }
    } else for (const [where, t] of [["tool reply", txt], ["form", form]]) if (t.includes("Not yet in a term")) p.push(`c: ${where} says "Not yet in a term" but nothing lacks a term`);
    // e, f, g: the thesis permission, the approval terms and the extra-tuition terms, said before the term plan and above the advisor notes
    const flat = x => String(x).replace(/\s+/g, " "), head = flat(txt.includes("TERM PLAN") ? txt.slice(0, txt.indexOf("TERM PLAN")) : txt), fform = flat(form);
    const same = (a, e) => JSON.stringify(a) === JSON.stringify(e);
    if (c.theses && !same((b.two_theses || []).map(r => ({ kind: r.kind, calendar: r.calendar, courses: r.courses })), c.theses)) p.push(`e: two_theses ${JSON.stringify(b.two_theses)} differ from the expected ${JSON.stringify(c.theses)}`);
    for (const r of b.two_theses || []) for (const [where, t] of [["tool reply", head], ["form", fform]]) {
      if (!t.includes(flat(r.text))) p.push(`e: ${where} does not carry the committee sentence for ${r.courses.join(" and ")}`);
      if (!t.includes("Student Academic Assistance Committee") || !r.courses.every(x => t.includes(x)) || !t.includes(`${r.kind} ${r.calendar}`)) p.push(`e: ${where} lacks the committee, a course or the term`);
    }
    if (c.approval && ![c.approval, ...(c.approvalAlso || [])].some(x => same(b.approval_terms, x))) p.push(`f: approval_terms ${JSON.stringify(b.approval_terms)} differ from the expected ${JSON.stringify(c.approval)}`);
    if (c.tuition && !same(b.tuition_terms, c.tuition)) p.push(`f: tuition_terms ${JSON.stringify(b.tuition_terms)} differ from the expected ${JSON.stringify(c.tuition)}`);
    if (c.approvalSome && !(b.approval_terms || []).length) p.push("f: expected terms needing approval, the plan names none");
    if (c.tuitionSome && !(b.tuition_terms || []).length) p.push("f: expected terms with extra tuition, the plan names none");
    for (const [where, t] of [["tool reply", head], ["form", fform]]) {
      if (c.args.next_term === "Spring" && !t.includes("Your Winter load is not known to this planner")) p.push(`h: ${where} misses the Spring-start tuition note`);
      if (c.args.next_term === "Winter" && t.includes("Your Winter load is not known to this planner")) p.push(`h: ${where} shows the Spring-start note for a Winter start`);
      for (const x of b.approval_terms || []) if (!t.includes(x)) p.push(`f: ${where} does not name ${x} as needing approval`);
      for (const x of b.tuition_terms || []) if (!t.includes(x)) p.push(`f: ${where} does not name ${x} as costing extra tuition`);
      if ((b.approval_terms || []).length && !t.includes("advisor's approval")) p.push(`f: ${where} does not say the advisor's approval`);
      if ((b.approval_terms || []).length && !t.includes("not while on academic probation")) p.push(`f: ${where} omits the academic probation condition`);
      if ((b.tuition_terms || []).length && !t.includes("extra tuition")) p.push(`f: ${where} does not say extra tuition`);
      if (c.quiet || (c.theses && !c.theses.length)) for (const w of c.quiet ? ["Student Academic Assistance Committee", "advisor's approval", "extra tuition"] : ["Student Academic Assistance Committee"]) if (t.includes(w)) p.push(`g: ${where} says "${w}" for a plan without it`);
    }
    if (c.quiet && ((b.approval_terms || []).length || (b.tuition_terms || []).length || (b.two_theses || []).length)) p.push("g: control plan has approval, tuition or thesis records");
    if (c.free !== undefined && b.free_courses !== c.free) p.push(`i: free courses ${b.free_courses}, expected ${c.free}`);
    if (c.assumes !== undefined) {  // the advisor notes must not say "counts each class once" when the plan counts a course twice (stale since PR #2)
      if ((formHtml(R, c.args).includes("counts each class once")) !== (c.assumes === false)) p.push(`i: the advisor notes sentence "counts each class once" is ${c.assumes === false ? "missing from" : "shown in"} the ${c.assumes === false ? "cautious" : "default"} reading`);
    }
    if (c.assumes !== undefined) {  // the form: a reference on top, the full sentence in the risks group
      const note = flat(formRegistrarNote(R, c.args)).trim();
      if (c.assumes === false) { if (note.includes("Ask the Registrar")) p.push("i: form shows the Registrar question although the cautious reading was asked for"); }
      else {
        if (fform.includes("Ask the Registrar") || fform.includes("This plan assumes yes for") || fform.includes("assumes a course can count")) p.push("i: form shows the Registrar question on the card above the advisor notes");
        if (!note.startsWith("Ask the Registrar: may one course count for both") || !note.includes("This plan assumes yes for")) p.push("i: the risks group does not contain the Registrar question");
        for (const x of c.assumes) if (!note.includes(x)) p.push(`i: advisor note does not name ${x} as counted twice`);
        if (!note.includes(c.noText || `would leave ${c.noAnswer} elective units`)) p.push(`i: advisor note does not give ${c.noText || c.noAnswer} as the number if the answer is no`);
      }
    }
    const end = flat(txt.includes("TERM PLAN") ? txt.slice(txt.indexOf("TERM PLAN")) : "");
    const overlapLine = "One advisor note asks the Registrar whether a course may count twice; this number assumes yes.";
    if (head.includes("Ask the Registrar") || head.includes("This plan assumes yes for") || head.includes("This number may be higher than you will get")) p.push("i: reply opening contains the Registrar question");
    const countsTwice = /^\s*\d+\. Ask the Registrar: may one course count for both/m.test(b.plan_text || "");
    if (countsTwice ? !txt.endsWith(overlapLine) : txt.includes(overlapLine)) p.push("i: closing overlap reference does not match the plan's advisor note");
    if (c.assumes !== undefined) for (const [where, t] of [["tool reply", end]]) {
      if (c.assumes === false) { if (t.includes("This plan assumes yes for")) p.push(`i: ${where} says the plan assumes a course counts twice, but the cautious reading was asked for`); continue; }
      if (!t.includes("This plan assumes yes for")) p.push(`i: ${where} does not say the plan assumes a course counts twice`);
      for (const x of c.assumes) if (!t.includes(x)) p.push(`i: ${where} does not name ${x} as counted twice`);
      if (!t.includes(c.noText || `would leave ${c.noAnswer} elective units`)) p.push(`i: ${where} does not give ${c.noText || c.noAnswer} as the number if the answer is no`);
    }
    const alt = b.if_core_overlap_allowed, au = alt && alt.unplaced;
    if (au && (au.required_units || au.free_units)) {  // b
      if (alt.fits_four_years) p.push("b: other reading flagged as fitting in four years while units have no term");
      if (/fits in four years/.test(txt)) p.push('b: tool reply says the other reading "fits in four years"');
      if (/fits in four years/.test(form)) p.push('b: form says the other reading "fits in four years"');
      if (!/would still (have no|need a) term/.test(txt)) p.push("b: tool reply does not say what would still have no term");
      if (!/would still need a term/.test(form)) p.push("b: form does not say what would still need a term");
    }
    console.log(`${p.length ? "FAIL" : "PASS"}  ${c.name}  (unplaced ${has ? JSON.stringify(u) : "none"}${alt ? `; other reading ${JSON.stringify(alt)}` : ""})`);
  }
  for (const x of p) console.log("      " + x);
  bad += p.length ? 1 : 0;
}
// the form tool's reply says when the form starts on the general concentration (Dec 7 2026: ChatGPT told a Business student to choose one)
async function opener(args) {
  const req = new Request(`http://127.0.0.1:${PORT}/api/mcp`, { method: "POST", headers: { "content-type": "application/json", accept: "application/json, text/event-stream" },
    body: JSON.stringify({ jsonrpc: "2.0", id: 1, method: "tools/call", params: { name: "open_planner", arguments: args } }) });
  const raw = await (await POST(req)).text();
  return ((raw.split("\n").filter(l => l.startsWith("data: ")).map(l => JSON.parse(l.slice(6))).find(x => x.result) || {}).result?.content || []).map(x => x.text).join(" ");
}
for (const [args, want] of [[{ major: "business" }, true], [{ major: "business", track: "finance" }, false], [{ major: "elementary education" }, false]]) {
  const said = /starts on "Business \(general\)"/.test(await opener(args));
  if (said !== want) { console.log(`FAIL  form tool reply for ${JSON.stringify(args)}: ${want ? "does not say" : "wrongly says"} the concentration starts on Business (general)`); bad++; }
  else console.log(`PASS  form tool reply for ${JSON.stringify(args)}`);
}
const choiceArgs = {major:"economics-ba", math_placement:"basic", entry_year:2026, language:"FRE", language_year:2, strategy:"explore"};
const choice = (await tool(choiceArgs)).structuredContent;
if (choice?.checked_by_oracle && choice.language === "FRE" && choice.strategy === "explore" &&
    choice.terms.some(t=>t.year===2&&t.courses.includes("FRE 115")) && choice.print_url && formHtml({structuredContent:choice},choiceArgs).includes("Compare your plans"))
  console.log("PASS  selected language, strategy, comparison form and print link through the real tool");
else {console.log("FAIL  selected language/strategy did not reach the checked comparison form", JSON.stringify({keys:Object.keys(choice||{}),error:choice?.error,detail:choice?.detail,oracle:choice?.checked_by_oracle,language:choice?.language,strategy:choice?.strategy,french:choice?.terms?.some(t=>t.year===2&&t.courses.includes("FRE 115")),print:choice?.print_url,form:choice?formHtml({structuredContent:choice},choiceArgs).includes("Compare your plans"):false}));bad++;}
const signature = p => p.terms.flatMap(t => t.courses.map(c => `${c}@${t.year}:${t.kind === "Spring/May" ? "Spring" : t.kind}`));
if (choice?.terms?.length) {
  const alternate = await tool({...choiceArgs, avoid_schedules:[signature(choice)]});
  const next = alternate?.structuredContent;
  if (!alternate?.isError && next?.checked_by_oracle && JSON.stringify(signature(next)) !== JSON.stringify(signature(choice)))
    console.log("PASS  regenerated plan differs and passes the checker through the real tool and HTTP endpoint");
  else {console.log("FAIL  regeneration returned the same plan or an unchecked plan through the real tool", next?.error);bad++;}
}
const econArgs = {major:"economics-ba", math_placement:"basic", entry_year:2026, language:"SPA", language_year:1, strategy:"balanced"};
const econFirst = (await tool(econArgs))?.structuredContent;
const courseSet = p => [...new Set((p?.terms||[]).flatMap(t=>t.courses))].sort().join("|");
let econOk = false, econDetail = "first plan missing";
if (econFirst?.checked_by_oracle && econFirst.terms?.length) {
  const majorCodes = new Set((econFirst.programs||[]).filter(p=>["M1","M2"].includes(p.role)).flatMap(p=>p.groups||[]).flatMap(g=>g.courses||[]));
  // Owner decision Dec 17, 2026: each plan choice states one difference; the Balanced choice states its Year 1 major and minor units.
  const yearOne = econFirst.terms.filter(t=>t.year===1||(t.year===2&&t.kind!=="Spring/May")).flatMap(t=>t.courses).map(c=>c.replace(/ \(\d+\/\d+\)$/,"")).filter(c=>majorCodes.has(c)).reduce((n,c)=>n+(econFirst.course_units?.[c]??1),0);
  const card = formHtml({structuredContent:econFirst},econArgs);
  if (!card.includes(`Steady pace: ${yearOne} major and minor units by Year 2 Winter.`) || /Year 2: /.test(card.slice(card.indexOf('class="options"'),card.indexOf('class="document"')))) {console.log("FAIL  Balanced choice does not state its major and minor units by Year 2 Winter, or still lists every year");bad++;}
  else console.log(`PASS  Balanced choice states ${yearOne} major and minor units by Year 2 Winter and nothing more`);
  const secondResult = await tool({...econArgs,avoid_schedules:[signature(econFirst)]}), second = secondResult?.structuredContent;
  econDetail = `second: ${second?.error||courseSet(second)}`;
  if (!secondResult?.isError && second?.checked_by_oracle && courseSet(second)!==courseSet(econFirst)) {
    const thirdResult = await tool({...econArgs,avoid_schedules:[signature(econFirst),signature(second)]}), third = thirdResult?.structuredContent;
    econOk = !thirdResult?.isError && third?.checked_by_oracle && [courseSet(econFirst),courseSet(second)].every(s=>courseSet(third)!==s) && second.free_courses===econFirst.free_courses && third.free_courses===econFirst.free_courses;
    econDetail = `free ${econFirst.free_courses}/${second.free_courses}/${third?.free_courses}; third: ${third?.error||courseSet(third)}`;
  }
}
console.log(`${econOk?"PASS":"FAIL"}  repeated Economics regeneration changes courses at the same free total${econOk?"":`: ${econDetail}`}`); if(!econOk)bad++;
// One moved-course workflow: the real widget renders the choice and sends the chosen edits through the real tool.
try {
  const args={...econArgs,language:"FRE",language_year:2}, edit={move_course:"ECO 213",move_term:"2:Fall"};
  const movedResult=await tool({...args,edits:[edit]}), moved=movedResult?.structuredContent;
  const check=(ok,message)=>{if(!ok)throw Error(message);};
  check(!movedResult.isError&&moved?.checked_by_oracle,"initial moved plan was not checked");
  const els={}, el=id=>(els[id]??={innerHTML:"",hidden:false,value:"",classList:{add(){},remove(){}},addEventListener(){},querySelectorAll:()=>[]});
  const button={classList:{add(){}},dataset:{regen:"0"}}, box={dataset:{keepEdits:"0"},checked:true}, calls=[];
  let failNext=false;
  const ctx={majors:[],document:{},renderPlan,__moved:moved,__args:args,__edit:edit,
    root:{querySelector:q=>el(q.slice(1)),querySelectorAll:q=>q==='[data-regen]'?[button]:q==='[data-keep-edits]'&&els.out?.innerHTML.includes('data-keep-edits="0"')?[box]:[]},
    app:{callServerTool:async r=>{calls.push(structuredClone(r.arguments));return failNext?{isError:true,structuredContent:{error:"Synthetic unavailable alternative"}}:tool(r.arguments);},updateModelContext:async()=>{}}};
  ctx.$=el;vm.createContext(ctx);
  vm.runInContext(src.slice(from,to).join("\n")+'\noptions=[__moved,{error:"Unavailable option"}];baseArgs=__args;optionHistory=[[__moved],[]];render();',ctx);
  check(!els.out.innerHTML.includes('Keep my changed courses'),"checkbox shown without edits");
  vm.runInContext('optionEdits=[[__edit],[]];render();',ctx);
  check(/data-keep-edits="0" checked/.test(els.out.innerHTML),"moved-course checkbox missing or not checked by default");
  await button.onclick();
  let shown=vm.runInContext('options[0]',ctx);
  check(calls.length&&calls.every(a=>a.edits.length===1&&a.edits[0].move_course==='ECO 213'),"checked box did not send the move");
  check(shown.checked_by_oracle&&shown.terms.some(t=>t.year===2&&t.kind==='Fall'&&t.courses.includes('ECO 213')),"regeneration lost the moved term");
  check(vm.runInContext('optionHistory[0].length',ctx)===2,"checked regeneration did not show a new plan");
  calls.length=0;box.checked=false;box.onchange();vm.runInContext('render();',ctx);
  check(!/data-keep-edits="0" checked/.test(els.out.innerHTML),"render reset the unchecked choice");
  await button.onclick();shown=vm.runInContext('options[0]',ctx);
  check(calls.length&&calls.every(a=>a.edits.length===0),"unchecked box sent edits");
  check(shown.checked_by_oracle&&vm.runInContext('optionHistory[0].length',ctx)===3,"unchecked regeneration did not show a new checked plan");
  check(vm.runInContext('optionEdits[0].length',ctx)===0&&!els.out.innerHTML.includes('Keep my changed courses'),"accepted unedited plan retained the checkbox or edits");
  failNext=true;vm.runInContext('options[0]=__moved;optionEdits=[[__edit],[]];keepEdits=[false,true];render();',ctx);
  await button.onclick();
  check(vm.runInContext('options[0]===__moved&&optionEdits[0].length===1&&!keepEdits[0]',ctx),"failed unchecked regeneration discarded the plan, edits or checkbox state");
  const callBeforeThrow=ctx.app.callServerTool;
  ctx.app.callServerTool=async()=>{throw new Error('Synthetic specific regeneration refusal');};
  await button.onclick();
  check(els.out.innerHTML.includes('Synthetic specific regeneration refusal'),"Regenerate hid the thrown error message");
  check(vm.runInContext('options[0]===__moved',ctx),"thrown regeneration error changed the selected plan");
  ctx.app.callServerTool=async()=>{throw {};};
  await button.onclick();
  check(els.out.innerHTML.includes('Another plan could not be checked. The current plan is unchanged.'),"missing-message fallback not shown");
  ctx.app.callServerTool=callBeforeThrow;
  console.log('PASS  Keep my changed courses: visibility, persistent choice, kept move, checked unedited alternative and failure preservation');
} catch(e) {console.log('FAIL  Keep my changed courses:',e.message);bad++;}
// A model-originated plan and a subsequent chat edit use the actual widget event handlers and real tools.
try {
  const check=(ok,message)=>{if(!ok)throw Error(message);};
  async function rpc(method,params){
    const req=new Request(`http://127.0.0.1:${PORT}/api/mcp`,{method:"POST",headers:{"content-type":"application/json",accept:"application/json, text/event-stream"},body:JSON.stringify({jsonrpc:"2.0",id:1,method,params})});
    const raw=await(await POST(req)).text();
    return (raw.split("\n").filter(l=>l.startsWith("data: ")).map(l=>JSON.parse(l.slice(6))).find(x=>x.result||x.error)||JSON.parse(raw)).result;
  }
  const init=await rpc('initialize',{protocolVersion:'2025-06-18',capabilities:{},clientInfo:{name:'synthetic regression',version:'1'}});
  check(init.instructions.includes('A student who says they have not taken the math placement test, or are not sure, has stated basic.'),'server instructions omit the stated-basic rule');
  check(init.instructions.includes("Never suggest or plan a minor marked not with the student's major; suggest programs only from tool results, never from memory."),'server instructions omit the minor restriction rule');
  const catalogue=await rpc('tools/call',{name:'list_majors',arguments:{}});
  check(catalogue.structuredContent.minors.find(m=>m.id==='business-minor')?.not_with_majors.includes('business-ba'),'Business minor restriction is missing from source data');
  check(catalogue.content.some(c=>/^business-minor: Business \| not with: business-ba$/m.test(c.text||'')),"list_majors text does not mark Business minor as not with business-ba");
  const definitions=(await rpc('tools/list',{})).tools, definition=definitions.find(t=>t.name==='plan_major'), form=definitions.find(t=>t.name==='open_planner');
  check(definition._meta.ui.visibility.includes('model')&&definition._meta.ui.visibility.includes('app')&&!definition._meta['openai/visibility'],"plan_major is not open to both model and app");
  check(definition._meta.ui.resourceUri===form._meta.ui.resourceUri&&definition._meta['openai/outputTemplate']===form._meta['openai/outputTemplate'],"chat plan does not have the form as its output screen");
  const coreTool=definitions.find(t=>t.name==='find_core_courses');check(coreTool?._meta?.ui?.visibility.includes('model')&&coreTool.annotations.readOnlyHint===true&&coreTool.annotations.destructiveHint===false&&coreTool.annotations.openWorldHint===false,'Core lookup annotations or visibility incorrect');
  const coreCall=async args=>(await rpc('tools/call',{name:'find_core_courses',arguments:args}));
  const rp=await coreCall({core_area:'RP'}), ths=await coreCall({course:'THS 173'}), rpText=rp.content[0].text;
  const coreLines=rpText.split('\n').filter(l=>/^[A-Z]+ \d{3} \|/.test(l));check(!rp.isError&&coreLines.length===20&&coreLines.filter(l=>/2026-27: (Fall|Winter|Spring)/.test(l)).length===9,'Core text must expose all 20 courses and nine scheduled courses');
  check(!ths.isError&&ths.structuredContent.areas.join(',')==='RP'&&JSON.stringify(ths.structuredContent.courses)===JSON.stringify(rp.structuredContent.courses),'Course lookup differs from RP');
  console.log('CORE LOOKUP RP\n'+rpText+'\nEND CORE LOOKUP RP\nCORE LOOKUP THS 173\n'+ths.content[0].text+'\nEND CORE LOOKUP THS 173');
  for(const args of [{core_area:'XX'},{course:'ECO 999'},{course:'ECO 221'},{},{core_area:'RP',course:'THS 173'}]){const r=await coreCall(args);check(r.isError&&r.content[0].text.length>40,'Core lookup needs an actionable error');console.log('CORE LOOKUP ERROR',JSON.stringify(args),r.content[0].text);}
  // course_info (Dec 16 2026, to-do EP1): EconPlanner's course facts for any course; unknown codes and missing descriptions say so.
  const info=await rpc('tools/call',{name:'course_info',arguments:{courses:['ECO 213','PSY 217','COM 260','ECO 999']}}),infoText=info.content[0].text;
  check(!info.isError&&infoText.includes('ECO 213 Intermediate Microeconomics')&&infoText.includes('(Catalogue 2026-27, PDF page 89)')&&infoText.includes('2026-27: Fall A: Dodge, Eric (TTh 10:00-11:45)')&&infoText.includes('2025-26: Winter J: Dodge, Eric'),'course_info ECO 213 facts');
  check(infoText.includes('PSY 217 Statistical Analysis')&&infoText.includes('2026-27: Fall A: Saczawa, Mary (MWF 12:00-13:10)'),'course_info PSY 217 section');
  check(infoText.includes('COM 260 Special Topics\nThe 2026-27 catalogue gives no description for this course.')&&infoText.includes('ECO 999: HCplanner has no record of this course. Check the code, for example ECO 321.'),'course_info missing description or unknown code');
  check((await rpc('tools/call',{name:'course_info',arguments:{courses:[]}})).isError,'course_info accepts an empty list');
  // Accuracy round (Dec 18 2026): a typed code, a department ruling apart from the catalogue text, program names with their degree and kind
  const e461=(await rpc('tools/call',{name:'course_info',arguments:{courses:['eco461','Bio-165']}})).content[0].text;
  check(e461.includes('ECO 461 Senior Seminar\nApplication of econometric procedures')&&e461.includes('\nDepartment ruling, not catalogue text: PSY 217 for ECO 461: Economics department accepts PSY 217')&&e461.includes('BIO 165 '),'course_info eco461: typed code, title split or department ruling');
  const named=await rpc('tools/call',{name:'open_planner',arguments:{major:'Psychology (BS)',minors:['Statistics','Nursing']}});
  check(named.structuredContent.prefill_major==='psychology-bs'&&JSON.stringify(named.structuredContent.prefill_minors)==='["statistics-minor"]'&&named.content[0].text.includes('Hanover has no Nursing minor. Nursing is offered as a major, Nursing (BS).'),'open_planner program names: '+named.content[0].text.slice(-200));
  const nm=await tool({major:'Nursing minor',math_placement:'basic',entry_year:2026});
  check(nm.isError&&nm.content[0].text.includes("'Nursing minor' names a minor. Give it as a minor, not as a major."),'plan_major Nursing minor as the major: '+nm.content[0].text);
  const sm=await tool({major:'Economics B.A.',minors:['Statistics major'],math_placement:'basic',entry_year:2026});
  check(sm.isError&&sm.content[0].text.includes("'Statistics major' names a major. Give it as a major, not as a minor."),'plan_major Statistics major as a minor: '+sm.content[0].text);
  const ea=await tool({major:'Economics B.A.',math_placement:'basic',entry_year:2026,early_graduation:true,edits:[{move_course:'eco213',move_term:'2:Fall'}]});
  check(!ea.isError&&ea.structuredContent.major==='economics-ba'&&ea.content[0].text.includes("This comparison does not include the student's moves or swaps")&&!ea.content[0].text.includes('One year early: not known'),'plan_major early comparison with a move: '+ea.content[0].text.slice(0,300));
  const dated=await rpc('tools/call',{name:'plan_major',arguments:{major:'economics-ba',math_placement:'basic',entry_year:2026}});check(/^[A-Z][a-z]+ \d{1,2}, \d{4}$/.test(dated.structuredContent?.prepared||''),'plan has no printed date');
  const resource=await rpc('resources/read',{uri:form._meta.ui.resourceUri});
  const formHash=createHash('sha256').update(resource.contents[0].text).digest('hex');
  check(formHash==='00d7d0a1208bd1c5ff6ec7c47ae9dce635d7c61e6608643da222c875af45d523','resources/read form bytes changed');
  console.log('PASS unchanged resources/read form SHA-256:',formHash);
  const args={major:'economics-ba',entry_year:2026,math_placement:'calc',minors:['business-minor'],strategy:'balanced'};
  const first=await tool(args);check(!first.isError&&first.structuredContent.checked_by_oracle,"chat's first plan failed its checks");
  check(first.content.some(c=>c.text?.includes('passed an independent check')), 'checked plan reply omits independent check');
  const originalFetch=globalThis.fetch;
  try {
    globalThis.fetch=async()=>Response.json({...first.structuredContent,checked_by_oracle:false});
    const unchecked=await tool(args);
    check(!unchecked.isError&&!unchecked.content.some(c=>c.text?.includes('passed an independent check')), 'unchecked plan reply claims independent check');
  } finally { globalThis.fetch=originalFetch; }
  console.log('PASS independent-check reply appears only for a checked plan');
  const els={},el=id=>(els[id]??={innerHTML:'',hidden:false,value:'',checked:false,classList:{add(){},remove(){}},addEventListener(){},querySelectorAll:()=>[]});
  const messages=[],calls=[],buttons=[{dataset:{option:'0'}},{dataset:{option:'1'}}], regens=[{dataset:{regen:'0'},classList:{add(){}}},{dataset:{regen:'1'},classList:{add(){}}}];
  const application={callServerTool:async r=>{calls.push(structuredClone(r));return rpc('tools/call',r);},updateModelContext:async m=>{messages.push(m.content.map(c=>c.text).join('\n'));},connect:async()=>{}};
  const ctx={document:{},renderPlan,App:class{constructor(){return application;}},root:{querySelector:q=>el(q.startsWith('#')?q.slice(1):q),querySelectorAll:q=>q==='[data-option]'?buttons:q==='[data-regen]'?regens:[]}};
  ctx.$=el;vm.createContext(ctx);
  vm.runInContext(src.slice(src.findIndex(l=>l.startsWith('let majors ='))).join('\n'),ctx);
  application.ontoolinput({arguments:args});await application.ontoolresult(first);
  const state=()=>vm.runInContext('({options,chosen,baseArgs,optionEdits,optionRequests,exploreError:exploreProblem()})',ctx);
  el('term').value='2026';el('next').value='';vm.runInContext('timelineChoices()',ctx);
  check(el('earlyTargets').textContent==='Standard target: May 2030. One-year-early target: May 2029.','EP2 targets');
  // Owner decision Dec 17, 2026: study abroad is None, Fall or Winter, and Winter abroad also keeps that May free.
  const abroadChoices=[...src.join('\n').matchAll(/name="abroad" value="([^"]*)"/g)].map(m=>m[1]).join('|');
  check(abroadChoices==='|3:Fall|3:Winter',`EP2 study abroad choices are None, Fall, Winter (${abroadChoices})`);
  el('xfer').value='2';vm.runInContext('timelineChoices()',ctx);check(!el('earlyBox').hidden,'EP2 AP credit keeps the early choice');el('xfer').value='0';
  for(const [id,value] of [['tcore','HS'],['tcourses','ECO 113'],['hstart','2027']]){el(id).value=value;vm.runInContext('timelineChoices()',ctx);check(!el('earlyBox').hidden,`transfer students keep the early choice (${id})`);el(id).value='';}
  el('next').value='4:Fall';vm.runInContext('timelineChoices()',ctx);check(el('earlyBox').hidden,'EP2 early eligibility next');el('next').value='';
  const previousMajor=el('major').value;el('major').value='nursing-bs';vm.runInContext('timelineChoices()',ctx);check(el('earlyBox').hidden,'EP2 fixed-sequence eligibility');el('major').value=previousMajor;
  el('next').value='3:Fall';vm.runInContext('timelineChoices()',ctx);check(el('earlyLabel').textContent==='I’d like to graduate next year','EP2 junior wording');el('next').value='';
  const epArgs={major:'economics-ba',entry_year:2026,math_placement:'basic',study_abroad_term:'3:Winter',early_graduation:true};
  const ep=await tool(epArgs);check(!ep.isError&&ep.structuredContent.study_abroad_term==='3:Winter'&&ep.structuredContent.study_abroad_may&&ep.structuredContent.early_plan,'EP2 inputs through real tool');
  const opened=await rpc('tools/call',{name:'open_planner',arguments:epArgs});check(opened.structuredContent.prefill_study_abroad_term==='3:Winter'&&opened.structuredContent.prefill_early_graduation,'EP2 open_planner prefills');
  const latest=()=>JSON.parse(messages.at(-1).split('\n').find(l=>l.startsWith('plan_major arguments: ')).slice('plan_major arguments: '.length));
  check(state().chosen===0&&state().options[0]===first.structuredContent,"incoming checked plan was not retained as Balanced");
  const cardCount=plain(els.out.innerHTML).match(/(\d+) class(?:es)? of your choice/), placed=first.structuredContent.terms.reduce((n,t)=>n+(t.free||0),0);
  check(cardCount&&Number(cardCount[1])===placed,'on-screen choice count is missing or differs from placed courses');
  check(first.content.some(c=>(c.text||'').includes(`elective units remaining to reach the 35-unit minimum. ${cardCount[1]} courses of the student's own choice are placed in the plan (the card's count).`)),"tool reply does not give the card's whole-course count after elective units");
  console.log(`PASS  stated-basic instructions, Business minor exclusion, and reply/card parity: ${cardCount[1]} courses`);
  check(els.out.innerHTML.includes('Compare your plans')&&state().options[1].checked_by_oracle&&!state().exploreError,"chat result did not produce both comparison options");
  check(calls.filter(c=>c.name==='plan_major').length===1&&calls.find(c=>c.name==='plan_major').arguments.strategy==='explore'&&calls.filter(c=>c.name==='list_majors').length===1,"widget repeated Balanced or did not load the catalogue and companion option exactly once");
  check(JSON.stringify(latest())===JSON.stringify({...args,edits:[]}),"first context message does not contain the exact plan arguments");
  check(els.major.value==='economics-ba'&&els.term.value==='2026'&&els.minor1.value==='business-minor'&&els['input[name="math"][value="calc"]'].checked&&els['language input[value=""]'].checked,"Change your choices did not retain the student's supplied answers");
  const termKey=t=>`${t.year}:${t.kind==='Spring/May'?'Spring':t.kind}`, initial=first.structuredContent.terms.find(t=>t.courses.includes('ECO 213'));
  check(initial,"initial plan does not contain ECO 213");
  const candidates=first.structuredContent.terms.filter(t=>termKey(t)!==termKey(initial)).sort((a,b)=>Number(a.kind!==initial.kind)-Number(b.kind!==initial.kind)||Math.abs(a.year-initial.year)-Math.abs(b.year-initial.year));
  let changed,moved;
  for(const destination of candidates){
    const request={...latest(),edits:[{move_course:'ECO 213',move_term:termKey(destination)}]}, result=await tool(request);
    if(!result.isError&&result.structuredContent?.checked_by_oracle){ctx.__candidate=result.structuredContent;if(vm.runInContext('programUnits(__candidate,0,5)>programUnits(options[1],0,5)',ctx)){changed=request;moved=result;break;}}
  }
  check(moved,"no different term accepts a checked ECO 213 move");
  const target=changed.edits[0].move_term;
  calls.length=0;application.ontoolinput({arguments:changed});await application.ontoolresult(moved);
  check(state().options[0].terms.some(t=>termKey(t)===target&&t.courses.includes('ECO 213')),`chat move not shown in ${target}`);
  check(state().optionEdits[0].length===1&&state().optionEdits[1].length===0&&!('edits' in state().baseArgs)&&!('strategy' in state().baseArgs),"chat edit leaked into the other option or base form inputs");
  check(JSON.stringify(latest())===JSON.stringify(changed),"moved plan's context lost its exact arguments and edit");
  check(calls.filter(c=>c.name==='plan_major').length===1&&calls.find(c=>c.name==='plan_major').arguments.edits.length===0,"companion option inherited the chat move");
  await buttons[1].onclick();check(latest().strategy==='explore'&&latest().edits.length===0,"selecting Explore left stale chat context");
  // Fixed regression: the course and destination exist in the catalogue and returned term data.
  check(UNITS['ECO 213']&&first.structuredContent.terms.some(t=>t.year===2&&t.kind==='Winter'),"regression expectation is absent from the source data");
  const exploreArgs={...args,strategy:'explore',edits:[{move_course:'ECO 213',move_term:'2:Winter'}]};
  const exploreMove=await tool(exploreArgs);
  check(!exploreMove.isError&&exploreMove.structuredContent.checked_by_oracle,'ECO 213 move to Winter Year 2 was rejected');
  application.ontoolinput({arguments:exploreArgs});await application.ontoolresult(exploreMove);
  const checkScreen=()=>{
    check(state().chosen===1&&/class="option active" data-option="1"/.test(els.out.innerHTML),'edited Explore did not stay selected');
    check(state().options[1].terms.some(t=>t.year===2&&t.kind==='Winter'&&t.courses.includes('ECO 213')),'ECO 213 is not in Winter Year 2');
    check((els.out.innerHTML.match(/<td[^>]*data-target="2:Winter"[^>]*>([\s\S]*?)<\/td>/)?.[1]||'').includes('data-course="ECO 213"'),'rendered form does not show ECO 213 in Winter Year 2');
    check(messages.at(-1).startsWith('On screen: Explore. ECO 213 is in Winter Year 2'),'context does not start with the displayed option and course term');
  };
  checkScreen();
  // Equal-count boundary: use identical checked plans so the display rule must not hide the edited option.
  vm.runInContext('globalThis.originalBalanced=options[0];options[0]=options[1];render();',ctx);
  check(state().chosen===1&&els.out.innerHTML.includes('Your changes put as many major and minor units by Year 2 Winter as Balanced.'),'equal-count edited Explore was hidden or its explanation is missing');
  vm.runInContext('options[0]=originalBalanced;render();',ctx);
  const language=p=>(p.core_groups||[]).filter(g=>g.area==='WL').flatMap(g=>g.courses).map(c=>c.split(' ')[0]).find(c=>['FRE','GER','SPA'].includes(c));
  const originalLanguage=language(state().options[1]);
  check(!state().baseArgs.language&&['FRE','GER','SPA'].includes(originalLanguage),'regression must begin with no chosen language and actual WL courses');
  for(let n=0;n<2;n++){
    const before=signature(state().options[1]).join('|');calls.length=0;
    await regens[1].onclick();checkScreen();
    check(calls.filter(c=>c.name==='plan_major').every(c=>c.arguments.language===originalLanguage),'regeneration did not send its own option language');
    check(language(state().options[1])===originalLanguage,'regeneration changed the World Language');
    check(signature(state().options[1]).join('|')!==before,'regeneration did not produce a different displayed plan');
  }
  // Exercise the same move through the form's course and destination buttons.
  const card={dataset:{course:'ECO 213'},classList:{toggle(){},remove(){}},setAttribute(){}}, destination={dataset:{target:'2:Winter'}};
  const plan=el('.plan.editable');plan.classList={add(){},remove(){}};plan.querySelector=()=>null;
  plan.querySelectorAll=q=>q==='[data-course]'?[card]:q==='button.drop-target'?[destination]:[];
  vm.runInContext('render();',ctx);calls.length=0;
  async function moveInForm(code,term){
    card.dataset.course=code;destination.dataset.target=term;vm.runInContext('render();',ctx);calls.length=0;
    let notify;const updated=new Promise(resolve=>{notify=resolve;});
    const update=application.updateModelContext;application.updateModelContext=async m=>{await update(m);notify();};
    card.onclick();destination.onclick();
    let timer;try{await Promise.race([updated,new Promise((_,reject)=>{timer=setTimeout(()=>reject(Error('form move did not finish')),60000);})]);}finally{clearTimeout(timer);application.updateModelContext=update;}
    await new Promise(resolve=>setImmediate(resolve)); // Let the handler clear optionBusy before the next click.
  }
  await moveInForm('ECO 213','2:Winter');
  checkScreen();check(calls.some(c=>c.name==='plan_major'&&c.arguments.language===originalLanguage),'form edit did not preserve its own language');
  check(UNITS['ECO 161']&&state().options[1].terms.some(t=>t.year===1&&t.kind==='Winter'),'second move expectation is absent from the source data');
  await moveInForm('ECO 161','1:Winter');
  const sent=calls.find(c=>c.name==='plan_major')?.arguments.edits;
  check(sent?.length===2&&sent.some(e=>e.move_course==='ECO 213'&&e.move_term==='2:Winter')&&sent.some(e=>e.move_course==='ECO 161'&&e.move_term==='1:Winter'),'second form move discarded the first move in the tool call');
  checkScreen();
  check(state().options[1].terms.some(t=>t.year===1&&t.kind==='Winter'&&t.courses.includes('ECO 161')),'second moved course is missing from its checked term');
  const onScreen=JSON.parse(messages.at(-1).split('\n').find(l=>l.startsWith('current_schedule: ')).slice('current_schedule: '.length));
  check(JSON.stringify(onScreen)===JSON.stringify(signature(state().options[state().chosen])),'context current_schedule differs from the displayed plan');
  check(calls.find(c=>c.name==='plan_major').arguments.current_schedule?.length>0,'form edit omitted its displayed baseline');
  check(!('current_schedule' in state().baseArgs),'displayed baseline leaked into base choices');
  check(!state().options[1].change_text||messages.at(-1).includes(state().options[1].change_text),'form context omitted the shared change message');
  check((els.out.innerHTML.match(/<td[^>]*data-target="1:Winter"[^>]*>([\s\S]*?)<\/td>/)?.[1]||'').includes('data-course="ECO 161"'),'rendered form does not show ECO 161 in Winter Year 1');
  console.log('PASS  two form moves retained in the next tool call and on screen: ECO 213 Winter Year 2; ECO 161 Winter Year 1');
  // An unedited duplicate is still rejected, and context describes Balanced after render switches.
  vm.runInContext('options[0]=options[1];optionEdits=[[],[]];chosen=1;render();',ctx);
  check(state().chosen===0,'unedited duplicate Explore was accepted');
  check(vm.runInContext('screenContext(1)',ctx).startsWith('Not shown: No plan with fewer major and minor units before the declaration deadline (Year 2 Winter) was found. Use Balanced. On screen: Balanced.'),'fallback context does not identify the displayed Balanced plan');
  console.log(`PASS  Explore chat move: ECO 213 shown in Winter Year 2, exact screen context, explanation, and ${originalLanguage} retained through two regenerations`);
  let prevented=false;await els.edit.onclick({preventDefault(){prevented=true;}});
  check(prevented&&els.summary.hidden,"Change your choices did not reopen the form");
  check(messages.at(-1)==="The student reopened the form to change their choices; the plan shown earlier is no longer on screen.","Change your choices left stale chat context");
  await application.ontoolresult({isError:true,structuredContent:{error:'Synthetic course-move conflict'}});
  check(els.out.innerHTML.includes('Synthetic course-move conflict')&&!els.out.innerHTML.includes('Could not load majors'),"chat planning failure was mislabeled as a majors-loading failure");
  const earlyArgs={major:'economics-ba',entry_year:2026,math_placement:'basic',early_graduation:true,study_abroad_term:'3:Fall',completed:'ECO 113, ECO 114, SPA 115, SPA 116, HIS 215, HIS 216, AST 166, THS 173'};
  const earlyResult=await tool(earlyArgs);check(earlyResult.structuredContent.early_plan?.checked_by_oracle,'feasible early fixture failed');
  check(earlyResult.structuredContent.early_plan.print_url?.endsWith('/print'),'early print URL missing');
  buttons.push({dataset:{option:'2'}});regens.push({dataset:{regen:'2'},classList:{add(){}}});
  application.ontoolinput({arguments:earlyArgs});await application.ontoolresult(earlyResult);
  check(state().options.length===3&&els.out.innerHTML.includes('One year early'),'third card missing');
  await buttons[2].onclick();check(latest().strategy==='early'&&latest().early_graduation===true&&els.out.innerHTML.includes('ONE YEAR EARLY')&&els.out.innerHTML.includes('Study abroad'),'early selection/context/abroad display');
  const standardTerms=JSON.stringify(state().options[0].terms);calls.length=0;await regens[2].onclick();
  check(calls.some(c=>c.name==='plan_major'&&c.arguments.strategy==='early'&&c.arguments.study_abroad_term==='3:Fall'),'early regenerate lost choices');
  check(state().options[2].terms.every(t=>t.year<=3)&&JSON.stringify(state().options[0].terms)===standardTerms,'early regeneration changed standard or grew a Year 4');
  check(state().options[2].terms.find(t=>t.year===3&&t.kind==='Fall').courses.length===0,'early regeneration placed a Hanover course abroad');
  console.log('PASS EP2 third card, selection, print URL and regeneration with study abroad');
  console.log(`PASS  chat planning: model-visible tool, Balanced plus Explore, populated form, exact JSON context, and ECO 213 moved from ${termKey(initial)} to ${target}`);
}catch(e){console.log('FAIL  chat planning:',e.message);bad++;}
try {
  const a={major:'education-elementary-ba',track:'K-6 licensure + Mild Interventions licence (Teaching Diverse Learners)',major2:'biochemistry-ba',math_placement:'calc',entry_year:2026},r=await tool(a);
  if(!r||r.isError)throw Error(JSON.stringify(r));const h=formAboveNotes(r,a);
  if(!(h.includes('50 units')&&h.includes('46.5 units')&&h.includes('Choose one major')))throw Error('capacity reason missing before advisor notes');
  if(!h.includes('No Balanced timetable is available to compare')||h.includes('available only when planning from Year 1 or 2'))throw Error('missing timetable misreported as a starting-year restriction');
  console.log('PASS 50-unit form: capacity reason, alternatives and correct Explore explanation before notes');
}catch(e){console.log('FAIL 50-unit form:',e.message);bad++;}
// Dec 17, 2026 round: the chat gets the planner's plain reasons, a sentence for every error, and one ranking of every minor.
try{
  const call=async(name,args,url=`http://127.0.0.1:${PORT}/api/mcp`)=>{const req=new Request(url,{method:"POST",headers:{"content-type":"application/json",accept:"application/json, text/event-stream"},body:JSON.stringify({jsonrpc:"2.0",id:1,method:"tools/call",params:{name,arguments:args}})});const raw=await (await POST(req)).text();const d=raw.split("\n").filter(l=>l.startsWith("data: ")).map(l=>JSON.parse(l.slice(6))).find(x=>x.result||x.error)||JSON.parse(raw);return d.result||{isError:true,content:[{type:"text",text:"protocol error: "+JSON.stringify(d.error)}]};};
  const said=r=>r.content?.[0]?.text||"";
  for(const [args,want] of [[{study_abroad_term:"3:Spring"},"Study abroad is a junior-year term: Year 3, Fall or Winter."],[{math_placement:"algebra"},"Math placement must be one of"],[{entry_year:2026.5},"The start year must be a fall such as Fall 2026."],[{hs_language:"lots"},"Years of one language in high school must be"],[{transfer_units:-1},"Other credit can't be less than 0 units."],[{entry_year:0},"The start year must be a fall between 2022 and 2030."]]){
    const r=await call("plan_major",{major:"economics-ba",math_placement:"basic",entry_year:2026,...args});
    if(!r.isError||!said(r).includes(want)||/Input validation error|Invalid arguments/.test(said(r))){console.log(`FAIL  chat value ${JSON.stringify(args)} did not get the planner's reason: ${said(r).slice(0,160)}`);bad++;}
  }
  console.log("PASS  chat values outside a list or range get the planner's plain reason");
  for(const args of [{entry_year:"2026"},{math_placement:"Calculus"},{language:"French",study_abroad_term:"Winter"}]){
    const r=await call("plan_major",{major:"economics-ba",math_placement:"basic",entry_year:2026,...args});
    if(r.isError){console.log(`FAIL  the chat's plain value ${JSON.stringify(args)} was refused: ${said(r).slice(0,160)}`);bad++;}
  }
  console.log("PASS  values as a student says them (\"2026\", Calculus, French, Winter) are understood");
  const fake=createServer((q,a)=>{a.writeHead(401,{"content-type":"application/json"});a.end(JSON.stringify({error:{code:"not_authenticated",message:"Authentication Required"}}));});
  await new Promise(r=>fake.listen(0,"127.0.0.1",r));
  const locked=await call("plan_major",{major:"economics-ba",math_placement:"basic",entry_year:2026},`http://127.0.0.1:${fake.address().port}/api/mcp`); fake.close();
  if(typeof said(locked)!=="string"||said(locked)!=="Authentication Required"){console.log("FAIL  an error object did not become a sentence:",JSON.stringify(locked).slice(0,200));bad++;} else console.log("PASS  an error object from the planner becomes a sentence");
  const rank=await call("compare_programs",{rank:"minors",major:"economics-ba",math_placement:"basic",entry_year:2026}), sc=rank.structuredContent||{};
  const conds={notError:!rank.isError,short:said(rank).length<=2000,fiveRanked:sc.ranked?.length>=5,all46:(sc.ranked?.length+sc.refused?.length+sc.not_ranked?.length)===46,
    partialSaid:!sc.not_ranked?.length||(sc.not_ranked_no_answer?.length?/could not be counted \(the planner did not answer for them\); ask again to count the rest/:/could be counted in time, so this is not a full ranking/).test(said(rank)),econRefused:!!sc.refused?.some(o=>o.name==="Economics minor"&&/same discipline/.test(o.reason)),
    bestFirst:!!sc.ranked?.filter(o=>!o.at_most).every((o,i,a)=>!i||a[i-1].free_courses>=o.free_courses),upperLast:((n)=>n<0||sc.ranked.slice(n).every(o=>o.at_most))(sc.ranked?.findIndex(o=>o.at_most)??-1),
    termPlan:!!sc.ranked?.every(o=>["checked","no fit","not checked"].includes(o.term_plan)),reasonShown:/Economics minor\. The Economics minor is in the same discipline/.test(said(rank))};
  const okRank=Object.values(conds).every(Boolean);
  if(!okRank){console.log("FAIL  compare_programs ranking, failed checks:",Object.keys(conds).filter(k=>!conds[k]).join(", "));bad++;} else console.log(`PASS  compare_programs ranks ${sc.ranked.length} minors, best first, refuses the Economics minor with its reason, ${said(rank).length} characters`);
  // Owner request Dec 17, 2026: "should I switch from Economics?" ranks every other major, keeping the student's other choices.
  // Attack review Dec 17: the own major's other concentrations count as switches, a minor that blocks a switch is dropped and named, Nursing is counted, the comparison names the concentration.
  const majorsList=(await (await fetch(`http://127.0.0.1:${PORT}/api/majors`)).json()).majors;
  const expected=majorsList.reduce((n,m)=>n+Math.max(1,m.tracks.length),0)-1;
  const sw=await call("compare_programs",{rank:"Major",major:"business-ba",track:"Finance",minors:["history-minor"],math_placement:"basic",entry_year:2026}), ss=sw.structuredContent||{}, swt=said(sw);
  const names=[...(ss.ranked||[]),...(ss.refused||[])].map(o=>o.name).concat(ss.not_ranked||[]);
  const hist=(ss.ranked||[]).find(o=>o.name.startsWith("History (BA)"));
  const alone=ss.programs_alone_free, rows=[...swt.matchAll(/^- (-?[\d.]+) classes of your choice left, (?:([\d.]+) (more|fewer) than|the same as) Business \(BA\), Finance:/gm)];
  const sconds={notError:!sw.isError,short:swt.length<=2000,all:names.length===expected,ownTracks:names.includes("Business (BA), Analytics")&&!names.some(n=>n.startsWith("Business (BA), Finance")),nursing:names.some(n=>n.startsWith("Nursing")),
    header:ss.not_ranked?.length?(ss.not_ranked_no_answer?.length?/could not be counted \(the planner did not answer for them\); ask again to count the rest/:/could be counted in time, so this is not a full ranking/).test(swt):/if you switched from Business \(BA\), Finance, which leaves/.test(swt),
    historyDropped:hist?hist.name.includes("if you drop the History minor"):(ss.not_ranked||[]).some(n=>n.startsWith("History (BA)")),restNumbered:!/leave fewer classes/.test(swt)&&(!/more other majors leave/.test(swt)||/more other majors leave -?[\d.]+ or fewer classes of your choice/.test(swt)),noHistoryRefusal:!(ss.refused||[]).some(o=>o.name.startsWith("History (BA)")),
    arithmetic:rows.length>0&&rows.every(m=>{const d=Number((Number(m[1])-alone).toFixed(2));return m[2]===undefined?d===0:(m[3]==="more"?d:-d)===Number(m[2]);})};
  if(!Object.values(sconds).every(Boolean)){console.log("FAIL  switch-majors ranking, failed checks:",Object.keys(sconds).filter(k=>!sconds[k]).join(", "),"|",swt.slice(0,300));bad++;} else console.log(`PASS  switch-majors ranking accounts for all ${expected} other majors and concentrations, drops the blocking minor by name, ${swt.length} characters`);
  // Trust round Dec 17, 2026 (ChatGPT's test report): a planner breakdown is never reported as a refusal or as a reason to drop a minor; a real conflict still is.
  const flaky=createServer(async(q,a)=>{let body="";for await(const c of q)body+=c;const j=body?JSON.parse(body):{};
    if(q.url==="/api/plan"&&(j.major==="psychology-ba"||j.major==="business-ba")&&(j.minors||[]).includes("history-minor")){a.writeHead(j.major==="business-ba"?504:500,{"content-type":"application/json"});a.end(JSON.stringify({error:"The planner could not solve this major."}));return;}
    if(q.url==="/api/plan"&&j.major==="history-ba"&&(j.minors||[]).includes("history-minor")){a.writeHead(400,{"content-type":"application/json"});a.end(JSON.stringify({error:"The History minor is in the same discipline as this major."}));return;}
    if(q.url==="/api/plan"){a.writeHead(200,{"content-type":"application/json"});a.end(JSON.stringify({free_courses:j.major==="economics-ba"?9.75:11.75,units_used:25,no_schedule_fit:false}));return;}  // canned answers: the ranking's time limit can't hide a wrong row
    const r=await fetch(`http://127.0.0.1:${PORT}${q.url}`,{method:q.method,headers:{"content-type":"application/json"},body:body||undefined});a.writeHead(r.status,{"content-type":"application/json"});a.end(await r.text());});
  await new Promise(r=>flaky.listen(0,"127.0.0.1",r));
  const fl=await call("compare_programs",{rank:"majors",major:"economics-ba",minors:["history-minor"],math_placement:"basic",entry_year:2026},`http://127.0.0.1:${flaky.address().port}/api/mcp`), fs_=fl.structuredContent||{}; flaky.close();
  const flNames=(fs_.ranked||[]).map(o=>o.name), histRow=flNames.find(n=>n.startsWith("History (BA)"));
  const fconds={notError:!fl.isError,noFalseDrop:!flNames.some(n=>/^(Psychology|Business) \(BA\).*if you drop/.test(n)),psychNotRanked:(fs_.not_ranked||[]).some(n=>n.startsWith("Psychology (BA)")),businessNotRanked:(fs_.not_ranked||[]).some(n=>n.startsWith("Business (BA)")),
    notRefused:!(fs_.refused||[]).some(o=>/^(Psychology|Business) \(BA\)/.test(o.name)),saidPartial:/could be counted, so this is not a full ranking: \d+ could not be counted \(the planner did not answer for them\); ask again to count the rest\./.test(said(fl))&&!/in time/.test(said(fl)),
    realConflictKept:!!histRow&&histRow.includes("if you drop the History minor"),onlyTheFailuresMissing:(fs_.not_ranked||[]).every(n=>/^(Psychology|Business) \(BA\)/.test(n))&&(fs_.ranked||[]).length>50};
  if(!Object.values(fconds).every(Boolean)){console.log("FAIL  ranking with planner breakdowns, failed checks:",Object.keys(fconds).filter(k=>!fconds[k]).join(", "),"|",said(fl).slice(0,300));bad++;} else console.log("PASS  a planner breakdown (500, 504) is 'not counted', never 'not possible' or 'drop the minor'; the real History conflict still says to drop the minor");
  // A plan with a course list but no term plan: the chat says what was and was not checked, the form's Print button works.
  const heavy={major:"education-elementary-ba",track:"K-6 licensure + Mild Interventions licence (Teaching Diverse Learners)",major2:"biochemistry-ba",math_placement:"calc",entry_year:2026};
  const hv=await call("plan_major",heavy), hb=hv.structuredContent||{};
  if(hv.isError||hb.no_schedule_fit!==true||(hb.terms||[]).length||/term loads and the 35-unit total/.test(said(hv))||!/no term-by-term schedule, so prerequisite order, term offerings, class standing and term loads were not checked/.test(said(hv))){console.log("FAIL  a plan with no term plan still claims timing checks:",said(hv).slice(0,300));bad++;} else console.log("PASS  a plan with no term plan says only the course list was checked");
  const strictForm=(result,args)=>{const els={},mk=()=>({innerHTML:"",hidden:false,value:"",textContent:"",onclick:null,classList:{add(){},remove(){}},addEventListener(){},querySelectorAll:()=>[]});
    const el=id=>["cancelSelection","closeMoveError","moveInstead","moveError","moveStatus","replaceBox","replaceWith","replaceCourse","selectedCourseText","export-plan"].includes(id)&&!(els.out?.innerHTML||"").includes(`id="${id}"`)?null:(els[id]??=mk());
    const ctx={root:{querySelectorAll:()=>[],querySelector:q=>el(q.slice(1))},majors:[],document:{},renderPlan};ctx.$=id=>el(id);vm.createContext(ctx);
    vm.runInContext(src.slice(from,to).join("\n")+"\noptions=[__r.structuredContent,__r.structuredContent]; baseArgs=__a; render();",Object.assign(ctx,{__r:result,__a:args}));return els;};
  // every button the form shows on this plan must be in its HTML (final round: a fake element used to stand in for a deleted button)
  const FORM_BUTTONS=['data-option="0"','data-option="1"','data-regen="0"','id="export-plan"'];
  let printOk=false,printWhy="";try{const e=strictForm(hv,heavy),gone=FORM_BUTTONS.filter(b=>!new RegExp(`<button[^>]*${b}`).test(e.out.innerHTML));printOk=!gone.length&&typeof e["export-plan"]?.onclick==="function"&&!e.out.innerHTML.includes('id="cancelSelection"');if(gone.length)printWhy="buttons missing: "+gone.join(", ");}catch(e){printWhy=e.message;}
  if(!printOk){console.log("FAIL  the Print button is not connected on a plan with no term plan:",printWhy);bad++;} else console.log("PASS  the Print button works on a plan with no term plan");
  // Term headers: bold units, flagged only when the advisor's approval or extra tuition applies (catalogue p.14).
  const ec=await call("plan_major",{major:"economics-ba",math_placement:"basic",entry_year:2026}), eh=formHtml(ec,{major:"economics-ba",math_placement:"basic",entry_year:2026});
  const sr=await call("plan_major",{major:"economics-ba",math_placement:"calc",entry_year:2023,next_year:4,next_term:"Winter",transfer_units:9.25,completed:"ECO 113, ECO 114, ECO 213, ECO 214, ECO 224, ECO 234, MAT 121, ENG 172, SPA 115, SPA 116, PHI 167, THS 173, HIS 167, ENG 186, COM 164, DSCI 110, MAT 217, KIP 161, ARTD 126, FY 101, HFA 096"}), sh=sr.isError?"":formHtml(sr,{major:"economics-ba",entry_year:2023});
  const hconds={plain:/<div class="term-units"><b>4 units<\/b><\/div>/.test(eh),noOf4:!/of 4 units|\(overload\)/.test(eh+sh),seniorPlanned:!sr.isError&&(sr.structuredContent.approval_terms||[]).length>0,
    approvalFlag:/<div class="term-units"><b>[\d.]+ units<\/b><span class="flag"> · needs advisor approval(, extra tuition)?<\/span><\/div>/.test(sh),
    flagsMatch:(sh.match(/· needs advisor approval/g)||[]).length===(sr.structuredContent?.approval_terms||[]).length&&(sh.match(/extra tuition<\/span><\/div>/g)||[]).length===(sr.structuredContent?.tuition_terms||[]).length,
    noFlagsOnPlain:!/class="flag"/.test(eh)&&(ec.structuredContent.approval_terms||[]).length===0,mayPlain:/<td data-term="May"[^>]*><div class="term-units"><b>1 unit<\/b><\/div>/.test(eh)};
  if(!Object.values(hconds).every(Boolean)){console.log("FAIL  term headers, failed checks:",Object.keys(hconds).filter(k=>!hconds[k]).join(", "),"|",(sh.match(/<div class="term-units">.*?<\/div>/g)||[]).join(" "));bad++;} else console.log("PASS  term headers show bold units, and name advisor approval and extra tuition only where they apply");
  // Half at Hanover: the chat, the card and the print view all come from the same plan text and carry the same headline and note.
  const tcs="ECO 113, ECO 114, ECO 213, ECO 221, MAT 113", ta={major:"psychology-ba",minors:["economics-minor"],math_placement:"precalc",entry_year:2025,hanover_start:2026,completed:tcs,transfer_courses:tcs,transfer_units:4,next_year:2,next_term:"Fall"};
  const tr=await call("plan_major",ta), tf=tr.isError?"":plain(formHtml(tr,ta)), risk="more than half of a major's or minor's courses taken elsewhere", need="needs at least 3 of its 6 courses taken at Hanover";
  const tr2=await call("plan_major",{...ta,half_at_hanover:true});
  if(tr.isError||![said(tr),tf].every(t=>t.includes(risk)&&t.includes(need))||/Nothing blocks/.test(said(tr))||tr2.isError||said(tr2).includes(risk)||!/Hanover courses added at your request/.test(said(tr2))||tr2.structuredContent.free_courses!==tr.structuredContent.free_courses-1){console.log("FAIL  half-at-Hanover warning differs between chat and card, or the on-request option failed:",said(tr).slice(0,200));bad++;} else console.log("PASS  the half-at-Hanover warning reads the same in the chat and on the card; on request the course is added");
  const nb=await call("compare_programs",{rank:"second_majors",major:"nursing-bs",math_placement:"basic",entry_year:2026});
  if(!nb.isError||!said(nb).startsWith("A second major is possible only with a Bachelor of Arts major")){console.log("FAIL  second majors for a BS major:",said(nb).slice(0,160));bad++;}
  const dbl=await call("compare_programs",{rank:"minors",major:"economics-ba",major2:"history-ba",math_placement:"basic",entry_year:2026});
  if(said(dbl).length>2000){console.log(`FAIL  ranking with two majors is ${said(dbl).length} characters, over the Guide's 2,000`);bad++;}
  const two=await call("compare_programs",{rank:"minors",major:"economics-ba",minors:["history-minor","art-history-minor"],math_placement:"basic",entry_year:2026});
  if(!two.isError||!said(two).startsWith("You already have two minors")){console.log("FAIL  two minors were not stopped:",said(two));bad++;}
}catch(e){console.log('FAIL Dec 17 chat round:',e.message);bad++;}
// Dec 18, 2026 chat round. Judging rules, written before the first run:
//   j. search_catalogue returns, for each question, a passage holding the catalogue's own rule sentence with the PDF page that prints it,
//      the passage text is copied from that page, and the whole reply is at most 2,000 characters; a question with no match says so;
//   k. a plan made with half_at_hanover names the added Hanover course and the classes of the student's own choice it used in the reply's
//      first sentence, and the server instructions hold the rule that the chat sets half_at_hanover only when the student asks;
//   l. a ranking cut short by the time limit says "in time" and nothing about the planner not answering; one cut short by failures is case 3b above;
//   m. a second identical ranking makes no planner call and gives the same answer; a different student's ranking does call the planner.
try{
  const call=async(name,args,url=`http://127.0.0.1:${PORT}/api/mcp`,method="tools/call")=>{const req=new Request(url,{method:"POST",headers:{"content-type":"application/json",accept:"application/json, text/event-stream"},body:JSON.stringify({jsonrpc:"2.0",id:1,method,params:method==="tools/call"?{name,arguments:args}:args})});const raw=await (await POST(req)).text();const d=raw.split("\n").filter(l=>l.startsWith("data: ")).map(l=>JSON.parse(l.slice(6))).find(x=>x.result||x.error)||JSON.parse(raw);return d.result||{isError:true,content:[{type:"text",text:"protocol error: "+JSON.stringify(d.error)}]};};
  const said=r=>r.content?.[0]?.text||"", flat=x=>String(x).replace(/\s+/g," ");
  const pages=Object.fromEntries(JSON.parse(readFileSync(new URL("../data/2026-27/catalogue-2026-27.json",import.meta.url),"utf8")).pages.map(p=>[p.pdf_page,flat(p.raw_text)]));
  const QUESTIONS=[["Can I take a course pass/fail?",15,"Pass-fail option. Juniors and seniors may select up to one elective course unit in the Fall and Winter Terms"],
    ["What's the deadline to withdraw?",15,"Withdrawal from one course. Students wishing to withdraw from a single course may do so without academic penalty"],
    ["Can I repeat a course?",15,"Repeating courses. Students may repeat courses provided they obtain the approval of their advisor."],
    ["How much is an overload?",208,"will be charged at a rate $5,137 per unit for the additional units."],
    ["What are the study-abroad rules?",183,"Study abroad programs are coordinated through the Study Abroad Office"],
    ["Can I audit a course?",15,"Auditing courses. AA course which is audited receives no credit"],
    ["How do semester hours from another college convert to Hanover units?",14,"3, 4, or 5 semester hours course = 1 Hanover unit"],
    ["What happens if my GPA puts me on academic probation?",20,"Academic Probation. At the end of any given regular enrollment period, a student will automatically be placed on academic probation"]];
  let catOk=true;
  for(const [q,page,rule] of QUESTIONS){
    // two steps since the Dec 18 fix round: the rule is in the best passage, or its page is listed and read_catalogue_page gives the rule
    const r=await call("search_catalogue",{question:q}), t=said(r), ps=r.structuredContent?.passages||[], listed=[...ps,...(r.structuredContent?.headings||[])].some(h=>h.page===page);
    const inBest=ps.some(p=>p.page===page&&flat(p.text).includes(rule)), read=!inBest&&listed?await call("read_catalogue_page",{page}):null, hit=inBest||(!!read&&!read.isError&&flat(said(read)).includes(rule));
    const copied=ps.every(p=>pages[p.page].includes(flat(p.text.replace(/ \.\.\.$/,""))));
    const ok=!r.isError&&hit&&new RegExp(`PDF (p\\. ${page}(?!\\d)|pp\\. ${page}-\\d|pp\\. \\d+-${page}(?!\\d))`).test(t)&&t.length<=1900&&pages[page].includes(rule)&&copied;
    if(!ok)catOk=false;
    console.log(`${ok?"PASS":"FAIL"}  search_catalogue "${q}": ${inBest?`rule in the best passage, PDF page ${page}`:hit?`page ${page} listed, rule found by read_catalogue_page`:"rule NOT found"}, ${t.length} characters${copied?"":", the passage is not copied from its page"}`);
  }
  // a passage that runs over a page break is cited with both pages (final round: the Leuven GPA sentence is on p.184, its heading on p.183)
  const leuven=said(await call("search_catalogue",{question:"What GPA do I need to study at Leuven?"}));
  if(!leuven.includes("(PDF pp. 183-184) A. The Program in European Culture and Society")){console.log("FAIL  the Leuven passage is not cited as pp. 183-184:",leuven.slice(0,200));catOk=false;}
  const span=said(await call("read_catalogue_page",{page:"183-184"}));  // a "pp." citation is read as both pages
  if(!span.startsWith("2026-27 Academic Catalog, PDF pages 183-184:")||!flat(span).includes("cumulative grade point average of 3.0")){console.log("FAIL  read_catalogue_page 183-184 does not give both pages:",span.slice(0,120));catOk=false;}
  const none=await call("search_catalogue",{question:"zyxwv qqqqq"});
  if(none.isError||said(none)!=="No passage in the 2026-27 catalogue shares a word with this question. Ask the Registrar (registrar@hanover.edu)."){console.log("FAIL  search_catalogue with no match:",said(none));catOk=false;}
  const init=await call("",{protocolVersion:"2025-06-18",capabilities:{},clientInfo:{name:"check",version:"1"}},undefined,"initialize");
  if(!init.instructions?.includes("call search_catalogue. If its best passage does not clearly answer the question, call read_catalogue_page")||!init.instructions.includes("Answer only from what you read, quoting the PDF page")||!init.instructions.includes("point the student to the Registrar's Office")){console.log("FAIL  server instructions lack the catalogue-search rule");catOk=false;}
  // every benchmark question through the real tool: the whole reply, heading included, stays within 1,900 characters
  let longest=[0,""];
  const heldout=JSON.parse(readFileSync(new URL("./catalogue_heldout.json",import.meta.url),"utf8")).questions;
  for(const {q} of JSON.parse(readFileSync(new URL("./catalogue_benchmark.json",import.meta.url),"utf8")).questions.concat(heldout,[{q:"When does each term start and end, with drop/add dates, withdrawal deadlines and grades due?"}])){const n=said(await call("search_catalogue",{question:q})).length;if(n>longest[0])longest=[n,q];}
  if(longest[0]>1900){console.log(`FAIL  search_catalogue reply of ${longest[0]} characters for "${longest[1]}", over 1,900`);catOk=false;} else console.log(`PASS  longest search_catalogue reply: ${longest[0]} characters ("${longest[1]}")`);
  if(!init.instructions.includes("then say plainly that the Registrar or the advisor decides it from the student's record")){console.log("FAIL  server instructions lack the own-case rule");catOk=false;}
  // read_catalogue_page: a page's whole text; a page outside the catalogue is refused with the valid range
  const p15=await call("read_catalogue_page",{page:15}), lens=[];
  for(const n of [1,15,183,226])lens.push(said(await call("read_catalogue_page",{page:n})).length);
  const refusals=await Promise.all([0,227,"x"].map(n=>call("read_catalogue_page",{page:n})));
  if(p15.isError||!flat(said(p15)).includes("Repeating courses. Students may repeat courses provided they obtain the approval of their advisor.")||!refusals.every(r=>r.isError&&/Give a PDF page from 1 to 226\.$/.test(said(r)))){console.log("FAIL  read_catalogue_page text or refusal:",said(refusals[0]));catOk=false;}
  else console.log(`PASS  read_catalogue_page returns whole pages (${lens.join(", ")} characters for pages 1, 15, 183, 226) and refuses pages 0, 227 and "x" with the valid range`);
  if(catOk)console.log("PASS  search_catalogue: the rule and its page for all 8 questions, a plain no-match answer, and the rule in the server instructions"); else bad++;
  // k: half at Hanover, asked for
  const tcs="ECO 113, ECO 114, ECO 213, ECO 221, MAT 113", ta={major:"psychology-ba",minors:["economics-minor"],math_placement:"precalc",entry_year:2025,hanover_start:2026,completed:tcs,transfer_courses:tcs,transfer_units:4,next_year:2,next_term:"Fall"};
  const [h0,h1]=[await call("plan_major",ta),await call("plan_major",{...ta,half_at_hanover:true})], first=said(h1).split(/(?<=\.) /)[0];
  const used=h0.structuredContent?.free_courses-h1.structuredContent?.free_courses;
  const kconds={plans:!h0.isError&&!h1.isError,names:first.startsWith("At the student's request, this plan adds ECO 234 at Hanover"),count:used===1&&first.includes("that uses 1 class of the student's own choice"),
    plain:!/At the student's request/.test(said(h0)),rule:init.instructions.includes("Pass half_at_hanover only after the student asks to add the Hanover course or courses they need")};
  if(!Object.values(kconds).every(Boolean)){console.log("FAIL  half-at-Hanover first sentence, failed checks:",Object.keys(kconds).filter(k=>!kconds[k]).join(", "),"|",first);bad++;} else console.log(`PASS  the first sentence names the added course and what it used: ${first}`);
  // k2: a transfer student whose plan already meets the 50 percent rule: no course was added, and the reply says so (Dec 18 review)
  const tb={major:"economics-ba",math_placement:"basic",entry_year:2025,hanover_start:2026,completed:"ECO 113, MAT 113",transfer_courses:"ECO 113, MAT 113",transfer_units:3,next_year:2,next_term:"Fall"};
  const [g0,g1]=[await call("plan_major",tb),await call("plan_major",{...tb,half_at_hanover:true})], gfirst=said(g1).split(/(?<=\.) /)[0];
  if(g0.isError||g1.isError||g0.structuredContent.free_courses!==g1.structuredContent.free_courses||gfirst!=="No Hanover course had to be added: this plan already meets the rule that half of each major's and minor's courses are taken at Hanover."||/could not count|this plan adds/.test(said(g1))){console.log("FAIL  half-at-Hanover with nothing to add:",gfirst);bad++;} else console.log(`PASS  nothing had to be added, and the reply says so (${g1.structuredContent.free_courses} elective units either way)`);
  // n: the One Year Early result is in the reply text, which is all the Guide's chat sees (Dec 18 owner request)
  const early=async extra=>{const r=await call("plan_major",{major:"economics-ba",math_placement:"precalc",entry_year:2026,early_graduation:true,...extra});return [r,said(r),r.structuredContent?.early_plan];};
  const [e1,e1t,e1p]=await early({transfer_units:8}), [e2,e2t,e2p]=await early({});
  const head1=e1t.slice(0,e1t.indexOf("\n\n")), head2=e2t.slice(0,e2t.indexOf("\n\n")), lastTerm=e1p?.terms?.at(-1);
  const nconds={possible:!e1.isError&&!!e1p&&!e1p.error&&head1.includes(`One year early: possible, finishing ${lastTerm?.kind==="Spring/May"?"May":lastTerm?.kind} ${lastTerm?.calendar}`),
    approval:(e1p?.approval_terms||[]).every(x=>head1.includes(x))&&head1.includes((e1p?.approval_terms||[]).length?"the advisor's approval for a heavier load":"no term needs the advisor's approval"),
    tuition:(e1p?.tuition_terms||[]).length?(e1p.tuition_terms.every(x=>head1.includes(x))&&head1.includes("extra tuition in")):head1.includes("no extra tuition"),
    refused:!e2.isError&&!!e2p?.error&&head2.includes(`One year early: not possible. ${e2p.error}`)};
  if(!Object.values(nconds).every(Boolean)){console.log("FAIL  One Year Early in the reply text, failed checks:",Object.keys(nconds).filter(k=>!nconds[k]).join(", "),"|",head1.slice(-400),"|",head2.slice(-300));bad++;}
  else console.log(`PASS  One Year Early is in the reply text: "${head1.match(/One year early:.*?left\./)[0]}" and "${head2.match(/One year early: not possible\..*?(?= This plan passed|$)/)[0]}"`);
  // l and m: canned planner answers, counted; the clock can be moved forward to reach the ranking's time limit
  let hits=0, jump=null, half=0;
  const canned=createServer(async(q,a)=>{let body="";for await(const c of q)body+=c;const j=body?JSON.parse(body):{};
    if(q.url==="/api/plan"){hits++;half+=j.half_at_hanover===true;if(jump&&(j.minors||[]).length)jump();a.writeHead(200,{"content-type":"application/json"});a.end(JSON.stringify({free_courses:(j.minors||[]).length?11.75:13.75,units_used:25,no_schedule_fit:false}));return;}
    const r=await fetch(`http://127.0.0.1:${PORT}${q.url}`);a.writeHead(r.status,{"content-type":"application/json"});a.end(await r.text());});
  await new Promise(r=>canned.listen(0,"127.0.0.1",r));
  const url=`http://127.0.0.1:${canned.address().port}/api/mcp`, student={rank:"minors",major:"economics-ba",math_placement:"basic",entry_year:2026};
  const r1=await call("compare_programs",student,url), n1=hits; const r2=await call("compare_programs",student,url), n2=hits-n1;
  const r3=await call("compare_programs",{...student,math_placement:"calc"},url), n3=hits-n1-n2;
  const realNow=Date.now; jump=()=>{Date.now=()=>realNow()+36000;jump=null;};  // from the first minor's count on, the ranking has 2 seconds left
  let r4; try{r4=await call("compare_programs",{...student,entry_year:2027},url);}finally{Date.now=realNow;}
  const r5n=hits; await call("compare_programs",{...student,entry_year:2027},url); const n5=hits-r5n;
  // a transfer student's ranking uses the half-at-Hanover rule of their plan, and is not the cached ranking made without it (final round)
  const r6n=hits; await call("compare_programs",{...student,half_at_hanover:true},url); const n6=hits-r6n, half6=half;
  const r7n=hits; await call("compare_programs",{...student,half_at_hanover:true},url); const n7=hits-r7n; canned.close();
  const mconds={first:!r1.isError&&n1>40,noCalls:n2===0,same:said(r2)===said(r1),other:n3>40,timeSaid:/could be counted in time, so this is not a full ranking\. /.test(said(r4))&&!/did not answer/.test(said(r4))&&(r4.structuredContent?.not_ranked||[]).length>0&&!(r4.structuredContent?.not_ranked_no_answer||[]).length,
    partialNotKept:n5>0, halfPassed:n6>40&&half6===n6, halfKept:n7===0};  // half6===n6: every planner call of that ranking, and none before it, had half_at_hanover
  if(!Object.values(mconds).every(Boolean)){console.log("FAIL  ranking cache and time wording, failed checks:",Object.keys(mconds).filter(k=>!mconds[k]).join(", "),"|",{n1,n2,n3,n5},said(r4).slice(0,200));bad++;}
  else console.log(`PASS  a repeated ranking makes 0 planner calls (first ${n1}, another student ${n3}); a ranking stopped by the time limit says "in time" and is not kept (${n5} calls when asked again)`);
}catch(e){console.log('FAIL Dec 18 chat round:',e.message);bad++;}
server.kill();
// Owner rule Dec 17, 2026: notices a student or the chat can see contain no internal codes (field names such as transfer_units, or term codes such as 3:Fall).
{const fs=await import("node:fs");const bad=[];
 for(const f of ["api/_common.py","api/plan.py","api/requirements.py","api/catalogue.py"])for(const m of fs.readFileSync(new URL("../"+f,import.meta.url),"utf8").matchAll(/"error":\s*f?"([^"]*)"/g))
  if(/\b[a-z]+_[a-z_]+\b|\b\d:(?:Fall|Winter|Spring)\b/.test(m[1].replace(/\{[^}]*\}/g,"")))bad.push(`${f}: ${m[1].slice(0,80)}`);
 if(bad.length){console.log("FAIL  internal codes in notices:\n  "+bad.join("\n  "));bad.length&&bad++;process.exitCode=1;}else console.log("PASS  no internal codes in server notices");}
// The form shows the certificate as one checkbox, which only works while the data has exactly one certificate.
import("node:fs").then(fs=>{const n=fs.readdirSync(new URL("../data/2026-27/certificates/",import.meta.url)).filter(f=>f.endsWith(".json")).length;if(n!==1){console.log(`FAIL  ${n} certificates in the data; the form's single certificate checkbox needs a list again`);process.exitCode=1;}});
if (!formVersionOk) { console.log("FAIL  form version is not planner-v65"); bad++; }
console.log(`RESULT: ${bad ? `FAIL (${bad} of ${CASES.length})` : `PASS (${CASES.length} cases)`}`);
process.exit(bad ? 1 : 0);
