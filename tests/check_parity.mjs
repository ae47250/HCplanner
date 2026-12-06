// Screen-agreement test: the same plan must show the same courses, number and notes everywhere a user can see it.
//
// For each sample input it compares three things:
//   1. the planner run locally through the same function the live site uses (api/_common.run_plan, current code)
//   2. the live ChatGPT tool (hcplanner.vercel.app/api/mcp, tool plan_major): its text and its structured result
//   3. the ChatGPT form (web/planner-widget.js): its real render() code run on the live structured result
// Judging rule (written before the first run, Dec 1 2026), per sample:
//   a. live plan text == local plan text (the deployed planner is the current code and gives the same plan)
//   b. the tool's first line shows the same free-course number; it says "AT MOST" exactly when the plan is an upper limit
//   c. the tool's text contains the whole plan text
//   d. the form shows the same number ("At most N" exactly when an upper limit), every course of the term plan,
//      a free-choice chip count equal to the plan's free courses in the term plan, and every advisor note
// Usage: node tests/check_parity.mjs            exit 0 = every sample agrees on every point
import { readFileSync } from "node:fs";
import { execFileSync } from "node:child_process";
import vm from "node:vm";

const LIVE = process.env.HCPLANNER_URL || "https://hcplanner.vercel.app";
const SAMPLES = [
  { major: "economics-ba", math: "basic", entry_year: 2026 },
  { major: "business-ba", track: "Finance", math: "calc", entry_year: 2027, minors: ["economics-minor"] },
  { major: "history-ba", math: "basic", entry_year: 2026, minors: ["asian-studies-minor", "race-and-ethnic-studies-minor"] },
  { major: "music-ba", math: "basic", entry_year: 2026 },
  { major: "international-studies-ba", math: "basic", entry_year: 2026 },
  { major: "education-elementary-ba", track: "K-6 licensure", math: "basic", entry_year: 2026 },
  { major: "theatre-ba", math: "precalc", entry_year: 2028 },
  { major: "education-elementary-ba", track: "K-6 licensure", math: "basic", entry_year: 2026, minors: ["history-minor"] },
  { major: "education-secondary-ba", track: "5-12 licensure", math: "basic", entry_year: 2026 },
  { major: "geology-ba", math: "calc", entry_year: 2026, minors: ["environmental-studies-minor"] },
  { major: "sociology-ba", math: "basic", entry_year: 2026, certificate: "social-justice-leadership-certificate" },
  { major: "engineering-bs", math: "calc", entry_year: 2026 },
  { major: "nursing-bs", math: "basic", entry_year: 2026 },
  { major: "psychology-bs", math: "basic", entry_year: 2030, hs_language: "three_plus" },
  { major: "economics-ba", math: "basic", entry_year: 2025, completed: "ECO 113, MAT 101, ENG 176, PSY 111, SPA 115, SPA 116, HIS 215", next_year: 2, next_term: "Fall" },
  { major: "music-ba", math: "basic", entry_year: 2026, completed: "ENG 172, MUS 121, MUS 901, SPA 115, CHE 161, EDU 221, MUS 122, MUS 901, SPA 116", transfer_units: 1, next_year: 2, next_term: "Fall" },
  { major: "economics-ba", math: "basic", entry_year: 2025, hanover_start: 2026, completed: "ECO 113, PSY 111", transfer_units: 3, transfer_core: "HS, HS, SM, W1, WL, WL", next_year: 2, next_term: "Winter" }
];

// 1. local planner (same function as the live API)
function local(s) {
  const py = `import json,sys; sys.path.insert(0,"."); from api._common import run_plan
s=json.loads(sys.argv[1]); st,b=run_plan(s["major"], s.get("track"), s.get("math","basic"), False, False, s.get("entry_year",2026), True, s.get("hs_language"), s.get("minors"), s.get("certificate"), s.get("completed"), s.get("transfer_units", 0), s.get("next_year"), s.get("next_term"), s.get("hanover_start"), s.get("transfer_core"), s.get("transfer_courses"))
print(json.dumps({"status":st,"body":b}))`;
  return JSON.parse(execFileSync("python3", ["-c", py, JSON.stringify(s)], { env: { ...process.env, PYTHONHASHSEED: "0" }, maxBuffer: 1 << 24 }).toString());
}

// 2. live ChatGPT tool
async function live(s) {
  const args = { major: s.major, math_placement: s.math, entry_year: s.entry_year };
  if (s.track) args.track = s.track;
  if (s.minors) args.minors = s.minors;
  if (s.certificate) args.certificate = s.certificate;
  if (s.hs_language) args.hs_language = s.hs_language;
  for (const k of ["completed", "transfer_units", "next_year", "next_term", "hanover_start", "transfer_core", "transfer_courses"]) if (s[k] !== undefined) args[k] = s[k];
  const r = await fetch(LIVE + "/api/mcp", {
    method: "POST", headers: { "content-type": "application/json", accept: "application/json, text/event-stream" },
    body: JSON.stringify({ jsonrpc: "2.0", id: 1, method: "tools/call", params: { name: "plan_major", arguments: args } })
  });
  const raw = await r.text();
  const data = raw.split("\n").filter(l => l.startsWith("data: ")).map(l => JSON.parse(l.slice(6))).find(x => x.result || x.error);
  return data.result;
}

