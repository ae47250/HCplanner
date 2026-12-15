import { z } from "zod";
// Input for the economics guide. The fixed text lives in econ-guide.js; ChatGPT sends only the student's choices.
export const COURSES = ["ECO 321", "ECO 214", "ECO 213", "ECO 461", "ECO 333", "ECO 234", "ECO 331"];
const course = z.enum(COURSES);
export const toolSchema = z.object({
  major: z.string().describe("The student's major, for example Business or Political Science."),
  business_track: z.enum(["not business", "finance", "other"]).describe('"finance" for a Business major on the Finance track, "other" for any other Business major, "not business" otherwise.'),
  said: z.string().describe("One or two sentences on the jobs or work the student said they want."),
  gains: z.array(z.object({ course, for_you: z.string().describe("One or two sentences on how this course helps this student's stated goal.") })).describe("The 2 or 3 gains chosen for this student."),
  extras: z.array(course).describe("Up to 2 other fitting electives, none of them already in gains."),
  next_step: z.string().describe("The third next step, specific to this student's goal.")
});
export const PRINT_ERROR = "Guide can't be printed: ";
export const LIMITS = { major: 60, said: 220, for_you: 240, next_step: 170 };
export const guideSchema = toolSchema.superRefine((g, ctx) => {
  const issue = message => ctx.addIssue({ code: "custom", message });
  const limit = (value, max, field) => { if (Array.from(value).length > max) issue(`${field} is over ${max} characters`); else if (!value.trim()) issue(`${field} is empty`); };
  limit(g.major, LIMITS.major, "major"); limit(g.said, LIMITS.said, "said"); limit(g.next_step, LIMITS.next_step, "next_step");
  if (g.gains.length < 2 || g.gains.length > 3) issue("gains must contain 2 or 3 courses");
  g.gains.forEach((gain, i) => limit(gain.for_you, LIMITS.for_you, `gains[${i}].for_you`));
  if (g.extras.length > 2) issue("extras contains more than 2 courses");
  const all = [...g.gains.map(gain => gain.course), ...g.extras];
  if (new Set(all).size !== all.length) issue("each course may appear only once across gains and extras");
});
