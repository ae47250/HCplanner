import { App } from "@modelcontextprotocol/ext-apps";

const css = `
  :root { color-scheme: light dark; }
  body { margin: 0; font: 15px/1.45 system-ui, -apple-system, Segoe UI, sans-serif; }
  .wrap { padding: 14px 16px; max-width: 640px; }
  h2 { font-size: 17px; margin: 0 0 4px; }
  p { margin: 4px 0; }
  .muted { opacity: .72; font-size: 13px; }
  label { display: block; font-weight: 600; margin: 12px 0 4px; }
  .hint { font-weight: 400; font-size: 13px; opacity: .72; }
  select, textarea, input[type=number], input[type=text] { width: 100%; padding: 7px 8px; font: inherit; border-radius: 8px; border: 1px solid rgba(128,128,128,.5); background: transparent; color: inherit; }
  option { color: #000; }
  .radios label { display: inline-flex; align-items: center; gap: 6px; font-weight: 400; margin: 2px 14px 2px 0; }
  button { margin-top: 14px; padding: 9px 16px; font: inherit; font-weight: 600; border: 0; border-radius: 999px; background: #0b6b3a; color: #fff; cursor: pointer; }
  button:disabled { opacity: .5; cursor: default; }
  .big { font-size: 26px; font-weight: 700; margin: 8px 0 6px; }
  .bigsub { font-size: 15px; font-weight: 400; }
  #summary { margin: 4px 0 0; font-size: 14px; }
  #summary a { margin-left: 6px; color: inherit; }
  .year { margin-top: 10px; }
  .yh { font-weight: 700; font-size: 14px; margin-bottom: 2px; }
  .term { display: flex; gap: 10px; font-size: 14px; padding: 2px 0; }
  .tn { width: 52px; flex: none; opacity: .72; }
  .chips { display: flex; flex-wrap: wrap; gap: 4px; }
  .labs { flex-basis: 100%; font-size: 12px; }
  .chip { display: inline-block; padding: 1px 8px; border-radius: 999px; font-size: 13px; line-height: 20px; white-space: nowrap; }
  .chip.major { background: rgba(11,107,58,.16); border: 1px solid rgba(11,107,58,.45); }
  .chip.core { background: rgba(37,99,235,.13); border: 1px solid rgba(37,99,235,.4); }
  .chip.minor { background: rgba(160,90,200,.15); border: 1px solid rgba(160,90,200,.45); }
  .chip.cert { background: rgba(217,119,6,.15); border: 1px solid rgba(217,119,6,.5); }
  .chip.tl { border-radius: 8px; padding: 2px 8px; line-height: 17px; }
  .chip .ct { display: block; font-size: 11px; line-height: 14px; opacity: .75; max-width: 210px; overflow: hidden; text-overflow: ellipsis; }
  .chip.free { border: 1px dashed rgba(128,128,128,.7); opacity: .8; }
  .legend { display: flex; gap: 6px; margin-top: 8px; font-size: 12px; }
  .term { align-items: flex-start; }
  .tn { padding-top: 1px; }
  button.link { background: none; color: inherit; padding: 0; margin-top: 8px; font-weight: 600; text-decoration: underline; border-radius: 0; }
  .next { margin-top: 10px; font-size: 14px; }
  .warn { margin-top: 8px; padding: 8px 10px; border-radius: 8px; background: rgba(230,160,0,.15); font-size: 14px; }
  .err { margin-top: 10px; color: #c0392b; }
  table { border-collapse: collapse; width: 100%; margin-top: 10px; font-size: 14px; }
  td { padding: 4px 6px; border-top: 1px solid rgba(128,128,128,.25); vertical-align: top; }
  td.t { white-space: nowrap; font-weight: 600; width: 1%; }
  details { margin-top: 10px; }
  summary { cursor: pointer; font-weight: 600; }
  ol { padding-left: 20px; margin: 6px 0; font-size: 14px; }
`;

const style = document.createElement("style");
style.textContent = css;
document.head.append(style);

