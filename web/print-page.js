// The printable plan page (served at /print). The "Get PDF" button in the ChatGPT form opens it with the form's answers in the
// address; this page asks the planner for the same plan (POST /api/plan, the same call the ChatGPT tool makes) and lays it out
// as one US Letter sheet. The student presses Print and chooses "Save as PDF". ChatGPT cannot save files itself.
// Layout: the one-page template agreed Dec 6 2026 (summary numbers, next step, four-year grid with a letter on every course so it
// reads in black and white, programs and Core checklists, top notes, "not an official degree audit" footer).
import { termRows, awayBlock, notPlaced, courseKinds, courseRows, planNoteGroups } from "./plan-parse.js";

const css = `
  :root { color-scheme: light; --ink:#16191d; --mute:#555b62; --rule:#c9ced4; --maj:#0b6b3a; --majbg:#e3f1e9; --core:#1f4fbf; --corebg:#e6edfb;
    --min:#7a3fa0; --minbg:#f1e8f7; --cert:#a85a00; --certbg:#fbeedd; --free:#6b7178; }
  * { box-sizing: border-box; }
  body { margin: 0; background: #e9ecef; color: var(--ink); font: 13px/1.32 system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif; }
  .bar { max-width: 8.5in; margin: 0 auto; padding: 18px 16px 6px; }
  .bar h1 { font-size: 24px; line-height: 1.15; margin: 0 0 6px; }
  .bar p { margin: 4px 0; font-size: 15px; max-width: 68ch; }
  .bar button { margin: 10px 0 4px; padding: 10px 20px; font: inherit; font-size: 16px; font-weight: 700; border: 0; border-radius: 999px; background: #0b6b3a; color: #fff; cursor: pointer; }
  .bar button:disabled { opacity: .5; cursor: default; }
  .scroll { overflow-x: auto; padding: 10px 0 40px; }
  .paper { background: #fff; width: 8.5in; min-height: 11in; margin: 0 auto; padding: .4in; box-shadow: 0 1px 2px rgba(0,0,0,.15), 0 10px 30px rgba(0,0,0,.18); }
  .sheet { width: 7.7in; }
  .hd { display: flex; justify-content: space-between; gap: 16px; border-bottom: 2px solid var(--ink); padding-bottom: 5px; }
  .hd h2 { font-size: 20px; line-height: 1.12; margin: 0; }
  .hd .sub { color: var(--mute); font-size: 12px; margin-top: 2px; }
  .hd .right { text-align: right; font-size: 12px; color: var(--mute); white-space: nowrap; }
  .answer { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 8px; margin: 8px 0; }
  .stat { border: 1px solid var(--rule); border-radius: 6px; padding: 5px 8px; }
  .stat b { display: block; font-size: 21px; line-height: 1.1; }
  .stat span { font-size: 12px; color: var(--mute); }
  .stat.key { border: 2px solid var(--maj); }
  .box { border-left: 4px solid var(--ink); background: #f3f4f5; padding: 4px 9px; margin: 0 0 5px; font-size: 12.5px; }
  .box strong { display: block; }
  .box ul { margin: 2px 0 0; padding-left: 16px; }
  .box.warn { border-left-color: #b26a00; background: #fdf5e6; }
  h3 { font-size: 13.5px; margin: 7px 0 3px; }
  /* Courses-by-term grid, styled after EconPlanner's Dec 6 2026 redesign: light header over a rule, no cell boxes or stripes,
     each course a small card (code on top, full title below, colored stripe on the left), dashed cards for open places. */
  table.grid { width: 100%; border-collapse: collapse; table-layout: fixed; font-size: 12px; }
  .grid th { text-align: left; font-weight: 700; font-size: 10.5px; letter-spacing: .5px; text-transform: uppercase; color: #244e79; padding: 2px 5px 3px; border-bottom: 1.5px solid #244e79; }
  .grid th:first-child { width: 58px; }
  .grid td { vertical-align: top; border-bottom: 1px solid #e1e7ee; padding: 3px 3px; }
  .grid tbody tr:last-child > td { border-bottom: 0; }
  .grid td.yr { font-weight: 700; color: #244e79; padding-top: 5px; }
  .grid td.yr small { display: block; font-weight: 400; color: var(--mute); }
  .grid td.none { color: #b5c0cc; padding-top: 5px; }
  .grid td.wide { font-size: 12px; }
  .c { display: block; border: 1px solid var(--rule); border-left: 3px solid var(--ink); border-radius: 3px; padding: 1px 4px 1px 5px; margin: 0 0 2px; line-height: 1.2; font-weight: 700; overflow-wrap: anywhere; }
  .c i { font-style: normal; font-weight: 800; font-size: 10px; float: right; margin-left: 4px; }
  .c em { display: block; font-style: normal; font-weight: 400; font-size: 10.5px; line-height: 1.15; color: #4a5560; }
  /* crowded plans: the title moves up beside the code on one line (cut with "…" if long), so the page does not have to shrink as far */
  .compact .c { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .compact .c em { display: inline; margin-left: 4px; }
  .c.major { background: var(--majbg); border-color: #b9dcc7; border-left-color: var(--maj); }
  .c.core { background: var(--corebg); border-color: #c3d2f2; border-left-color: var(--core); }
  .c.minor { background: var(--minbg); border-color: #dcc7ea; border-left-color: var(--min); }
  .c.cert { background: var(--certbg); border-color: #efd2ad; border-left-color: var(--cert); }
  .c.sem { background: #fff; border-left-color: var(--ink); }
  .c.free { background: #fff; border-style: dashed; border-left: 3px solid #9fb3c8; color: var(--mute); font-weight: 400; }
  .tot { display: block; font-size: 10px; line-height: 1.1; color: var(--mute); }
  .legend { display: flex; flex-wrap: wrap; gap: 4px 12px; font-size: 11px; color: var(--mute); margin: 4px 0 0; }
  .legend .c { display: inline-block; margin: 0 2px 0 0; padding: 0 5px; font-weight: 400; }
  .two { display: grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 14px; }
  ul.chk { list-style: none; margin: 0; padding: 0; font-size: 11.5px; line-height: 1.28; }
  ul.chk li { padding: 1px 0 1px 17px; position: relative; border-bottom: 1px dotted var(--rule); }
  ul.chk li::before { content: "\\2713"; position: absolute; left: 2px; color: var(--maj); font-weight: 700; }
  ol.notes { margin: 0; padding-left: 18px; font-size: 11.5px; line-height: 1.28; }
  ol.notes li { margin: 0 0 2px; }
  .more { font-size: 11.5px; color: var(--mute); margin: 3px 0 0; }
  .ft { margin-top: 8px; border-top: 1px solid var(--rule); padding-top: 4px; font-size: 11px; color: var(--mute); display: flex; flex-wrap: wrap; justify-content: space-between; gap: 2px 14px; }
  .msg { max-width: 8.5in; margin: 0 auto; padding: 0 16px; font-size: 15px; }
  .err { color: #b3261e; font-weight: 600; }
  @page { size: letter; margin: .4in; }
  @media print {
    body { background: #fff; }
    .bar, .msg { display: none; }
    .scroll { overflow: visible; padding: 0; }
    .paper { box-shadow: none; width: auto; min-height: 0; margin: 0; padding: 0; zoom: 1 !important; }
    * { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
    .grid tr, .stat, .box, ul.chk li, ol.notes li { break-inside: avoid; }
  }
`;

