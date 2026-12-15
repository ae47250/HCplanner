// One presentation for the checked result on screen and in the exported document.
export function esc(s) { return String(s ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c])); }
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
    const free = parseFloat(m[6]);
    const detail = { sections: {}, labs: new Set() };
    const nx = lines[i + 1] || "";
    const sm = nx.match(/^\s+sections: (.*)$/), lm = nx.match(/^\s+lab: (.*?) \(/);
    if (sm) for (const part of sm[1].split(" | ")) {
      const c = courses.find((cc) => part.startsWith(cc + " "));
      if (c) { detail.sections[c] = part.slice(c.length + 1); if (/ \+ lab /.test(part)) detail.labs.add(c); }
    }
    if (lm) for (const c of lm[1].split(",").map((x) => x.trim())) detail.labs.add(c);
    if (!courses.length && !free) continue;
    rows.push({ year: Number(m[1]), calendar:Number(m[3]), term: m[2] === "Spring/May" ? "May" : m[2], courses, free, units:parseFloat(m[5])+free, detail });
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


const AREA = {LA:"Literary and artistic",HS:"Historical and social",PP:"Philosophical",RP:"Religious",SMSL:"Science and mathematics",SM:"Science and mathematics",SL:"Science with a lab",WL:"World languages",W1:"Writing 1",W2:"Writing 2",S:"Speaking",CP:"Cultural perspectives",QL:"Quantitative literacy",HW:"Health and wellness"};
const CATEGORY = {"eco principles":"Economics principles","management law":"Management and law","accounting finance":"Accounting and finance","internship or alternative":"Internship or approved alternative",marketing:"Marketing",core:"Required courses",math:"Mathematics","track three":"Concentration electives","track all":"Concentration requirements",principles:"Principles",intermediate:"Intermediate economics",statistics:"Statistics","money finance":"Finance",culminating:"Senior seminar",electives:"Electives","math cognate":"Mathematics"};
export const PLAN_CSS = `
:root { color-scheme: light; }
* { box-sizing:border-box; }
body { margin:0; color:#19232d; background:#f4f6f8; font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif; }
.plan { display:flex; flex-direction:column; max-width:900px; margin:24px auto; padding:24px; background:white; }
.plan h1 { font-size:24px; line-height:1.25; margin:0 0 6px; }
.plan h2 { font-size:19px; margin:20px 0 10px; }
.plan h3 { font-size:16px; margin:12px 0 6px; }
.plan p { margin:6px 0; }
.plan .muted,.plan .meta { color:#4b5663; opacity:1; font-size:14px; }
.plan .eyebrow { font-size:14px; font-weight:600; color:#48596b; margin-bottom:6px; }
.plan .legend { display:flex; flex-wrap:wrap; gap:6px; margin:14px 0 6px; }
.plan .key { display:inline-block; padding:3px 8px; font-size:14px; border:1px solid var(--role); background:var(--fill); }
.plan .m,.plan .m1 { --role:#176a44; --fill:#e4f1e9; }
.plan .m2 { --role:#9b4d0d; --fill:#fff0dc; }
.plan .mi,.plan .mi1 { --role:#74358c; --fill:#f1e8f6; }
.plan .mi2 { --role:#167178; --fill:#e1f3f3; }
.plan .ct { --role:#99425e; --fill:#f9e9ef; }
.plan .c { --role:#2454b8; --fill:#e8eefb; }
.plan .f,.plan .s { --role:#68717c; --fill:#f7f8fa; }
.plan .schedule { table-layout:fixed; border-collapse:separate; border-spacing:6px 0; width:100%; margin:0 -6px; font-size:16px; }
.plan .schedule th { text-align:left; font-size:14px; color:#36495f; padding:7px 0; }
.plan .schedule th:first-child { width:66px; }
.plan .schedule td { vertical-align:top; border-top:1px solid #cad2da; padding:7px 0; }
.plan .schedule tbody th { vertical-align:top; border-top:1px solid #cad2da; }
.plan .calendar { display:block; font-size:12px; font-weight:400; }
.plan .course { display:block; margin:0 0 5px; padding:5px 7px; border:1px solid var(--role); border-radius:3px; background:var(--fill); font-size:16px; line-height:1.25; break-inside:avoid; overflow-wrap:anywhere; }
.plan .combo { background:linear-gradient(135deg,#e4f1e9 50%,#fff0dc 50%); }
.plan .course strong { font-weight:700; }
.plan .course .topline { display:flex; gap:6px; align-items:baseline; justify-content:space-between; }
.plan .course .role { white-space:nowrap; font-size:12px; font-weight:700; }
.plan .course .title { display:block; margin-top:1px; }
.plan .course .unit { font-size:12px; color:#4b5663; }
.plan .course.choice { min-height:52px; background:#fff; }
.plan .course.fraction { border:1px dashed #66788a; }
.plan .requirements { display:block; columns:2; column-gap:18px; order:1; }
.plan .requirement-note { grid-column:1 / -1; }
.plan .group { break-inside:avoid; margin:0 0 12px; }
.plan .cards { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:5px; }
.plan .core-groups { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:0 18px; }
.plan .cards .topline { flex-wrap:nowrap; gap:3px; }
.plan .cards .topline strong { white-space:nowrap; }
.plan .cards .role { font-size:11px; }
.plan .sections { order:3; } .plan .next { order:4; }
.plan .cards .course { font-size:13px; margin:0; min-width:0; }
.plan .cards .title { display:block; }
.plan .cards .course { border:1px solid var(--role); padding:4px 7px; }
.plan .warn { padding:9px 11px; margin:10px 0; font-size:14px; background:#fff5dc; border:1px solid #936309; border-radius:0; }
.plan .notes { order:2; margin-top:24px; border-top:1px solid #cad2da; }
.plan .notes ol { padding-left:23px; font-size:16px; }
.plan .notes li { margin-bottom:8px; }
.toolbar { max-width:900px; margin:16px auto; display:flex; gap:12px; align-items:center; padding:0 16px; font-size:16px; }
.toolbar button,.plan button { padding:9px 16px; font:600 16px/1.3 system-ui; background:#176a44; color:#fff; border:0; border-radius:5px; cursor:pointer; }
@media screen and (max-width:650px) {
 .plan { padding:16px; margin:0; } .plan .requirements { columns:1; } .plan .core-groups { grid-template-columns:1fr; }
 .toolbar { flex-wrap:wrap; } .plan .schedule,.plan .schedule tbody,.plan .schedule tr,.plan .schedule td,.plan .schedule tbody th { display:block; width:auto; }
 .plan .schedule caption { display:block; width:100%; text-align:left; } .plan .schedule thead { display:none; } .plan .schedule { margin:0; }
 .plan .schedule td { border:0; padding:5px 0; } .plan .schedule td::before { content:attr(data-term); display:block; font-weight:600; margin:4px 0; }
 .plan .schedule th:first-child { width:auto; margin-top:14px; } .plan .calendar { display:inline; margin-left:8px; }
}
@media screen and (max-width:400px) { .plan .cards { grid-template-columns:1fr; } }
@page { size:Letter; margin:.3in .3in .55in;
 @bottom-left { content:"Planning guide, not an official degree audit. Confirm with your advisor and the Registrar."; font:7pt system-ui; }
 @bottom-right { content:"Page " counter(page) " of " counter(pages); font:7pt system-ui; }
}
.plan .next-step { border:1px solid #8a99a7; background:#f4f6f8; padding:8px 10px; }
.plan .catalogue { font-size:12px; line-height:1.4; }
.plan .program-block { position:relative; }
.plan .first-heading { position:absolute; top:0; left:0; right:0; background:white; z-index:1; }
.plan .program-list { width:100%; border-collapse:collapse; }
.plan .program-list th { text-align:left; }
.plan .program-list td { vertical-align:top; }
.plan .summary { margin:10px 0; }
@media print {
 body { background:white; font-size:9pt; line-height:1.3; } .toolbar,.screen-only,.edit-controls,.drop-target { display:none!important; }
 .plan { display:block; max-width:none; margin:0; padding:0; }
 .plan h1 { font-size:17pt; } .plan h2 { font-size:12pt; margin:7pt 0 4pt; } .plan h3 { font-size:10pt; margin:5pt 0 3pt; }
 .plan p { margin:4pt 0; } .plan .meta,.plan .muted,.plan .eyebrow,.plan .key { font-size:8pt; }
 .plan .legend { margin:5pt 0; gap:4pt; } .plan .key { padding:2pt 4pt; }
 .plan .schedule { --grid-size:9pt; font-size:var(--grid-size); border-spacing:4pt 0; }
 .plan .schedule th { font-size:var(--grid-size); padding:3pt 0; } .plan .schedule th:first-child { width:42pt; }
 .plan .schedule td { padding:2pt 0; } .plan .calendar { font-size:var(--grid-size); }
 .plan .schedule .course { display:grid; grid-template-columns:auto minmax(0,1fr) auto; gap:3px; align-items:baseline; font-size:var(--grid-size); line-height:1.1; padding:0 3px; margin:0 0 1px; overflow-wrap:normal; }
 .plan .schedule .topline { display:contents; } .plan .schedule .course strong { white-space:nowrap; }
 .plan .schedule .role { grid-column:3; grid-row:1; font-size:var(--grid-size); }
 .plan .schedule .title { grid-column:2; grid-row:1; margin:0; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
 .plan .schedule .choice { min-height:0; } .plan .schedule .choice .title { white-space:normal; overflow:visible; grid-column:1 / -1; grid-row:2; }
 .plan .schedule .unit { font-size:var(--grid-size); } .plan .schedule .section-time,.plan .schedule .lab-note { display:none; }
 .plan .requirements { display:block; break-before:page; columns:2; column-gap:16pt; } .plan .requirements .cards { display:block; }
 .plan .cards .course { font-size:9pt; margin:2pt 0; padding:2pt 4pt; }
 .plan .cards .topline { display:inline; } .plan .cards .title { display:inline; margin-left:4pt; } .plan .cards .role { float:right; margin-left:4pt; }
 .plan .core-groups { display:block; } .plan .group { break-inside:avoid; }
 .plan .program-list thead { display:table-header-group; } .plan .program-list tr { break-inside:avoid; }
 .plan .program-list { margin-bottom:9pt; } .plan .program-list .group { margin:0; }
 .plan .catalogue { font-size:8pt; line-height:1.35; }
 .plan .notes { margin:8pt 0 0; border:0; } .plan .notes ol { font-size:9pt; margin:4pt 0; padding-left:20px; } .plan .notes li { margin-bottom:4pt; }
 .plan .warn { font-size:9pt; margin:5pt 0; padding:5pt 7pt; break-inside:avoid; }
 .plan .sections ul { font-size:9pt; columns:2; padding-left:18px; }
 .plan h2,.plan h3,.plan .nh { break-after:avoid; } .plan * { print-color-adjust:exact; -webkit-print-color-adjust:exact; }
}

`;
export function renderPlan(d, args={}, editable=false) {
 const LABELS=d.labels||{}, TITLES=d.titles||{};
 const shown=c=>LABELS[c]||c;
 const shownText=s=>String(s).replace(/\b[A-Z]{2,5} 9\d\d\b/g,shown);
 const noTerm=u=>!u||!(u.required_units||u.free_units)?"":` Even then, ${[u.required_units?`${u.required.length} required courses (${u.required.map(shown).join(", ")})`:"",u.free_units?`${u.free_units} units of your own choice`:""].filter(Boolean).join(" and ")} would still need a term.`;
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


 const rows=termRows(d.plan_text||""), ns=notes(d.plan_text||""), upper=d.free_courses_is_overestimate;
 const away=awayBlock(d.plan_text||""), left=notPlaced(d.plan_text||"");
 const programs=(d.programs||[]).map(p=>({...p,role:p.role==="M1"&&!d.major2?"M":p.role.replace(/^MI/,"Mi")})).sort((a,b)=>["M","M1","M2","Mi","Mi1","Mi2","CT"].indexOf(a.role)-["M","M1","M2","Mi","Mi1","Mi2","CT"].indexOf(b.role)), core=d.core_groups||[];
 const roles={};
 for(const p of programs) for(const g of p.groups) for(const c of g.courses) (roles[c]??=new Set()).add(p.role);
 for(const g of core) for(const c of g.courses) (roles[c]??=new Set()).add("C");

 const done=new Set(d.completed||[]);
 function card(c,detail,compact=false) {
  const base=c.replace(/ \(\d+\/\d+\)$/,""), rr=[...(roles[base]||[])];
  if(!rr.length) rr.push("F");
  const main=rr.find(r=>["M","M1","M2"].includes(r))||(rr.includes("C")?"C":rr[0]), sec=detail?.sections?.[c];
  const title=LABELS[base]?"":TITLES[base]||"";
  const piece=c.match(/ \(\d+\/(\d+)\)$/), unit=piece&&/ 9\d\d$/.test(base)?d.course_units?.[base]/Number(piece[1]):d.course_units?.[base];
  const canEdit=editable&&!compact&&c===base&&base!=="FY 101"&&/^[A-Z]{2,5} \d{3}[A-Z]?$/.test(base)&&!/ 9\d\d/.test(base);
  return `<div class="course ${main.toLowerCase()}${rr.includes("M1")&&rr.includes("M2")?" combo":""}"${canEdit?` data-course="${esc(base)}" tabindex="0" role="button" aria-pressed="false" draggable="true" aria-label="Move or replace ${esc(base)}"`:""} title="${esc(title)}"><span class="topline"><strong>${esc(shown(base))}${!compact&&unit!==undefined&&unit!==1?` <span class="unit">(${unit})</span>`:""}${c!==base?` ${esc(c.slice(base.length))}`:""}</strong><span class="role">${esc(rr.join("+"))}</span></span>${title?`<span class="title">${esc(title)}</span>`:""}${!compact&&detail?.labs?.has(c)?'<span class="unit lab-note">Includes a lab</span>':""}${sec&&!compact?`<span class="unit section-time">Section ${esc(sec)}</span>`:""}${done.has(base)?'<span class="unit">Already counted</span>':""}</div>`;
 }
 const count=rows.reduce((s,t)=>s+t.free,0), gap=Math.max(0,Number(d.free_courses)||0), fraction=gap%1;
 let choiceIndex=0;
 const choice=()=>{const final=++choiceIndex===Math.ceil(gap)&&fraction>0;return `<div class="course f choice${final?" fraction":""}"><span class="topline"><strong>Your choice</strong><span class="role">1 unit</span></span>${final?`<span class="title">Completes the remaining ${fraction} unit</span>`:""}</div>`;};
 const years=[1,2,3,4].map(y=>{
  const yr=rows.filter(t=>t.year===y); if(!yr.length&&!away) return "";
  if(away&&y>=away.from&&y<=away.to) return y===away.from?`<tr><th scope="row">Years ${away.from}–${away.to}</th><td colspan="3">${esc(away.where)}: ${esc(away.text)}</td></tr>`:"";
  return `<tr><th scope="row">Year ${y}<span class="calendar">${Number(args.entry_year||2026)+y-1}–${String(Number(args.entry_year||2026)+y).slice(2)}</span></th>${["Fall","Winter","May"].map(term=>{const t=yr.find(t=>t.term===term), target=`${y}:${term==="May"?"Spring":term}`;return `<td data-term="${term}"${editable?` data-target="${target}"`:""}>${t?`<div class="term-units">${t.units}${term==="May"?` unit${t.units===1?"":"s"}`:" of 4 units"}</div>`+t.courses.map(c=>card(c,t.detail)).join("")+Array.from({length:Math.floor(t.free)},choice).join(""):"<span class=muted>—</span>"}${editable?`<button type="button" class="drop-target" data-target="${target}" aria-label="Move selected course to Year ${y} ${term}">Move here</button>`:""}</td>`;}).join("")}</tr>`;
 }).join("");
 const groups=gs=>gs.filter(g=>g.courses.length).map(g=>`<section class="group"><h3>${esc(CATEGORY[g.label]||(g.label?g.label.charAt(0).toUpperCase()+g.label.slice(1):AREA[g.area]))}${g.area?` (${g.area==="SMSL"?"SM/SL":g.area})`:""}</h3><p class="muted">planned ${g.courses.length} of ${g.courses.length}</p><div class="cards">${g.courses.map(c=>card(c,null,true)).join("")}</div></section>`).join("");
 const warnings=`    ${d.if_core_overlap_allowed ? `<div class="warn">Read the cautious way (a major or minor course does not also count for the Core), this plan ${Number(d.free_courses) < 0 ? "needs more than 35 units" : "does not fit in four years"}. If the Registrar allows a course to count for both, it leaves ${esc(d.if_core_overlap_allowed.free_courses)} classes of your choice${d.if_core_overlap_allowed.fits_four_years ? " and fits in four years" : ""}.${esc(noTerm(d.if_core_overlap_allowed.unplaced))} Ask your advisor which rule applies.</div>` : ""}
    ${(d.completed || []).length || d.transfer_units || (d.transfer_core || []).length ? `<div class="warn">Counted as done: ${esc([...new Set((d.completed || []).map(shown))].join(", ") || "none")}${d.transfer_units ? ` plus ${esc(d.transfer_units)} unit(s) of other credit` : ""}${(d.transfer_core || []).length ? `, and ${esc(d.transfer_core.length)} unit(s) of transfer credit filling Core areas (${esc(d.transfer_core.join(", "))})` : ""}. The plan below shows only what is still to take, and the number above counts only the choices you still have.</div>` : ""}
    ${ns.some((x) => /^Few courses entered: /.test(x)) ? `<div class="warn">${esc(ns.find((x) => /^Few courses entered: /.test(x)).replace(/^Few courses entered: /, ""))}</div>` : ""}
    ${ns.some((x) => /^At least half at Hanover: /.test(x)) ? `<div class="warn">${esc(ns.find((x) => /^At least half at Hanover: /.test(x)).replace(/^At least half at Hanover: /, ""))}</div>` : ""}
    ${d.unplaced && (d.unplaced.required_units || d.unplaced.free_units) ? `<div class="warn">Not yet in a term: ${esc([d.unplaced.required_units ? `${d.unplaced.required_units} required unit${d.unplaced.required_units === 1 ? "" : "s"} (${d.unplaced.required.map(shown).join(", ")})` : "", d.unplaced.free_units ? `${d.unplaced.free_units} unit${d.unplaced.free_units === 1 ? "" : "s"} of your own choice` : ""].filter(Boolean).join(" and "))}. Core and language courses here are examples: another course that meets the same requirement works too. Ask the Nursing director how to fit them: a summer course, Ivy Tech credit that transfers, or a heavier term with your advisor's approval.</div>` : ""}
    ${away ? `<div class="warn">Year 1 is a suggested order: the catalogue lists these courses but not when to take them. Confirm it with the Nursing director.</div>` : ""}
    ${ns.some((x) => /^Planned late: /.test(x)) ? `<div class="warn">Some courses are planned later than the catalogue expects (see 'Planned late' in the advisor notes). Ask your advisor what this means for you.</div>` : ""}
    ${upper ? `<div class="warn">This planner doesn't include every requirement for this major yet. Expect fewer choices than shown.</div>` : ""}
    ${d.hs_language === "three_plus" ? `<div class="warn">You took 3 or more years of a language. To continue it, you start at 116 or higher, set by the placement test. The language courses below are an example.</div>` : d.hs_language === "some" ? `<div class="warn">To continue your high-school language, take the placement test first. You may start above the first course shown below.</div>` : ""}
    ${d.needs_minor ? `<div class="warn">This major also needs a minor of 5-6 courses (unless you have a second major or the Teaching Diverse Learners Program). The plan holds 5 places for it, shown as Minor course, and the number above already counts them. Pick a minor under Minors to see its real courses.</div>` : ""}
    ${(d.two_theses || []).map((r) => `<div class="warn">${esc(r.text)}</div>`).join("")}
    ${d.winter_load_note ? `<div class="warn">${esc(d.winter_load_note)}</div>` : ""}
    ${(d.tuition_terms || []).length ? `<div class="warn">This plan costs extra tuition in ${esc(d.tuition_terms.join(", "))}: more than 4.50 units in Fall, or more than 5.50 across a Winter and the Spring after it (catalogue p.14).</div>` : ""}
    ${(d.approval_terms || []).length ? `<div class="warn">${esc(d.approval_terms.join(", "))} ${d.approval_terms.length > 1 ? "have" : "has"} more than the normal load and ${d.approval_terms.length > 1 ? "need" : "needs"} your advisor's approval (up to 5.25 units; not while on academic probation). See the advisor notes.</div>` : ""}
    ${Number(d.over_four_years) > 0 ? `<div class="warn">These programs need about ${esc(d.over_four_years)} more units than fit in four years at a normal load. Talk to your advisor: it can mean an overload, a summer course, or dropping a minor.</div>` : ""}
    ${d.requires_second_major ? `<div class="warn">This major also needs a second major in a teaching subject. Pick it under Second major to see the real number.</div>` : ""}
    ${d.certificate_name ? `<div class="warn">${esc(d.certificate_name.replace(" (certificate)", ""))} certificate: you must be accepted into the program, and it also needs co-curricular workshops and a paid internship, which are not in this plan.</div>` : ""}
    ${(() => { const nc = [...new Set(((d.plan_text || "").match(/No catalogue entry: [A-Z]{2,5} \d{3}/g) || []).map((x) => x.slice(20)))]; return nc.length ? `<div class="warn">${esc(nc.join(", "))} ${nc.length > 1 ? "have" : "has"} no course description in the 2026-27 catalogue. The plan counts ${nc.length > 1 ? "them" : "it"} as the program prints ${nc.length > 1 ? "them" : "it"}; ask the department what to take.</div>` : ""; })()}
`;
 const programName=p=>p.name.split(" - ")[0].replace(/ \([^)]*\)/g,"").replace(/ (major|minor|certificate)$/i,"")+(p.role.startsWith("Mi")?" minor":p.role==="CT"?" certificate":" major");
 const nextNote=ns.find(n=>/^Next registration:/i.test(n));
 const orderedNotes=[...ns.filter(n=>REG_NOTE.test(n)),...ns.filter(n=>!REG_NOTE.test(n))];
 const registrar=orderedNotes.findIndex(n=>/^Ask the Registrar:/.test(n))+1;
 const yearly=[1,2,3,4].map(y=>rows.filter(t=>t.year===y).flatMap(t=>t.courses).reduce((sum,c)=>{const base=c.replace(/ \(\d+\/\d+\)$/,""), part=c.match(/ \(\d+\/(\d+)\)$/);return sum+([...(roles[base]||[])].some(r=>/^M/.test(r))?(d.course_units?.[base]??1)/(part&&/ 9\d\d$/.test(base)?Number(part[1]):1):0);},0));
 return `<article class="plan${editable?" editable":""}"><section class="plan-main"><header><div class="eyebrow">HANOVER COLLEGE · YOUR COURSE PLAN${d.strategy?` · ${d.strategy==="explore"?"EXPLORE THE MAJOR":"BALANCED"}`:""}</div><h1>${esc(d.name)}${d.major2_name?` + ${esc(d.major2_name)}`:""}</h1>${[d.track,d.track2,...(d.minor_names||[]).map(n=>n+" minor"),d.certificate_name].filter(Boolean).length?`<p class="meta">${[d.track,d.track2,...(d.minor_names||[]).map(n=>n+" minor"),d.certificate_name].filter(Boolean).map(esc).join(" · ")}</p>`:""}<p class="meta">Starts Fall ${esc(args.entry_year||2026)} · 2026–27 catalogue · ${rows.length} terms shown</p></header>
 <p>Student: ____________ &nbsp; Advisor: ____________ &nbsp; Date: ____________</p>
 <p><b>Planning guide, not an official degree audit</b></p>
 <div class="next-step"><b>Your next step</b><p>${esc(nextNote?nextNote.replace(/^Next registration:\s*/i,""):"Take this plan to your advisor before you register.")}</p></div>
 ${registrar?`<p>Open question for the Registrar: see note ${registrar}</p>`:""}
 <p class="summary"><b>Planned: ${rows.length?Number((Number(d.units_used)+count).toFixed(2)):d.units_used} units</b> (35 needed) · ${upper?"Up to ":""}${count} class${count===1?"":"es"} of your choice${fraction?"; final full-unit choice fills the fractional gap":""}. Shared courses count once.</p>
 <p>Major and minor units by year: ${yearly.join(" / ")}</p>
 <div class="legend" aria-label="Course color and label key">${programs.map(p=>`<span class="key ${p.role.toLowerCase()}"><b>${p.role}</b> ${esc(programName(p))}</span>`).join("")}<span class="key c"><b>C</b> Hanover Core</span><span class="key f"><b>F</b> Other course</span>${d.major2?'<span class="key m1 combo"><b>Combo</b> counts for both majors</span>':""}</div>
 <p class="muted">A tag such as M1+C means the course counts for both.</p>

 <h2>Courses by term</h2>${editable&&rows.length?`<div class="edit-controls"><p id="moveStatus" role="status">Select a course card, then choose a destination term. On a computer, you can also drag the card.</p><button id="cancelSelection" type="button" hidden>Cancel move</button><button id="moveInstead" type="button" hidden></button><p id="moveError" class="edit-error" role="alert" hidden></p><div id="replaceBox" hidden><label for="replaceWith">Replace <strong id="selectedCourseText"></strong> with another course</label><input id="replaceWith" type="text" maxlength="9" placeholder="FRE 115"><button id="replaceCourse" type="button">Check replacement</button></div></div>`:""}${rows.length?`<table class="schedule"><caption class="muted">Suggested order · units shown for part-unit courses</caption><thead><tr><th scope="col">Year</th><th scope="col">Fall</th><th scope="col">Winter</th><th scope="col">Spring / May</th></tr></thead><tbody>${years}</tbody></table>`:'<p class="warn">No four-year term schedule is available. See the advisor notes.</p>'}
 ${left.length?`<h3>Not yet placed</h3><div class="cards">${left.map(c=>card(c)).join("")}</div>`:""}</section>
 <section class="requirements"><h2>Courses for your programs</h2>${programs.map(p=>`<div class="program-block"><h3 class="first-heading">${esc(p.role)} · ${esc(programName(p))}</h3><table class="program-list"><thead><tr><th><h3>${esc(p.role)} · ${esc(programName(p))} <span class="muted">(continued)</span></h3></th></tr></thead><tbody>${p.groups.filter(g=>g.courses.length).map(g=>`<tr><td>${groups([g])}</td></tr>`).join("")}</tbody></table></div>`).join("")}<h2>Hanover Core covered</h2><div class="core-groups">${groups(core)}</div><p class="muted requirement-note">A course may appear under more than one requirement. It is still one course.</p></section>
 <section class="catalogue">${programs.map(p=>`<h3>${esc(programName(p))}</h3><h3>Catalogue text (2026-27, p. ${esc(p.page)}), for checking</h3><p class="catalogue-quote">${esc(p.quote||"").replace(/\b(only one|one of|at least|at the 100-level|Total of|or|any|(?:\d+(?:\.\d+)?|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve) courses?)\b/gi,"<b>$1</b>")}</p>`).join("")}</section>
 ${warnings}
 <section class="notes"><h2>Notes for you and your advisor</h2>
      <p class="muted">The order of classes is a suggestion. Where the Core offers many choices, the class shown is one example.${/Core Knowledge area: no/.test(d.plan_text || "") ? " This number counts each class once; if the Registrar lets some classes count for both the major and the Core, you get a few more choices." : ""}</p>

      ${ns.filter(t=>REG_NOTE.test(t)).map((t,i)=>`<ol start="${i+1}"><li class="warn">${esc(t)}</li></ol>`).join("")}
      ${(() => { const g = noteGroups(d.plan_text || ""); let n = ns.filter(t=>REG_NOTE.test(t)).length;
        return (g.status ? `<p><b>Status:</b> ${esc(g.status)}</p>` : "")
          + g.groups.map((x) => `${x.head ? `<p class="nh"><b>${esc(x.head)}</b></p>` : ""}<ol start="${n + 1}">${x.items.map((t) => (n++, `<li${REG_NOTE.test(t)?' class="warn"':""}>${esc(t)}</li>`)).join("")}</ol>`).join(""); })()}


 </section>
 <section class="sections"><h2>Published section options · 2026–27 schedule</h2><p class="muted">Suggested sections, not registrations. Check availability before registering.</p>
 ${rows.filter(t=>Object.keys(t.detail.sections).length).map(t=>`<h3>${t.term} ${t.calendar}</h3><ul>${Object.entries(t.detail.sections).map(([c,sec])=>`<li><b>${esc(shown(c))}</b> · section ${esc(sec)}</li>`).join("")}</ul>`).join("")}
 ${rows.flatMap(t=>[...t.detail.labs].filter(c=>!t.detail.sections[c]).map(c=>`<p class="muted">${esc(shown(c))} · ${t.term} ${t.calendar}: a lab is required; its section and time are not yet published in the available schedule.</p>`)).join("")}
 </section><p class="next"><b>Next step:</b> take this plan to your advisor before you register.</p></article>`;
}
const PRINT_SCRIPT=`function fitPrint() {
 const main=document.querySelector(".plan-main"), grid=main?.querySelector(".schedule");
 if(!grid)return;
 const measure=document.createElement("style");
 measure.textContent=Array.from(document.styleSheets).flatMap(s=>Array.from(s.cssRules)).filter(r=>r.conditionText==="print").map(r=>Array.from(r.cssRules).map(x=>x.cssText).join("\\n")).join("\\n")+"body{width:7.9in}";
 document.head.append(measure);
 for(let size=9;size>=7;size-=.25){grid.style.setProperty("--grid-size",size+"pt");if(main.getBoundingClientRect().height<=10.15*96)break;}
 main.dataset.printFits=String(main.getBoundingClientRect().height<=10.15*96);
 measure.remove();
}
addEventListener("beforeprint",fitPrint);`;
export function planDocument(d,args) {
 return `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${esc(d.name)} — Hanover course plan</title><style>${PLAN_CSS}</style></head><body><div class="toolbar"><button onclick="window.print()">Print / save PDF</button><span>Same plan as on screen. Advisor notes follow on a new page.</span></div>${renderPlan(d,args)}<script>${PRINT_SCRIPT}</script></body></html>`;
}
