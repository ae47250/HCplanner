import { z } from "zod";
const string = z.string(), fit = z.enum(["Best fit", "Worth a look", "Stretch"]);
const sources = z.array(z.object({ label: string, url: string }));
export const toolSchema = z.object({
  profile: string, careers: z.array(z.object({ fit, title: string, summary: string, sources })),
  top_two: z.array(z.object({ fit, title: string, work: string, why: string, pay: z.string().describe('BLS median annual pay for all workers in this occupation, with year, e.g. "$99,890 a year (BLS, May 2024)". Not a starting salary.'), watch: string, skills: string, sources })),
  marketable_skills: string, skills_to_add: string, search_terms: z.array(string), next_steps: z.array(string), source_notes: string
});
export const PRINT_ERROR = "Guide too long for the print link. ";
export const guideSchema = toolSchema.superRefine((g, ctx) => {
  const length = s => Array.from(s).length;
  const issue = message => ctx.addIssue({ code: "custom", message });
  const limit = (value, max, field) => { if (length(value) > max) issue(`${field} is over ${max} characters`); };
  if (g.careers.length < 4 || g.careers.length > 5) issue("careers must contain 4 or 5 cards");
  if (g.top_two.length !== 2) issue("top_two must contain 2 cards");
  for (const [group, cards] of [["careers", g.careers], ["top_two", g.top_two]]) cards.forEach((card, i) => {
    const field = `${group}[${i}]`;
    limit(card.title, 80, `${field}.title`);
    if (group === "careers") limit(card.summary, 320, `${field}.summary`);
    else for (const key of ["work", "why", "pay", "watch", "skills"]) limit(card[key], key === "why" ? 260 : key === "pay" ? 50 : 170, `${field}.${key}`);
    if (card.sources.length !== 1) issue(`${field}.sources must contain exactly 1 source`);
    card.sources.forEach((source, j) => {
      limit(source.label, 80, `${field}.sources[${j}].label`);
      limit(source.url, 300, `${field}.sources[${j}].url`);
      if (!z.url().safeParse(source.url).success || !/^https:\/\//.test(source.url)) issue(`${field}.sources[${j}].url must be a valid HTTPS URL`);
    });
  });
  if (g.careers.reduce((n, c) => n + length(c.summary), 0) > 1200) issue("career summaries together are over 1200 characters");
  for (const [key, max] of [["profile", 300], ["marketable_skills", 200], ["skills_to_add", 200], ["source_notes", 280]]) limit(g[key], max, key);
  if (g.search_terms.length > 10) issue("search_terms contains more than 10 terms");
  g.search_terms.forEach((term, i) => limit(term, 30, `search_terms[${i}]`));
  if (g.next_steps.length !== 3) issue("next_steps must contain 3 steps");
  g.next_steps.forEach((step, i) => limit(step, 170, `next_steps[${i}]`));
  if (JSON.stringify(g).length > 12000) issue("encoded guide JSON is over 12000 characters");
});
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