const style = document.createElement("style");
style.textContent = css;
document.head.append(style);

const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const cap = (x) => x ? x.charAt(0).toUpperCase() + x.slice(1) : "";

document.body.innerHTML = `
  <header class="bar">
    <h1>Your HCplanner plan, ready to print</h1>
    <p>Press <b>Print or save as PDF</b>. In the print window, choose <b>Save as PDF</b> as the printer (on an iPhone or iPad: Share, then Print). The plan fits on one page.</p>
    <button id="print" disabled>Print or save as PDF</button>
  </header>
  <p class="msg" id="msg">Building your plan…</p>
  <div class="scroll" id="paperbox" hidden><div class="paper"><main class="sheet" id="sheet" aria-label="Your plan"></main></div></div>`;
const $ = (id) => document.getElementById(id);
$("print").addEventListener("click", () => window.print());

// The form's answers, from the address (the names plan_major uses).
function readArgs() {
  const q = new URLSearchParams(location.search);
  const str = (k, max = 600) => (q.get(k) || "").trim().slice(0, max) || undefined;
  const num = (k) => (q.get(k) !== null && q.get(k) !== "" && Number.isFinite(Number(q.get(k))) ? Number(q.get(k)) : undefined);
  return {
    major: str("major", 80), track: str("track", 120), major2: str("major2", 80), track2: str("track2", 120),
    math_placement: ["basic", "precalc", "calc"].includes(q.get("math_placement")) ? q.get("math_placement") : "basic",
    entry_year: num("entry_year") ?? 2026, hs_language: ["none", "some", "three_plus"].includes(q.get("hs_language")) ? q.get("hs_language") : undefined,
    minors: (q.get("minors") || "").split(",").map((x) => x.trim()).filter(Boolean).slice(0, 2),
    certificate: str("certificate", 80), completed: str("completed"), transfer_units: num("transfer_units"),
    next_year: num("next_year"), next_term: ["Fall", "Winter", "Spring"].includes(q.get("next_term")) ? q.get("next_term") : undefined,
    hanover_start: num("hanover_start"), transfer_core: str("transfer_core", 200), transfer_courses: str("transfer_courses")
  };
}

