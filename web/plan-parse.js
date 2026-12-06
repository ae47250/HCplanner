// Reads the planner's plan text (term plan, course table, advisor notes). Shared by the ChatGPT form
// (web/planner-widget.js) and the printable plan page (web/print-page.js), so both show the same plan.
// Pure functions only: no page, no globals.

export function termRows(planText) {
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
    const tot = lines[i].match(/= ([\d.]+) of ([\d.]+)\s*$/);  // "= 3.75 of 4": units planned and the term's normal load
    rows.push({ year: Number(m[1]), term: m[2] === "Spring/May" ? "May" : m[2], courses, free, detail,
      freeUnits: parseFloat(m[6]), units: tot ? parseFloat(tot[1]) : null, load: tot ? parseFloat(tot[2]) : null });
  }
  return rows;
}

// A program partly at another school (Nursing 1+2+1): the years away are one line in the plan text, and courses that do not
// fit the Hanover terms are listed on another.
export function awayBlock(planText) {
  const m = planText.match(/^\s+Years (\d)-(\d) (.*?) (\d{4})-(\d{2}): (.*)$/m);
  return m ? { from: Number(m[1]), to: Number(m[2]), where: m[3], text: m[6] } : null;
}
export function notPlaced(planText) {
  const m = planText.match(/^\s+Not placed in a Hanover term: (.*?) \(see/m);
  return m ? m[1].split(",").map((x) => x.trim()) : [];
}

export function courseKinds(planText) {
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

// Advisor notes: a STATUS line, then headings (lines with no number) each followed by numbered notes.
// Every row of the course table: code, the "counts toward" text (cut to the column width), Core Knowledge and Skills codes.
export function courseRows(planText) {
  const out = [];
  const lines = planText.split("\n");
  const h = lines.findIndex((l) => l.startsWith("course") && l.includes("counts toward"));
  if (h < 0) return out;
  const a = lines[h].indexOf("counts toward"), b = lines[h].indexOf("Knowledge"), k = lines[h].indexOf("Skills"), e = lines[h].indexOf("conflict");
  for (const l of lines.slice(h + 1)) {
    const m = l.match(/^([A-Z]{2,5} \d{3}[A-Z]?)\s/);
    if (!m) { if (l.startsWith("units used")) break; continue; }
    const list = (x) => x.trim() ? x.trim().split(",").map((y) => y.trim()).filter(Boolean) : [];
    out.push({ code: m[1], slot: l.slice(a, b).trim(), knowledge: list(l.slice(b, k)), skills: list(l.slice(k, e < 0 ? undefined : e)) });
  }
  return out;
}

export function noteLines(planText) {
  const i = planText.search(/^ADVISOR NOTES\s*$/m);
  return i < 0 ? [] : planText.slice(i).split("\n").slice(1).filter((l) => l.trim());
}
export function planNotes(planText, shownText = (s) => s) {
  return noteLines(planText).filter((l) => /^\s*\d+\.\s/.test(l)).map((l) => shownText(l.replace(/^\s*\d+\.\s*/, "").trim()));
}
export function planNoteGroups(planText, shownText = (s) => s) {
  const out = { status: "", groups: [] };
  for (const l of noteLines(planText)) {
    if (/^STATUS: /.test(l)) out.status = l.slice(8);
    else if (/^\s*\d+\.\s/.test(l)) {
      if (!out.groups.length) out.groups.push({ head: "", items: [] });
      out.groups[out.groups.length - 1].items.push(shownText(l.replace(/^\s*\d+\.\s*/, "").trim()));
    } else out.groups.push({ head: l.trim(), items: [] });
  }
  out.groups = out.groups.filter((g) => g.items.length);
  return out;
}

