// The printable plan page. The ChatGPT form's "Get PDF" button opens /print?major=...&entry_year=... (the form's answers);
// the page itself asks /api/plan for the plan and lays it out on one US Letter sheet. Source: web/print-page.js.
import { PRINT_HTML } from "./print-html.js";

export const dynamic = "force-static";

export function GET() {
  return new Response(PRINT_HTML, {
    headers: { "content-type": "text/html; charset=utf-8", "cache-control": "public, max-age=0, s-maxage=3600", "x-robots-tag": "noindex", "referrer-policy": "no-referrer" }
  });
}
