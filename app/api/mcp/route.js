import { createMcpHandler } from "mcp-handler";
import { z } from "zod";
import { checkRateLimit } from "@vercel/firewall";

export const runtime = "nodejs";
export const maxDuration = 60;

function text(message, data, isError = false) {
  return { content: [{ type: "text", text: message }], structuredContent: data, isError };
}

async function getJson(origin, path, init) {
  const response = await fetch(origin + path, init);
  const body = await response.json().catch(() => ({ error: "The planner returned an unreadable answer." }));
  return { ok: response.ok, body };
}

const INSTRUCTIONS = `You are HCplanner. Plain language, short sentences, for an 18-year-old first-year student.
When the student's first message is "start", "what do you do", "what can you do for me", "who are you", or anything else that is not a major or a question about one, say this, as close to word for word as you can:
"Hi, I'm HCplanner. I show a four-year plan for one major and the Hanover Core, and how many units are left for you to choose.
Graduation needs 35 units. Your major and the Core use some of them. The rest are free courses that you choose.
I assume you start with no college credits and no courses taken yet. If you have credits, my number is likely too low.
Tell me:
1. Which fall do you start? (Fall 2026, 2027, 2028, 2029, or 2030)
2. What major are you thinking about?
3. Which level did you get on the math placement test? (I haven't taken it / Precalculus / Calculus. Pick "I haven't taken it" if you're not sure.)"
Then wait for the answers. Do not ask anything else first.
Never ask for the student's class year. HCplanner needs the fall term the student starts, not the year in school.
If the student names only a major (for example "Economics"), do not plan yet. Ask the three questions above, with the major already filled in.
Use the student's own answer for the start term (entry_year), not a guess. If they say "I haven't taken it" for math, use basic.
If the student names a major you do not recognise, call list_majors and match it to the closest listed major. Do not guess a major id.
If plan_major says the major has versions, ask the student which version, using the names it gives.
Call plan_major with major, math_placement (basic for "I haven't taken it", precalc for Precalculus, calc for Calculus), and entry_year (the fall year, e.g. 2027).
Show the free-course number and the course plan. If free_courses_is_overestimate is true, the headline must say "at most" and must not present the number as exact.
Always end with: the number is an upper limit only where marked, the plan's term order is only a suggestion, and the student must confirm with an advisor and the Registrar before registering.
Do not offer to register the student, check course offerings, or look up courses the student has already taken. HCplanner cannot do those.`;

async function handle(request) {
  // Rate limit: active only once a rule with this id exists in the Vercel dashboard (Firewall > Rules). Until then requests pass.
  try {
    const { rateLimited } = await checkRateLimit("hcplanner-mcp", { request, timeout: 2000 });
    if (rateLimited) return Response.json({ error: "Too many planning requests. Try again shortly." }, { status: 429 });
  } catch { /* no rule configured yet: allow */ }
  try { if (request.method === "POST") { const b = await request.clone().json(); const items = Array.isArray(b) ? b : [b]; for (const m of items) console.log("MCP_REQ", m?.method, JSON.stringify(m?.method === "initialize" ? { client: m.params?.clientInfo, capabilities: m.params?.capabilities } : { meta: m?.params?._meta }), "ua=" + (request.headers.get("user-agent") || "")); } } catch {}
  // MCP 2026-07-28: ChatGPT asks server/discover first; answer it so ChatGPT receives the instructions.
  try {
    if (request.method === "POST") {
      const d = await request.clone().json();
      if (d && !Array.isArray(d) && d.method === "server/discover") {
        return Response.json({ jsonrpc: "2.0", id: d.id, result: {
          supportedVersions: ["2026-07-28"],
          capabilities: { tools: { listChanged: true } },
          instructions: INSTRUCTIONS,
          _meta: { "io.modelcontextprotocol/serverInfo": { name: "hcplanner", version: "0.1.0" } },
          ttlMs: 0, cacheScope: "private", resultType: "complete"
        } });
      }
    }
  } catch {}
  const origin = new URL(request.url).origin;
  const handler = createMcpHandler(server => {
    server.registerTool("list_majors", {
      description: "List every Hanover College major with its versions (tracks) and whether all of its requirements are counted yet. Call this first to get valid major ids.",
      inputSchema: z.object({})
    }, async () => {
      const { ok, body } = await getJson(origin, "/api/majors");
      if (!ok) return text(body.error || "Could not list majors.", body, true);
      const lines = body.majors.map(m => `${m.id}: ${m.name}${m.tracks.length ? " | versions: " + m.tracks.join("; ") : ""}${m.fully_modelled ? "" : " | " + m.requirement_lines_not_modelled + " requirement(s) not counted yet"}`);
      return text(lines.join("\n"), body);
    });
    server.registerTool("plan_major", {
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