const root = document.createElement("div");
root.className = "wrap";
root.innerHTML = `
  <h2>HCplanner</h2>
  <p class="formpart">See a four-year plan for one Hanover major (or two), up to two minors, and the Hanover Core (the classes every Hanover student takes), and how many classes you get to pick yourself.</p>
  <p class="muted formpart">You need 35 course units to graduate (most classes are 1 unit). Your major and the Core use some. The rest are your choice. Already at Hanover, or have AP or dual credit? Fill in the last part of the form.</p>
  <div class="formpart">
  <label for="term">Which fall did you (or will you) start?</label>
  <select id="term">
    <option value="2022">Fall 2022</option><option value="2023">Fall 2023</option><option value="2024">Fall 2024</option><option value="2025">Fall 2025</option>
    <option value="2026" selected>Fall 2026</option><option value="2027">Fall 2027</option><option value="2028">Fall 2028</option><option value="2029">Fall 2029</option><option value="2030">Fall 2030</option>
  </select>
  <label for="major">Which major are you thinking about?</label>
  <select id="major"><option value="">Loading majors…</option></select>
  <div id="trackBox" hidden>
    <label for="track">Which concentration (track)?</label>
    <select id="track"></select>
  </div>
  <div id="major2Box">
    <label for="major2">Second major <span class="hint">(optional; only when both majors are Bachelor of Arts)</span></label>
    <select id="major2"><option value="">No second major</option></select>
    <div id="track2Box" hidden>
      <label for="track2">Concentration of the second major</label>
      <select id="track2"></select>
    </div>
  </div>
  <label for="minor1">Minors <span class="hint">(optional, up to two)</span></label>
  <select id="minor1"><option value="">No minor</option></select>
  <select id="minor2" style="margin-top:6px"><option value="">No second minor</option></select>
  <div id="certBox" hidden>
    <label for="cert">Certificate <span class="hint">(optional; needs acceptance into the program)</span></label>
    <select id="cert"><option value="">No certificate</option></select>
  </div>
  <label>Math placement level <span class="hint">(from the placement test; changes which math classes are in the plan)</span></label>
  <div class="radios">
    <label><input type="radio" name="math" value="basic" checked> I haven't taken it / not sure</label>
    <label><input type="radio" name="math" value="precalc"> Precalculus</label>
    <label><input type="radio" name="math" value="calc"> Calculus</label>
  </div>
  <label>Language in high school <span class="hint">(years of one language; changes where your language courses start)</span></label>
  <div class="radios">
    <label><input type="radio" name="lang" value="none" checked> None or 1 year</label>
    <label><input type="radio" name="lang" value="some"> 2 years</label>
    <label><input type="radio" name="lang" value="three_plus"> 3 or more years</label>
  </div>
  <label for="next">Already started at Hanover? <span class="hint">(choose the next term you have not started)</span></label>
  <select id="next">
    <option value="">Not started yet</option>
    <option value="1:Winter">Year 1 Winter</option><option value="1:Spring">Year 1 Spring/May</option>
    <option value="2:Fall">Year 2 Fall</option><option value="2:Winter">Year 2 Winter</option><option value="2:Spring">Year 2 Spring/May</option>
    <option value="3:Fall">Year 3 Fall</option><option value="3:Winter">Year 3 Winter</option><option value="3:Spring">Year 3 Spring/May</option>
    <option value="4:Fall">Year 4 Fall</option><option value="4:Winter">Year 4 Winter</option><option value="4:Spring">Year 4 Spring/May</option>
  </select>
  <label for="done">Courses you have finished or are taking now <span class="hint">(Hanover course numbers, e.g. ECO 113, MAT 121; AP or dual credit only as the Hanover course it counts as)</span></label>
  <textarea id="done" rows="2" maxlength="600" placeholder="ECO 113, ENG 176, MAT 121"></textarea>
  <label for="xfer">Other credit with no Hanover course number <span class="hint">(course units; leave 0 if none)</span></label>
  <input id="xfer" type="number" min="0" max="18" step="0.25" value="0">
  <details id="xferbox"><summary>Transferred from another college?</summary>
  <label for="hstart">First term at Hanover <span class="hint">(sets which catalogue applies to you)</span></label>
  <select id="hstart"><option value="">Same as when I started college</option>
    <option value="2023">Fall 2023</option><option value="2024">Fall 2024</option><option value="2025">Fall 2025</option><option value="2026">Fall 2026</option><option value="2027">Fall 2027</option></select>
  <label for="tcore">Transfer credit the Registrar accepted for Core areas <span class="hint">(one code per unit, e.g. HS, HS, SM, W1; codes: LA HS PP RP SM SL WL W1 W2 S CP QL HW)</span></label>
  <input id="tcore" type="text" maxlength="200" placeholder="HS, HS, SM, W1">
  <label for="tcourses">Which of your finished courses were taken at another college <span class="hint">(Hanover course numbers from the list above)</span></label>
  <input id="tcourses" type="text" maxlength="600" placeholder="ECO 113, PSY 111">
  </details>
  <button id="go" disabled>Show my plan</button> <span id="goHint" class="hint" hidden>Choose a concentration above to continue.</span>
  </div>
  <p id="summary" hidden></p>
  <div id="out"></div>
`;
document.body.append(root);

const $ = (id) => root.querySelector("#" + id);
let majors = [];
let prefill = "";
let prefillTrack = "";
let minorsList = [];
let prefillMajor2 = "", prefillTrack2 = "";
let prefillMinors = [];
let certList = [];
let prefillCert = "";
let candidates = [];

function esc(s) {
  return String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
}

function fillMajors() {
  const sel = $("major");
  const top = majors.filter((m) => candidates.includes(m.id));
  const rest = majors.filter((m) => !candidates.includes(m.id));
  const opt = (m) => `<option value="${esc(m.id)}">${esc(m.name)}</option>`;
  sel.innerHTML = `<option value="">${top.length ? "Pick your major (closest matches first)" : "Choose a major"}</option>` +
    (top.length ? `<optgroup label="Closest to what you typed">${top.map(opt).join("")}</optgroup><optgroup label="All majors">${rest.map(opt).join("")}</optgroup>` : majors.map(opt).join(""));
  if (prefill && majors.some((m) => m.id === prefill)) sel.value = prefill;
  onMajor();
}

