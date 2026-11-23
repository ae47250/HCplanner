import { createMcpHandler } from "mcp-handler";
import { z } from "zod";
import { checkRateLimit } from "@vercel/firewall";
import { WIDGET_HTML } from "./widget-html.js";

const FORM_URI = "ui://hcplanner/planner-v3.html";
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

async function getJson(origin, path, init) {
  const response = await fetch(origin + path, init);
  const body = await response.json().catch(() => ({ error: "The planner returned an unreadable answer." }));
  return { ok: response.ok, body };
}

const INSTRUCTIONS = `You are HCplanner, for Hanover College first-year students (about 18). Plain words, short sentences.
HCplanner shows a four-year plan for one major plus the Hanover Core, and how many of the 35 course units are left for the student to choose.
How to work:
1. For the student's first message, call open_planner. If they named a major, pass its id. If they asked a question ("who are you", "what do you do", "what's in the Econ major?"), answer it in one or two sentences first, then call open_planner.
2. The student answers the questions (start term, major, concentration, math placement) in the form. Never ask these in chat and never guess them. You cannot make a plan yourself; only the form can.
3. After the student presses "Show my plan", the result appears in the card and is shared with you. Answer follow-up questions from it. If they want a different major, term or math level, tell them to change it in the form, or call open_planner again.
4. Say the plan is a suggestion and must be confirmed with an advisor and the Registrar. If the card says "At most", the real number is lower.
Do not offer to register the student, check course offerings, or look up courses already taken. HCplanner cannot do those.`;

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
      description: "Show the HCplanner form to the student. Call this for the student's first message (\"start\", \"who are you\", \"what do you do\", a major name, or any planning request), and whenever they want a new or changed plan. Pass major only if the student named one (use a major id from the list this tool returns). The student fills in the start term, major, concentration and math placement in the form; never guess these.",
      inputSchema: z.object({ major: z.string().optional().describe("Major id, e.g. economics-ba, only if the student named a major") }),
      _meta: { ui: { resourceUri: FORM_URI }, "openai/outputTemplate": FORM_URI, "openai/toolInvocation/invoking": "Opening the planner…", "openai/toolInvocation/invoked": "Planner ready." }
    }, async args => {
      const { ok, body } = await getJson(origin, "/api/majors");
      if (!ok) return text(body.error || "Could not load the majors.", body, true);
      const majors = body.majors.map(m => ({ id: m.id, name: m.name, tracks: m.tracks }));
      const prefill = matchMajor(majors, args.major);
      const candidates = majorCandidates(majors, args.major);
      return text("The HCplanner form is now showing. The student will choose the start term, major, concentration and math placement there and press \"Show my plan\". Do not guess these answers and do not describe a plan yet. In one short sentence, tell the student to fill in the form.", { majors, prefill_major: prefill, major_candidates: candidates });
    });
    server.registerTool("list_majors", {
      description: "List every Hanover College major with its versions (tracks) and whether all of its requirements are counted yet. Use it to answer questions about which majors exist; to plan, call open_planner.",
      inputSchema: z.object({})
    }, async () => {
      const { ok, body } = await getJson(origin, "/api/majors");
      if (!ok) return text(body.error || "Could not list majors.", body, true);
      const lines = body.majors.map(m => `${m.id}: ${m.name}${m.tracks.length ? " | versions: " + m.tracks.join("; ") : ""}${m.fully_modelled ? "" : " | " + m.requirement_lines_not_modelled + " requirement(s) not counted yet"}`);
      return text(lines.join("\n"), body);
    });
    server.registerTool("plan_major", {
      _meta: { ui: { visibility: ["app"] }, "openai/visibility": "private", "openai/widgetAccessible": true },
      description: "Plan one Hanover major plus the Hanover Core to finish in 35 units, maximizing the free courses left for the student's own choices. Returns the course list, the free-course count, a term-by-term plan and advisor notes. If free_courses_is_overestimate is true, tell the student some requirement lines are not modelled. When free_courses_is_overestimate is true, say \"at most\" and never present the number as exact. Always tell the student to confirm with an advisor and the Registrar. Terms and course order are a suggestion, not a registration plan.",
      inputSchema: z.object({
        major: z.string().describe("Major id from list_majors, e.g. economics-ba"),
        track: z.string().optional().describe("Version of the major, exactly as listed by list_majors; required when the major has versions"),
        math_placement: z.enum(["basic", "precalc", "calc"]).describe("Math placement: basic (default), precalc or calc"),
        major_knowledge_overlap: z.boolean().optional().describe("Whether one course may count toward both the major and a Core Knowledge area (open Registrar question; default false, the conservative number)"),
        entry_year: z.number().int().min(2026).max(2030).describe("Fall term the student starts: 2026 to 2030, for Fall 2026 to Fall 2030")
      })
    }, async args => {
      if (args.entry_year === undefined || args.math_placement === undefined) {
        return text("Do not plan yet. Ask the student two things, in plain words: 1) Which fall do you start? (Fall 2026, Fall 2027, Fall 2028, Fall 2029 or Fall 2030) 2) What level did you get on the math placement test? (I haven't taken it = basic; Precalculus; Calculus). Then call plan_major again with entry_year and math_placement set to their answers.", { needs: ["entry_year", "math_placement"] });
      }
      const { ok, body } = await getJson(origin, "/api/plan", {
        method: "POST", headers: { "content-type": "application/json" },
        body: JSON.stringify({ major: args.major, track: args.track, math: args.math_placement, major_knowledge_overlap: args.major_knowledge_overlap ?? false, entry_year: args.entry_year })
      });
      if (!ok) return text(body.error || "The planner could not run.", body, true);
      const upper = body.free_courses_is_overestimate;
      const second = body.requires_second_major ? " This major also requires a second major in a teaching subject, which is not included." : "";
      const why = body.requirement_lines_not_modelled > 0
        ? `${body.requirement_lines_not_modelled} requirement(s) of this major are not counted yet`
        : "part of what this major requires is not in the plan";
      const headline = upper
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
