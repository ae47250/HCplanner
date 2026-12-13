import { z } from "zod";
const string = z.string(), fit = z.enum(["Best fit", "Worth a look", "Stretch"]);
const sources = z.array(z.object({ label: string, url: string }));
export const toolSchema = z.object({
  profile: string, careers: z.array(z.object({ fit, title: string, summary: string, sources })),
  top_two: z.array(z.object({ fit, title: string, work: string, why: string, watch: string, titles: string, skills: string, sources })),
  marketable_skills: string, skills_to_add: string, search_terms: z.array(string), next_steps: z.array(string), source_notes: string
});
export const PRINT_ERROR = "Guide too long for the print link. Shorten it and call again.";
export const guideSchema = toolSchema.refine(g => {
  const length = s => Array.from(s).length, within = (s, n) => length(s) <= n;
  const validSources = ss => ss.length === 1 && ss.every(s => within(s.label, 80) && within(s.url, 300) && z.url().safeParse(s.url).success && /^https:\/\//.test(s.url));
  return within(g.profile, 300) && g.careers.length >= 4 && g.careers.length <= 5
    && g.careers.every(c => within(c.title, 80) && within(c.summary, 320) && validSources(c.sources))
    && g.careers.reduce((n, c) => n + length(c.summary), 0) <= 1200
    && g.top_two.length === 2 && g.top_two.every(o => within(o.title, 80) && [o.work, o.why, o.watch, o.titles, o.skills].every(s => within(s, 170)) && validSources(o.sources))
    && within(g.marketable_skills, 200) && within(g.skills_to_add, 200)
    && g.search_terms.length <= 10 && g.search_terms.every(s => within(s, 30))
    && g.next_steps.length === 3 && g.next_steps.every(s => within(s, 170))
    && within(g.source_notes, 280) && JSON.stringify(g).length <= 12000;
}, { message: PRINT_ERROR });
const escape = value => value.replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
export function fillGuide(templateText, guide) {
  const g = guideSchema.parse(guide), slots = {};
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