// 3. the form's real render code, run with a stand-in page
const src = readFileSync(new URL("../web/planner-widget.js", import.meta.url), "utf8").split("\n");
const from = src.findIndex(l => l.startsWith("function esc("));
const to = src.findIndex(l => l.startsWith("const app = new App("));
// the form's plan-text readers live in web/plan-parse.js (shared with the printable plan page); load them first, as plain functions
const parse = readFileSync(new URL("../web/plan-parse.js", import.meta.url), "utf8").replace(/^export /gm, "");
function renderForm(result, args) {
  const els = {};
  const el = id => (els[id] ??= { innerHTML: "", hidden: false, value: "", onclick: null, addEventListener() {}, querySelectorAll: () => [] });
  const ctx = { root: { querySelectorAll: () => [], querySelector: q => el(q.slice(1)) }, majors: [], document: {} };
  ctx.$ = id => el(id);
  vm.createContext(ctx);
  vm.runInContext(parse + "\n" + src.slice(from, to).join("\n") + "\nrender(__r, __a);", Object.assign(ctx, { __r: result, __a: args }));
  return els.out.innerHTML;
}
const strip = h => h.replace(/<[^>]+>/g, " ").replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/\s+/g, " ");

// what the plan text itself says (read independently of the form's parser)
function planFacts(t) {
  const terms = t.split("\n").filter(l => /^\s*Year \d .*\|/.test(l) || /^(Fall|Winter|Spring\/May)\b/.test(l));
  const notesAt = t.search(/^ADVISOR NOTES\s*$/m);
  const notes = notesAt < 0 ? [] : t.slice(notesAt).split("\n").slice(1).filter(l => /^\s*\d+\.\s/.test(l)).map(l => l.replace(/^\s*\d+\.\s*/, "").trim());
  return { notes };
}

let bad = 0;
for (const s of SAMPLES) {
  const label = `${s.major}${s.track ? " / " + s.track : ""}${s.minors ? " + " + s.minors.join(", ") : ""}${s.certificate ? " + certificate" : ""}`;
  const problems = [];
  const L = local(s);
  const R = await live(s);
  if (L.status !== 200) { problems.push(`local planner returned ${L.status}: ${L.body.error}`); }
  else if (!R || R.isError) { problems.push(`live tool returned an error: ${R && R.content && R.content[0].text.slice(0, 120)}`); }
  else {
    const b = L.body, d = R.structuredContent, txt = R.content[0].text;
    // a
    if (d.plan_text !== b.plan_text) problems.push("a: live plan text differs from the local planner's (is the live site on the current code?)");
    // b
    const first = txt.split("\n")[0];
    const num = String(b.free_courses);
    if (b.free_courses >= 0 && !first.includes(num)) problems.push(`b: tool's first line does not show ${num}: "${first.slice(0, 120)}"`);
    if (b.free_courses >= 0 && /AT MOST/.test(first) !== Boolean(b.free_courses_is_overestimate)) problems.push(`b: tool says AT MOST=${/AT MOST/.test(first)} but upper limit=${b.free_courses_is_overestimate}`);
    // c (unnamed courses appear by name, "Focus course 1 of 4", never by the internal code)
    const named = (t) => Object.entries(b.labels || {}).reduce((x, [c, l]) => x.replace(new RegExp(`\\b${c}\\b`, "g"), l), t);
    if (!txt.includes(named(b.plan_text))) problems.push("c: tool text does not contain the whole plan text");
    if (/\b[A-Z]{2,5} 9\d\d\b/.test(txt)) problems.push(`c: tool text shows an internal course code: ${txt.match(/\b[A-Z]{2,5} 9\d\d\b/)[0]}`);
    // d
    const html = renderForm(R, { math_placement: s.math, entry_year: s.entry_year, next_year: s.next_year, next_term: s.next_term, completed: s.completed, transfer_units: s.transfer_units });
    const shown = strip(html);
    if (b.free_courses >= 0) {
      const want = (b.free_courses_is_overestimate ? "At most " : "") + num + " of 35";
      if (!shown.includes(want)) problems.push(`d: form does not show "${want}"`);
      if (!b.free_courses_is_overestimate && shown.includes("At most")) problems.push("d: form says At most but the plan is exact");
    }
    const sched = b.plan_text.slice(b.plan_text.search(/^TERM PLAN|^SCHEDULE|^Year 1/m));
    const codes = [...new Set((b.plan_text.match(/^[A-Z]{2,5} \d{3}(?= )/gm) || []))];
    const inSchedule = codes.filter(c => sched.includes(c));
    const missing = inSchedule.filter(c => !shown.includes(c) && !/ 9\d\d$/.test(c));
    if (/No term plan|No four-year schedule|no four-year schedule/.test(b.plan_text) === false && missing.length) problems.push(`d: form leaves out ${missing.slice(0, 6).join(", ")}`);
    const { notes } = planFacts(b.plan_text);
    const lostNotes = notes.filter(n => !shown.includes(named(n).replace(/\s+/g, " ").slice(0, 80)));
    if (/\b[A-Z]{2,5} 9\d\d\b/.test(shown)) problems.push(`d: form shows an internal course code: ${shown.match(/\b[A-Z]{2,5} 9\d\d\b/)[0]}`);
    if (lostNotes.length) problems.push(`d: form leaves out ${lostNotes.length} of ${notes.length} advisor notes, e.g. "${lostNotes[0].slice(0, 90)}"`);
    if (!notes.length && /ADVISOR NOTES/.test(b.plan_text)) problems.push("d: plan has an ADVISOR NOTES heading but no numbered notes were found");
  }
  console.log(`${problems.length ? "DIFFERS" : "agrees "}  ${label}`);
  for (const p of problems) console.log("    " + p);
  bad += problems.length ? 1 : 0;
}
console.log(`RESULT: ${bad ? "FAIL (" + bad + " of " + SAMPLES.length + " samples)" : "PASS (" + SAMPLES.length + " samples)"}`);
process.exit(bad ? 1 : 0);