const AREAS = [["LA", "Literary and Artistic (LA)"], ["HS", "Historical and Social (HS)"], ["PP", "Philosophical (PP)"],
  ["RP", "Religious (RP)"], ["SM/SL", "Science and math (SM/SL)"], ["WL", "World Languages (WL)"]];
const SKILLS = [["W1", "Writing 1 (W1)"], ["W2", "Writing 2 (W2)"], ["S", "Speaking (S)"], ["CP", "Cultural Perspectives (CP)"], ["QL", "Quantitative Literacy (QL)"], ["HW", "Health and Wellness (HW)"]];
const LETTER = { major: "M", minor: "Mi", cert: "Ce", core: "C", sem: "S", free: "F" };
// A long note is cut after the sentence that passes about 260 characters; the whole note stays in the planner's Fine print.
function short(n, max = 220) {
  if (n.length <= max + 40) return n;
  const cut = n.slice(0, max).lastIndexOf(". ");
  const end = n.indexOf(". ", max);
  const at = cut > 120 ? cut + 1 : end > 0 && end < max + 120 ? end + 1 : max;
  return n.slice(0, at).trim() + " … (full note in the planner)";
}

function render(d, args) {
  const LABELS = d.labels || {}, TITLES = d.titles || {};
  const shown = (c) => LABELS[c] || c;
  const shownText = (s) => String(s).replace(/\b[A-Z]{2,5} 9\d\d\b/g, shown);
  const t = d.plan_text || "";
  const rows = termRows(t), kinds = courseKinds(t), table = courseRows(t), groups = planNoteGroups(t, shownText);
  const away = awayBlock(t), left = notPlaced(t);
  const piece = /^(.*) \((\d+)\/(\d+)\)$/;
  const base = (c) => (piece.test(c) ? c.match(piece)[1] : c);
  const kindOf = (c) => (c === "FY 101" ? "sem" : kinds[base(c)] || (/ 9\d\d$/.test(base(c)) ? "major" : "core"));

  // header
  const progs = [d.major2_name ? `${d.major2_name}${d.track2 ? " – " + d.track2 : ""}` : "", ...(d.minor_names || []).map((m) => m + " minor"), d.certificate_name || ""].filter(Boolean);
  const title = `${d.name}${d.track ? " – " + d.track : ""}`;
  const [ntYear, ntTerm] = String(d.next_term || "1:Fall").split(":");
  const started = ntYear !== "1" || ntTerm !== "Fall";
  const today = new Date().toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric" });
  const sub = [`Hanover College`, `2026-27 catalogue`, `starts Fall ${args.entry_year}`, started ? `planned from Year ${ntYear} ${ntTerm === "Spring" ? "Spring/May" : ntTerm}` : "",
    progs.length ? "with " + progs.join(" and ") : "no minor"].filter(Boolean).join(" · ");

  // summary numbers
  const upper = d.free_courses_is_overestimate, fc = Number(d.free_courses);
  const termsLeft = 12 - ((Number(ntYear) - 1) * 3 + ({ Fall: 0, Winter: 1, Spring: 2 }[ntTerm] || 0));
  const stat1 = fc < 0 ? `<b>None</b><span>no classes left for your own choice: the plan needs ${esc(-fc)} more units than the 35</span>`
    : `<b>${upper ? "At most " : ""}${esc(d.free_courses)}</b><span>classes of the 35 are your own choice${upper ? " (the real number is lower)" : ""}</span>`;
  const used = [d.major2_name ? "majors" : "major", (d.minor_names || []).length ? ((d.minor_names || []).length > 1 ? "minors" : "minor") : "", d.certificate_name ? "certificate" : ""].filter(Boolean);
  const stat2 = `<b>${esc(d.units_used)}</b><span>units used by your ${used.join(", ")} and the Hanover Core</span>`;
  const stat3 = `<b>${termsLeft}</b><span>${started ? "terms left" : "terms"}: Fall, Winter and Spring/May${started ? "" : " for 4 years"}</span>`;

  // next step: the plan's own "Do before you register" notes
  const now = groups.groups.find((g) => /^Do before you register/.test(g.head));
  const rest = groups.groups.filter((g) => g !== now && !/^How this plan was built/.test(g.head));
  const nextHtml = `<div class="box"><strong>Your next step</strong>${groups.status ? `${esc(groups.status.replace(/\s*Start with the notes under .*$/, ""))} ` : ""}${now ? now.items.slice(0, 2).map((n) => esc(short(n, 280))).join(" ") : "Take this plan to your advisor before you register."}</div>`;

  // warnings the form shows as banners, in short form
  const warn = [];
  if (upper) warn.push("This planner does not count every requirement of this major yet, so expect fewer free choices than shown.");
  if (d.if_core_overlap_allowed) warn.push(`Read the cautious way, this plan ${fc < 0 ? "needs more than 35 units" : "does not fit in four years"}. If the Registrar lets a course count for both a program and the Core, ${Number(d.if_core_overlap_allowed.free_courses) < 0 ? `it still needs ${-Number(d.if_core_overlap_allowed.free_courses)} more units than the 35` : `it leaves ${d.if_core_overlap_allowed.free_courses} classes of your choice`}.`);
  if (d.needs_minor) warn.push("This major also needs a minor. The plan holds 5 places for it, shown as Minor course.");
  if (d.requires_second_major) warn.push("This major also needs a second major in a teaching subject, which this plan does not include.");
  if (d.needs_overload) warn.push("This plan fits in four years only with some terms above the normal 4 units (advisor approval needed).");
  if (Number(d.over_four_years) > 0) warn.push(`These programs need about ${d.over_four_years} more units than fit in four years at a normal load.`);
  if (d.total_units_beyond_35) warn.push(`This plan totals about ${d.total_units_beyond_35} units, more than the 35 minimum.`);
  if (d.certificate_name) warn.push(`${d.certificate_name.replace(" (certificate)", "")} certificate: you must be accepted into the program; its workshops and paid internship are not in this plan.`);
  if (away) warn.push("Year 1 is a suggested order: confirm it with the Nursing director.");
  if ((d.completed || []).length || d.transfer_units || (d.transfer_core || []).length)
    warn.push(`Counted as done: ${[...new Set((d.completed || []).map(shown))].join(", ") || "none"}${d.transfer_units ? ` plus ${d.transfer_units} unit(s) of other credit` : ""}${(d.transfer_core || []).length ? ` and transfer credit for Core areas (${d.transfer_core.join(", ")})` : ""}. The grid shows only what is still to take.`);
  const warnHtml = warn.length ? `<div class="box warn"><strong>Important</strong><ul>${warn.map((w) => `<li>${esc(w)}</li>`).join("")}</ul></div>` : "";

  // the four-year grid
  const chip = (c) => {
    const k = kindOf(c), b = base(c), lesson = piece.test(c) && / 9\d\d$/.test(b);
    const label = lesson ? shown(b) : shown(c);
    const ttl = LABELS[b] ? "" : cap(TITLES[b] || "");
    return `<span class="c ${k}"><i>${LETTER[k]}</i>${esc(label)}${ttl ? `<em>${esc(ttl)}</em>` : ""}</span>`;
  };
  const cell = (r) => {
    if (!r) return `<td class="none">&ndash;</td>`;
    const free = r.freeUnits > 0.001 ? `<span class="c free">Your choice: ${r.freeUnits} unit${r.freeUnits === 1 ? "" : "s"}</span>` : "";
    // placeholders in a row ("Minor course 3 of 5", "4 of 5", "5 of 5") share one line: "Minor course 3-5 of 5"
    const parts = [];
    for (const c of r.courses) {
      const lab = LABELS[base(c)] && !piece.test(c) ? shown(c) : "", m = lab.match(/^(.*) (\d+) of (\d+)$/), prev = parts[parts.length - 1];
      if (m && prev && prev.m && prev.m[1] === m[1] && prev.m[3] === m[3] && Number(m[2]) === prev.to + 1) { prev.to = Number(m[2]); continue; }
      parts.push({ c, m, to: m ? Number(m[2]) : 0 });
    }
    const chips = parts.map((p) => p.m && p.to > Number(p.m[2]) ? `<span class="c ${kindOf(p.c)}"><i>${LETTER[kindOf(p.c)]}</i>${esc(`${p.m[1]} ${p.m[2]}-${p.to} of ${p.m[3]}`)}</span>` : chip(p.c));
    if (!chips.length && !free) return `<td class="none">&ndash;</td>`;
    return `<td>${chips.join("")}${free}${r.units !== null && r.units > r.load + 0.001 ? `<span class="tot">${r.units} units (normal load ${r.load})</span>` : ""}</td>`;
  };
  const years = [1, 2, 3, 4].map((y) => {
    const yr = `<td class="yr">Year ${y}<small>${args.entry_year + y - 1}&ndash;${String(args.entry_year + y).slice(2)}</small></td>`;
    if (away && y >= away.from && y <= away.to) return y === away.from ? `<tr>${yr.replace("Year " + y, `Years ${away.from}-${away.to}`)}<td colspan="3" class="wide"><b>${esc(away.where)}:</b> ${esc(away.text)}</td></tr>` : "";
    const r = rows.filter((x) => x.year === y);
    if (!r.length) return "";
    return `<tr>${yr}${["Fall", "Winter", "May"].map((tn) => cell(r.find((x) => x.term === tn))).join("")}</tr>`;
  }).join("");
  const leftHtml = left.length ? `<tr><td class="yr">Not yet placed</td><td colspan="3">${left.map(chip).join("")}These do not fit in the Hanover terms at a normal load.</td></tr>` : "";
  const present = new Set(rows.flatMap((r) => r.courses.map(kindOf)));
  const legend = `<div class="legend"><span><span class="c major">M</span>Major</span>${present.has("minor") ? `<span><span class="c minor">Mi</span>Minor</span>` : ""}${present.has("cert") ? `<span><span class="c cert">Ce</span>Certificate</span>` : ""}<span><span class="c core">C</span>Hanover Core</span>${present.has("sem") ? `<span><span class="c sem">S</span>First-Year Seminar</span>` : ""}<span><span class="c free">Your choice</span>${present.has("free") ? `<span class="c free">F</span>` : ""}free elective</span><span>Letters print in black and white too. Core courses are one example choice; a term's free units can go to any class.</span></div>`;
  const gridHtml = rows.length || away
    ? `<h3>Courses by term</h3><table class="grid"><thead><tr><th>Year</th><th>Fall</th><th>Winter</th><th>Spring/May</th></tr></thead><tbody>${years}${leftHtml}</tbody></table>${legend}`
    : `<div class="box warn"><strong>No term-by-term plan</strong>${/No term plan: this pathway has its own sequence/.test(t) ? "This program has its own course sequence. Ask your advisor." : "No four-year schedule fits this plan. Talk to your advisor."}</div>`;

  // checklists: courses for each program, and the Hanover Core areas covered
  const order = [d.name, d.major2_name, ...(d.minor_names || []).map((m) => m + " minor"), d.certificate_name].filter(Boolean);
  const byProg = new Map(order.map((p) => [p, []]));
  const findMinor = (part) => {
    const head = part.replace(/^minor /, "").split(":")[0].trim();
    const m = (d.minor_names || []).find((n) => n.startsWith(head) || head.startsWith(n));
    return m ? m + " minor" : (d.minor_names || []).length === 1 ? d.minor_names[0] + " minor" : null;
  };
  const sameName = (txt, name) => { const head = txt.split(":")[0].split(" - ")[0].trim(); return !!head && (name.startsWith(head) || head.startsWith(name)); };
  for (const r of table) {
    if (!r.slot) continue;
    const progsOf = new Set();
    for (const part of r.slot.split(",").map((x) => x.trim()).filter(Boolean)) {
      if (/^minor /.test(part)) progsOf.add(findMinor(part) || order[0]);
      else if (/^certificate/.test(part) && d.certificate_name) progsOf.add(d.certificate_name);
      else if (/^major /.test(part) && d.major2_name && sameName(part.slice(6), d.major2_name) && !sameName(part.slice(6), d.name)) progsOf.add(d.major2_name);
      else progsOf.add(d.name);
    }
    for (const p of progsOf) { if (!byProg.has(p)) byProg.set(p, []); if (!byProg.get(p).includes(shown(r.code))) byProg.get(p).push(shown(r.code)); }
  }
  const progHtml = [...byProg].filter(([, cs]) => cs.length).map(([p, cs]) => `<li><b>${esc(p)}</b> (${cs.length}): ${esc(cs.join(", "))}</li>`).join("");
  const areaOf = (code) => (code === "SM" || code === "SL" || code === "SM/SL" ? "SM/SL" : code);
  const coreHtml = AREAS.map(([k, name]) => {
    const cs = table.filter((r) => r.knowledge.some((x) => areaOf(x) === k)).map((r) => shown(r.code));
    return cs.length ? `<li><b>${esc(name)}:</b> ${esc(cs.join(", "))}</li>` : "";
  }).join("") + (() => {
    const sk = SKILLS.map(([k, name]) => { const cs = table.filter((r) => r.skills.includes(k)).map((r) => shown(r.code)); return cs.length ? `${name} ${cs.join(", ")}` : ""; }).filter(Boolean);
    return sk.length ? `<li><b>Skills:</b> ${esc(sk.join("; "))}</li>` : "";
  })() + ((d.transfer_core || []).length ? `<li><b>Transfer credit:</b> ${esc(d.transfer_core.join(", "))}</li>` : "");
  const checks = progHtml || coreHtml ? `<div class="two"><section><h3>Courses for your programs</h3><ul class="chk">${progHtml || "<li>None listed</li>"}</ul></section><section><h3>Hanover Core covered</h3><ul class="chk">${coreHtml || "<li>None listed</li>"}</ul></section></div>` : "";

  // notes: the first four after "Do before you register", leaving out "How this plan was built"
  const all = rest.flatMap((g) => g.items).map((n) => short(n));
  const top = all.slice(0, 3);
  const total = groups.groups.reduce((n, g) => n + g.items.length, 0) - (now ? Math.min(2, now.items.length) : 0);
  const moreN = total - top.length;
  const notesHtml = (top.length ? `<h3>Notes for you and your advisor</h3><ol class="notes">${top.map((n) => `<li>${esc(n)}</li>`).join("")}</ol>` : "")
    + (moreN > 0 ? `<p class="more">${moreN} more note${moreN === 1 ? "" : "s"}, including how this plan was built, ${moreN === 1 ? "is" : "are"} in the planner under Fine print.</p>` : "");

  $("sheet").innerHTML = `
    <div class="hd"><div><h2>${esc(title)}: ${started ? "plan for the rest of college" : "four-year plan"}</h2><div class="sub">${esc(sub)}</div></div>
      <div class="right">Made by HCplanner, ${esc(today)}<br>Student: ______________________</div></div>
    <section class="answer" aria-label="Summary"><div class="stat key">${stat1}</div><div class="stat">${stat2}</div><div class="stat">${stat3}</div></section>
    ${nextHtml}${warnHtml}${gridHtml}${checks}${notesHtml}
    <div class="ft"><span>Not an official degree audit. Confirm every term with your advisor and the Registrar.</span><span>Order of classes is a suggestion.</span></div>`;
  document.title = `HCplanner plan: ${title}`;
}

