import { renderPlan, PLAN_CSS, sizeDocument } from "./plan-view.js";
import { App } from "@modelcontextprotocol/ext-apps";

const css = `
  :root { color-scheme: light dark; }
  body { margin: 0; font: 15px/1.45 system-ui, -apple-system, Segoe UI, sans-serif; }
  .wrap { padding: 14px 16px; max-width: 932px; margin:0 auto; }
  h2 { font-size: 17px; margin: 0 0 4px; }
  p { margin: 4px 0; }
  .muted { opacity: .72; font-size: 13px; }
  label { display: block; font-weight: 600; margin: 12px 0 4px; }
[hidden] { display: none !important; }
  .hint { font-weight: 400; font-size: 13px; opacity: .72; }
  select, textarea, input[type=number], input[type=text] { width: 100%; padding: 7px 8px; font: inherit; border-radius: 8px; border: 1px solid rgba(128,128,128,.5); background: transparent; color: inherit; }
  option { color: #000; }
  .pair { display:flex; flex-wrap:wrap; gap:0 20px; }
  .pair .radios label { margin-right:10px; }
  .pair fieldset, fieldset.plain { border:0; margin:0; padding:0; }
  .pair legend, fieldset.plain legend { font-weight:600; margin:12px 0 4px; padding:0; }
  .radios.stack label { display: flex; }
  .radios label { display: inline-flex; align-items: center; gap: 6px; font-weight: 400; margin: 2px 14px 2px 0; }
  button { margin-top: 14px; padding: 9px 16px; font: inherit; font-weight: 600; border: 0; border-radius: 999px; background: #0b6b3a; color: #fff; cursor: pointer; }
  button:disabled { opacity: .5; cursor: default; }
  #summary { margin: 4px 0 0; font-size: 14px; }
  #summary a { margin-left: 6px; color: inherit; }
  button.link { background: none; color: inherit; padding: 0; margin-top: 8px; font-weight: 600; text-decoration: underline; border-radius: 0; }
  .warn { margin-top: 8px; padding: 8px 10px; border-radius: 8px; background: rgba(230,160,0,.15); font-size: 14px; }
  .err { margin-top: 10px; color: #c0392b; }
  .options { display:grid; grid-template-columns:repeat(auto-fit,minmax(190px,1fr)); gap:8px; margin:12px 0 6px; }
  .option { text-align:left; border:1px solid #b7c2cb; border-radius:10px; background:#fff; color:#19232d; padding:10px 12px; cursor:pointer; font:inherit; margin:0; }
  .option strong { display:flex; align-items:center; gap:8px; }
  .option strong::before { content:""; width:12px; height:12px; flex:none; border:1.5px solid #66788a; border-radius:50%; }
  .option.active { border:2px solid #176a44; background:#e4f1e9; padding:9px 11px; }
  .option.active strong::before { border-color:#176a44; background:radial-gradient(#176a44 45%,transparent 50%); }
  .option span { display:block; font-size:13px; margin-top:4px; }
  .plan-controls { display:flex; flex-wrap:wrap; align-items:center; gap:4px 10px; margin:8px 0 12px; }
  .plan-controls button { margin:0; }
  .plan-controls .keep-edits { display:inline-flex; align-items:center; gap:4px; margin:0; font-size:13px; font-weight:400; }
  .plan-controls .regen-status { flex-basis:100%; font-size:13px; }
  .group { border:0; border-top:1px solid rgba(128,128,128,.35); margin:16px 0 0; padding:10px 0 0; }
  .group > legend, .group > summary { font-weight:700; font-size:16px; padding:0; }
  details.group > summary { cursor:pointer; }
  .plan.editable .edit-controls { border:1px solid #b7c2cb; border-radius:8px; padding:8px 12px; margin:8px 0; }
  .plan.editable .edit-controls label { margin:8px 0 4px; }
  .plan.editable #cancelSelection { margin:4px 0; padding:4px 8px; border:1px solid #176a44; border-radius:4px; background:#fff; color:#124d34; font-size:13px; }
  .plan.editable .edit-error { margin:8px 0; padding:8px 36px 8px 10px; border:1px solid #ad2630; background:#fff0f1; color:#8b1720; font-weight:600; }
  .plan.editable .move-notice { position:relative; }
  .plan.editable .close-notice { position:absolute; top:4px; right:4px; margin:0; padding:0 8px; border:0; background:none; color:#8b1720; font-size:20px; line-height:28px; cursor:pointer; }
  .plan.editable .course[data-course] { cursor:grab; }
  .plan.editable .course[data-course]:hover,.plan.editable .course[data-course]:focus-visible { outline:2px solid #176a44; outline-offset:2px; }
  .plan.editable .course.selected { outline:3px solid #176a44; outline-offset:2px; }
  .plan.editable .schedule td.drop-hover { outline:2px dashed #176a44; background:#eef8f1; }
  .plan.editable .drop-target { display:none; width:100%; margin:4px 0 8px; padding:4px 8px; background:#e4f1e9; color:#124d34; border:1px solid #176a44; border-radius:4px; font-size:13px; }
  .plan.editable .drop-error { margin:6px 0 2px; padding:6px 8px; border:1px solid #ad2630; background:#fff0f1; color:#8b1720; font-size:13px; font-weight:600; }
  .plan.editable.moving .drop-target { display:block; }
  .busy::before { content:""; display:inline-block; width:12px; height:12px; margin-right:7px; border:2px solid #aab5be; border-top-color:#176a44; border-radius:50%; animation:spin .8s linear infinite; }
  @keyframes spin { to { transform:rotate(360deg); } }
  @media(prefers-reduced-motion:reduce) { .busy::before { animation:none; } }
  @media print { .plan .edit-controls,.plan .drop-target,.plan .drop-error { display:none!important; } }
`;

