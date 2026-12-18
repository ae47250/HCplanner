import { createMcpHandler } from "mcp-handler";
import { z } from "zod";
import { checkRateLimit } from "@vercel/firewall";
import { createHash } from "node:crypto";
import { deflateRawSync, inflateRawSync } from "node:zlib";
import { WIDGET_HTML } from "./widget-html.js";

const FORM_URI = "ui://hcplanner/planner-v65.html";
const FORM_MIME = "text/html;profile=mcp-app";

export const runtime = "nodejs";
export const maxDuration = 60;

function text(message, data, isError = false) {
  return { content: [{ type: "text", text: message }], structuredContent: data, isError };
}

// Program names as the student said them ("Psychology (BS)", "Nursing minor", "economics-ba") turned into ids by the planner's one
// matching rule (api/_common.py resolve_program, served by /api/majors?resolve=). ids: the matched ids; errors: each reason as given.
async function resolveNames(origin, args) {
  const isId = x => /^[a-z0-9-]+-(ba|bs|minor)$/.test(x);  // the form sends ids; the planner checks those itself
  const ask = Object.fromEntries(["major", "major2", "minors", "keep_open"].filter(k => Array.isArray(args[k]) ? args[k].length && !args[k].every(isId) && (k !== "keep_open" || args[k].length <= 3) : args[k] && !isId(args[k])).map(k => [k, args[k]]));
  const out = { ids: Object.fromEntries(["major", "major2", "minors", "keep_open"].filter(k => args[k] && !(k in ask)).map(k => [k, args[k]])), errors: [], choices: {} };
  if (!Object.keys(ask).length) return out;
  const { ok, body } = await getJson(origin, "/api/majors?" + new URLSearchParams({ resolve: JSON.stringify(ask) }));
  if (!ok) { out.errors.push(body.error); return out; }
  for (const [k, r] of Object.entries(body.resolved)) {
    const rs = Array.isArray(r) ? r : [r];
    rs.filter(x => x.error).forEach(x => { out.errors.push(x.error); out.choices[k] = x.choices; });
    out.ids[k] = Array.isArray(r) ? rs.filter(x => x.id).map(x => x.id) : r.id || "";
  }
  return out;
}

// Match what the model passed ("finance", "Finance concentration", "the finance track") to one track name, or "" if not exactly one.
function matchTrack(tracks, raw, majorName = "") {
  if (!raw || !tracks || !tracks.length) return "";
  const norm = x => String(x).toLowerCase().replace(/\(.*?\)/g, " ").replace(/[^a-z0-9&]+/g, " ").replace(/\b(the|track|concentration|emphasis|option|version)\b/g, " ").trim().replace(/\s+/g, " ");
  // drop the major's own name ("Business finance" -> "finance"; "business" alone names no concentration)
  const majorWords = new Set(norm(majorName).replace(/\b(ba|bs)\b/g, " ").split(" ").filter(Boolean));
  const q = norm(raw).split(" ").filter(w => !majorWords.has(w)).join(" ");
  if (!q) return "";
  // the "no concentration" version is chosen only when the student said so ("none", "no track", "general")
  const plain = tracks.filter(t => /\bno track\b/i.test(t));
  if (/^(no|none|general|no concentration|without one)$/.test(q)) return plain.length === 1 ? plain[0] : "";
  tracks = tracks.filter(t => !plain.includes(t));
  const same = tracks.filter(t => norm(t) === q);
  if (same.length === 1) return same[0];
  const part = tracks.filter(t => norm(t).includes(q) || q.includes(norm(t)));
  return part.length === 1 ? part[0] : "";
}

