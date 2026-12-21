// Reminder test: the form and its address (FORM_URI in app/api/mcp/route.js) must change together.
// ChatGPT keeps saved copies of the form by its address, so a changed form under an old address shows students the old form.
// Judging rule, written before the first run:
//   a. the form's fingerprint (SHA-256 of WIDGET_HTML, the built form) with the current FORM_URI must be the LAST line of
//      app/api/mcp/form-versions.json;
//   b. if the fingerprint differs but the address is already on a line: FAIL "form changed, address not bumped";
//   c. if the address is not on any line: FAIL "new address, add its line";
//   d. an address may appear on only one line (so nobody can fix a failure by editing the old fingerprint).
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { WIDGET_HTML } from "../app/api/mcp/widget-html.js";

const root = new URL("../", import.meta.url);
const uri = readFileSync(new URL("app/api/mcp/route.js", root), "utf8").match(/const FORM_URI = "([^"]+)"/)?.[1];
const lines = JSON.parse(readFileSync(new URL("app/api/mcp/form-versions.json", root), "utf8"));
const sha = createHash("sha256").update(WIDGET_HTML).digest("hex");
const add = `  Add this line at the END of app/api/mcp/form-versions.json: { "uri": "${uri}", "sha256": "${sha}" }`;
const fails = [];
const seen = new Set();
for (const l of lines) { if (seen.has(l.uri)) fails.push(`${l.uri} is on two lines of form-versions.json. Old lines must never be edited.`); seen.add(l.uri); }
const same = lines.find(l => l.uri === uri), last = lines[lines.length - 1];
if (!uri) fails.push("Could not find FORM_URI in app/api/mcp/route.js.");
else if (!same) fails.push(`The form address ${uri} is new. Its fingerprint line is missing.\n${add}`);
else if (same.sha256 !== sha) fails.push(`The form changed but FORM_URI is still ${uri}. Change the number in FORM_URI in app/api/mcp/route.js (ChatGPT keeps saved copies by address), then add its line to app/api/mcp/form-versions.json (run this test again: it prints the line).`);
else if (same !== last) fails.push(`FORM_URI ${uri} is not the newest line of form-versions.json (an older address was put back).`);
if (fails.length) { for (const f of fails) console.log("FAIL  " + f); process.exit(1); }
console.log(`PASS  form ${uri} matches its fingerprint (${sha.slice(0, 12)}…), ${lines.length} versions on record`);