const style = document.createElement("style");
style.textContent = css + PLAN_CSS;
document.head.append(style);

const root = document.createElement("div");
root.className = "wrap";
root.innerHTML = `
  <h2>HC - Planner</h2>
  <p class="formpart">See a four-year plan for one Hanover major (or two), up to two minors, and the Hanover Core (the classes every Hanover student takes), and how many classes you get to pick yourself.</p>
  <p class="muted formpart">You need at least 35 course units to graduate. Your major and the Core use some. The rest are your choice. Already at Hanover, or have AP or dual credit? Open that part of the form below.</p>
  <div class="formpart">
  <fieldset class="group"><legend>Your program</legend>
  <label for="term">Which fall did you (or will you) start?</label>
  <select id="term">
    <option value="2022">Fall 2022</option><option value="2023">Fall 2023</option><option value="2024">Fall 2024</option><option value="2025">Fall 2025</option>
    <option value="2026" selected>Fall 2026</option><option value="2027">Fall 2027</option><option value="2028">Fall 2028</option><option value="2029">Fall 2029</option><option value="2030">Fall 2030</option>
  </select>
  <label for="major">Which major are you thinking about?</label>
  <select id="major"><option value="">Loading majors…</option></select>
  <fieldset class="plain" id="trackBox" hidden><legend>Which concentration (track)?</legend><div class="radios" id="track"></div></fieldset>
  <div id="major2Box">
    <label for="major2">Second major <span class="hint">(optional; only when both majors are Bachelor of Arts)</span></label>
    <select id="major2"><option value="">No second major</option></select>
    <fieldset class="plain" id="track2Box" hidden><legend>Concentration of the second major</legend><div class="radios" id="track2"></div></fieldset>
  </div>
  <label for="minor1">Minors <span class="hint">(optional, up to two)</span></label>
  <select id="minor1"><option value="">No minor</option></select>
  <select id="minor2" style="margin-top:6px"><option value="">No second minor</option></select>
  <div id="certBox" hidden>
    <label><input type="checkbox" id="cert"><span id="certName"></span> <span class="hint">(optional; needs acceptance into the program)</span></label>
  </div>
  </fieldset>
  <fieldset class="group"><legend>Math and language</legend>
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
  <div class="pair">
    <fieldset><legend>World language</legend><div class="radios" id="language">
      <label><input type="radio" name="worldLang" value="SPA" checked> Spanish</label><label><input type="radio" name="worldLang" value="FRE"> French</label><label><input type="radio" name="worldLang" value="GER"> German</label><label><input type="radio" name="worldLang" value="LAT"> Latin</label><label><input type="radio" name="worldLang" value="GRE"> Greek</label><label><input type="radio" name="worldLang" value=""> No preference</label>
    </div></fieldset>
    <fieldset><legend>Start it in</legend><div class="radios" id="languageYear">
      <label><input type="radio" name="langYear" value="1" checked> Year 1</label><label><input type="radio" name="langYear" value="2"> Year 2</label>
    </div></fieldset>
  </div>
  </fieldset>
  <details class="group" id="creditbox"><summary>Already at Hanover, or have AP or transfer credit?</summary>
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
  <label for="hstart">First academic year at Hanover <span class="hint">(sets which catalogue applies to you)</span></label>
  <select id="hstart"><option value="">Same as when I started college</option>
    <option value="2023">2023-24</option><option value="2024">2024-25</option><option value="2025">2025-26</option><option value="2026">2026-27</option><option value="2027">2027-28</option></select>
  <label for="hstartTerm">First term at Hanover</label><select id="hstartTerm"><option>Fall</option><option>Winter</option></select>
  <label for="tcore">Transfer credit the Registrar accepted for Core areas <span class="hint">(one code per unit, e.g. HS, HS, SM, W1; codes: LA HS PP RP SM SL WL W1 W2 S CP QL HW)</span></label>
  <input id="tcore" type="text" maxlength="200" placeholder="HS, HS, SM, W1">
  <label for="tcourses">Which of your finished courses were taken at another college <span class="hint">(Hanover course numbers from the list above)</span></label>
  <input id="tcourses" type="text" maxlength="600" placeholder="ECO 113, PSY 111">
  </details>
  </details>
  <fieldset class="group"><legend>Timeline <span class="hint">(optional)</span></legend>
  <fieldset class="plain"><legend>Study abroad in Year 3</legend><div class="radios" id="abroad">
    <label><input type="radio" name="abroad" value="" checked> None</label><label><input type="radio" name="abroad" value="3:Fall"> Fall</label><label><input type="radio" name="abroad" value="3:Winter"> Winter <span class="hint">(and that May)</span></label>
  </div></fieldset>
  <div id="earlyBox"><label><input type="checkbox" id="early"><span id="earlyLabel">Graduate one year early</span></label><p id="earlyTargets" class="hint"></p></div>
  </fieldset>
  <button id="go" disabled>Show my plan</button> <span id="goHint" class="hint" hidden>Choose a concentration above to continue.</span>
  </div>
  <p id="summary" hidden></p>
  <div id="out"></div>
`;
document.body.append(root);

