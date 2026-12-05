// What the student actually receives (Dec 5 2026, ChatGPT review of Batch 1): the ChatGPT tool reply and the form with the
// Fine print closed, both produced by the real code (app/api/mcp/route.js and web/planner-widget.js) on the local planner.
// Judging rule, written before the first run:
//   a. when the plan has required or own-choice units with no term, the tool reply and the form (above the Fine print) say
//      "Not yet in a term" and name every unplaced required course and the own-choice units;
//   b. when the other overlap reading still leaves units with no term, neither says that reading "fits in four years",
//      and both say what would still have no term;
//   c. when nothing lacks a term, neither shows "Not yet in a term" (controls: Economics BA precalc, Nursing Year 4 returner);
//   d. the plan's own unplaced amounts equal the units of the courses it names (catalogue units).
// Usage: node tests/check_reply.mjs     (needs Python with the planner's packages; starts a local copy of the API)
import { readFileSync } from "node:fs";
import { spawn, execFileSync } from "node:child_process";
import vm from "node:vm";

const PORT = 8765 + Math.floor(Math.random() * 1000);
const CASES = [
  { name: "Nursing, default", args: { major: "nursing-bs", math_placement: "basic", entry_year: 2026 }, expectUnplaced: true },
  { name: "Nursing, overlap on", args: { major: "nursing-bs", math_placement: "basic", entry_year: 2026, major_knowledge_overlap: true }, expectUnplaced: true },
  { name: "Nursing, precalculus", args: { major: "nursing-bs", math_placement: "precalc", entry_year: 2026 }, expectUnplaced: null },
  { name: "Nursing, Year 4 returner (control)", args: { major: "nursing-bs", math_placement: "basic", entry_year: 2023, next_year: 4, next_term: "Fall",
      completed: "NUR 111, KIP 162, KIP 186, CHE 161, PSY 111, PSY 164, BIO 165, AST 166, PHI 165, ENG 186, SPA 115, SPA 116, THS 173, ARTH 111, HIS 172, ANTH 162, ENG 181, THR 115, COM 211" }, expectUnplaced: null },
  { name: "Nursing, only own-choice units lack a term", args: { major: "nursing-bs", math_placement: "basic", entry_year: 2026, major_knowledge_overlap: true, next_year: 1, next_term: "Spring",
      completed: "NUR 111, KIP 162, CHE 161, PSY 111, KIP 186, PSY 164, BIO 165, AST 166, PHI 165, ENG 186, SPA 115, SPA 116, THS 173, ARTH 111" }, expectUnplaced: true },
  { name: "Nursing, everything has a term (control)", args: { major: "nursing-bs", math_placement: "basic", entry_year: 2026, major_knowledge_overlap: true, next_year: 1, next_term: "Winter",
      completed: "NUR 111, KIP 162, CHE 161, PSY 111, KIP 186, PSY 164, BIO 165, AST 166, PHI 165, ENG 186, SPA 115, SPA 116" }, expectUnplaced: false },
  { name: "Economics BA, precalculus (control)", args: { major: "economics-ba", math_placement: "precalc", entry_year: 2026 }, expectUnplaced: false },
];

// a local copy of the API: the same Python handlers the live site runs
const server = spawn("python3", ["-c", `
import sys; sys.path.insert(0, "api")
from http.server import ThreadingHTTPServer
import plan, majors
class R(plan.handler):
    def do_GET(self):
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
const from = src.findIndex(l => l.startsWith("function esc(")), to = src.findIndex(l => l.startsWith("const app = new App("));
function formAboveFinePrint(result, args) {
  const els = {}; const el = id => (els[id] ??= { innerHTML: "", hidden: false, value: "", onclick: null, addEventListener() {}, querySelectorAll: () => [] });
  const ctx = { root: { querySelectorAll: () => [], querySelector: q => el(q.slice(1)) }, majors: [], document: {} }; ctx.$ = id => el(id);
  vm.createContext(ctx);
  vm.runInContext(src.slice(from, to).join("\n") + "\nrender(__r, __a);", Object.assign(ctx, { __r: result, __a: args }));
  return els.out.innerHTML.replace(/<details>[\s\S]*<\/details>/, "").replace(/<[^>]+>/g, " ").replace(/&amp;/g, "&").replace(/\s+/g, " ");
}
const UNITS = JSON.parse(readFileSync(new URL("../data/2026-27/catalogue-courses.json", import.meta.url), "utf8"));

let bad = 0;
for (const c of CASES) {
  const p = [];
  const R = await tool(c.args);
  if (!R || R.isError) { p.push(`tool error: ${R && R.content && R.content[0].text.slice(0, 120)}`); }
  else {
    const b = R.structuredContent, txt = R.content[0].text, form = formAboveFinePrint(R, { ...c.args, math_placement: c.args.math_placement });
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
server.kill();
console.log(`RESULT: ${bad ? `FAIL (${bad} of ${CASES.length})` : `PASS (${CASES.length} cases)`}`);
process.exit(bad ? 1 : 0);
