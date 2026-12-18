// plan_ref (Dec 18 2026, owner decision): a chat change sends only what changes; the planner keeps every other choice, says what changed
// in its own words, and refuses a reference that was copied wrong or made before the planner was updated. Judging rule, written first:
//   A. the six AI mistakes ChatGPT injected: an omitted minor is kept; a changed math placement, start year or language and a removed
//      minor are each named in the change summary (an outdated reference can only be caught by the Guide: see the Guide's test);
//   B. five legitimate changes, and two moves in a row, give the same plan and free units as today's full-argument call;
//   C. after three changes, the first plan's reference with nothing else gives back exactly its choices and schedule;
//   D. form and chat changes in turn (form, chat, form, chat): each chat change starts from the plan on screen at that moment;
//   E. a reference with one character changed, cut short, or from an older planner is refused with its reason, no new reference, and
//      the form keeps the plan and the reference on screen; a failed chat move does the same;
//   F. a call without plan_ref works as before; reference lengths are printed for a simple, a medium and a complicated plan.
// Usage: node tests/check_plan_ref.mjs     (needs Python with the planner's packages; starts a local copy of the API)
import { readFileSync } from "node:fs";
import { spawn } from "node:child_process";
import { inflateRawSync, deflateRawSync } from "node:zlib";
import { createHash } from "node:crypto";
import vm from "node:vm";
import { renderPlan } from "../web/plan-view.js";

const PORT = 8765 + Math.floor(Math.random() * 1000);
const server = spawn(process.env.PYTHON || "python3", ["-c", `
import sys; sys.path.insert(0, "api")
from http.server import ThreadingHTTPServer
import plan, majors, requirements, catalogue
class R(plan.handler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path.startswith("/api/requirements"): return requirements.handler.do_GET(self)
        if self.path.startswith("/api/catalogue"): return catalogue.handler.do_GET(self)
        return majors.handler.do_GET(self) if self.path.startswith("/api/majors") else plan.handler.do_GET(self)
ThreadingHTTPServer(("127.0.0.1", ${PORT}), R).serve_forever()`], { env: { ...process.env, PYTHONHASHSEED: "0" }, stdio: "ignore" });
for (let i = 0; i < 50; i++) { try { await fetch(`http://127.0.0.1:${PORT}/api/majors`); break; } catch { await new Promise(r => setTimeout(r, 200)); } }
const { POST } = await import("../app/api/mcp/route.js");
async function rpc(method, params) {
  const req = new Request(`http://127.0.0.1:${PORT}/api/mcp`, { method: "POST", headers: { "content-type": "application/json", accept: "application/json, text/event-stream" },
    body: JSON.stringify({ jsonrpc: "2.0", id: 1, method, params }) });
  const raw = await (await POST(req)).text();
  const data = raw.split("\n").filter(l => l.startsWith("data: ")).map(l => JSON.parse(l.slice(6))).find(x => x.result || x.error) || JSON.parse(raw);
  return data.result || { isError: true, content: [{ type: "text", text: JSON.stringify(data.error) }] };
}
const tool = args => rpc("tools/call", { name: "plan_major", arguments: args });
const said = r => r.content?.[0]?.text || "", sc = r => r.structuredContent || {}, ref = r => sc(r).plan_ref;
const open = p => JSON.parse(inflateRawSync(Buffer.from(p.split(".")[0], "base64url")));
const sameSet = (a, b) => JSON.stringify([...a].sort()) === JSON.stringify([...b].sort());
let bad = 0;
const check = (ok, what) => { console.log(`${ok ? "PASS" : "FAIL"}  ${what}`); if (!ok) bad++; };