const $ = (id) => root.querySelector("#" + id);
let majors = [];
const picked = (id) => root.querySelector(`#${id} input:checked`)?.value ?? "";
const pick = (id, value) => { const b = root.querySelector(`#${id} input[value="${value}"]`); if (b) b.checked = true; };
function timelineChoices() {
  $("earlyBox").hidden=majors.some(m=>m.id===$("major").value&&m.no_term_plan)||$("next").value.startsWith("4:");
  if($("earlyBox").hidden)$("early").checked=false;
  $("earlyLabel").textContent=$("next").value.startsWith("3:")?"I’d like to graduate next year":"Graduate one year early";
  $("earlyTargets").textContent=`Standard target: May ${Number($("term").value)+4}. One-year-early target: May ${Number($("term").value)+3}.`;
}
for(const id of ["abroad","term","next"])$(id).addEventListener("input",timelineChoices);
timelineChoices();
let prefill = "";
let prefillTrack = "";
let minorsList = [];
let prefillMajor2 = "", prefillTrack2 = "";
let prefillMinors = [];
let certList = [];
let prefillCert = "";
let candidates = [];

// a typed course code in the planner's form (the same rule as api/_common.py course_code): BIO165, bio 165, Bio-165 -> BIO 165
const courseCode=s=>String(s).trim().toUpperCase().replace(/[\s_-]+/g," ").replace(/^([A-Z]{2,5}) ?(\d{3}[A-Z]?)$/,"$1 $2");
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
function trackButtons(id, m, tracks, chosen) {
  $(id).innerHTML = tracks.map((t) => `<label><input type="radio" name="${id}" value="${esc(t)}"> ${esc(trackLabel(m, t))}</label>`).join("");
  $(id).classList[tracks.some((t) => trackLabel(m, t).length > 32) ? "add" : "remove"]("stack");
  pick(id, chosen);
}
function onMajor() {
  timelineChoices();
  const m = majors.find((x) => x.id === $("major").value);
  const tracks = m ? m.tracks || [] : [];
  $("trackBox").hidden = tracks.length === 0;
  // the general version is chosen for the student when the major has one (Business, Communication; owner, Dec 7 2026); otherwise
  // they pick one. A concentration ChatGPT passes (the one the student named) replaces the default
  trackButtons("track", m, tracks, tracks.includes(prefillTrack) ? prefillTrack : prefillTrack === "?" ? "" : generalTrack(tracks));  // "?": a named concentration matched none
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
  const keep2 = prefillTrack2 || picked("track2");  // changing the first major must not reset a concentration already chosen
  $("track2Box").hidden = tracks.length === 0;
  trackButtons("track2", m2, tracks, tracks.includes(keep2) ? keep2 : keep2 === "?" ? "" : generalTrack(tracks));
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
  $("certName").textContent = certList.length ? `Add the ${certList[0].name.replace(/ \(certificate\)$/i, " certificate")}` : "";
  $("cert").checked = !!certList.length && prefillCert === certList[0].id;
}
function checkReady() {
  const m = majors.find((x) => x.id === $("major").value);
  const needsTrack = m && (m.tracks || []).length > 0;
  const m2 = majors.find((x) => x.id === $("major2").value);
  const trackMissing = Boolean((needsTrack && !picked("track")) || (m2 && (m2.tracks || []).length > 0 && !picked("track2")));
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

let options = [], optionEdits = [[],[]], optionRequests=[null,null], keepEdits=[true,true], optionBusy = [false,false], optionHistory=[[],[]], regenRejected=[[],[]], regenMessage=["",""], chosen = 0, baseArgs = null;
const planContext=()=>`\nplan_major arguments: ${JSON.stringify(optionRequests[chosen]||{...baseArgs,strategy:["balanced","explore","early"][chosen],edits:optionEdits[chosen]},(k,v)=>k==="current_schedule"?undefined:v)}\ncurrent_schedule: ${JSON.stringify(scheduleSignature(options[chosen]))}`;
function includeEarly(plan) {
  if(!plan)return;
  options[2]=plan;optionRequests[2]={...baseArgs,strategy:"early",early_graduation:true,edits:optionEdits[2]||[]};
  optionEdits[2] ||= [];keepEdits[2]=true;optionBusy[2]=false;optionHistory[2]=plan.error?[]:[plan];regenRejected[2]=[];regenMessage[2]="";
}
function optionData(result) { return result?.isError ? {...result.structuredContent,error:result.structuredContent?.error||result.content?.[0]?.text||"This option could not be generated."} : (result?.structuredContent||{error:"This option could not be generated."}); }
const scheduleSignature=p=>(p.terms||[]).flatMap(t=>(t.courses||[]).map(c=>`${c}@${t.year}:${t.kind==="Spring/May"?"Spring":t.kind}`));
const optionLanguage=i=>baseArgs.language||(options[i]?.core_groups||[]).filter(g=>g.area==="WL").flatMap(g=>g.courses||[]).map(c=>c.split(" ")[0]).find(c=>["FRE","GER","SPA","LAT","GRE"].includes(c));
function screenContext(requested) {
  const p=options[chosen], courses=[...new Set(optionEdits[chosen].map(e=>e.with_course||e.move_course).filter(Boolean))];
  const positions=courses.map(c=>{const t=(p.terms||[]).find(t=>(t.courses||[]).includes(c));return t?` ${c} is in ${t.kind} Year ${t.year}.`:` ${c} is not in a term.`;}).join("");
  return `${chosen!==requested?`Not shown: ${(exploreProblem(optionEdits[1])||"The requested option is not selected").replace(/\.$/,"")}. `:""}On screen: ${["Balanced","Explore","One year early"][chosen]}.${positions}\n${p.change_text||""}\n${p.plan_text||""}${planContext()}`;
}
function programUnits(p,year,upto) {  // one year's major and minor units, or (with upto) those in the terms before term index upto (Year 1 Fall = 0)
  const codes=new Set((p.programs||[]).filter(pr=>pr.role.startsWith("M")).flatMap(pr=>pr.groups||[]).flatMap(g=>g.courses||[]));
  return (p.terms||[]).filter(t=>upto===undefined?t.year===year:(t.year-1)*3+["Fall","Winter","Spring/May"].indexOf(t.kind)<upto).flatMap(t=>t.courses||[]).reduce((sum,c)=>{const base=c.replace(/ \(\d+\/\d+\)$/,""), pieces=c.match(/ \(\d+\/(\d+)\)$/);return sum+(codes.has(base)?(p.course_units?.[base]??1)/(pieces&&/ 9\d\d$/.test(base)?Number(pieces[1]):1):0);},0);
}
function exploreProblem(edits=[]) {
  const [balanced,explore]=options;
  if(!balanced||balanced.error||!explore||explore.error)return null;
  const years=(balanced.terms||[]).filter(t=>t.year).map(t=>t.year);
  const first=Math.min(...years);
  if(!Number.isFinite(first))return "No Balanced timetable is available to compare. Choose fewer programs, or review the scheduling limits below with your advisor.";
  if(first>=3)return "Explore the Major is available only when planning from Year 1 or 2.";
  const count=p=>programUnits(p,0,5);  // through Year 2 Winter, the declaration deadline
  if(!edits.length&&count(explore)>=count(balanced))return "No plan with fewer major and minor units before the declaration deadline (Year 2 Winter) was found. Use Balanced.";
  return null;
}
function render() {
  const exploreError=exploreProblem(optionEdits[1]);
  if(chosen===1&&exploreError)chosen=0;
  const d=options[chosen];
  if (!d || d.error) { $("out").innerHTML=`<p class="err">${esc(d?.error||"The planner could not run.")}</p>`; return; }
  $("summary").innerHTML='<a href="#" id="edit">Change your choices</a>';
  showForm(false);
  $("edit").onclick=async e=>{e.preventDefault();showForm(true);await app.updateModelContext({content:[{type:"text",text:"The student reopened the form to change their choices; the plan shown earlier is no longer on screen."}]}).catch(()=>{});};
  const labels=["Balanced", "Explore the major", "One year early"];
  const fmt=n=>Number(n.toFixed(2)), finish=p=>Number(baseArgs.entry_year)+Math.max(...(p.terms||[]).filter(t=>t.year).map(t=>t.year));
  const first=Math.min(...(options[0].terms||[]).filter(t=>t.year).map(t=>t.year));
  const line=i=>{
    if(i===2)return `Finish May ${finish(options[2])} instead of May ${options[0].terms?.length?finish(options[0]):Number(baseArgs.entry_year)+4}.`;
    if(!Number.isFinite(first))return "";
    const u=programUnits(options[i],0,5), b=programUnits(options[0],0,5);
    return i===0?`Steady pace: ${fmt(u)} major and minor units by Year 2 Winter.`:u<b?`Lighter start: ${fmt(u)} major and minor units by Year 2 Winter instead of ${fmt(b)}.`:`Your changes put as many major and minor units by Year 2 Winter as Balanced.`;
  };
  const cards=options.map((p,i)=>{const error=p.error||(i===1&&exploreError);return `<button class="option ${i===chosen?"active":""}" data-option="${i}" role="radio" aria-checked="${i===chosen}" ${error?"disabled":""}><strong>${labels[i]}</strong><span>${esc(error||line(i))}</span></button>`;}).join("");
  const i=chosen, regenOff=!scheduleSignature(d).length||optionBusy[i]||optionHistory[i].length+regenRejected[i].length>=12;
  const controls=`<div class="plan-controls"><button type="button" class="regenerate" data-regen="${i}" aria-label="Regenerate ${labels[i]} plan" ${regenOff?"disabled":""}>Regenerate this plan</button>${optionEdits[i].length?`<label class="keep-edits"><input type="checkbox" data-keep-edits="${i}" ${keepEdits[i]?"checked":""} ${optionBusy[i]?"disabled":""}>Keep my changed courses</label>`:""}<button id="export-plan">Open print / PDF view</button><span id="export-status" role="status"></span><span class="regen-status" role="status">${esc(regenMessage[i])}</span></div>`;
  $("out").innerHTML=`<h2>Compare your plans</h2><div class="options" role="radiogroup" aria-label="Plan">${cards}</div><p class="muted">Same requirements in every plan. The plan you choose is shown in full below.</p>${controls}`+`<div class="document">${renderPlan(d,{...baseArgs,strategy:["balanced","explore","early"][chosen]},true)}</div>`;
  document.fonts?.ready.then(sizeDocument);
  root.querySelectorAll("[data-option]").forEach(b=>b.onclick=async()=>{chosen=Number(b.dataset.option);render();await app.updateModelContext({content:[{type:"text",text:`The student selected ${["Balanced","Explore","One year early"][chosen]}. The plan on screen reads:\n${options[chosen].plan_text||""}${planContext()}`}]}).catch(()=>{});});
  root.querySelectorAll("[data-keep-edits]").forEach(box=>box.onchange=()=>{keepEdits[Number(box.dataset.keepEdits)]=box.checked;});
  root.querySelectorAll("[data-regen]").forEach(button=>button.onclick=async()=>{
    const i=Number(button.dataset.regen); if(optionBusy[i])return;
    optionBusy[i]=true;button.disabled=true;button.textContent="Finding another plan…";button.classList.add("busy");
    try{
      const args={...baseArgs,language:optionLanguage(i),strategy:["balanced","explore","early"][i],edits:keepEdits[i]?optionEdits[i]:[],avoid_schedules:[...optionHistory[i],...regenRejected[i]].map(scheduleSignature)};
      let result=await app.callServerTool({name:"plan_major",arguments:args}), next=optionData(result);
      const reject=p=>{if(!p.error&&scheduleSignature(p).length&&!regenRejected[i].some(q=>JSON.stringify(scheduleSignature(q))===JSON.stringify(scheduleSignature(p))))regenRejected[i].push(p);};
      const costlier=p=>["tuition_terms","approval_terms"].some(k=>(p[k]||[]).length>(optionHistory[i][0]?.[k]||[]).length);
      if(!next.error&&costlier(next)){reject(next);args.same_courses=true;result=await app.callServerTool({name:"plan_major",arguments:args});next=optionData(result);}
      const signature=JSON.stringify(scheduleSignature(next)), beforePlan=options[i], wasExploreValid=!exploreProblem(i===1?args.edits:optionEdits[1]);
      const codes=p=>new Set((p.terms||[]).flatMap(t=>t.courses||[]).map(c=>c.replace(/ \(\d+\/\d+\)$/,""))), before=codes(beforePlan), after=codes(next);
      const removed=[...before].filter(c=>!after.has(c)).sort(), added=[...after].filter(c=>!before.has(c)).sort();
      const hfaOnly=(added.length||removed.length)&&[...added,...removed].every(c=>c.startsWith("HFA "));
      if(!next.error)options[i]=next;
      const invalid=next.error||costlier(next)||hfaOnly||optionHistory[i].some(p=>JSON.stringify(scheduleSignature(p))===signature)||(wasExploreValid&&exploreProblem(i===1?args.edits:optionEdits[1]));
      if(invalid){options[i]=beforePlan;reject(next);regenMessage[i]="No other plan at the same cost was found. The current plan is unchanged.";}
      else {const list=a=>`${a.slice(0,3).join(", ")}${a.length>3?` and ${a.length-3} more`:""}`;
        if(!args.edits.length)optionEdits[i]=[];optionRequests[i]=args;
        optionHistory[i].push(next);regenMessage[i]=`Another checked ${i?"Explore":"Balanced"} plan is ready.${added.length||removed.length?` ${added.length?`Added: ${list(added)}. `:""}${removed.length?`Removed: ${list(removed)}.`:""}`:""}`;
      }
    }catch(e){regenMessage[i]=e?.message||"Another plan could not be checked. The current plan is unchanged.";}
    finally{optionBusy[i]=false;render();await app.updateModelContext({content:[{type:"text",text:screenContext(i)}]}).catch(()=>{});}
  });
  const plan=root.querySelector(".plan.editable");
  let selected="";
  const hint="Select a course card, then choose a destination term. On a computer, you can also drag the card.";
  const clearErrors=()=>{
    plan.querySelectorAll(".drop-error").forEach(el=>el.remove());
    plan.querySelectorAll(".drop-target[aria-describedby]").forEach(el=>el.removeAttribute("aria-describedby"));
  };
  const clear=(focus=false)=>{
    const card=plan.querySelector(".course.selected");
    selected=""; plan.classList.remove("moving");
    plan.querySelectorAll("[data-course]").forEach(el=>{el.classList.remove("selected");el.setAttribute("aria-pressed","false");});
    $("cancelSelection").hidden=true; $("replaceBox").hidden=true; $("replaceWith").value="";
    clearErrors(); $("moveError").hidden=true; $("closeMoveError").hidden=true; $("moveInstead").hidden=true; $("moveStatus").textContent=hint;
    if(focus)card?.focus();
  };
  const fail=(message,target="",reason="",earliest=null,course="")=>{
    clear();
    const error=$("moveError"); if(error){error.textContent=message;error.hidden=false;$("closeMoveError").hidden=false;}
    const status=$("moveStatus"); if(status)status.textContent="Select a course card to try another change.";  // the red box itself is announced (role="alert")
    const instead=$("moveInstead"); instead.hidden=!earliest;
    if(earliest){instead.textContent=`Move to Year ${earliest.replace(":"," ")} instead`;instead.onclick=()=>checkEdit({move_course:course,move_term:earliest});}
    clearErrors();
    const cell=[...plan.querySelectorAll("td[data-target]")].find(el=>el.dataset.target===target);
    if(cell){
      const button=cell.querySelector(".drop-target"), note=document.createElement("p");
      note.id=`drop-error-${target.replace(":","-")}`;note.className="drop-error";
      note.textContent=reason||"This term can't take the course. See the message above.";
      button.before(note);button.setAttribute("aria-describedby",note.id);note.scrollIntoView({block:"nearest"});
    }
  };
  const pick=card=>{
    if(optionBusy[chosen])return;
    if(selected===card.dataset.course){clear();return;}
    selected=card.dataset.course;
    plan.classList.add("moving");
    plan.querySelectorAll("[data-course]").forEach(el=>{el.classList.toggle("selected",el===card);el.setAttribute("aria-pressed",String(el===card));});
    $("selectedCourseText").textContent=selected;
    $("replaceBox").hidden=false; $("cancelSelection").hidden=false; clearErrors(); $("moveError").hidden=true;
    $("moveStatus").textContent=`${selected} selected. Choose a term below, drag it, or enter a replacement.`;
  };
  const checkEdit=async change=>{
    const optionIndex=chosen;
    if(optionBusy[optionIndex])return;
    const code=change.move_course||change.replace_course;
    if(change.replace_course&&!change.with_course) {fail("Enter a Hanover course code such as FRE 115.");return;}
    const prior=change.with_course?optionEdits[optionIndex].find(e=>e.with_course===code):null;
    if(prior)change.replace_course=prior.replace_course;
    const proposal=[...optionEdits[optionIndex].filter(e=>e!==prior&&e.move_course!==code&&e.replace_course!==code),change];
    optionBusy[optionIndex]=true; clearErrors(); $("moveError").hidden=true; $("cancelSelection").disabled=true; $("moveStatus").textContent="Checking requirements and terms…"; $("moveStatus").classList.add("busy"); $("moveInstead").hidden=true;
    try { const result=await app.callServerTool({name:"plan_major",arguments:{...baseArgs,language:optionLanguage(optionIndex),strategy:["balanced","explore","early"][optionIndex],edits:proposal,current_schedule:scheduleSignature(options[optionIndex])}}); const next=optionData(result);
      if(next.error) {
        const opening=change.move_term?`Can't move ${code} to Year ${change.move_term.replace(":"," ")}.`:`Can't swap ${code} for ${change.with_course}.`;
        const text=next.change_refused?`${opening} ${next.reason} Your plan hasn't changed.`:`Couldn't make this change. ${next.error} Your plan hasn't changed.`;
        if(chosen===optionIndex)fail(text,change.move_term,next.change_refused?next.reason:"",next.earliest_term,code); else {regenMessage[optionIndex]=text;}
        return; }
      if(chosen===optionIndex)clear();
      options[optionIndex]=next; optionEdits[optionIndex]=proposal; optionRequests[optionIndex]={...baseArgs,language:optionLanguage(optionIndex),strategy:["balanced","explore","early"][optionIndex],edits:proposal}; keepEdits[optionIndex]=true; optionHistory[optionIndex]=[next]; regenRejected[optionIndex]=[]; regenMessage[optionIndex]=""; render();
      const status=$("moveStatus"); if(status)status.textContent=chosen===optionIndex?(change.move_term?`${code} moved to Year ${change.move_term.replace(":"," ")}. Requirements checked.`:`${code} replaced by ${change.with_course}. Requirements checked.`):`Change saved to ${["Balanced","Explore the major","One year early"][optionIndex]}.`;
      if(status&&next.change_text)status.textContent+=" " + next.change_text;
      await app.updateModelContext({content:[{type:"text",text:screenContext(optionIndex)}]}).catch(()=>{});
    } catch {const text="Couldn't check this change. The planner didn't respond. Your plan hasn't changed. Try again."; if(chosen===optionIndex)fail(text,change.move_term); else {regenMessage[optionIndex]=text;}}
    finally {optionBusy[optionIndex]=false; const cancel=$("cancelSelection"); if(cancel)cancel.disabled=false; $("moveStatus")?.classList.remove("busy");}
  };
  if($("cancelSelection")) $("cancelSelection").onclick=()=>clear(true);  // a plan with no term plan has no move controls, and Print must still work
  if($("closeMoveError")) $("closeMoveError").onclick=()=>clear();
  plan.addEventListener("keydown",e=>{if(e.key==="Escape"&&selected){e.preventDefault();clear(true);}});
  plan.querySelectorAll("[data-course]").forEach(card=>{
    card.onclick=()=>pick(card);
    card.onkeydown=e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();pick(card);}};
    card.ondragstart=e=>{pick(card);e.dataTransfer.setData("text/plain",card.dataset.course);};
  });
  plan.querySelectorAll("td[data-target]").forEach(cell=>{
    cell.ondragover=e=>{if(selected){e.preventDefault();cell.classList.add("drop-hover");}};
    cell.ondragleave=()=>cell.classList.remove("drop-hover");
    cell.ondrop=e=>{e.preventDefault();cell.classList.remove("drop-hover");if(selected&&e.dataTransfer.getData("text/plain")===selected)checkEdit({move_course:selected,move_term:cell.dataset.target});};
  });
  plan.querySelectorAll("button.drop-target").forEach(button=>button.onclick=()=>{if(selected)checkEdit({move_course:selected,move_term:button.dataset.target});});
  if($("replaceCourse")) $("replaceCourse").onclick=()=>{if(selected)checkEdit({replace_course:selected,with_course:courseCode($("replaceWith").value)});};
  $("export-plan").onclick=async()=>{
    try {
      const out=await app.openLink({url:d.print_url+"#"+encodeURIComponent(JSON.stringify({plan:d,args:{...baseArgs,strategy:["balanced","explore","early"][chosen]}}))});
      if(out.isError) throw Error("Open denied");
    } catch { $("export-status").textContent="The print view could not open. Try again in your browser."; }
  };
}

