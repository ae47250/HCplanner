import { renderPlan, PLAN_CSS } from "./plan-view.js";
import { App } from "@modelcontextprotocol/ext-apps";

const css = `
  :root { color-scheme: light dark; }
  body { margin: 0; font: 15px/1.45 system-ui, -apple-system, Segoe UI, sans-serif; }
  .wrap { padding: 14px 16px; max-width: 932px; margin:0 auto; }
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
  #summary { margin: 4px 0 0; font-size: 14px; }
  #summary a { margin-left: 6px; color: inherit; }
  button.link { background: none; color: inherit; padding: 0; margin-top: 8px; font-weight: 600; text-decoration: underline; border-radius: 0; }
  .warn { margin-top: 8px; padding: 8px 10px; border-radius: 8px; background: rgba(230,160,0,.15); font-size: 14px; }
  .err { margin-top: 10px; color: #c0392b; }
`;

const style = document.createElement("style");
style.textContent = css + PLAN_CSS;
document.head.append(style);

const root = document.createElement("div");
root.className = "wrap";
root.innerHTML = `
  <h2>HCplanner</h2>
  <p class="formpart">See a four-year plan for one Hanover major (or two), up to two minors, and the Hanover Core (the classes every Hanover student takes), and how many classes you get to pick yourself.</p>
  <p class="muted formpart">You need at least 35 course units to graduate. Your major and the Core use some. The rest are your choice. Already at Hanover, or have AP or dual credit? Fill in the last part of the form.</p>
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

function showForm(show) {
  root.querySelectorAll(".formpart").forEach((el) => { el.hidden = !show; });
  $("summary").hidden = show;
}

function render(result, args) {
  const d=result.structuredContent||{};
  if(result.isError||d.error) { $("out").innerHTML=`<p class="err">${esc(d.error||result.content?.[0]?.text||"The planner could not run.")}</p>`; return; }
  $("summary").innerHTML='<a href="#" id="edit">Change your choices</a>';
  showForm(false);
  $("edit").onclick=e=>{e.preventDefault();showForm(true);};
  $("out").innerHTML=`<div class="toolbar"><button id="export-plan">Open print / PDF view</button><span id="export-status"></span></div>`+renderPlan(d,args);
  $("export-plan").onclick=async()=>{
    try {
      const out=await app.openLink({url:d.print_url+"#"+encodeURIComponent(JSON.stringify({plan:d,args}))});
      if(out.isError) throw Error("Open denied");
    } catch { $("export-status").textContent="The print view could not open. Try again in your browser."; }
  };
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
