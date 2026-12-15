import { guideSchema } from "./econ-guide-schema.js";
// Fixed, source-checked text (Hanover catalog 2026-27, Hanover economics page, New York Fed, O*NET; checked Dec 13, 2026).
// Written for 18- and 19-year-old college students: tests/check_econ_guide.mjs enforces short sentences and no jargon.
// builds: [for a Business major, for any other major]; an empty string leaves the line out.
const GAINS = {
  "ECO 321": { title: "How money, banks and interest rates work", level: "counts for a minor or a major", short: "how interest rates get set and how banks create money",
    text: "You learn how interest rates get set and how banks create money. You also learn how the Federal Reserve, the country's central bank, steers both. When rates move, loans cost more or less, and investments gain or lose value. This course is not offered every year. When it is offered, take it.",
    builds: ["ECO 114, where you first meet interest rates, and BUSN 327 Financial Management.", "ECO 114, where you first meet interest rates."],
    resume: "Studied how Federal Reserve interest-rate decisions move bank lending and financial markets." },
  "ECO 214": { title: "Reading the whole economy, not just one company", level: "counts for a minor or a major", short: "what drives jobs, prices and the country's income",
    text: "You learn what drives jobs, prices and the country's income. You also learn how government spending and the Federal Reserve push on them. People who value companies or approve loans watch these trends first. For a minor you take this course or ECO 213, your choice. You need a precalculus or calculus course before this one.",
    builds: ["ECO 114 Principles of Macroeconomics, which Business already requires.", "ECO 114 Principles of Macroeconomics."],
    resume: "Analyzed how inflation, employment and Federal Reserve policy shape the outlook for an industry." },
  "ECO 213": { title: "How buyers and businesses make choices", level: "counts for a minor or a major", short: "how buyers and businesses decide, the base for prices and demand",
    text: "You learn the tools economists use to study how buyers and businesses decide. Those tools are the base for questions about prices and demand. For a minor you take this course or ECO 214, your choice. You need a precalculus or calculus course before this one.",
    builds: ["ECO 113 Principles of Microeconomics, which Business already requires.", "ECO 113 Principles of Microeconomics."],
    resume: "Used economic models of consumer and firm decisions to analyze pricing and demand." },
  "ECO 461": { title: "Finding the answer in the data, and proving it holds up", level: "double major only", short: "a research project with real data that you write up and present",
    text: "This is the senior research course. You pick a real question and gather the data. You use statistics to check whether your answer holds up. Then you write a paper and present it. You finish with a project you can show an employer. The course uses some Excel.",
    builds: ["your statistics course, and BUSN 351 Business Analytics if you take it.", ""],
    resume: "Completed a statistical research project on [your topic], written up and presented to faculty and peers." },
  "ECO 333": { title: "Exchange rates and money across borders", level: "counts for a minor or a major", short: "trade between countries and how exchange rates work",
    text: "You study trade between countries and the rules that limit it. You also learn how exchange rates work. An exchange rate is the price of one country's money in another's. This helps at a bank or company that works across borders. The only course you need first is ECO 114.",
    builds: ["ECO 114 Principles of Macroeconomics, which Business already requires.", "ECO 114 Principles of Macroeconomics."],
    resume: "Analyzed how exchange rates and trade policy affect firms that sell across borders." },
  "ECO 234": { title: "Making smart decisions", level: "counts for a minor or a major", short: "how to make smart decisions, even when the result depends on other people",
    text: "This course is about making smart decisions. You also study how to choose when the result depends on what other people do. You don't need any course before it.",
    builds: ["BUSN 211, where you first study decision making.", ""],
    resume: "Applied decision theory and game theory to business choices." },
  "ECO 331": { title: "How workers and employers make choices", level: "counts for a minor or a major", short: "how workers and employers make choices about work and hiring",
    text: "You study how workers and employers make choices about work and hiring. It runs in spring and includes a one-week field trip to Washington, D.C. You need ECO 213 before this one.",
    builds: ["ECO 213, the 200-level micro course.", "ECO 213, the 200-level micro course."],
    resume: "Analyzed how workers and employers make decisions in labor markets." }
};
const MINOR = "A minor is a smaller set of courses you add to your major. ";
const TAKES = {
  finance: MINOR + "For you, an economics minor is about three more economics courses, because the Finance track already covers some. You may also need a precalculus or calculus course. A double major in economics is about eight more courses.",
  other: MINOR + "For you, an economics minor is about four more economics courses, because Business already covers some. You may also need a precalculus or calculus course. A double major in economics is about eight more courses.",
  "not business": MINOR + "An economics minor is six economics courses."
};
const FOOTER = "AI helped write this guide, so it may have mistakes. An economics professor prepared it. His department gains when students take economics courses.";
const escape = value => value.replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const STYLE = ".code{font-size:8.5pt;font-weight:700;color:var(--muted);white-space:nowrap}.page{font-size:12pt;line-height:1.38}h2{margin:13px 0 5px}.gain{margin:9px 0;padding:10px 12px}.gain p{font-size:10.5pt;margin:4px 0}.resume{margin-top:4px;padding:5px 8px;border-left:4px solid var(--urveska-gold);border-radius:8px;background:#f2f6fa}ul,ol{margin:3px 0;padding-left:20px}li{margin:2px 0}";
const page = (subtitle, body, first) => `<section class="page"><header class="banner"><p class="eyebrow">Economics | Hanover College</p><${first ? "h1" : 'p class="banner-title"'}>What economics adds to your major</${first ? "h1" : "p"}><p>${subtitle}</p></header>${body}<footer class="brand-footer" aria-label="Disclaimer and Urveska"><p class="disclaimer">${FOOTER}</p><span class="urveska-mark" role="img" aria-label="Urveska"><span></span><span></span><span></span></span></footer></section>`;
// style: the <style> block of the career guide template, so both guides share one look.
export function renderGuide(input, style = "<style></style>") {
  const g = guideSchema.parse(input), business = g.business_track !== "not business", major = escape(g.major);
  const gain = ({ course, for_you }) => { const x = GAINS[course], builds = x.builds[business ? 0 : 1]; return `<article class="card gain"><h3>${x.title} <span class="code">${course} · ${x.level}</span></h3><p>${x.text}</p><p><strong>For you:</strong> ${escape(for_you)}</p>${builds ? `<p><strong>Builds on:</strong> ${builds}</p>` : ""}<p class="resume"><strong>On your résumé:</strong> ${x.resume}</p></article>`; };
  const extras = g.extras.length ? `<h2>Other courses that fit</h2><ul>${g.extras.map(c => `<li><strong>${GAINS[c].title}</strong> <span class="code">${c}</span>: ${GAINS[c].short}.</li>`).join("")}</ul>` : "";
  return `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="light"><title>What economics adds to your major</title>${style.replace("</style>", STYLE + "</style>")}</head><body><main id="main-content">`
    + page(`For a ${major} major`, `<h2>What you told me</h2><p>${escape(g.said)}</p>
<h2>What you learn in economics</h2><p>Economics at Hanover teaches you the main ideas of economics and how to work with numbers and data. You use both on real problems. You study how single markets work and how the whole economy moves. Then you pick courses you choose yourself, called electives. Examples are labor markets, environmental policy, international trade and financial markets. Along the way you practice reading data and explaining what it shows. You can also earn credit through internships, service projects and field trips.</p>
<h2>Where Hanover economics graduates have worked</h2><p>The economics department lists 23 employers of its graduates. They include Fidelity Investments, Charles Schwab, PNC Bank, Fifth Third Bank and Prudential Financial. Others are John Hancock, Humana, Eli Lilly, Cummins and the U.S. Department of Labor. Their job titles include financial analyst, financial advisor, banker and government analyst.</p>
<h2>How economics majors do across the country</h2><p>Numbers from the Federal Reserve Bank of New York (2024 data):</p><ul><li>Unemployed: 3.5% of recent economics graduates, ages 22 to 27. For all majors it was 4.2%.</li><li>In a job that doesn't need a college degree: 33.1% of recent economics graduates. For general business majors it was 50.4%.</li><li>With a graduate degree, such as a master's: 41.6% of economics graduates ages 25 to 65. For general business majors it was 25.3%.</li></ul><p class="note">These are national averages for everyone with that major. They describe groups. They don't predict what will happen for you.</p>`, true)
    + page("What economics adds for the jobs you want", g.gains.map(gain).join(""))
    + page("More ways to stand out, and your next steps", `<h2>Get real work experience</h2><p>Economics offers an internship you can take for credit <span class="code">ECO 357</span>. An internship is a short job where you learn by doing. You need ECO 213, ECO 214 and the department's OK first. So it fits a double major, or a minor if you take both courses.</p>${extras}
<h2>What it takes</h2><p>${TAKES[g.business_track]} Ask your advisor to check that the courses fit before you graduate. Your advisor can use HCplanner, the college's planning tool.</p>
<h2>Next steps</h2><ol><li><strong>Talk to someone who did it.</strong> Ask the Levett Career Center or the COACH mentoring program for help. They can help you find a Hanover graduate who studied economics.</li><li><strong>Finish the two intro courses by the end of sophomore year.</strong> They are ECO 113 and ECO 114. The minor needs both done by then, and every course above builds on them.</li><li>${escape(g.next_step)}</li></ol>
<h2>Sources</h2><p class="small">Hanover College catalog 2026-27. Hanover economics department web page. Federal Reserve Bank of New York, The Labor Market for Recent College Graduates, February 4, 2026. O*NET OnLine. Checked December 13, 2026.</p>`)
    + "</main></body></html>";
}