const app = new App({ name: "HCplanner form", version: "1.0.0" });
let pendingArgs={};
app.ontoolinput = p => { pendingArgs=p.arguments; };
app.ontoolresult = async (result) => {
  const d = (result && result.structuredContent) || {};
  if (result && result.isError) {
    if (pendingArgs?.edits?.length && !$("summary").hidden && $("moveError")) {  // a change asked for in the chat failed while its plan is on screen: keep the plan
      $("moveError").textContent=d.error||result.content?.find(c=>c.type==="text")?.text||"Couldn't make this change. Your plan hasn't changed."; $("moveError").hidden=false; $("closeMoveError").hidden=false; return;
    }
    if(!pendingArgs.major||pendingArgs.entry_year===undefined||pendingArgs.math_placement===undefined)$("major").innerHTML = `<option value="">Could not load majors</option>`;
    $("out").innerHTML = `<p class="err">${esc(d.error||result.content?.find(c=>c.type==="text")?.text||"The request could not be completed. Open the planner again.")}</p>`;
    return;
  }
  if(Array.isArray(d.terms)) {
    const a=pendingArgs, i=["balanced","explore","early"].indexOf(a.strategy||"balanced");
    if(!a.major||a.entry_year===undefined||a.math_placement===undefined){$("out").innerHTML='<p class="err">The plan inputs were not received. Open the planner form again.</p>';return;}
    const {strategy,edits:previous=[],move_course,move_term,replace_course,with_course,avoid_schedules,same_courses,current_schedule,...formArgs}=a;
    const edits=[...previous,...(move_course?[{move_course,move_term}]:[]),...(replace_course?[{replace_course,with_course}]:[])];baseArgs=formArgs;
    optionRequests=["balanced","explore"].map(strategy=>({...formArgs,strategy,edits:[]}));optionRequests[i]={...a,strategy:["balanced","explore","early"][i],edits};
    for(const key of ["move_course","move_term","replace_course","with_course"])delete optionRequests[i][key];
    const [other,catalogue]=await Promise.allSettled([app.callServerTool({name:"plan_major",arguments:optionRequests[i===0?1:0]}),app.callServerTool({name:"list_majors",arguments:{}})]);
    const catalog=catalogue.status==="fulfilled"?catalogue.value:null;
    if(!catalog?.isError&&Array.isArray(catalog?.structuredContent?.majors)) {
      for(const id of ["major2","minor1","minor2","done","next","xfer","hstart","tcore","tcourses"])$(id).value="";$("track2").innerHTML="";$("cert").checked=false;
      const names={major:"major",track:"track",major2:"major2",track2:"track2",entry_year:"entry_year",math_placement:"math",language:"language",language_year:"language_year",minors:"minors",certificate:"certificate",completed:"completed",transfer_units:"transfer_units",hanover_start:"hanover_start",hanover_start_term:"hanover_start_term",transfer_core:"transfer_core",transfer_courses:"transfer_courses",study_abroad_term:"study_abroad_term",early_graduation:"early_graduation"};
      const prefills=Object.fromEntries(Object.entries(names).map(([k,v])=>[`prefill_${v}`,a[k]??null]));
      await app.ontoolresult({structuredContent:{...catalog.structuredContent,...prefills,prefill_next:a.next_year&&a.next_term?`${a.next_year}:${a.next_term}`:""}});
      pick("language",a.language||"");pick("languageYear",String(a.language_year||1));root.querySelector(`input[name="lang"][value="${a.hs_language||"none"}"]`).checked=true;
    }
    options=[];options[i]=d;options[i===0?1:0]=other.status==="fulfilled"?optionData(other.value):{error:"This option could not be generated. Try again."};
    optionEdits=[[],[]];optionEdits[i]=edits;keepEdits=[true,true];optionBusy=[false,false];optionHistory=options.map(p=>p.error?[]:[p]);regenRejected=[[],[]];regenMessage=["",""];chosen=i;
    if(i===2){options[1]=optionData(await app.callServerTool({name:"plan_major",arguments:optionRequests[1]}));}
    includeEarly(i===2?d:options[0]?.early_plan); render();
    await app.updateModelContext({content:[{type:"text",text:screenContext(i)}]}).catch(()=>{});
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
    $("hstartTerm").value = d.prefill_hanover_start_term || "Fall";
    if (d.prefill_hanover_start && root.querySelector(`#hstart option[value="${d.prefill_hanover_start}"]`)) $("hstart").value = String(d.prefill_hanover_start);
    if (d.prefill_transfer_core) $("tcore").value = d.prefill_transfer_core;
    if (d.prefill_transfer_courses) $("tcourses").value = d.prefill_transfer_courses;
    if (d.prefill_hanover_start || d.prefill_transfer_core || d.prefill_transfer_courses) $("xferbox").open = true;
    if (d.prefill_next || d.prefill_completed || d.prefill_transfer_units || $("xferbox").open) $("creditbox").open = true;
    if (d.prefill_math) { const r = root.querySelector(`input[name="math"][value="${d.prefill_math}"]`); if (r) r.checked = true; }
    if (d.prefill_language) pick("language",d.prefill_language);
    if (d.prefill_language_year) pick("languageYear",String(d.prefill_language_year));
    candidates = Array.isArray(d.major_candidates) ? d.major_candidates : [];
    pick("abroad",d.prefill_study_abroad_term||"");$("early").checked=!!d.prefill_early_graduation;
    fillMajors();timelineChoices();
  }
};