// The chat may send a value as the student said it ("Calculus", "French", "Winter", "2026"): turn it into the planner's id.
// Anything else goes to the planner unchanged, which refuses it with a plain reason.
const IDS = {
  math_placement: { basic: "basic", "not taken": "basic", "not sure": "basic", precalc: "precalc", precalculus: "precalc", calc: "calc", calculus: "calc" },
  language: { fre: "FRE", french: "FRE", ger: "GER", german: "GER", spa: "SPA", spanish: "SPA", lat: "LAT", latin: "LAT", gre: "GRE", greek: "GRE" },
  strategy: { balanced: "balanced", explore: "explore", "explore the major": "explore", early: "early", "one year early": "early" },
  study_abroad_term: { "3:fall": "3:Fall", "3:winter": "3:Winter", fall: "3:Fall", winter: "3:Winter", "year 3 fall": "3:Fall", "year 3 winter": "3:Winter" },
  hs_language: { none: "none", some: "some", three_plus: "three_plus" },
  hanover_start_term: { fall: "Fall", winter: "Winter" }
};
const NUMBERS = ["entry_year", "transfer_units", "next_year", "hanover_start", "language_year"];
function asPlanner(args) {
  const out = { ...args };
  for (const [k, map] of Object.entries(IDS)) if (typeof out[k] === "string") out[k] = map[out[k].trim().toLowerCase()] ?? out[k];
  for (const k of NUMBERS) if (typeof out[k] === "string" && out[k].trim() !== "" && !isNaN(Number(out[k]))) out[k] = Number(out[k]);
  return out;
}
const number = () => z.union([z.number(), z.string()]);
// plan_ref: the student's own form choices, the moves so far, the schedule on screen and the names the change summary needs, so a chat
// change sends only what changes. Compressed, not encrypted: it holds nothing beyond the student's own choices and is not confidential.
// The 10-character checksum detects copying errors (a changed or missing character), not tampering; every plan made from it is planned
// and checked again by the planner and the independent checker. The version is the form version plus the planning-data fingerprint.
const REF_KEYS = ["major", "track", "major2", "track2", "minors", "certificate", "keep_open", "math_placement", "entry_year", "hanover_start", "hanover_start_term", "completed", "transfer_units", "transfer_courses", "transfer_core", "next_year", "next_term", "hs_language", "language", "language_year", "study_abroad_term", "early_graduation", "strategy", "major_knowledge_overlap", "half_at_hanover", "edits"];
const REF_VERSION = FORM_URI.match(/planner-v\d+/)[0], UNREADABLE = "This plan reference could not be read (it may have been copied incompletely). Ask again; the plan on screen has not changed.", OUTDATED = "This plan was made before the planner was updated. Make the plan again from the form.";
const checksum = b => createHash("sha256").update(b).digest("hex").slice(0, 10);
function sealRef(args, p, data) {
  const a = Object.fromEntries(REF_KEYS.filter(k => ![undefined, null, "", false].includes(args[k]) && !(Array.isArray(args[k]) && !args[k].length) || k === "major_knowledge_overlap" && args[k] === false).map(k => [k, args[k]]));
  const b = deflateRawSync(JSON.stringify({ v: `${REF_VERSION}:${data}`, a, s: p.current_schedule, n: [p.name, p.major2_name, p.minor_names, p.certificate_name, p.language, p.free_courses] })).toString("base64url");
  return b + "." + checksum(b);
}
function openRef(ref) { const [b, c] = String(ref).split("."); try { return c === checksum(b) ? JSON.parse(inflateRawSync(Buffer.from(b, "base64url"))) : null; } catch { return null; } }
// with a plan_ref the three required answers may come from it, and null removes a choice
const nullable = s => s.extend(Object.fromEntries(["major", "math_placement", "entry_year", "track", "major2", "track2", "minors", "certificate", "keep_open", "completed", "transfer_units", "transfer_courses", "transfer_core", "next_year", "next_term", "hs_language", "language", "language_year", "study_abroad_term", "hanover_start"].map((k, i) => [k, (i < 3 ? s.shape[k].optional() : s.shape[k]).nullable()])));
// The change summary is written here, from the two sets of choices, so the chat never has to say what changed in its own words.
const SAY = { math_placement: { basic: "basic (not taken)", precalc: "precalculus", calc: "calculus" }, hs_language: { none: "0-1 years", some: "2 years", three_plus: "3 or more years" }, language: { FRE: "French", GER: "German", SPA: "Spanish", LAT: "Latin", GRE: "Greek" }, strategy: { balanced: "Balanced", explore: "Explore the major", early: "One year early" } };
function changeSummary(ref, a, p) {
  const o = ref.a, [name, major2, minors, cert, lang, free] = ref.n, out = [], added = [], removed = [], moved = [];
  const say = (label, x, y) => { if ((x ?? "none") !== (y ?? "none")) out.push(`${label} ${x ?? "none"} → ${y ?? "none"}.`); };
  const both = (x, y, show) => { added.push(...y.filter(v => !x.includes(v)).map(show)); removed.push(...x.filter(v => !y.includes(v)).map(show)); };
  const codes = v => String(v || "").toUpperCase().split(",").map(c => c.trim()).filter(Boolean), id = x => x.replace(/-(ba|bs)$/, m => ` (${m.slice(1).toUpperCase()})`).replace(/-minor$/, " minor").replace(/-/g, " ").replace(/^./, c => c.toUpperCase());
  const term = (y, t) => `Year ${y || 1} ${t || "Fall"}`, abroad = t => t ? `Year ${t.replace(":", " ")}` : null;
  say("Major", name, p.name); say("Concentration", o.track, a.track);
  if (major2 && p.major2_name && major2 !== p.major2_name) say("Second major", major2, p.major2_name); else both([major2].filter(Boolean), [p.major2_name].filter(Boolean), n => n + " second major");
  say("Second-major concentration", o.track2, a.track2); both(minors || [], p.minor_names || [], n => n + " minor"); both([cert].filter(Boolean), [p.certificate_name].filter(Boolean), n => n);
  both(o.keep_open || [], a.keep_open || [], n => `keeping ${id(n)} open`); say("Start", `Fall ${o.entry_year}`, `Fall ${a.entry_year}`);
  for (const k of ["math_placement", "hs_language"]) say(k === "hs_language" ? "High-school language" : "Math placement", SAY[k][o[k]] ?? o[k], SAY[k][a[k]] ?? a[k]);
  say("Language", SAY.language[lang] ?? lang, SAY.language[p.language] ?? p.language); say("Beginning language in", `Year ${o.language_year || 1}`, `Year ${a.language_year || 1}`);
  both(codes(o.completed), codes(a.completed), c => `${c} completed`); say("Other accepted credit", `${o.transfer_units || 0} units`, `${a.transfer_units || 0} units`);
  say("Transfer Core areas", o.transfer_core, a.transfer_core); both(codes(o.transfer_courses), codes(a.transfer_courses), c => `${c} taken at another college`);
  if (o.hanover_start || a.hanover_start) say("First Hanover term", `${o.hanover_start_term || "Fall"} ${o.hanover_start || o.entry_year}`, `${a.hanover_start_term || "Fall"} ${a.hanover_start || a.entry_year}`);
  say("Planning from", term(o.next_year, o.next_term), term(a.next_year, a.next_term)); say("Study abroad", abroad(o.study_abroad_term), abroad(a.study_abroad_term));
  both(o.early_graduation ? ["the one-year-early comparison"] : [], a.early_graduation ? ["the one-year-early comparison"] : [], n => n); say("Plan", SAY.strategy[o.strategy || "balanced"], SAY.strategy[a.strategy || "balanced"]);
  say("Major courses may also count for the Core:", o.major_knowledge_overlap === false ? "no" : "yes", a.major_knowledge_overlap === false ? "no" : "yes");
  both(o.half_at_hanover ? ["the Hanover courses for the half-at-Hanover rule"] : [], a.half_at_hanover ? ["the Hanover courses for the half-at-Hanover rule"] : [], n => n);
  const key = e => JSON.stringify([e.move_course, e.move_term, e.replace_course, e.with_course]), before = (o.edits || []).map(key), now = (a.edits || []).map(key);
  for (const e of a.edits || []) if (!before.includes(key(e))) e.move_course ? moved.push(`${e.move_course} to ${term(...e.move_term.split(":"))}`) : !(p.change_text || "").includes(" replaces ") && out.push(`Swapped: ${e.replace_course} for ${e.with_course}.`);
  for (const e of o.edits || []) if (!now.includes(key(e)) && !(a.edits || []).some(x => (x.move_course || x.replace_course) === (e.move_course || e.replace_course))) removed.push(e.move_course ? `the move of ${e.move_course}` : `the swap of ${e.replace_course} for ${e.with_course}`);
  if (moved.length) out.push(`Moved: ${moved.join(", ")}.`); if (added.length) out.push(`Added: ${added.join(", ")}.`); if (removed.length) out.push(`Removed: ${removed.join(", ")}.`);
  const freeTxt = free !== p.free_courses && !/\(-?[\d.]+ → /.test(p.change_text || "") ? ` Free classes: ${free} → ${p.free_courses}.` : "";
  return (out.length ? "Changed from the plan before: " + out.join(" ") : "No choices changed.") + freeTxt;
}
const RANKINGS = new Map();  // finished compare_programs answers, kept for 30 minutes while this server instance runs

async function getJson(origin, path, init) {
  const response = await fetch(origin + path, init);
  const body = await response.json().catch(() => ({ error: "The planner returned an unreadable answer. Try again in a minute." }));
  if (!response.ok && typeof body.error !== "string") body.error = typeof body.error?.message === "string" ? body.error.message : "The planner couldn't finish this request and didn't say why. Try again in a minute.";
  return { ok: response.ok, body };
}

const INSTRUCTIONS = `You are HCplanner, for Hanover College students. Only HCplanner's tools make a plan. Never write a plan, schedule, course list, term-by-term layout or PDF yourself, and never call your own work an HCplanner result. The available outputs are the on-screen plan and its Open print / PDF view: the student uses the browser to print or save that view as PDF. There is no PDF attachment, direct PDF download or Excel export. Never offer to prepare a separate PDF or spreadsheet. HCplanner plans one major (with its concentration), an optional second major when both are Bachelor of Arts majors, up to two minors, the optional Social Justice Leadership certificate, and the Hanover Core. It can list the courses that count for each Core area, with their terms, and give any course's catalogue description, who teaches or taught it, and when its 2026-27 sections meet. It can also plan for a student who has already started: the courses they have completed or are taking (AP, dual or transfer credit counts only when it is entered as the Hanover course it was accepted as), other accepted credit as a number of units, and the next term to plan. For a transfer student it also takes the academic year and Fall or Winter term they first enrolled at Hanover, the Core areas their transfer credit was accepted for, and which completed courses were taken elsewhere (it then checks that half of the major is taken at Hanover). It does not plan a second major with a Bachelor of Science major (the catalogue bars it on one page; the Registrar has not confirmed), decide which AP or transfer credit Hanover accepts, or registration. For 2026-27 it uses the Registrar's final schedule: courses only in the terms they run, one section each with no two classes at the same time, and the lab that goes with a lab course; for later years no schedule is published, so terms are estimates from the last two years and times are not checked. If asked, say plainly "HCplanner can't do that yet" and suggest the advisor.
How to work:
1. Call plan_major only when the student stated the major, start year and math placement in their own words. Never assume Fall 2026 or basic. A student who says they have not taken the math placement test, or are not sure, has stated basic. Get major and minor ids from list_majors first. Call plan_major once (balanced, unless the student asked for Explore or the One Year Early plan); the card shows both options.
2. If any of the three is missing and a plan is needed, call open_planner with what they gave, so they finish in the form (for a choice between alternatives, follow rule 6 instead). First answer whatever needs no plan (a rule, a requirement, whether something is possible) from get_requirements or search_catalogue. A question about finishing in three years is answered by rule 9 in the chat, not by sending the student to the form. Also use open_planner if the student asks for the form.
3. For a change by chat (move or replace a course, another plan, a different major or minor, the One Year Early plan as strategy "early", or a side-by-side one-year-early comparison as early_graduation), call plan_major with the plan_ref of the plan on screen, copied exactly from the form's latest message, and only the arguments that change (a move: move_course and move_term; a swap: replace_course and with_course; another plan: avoid_schedules []; a minor removed: minors without it). Never retype the other choices: the planner keeps them, the earlier moves and the schedule on screen. Use an earlier plan's plan_ref only when the student asks to go back to or compare with an earlier plan. Give the result's change summary as the planner gives it. After a change, report only what the form's latest message says is on screen. To keep a course where it is while making other changes, send it as a move to the term it is in now.
4. Never write a plan, schedule or course list yourself. Answer only from the tool results and the form's messages. For requirement questions, call get_requirements and answer from it with the catalogue page, never from memory. Never suggest or plan a minor marked not with the student's major; suggest programs only from tool results, never from memory. For a course the student names, call course_info first; if it has no record, say HCplanner has no record of it in the 2026-27 catalogue and ask the student to check the code. Report a department ruling (course_info's "Department ruling" lines) as a department ruling, separate from the catalogue text.
5. Say the plan is a suggestion to confirm with an advisor and the Registrar. If the card says "At most", the real number is lower.
6. When the student is choosing between alternatives (major A or B, minor A or B, with or without a second major), never put the alternatives into one call or onto the form together. Ask once for anything from rule 1 that is missing, then call plan_major once per alternative and compare the free-course counts, with the notes each result gives. For every minor or every second major at once ("which minor adds the fewest courses?"), call compare_programs once instead and give its answer as it stands, including any note that it is not complete. To compare switching to every other major ("should I switch from Economics?"), call compare_programs with rank majors.
7. Give the planner's numbers and notes, never a pick of your own. If asked which option is best, give each option's free-course count, say the count leaves out interest, career and graduate-school plans, and ask what matters most to the student.
8. After a change, say what changed from the plan before, from the result's change summary and change text, not only the new total.
9. For any question about Hanover rules or policies that no other tool covers (pass/fail, withdrawing, repeating a course, course load and overloads, fees, study abroad, grades), call search_catalogue. If its best passage does not clearly answer the question, call read_catalogue_page for the page of the most likely heading, with both pages of a "pp." citation (e.g. 183-184), and the next page if the rule continues there. A passage that does not mention what was asked does not answer it: read its page with read_catalogue_page. Never say nothing bars something because no rule against it was found. Answer only from what you read, quoting the PDF page. If nothing read answers it, say the catalogue does not answer it and point the student to the Registrar's Office. For a question about the student's own case (will my AP or transfer credit count, am I on probation), give the general rule if one is found, then say plainly that the Registrar or the advisor decides it from the student's record. For the student's own early-graduation question (can I graduate in three years), once rule 1's three details are given, call plan_major with strategy "early" (the One Year Early plan, which is then shown on screen), give its answer as it stands and say the Registrar confirms it; otherwise give the catalogue rule (35 units, p.7) and ask for them. When the student says they have no AP, transfer or other accepted credit, also say that 35 units in three years from Hanover courses alone needs the most load the catalogue allows with the advisor's approval in nearly every term (5.25 units in Fall and in Winter and 1.25 in May, at most 35.25 units in three years; catalogue p.14), that more than 4.50 units in a Fall or 5.50 across a Winter and its May costs extra tuition (p.14; fees p.208), and that it usually also needs summer or other accepted credit; never call it impossible and never give a three-year unit number of your own, because what fits depends on the program and only the plan shows it.
10. Pass half_at_hanover only after the student asks to add the Hanover course or courses they need for the rule that half of each major's and minor's courses are taken at Hanover. When a plan says more courses must be taken at Hanover, tell the student and ask whether to add them. When a plan was made with half_at_hanover, start the reply with the courses added at the student's request and how many classes of their own choice that used, as the result's first sentence gives them; never call that plan "no blockers" without saying so.
11. keep_open: the planner keeps at most three programs open; if the student names more, say so and ask which three, even before a plan exists. keep_open favors shared courses for up to three alternatives; it does not guarantee a switch. Explore lightens major and minor work through sophomore Winter (the declaration deadline). strategy "early" shows the One Year Early plan itself; early_graduation only adds the side-by-side one-year-early comparison, which does not include the student's moves or edits. A timeout means the answer is unknown: say so and offer to try again.
Plain words, short sentences; students are 18-22.`;

async function handle(request) {
  // Rate limit: active only once a rule with this id exists in the Vercel dashboard (Firewall > Rules). Until then requests pass.
  try {
    const { rateLimited } = await checkRateLimit("hcplanner-mcp", { request, timeout: 2000 });
    if (rateLimited) return Response.json({ error: "Too many planning requests. Try again shortly." }, { status: 429 });
  } catch { /* no rule configured yet: allow */ }
  // MCP 2026-07-28: ChatGPT asks server/discover first; answer it so ChatGPT receives the instructions.
  try {
    if (request.method === "POST") {
      const d = await request.clone().json();
      if (d && !Array.isArray(d) && d.method === "server/discover") {
        return Response.json({ jsonrpc: "2.0", id: d.id, result: {
          supportedVersions: ["2026-07-28"],
          capabilities: { tools: { listChanged: true }, resources: {} },
          instructions: INSTRUCTIONS,
          _meta: { "io.modelcontextprotocol/serverInfo": { name: "hcplanner", version: "0.1.0" } },
          ttlMs: 0, cacheScope: "private", resultType: "complete"
        } });
      }
    }
  } catch {}
  const origin = new URL(request.url).origin;
  const handler = createMcpHandler(server => {
    server.registerResource("planner-form", FORM_URI, { mimeType: FORM_MIME, description: "HCplanner form: start term, major, concentration, math placement" }, async () => ({
      contents: [{ uri: FORM_URI, mimeType: FORM_MIME, text: WIDGET_HTML, _meta: { ui: { prefersBorder: true } } }]
    }));
    server.registerTool("open_planner", {
      title: "Open the HCplanner form",
      annotations: { readOnlyHint: true, destructiveHint: false, openWorldHint: false },
      description: "Show the HCplanner form when the major, start year or math placement is still missing, or when the student asks for the form. Fill in major, track, minors, entry_year, math_placement and language only with what the student actually said; leave the rest out. The form shows those answers already chosen, and the student checks them and presses Show my plan.",
      inputSchema: z.object({
        major: z.string().optional().describe("Major id, e.g. economics-ba, only if the student named a major"),
        track: z.string().optional().describe("Concentration (track) exactly as the student said it, e.g. Finance; only if they named one"),
        major2: z.string().optional().describe("A second major, only if the student named two majors (both must be Bachelor of Arts majors), e.g. history-ba"),
        track2: z.string().optional().describe("Concentration of the second major exactly as the student said it; only if they named one"),
        entry_year: z.number().int().min(2022).max(2030).optional().describe("Fall the student started or will start, 2022 to 2030; only if they said it"),
        math_placement: z.enum(["basic", "precalc", "calc"]).optional().describe("Only if the student said their placement: basic (not taken / not sure), precalc, calc"),
        language: z.enum(["FRE", "GER", "SPA", "LAT", "GRE"]).optional().describe("Only if the student chose French, German, Spanish, Latin or Greek; otherwise the form suggests Spanish"),
        study_abroad_term: z.enum(["3:Fall", "3:Winter"]).optional().describe("Junior-year term abroad; Winter abroad also keeps that May free"),
        early_graduation: z.boolean().optional().describe("Include a separate one-year-early comparison"),
        language_year: z.union([z.literal(1),z.literal(2)]).optional().describe("Only if the student asked for the beginning language sequence in Year 1 or 2"),
        minors: z.array(z.string()).max(2).optional().describe("Up to two minors exactly as the student named them, e.g. [\"Economics\"]; only if they named any"),
        certificate: z.string().optional().describe("Certificate exactly as the student named it, e.g. \"Social Justice Leadership\"; only if they named one"),
        completed: z.string().optional().describe("Hanover course codes the student said they have completed or are taking, comma separated, e.g. \"ECO 113, MAT 121\"; only if they said them"),
        transfer_units: z.number().min(0).max(18).optional().describe("Other accepted credit with no Hanover course number, in units; only if they said it"),
        hanover_start_term: z.enum(["Fall", "Winter"]).optional().describe("First term at Hanover; Fall by default. hanover_start remains the fall year of the academic year."),
        hanover_start: z.number().int().min(2022).max(2030).optional().describe("Transfer students: the fall they first enrolled at Hanover; only if they said it"),
        transfer_core: z.string().optional().describe("Transfer students: Core area codes their transfer credit was accepted for, one per unit, e.g. \"HS, HS, SM, W1\"; only if they said them"),
        transfer_courses: z.string().optional().describe("Transfer students: which completed courses were taken at another college; only if they said them"),
        next_year: z.number().int().min(1).max(4).optional().describe("For a student who has started: the year (1-4) of the next term to plan; only if they said it"),
        next_term: z.enum(["Fall", "Winter", "Spring"]).optional().describe("For a student who has started: the next term to plan; only if they said it")
      }),
      _meta: { ui: { resourceUri: FORM_URI }, "openai/outputTemplate": FORM_URI, "openai/toolInvocation/invoking": "Opening the planner…", "openai/toolInvocation/invoked": "Planner ready." }
    }, async args => {
      const { ok, body } = await getJson(origin, "/api/majors");
      if (!ok) return text(body.error, body, true);
      const majors = body.majors.map(m => ({ id: m.id, name: m.name, tracks: m.tracks, no_term_plan: m.no_term_plan, track_labels: m.track_labels || {} }));
      const minors = (body.minors || []).map(m => ({ id: m.id, name: m.name, not_with_majors: m.not_with_majors }));
      const certificates = (body.certificates || []).map(c => ({ id: c.id, name: c.name }));
      const cq = String(args.certificate || "").toLowerCase().replace(/[^a-z ]+/g, " ").replace(/\b(certificate|program|the|in)\b/g, " ").trim();
      const prefillCert = cq ? (certificates.find(c => c.id === args.certificate || c.name.toLowerCase().includes(cq) || (cq === "sjlp" && c.id.startsWith("social-justice")))?.id || "") : "";
      const names = await resolveNames(origin, args);
      const prefillMinors = (names.ids.minors || []).slice(0, 2);
      const prefill = names.ids.major || "";
      const candidates = names.choices.major || [];
      const m = majors.find(x => x.id === prefill);
      const prefillTrack = m ? matchTrack(m.tracks, args.track, m.name) : "";
      const prefill2raw = names.ids.major2 || "";
      const prefill2 = prefill2raw && prefill2raw !== prefill && prefill2raw.endsWith("-ba") && (!prefill || prefill.endsWith("-ba")) ? prefill2raw : "";
      const m2 = majors.find(x => x.id === prefill2);
      const prefillTrack2 = m2 ? matchTrack(m2.tracks, args.track2, m2.name) : "";
      const noSecond = prefill2raw && !prefill2 ? ` The second major "${args.major2}" was not filled in: two majors are planned only when both are Bachelor of Arts majors and the name matches one major; the student can pick it in the form.` : "";
      const unmatched = args.track && m && m.tracks.length && !prefillTrack ? ` The concentration "${args.track}" did not match one of: ${m.tracks.join("; ")}. The student picks it in the form.` : "";
      // the form starts a major with a general version on it (web/planner-widget.js generalTrack); say so, or ChatGPT tells the student to choose one (Dec 7 2026)
      const startsOn = [[m, args.track], [m2, args.track2]].map(([mm, named]) => mm && !named ? mm.tracks.find(t => /\bno track\b|\(general\)/i.test(t)) : "").filter(Boolean).map(t => `"${t.replace(/\(no track\)/i, "(general)")}"`);
      const generalNote = startsOn.length ? ` The concentration starts on ${startsOn.join(" and ")}, the general version; the student can change it. Do not tell the student to choose a concentration.` : "";
      const year = Number.isInteger(args.entry_year) && args.entry_year >= 2022 && args.entry_year <= 2030 ? args.entry_year : null;
      const math = ["basic", "precalc", "calc"].includes(args.math_placement) ? args.math_placement : null;
      const blocked = prefillMinors.filter(id => (minors.find(x => x.id === id)?.not_with_majors || []).includes(prefill));
      const sameDiscipline = blocked.length ? ` The ${blocked.map(id => minors.find(x => x.id === id).name).join(" and ")} minor is not offered with this major (catalogue p.12: "A student may not elect a minor in the discipline in which he or she is majoring"), so the form leaves it out; tell the student that.` : "";
      prefillMinors.splice(0, prefillMinors.length, ...prefillMinors.filter(id => !blocked.includes(id)));
      const noMinor = sameDiscipline + (names.errors.length ? ` Not filled in: ${names.errors.join(" ")} The student picks from the lists in the form.` : "");
      return text("The HCplanner form is now showing, with the answers the student gave already chosen. The student checks them, fills in anything missing and presses \"Show my plan\". Do not describe a plan yet. In one short sentence, tell the student to check the form and press Show my plan." + unmatched + generalNote + noSecond + noMinor,
        { majors, minors, certificates, prefill_major: prefill, major_candidates: candidates, prefill_track: prefillTrack || (unmatched ? "?" : ""), prefill_major2: prefill2, prefill_track2: prefillTrack2 || (args.track2 && m2 && m2.tracks.length ? "?" : ""), prefill_entry_year: year, prefill_math: math, prefill_language: args.language || null, prefill_study_abroad_term: args.study_abroad_term, prefill_early_graduation: args.early_graduation, prefill_language_year: args.language_year || null, prefill_minors: prefillMinors, prefill_certificate: prefillCert,
          prefill_completed: typeof args.completed === "string" ? args.completed.slice(0, 600) : "",
          prefill_next: Number.isInteger(args.next_year) && args.next_term ? `${args.next_year}:${args.next_term}` : "",
          prefill_transfer_units: typeof args.transfer_units === "number" ? args.transfer_units : 0,
          prefill_hanover_start_term: args.hanover_start_term || "Fall",
          prefill_hanover_start: Number.isInteger(args.hanover_start) ? args.hanover_start : null,
          prefill_transfer_core: typeof args.transfer_core === "string" ? args.transfer_core.slice(0, 200) : "",
          prefill_transfer_courses: typeof args.transfer_courses === "string" ? args.transfer_courses.slice(0, 600) : "" });
    });
    server.registerTool("list_majors", {
      title: "List Hanover majors",
      annotations: { readOnlyHint: true, destructiveHint: false, openWorldHint: false },
      description: "List every Hanover College major with its versions (tracks), whether all of its requirements are counted yet, every minor and every certificate. Use it to answer which majors and minors exist; to plan, follow the server instructions for plan_major or open_planner.",
      inputSchema: z.object({})
    }, async () => {
      const { ok, body } = await getJson(origin, "/api/majors");
      if (!ok) return text(body.error, body, true);
      const lines = body.majors.map(m => `${m.id}: ${m.name}${m.tracks.length ? " | versions: " + m.tracks.join("; ") : ""}${m.fully_modelled ? "" : " | " + m.requirement_lines_not_modelled + " requirement(s) not counted yet"}`);
      const mlines = (body.minors || []).map(m => `${m.id}: ${m.name}${m.not_with_majors?.length ? " | not with: " + m.not_with_majors.join(", ") : ""}`);
      const clines = (body.certificates || []).map(c => `${c.id}: ${c.name}`);
      return text("MAJORS\n" + lines.join("\n") + "\n\nMINORS\n" + mlines.join("\n") + "\n\nCERTIFICATES\n" + clines.join("\n"), body);
    });
    server.registerTool("find_core_courses", {
      title: "Find courses for a Hanover Core area",
      annotations: { readOnlyHint: true, destructiveHint: false, openWorldHint: false },
      _meta: { ui: { visibility: ["model"] } },
      description: "Use this when a student asks which courses count for a Hanover Core area, what a course counts for in the Core, or what could replace a Core course. Returns every course that counts for the area in the 2026-27 catalogue, with the other Core areas it covers, its 2026-27 terms and section times, its catalogue offering pattern for later years, prerequisites and restrictions. To check whether a swap keeps a plan valid, use plan_major with replace_course and with_course.",
      inputSchema: z.object({ core_area: z.string().optional().describe("Core area code or name, e.g. RP or Religious Perspectives"), course: z.string().optional().describe("Catalogue course code, e.g. THS 173; give exactly one input") })
    }, async args => {
      if ((args.core_area !== undefined) === (args.course !== undefined) || !(args.core_area ?? args.course ?? "").trim()) return text("Ask about one Core area (such as RP) or one course (such as THS 173), not both.", {}, true);
      const q = new URLSearchParams(args.core_area !== undefined ? { core_area: args.core_area } : { core_course: args.course });
      const { ok, body } = await getJson(origin, "/api/requirements?" + q);
      if (!ok) return text(body.error, body, true);
      const list = xs => xs.length ? xs.join(", ") : "none listed";
      const lines = body.courses.map(c => `${c.code} | ${c.title} | units ${c.units ?? "not stated"}; level ${c.level} | Core ${list(c.areas)} | 2026-27: ${list(c.terms_2026_27)}; sections ${list(c.sections_2026_27.map(s=>`${s.term} ${s.section}: ${s.times}`))} | 2025-26: ${list(c.terms_2025_26)} | later years ${c.later_years_estimate} | prerequisites: ${c.prerequisites}; assumed: ${list(c.assumed)} | restrictions: ${list(c.restrictions)} | catalogue conflict: ${list(c.catalogue_conflict)}; 2026-27 description: ${c.has_2026_27_description ? "yes" : "no"}`);
      return text(`${body.course ? body.course + " counts for " : "Core areas: "}${body.areas.map(a=>a+" ("+body.area_names[a]+")").join(", ")}. ${lines.length} courses. 2026-27 schedule is final; section times use a 24-hour clock. Later years are estimates.\n${body.rule}\n${lines.join("\n")}`, body);
    });
    server.registerTool("course_info", {
      title: "Look up courses",
      annotations: { readOnlyHint: true, destructiveHint: false, openWorldHint: false },
      _meta: { ui: { visibility: ["model"] } },
      description: "Gives catalogue descriptions and instructors for Hanover College courses in any department: who teaches each section in 2026-27 and when it meets, and who taught it in 2025-26. Descriptions come from the 2026-27 catalogue year. It does not confirm course seats.",
      inputSchema: z.object({ courses: z.array(z.string().max(20)).min(1).max(10).describe("Catalogue course codes as the student typed them, e.g. ECO 213 or eco213") })
    }, async args => {
      const { ok, body } = await getJson(origin, "/api/requirements?" + new URLSearchParams({ course_info: args.courses.join(",") }));
      if (!ok) return text(body.error, body, true);
      const who = s => `${s.term} ${s.section}: ${s.instructors.join(" and ") || "instructor not listed"}${s.times ? ` (${s.times})` : ""}`;
      const when = c => c.sections_2026_27.length ? c.sections_2026_27.map(who).join("; ") : c.terms_2026_27.length ? c.terms_2026_27.join(", ") + " (time not listed)" : "not on the schedule that year.";
      const lines = body.courses.map(c => !c.known ? `${c.code}: HCplanner has no record of this course. Check the code, for example ECO 321.` : [
        `${c.code} ${c.title}`,
        c.description ? `${c.description} (Catalogue 2026-27, PDF page ${c.catalogue_page})` : "The 2026-27 catalogue gives no description for this course.",
        ...c.department_rulings.map(r => `Department ruling, not catalogue text: ${r}`),
        `2026-27: ${when(c)}`,
        `2025-26: ${c.sections_2025_26.length ? c.sections_2025_26.map(who).join("; ") : "not on the schedule that year."}`
      ].join("\n"));
      return text(`${lines.join("\n\n")}\n\n2026-27 schedule is final; section times use a 24-hour clock.`, body);
    });
    server.registerTool("get_requirements", {
      title: "Look up program requirements",
      annotations: { readOnlyHint: true, destructiveHint: false, openWorldHint: false },
      description: "Look up what a Hanover major, concentration, minor, the Hanover Core or the college-wide rules require, from the 2026-27 catalogue, with the catalogue page and whether HCplanner counts each line. Use it for questions like \"what's in the Economics minor?\" or \"what does the Finance track require?\". Answer only from the result; quote the page. To plan, follow the server instructions for plan_major or open_planner.",
      inputSchema: z.object({
        program: z.string().describe("Major, minor or certificate name or id (say 'minor' for a minor, e.g. 'Economics minor'; 'Social Justice Leadership certificate'), or 'core', or 'college'"),
        track: z.string().optional().describe("Concentration name, for a major with concentrations")
      })
    }, async args => {
      const q = new URLSearchParams({ program: args.program || "" });
      if (args.track) q.set("track", args.track);
      const { ok, body } = await getJson(origin, "/api/requirements?" + q.toString());
      if (!ok) return text(body.error + (body.matches ? " Matches: " + body.matches.join("; ") : ""), body, true);
      const fmt = l => `- ${l.requirement}${l.planner_reads_it_as ? " [planner: " + l.planner_reads_it_as + "]" : ""}${l.page ? " (catalogue p." + l.page + ")" : ""}${l.status && l.status !== "counted" ? " — " + l.status + (l.note ? ": " + l.note : "") : ""}`;
      let out;
      if (body.kind === "minor") out = `${body.name} minor (catalogue p.${body.page}). Catalogue text: "${body.catalogue_text}"\n` + body.lines.map(fmt).join("\n") + (body.overlap_limit ? `\nOverlap limit: ${body.overlap_limit}` : "") + (body.not_with_majors.length ? `\nNot offered with: ${body.not_with_majors.join(", ")}` : "") + (body.approximations.length ? "\nNotes: " + body.approximations.join(" ") : "");
      else if (body.kind === "certificate") out = `${body.name} (catalogue p.${body.page}). Catalogue text: "${body.catalogue_text}"\n` + body.lines.map(fmt).join("\n") + (body.notes.length ? "\nNotes: " + body.notes.join(" ") : "");
      else if (body.kind === "major") out = body.tracks.map(t => `${body.name}${t.track ? " - " + t.track : ""}${t.catalogue_total ? " (catalogue total: " + t.catalogue_total + ")" : ""}\n` + t.lines.map(fmt).join("\n")).join("\n\n");
      else out = body.lines.map(fmt).join("\n");
      return text(out, body);
    });
    server.registerTool("search_catalogue", {
      title: "Search the Hanover catalogue",
      annotations: { readOnlyHint: true, destructiveHint: false, openWorldHint: false },
      _meta: { ui: { visibility: ["model"] } },
      description: "Searches the Hanover College 2026-27 Academic Catalog for the words of a question. Returns the best-matching passage (a paragraph or one numbered rule) with its PDF page (two pages when it runs over a page break), and up to five more matching section headings, each with its page or pages; when no passage clearly matches, only the headings. It covers every section: the academic calendar, academic regulations (course load, pass-fail, repeating, auditing, withdrawal, grading, academic standing), transfer credit, off-campus study and fees. read_catalogue_page gives a page's full text.",
      inputSchema: z.object({ question: z.string().min(2).max(300).describe("The student's question in their own words, e.g. Can I take a course pass/fail?") })
    }, async args => {
      const { ok, body } = await getJson(origin, "/api/catalogue?" + new URLSearchParams({ q: args.question }));
      if (!ok) return text(body.error, body, true);
      const list = body.headings.map(h => `- PDF ${h.cite}: ${h.heading}`).join("\n");
      if (!body.passages.length) return text(body.note + (list ? `\n${list}` : ""), body);
      const [b] = body.passages;
      return text(`2026-27 Academic Catalog, best match for "${args.question.slice(0, 120)}":\n\n(PDF ${b.cite}) ${b.text}` + (list ? `\n\nOther matching sections:\n${list}` : ""), body);
    });
    server.registerTool("read_catalogue_page", {
      title: "Read a catalogue page",
      annotations: { readOnlyHint: true, destructiveHint: false, openWorldHint: false },
      _meta: { ui: { visibility: ["model"] } },
      description: "Returns the full text of one PDF page of the Hanover College 2026-27 Academic Catalog (pages 1 to 226), or of two pages in a row, as printed.",
      inputSchema: z.object({ page: number().describe("PDF page number, e.g. 15, or two pages in a row as search_catalogue cites a passage that runs over a page break, e.g. 183-184") })
    }, async args => {
      const { ok, body } = await getJson(origin, "/api/catalogue?" + new URLSearchParams({ page: String(args.page) }));
      if (!ok) return text(body.error, body, true);
      return text(`2026-27 Academic Catalog, PDF ${body.end > body.page ? `pages ${body.page}-${body.end}` : `page ${body.page}`}:\n\n${body.text}`, body);
    });
    server.registerTool("compare_programs", {
      title: "Rank every minor, second major or other major",
      annotations: { readOnlyHint: true, destructiveHint: false, openWorldHint: false },
      description: "Rank, for one student, every Hanover minor, every second Bachelor of Arts major, or every other major the student could switch to (each concentration separately), by the classes of the student's own choice each leaves. Uses the same student details as plan_major. Counts come first; the top options are then checked with a full term-by-term plan, and each row says whether it was.",
      inputSchema: z.object({
        rank: z.string().describe("What to rank: minors, second_majors, or majors (every other major the student could switch to, keeping their other choices)"),
        major: z.string().describe("Major id from list_majors, e.g. economics-ba, or its name with the degree, e.g. Psychology (BS)"),
        track: z.string().optional().describe("Version of the major, exactly as listed by list_majors"),
        major2: z.string().optional().describe("A second major the student already chose (kept when ranking minors)"),
        track2: z.string().optional().describe("Version of that second major"),
        minors: z.array(z.string()).max(2).optional().describe("Minors the student already chose (kept when ranking second majors)"),
        math_placement: z.string().describe("Math placement: one of basic (default), precalc, calc"),
        entry_year: number().describe("Fall the student started or starts, 2022 to 2030"),
        hs_language: z.string().optional().describe("One of none (0-1 years), some (2), three_plus (3 or more)"),
        language: z.string().optional().describe("One of FRE, GER, SPA, LAT, GRE"),
        language_year: number().optional().describe("1 or 2"),
        study_abroad_term: z.string().optional().describe("One of 3:Fall, 3:Winter"),
        completed: z.string().max(600).optional().describe("Hanover course codes completed or in progress, comma separated"),
        transfer_units: number().optional().describe("Other accepted credit with no Hanover course number, in units"),
        transfer_core: z.string().max(200).optional().describe("Hanover Core area codes accepted for transfer credit, comma separated"),
        transfer_courses: z.string().max(600).optional().describe("Which completed courses were taken at another college"),
        next_year: number().optional().describe("Year (1-4) of the next term to plan, for a student who has started"),
        next_term: z.string().optional().describe("One of Fall, Winter, Spring: the next term to plan"),
        hanover_start: number().optional().describe("Transfer students: the fall they first enrolled at Hanover"),
        hanover_start_term: z.string().optional().describe("First term at Hanover, Fall or Winter"),
        certificate: z.string().optional().describe("Certificate id from list_majors, if the student chose one"),
        major_knowledge_overlap: z.boolean().optional().describe("Same as in plan_major; default true"),
        half_at_hanover: z.boolean().optional().describe("Same as in plan_major: transfer students only, true when the student's plan adds the Hanover courses needed so that at least half of each major's and minor's courses are taken at Hanover")
      })
    }, async args => {
      args = asPlanner(args);
      args.rank = { minor: "minors", second_major: "second_majors", major: "majors" }[String(args.rank || "").toLowerCase().replace(/ /g, "_")] || String(args.rank || "").toLowerCase().replace(/ /g, "_");
      if (!["minors", "second_majors", "majors"].includes(args.rank)) return text("Say what to rank, using one of these words: minors, second_majors, or majors.", {}, true);
      if (args.rank === "minors" && (args.minors || []).length >= 2) return text("You already have two minors, the most a plan allows. Remove one to rank the others.", {}, true);
      const names = await resolveNames(origin, { major: args.major, major2: args.major2, minors: args.minors });
      if (names.errors.length) return text(names.errors.join(" "), { error: names.errors.join(" "), choices: names.choices }, true);
      Object.assign(args, names.ids);
      const key = JSON.stringify([origin, args]), kept = RANKINGS.get(key);  // the same ranking for the same student within 30 minutes: no planner runs
      if (kept && Date.now() - kept.at < 30 * 60000) return kept.result;
      try {  // its own limit, because one ranking starts about 50 planner runs (active once a rule with this id exists in the Vercel dashboard)
        const { rateLimited } = await checkRateLimit("hcplanner-compare", { request, timeout: 2000 });
        if (rateLimited) return text("Too many rankings in a short time. Try again in a minute.", {}, true);
      } catch { /* no rule configured yet */ }
      const started = Date.now(), budget = 38000;  // the Guide stops waiting after 49 seconds
      const { ok, body: lists } = await getJson(origin, "/api/majors");
      if (!ok) return text(lists.error, lists, true);
      const own = lists.majors.find(m => m.id === args.major);
      if (args.rank === "second_majors" && own && !own.id.endsWith("-ba")) return text(`A second major is possible only with a Bachelor of Arts major, and ${own.name} is not one. Rank minors instead.`, {}, true);
      const student = { certificate: args.certificate || null, major_knowledge_overlap: args.major_knowledge_overlap ?? true, major: args.major, track: args.track, major2: args.major2 || null, track2: args.track2 || null, minors: args.minors || [], math: args.math_placement, entry_year: args.entry_year, hs_language: args.hs_language, completed: args.completed || null, transfer_units: args.transfer_units || 0, next_year: args.next_year ?? null, next_term: args.next_term ?? null, hanover_start: args.hanover_start ?? null, hanover_start_term: args.hanover_start_term || "Fall", transfer_core: args.transfer_core || null, transfer_courses: args.transfer_courses || null, language: args.language || null, language_year: args.language_year || null, study_abroad_term: args.study_abroad_term, half_at_hanover: !!args.half_at_hanover };
      const options = args.rank === "minors"
        ? lists.minors.filter(m => !student.minors.includes(m.id)).map(m => ({ name: `${m.name} minor`, change: { minors: [...student.minors, m.id] } }))
        : args.rank === "second_majors" ? lists.majors.filter(m => m.id.endsWith("-ba") && m.id !== args.major && !m.no_term_plan).flatMap(m => (m.tracks.length ? m.tracks : [null]).map(t => ({ name: t ? `${m.name}, ${t}` : m.name, change: { major2: m.id, track2: t } })))
        : lists.majors.filter(m => m.id !== args.major2).flatMap(m => (m.tracks.length ? m.tracks : [null]).filter(t => !(m.id === args.major && (t || null) === (args.track || null))).map(t => ({ name: t ? `${m.name}, ${t}` : m.name, change: { major: m.id, track: t }, noPlan: !!m.no_term_plan })));  // switching majors: the student keeps every other choice; the current major's other concentrations count as switches
      const run = async (change, schedule) => {
        const left = budget - (Date.now() - started);
        if (left < 3000) return { status: "not ranked", miss: "time" };
        try {  // numbers_only: the planner skips the second, cautious-reading plan it runs only to word an advisor note
          const r = await fetch(origin + "/api/plan", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ ...student, ...change, schedule, numbers_only: true }), signal: AbortSignal.timeout(Math.min(left, 25000)) });
          const b = await r.json();
          return r.ok ? { status: "ok", free: b.free_courses, units: b.units_used, atMost: !!b.free_courses_is_overestimate, noFit: !!b.no_schedule_fit } : r.status === 400 || r.status === 422 ? { status: "refused", why: String(b.error || "").split(/(?<=\.) /)[0] } : { status: "not ranked", miss: "failed" };  // only 400 and 422 are the planner's refusals; a 5xx is a failure, not a reason
        } catch (e) { return { status: "not ranked", miss: e?.name === "TimeoutError" ? "time" : "failed" }; }
      };
      // one run of the student's own plan with its term check gives both its count and whether it fits; the count alone only if that check fails
      let base = await run({}, true), alone = base;
      if (base.status !== "ok") alone = await run({}, false);
      if (alone.status !== "ok") return text(alone.status === "refused" ? alone.why : alone.miss === "time" ? "The planner didn't answer in time. Try again in a minute." : "The planner did not answer for your own plan, so nothing could be ranked. Ask again in a minute.", {}, true);
      for (let i = 0; i < options.length; i += 24) {  // 24 at a time: up to 71 options must leave time for the full checks
        const batch = options.slice(i, i + 24);
        (await Promise.all(batch.map(o => run(o.change, false)))).forEach((r, j) => Object.assign(batch[j], r));
      }
      if (args.rank === "majors") {  // a switch blocked only by a minor or the second major: count it with that one dropped
        const minorName = id => (lists.minors.find(m => m.id === id)?.name || id) + " minor";
        const drops = [...student.minors.map(id => ({ label: `if you drop the ${minorName(id)}`, change: { minors: student.minors.filter(x => x !== id) } })), ...(student.major2 ? [{ label: "if you drop your second major", change: { major2: null, track2: null } }] : [])];
        await Promise.all(options.filter(o => o.status === "refused").map(async o => {
          for (const d of drops) { const r = await run({ ...d.change, ...o.change }, false); if (r.status === "ok") { Object.assign(o, r, { name: `${o.name} (${d.label})`, change: { ...d.change, ...o.change } }); return; } if (r.status === "not ranked") { Object.assign(o, r); return; } }
        }));
      }
      const counted = options.filter(o => o.status === "ok");
      const ranked = counted.filter(o => !o.atMost).sort((a, b) => b.free - a.free || a.name.localeCompare(b.name));
      const upper = counted.filter(o => o.atMost).sort((a, b) => b.free - a.free || a.name.localeCompare(b.name));  // the planner can't check every requirement: the real count is lower
      for (let i = 0; (args.rank === "majors" || (base.status === "ok" && !base.noFit)) && i < ranked.length && ranked.filter(o => o.checked === true).length < 5 && budget - (Date.now() - started) > 14000; i += 5) {
        const batch = ranked.filter(o => !o.noPlan).slice(i, i + 5);
        (await Promise.all(batch.map(o => run(o.change, true)))).forEach((r, j) => { batch[j].checked = r.status === "ok" ? !r.noFit : undefined; });
      }
      const mark = o => o.noPlan ? " (course count only: the planner makes no term plan for it)" : o.checked === true ? " (term plan checked)" : o.checked === false ? " (no term plan fits)" : "";
      const groups = [];
      for (const o of ranked) { const g = groups.at(-1); if (g && g.free === o.free) g.rows.push(o); else groups.push({ free: o.free, units: o.units, rows: [o] }); }
      const kind = { minors: "minors", second_majors: "second majors", majors: "other majors" }[args.rank], now = own ? own.name + (args.track ? `, ${args.track}` : "") : "your current major";
      const unitsText = u => `${u} unit${u === 1 ? "" : "s"}`;
      const left = f => f >= 0 ? `${f} classes of your choice left` : `${unitsText(-f)} over the 35 needed, no classes of your choice left`;
      const refused = options.filter(o => o.status === "refused"), missing = options.filter(o => o.status === "not ranked"), failed = missing.filter(o => o.miss === "failed");
      const byReason = {}; for (const o of refused) (byReason[o.why] ??= []).push(o.name);
      const noFit = args.rank !== "majors" && base.status === "ok" && base.noFit;  // when switching, how the current major fits doesn't matter
      const head = noFit ? `Your programs alone have no term plan that fits, so these counts can't show which ${kind} would work. Call plan_major to see why.`
        : missing.length ? `Only ${counted.length} of ${options.length} ${kind} could be counted${failed.length ? "" : " in time"}, so this is not a full ranking${!failed.length ? "" : `: ${failed.length < missing.length ? `${missing.length - failed.length} could not be counted in time, and ` : ""}${failed.length} could not be counted (the planner did not answer for them); ask again to count the rest`}. Your programs alone leave ${alone.free} classes of your choice.`
        : args.rank === "majors" ? `${ranked.length} ${kind} ranked by classes of your own choice left if you switched from ${now}, which leaves ${alone.free}. Rows not marked "term plan checked" are a course count only; class times are not checked yet.`
        : `${ranked.length} ${kind} ranked by classes of your own choice left. Your programs alone leave ${alone.free}. Rows not marked "term plan checked" are a course count only; class times are not checked yet.`;
      const tail = [
        ...(upper.length ? [`Upper limits only, because the planner can't check every requirement of these: ${upper.slice(0, 4).map(o => `${o.name} (${o.free >= 0 ? `at most ${o.free}` : "over the 35 needed"})`).join("; ")}${upper.length > 4 ? ` and ${upper.length - 4} more` : ""}.`] : []),
        ...Object.entries(byReason).map(([why, names]) => `Not possible with your programs: ${names.length > 4 && args.rank !== "majors" ? `${names.slice(0, 4).join("; ")} and ${names.length - 4} more` : names.join("; ")}. ${why}`),
        "These counts leave out interests, career and graduate-school plans. Call plan_major for any one of them to see its full plan."];
      const lines = []; let shown = 0;
      for (const g of groups) {
        const d = Number((g.free - alone.free).toFixed(2));
        const line = args.rank === "majors" ? `- ${left(g.free)}, ${d > 0 ? `${d} more than` : d < 0 ? `${-d} fewer than` : "the same as"} ${now}: ${g.rows.map(o => o.name + mark(o)).join("; ")}`
          : `- ${left(g.free)}, ${unitsText(Number((g.units - alone.units).toFixed(2)))} added: ${g.rows.map(o => o.name + mark(o)).join("; ")}`;
        if ([head, ...lines, line, ...tail].join("\n").length > 1850 && lines.length) break;  // the Guide keeps 2,000 characters of an answer for later turns
        lines.push(line); shown += g.rows.length;
      }
      if (shown < ranked.length) lines.push(`- ${ranked.length - shown} more ${kind} leave ${ranked[shown].free} or fewer classes of your choice. Ask about any of them by name to see its count.`);  // a number, so "fewer" isn't read as fewer than the current major
      const out = [head, ...lines, ...tail];
      const result = text(out.join("\n"), { rank: args.rank, programs_alone_free: alone.free, ranked: [...ranked, ...upper].map(o => ({ name: o.name, free_courses: o.free, units_added: Number((o.units - alone.units).toFixed(2)), at_most: o.atMost, term_plan: o.checked === true ? "checked" : o.checked === false ? "no fit" : "not checked" })), refused: refused.map(o => ({ name: o.name, reason: o.why })), not_ranked: missing.map(o => o.name), not_ranked_no_answer: failed.map(o => o.name) });
      if (!missing.length) {  // a ranking with gaps is not kept, so asking again counts the rest
        for (const [k, v] of RANKINGS) if (Date.now() - v.at >= 30 * 60000 || RANKINGS.size >= 100) RANKINGS.delete(k);
        RANKINGS.set(key, { at: Date.now(), result });
      }
      return result;
    });
    server.registerTool("plan_major", {
      title: "Plan one major",
      annotations: { readOnlyHint: true, destructiveHint: false, openWorldHint: false },
      _meta: { ui: { visibility: ["model","app"], resourceUri: FORM_URI }, "openai/outputTemplate": FORM_URI, "openai/widgetAccessible": true },
      description: "Plan one Hanover major (and an optional second Bachelor of Arts major), up to two minors and the Hanover Core to finish in 35 units, maximizing the free courses left for the student's own choices. Returns the course list, the free-course count, a term-by-term plan and advisor notes. If free_courses_is_overestimate is true, tell the student some requirement lines are not modelled. When free_courses_is_overestimate is true, say \"at most\" and never present the number as exact. For a student who has started, pass completed (Hanover course codes), transfer_units (other accepted credit with no Hanover course number) and next_year with next_term (the next term to plan); the plan then shows only the courses still to take. Always tell the student to confirm with an advisor and the Registrar. Terms and course order are a suggestion, not a registration plan.",
      inputSchema: nullable(z.object({
        major: z.string().describe("Major id from list_majors, e.g. economics-ba, or its name with the degree the student said, e.g. Psychology (BS)"),
        track: z.string().optional().describe("Version of the major, exactly as listed by list_majors; required when the major has versions"),
        major2: z.string().optional().describe("Optional second major, id or name as for major; both majors must be Bachelor of Arts majors (ids ending -ba)"),
        track2: z.string().optional().describe("Version of the second major, exactly as listed by list_majors; required when it has versions"),
        math_placement: z.string().describe("Math placement: one of basic (default), precalc, calc"),
        major_knowledge_overlap: z.boolean().optional().describe("Whether one course may count toward both the major and a Core Knowledge area (open Registrar question; default true, owner decision Dec 6 2026: the plan names the courses it counts twice and says what the number would be if the answer is no. Pass false only to see the cautious number)"),
        entry_year: number().describe("Fall term the student started or starts: 2022 to 2030. Before 2026 the student has already started: also pass next_year, next_term and completed; the plan then warns that the student's own catalogue year applies"),
        hs_language: z.string().optional().describe("Years of one language in high school: one of none (0-1), some (2), three_plus (3 or more)"),
        language: z.string().optional().describe("Preferred World Language, one of FRE, GER, SPA, LAT, GRE (French, German, Spanish, Latin or Greek). Keep it if timing conflicts and explain the conflict."),
        study_abroad_term: z.string().optional().describe("Junior-year term abroad, one of 3:Fall, 3:Winter; Winter abroad also keeps that May free"),
        early_graduation: z.boolean().optional().describe("Include a separate one-year-early comparison"),
        language_year: number().optional().describe("Preferred year for the 100-level language pair: 1 or 2"),
        strategy: z.string().optional().describe("One of balanced, explore, early: balanced workload, Explore, or the separate one-year-early option"),
        move_course: z.string().optional().describe("Course code to move in an existing plan"),
        move_term: z.string().optional().describe("Destination such as 2:Fall"),
        replace_course: z.string().optional().describe("Course code to replace in an existing plan"),
        with_course: z.string().optional().describe("Replacement Hanover course code"),
        edits: z.array(z.object({move_course:z.string().optional(),move_term:z.string().optional(),replace_course:z.string().optional(),with_course:z.string().optional()})).max(20).optional().describe("Previously checked course edits to preserve when making another edit"),
        current_schedule: z.array(z.string()).max(80).optional().describe("The course-to-term schedule currently shown by the form"),
        avoid_schedules: z.array(z.array(z.string())).max(12).optional().describe("Previously shown course-to-term schedules to exclude when finding another valid plan for the same option"),
        same_courses: z.boolean().optional().describe("Keep the courses of the earlier plans and change only their terms."),
        keep_open: z.array(z.string()).max(20).optional().describe("Up to three majors or minors (ids from list_majors or names) that the student wants to keep open. The plan keeps the same number of classes of the student's own choice and, among such plans, prefers Core courses that also count toward these programs; a note lists the shared courses and a few more that may cost a class."),
        minors: z.array(z.string()).max(2).optional().describe("Up to two minors, ids from list_majors or names, e.g. Statistics"),
        certificate: z.string().optional().describe("Certificate id from list_majors (optional)"),
        completed: z.string().max(600).optional().describe("Hanover course codes the student has completed or is taking now, comma separated, e.g. \"ECO 113, MAT 121, ENG 176\" (AP, dual or transfer credit only as the Hanover course it was accepted as)"),
        transfer_units: number().optional().describe("Other accepted credit with no Hanover course number, in course units (optional)"),
        next_year: number().optional().describe("Year (1-4) of the next term to plan, for a student who has started"),
        next_term: z.string().optional().describe("One of Fall, Winter, Spring: the next term to plan, for a student who has started (Spring = Spring/May term)"),
        hanover_start_term: z.string().optional().describe("First term at Hanover, Fall or Winter; Fall by default. hanover_start remains the fall year of the academic year."),
        hanover_start: number().optional().describe("Transfer students only, 2022 to 2030: the fall they first enrolled at Hanover (sets their catalogue year); entry_year stays the fall they started college"),
        transfer_core: z.string().max(200).optional().describe("Transfer students only: Hanover Core area codes the Registrar accepted their transfer credit for, one per unit, e.g. \"HS, HS, SM, W1\" (codes: LA HS PP RP SM SL WL W1 W2 S CP QL HW)"),
        transfer_courses: z.string().max(600).optional().describe("Transfer students only: which of the completed courses were taken at another college (for the rule that half of a major's or minor's courses must be taken at Hanover)"),
        half_at_hanover: z.boolean().optional().describe("Transfer students only: true adds the Hanover courses needed so that at least half of each major's and minor's courses are taken at Hanover"),
        plan_ref: z.string().max(4000).optional().describe("The plan_ref of the plan the change starts from, copied exactly. With it, send only the arguments that change: every other choice, earlier move and the schedule on screen come from the reference; null or an empty list removes a choice, and a new move or swap of a course replaces its earlier one")
      }))
    }, async args => {
      args = asPlanner(args);
      let ref = null;
      if (args.plan_ref !== undefined) {  // a change to an earlier plan: the reference gives every choice the call leaves out
        ref = openRef(args.plan_ref);
        if (!ref) return text(UNREADABLE, { error: UNREADABLE, plan_ref_refused: true }, true);
        if (!ref.v.startsWith(REF_VERSION + ":")) return text(OUTDATED, { error: OUTDATED, plan_ref_refused: true }, true);
        const { plan_ref, move_course, move_term, replace_course, with_course, current_schedule, ...change } = args, names = await resolveNames(origin, change);
        if (names.errors.length) return text(names.errors.join(" "), { error: names.errors.join(" "), choices: names.choices }, true);
        Object.assign(change, names.ids);  // program names as ids first, so "Economics" is not taken for a change of major
        const differs = k => k in change && JSON.stringify(change[k]) !== JSON.stringify(ref.a[k]);
        let edits = change.edits ?? (differs("major") ? [] : ref.a.edits || []);
        const code = c => c && String(c).toUpperCase().replace(/^([A-Z]+)\s*(\d)/, "$1 $2");
        for (const e of [move_course && { move_course: code(move_course), move_term }, replace_course && { replace_course: code(replace_course), with_course: code(with_course) }].filter(Boolean)) {  // as the form does: a new edit of a course replaces its earlier one
          const c = e.move_course || e.replace_course, prior = e.replace_course ? edits.find(x => x.with_course === c) : null;
          if (prior) e.replace_course = prior.replace_course;
          edits = [...edits.filter(x => x !== prior && x.move_course !== c && x.replace_course !== c), e];
        }
        args = { ...ref.a, ...(differs("major") ? { track: null } : {}), ...(differs("major2") ? { track2: null } : {}), ...change, edits, current_schedule: ["major", "major2", "track", "track2", "minors", "certificate", "strategy", "math_placement"].some(differs) ? undefined : ref.s, ...(change.avoid_schedules ? { avoid_schedules: [...change.avoid_schedules, ref.s].filter(Boolean) } : {}) };
      }
      if (!args.major) return text("Do not plan yet. Ask the student which major to plan, or send the plan_ref of the plan on screen to change it.", { needs: ["major"] });
      if (args.entry_year == null || args.math_placement == null) {
        return text("Do not plan yet. Ask the student two things, in plain words: 1) Which fall did you or will you start? (Fall 2022 to Fall 2030; if before Fall 2026, also ask which courses are done and the next term) 2) What level did you get on the math placement test? (I haven't taken it = basic; Precalculus; Calculus). Then call plan_major again with entry_year and math_placement set to their answers.", { needs: ["entry_year", "math_placement"] });
      }
      const named = await resolveNames(origin, args);
      if (named.errors.length) return text(named.errors.join(" "), { error: named.errors.join(" "), choices: named.choices }, true);
      Object.assign(args, named.ids);
      const request = { major: args.major, track: args.track, major2: args.major2 || null, track2: args.track2 || null, math: args.math_placement, major_knowledge_overlap: args.major_knowledge_overlap ?? true, entry_year: args.entry_year, hs_language: args.hs_language, minors: args.minors || [], certificate: args.certificate || null, completed: args.completed || null, transfer_units: args.transfer_units || 0, next_year: args.next_year ?? null, next_term: args.next_term ?? null, hanover_start: args.hanover_start ?? null, hanover_start_term: args.hanover_start_term || "Fall", transfer_core: args.transfer_core || null, transfer_courses: args.transfer_courses || null, half_at_hanover: args.half_at_hanover || false, keep_open: args.keep_open || [], language: args.language || null, language_year: args.language_year || null, study_abroad_term: args.study_abroad_term, early_graduation: args.early_graduation || false, strategy: args.strategy || "balanced", move_course: args.move_course || null, move_term: args.move_term || null, replace_course: args.replace_course || null, with_course: args.with_course || null, edits: args.edits || [], current_schedule: args.current_schedule, avoid_schedules: args.avoid_schedules || [], same_courses: args.same_courses || false };
      // asked-for Hanover courses: the same plan without them, counted in parallel, shows which were added and what they used
      const without = request.half_at_hanover && request.transfer_courses ? getJson(origin, "/api/plan", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ ...request, half_at_hanover: false, schedule: false, numbers_only: true }) }).catch(() => ({ body: {} })) : null;
      const { ok, body } = await getJson(origin, "/api/plan", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(request) });
      if (ok) Object.assign(body, { print_url: origin + "/print", prepared: new Date().toLocaleDateString("en-US", { timeZone: "America/Indiana/Indianapolis", year: "numeric", month: "long", day: "numeric" }) });
      if (ok && body.early_plan && !body.early_plan.error) Object.assign(body.early_plan, { print_url: body.print_url, prepared: body.prepared, plan_ref: sealRef({ ...args, strategy: "early", edits: [] }, body.early_plan, body.data_version) });
      if (!ok) return text(body.error, body, true);
      if (ref && ref.v !== `${REF_VERSION}:${body.data_version}`) return text(OUTDATED, { error: OUTDATED, plan_ref_refused: true }, true);
      // the choices this plan was made from, for the form (the chat may have sent only the change); a single move or swap joins the edits
      const { current_schedule, plan_ref, move_course, move_term, replace_course, with_course, avoid_schedules, same_courses, ...used } = args;
      used.edits = [...(args.edits || []), ...(move_course ? [{ move_course, move_term }] : []), ...(replace_course ? [{ replace_course, with_course }] : [])];
      Object.assign(body, { arguments: used, plan_ref: sealRef(used, body, body.data_version) }, ref ? { change_summary: changeSummary(ref, used, body) } : {});
      const upper = body.free_courses_is_overestimate;
      const asked = [...(body.plan_text || "").matchAll(/Hanover courses added at your request: this plan counts (.*?courses at Hanover \(.*?\))/g)].map(x => x[1]);
      let halfTxt = "";
      if (asked.length) {
        const w = without && (await without).body, inProgram = b => new Set((b.programs || []).flatMap(p => p.groups.flatMap(g => g.courses)));
        const before = w && w.free_courses !== undefined ? inProgram(w) : null, added = before ? [...inProgram(body)].filter(c => !before.has(c)).sort() : [];
        const used = before ? Number((w.free_courses - body.free_courses).toFixed(2)) : null;
        halfTxt = !before ? `At the student's request, this plan adds Hanover courses so that at least half of each major's and minor's courses are taken at Hanover: it counts ${asked.join("; ")}. The planner could not count the plan without them just now, so it can't say how many classes of the student's own choice they used. `
          : !added.length ? "No Hanover course had to be added: this plan already meets the rule that half of each major's and minor's courses are taken at Hanover. "
          : `At the student's request, this plan adds ${added.join(", ")} at Hanover so that at least half of each major's and minor's courses are taken at Hanover; that uses ${used} class${used === 1 ? "" : "es"} of the student's own choice (${w.free_courses} elective units without ${added.length > 1 ? "them" : "it"}, ${body.free_courses} with ${added.length > 1 ? "them" : "it"}). `;
      }
      const second = body.requires_second_major ? " This major also requires a second major in a teaching subject, which is not included." : "";
      const why = body.requirement_lines_not_modelled > 0
        ? `${body.requirement_lines_not_modelled} requirement(s) of this major are not counted yet`
        : body.minor_lines_not_modelled > 0 ? `${body.minor_lines_not_modelled} requirement(s) of the chosen minor are not checked by the planner (see the advisor notes)`
        : "part of what this major requires is not in the plan";
      const over = body.free_courses < 0 ? `${body.name}${body.track ? " - " + body.track : ""}: this plan counts ${body.units_used} units, ${-body.free_courses} more than the 35 needed to graduate, so no classes are left for the student's own choice. The advisor notes explain what is counted; the student should ask the advisor how this fits.` : "";
      const mins = (body.major2_name ? ` and ${body.major2_name}${body.track2 ? " - " + body.track2 : ""} (two majors)` : "") + ((body.minor_names || []).length ? ` with the ${body.minor_names.join(" and ")} minor${body.minor_names.length > 1 ? "s" : ""}` : "") + (body.certificate_name ? `${(body.minor_names || []).length ? " and" : " with"} the ${body.certificate_name.replace(" (certificate)", "")} certificate` : "");
      const needMinor = body.needs_minor ? " This major also needs a minor of 5-6 courses unless the student has a second major or the Teaching Diverse Learners Program; the plan holds 5 places for it, shown as Minor course, and the number shown already counts them. Tell the student to pick a minor in the form to see its real courses." : "";
      // what the student must ask for or pay, from the checked plan's own term totals (Dec 6 2026, ChatGPT review), said near the top of the reply
      const tt = body.tuition_terms || [], ap = body.approval_terms || [];
      const loadTxt = (tt.length ? ` This plan costs extra tuition in ${tt.join(", ")} (more than 4.50 units in Fall, or more than 5.50 across a Winter and the Spring after it; catalogue p.14).` : "")
        + (ap.length ? ` ${ap.join(", ")} ${ap.length > 1 ? "have" : "has"} more than the normal load and ${ap.length > 1 ? "need" : "needs"} the advisor's approval (up to 5.25 units; not while on academic probation; catalogue p.14).` : "")
        + (body.winter_load_note ? ` ${body.winter_load_note}` : "");
      const thesisTxt = (body.two_theses || []).map((r) => ` ${r.text}`).join("");
      const tooMuch = needMinor + (body.no_schedule_fit && !(body.over_four_years > 0) ? " No four-year term-by-term schedule fits this course set (load limits, prerequisite order, term limits and the 2026-27 schedule), so none is shown; the student should talk to the advisor about a summer course, an overload or a different choice." : "") + (body.over_four_years > 0 ? ` These programs need about ${body.over_four_years} more units than fit in four years at a normal load, so no four-year schedule is shown; the student should talk to the advisor.` : "");
      const noDesc = [...new Set(((body.plan_text || "").match(/No catalogue entry: [A-Z]{2,5} \d{3}/g) || []).map(x => x.slice(20)))];
      const certTxt = (body.certificate_name ? ` The ${body.certificate_name.replace(" (certificate)", "")} certificate needs acceptance into the program, co-curricular workshops and a paid internship, which are not in the plan.` : "") + (noDesc.length ? ` ${noDesc.join(", ")} ${noDesc.length > 1 ? "have" : "has"} no course description in the 2026-27 catalogue; the plan counts ${noDesc.length > 1 ? "them" : "it"} as printed, so the student should ask the department.` : "");
      const altTxt = body.if_core_overlap_allowed ? ` If the Registrar allows a major or minor course to also count for the Core, it leaves ${body.if_core_overlap_allowed.free_courses} free courses${body.if_core_overlap_allowed.fits_four_years ? " and fits in four years" : ""}${(() => { const u = body.if_core_overlap_allowed.unplaced; if (!u || !(u.required_units || u.free_units)) return ""; return `, but ${[u.required_units ? `${u.required.length} required course(s) (${u.required.join(", ")})` : "", u.free_units ? `${u.free_units} unit(s) of the student's own choice` : ""].filter(Boolean).join(" and ")} would still have no term`; })()}; the plan shown uses the cautious reading.` : "";
      const [ntYear, ntTerm] = String(body.next_term || "1:Fall").split(":");
      const started = (ntYear !== "1" || ntTerm !== "Fall" || (body.completed || []).length || body.transfer_units)
        ? ` Planned from ${ntTerm === "Spring" ? "Spring/May" : ntTerm} of Year ${ntYear}, counting ${(body.completed || []).length} completed course(s)${body.transfer_units ? ` and ${body.transfer_units} transfer unit(s)` : ""}; the term plan shows only what is still to take, and the free-course number counts only the choices still open (other credit, and completed courses that fill no requirement, have used some).` : "";
      const fewTxt = /^\s*\d+\. Few courses entered: /m.test(body.plan_text || "") ? " Fewer courses were entered than a student at this point has usually taken (see the 'Few courses entered' note); ask the student whether any are missing." : "";
      const up = body.unplaced;  // Nursing 1+2+1: work with no term yet, said in the reply itself (Dec 5 2026, ChatGPT review)
      const unplacedTxt = up && (up.required_units || up.free_units) ? ` Not yet in a term: ${[up.required_units ? `${up.required_units} required unit(s) (${up.required.join(", ")})` : "", up.free_units ? `${up.free_units} unit(s) of the student's own choice` : ""].filter(Boolean).join(" and ")}; Core and language courses there are examples (another course meeting the same requirement works); the student should ask the Nursing director how to fit them (a summer course, transferable Ivy Tech credit, or a heavier term with the advisor's approval).` : "";
      const lateTxt = /^\s*\d+\. Planned late: /m.test(body.plan_text || "") ? " Some courses are planned later than usual (see the 'Planned late' notes); the student should ask the advisor." : "";
      const choiceCountText = body.free_courses >= 0 && body.terms?.length ? ` ${body.terms.reduce((n,t)=>n+(t.free||0),0)} courses of the student's own choice are placed in the plan (the card's count).` : "";
      // the One Year Early result in words: the Guide's chat reads only this text, not the structured result (Dec 18 2026)
      const ep = body.early_plan, last = ep?.terms?.at(-1), names = xs => xs.join(", ");
      const earlyTxt = (!ep ? "" : ep.unknown ? ` One year early: not known. ${ep.error}` : ep.error ? ` One year early: not possible. ${ep.error}` : ` One year early: possible, finishing ${last ? `${last.kind === "Spring/May" ? "May" : last.kind} ${last.calendar}` : "a year sooner"}; ${ep.approval_terms?.length ? `${names(ep.approval_terms)} ${ep.approval_terms.length > 1 ? "need" : "needs"} the advisor's approval for a heavier load` : "no term needs the advisor's approval for a heavier load"}; ${ep.tuition_terms?.length ? `extra tuition in ${names(ep.tuition_terms)}` : "no extra tuition"}; ${ep.free_courses} elective units left.`) + (ep?.edits_not_included ? " This comparison does not include the student's moves or swaps; to test them, ask for the One Year Early plan itself (strategy early), which keeps them and refuses, with the reason, any move after Year 3." : "");
      const checkedText = body.checked_by_oracle !== true ? "" : body.terms?.length ? " This plan passed an independent check of every major, minor and Core requirement, prerequisites in earlier terms, term offerings, class standing, term loads and the 35-unit total." : " The course list passed an independent check of every major, minor and Core requirement and the unit count. There is no term-by-term schedule, so prerequisite order, term offerings, class standing and term loads were not checked.";
      const headline = halfTxt + (over ? over : upper
        ? `${body.name}${body.track ? " - " + body.track : ""}: AT MOST ${body.free_courses} elective units remaining to reach the 35-unit minimum.${choiceCountText} This is an upper limit, not an estimate: ${why}, so the real number is lower (see the notes below).${second}`
        : `${body.name}${body.track ? " - " + body.track : ""}: ${body.free_courses} elective units remaining to reach the 35-unit minimum.${choiceCountText}`).replace(`${body.name}${body.track ? " - " + body.track : ""}:`, `${body.name}${body.track ? " - " + body.track : ""}${mins}:`) + started + thesisTxt + loadTxt + fewTxt + unplacedTxt + lateTxt + tooMuch + altTxt + certTxt + earlyTxt + checkedText;
      const ovNote = ((body.plan_text || "").match(/^\s*\d+\. (Ask the Registrar: may one course count for both[^\n]*)/m) || [])[1];  // said only when this plan really counts a course twice (Dec 6 2026)
      const overlap = ovNote ? "\n\nOne advisor note asks the Registrar whether a course may count twice; this number assumes yes." : "";
      // unnamed courses are shown by name, never by a made-up number such as INS 901 (Dec 4 2026)
      const shown = Object.entries(body.labels || {}).reduce((t, [c, l]) => t.replace(new RegExp(`\\b${c}\\b`, "g"), l), body.plan_text || "");
      return text(`${body.change_summary ? body.change_summary + "\n\n" : ""}${headline}${body.change_text ? "\n\n" + body.change_text : ""}\n\n${shown}${overlap}`, body);
    });
  }, { serverInfo: { name: "hcplanner", version: "0.1.0" }, instructions: INSTRUCTIONS });
  return handler(request);
}

export { handle as GET, handle as POST };