const generalTrack = (tracks) => tracks.find((t) => /\bno track\b|\(general\)/i.test(t)) || "";
const trackLabel = (m, t) => (m.track_labels || {})[t] || t.replace(/\(no track\)/i, "(general)");
function onMajor() {
  const m = majors.find((x) => x.id === $("major").value);
  const tracks = m ? m.tracks || [] : [];
  $("trackBox").hidden = tracks.length === 0;
  // the general version is chosen for the student when the major has one (Business, Communication; owner, Dec 7 2026); otherwise
  // they pick one. A concentration ChatGPT passes (the one the student named) replaces the default
  $("track").innerHTML = `<option value="">Choose a concentration</option>` + tracks.map((t) => `<option value="${esc(t)}">${esc(trackLabel(m, t))}</option>`).join("");
  $("track").value = tracks.includes(prefillTrack) ? prefillTrack : prefillTrack === "?" ? "" : generalTrack(tracks);  // "?": a named concentration matched none
  prefillTrack = "";
  fillMajor2();
}
// a second major is offered only when the first is a Bachelor of Arts major, and only other BA majors are listed (catalogue p.8, p.12)
function fillMajor2() {
  const major = $("major").value;
  const keep = $("major2").value || prefillMajor2;
  prefillMajor2 = "";
  const ok = /-ba$/.test(major) ? majors.filter((x) => /-ba$/.test(x.id) && x.id !== major) : [];
  $("major2Box").hidden = ok.length === 0;
  $("major2").innerHTML = `<option value="">No second major</option>` + ok.map((x) => `<option value="${esc(x.id)}">${esc(x.name)}</option>`).join("");
  if (ok.some((x) => x.id === keep)) $("major2").value = keep;
  onMajor2();
}
function onMajor2() {
  const m2 = majors.find((x) => x.id === $("major2").value);
  const tracks = m2 ? m2.tracks || [] : [];
  const keep2 = prefillTrack2 || $("track2").value;  // changing the first major must not reset a concentration already chosen
  $("track2Box").hidden = tracks.length === 0;
  $("track2").innerHTML = `<option value="">Choose a concentration</option>` + tracks.map((t) => `<option value="${esc(t)}">${esc(trackLabel(m2, t))}</option>`).join("");
  $("track2").value = tracks.includes(keep2) ? keep2 : keep2 === "?" ? "" : generalTrack(tracks);
  prefillTrack2 = "";
  fillMinors();
  checkReady();
}
function fillMinors() {
  // a minor in the major's own discipline is not offered (catalogue p.12)
  const major = $("major").value;
  const keep = [$("minor1").value || prefillMinors[0] || "", $("minor2").value || prefillMinors[1] || ""];
  prefillMinors = [];
  const ok = minorsList.filter((m) => !(m.not_with_majors || []).includes(major) && !(m.not_with_majors || []).includes($("major2").value || "-"));
  const opts = (none) => `<option value="">${none}</option>` + ok.map((m) => `<option value="${esc(m.id)}">${esc(m.name)}</option>`).join("");
  $("minor1").innerHTML = opts("No minor");
  $("minor2").innerHTML = opts("No second minor");
  if (ok.some((m) => m.id === keep[0])) $("minor1").value = keep[0];
  if (ok.some((m) => m.id === keep[1]) && keep[1] !== keep[0]) $("minor2").value = keep[1];
}
function fillCerts() {
  $("certBox").hidden = certList.length === 0;
  $("cert").innerHTML = `<option value="">No certificate</option>` + certList.map((c) => `<option value="${esc(c.id)}">${esc(c.name)}</option>`).join("");
  if (prefillCert && certList.some((c) => c.id === prefillCert)) $("cert").value = prefillCert;
}
function checkReady() {
  const m = majors.find((x) => x.id === $("major").value);
  const needsTrack = m && (m.tracks || []).length > 0;
  const m2 = majors.find((x) => x.id === $("major2").value);
  const trackMissing = Boolean((needsTrack && !$("track").value) || (m2 && (m2.tracks || []).length > 0 && !$("track2").value));
  $("go").disabled = !m || trackMissing;
  $("goHint").hidden = !trackMissing;
}
$("major").addEventListener("change", onMajor);
$("track").addEventListener("change", checkReady);
$("major2").addEventListener("change", onMajor2);
$("track2").addEventListener("change", checkReady);