try {
  // A: Economics with the Business and Psychology minors, Spanish; the student asks for French.
  const base = { major: "economics-ba", math_placement: "precalc", entry_year: 2026, language: "SPA", minors: ["business-minor", "psychology-minor"], hanover_start_term: "Fall" };
  const P = await tool(base), R = ref(P);
  check(!P.isError && R && !sc(P).change_summary, "A: the first plan has a plan_ref and no change summary");
  const A = [
    ["1 omitted minor (the chat sends only the language)", { language: "FRE" }, r => sameSet(sc(r).minors, base.minors) && said(r).startsWith("Changed from the plan before: Language Spanish → French.")],
    ["2 math changed by mistake", { language: "FRE", math_placement: "calc" }, r => sc(r).change_summary.includes("Math placement precalculus → calculus.")],
    ["3 start year changed by mistake", { language: "FRE", entry_year: 2027 }, r => sc(r).change_summary.includes("Start Fall 2026 → Fall 2027.")],
    ["5 wrong language", { language: "GER" }, r => sc(r).change_summary.includes("Language Spanish → German.")],
    ["6 minor removed by mistake", { language: "FRE", minors: ["business-minor"] }, r => sc(r).change_summary.includes("Removed: Psychology minor.")],
  ];
  for (const [name, change, ok] of A) {
    const r = await tool({ plan_ref: R, ...change });
    check(!r.isError && ok(r) && ref(r) && said(r).startsWith(sc(r).change_summary), `A${name}: ${sc(r).change_summary || said(r).slice(0, 200)}`);
  }
  // A4 at the planner: an older reference is a valid reference, so only the summary shows what it holds (the Guide enforces the plan on screen)
  const P1 = await tool({ ...base, minors: ["business-minor"] }), old = await tool({ plan_ref: ref(P1), language: "FRE" });
  check(!old.isError && !sc(old).minors.includes("psychology-minor"), `A4 outdated reference at the planner alone: not caught here, summary "${sc(old).change_summary}"`);

  // B: legitimate changes give the same plan and free units as today's full-argument call
  const simple = { major: "economics-ba", math_placement: "precalc", entry_year: 2026, language: "SPA", hanover_start_term: "Fall" };
  const S = await tool(simple), SB = await tool({ ...simple, minors: ["business-minor"] });
  const B = [
    ["1 Spanish to French", S, { language: "FRE" }, { ...simple, language: "FRE", current_schedule: sc(S).current_schedule }, "Language Spanish → French."],
    ["2 add the Business minor", S, { minors: ["business-minor"] }, { ...simple, minors: ["business-minor"] }, "Added: Business minor."],
    ["3 remove the Business minor", SB, { minors: [] }, simple, "Removed: Business minor."],
    ["4 precalculus to calculus", S, { math_placement: "calc" }, { ...simple, math_placement: "calc" }, "Math placement precalculus → calculus."],
    ["5 move MAT 113 to Year 1 Winter", S, { move_course: "MAT 113", move_term: "1:Winter" }, { ...simple, edits: [{ move_course: "MAT 113", move_term: "1:Winter" }], current_schedule: sc(S).current_schedule }, "Moved: MAT 113 to Year 1 Winter."],
  ];
  for (const [name, from, change, full, words] of B) {
    const [viaRef, today] = await Promise.all([tool({ plan_ref: ref(from), ...change }), tool(full)]);
    check(!viaRef.isError && !today.isError && sc(viaRef).free_courses === sc(today).free_courses && JSON.stringify(sc(viaRef).current_schedule) === JSON.stringify(sc(today).current_schedule) && sc(viaRef).change_summary.includes(words),
      `B${name}: ${sc(viaRef).free_courses} free units by reference, ${sc(today).free_courses} by full arguments; "${sc(viaRef).change_summary}"`);
  }
  const m1 = await tool({ plan_ref: ref(S), move_course: "MAT 113", move_term: "1:Winter" }), m2 = await tool({ plan_ref: ref(m1), move_course: "ECO 213", move_term: "3:Fall" });
  const t = (r, c) => sc(r).current_schedule.find(x => x.startsWith(c + "@"));
  check(!m2.isError && sc(m2).arguments.edits.length === 2 && t(m2, "MAT 113") === "MAT 113@1:Winter" && t(m2, "ECO 213") === "ECO 213@3:Fall" && sc(m2).change_summary.includes("Moved: ECO 213 to Year 3 Fall.") && !sc(m2).change_summary.includes("MAT 113"),
    `B6 two moves in a row, both kept: ${t(m2, "MAT 113")}, ${t(m2, "ECO 213")}; "${sc(m2).change_summary}"`);
  const again = await tool({ plan_ref: ref(m2), move_course: "ECO 213", move_term: "2:Fall" });
  check(!again.isError && sc(again).arguments.edits.length === 2 && t(again, "ECO 213") === "ECO 213@2:Fall", "B6b moving the same course again replaces its earlier move");

  // C: restoration after three consecutive changes
  const c1 = await tool({ plan_ref: ref(S), language: "FRE" }), c2 = await tool({ plan_ref: ref(c1), minors: ["business-minor"] }), c3 = await tool({ plan_ref: ref(c2), move_course: "ECO 213", move_term: "3:Fall" });
  const back = await tool({ plan_ref: ref(S) });
  check(!c3.isError && !back.isError && JSON.stringify(open(ref(back)).a) === JSON.stringify(open(ref(S)).a) && JSON.stringify(sc(back).current_schedule) === JSON.stringify(sc(S).current_schedule) && sc(back).free_courses === sc(S).free_courses,
    `C restoration: the first plan's reference gives back its choices and schedule after three changes ("${sc(back).change_summary}")`);

  // E: corrupted, cut short and outdated references are refused with their reason and no new reference
  const one = R.slice(0, 40) + (R[40] === "A" ? "B" : "A") + R.slice(41), cut = R.slice(0, R.length - 30);
  for (const [name, r, want] of [["one character changed", one, "could not be read"], ["cut short", cut, "could not be read"], ["checksum missing", R.split(".")[0], "could not be read"], ["not a reference", "plan-2", "could not be read"]]) {
    const x = await tool({ plan_ref: r, language: "FRE" });
    check(x.isError && said(x).includes(want) && said(x).includes("Ask again; the plan on screen has not changed.") && !ref(x), `E ${name}: refused, "${said(x)}"`);
  }
  const seal = o => { const b = deflateRawSync(JSON.stringify(o)).toString("base64url"); return b + "." + createHash("sha256").update(b).digest("hex").slice(0, 10); };
  for (const [name, v] of [["older form version", open(R).v.replace(/planner-v\d+/, "planner-v64")], ["older planning data", open(R).v.replace(/:.*/, ":00000000")]]) {
    const x = await tool({ plan_ref: seal({ ...open(R), v }), language: "FRE" });
    check(x.isError && said(x) === "This plan was made before the planner was updated. Make the plan again from the form." && !ref(x), `E ${name}: refused with the update reason`);
  }
  const fail = await tool({ plan_ref: R, move_course: "ECO 461", move_term: "1:Fall" });
  check(fail.isError && !ref(fail) && !sc(fail).change_summary, `E failed chat move: refused with no new reference, "${said(fail).slice(0, 120)}"`);

  // F: no plan_ref works as before; the reference lengths
  check(!S.isError && !said(S).startsWith("Changed") && sc(S).arguments.major === "economics-ba", "F a full-argument call without plan_ref plans as before");
  const medium = await tool({ plan_ref: ref(await tool({ plan_ref: ref(await tool({ ...simple, language: "FRE", minors: ["business-minor", "psychology-minor"] })), move_course: "MAT 113", move_term: "1:Winter" })), move_course: "ECO 213", move_term: "3:Fall" });
  const hard0 = await tool({ major: "economics-ba", major2: "history-ba", math_placement: "calc", entry_year: 2025, hanover_start: 2026, hanover_start_term: "Fall", next_year: 2, next_term: "Fall", study_abroad_term: "3:Winter", transfer_units: 2, transfer_core: "HS, SM",
    completed: "ECO 113, ECO 114, MAT 121, HIS 172, ENG 172, SPA 115, SPA 116, PSY 111, THS 173, PHI 165, AST 166, KIP 186", transfer_courses: "ECO 113, ECO 114, MAT 121" });
  const hard = hard0.isError ? hard0 : await tool({ plan_ref: ref(hard0), move_course: sc(hard0).current_schedule.find(x => x.startsWith("ECO 213@"))?.split("@")[0] || "ECO 213", move_term: "3:Fall" });
  check(!medium.isError && !hard0.isError, `F reference lengths: simple ${R && ref(S).length}, medium (two minors, French, two moves) ${ref(medium)?.length}, complicated (transfer, double major, 12 completed, study abroad, a move) ${ref(hard)?.length ?? ref(hard0)?.length} characters${hard.isError ? ` (the move was refused: ${said(hard).slice(0, 80)})` : ""}`);

  // D and E in the form: form, chat, form, chat; a refused chat change keeps the plan and the reference on screen
  const src = readFileSync(new URL("../web/planner-widget.js", import.meta.url), "utf8").split("\n");
  const els = {}, el = id => (els[id] ??= { innerHTML: "", hidden: false, value: "", checked: false, textContent: "", classList: { add() {}, remove() {} }, addEventListener() {}, querySelectorAll: () => [] });
  const messages = [], calls = [], buttons = [{ dataset: { option: "0" } }, { dataset: { option: "1" } }];
  const application = { callServerTool: async r => { calls.push(r); return rpc("tools/call", r); }, updateModelContext: async m => { messages.push(m.content.map(c => c.text).join("\n")); }, connect: async () => {} };
  const ctx = { document: {}, renderPlan, App: class { constructor() { return application; } }, root: { querySelector: q => el(q.startsWith("#") ? q.slice(1) : q), querySelectorAll: q => q === "[data-option]" ? buttons : [] } };
  ctx.$ = el; vm.createContext(ctx);
  vm.runInContext(src.slice(src.findIndex(l => l.startsWith("let majors ="))).join("\n"), ctx);
  const onScreen = () => (messages.at(-1).match(/^plan_ref: (\S+)$/m) || [])[1], shown = () => vm.runInContext("options[chosen]", ctx);
  const chat = async change => { const r = await tool({ plan_ref: onScreen(), ...change }); application.ontoolinput({ arguments: { plan_ref: onScreen(), ...change } }); await application.ontoolresult(r); return r; };
  const card = { dataset: { course: "" }, classList: { toggle() {}, remove() {} }, setAttribute() {} }, destination = { dataset: { target: "" } };
  const plan = el(".plan.editable"); plan.classList = { add() {}, remove() {} }; plan.querySelector = () => null;
  plan.querySelectorAll = q => q === "[data-course]" ? [card] : q === "button.drop-target" ? [destination] : [];
  const formMove = async (code, term) => {
    card.dataset.course = code; destination.dataset.target = term; vm.runInContext("render();", ctx);
    const n = messages.length; card.onclick(); destination.onclick();
    for (let i = 0; i < 600 && messages.length === n; i++) await new Promise(r => setTimeout(r, 100));
    await new Promise(r => setImmediate(r));
  };
  application.ontoolinput({ arguments: simple }); await application.ontoolresult(S);
  check(onScreen() === ref(S) && !messages.at(-1).includes("plan_major arguments") && !messages.at(-1).includes("current_schedule:"), "D the form's context gives the plan_ref on screen, not the arguments");
  await formMove("MAT 113", "1:Winter");
  check(onScreen() === shown().plan_ref && open(onScreen()).a.edits.length === 1, "D1 form move: the context carries the new plan's reference");
  const d2 = await chat({ language: "FRE" });
  check(!d2.isError && sc(d2).arguments.edits.some(e => e.move_course === "MAT 113") && onScreen() === ref(d2) && els.out.innerHTML.includes("Changed from the plan before: Language Spanish → French."), "D2 chat change starts from the form's move and its summary is on the card");
  await formMove("ECO 213", "3:Fall");
  check(open(onScreen()).a.language === "FRE" && open(onScreen()).a.edits.length === 2 && calls.at(-1).arguments.language === "FRE", "D3 form move after the chat change keeps French and both moves");
  const d4 = await chat({ minors: ["business-minor"] });
  check(!d4.isError && sc(d4).arguments.language === "FRE" && sc(d4).arguments.edits.length === 2 && onScreen() === ref(d4), `D4 chat change starts from the form's second move: "${sc(d4).change_summary || said(d4).slice(0, 300)}"`);
  await buttons[1].onclick();
  check(onScreen() === shown().plan_ref && open(onScreen()).a.strategy === "explore", "D5 choosing Explore puts Explore's own reference in the context");
  await buttons[0].onclick();
  const before = onScreen(), beforePlan = shown(), n = messages.length;
  application.ontoolinput({ arguments: { plan_ref: one, language: "GER" } }); await application.ontoolresult(await tool({ plan_ref: one, language: "GER" }));
  check(shown() === beforePlan && messages.length === n && onScreen() === before && !els.moveError.hidden && els.moveError.textContent.includes("could not be read"), "E the form keeps the plan and reference after a refused reference, and shows the reason");
  application.ontoolinput({ arguments: { plan_ref: before, move_course: "ECO 461", move_term: "1:Fall" } }); await application.ontoolresult(await tool({ plan_ref: before, move_course: "ECO 461", move_term: "1:Fall" }));
  check(shown() === beforePlan && onScreen() === before && !els.moveError.hidden, "E the form keeps the plan and reference after a failed chat move");
} catch (e) { console.log("FAIL  plan_ref:", e.stack); bad++; }
server.kill();
console.log(bad ? `${bad} FAILED` : "ALL PASS");
process.exit(bad ? 1 : 0);
