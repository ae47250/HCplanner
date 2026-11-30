import { createMcpHandler } from "mcp-handler";
import { z } from "zod";
import { checkRateLimit } from "@vercel/firewall";
import { WIDGET_HTML } from "./widget-html.js";

const FORM_URI = "ui://hcplanner/planner-v10.html";
const FORM_MIME = "text/html;profile=mcp-app";

export const runtime = "nodejs";
export const maxDuration = 60;

function text(message, data, isError = false) {
  return { content: [{ type: "text", text: message }], structuredContent: data, isError };
}

// Match what the model passed ("business", "Business (BA)", "economics-ba", "computer science") to one major id.
function matchMajor(majors, raw) {
  if (!raw) return "";
  const norm = x => String(x).toLowerCase().replace(/\(.*?\)/g, " ").replace(/[^a-z0-9]+/g, " ").replace(/\b(ba|bs|major|degree)\b/g, " ").trim().replace(/\s+/g, " ");
  const q = norm(raw);
  if (!q) return "";
  const exact = majors.find(m => m.id === raw);
  if (exact) return exact.id;
  const same = majors.filter(m => norm(m.name) === q || norm(m.id) === q);
  if (same.length === 1) return same[0].id;
  const starts = majors.filter(m => norm(m.name).startsWith(q) || norm(m.id).startsWith(q));
  return starts.length === 1 ? starts[0].id : "";
}
function majorCandidates(majors, raw) {
  if (!raw || matchMajor(majors, raw)) return [];
  const norm = x => String(x).toLowerCase().replace(/\(.*?\)/g, " ").replace(/[^a-z0-9]+/g, " ").replace(/\b(ba|bs|major|degree)\b/g, " ").trim().replace(/\s+/g, " ");
  const q = norm(raw);
  return q ? majors.filter(m => norm(m.name).includes(q)).map(m => m.id).slice(0, 6) : [];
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

async function getJson(origin, path, init) {
  const response = await fetch(origin + path, init);
  const body = await response.json().catch(() => ({ error: "The planner returned an unreadable answer." }));
  return { ok: response.ok, body };
}

const INSTRUCTIONS = `You are HCplanner, for Hanover College students. Only the HCplanner form makes a plan. Never write a plan, schedule, course list, term-by-term layout or PDF yourself, and never call your own work an HCplanner result. HCplanner plans ONE major (with its concentration) plus the Hanover Core. It does not do minors, double majors, transfer or AP credit, registration, or checking which courses run in a term. If asked, say plainly "HCplanner can't do that yet" and suggest the advisor.
How to work:
1. For the student's first message, call open_planner. Pass only what the student actually said: major, concentration, start year, math placement. Never guess. If they asked a question first, answer it in one or two sentences, then call open_planner. Say you are opening the planner form, never that you will build or check a plan. If they ask for two majors, say HCplanner plans one at a time and open the form for the first one they named.
2. The student checks the answers in the form and presses "Show my plan". Do not ask these questions in chat.
3. The result appears in the card and is shared with you. Answer follow-up questions from it only. For a different major, concentration, term or math level, call open_planner again.
4. Say the plan is a suggestion to confirm with an advisor and the Registrar. If the card says "At most", the real number is lower.
Plain words, short sentences; students are about 18.`;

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
      description: "Show the HCplanner form to the student. Call this for the student's first message (\"start\", \"who are you\", \"what do you do\", a major name, or any planning request), and whenever they want a new or changed plan. Fill in major, track, entry_year and math_placement only with what the student actually said; leave the rest out. The form shows those answers already chosen, and the student checks them and presses Show my plan.",
      inputSchema: z.object({
        major: z.string().optional().describe("Major id, e.g. economics-ba, only if the student named a major"),
        track: z.string().optional().describe("Concentration (track) exactly as the student said it, e.g. Finance; only if they named one"),
        entry_year: z.number().int().min(2026).max(2030).optional().describe("Fall the student starts, 2026 to 2030; only if they said it"),
        math_placement: z.enum(["basic", "precalc", "calc"]).optional().describe("Only if the student said their placement: basic (not taken / not sure), precalc, calc")
      }),
      _meta: { ui: { resourceUri: FORM_URI }, "openai/outputTemplate": FORM_URI, "openai/toolInvocation/invoking": "Opening the planner…", "openai/toolInvocation/invoked": "Planner ready." }
    }, async args => {
      const { ok, body } = await getJson(origin, "/api/majors");
      if (!ok) return text(body.error || "Could not load the majors.", body, true);
      const majors = body.majors.map(m => ({ id: m.id, name: m.name, tracks: m.tracks }));
      const prefill = matchMajor(majors, args.major);
      const candidates = majorCandidates(majors, args.major);
      const m = majors.find(x => x.id === prefill);
      const prefillTrack = m ? matchTrack(m.tracks, args.track, m.name) : "";
      const unmatched = args.track && m && m.tracks.length && !prefillTrack ? ` The concentration "${args.track}" did not match one of: ${m.tracks.join("; ")}. The student picks it in the form.` : "";
      const year = Number.isInteger(args.entry_year) && args.entry_year >= 2026 && args.entry_year <= 2030 ? args.entry_year : null;
      const math = ["basic", "precalc", "calc"].includes(args.math_placement) ? args.math_placement : null;
      return text("The HCplanner form is now showing, with the answers the student gave already chosen. The student checks them, fills in anything missing and presses \"Show my plan\". Do not describe a plan yet. In one short sentence, tell the student to check the form and press Show my plan." + unmatched,
        { majors, prefill_major: prefill, major_candidates: candidates, prefill_track: prefillTrack, prefill_entry_year: year, prefill_math: math });
    });
    server.registerTool("list_majors", {
      title: "List Hanover majors",
      annotations: { readOnlyHint: true, destructiveHint: false, openWorldHint: false },
      description: "List every Hanover College major with its versions (tracks) and whether all of its requirements are counted yet. Use it to answer questions about which majors exist; to plan, call open_planner.",
      inputSchema: z.object({})
    }, async () => {
      const { ok, body } = await getJson(origin, "/api/majors");
      if (!ok) return text(body.error || "Could not list majors.", body, true);
      const lines = body.majors.map(m => `${m.id}: ${m.name}${m.tracks.length ? " | versions: " + m.tracks.join("; ") : ""}${m.fully_modelled ? "" : " | " + m.requirement_lines_not_modelled + " requirement(s) not counted yet"}`);
      return text(lines.join("\n"), body);
    });
    server.registerTool("plan_major", {
      title: "Plan one major",
      annotations: { readOnlyHint: true, destructiveHint: false, openWorldHint: false },
      _meta: { ui: { visibility: ["app"] }, "openai/visibility": "private", "openai/widgetAccessible": true },
      description: "Plan one Hanover major plus the Hanover Core to finish in 35 units, maximizing the free courses left for the student's own choices. Returns the course list, the free-course count, a term-by-term plan and advisor notes. If free_courses_is_overestimate is true, tell the student some requirement lines are not modelled. When free_courses_is_overestimate is true, say \"at most\" and never present the number as exact. Always tell the student to confirm with an advisor and the Registrar. Terms and course order are a suggestion, not a registration plan.",
      inputSchema: z.object({
        major: z.string().describe("Major id from list_majors, e.g. economics-ba"),
        track: z.string().optional().describe("Version of the major, exactly as listed by list_majors; required when the major has versions"),
        math_placement: z.enum(["basic", "precalc", "calc"]).describe("Math placement: basic (default), precalc or calc"),
        major_knowledge_overlap: z.boolean().optional().describe("Whether one course may count toward both the major and a Core Knowledge area (open Registrar question; default false, the conservative number)"),
        entry_year: z.number().int().min(2026).max(2030).describe("Fall term the student starts: 2026 to 2030, for Fall 2026 to Fall 2030"),
        hs_language: z.enum(["none", "some", "three_plus"]).optional().describe("Years of one language in high school: none (0-1), some (2), three_plus (3 or more)")
      })
    }, async args => {
      if (args.entry_year === undefined || args.math_placement === undefined) {
        return text("Do not plan yet. Ask the student two things, in plain words: 1) Which fall do you start? (Fall 2026, Fall 2027, Fall 2028, Fall 2029 or Fall 2030) 2) What level did you get on the math placement test? (I haven't taken it = basic; Precalculus; Calculus). Then call plan_major again with entry_year and math_placement set to their answers.", { needs: ["entry_year", "math_placement"] });
      }
      const { ok, body } = await getJson(origin, "/api/plan", {
        method: "POST", headers: { "content-type": "application/json" },
        body: JSON.stringify({ major: args.major, track: args.track, math: args.math_placement, major_knowledge_overlap: args.major_knowledge_overlap ?? false, entry_year: args.entry_year, hs_language: args.hs_language })
      });
      if (!ok) return text(body.error || "The planner could not run.", body, true);
      const upper = body.free_courses_is_overestimate;
      const second = body.requires_second_major ? " This major also requires a second major in a teaching subject, which is not included." : "";
      const why = body.requirement_lines_not_modelled > 0
        ? `${body.requirement_lines_not_modelled} requirement(s) of this major are not counted yet`
        : "part of what this major requires is not in the plan";
      const over = body.free_courses < 0 ? `${body.name}${body.track ? " - " + body.track : ""}: this plan counts ${body.units_used} units, ${-body.free_courses} more than the 35 needed to graduate, so no classes are left for the student's own choice. The advisor notes explain what is counted; the student should ask the advisor how this fits.` : "";
      const headline = over ? over : upper
        ? `${body.name}${body.track ? " - " + body.track : ""}: AT MOST ${body.free_courses} free courses of 35. This is an upper limit, not an estimate: ${why}, so the real number is lower (see the notes below).${second}`
        : `${body.name}${body.track ? " - " + body.track : ""}: ${body.free_courses} free courses of 35.`;
      const overlap = args.major_knowledge_overlap === true
        ? "\n\nThis number may be higher than you will get. It assumes one course can count toward both the major and a Core Knowledge area, and the catalogue does not say whether that is allowed."
        : "";
      return text(`${headline}${overlap}\n\n${body.plan_text}`, body);
    });
  }, { serverInfo: { name: "hcplanner", version: "0.1.0" }, instructions: INSTRUCTIONS });
  return handler(request);
}

export { handle as GET, handle as POST };