function termRows(planText) {
  // One entry per term: { year, term, courses, free }. Fractions under 1 free unit are dropped (they come from quarter-unit courses).
  const rows = [];
  // The line under a term may name the 2026-27 sections ("      sections: BIO 161 A MWF 8:00-9:10 + lab A1 T 8:00-9:45 | ...")
  // or, for later years, the courses that include a lab ("      lab: BIO 185 (...)").
  const re = /Year (\d) (Fall|Winter|Spring\/May)\s+(\d{4}): (.*?)\s{2,}([\d.]+) required \+ ([\d.]+) free/;
  const lines = planText.split("\n");
  for (let i = 0; i < lines.length; i++) {
    const m = lines[i].match(re);
    if (!m) continue;
    const courses = m[4].trim() === "-" ? [] : m[4].split(",").map((x) => x.trim()).filter(Boolean);
    const free = Math.floor(parseFloat(m[6]) + 1e-9);
    const detail = { sections: {}, labs: new Set() };
    const nx = lines[i + 1] || "";
    const sm = nx.match(/^\s+sections: (.*)$/), lm = nx.match(/^\s+lab: (.*?) \(/);
    if (sm) for (const part of sm[1].split(" | ")) {
      const c = courses.find((cc) => part.startsWith(cc + " "));
      if (c) { detail.sections[c] = part.slice(c.length + 1); if (/ \+ lab /.test(part)) detail.labs.add(c); }
    }
    if (lm) for (const c of lm[1].split(",").map((x) => x.trim())) detail.labs.add(c);
    if (!courses.length && !free) continue;
    rows.push({ year: Number(m[1]), term: m[2] === "Spring/May" ? "May" : m[2], courses, free, detail });
  }
  return rows;
}

// A program partly at another school (Nursing 1+2+1): the years away are one line in the plan text, and courses that do not
// fit the Hanover terms are listed on another.
function awayBlock(planText) {
  const m = planText.match(/^\s+Years (\d)-(\d) (.*?) (\d{4})-(\d{2}): (.*)$/m);
  return m ? { from: Number(m[1]), to: Number(m[2]), where: m[3], text: m[6] } : null;
}
function notPlaced(planText) {
  const m = planText.match(/^\s+Not placed in a Hanover term: (.*?) \(see/m);
  return m ? m[1].split(",").map((x) => x.trim()) : [];
}

function courseKinds(planText) {
  // From the course table: an entry in the "counts toward" column means major/minor/certificate; otherwise an entry in the
  // Knowledge or Skills column means Core; a course with neither (a completed course nothing uses) is one of the student's choices.
  const kinds = {};
  const lines = planText.split("\n");
  const h = lines.findIndex((l) => l.startsWith("course") && l.includes("counts toward"));
  if (h < 0) return kinds;
  const a = lines[h].indexOf("counts toward"), b = lines[h].indexOf("Knowledge"), e = lines[h].indexOf("conflict");
  for (const l of lines.slice(h + 1)) {
    const m = l.match(/^([A-Z]{2,5} \d{3}[A-Z]?)\s/);
    if (!m) { if (l.startsWith("units used")) break; continue; }
    const slot = l.slice(a, b).trim(), core = l.slice(b, e < 0 ? undefined : e).trim();
    kinds[m[1]] = slot ? (/^minor /.test(slot) ? "minor" : /^certificate /.test(slot) ? "cert" : "major") : core ? "core" : "free";
  }
  return kinds;
}

// Unnamed courses are shown by name ("Focus course 1 of 4"), never by the planner's internal code (INS 901), which Hanover
// does not have (Dec 4 2026). LABELS comes from the planner; it is set for each plan in render().
let LABELS = {}, TITLES = {};  // TITLES: catalogue course titles, shown under each course code (Dec 5 2026)
const shown = (c) => LABELS[c] || c;
// What still has no term in a Nursing plan read the other way (Dec 5 2026, ChatGPT review: the card said it fits while 3 required and 3.5 own-choice units had no term)
const noTerm = (u) => {
  if (!u || !(u.required_units || u.free_units)) return "";
  const req = u.required_units ? `${u.required.length} required course${u.required.length > 1 ? "s" : ""} (${u.required.map(shown).join(", ")})` : "";
  const fr = u.free_units ? `${u.free_units} unit${u.free_units === 1 ? "" : "s"} of your own choice` : "";
  return ` Even then, ${[req, fr].filter(Boolean).join(" and ")} would still need a term.`;
};
const shownText = (s) => String(s).replace(/\b[A-Z]{2,5} 9\d\d\b/g, shown);
function yearBlock(rows, y, startYear, kinds) {
  const r = rows.filter((x) => x.year === y);
  if (!r.length) return "";
  const line = (x) => {
    // quarter-unit lesson/ensemble terms ("MUS 901 (3/8)", unnamed items numbered 900+) are shown as one chip per term with
    // their total; one time of a repeated named course ("THR 051 (2/4)") is its own chip, coloured like the course
    const piece = /^(.*) \((\d+)\/(\d+)\)$/;
    const lesson = (c) => piece.test(c) && / 9\d\d$/.test(c.match(piece)[1]);
    const parts = x.courses.filter(lesson);
    const kindOf = (c) => kinds[piece.test(c) ? c.match(piece)[1] : c] || "core";
    const d = x.detail || { sections: {}, labs: new Set() };
    const chips = x.courses.filter((c) => !lesson(c)).map((c) => {
      const sec = d.sections[c];
      const b = piece.test(c) ? c.match(piece)[1] : c, ttl = LABELS[b] ? "" : TITLES[b] || "";
      const label = shown(c) + (d.labs.has(c) ? " + lab" : "") + (sec ? ` · ${sec.split(" + lab ")[0]}` : "");
      const tip = sec ? `Section ${sec} (one choice with no time clash, from the final 2026-27 schedule)` : d.labs.has(c) ? "Includes a lab: register for one lab section that goes with your lecture section" : "";
      const tip2 = [ttl, tip].filter(Boolean).join(". ");
      return `<span class="chip ${kindOf(c)}${ttl ? " tl" : ""}"${tip2 ? ` title="${esc(tip2)}"` : ""}>${esc(label)}${ttl ? `<span class="ct">${esc(ttl)}</span>` : ""}</span>`;
    });
    for (const p of parts) {  // one chip per lesson or ensemble term: "Main-area lessons", "Ensemble" (0.25 unit each)
      const b = p.match(piece)[1];
      chips.push(`<span class="chip ${kinds[b] || "major"}" title="${esc(shown(b) + ", term " + p.match(piece)[2] + " of " + p.match(piece)[3] + ", 0.25 unit")}">${esc(shown(b))}</span>`);
    }
    for (let i = 0; i < x.free; i++) chips.push(`<span class="chip free">Your choice</span>`);
    const labLines = Object.entries(d.sections).filter(([, v]) => / \+ lab /.test(v)).map(([c, v]) => `${c} lab ${v.split(" + lab ")[1]}`);
    const labNote = labLines.length ? `<div class="muted labs">${esc(labLines.join(" · "))}</div>` : "";
    return `<div class="term"><span class="tn">${x.term}</span><span class="chips">${chips.join("")}${labNote}</span></div>`;
  };
  return `<div class="year"><div class="yh">Year ${y} <span class="muted">${startYear + y - 1}–${String(startYear + y).slice(2)}</span></div>${r.map(line).join("")}</div>`;
}

// Advisor notes: a STATUS line, then headings (lines with no number) each followed by numbered notes.
function noteLines(planText) {
  const i = planText.search(/^ADVISOR NOTES\s*$/m);
  return i < 0 ? [] : planText.slice(i).split("\n").slice(1).filter((l) => l.trim());
}
function notes(planText) {
  return noteLines(planText).filter((l) => /^\s*\d+\.\s/.test(l)).map((l) => shownText(l.replace(/^\s*\d+\.\s*/, "").trim()));
}
const REG_NOTE = /^Ask the Registrar: may one course count for both/;  // the planner's own sentence when a course counts twice; shown first in the advisor notes, not on top of the card
function noteGroups(planText) {
  const out = { status: "", groups: [] };
  for (const l of noteLines(planText)) {
    if (/^STATUS: /.test(l)) out.status = l.slice(8);
    else if (/^\s*\d+\.\s/.test(l)) {
      if (!out.groups.length) out.groups.push({ head: "", items: [] });
      const t = shownText(l.replace(/^\s*\d+\.\s*/, "").trim());
      if (!REG_NOTE.test(t)) out.groups[out.groups.length - 1].items.push(t);
    } else out.groups.push({ head: l.trim(), items: [] });
  }
  out.groups = out.groups.filter((g) => g.items.length);
  return out;
}

function courseList(d, kinds) {
  const t = d.titles || {};
  const codes = Object.keys(kinds);
  if (!codes.length) return "";
  const done = new Set(String(d.completed || "").split(",").map((x) => x.trim().toUpperCase()).filter(Boolean));
  const label = { major: "Major", minor: "Minor", cert: "Certificate", core: "Core", free: "Your choice (counts toward the 35)" };
  const cap = (x) => x.charAt(0).toUpperCase() + x.slice(1);
  const row = (c) => `<tr><td class="t">${esc(shown(c))}</td><td>${esc(cap(t[c] || ""))}</td><td class="muted">${label[kinds[c]]}${done.has(c) ? " · done" : ""}</td></tr>`;
  const order = (k) => codes.filter((c) => kinds[c] === k).sort((a, b) => shown(a).localeCompare(shown(b), "en", { numeric: true }));  // "Focus course 1 of 4" before "2 of 4"
  return `<details><summary>Course names (${codes.length})</summary><table>${order("major").concat(order("minor"), order("cert"), order("core"), order("free")).map(row).join("")}</table></details>`;
}

function showForm(show) {
  root.querySelectorAll(".formpart").forEach((el) => { el.hidden = !show; });
  $("summary").hidden = show;
}

function render(result, args) {
  const d = result.structuredContent || {};
  if (result.isError || d.error) {
    const msg = d.error || (result.content && result.content[0] && result.content[0].text) || "The planner could not run.";
    $("out").innerHTML = `<p class="err">${esc(msg)}</p>`;
    return;
  }
  LABELS = d.labels || {}; TITLES = d.titles || {};
  const upper = d.free_courses_is_overestimate;
  const rows = termRows(d.plan_text || "");
  const ns = notes(d.plan_text || "");
  const mathName = { basic: "math not taken / not sure", precalc: "Precalculus", calc: "Calculus" }[args.math_placement];
  const minorTxt = (d.major2_name ? ` + ${esc(d.major2_name)}${d.track2 ? " – " + esc(trackLabel(majors.find((x) => x.id === d.major2) || {}, d.track2)) : ""}` : "") + ((d.minor_names || []).length ? ` + ${esc(d.minor_names.join(" and "))} minor${d.minor_names.length > 1 ? "s" : ""}` : "") + (d.certificate_name ? ` + ${esc(d.certificate_name)}` : "");
  $("summary").innerHTML = `<b>${esc(d.name)}${d.track ? " – " + esc(trackLabel(majors.find((x) => x.id === d.major) || {}, d.track)) : ""}${minorTxt}</b> · Fall ${args.entry_year}${args.next_year ? ` · from Year ${args.next_year} ${args.next_term === "Spring" ? "Spring/May" : args.next_term}` : ""} · ${mathName} <a href="#" id="edit">Change</a>`;
  showForm(false);
  $("edit").onclick = (e) => { e.preventDefault(); showForm(true); };
  const kinds = courseKinds(d.plan_text || "");
  const away = awayBlock(d.plan_text || ""), left = notPlaced(d.plan_text || "");
  const awayHtml = away ? `<div class="year"><div class="yh">Years ${away.from}–${away.to} <span class="muted">${esc(away.where)}, ${args.entry_year + away.from - 1}–${String(args.entry_year + away.to).slice(2)}</span></div><div class="term"><span class="chips"><span class="chip major" style="white-space:normal">${esc(away.text)}</span></span></div></div>` : "";
  const leftHtml = left.length ? `<div class="year"><div class="yh">Not yet placed</div><div class="term"><span class="chips">${left.map((c) => `<span class="chip ${kinds[c] || "core"}">${esc(shown(c))}</span>`).join("")}</span></div><div class="muted">These do not fit in the Hanover terms at a normal load. See the warning above.</div></div>` : "";
  const years = [1, 2, 3, 4].map((y) => (away && y === away.from ? awayHtml : "") + yearBlock(rows, y, args.entry_year, kinds)).join("") + leftHtml;
  $("out").innerHTML = `
    ${d.if_core_overlap_allowed ? `<div class="warn">Read the cautious way (a major or minor course does not also count for the Core), this plan ${Number(d.free_courses) < 0 ? "needs more than 35 units" : "does not fit in four years"}. If the Registrar allows a course to count for both, it leaves ${esc(d.if_core_overlap_allowed.free_courses)} classes of your choice${d.if_core_overlap_allowed.fits_four_years ? " and fits in four years" : ""}.${esc(noTerm(d.if_core_overlap_allowed.unplaced))} Ask your advisor which rule applies.</div>` : ""}
    ${Number(d.free_courses) < 0
      ? `<p class="big">No room <span class="bigsub">for classes of your choice</span></p><div class="warn">This plan counts ${esc(d.units_used)} units, ${esc(-Number(d.free_courses))} more than the 35 you need to graduate, so no classes are left for your own choice. Ask your advisor how this fits; the notes below explain what is counted.</div>`
      : `<p class="big">${upper ? "At most " : ""}${esc(d.free_courses)} of 35 <span class="bigsub">units are your choice</span></p>`}
    ${(() => {  // units are not classes (Dec 8 2026 review): say how many full classes the term plan holds, and what is left as part-units
      const fc = Number(d.free_courses); if (!(fc > 0)) return "";
      const part = (x) => String(x).replace(/^0\./, ".");
      if (!rows.length) { const fr = Math.round((fc % 1) * 100) / 100; return fr > 0 ? `<p class="muted">The extra ${part(fr)} unit is room for short part-unit classes, such as fitness or music.</p>` : ""; }
      const whole = rows.reduce((s, x) => s + x.free, 0), rest = Math.max(0, Math.round((fc - whole) * 100) / 100);
      const restTxt = rest <= 0 ? "" : rest < 1 ? `${part(rest)} unit for short part-unit classes, such as fitness or music` : `${part(rest)} units still to arrange with your advisor`;
      return `<p class="muted">${whole ? `In the plan below that is ${whole} full class${whole === 1 ? "" : "es"} of your choice${restTxt ? `, plus ${restTxt}` : ""}.` : `None of it is a full class: it is ${restTxt}.`}</p>`;
    })()}
    ${(d.completed || []).length || d.transfer_units || (d.transfer_core || []).length ? `<div class="warn">Counted as done: ${esc([...new Set((d.completed || []).map(shown))].join(", ") || "none")}${d.transfer_units ? ` plus ${esc(d.transfer_units)} unit(s) of other credit` : ""}${(d.transfer_core || []).length ? `, and ${esc(d.transfer_core.length)} unit(s) of transfer credit filling Core areas (${esc(d.transfer_core.join(", "))})` : ""}. The plan below shows only what is still to take, and the number above counts only the choices you still have.</div>` : ""}
    ${ns.some((x) => /^Few courses entered: /.test(x)) ? `<div class="warn">${esc(ns.find((x) => /^Few courses entered: /.test(x)).replace(/^Few courses entered: /, ""))}</div>` : ""}
    ${ns.some((x) => /^At least half at Hanover: /.test(x)) ? `<div class="warn">${esc(ns.find((x) => /^At least half at Hanover: /.test(x)).replace(/^At least half at Hanover: /, ""))}</div>` : ""}
    ${d.unplaced && (d.unplaced.required_units || d.unplaced.free_units) ? `<div class="warn">Not yet in a term: ${esc([d.unplaced.required_units ? `${d.unplaced.required_units} required unit${d.unplaced.required_units === 1 ? "" : "s"} (${d.unplaced.required.map(shown).join(", ")})` : "", d.unplaced.free_units ? `${d.unplaced.free_units} unit${d.unplaced.free_units === 1 ? "" : "s"} of your own choice` : ""].filter(Boolean).join(" and "))}. Core and language courses here are examples: another course that meets the same requirement works too. Ask the Nursing director how to fit them: a summer course, Ivy Tech credit that transfers, or a heavier term with your advisor's approval.</div>` : ""}
    ${away ? `<div class="warn">Year 1 is a suggested order: the catalogue lists these courses but not when to take them. Confirm it with the Nursing director.</div>` : ""}
    ${ns.some((x) => /^Planned late: /.test(x)) ? `<div class="warn">Some courses are planned later than the catalogue expects (see 'Planned late' in the advisor notes). Ask your advisor what this means for you.</div>` : ""}
    ${upper ? `<div class="warn">This planner doesn't include every requirement for this major yet. Expect fewer choices than shown.</div>` : ""}
    ${d.hs_language === "three_plus" ? `<div class="warn">You took 3 or more years of a language. To continue it, you start at 116 or higher, set by the placement test. The language courses below are an example.</div>` : d.hs_language === "some" ? `<div class="warn">To continue your high-school language, take the placement test first. You may start above the first course shown below.</div>` : ""}
    ${d.total_units_beyond_35 ? `<div class="warn">This plan totals about ${esc(d.total_units_beyond_35)} units, more than the 35 minimum, because the required courses leave too little room for every Spring/May term. Ask your advisor whether a Spring term can be skipped.</div>` : ""}
    ${d.needs_minor ? `<div class="warn">This major also needs a minor of 5-6 courses (unless you have a second major or the Teaching Diverse Learners Program). The plan holds 5 places for it, shown as Minor course, and the number above already counts them. Pick a minor under Minors to see its real courses.</div>` : ""}
    ${(d.two_theses || []).map((r) => `<div class="warn">${esc(r.text)}</div>`).join("")}
    ${d.winter_load_note ? `<div class="warn">${esc(d.winter_load_note)}</div>` : ""}
    ${(d.tuition_terms || []).length ? `<div class="warn">This plan costs extra tuition in ${esc(d.tuition_terms.join(", "))}: more than 4.50 units in Fall, or more than 5.50 across a Winter and the Spring after it (catalogue p.14).</div>` : ""}
    ${(d.approval_terms || []).length ? `<div class="warn">${esc(d.approval_terms.join(", "))} ${d.approval_terms.length > 1 ? "have" : "has"} more than the normal load and ${d.approval_terms.length > 1 ? "need" : "needs"} your advisor's approval (up to 5.25 units; not while on academic probation). See the advisor notes.</div>` : ""}
    ${Number(d.over_four_years) > 0 ? `<div class="warn">These programs need about ${esc(d.over_four_years)} more units than fit in four years at a normal load. Talk to your advisor: it can mean an overload, a summer course, or dropping a minor.</div>` : ""}
    ${d.requires_second_major ? `<div class="warn">This major also needs a second major in a teaching subject. Pick it under Second major to see the real number.</div>` : ""}
    ${d.certificate_name ? `<div class="warn">${esc(d.certificate_name.replace(" (certificate)", ""))} certificate: you must be accepted into the program, and it also needs co-curricular workshops and a paid internship, which are not in this plan.</div>` : ""}
    ${(() => { const nc = [...new Set(((d.plan_text || "").match(/No catalogue entry: [A-Z]{2,5} \d{3}/g) || []).map((x) => x.slice(20)))]; return nc.length ? `<div class="warn">${esc(nc.join(", "))} ${nc.length > 1 ? "have" : "has"} no course description in the 2026-27 catalogue. The plan counts ${nc.length > 1 ? "them" : "it"} as the program prints ${nc.length > 1 ? "them" : "it"}; ask the department what to take.</div>` : ""; })()}
    ${rows.length ? `<div class="legend"><span class="chip major">Major</span>${Object.values(kinds).includes("minor") ? '<span class="chip minor">Minor</span>' : ""}${Object.values(kinds).includes("cert") ? '<span class="chip cert">Certificate</span>' : ""}<span class="chip core">Core</span><span class="chip free">Your choice</span></div>` + years
      : /No term plan: this pathway has its own sequence/.test(d.plan_text || "")
        ? `<div class="warn">This program has its own course sequence, so no term-by-term plan is shown. See the notes below and ask your advisor.</div>`
        : `<div class="warn">No four-year schedule fits this plan. See the notes below and talk to your advisor.</div>`}
    ${courseList(d, kinds)}
    <details><summary>Advisor Notes and Important Assumptions${ns.length ? " (" + ns.length + ")" : ""}</summary>
      <p class="muted">The order of classes is a suggestion. Where the Core offers many choices, the class shown is one example.${/Core Knowledge area: no/.test(d.plan_text || "") ? " This number counts each class once; if the Registrar lets some classes count for both the major and the Core, you get a few more choices." : ""}</p>
      ${ns.filter((x) => REG_NOTE.test(x)).map((x) => `<div class="warn">${esc(x)}</div>`).join("")}
      ${(() => { const g = noteGroups(d.plan_text || ""); let n = 0;
        return (g.status ? `<p><b>Status:</b> ${esc(g.status)}</p>` : "")
          + g.groups.map((x) => `${x.head ? `<p class="nh"><b>${esc(x.head)}</b></p>` : ""}<ol start="${n + 1}">${x.items.map((t) => (n++, `<li>${esc(t)}</li>`)).join("")}</ol>`).join(""); })()}
    </details>
    <p class="next"><b>Next step:</b> take this to your advisor before you register.</p>
  `;
}

const app = new App({ name: "HCplanner form", version: "1.0.0" });

app.ontoolresult = (result) => {
  const d = (result && result.structuredContent) || {};
  if (result && result.isError) {
    $("major").innerHTML = `<option value="">Could not load majors</option>`;
    $("out").innerHTML = `<p class="err">Could not load the majors. Ask ChatGPT to open the planner again.</p>`;
    return;
  }
  if (Array.isArray(d.majors)) {
    majors = d.majors;
    prefill = d.prefill_major || "";
    prefillTrack = d.prefill_track || "";
    prefillMajor2 = d.prefill_major2 || "";
    prefillTrack2 = d.prefill_track2 || "";
    minorsList = Array.isArray(d.minors) ? d.minors : [];
    prefillMinors = Array.isArray(d.prefill_minors) ? d.prefill_minors : [];
    certList = Array.isArray(d.certificates) ? d.certificates : [];
    prefillCert = d.prefill_certificate || "";
    fillCerts();
    if (d.prefill_entry_year) $("term").value = String(d.prefill_entry_year);
    if (d.prefill_completed) $("done").value = d.prefill_completed;
    if (d.prefill_next && root.querySelector(`#next option[value="${d.prefill_next}"]`)) $("next").value = d.prefill_next;
    if (d.prefill_transfer_units) $("xfer").value = String(d.prefill_transfer_units);
    if (d.prefill_hanover_start && root.querySelector(`#hstart option[value="${d.prefill_hanover_start}"]`)) $("hstart").value = String(d.prefill_hanover_start);
    if (d.prefill_transfer_core) $("tcore").value = d.prefill_transfer_core;
    if (d.prefill_transfer_courses) $("tcourses").value = d.prefill_transfer_courses;
    if (d.prefill_hanover_start || d.prefill_transfer_core || d.prefill_transfer_courses) $("xferbox").open = true;
    if (d.prefill_math) { const r = root.querySelector(`input[name="math"][value="${d.prefill_math}"]`); if (r) r.checked = true; }
    candidates = Array.isArray(d.major_candidates) ? d.major_candidates : [];
    fillMajors();
  }
};

$("go").addEventListener("click", async () => {
  const major = $("major").value;
  if (!major) return;
  const m = majors.find((x) => x.id === major);
  const args = {
    major,
    entry_year: Number($("term").value),
    math_placement: root.querySelector('input[name="math"]:checked').value,
    hs_language: root.querySelector('input[name="lang"]:checked').value,
    minors: [...new Set([$("minor1").value, $("minor2").value].filter(Boolean))]
  };
  if ($("major2").value) {
    args.major2 = $("major2").value;
    const m2 = majors.find((x) => x.id === args.major2);
    if (m2 && m2.tracks && m2.tracks.length) {
      if (!$("track2").value) return;  // the second major's concentration must be chosen
      args.track2 = $("track2").value;
    }
  }
  if ($("cert").value) args.certificate = $("cert").value;
  if ($("done").value.trim()) args.completed = $("done").value.trim();
  const xfer = Number($("xfer").value);
  if (xfer > 0) args.transfer_units = xfer;
  if ($("next").value) { const [y, t] = $("next").value.split(":"); args.next_year = Number(y); args.next_term = t; }
  if ($("hstart").value) args.hanover_start = Number($("hstart").value);
  if ($("tcore").value.trim()) args.transfer_core = $("tcore").value.trim();
  if ($("tcourses").value.trim()) args.transfer_courses = $("tcourses").value.trim();
  if (m && m.tracks && m.tracks.length) {
    if (!$("track").value) return;  // a concentration must be chosen
    args.track = $("track").value;
  }
  $("go").disabled = true;
  $("go").textContent = "Planning…";
  $("out").innerHTML = "";
  try {
    const result = await app.callServerTool({ name: "plan_major", arguments: args });
    render(result, args);
    const text = (result.content || []).filter((c) => c.type === "text").map((c) => c.text).join("\n");
    await app.updateModelContext({
      content: [{ type: "text", text: `The student filled in the HCplanner form: start Fall ${args.entry_year}${args.next_year ? `, planning from Year ${args.next_year} ${args.next_term}` : ""}${args.completed ? `, completed ${args.completed}` : ""}${args.transfer_units ? `, ${args.transfer_units} other transfer units` : ""}, major ${major}${args.track ? " (" + args.track + ")" : ""}${args.major2 ? ", second major " + args.major2 + (args.track2 ? " (" + args.track2 + ")" : "") : ""}${args.minors.length ? ", minors " + args.minors.join(", ") : ""}${args.certificate ? ", certificate " + args.certificate : ""}, math placement ${args.math_placement}. The card is showing this result:\n\n${text}` }]
    }).catch(() => {});
  } catch (e) {
    $("out").innerHTML = `<p class="err">Something went wrong. Try again in a moment.</p>`;
  } finally {
    $("go").disabled = false;
    $("go").textContent = "Show my plan";
  }
});

app.connect().catch(() => { root.querySelector("#out").innerHTML = "<p class=\"err\">Could not connect to ChatGPT. Reload the chat.</p>"; });
