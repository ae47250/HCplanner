import { z } from "zod";
const text = z.string().max(100), title = z.string().max(60), detail = z.string().max(60);
const fit = z.enum(["Best fit", "Worth a look", "Stretch"]);
const sources = z.array(z.object({ label: z.string().max(67), url: z.string().max(230).url().startsWith("https://") })).length(1);
export const guideSchema = z.object({
  profile: text, careers: z.array(z.object({ fit, title, summary: z.string().max(100), sources })).min(4).max(5),
  top_two: z.array(z.object({ fit, title, work: detail, why: detail, watch: detail, titles: detail, skills: detail, sources })).length(2),
  marketable_skills: text, skills_to_add: text, search_terms: z.array(z.string().max(25)).max(10), next_steps: z.array(z.string().max(80)).length(3), source_notes: text
});
const escape = value => value.replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
export function fillGuide(templateText, guide) {
  const g = guideSchema.parse(guide), slots = {};
  if (JSON.stringify(g).length > 12000) throw Error("Guide too long");
  const put = (key, value) => { slots[key] = escape(value); };
  for (const [key, value] of Object.entries({ STUDENT_PROFILE: g.profile, MARKETABLE_SKILLS: g.marketable_skills, SKILLS_TO_ADD: g.skills_to_add, SOURCE_NOTES: g.source_notes })) put(key, value);
  for (const [prefix, items] of [["CAREER", g.careers], ["OPTION", g.top_two]]) items.forEach((item, i) => {
    const key = `${prefix}_${i + 1}_`;
    for (const [field, value] of Object.entries(item)) if (field !== "sources") put(key + field.toUpperCase(), value);
    slots[key + "FIT_CLASS"] = { "Best fit": "", "Worth a look": "look", "Stretch": "stretch" }[item.fit];
    slots[key + "SOURCE_BUTTONS"] = item.sources.map(s => `<a class="src" href="${escape(s.url)}" rel="noreferrer">${escape(s.label)}</a>`).join("");
  });
  slots.SEARCH_TERM_CHIPS = g.search_terms.map(s => `<span class="chip">${escape(s)}</span>`).join("");
  g.next_steps.forEach((s, i) => put(`NEXT_STEP_${i + 1}`, s));
  if (g.careers.length === 4) templateText = templateText.replace(/<article\b[^>]*data-career-index="5"[^>]*>[\s\S]*?<\/article>/, "");
  return templateText.replace(/<!--[^]*?-->/g, "").replace(/\{\{([A-Z_0-9]+)\}\}/g, (_, key) => slots[key]);
}
