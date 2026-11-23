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
  select { width: 100%; padding: 7px 8px; font: inherit; border-radius: 8px; border: 1px solid rgba(128,128,128,.5); background: transparent; color: inherit; }
  option { color: #000; }
  .radios label { display: inline-flex; align-items: center; gap: 6px; font-weight: 400; margin: 2px 14px 2px 0; }
  button { margin-top: 14px; padding: 9px 16px; font: inherit; font-weight: 600; border: 0; border-radius: 999px; background: #0b6b3a; color: #fff; cursor: pointer; }
  button:disabled { opacity: .5; cursor: default; }
  .big { font-size: 28px; font-weight: 700; margin: 10px 0 0; }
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
  <p>See a four-year plan for one Hanover major plus the Hanover Core (the classes every Hanover student takes), and how many classes you get to pick yourself.</p>
  <p class="muted">You need 35 classes (course units) to graduate. Your major and the Core use some. The rest are your choice. I assume no college credits yet; if you have AP or dual credit, your real number may be higher.</p>
  <label for="term">Which fall do you start?</label>
  <select id="term">
    <option value="2026">Fall 2026</option><option value="2027">Fall 2027</option><option value="2028">Fall 2028</option><option value="2029">Fall 2029</option><option value="2030">Fall 2030</option>
  </select>
  <label for="major">Which major are you thinking about?</label>
  <select id="major"><option value="">Loading majors…</option></select>
  <div id="trackBox" hidden>
    <label for="track">Which concentration (track)?</label>
    <select id="track"></select>
  </div>
  <label>Math placement level <span class="hint">(from the placement test; changes which math classes are in the plan)</span></label>
  <div class="radios">
    <label><input type="radio" name="math" value="basic" checked> I haven't taken it / not sure</label>
    <label><input type="radio" name="math" value="precalc"> Precalculus</label>
    <label><input type="radio" name="math" value="calc"> Calculus</label>
  </div>
  <button id="go" disabled>Show my plan</button>
  <div id="out"></div>
`;
document.body.append(root);

const $ = (id) => root.querySelector("#" + id);
let majors = [];
let prefill = "";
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

function onMajor() {
  const m = majors.find((x) => x.id === $("major").value);
  const tracks = m ? m.tracks || [] : [];
  $("trackBox").hidden = tracks.length === 0;
  $("track").innerHTML = tracks.map((t) => `<option>${esc(t)}</option>`).join("");
  $("go").disabled = !m;
}
$("major").addEventListener("change", onMajor);

function termRows(planText) {
  const rows = [];
  const re = /Year (\d) (Fall|Winter|Spring\/May)\s+(\d{4}): (.*?)\s{2,}([\d.]+) required \+ ([\d.]+) free/g;
  let m;
  while ((m = re.exec(planText))) {
    const season = m[2] === "Spring/May" ? "Spring (May)" : m[2];
    const courses = m[4].trim() === "-" ? "" : m[4].trim();
    const free = parseFloat(m[6]);
    const freeTxt = free > 0 ? `${free} your choice` : "";
    rows.push({ term: `${season} ${m[3]}`, text: [courses, freeTxt].filter(Boolean).join(" + ") || "—" });
  }
  return rows;
}

function notes(planText) {
  const i = planText.search(/^ADVISOR NOTES\s*$/m);
  if (i < 0) return [];
  return planText.slice(i).split("\n").slice(1).map((l) => l.replace(/^\s*\d+\.\s*/, "").trim()).filter(Boolean);
}

function render(result) {
  const d = result.structuredContent || {};
  if (result.isError || d.error) {
    const msg = d.error || (result.content && result.content[0] && result.content[0].text) || "The planner could not run.";
    $("out").innerHTML = `<p class="err">${esc(msg)}</p>`;
    return;
  }
  const n = d.free_courses;
  const upper = d.free_courses_is_overestimate;
  const rows = termRows(d.plan_text || "");
  const ns = notes(d.plan_text || "");
  $("out").innerHTML = `
    <p class="big">${upper ? "At most " : ""}${esc(n)} of 35</p>
    <p>classes are yours to choose in <b>${esc(d.name)}${d.track ? " – " + esc(d.track) : ""}</b>. The rest go to the major and the Core.</p>
    <p class="muted">Some classes may count twice (major and Core). If the Registrar allows that, you get a few more choices than this.</p>
    ${upper ? `<div class="warn">This planner doesn't include every requirement for this major yet. Expect fewer choices than shown.</div>` : ""}
    ${d.requires_second_major ? `<div class="warn">This major also needs a second major in a teaching subject. That is not in this plan.</div>` : ""}
    ${rows.length ? "" : `<div class="warn">No four-year schedule fits this plan. See the notes below and talk to your advisor.</div>`}
    <table>${rows.map((r) => `<tr><td class="t">${esc(r.term)}</td><td>${esc(r.text)}</td></tr>`).join("")}</table>
    <p class="muted">The order of classes is a suggestion. Where the Core offers many choices, the class shown is one example.</p>
    ${ns.length ? `<details><summary>Notes to check with your advisor (${ns.length})</summary><ol>${ns.map((x) => `<li>${esc(x)}</li>`).join("")}</ol></details>` : ""}
    <p><b>Next step:</b> take this plan to your advisor and confirm it with the Registrar before you register. You can change any answer above and press the button again.</p>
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
    math_placement: root.querySelector('input[name="math"]:checked').value
  };
  if (m && m.tracks && m.tracks.length) args.track = $("track").value;
  $("go").disabled = true;
  $("go").textContent = "Planning…";
  $("out").innerHTML = "";
  try {
    const result = await app.callServerTool({ name: "plan_major", arguments: args });
    render(result);
    const text = (result.content || []).filter((c) => c.type === "text").map((c) => c.text).join("\n");
    await app.updateModelContext({
      content: [{ type: "text", text: `The student filled in the HCplanner form: start Fall ${args.entry_year}, major ${major}${args.track ? " (" + args.track + ")" : ""}, math placement ${args.math_placement}. The card is showing this result:\n\n${text}` }]
    }).catch(() => {});
  } catch (e) {
    $("out").innerHTML = `<p class="err">Something went wrong. Try again in a moment.</p>`;
  } finally {
    $("go").disabled = false;
    $("go").textContent = "Show my plan";
  }
});

app.connect().catch(() => { root.querySelector("#out").innerHTML = "<p class=\"err\">Could not connect to ChatGPT. Reload the chat.</p>"; });
