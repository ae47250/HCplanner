import { createMcpHandler } from "mcp-handler";
import { checkRateLimit } from "@vercel/firewall";
import { guideSchema, toolSchema, PRINT_ERROR } from "../../../web/econ-guide-schema.js";
import { WIDGET_HTML } from "./widget-html.js";
const URI = "ui://econ-guide/print-v1.html", MIME = "text/html;profile=mcp-app";
const instructions = "Use open_econ_guide to open a printable view of the student's finished economics guide.";
const serverInfo = { name: "econ-guide", version: "0.1.0" };
export const runtime = "nodejs";
export const maxDuration = 30;
async function handle(request) {
  try {
    const { rateLimited } = await checkRateLimit("econ-mcp", { request, timeout: 2000 });
    if (rateLimited) return Response.json({ error: "Too many requests. Try again shortly." }, { status: 429 });
  } catch { /* No rule configured: allow, as in HCplanner. */ }
  try {
    if (request.method === "POST") {
      const d = await request.clone().json();
      if (d && !Array.isArray(d) && d.method === "server/discover") return Response.json({ jsonrpc: "2.0", id: d.id, result: {
        supportedVersions: ["2026-07-28"], capabilities: { tools: { listChanged: true }, resources: {} }, instructions,
        _meta: { "io.modelcontextprotocol/serverInfo": serverInfo }, ttlMs: 0, cacheScope: "private", resultType: "complete"
      } });
    }
  } catch {}
  const origin = new URL(request.url).origin;
  const handler = createMcpHandler(server => {
    server.registerResource("econ-card", URI, { mimeType: MIME }, async () => ({ contents: [{ uri: URI, mimeType: MIME, text: WIDGET_HTML, _meta: { ui: { prefersBorder: true } } }] }));
    server.registerTool("open_econ_guide", {
      description: "Opens a card with a button that shows the student's finished economics guide as a printable 3-page page.",
      inputSchema: toolSchema, annotations: { readOnlyHint: true, destructiveHint: false, openWorldHint: false },
      _meta: { ui: { resourceUri: URI }, "openai/outputTemplate": URI }
    }, async guide => {
      const result = guideSchema.safeParse(guide);
      return !result.success
        ? { isError: true, content: [{ type: "text", text: PRINT_ERROR + result.error.issues.map(issue => issue.code === "custom" ? issue.message : `${issue.path.join(".")}: ${issue.message}`).join("; ") }] }
        : { content: [{ type: "text", text: "Print view ready." }], structuredContent: { guide, print_url: `${origin}/econ-print` } };
    });
  }, { serverInfo, instructions, telemetry: false, verboseLogs: false });
  return handler(request);
}
export { handle as GET, handle as POST };