$("go").addEventListener("click", async () => {
  const major = $("major").value;
  if (!major) return;
  const m = majors.find((x) => x.id === major);
  const args = {
    major, study_abroad_term:picked("abroad")||undefined, early_graduation:$("early").checked,
    entry_year: Number($("term").value),
    math_placement: root.querySelector('input[name="math"]:checked').value,
    hs_language: root.querySelector('input[name="lang"]:checked').value,
    ...( picked("language") ? {language:picked("language")} : {} ),
    language_year:Number(picked("languageYear")),
    minors: [...new Set([$("minor1").value, $("minor2").value].filter(Boolean))]
  };
  if ($("major2").value) {
    args.major2 = $("major2").value;
    const m2 = majors.find((x) => x.id === args.major2);
    if (m2 && m2.tracks && m2.tracks.length) {
      if (!picked("track2")) return;  // the second major's concentration must be chosen
      args.track2 = picked("track2");
    }
  }
  if ($("cert").checked) args.certificate = certList[0].id;
  if ($("done").value.trim()) args.completed = $("done").value.trim();
  const xfer = Number($("xfer").value);
  if (xfer > 0) args.transfer_units = xfer;
  if ($("next").value) { const [y, t] = $("next").value.split(":"); args.next_year = Number(y); args.next_term = t; }
  args.hanover_start_term = $("hstartTerm").value;
  if ($("hstart").value) args.hanover_start = Number($("hstart").value);
  if ($("tcore").value.trim()) args.transfer_core = $("tcore").value.trim();
  if ($("tcourses").value.trim()) args.transfer_courses = $("tcourses").value.trim();
  if (m && m.tracks && m.tracks.length) {
    if (!picked("track")) return;  // a concentration must be chosen
    args.track = picked("track");
  }
  $("go").disabled = true; $("go").classList.add("busy");
  $("go").textContent = "Planning…";
  $("out").innerHTML = '<p class="busy" role="status">Checking two plans against the requirements…</p>';
  try {
    optionRequests=["balanced","explore"].map(strategy=>({...args,strategy,edits:[]}));
    const settled = await Promise.allSettled(optionRequests.map(arguments_=>app.callServerTool({name:"plan_major",arguments:arguments_})));
    const results = settled.map(r=>r.status==="fulfilled"?r.value:{isError:true,structuredContent:{error:"This option could not be generated. Try again."}});
    options=results.map(optionData); optionEdits=[[],[]]; keepEdits=[true,true]; optionBusy=[false,false]; optionHistory=options.map(p=>p.error?[]:[p]); regenRejected=[[],[]]; regenMessage=["",""]; baseArgs=args; chosen=options[0].error&& !options[1].error?1:0; includeEarly(options[0]?.early_plan); render();
    const text = (results[chosen].content || []).filter((c) => c.type === "text").map((c) => c.text).join("\n");
    await app.updateModelContext({
      content: [{ type: "text", text: `The student filled in the HCplanner form: start Fall ${args.entry_year}${args.next_year ? `, planning from Year ${args.next_year} ${args.next_term}` : ""}${args.completed ? `, completed ${args.completed}` : ""}${args.transfer_units ? `, ${args.transfer_units} other transfer units` : ""}, major ${major}${args.track ? " (" + args.track + ")" : ""}${args.major2 ? ", second major " + args.major2 + (args.track2 ? " (" + args.track2 + ")" : "") : ""}${args.minors.length ? ", minors " + args.minors.join(", ") : ""}${args.certificate ? ", certificate " + args.certificate : ""}, math placement ${args.math_placement}. The card is showing this result:\n\n${text}${planContext()}` }]
    }).catch(() => {});
  } catch (e) {
    $("out").innerHTML = `<p class="err">Something went wrong. Try again in a moment.</p>`;
  } finally {
    $("go").disabled = false;
    $("go").textContent = "Show my plan"; $("go").classList.remove("busy");
  }
});

app.connect().catch(() => { root.querySelector("#out").innerHTML = "<p class=\"err\">Could not connect to ChatGPT. Reload the chat.</p>"; });
