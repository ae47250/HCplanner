import { PRINT_HTML } from "./print-html.js";
export function GET() { return new Response(PRINT_HTML, { headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "Referrer-Policy": "no-referrer" } }); }