// Shrink the sheet just enough to fit one Letter page (7.7 x 10.2 inches inside 0.4-inch margins). The screen shows the same size.
const PAGE_W = 7.7 * 96, PAGE_H = 10.2 * 96 - 6, COMPACT_BELOW = 0.75;
function fit() {
  const s = $("sheet");
  const shrink = () => {
    let z = 1;
    for (let i = 0; i < 8; i++) {
      s.style.zoom = z; s.style.width = PAGE_W / z + "px";
      const h = s.getBoundingClientRect().height;
      if (h <= PAGE_H + 0.5) break;
      z = Math.max(0.55, z * (PAGE_H / h) * 0.995);
      if (z === 0.55) { s.style.zoom = z; s.style.width = PAGE_W / z + "px"; break; }
    }
    return z;
  };
  s.classList.remove("compact");
  let z = shrink();
  // course cards put the title on its own line; if that would make the page shrink a lot, put titles beside the codes instead
  if (z < COMPACT_BELOW) { s.classList.add("compact"); z = shrink(); }
  s.dataset.zoom = String(Math.round(z * 1000) / 1000);
}

async function main() {
  const args = readArgs();
  if (!args.major) { $("msg").innerHTML = `<span class="err">No plan to show.</span> Open this page with the Get PDF button under your plan in the HCplanner form.`; return; }
  try {
    const res = await fetch("/api/plan", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({
      major: args.major, track: args.track, major2: args.major2 || null, track2: args.track2 || null, math: args.math_placement, major_knowledge_overlap: false,
      entry_year: args.entry_year, hs_language: args.hs_language, minors: args.minors, certificate: args.certificate || null, completed: args.completed || null,
      transfer_units: args.transfer_units || 0, next_year: args.next_year ?? null, next_term: args.next_term ?? null, hanover_start: args.hanover_start ?? null,
      transfer_core: args.transfer_core || null, transfer_courses: args.transfer_courses || null }) });
    const d = await res.json().catch(() => ({ error: "The planner returned an unreadable answer." }));
    if (!res.ok || d.error) { $("msg").innerHTML = `<span class="err">${esc(d.error || "The planner could not run.")}</span> Go back to the form and press Show my plan again.`; return; }
    render(d, args);
    $("paperbox").hidden = false;
    $("msg").hidden = true;
    if (document.fonts && document.fonts.ready) await document.fonts.ready;
    fit();
    // on a phone the preview is shrunk to the screen width; printing ignores this (print styles reset it)
    const paper = document.querySelector(".paper");
    const shrink = () => { paper.style.zoom = String(Math.min(1, (window.innerWidth - 8) / (8.5 * 96))); };
    shrink(); window.addEventListener("resize", shrink);
    $("print").disabled = false;
    document.body.dataset.ready = "1";
  } catch {
    $("msg").innerHTML = `<span class="err">Could not reach the planner.</span> Check your connection and reload this page.`;
  }
}
main();
