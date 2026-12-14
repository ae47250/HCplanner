// Read-only projection. Reuse the same labels and warnings as the print view.
import {renderPlan, AREA, CATEGORY} from "./plan-view.js";

function describe(p, args, edits) {
  if (!p || p.error || p.checked_by_oracle !== true)
    return {unavailable:p?.error || "No checked result."};
  const view = document.createElement("template");
  view.innerHTML = renderPlan(p,args);
  const lines = selector => Array.from(view.content.querySelectorAll(selector), e=>e.textContent.trim());
  const warnings = lines(".warn, .notes p:not(.muted):not(.nh)");
  const notes = lines(".notes li");
  const show = c=>p.labels?.[c] || c;
  const courses = {};
  function add(raw, fact) {
    const code = show(raw.replace(/ \(\d+\/\d+\)$/, ""));
    (courses[code] ??= []).push(fact);
  }
  for (const pr of p.programs || []) for (const g of pr.groups || [])
    for (const c of g.courses) add(c,pr.name+" · "+(CATEGORY[g.label] || g.label || "program"));
  for (const g of p.core_groups || []) for (const c of g.courses)
    add(c,"Core · "+(AREA[g.area] || g.area)+" ("+g.area+")");
  const terms = (p.terms || []).map(t=>{
    const term = "Year "+t.year+" "+t.kind;
    for (const c of t.courses) add(c,term);
    return {term,courses:t.courses.map(show),choices:t.free};
  });
  const upper = p.free_courses_is_overestimate ? "at most " : "";
  const units = p.free_courses < 0
    ? `The plan uses ${p.units_used} units, ${-p.free_courses} above the 35-unit minimum. No elective space remains.`
    : `Of the 35 units needed, this plan allocates ${p.units_used}. That leaves ${upper}${p.free_courses} elective units. A shared course counts once toward 35. Whole courses can take you above 35.`;
  return {units,warnings,notes,courses,terms,edits,completed:p.completed,transferUnits:p.transfer_units,
    unplaced:p.unplaced,programs:(p.programs||[]).map(x=>x.name)};
}

export function snapshot(options, args, edits, chosen, problem, revision) {
  const names = ["Balanced","Explore"];
  const plans = options.map((p,i)=> i===1 && problem ? {unavailable:problem} :
    describe(p,{...args,strategy:i?"explore":"balanced"},edits[i]));
  const active = plans[chosen];
  if (active.unavailable) return {revision,active:null};
  const comparison = plans.map((p,i)=> names[i]+" — "+(p.unavailable || p.units)).join("\n");
  const differences = [];
  if (!plans.some(p=>p.unavailable)) {
    for (const term of new Set(plans.flatMap(p=>p.terms.map(t=>t.term)))) {
      const rows=plans.map(p=>p.terms.find(t=>t.term===term));
      const changed=rows.map((t,i)=>t?.courses.filter(c=>!rows[1-i]?.courses.includes(c))||[]);
      if(changed.some(a=>a.length) || rows[0]?.choices!==rows[1]?.choices)
        differences.push(term+" — "+rows.map((t,i)=>names[i]+": "+(changed[i].join(", ")||"—")+" ("+(t?.choices??0)+" choices)").join(" · "));
    }
  }
  const compare=[comparison, differences.length ? "First differences by term (only courses that differ are listed)" : "",...differences.slice(0,4)].filter(Boolean).join("\n");
  return {revision,active:names[chosen],inputs:args,plans,compare,answers:answers(active,compare)};
}

// Answers are derived only from the checked results. The portal can select one
// by topic, but never has to reconstruct rules, totals or a course assignment.
function answers(p, comparison) {
  const entries = Object.entries(p.courses);
  const summary = [
    "These are planned courses, not proof of completion. Confirm the final requirements with your advisor.",
    ...p.terms.filter(t=>t.courses.length).map(t=>t.term+": "+t.courses.join(", ")),
    p.unplaced?.required_units ? "Required units still without a term: "+p.unplaced.required_units : ""
  ].filter(Boolean).join("\n");
  return {
    units:p.units,
    compare:comparison,
    remaining:summary,
    warnings:[...p.warnings,...p.notes].join("\n\n") || "Review your plan with your advisor.",
    credit:"Recorded courses: "+(p.completed?.join(", ") || "none listed")+
      ". Other transfer units: "+(p.transferUnits??0)+". Check your entries in Change your choices.",
    abroad:"This result does not verify a study-abroad term. Review the courses for the semester you have in mind with your advisor before making arrangements.",
    change:"I can explain the displayed results. To try a change, use the planner controls above. Your plan is unchanged.",
    unknown:"I can’t verify that from this plan. Ask about elective units, the two options, a course code or advisor notes.",
    course:Object.fromEntries(entries.map(([code,uses])=>[code,
      [code+" appears here for "+uses.join(" · ")+".",
       "This shows how the plan uses the course. Another course may also qualify.",
       ...p.notes.filter(n=>n.includes(code))].join("\n")]))
  };
}
