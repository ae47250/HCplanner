import template from "./career-guide-template.html";
import { fillGuide } from "./career-fill.js";
try {
  const guide = JSON.parse(decodeURIComponent(location.hash.slice(1)));
  const density = guide.top_two?.reduce((n, o) => n + [o.work, o.why, o.watch, o.titles, o.skills].join("").length, 0) + [guide.marketable_skills, guide.skills_to_add, guide.source_notes, ...(guide.next_steps || []), ...(guide.search_terms || [])].join("").length;
  const overviewDensity = guide.profile.length + guide.careers.reduce((n, c) => n + c.title.length + c.summary.length, 0);
  const html = fillGuide(template, guide).replace('<section class="page" data-template-page="overview">', `<section class="page${overviewDensity > 1850 ? " overview-dense" : ""}" data-template-page="overview">`).replace('<section class="page" data-template-page="next-steps">', `<section class="page${density > 2400 ? " dense" : ""}" data-template-page="next-steps">`);
  const controls = '<aside id="print-controls"><button id="print-guide">Print / Save as PDF</button><p>iPhone: on the print screen tap the Share icon, then Save to Files. Android: choose Save as PDF as the printer.</p><p id="print-status" role="status"></p></aside>';
  document.open(); document.write(html.replace('</head>', '<style>.disclaimer{font-size:7.5pt}#print-controls{padding:16px;text-align:center}@media print{#print-controls{display:none!important}.overview-dense .career-stack{gap:2px}.overview-dense .career-card{padding:4px 7px}.overview-dense .career-card p{font-size:9.5pt;line-height:1.14}.overview-dense h2{margin:5px 0 3px}.dense{font-size:8.5pt;line-height:1.13}.dense h2{font-size:11pt;margin:4px 0 2px}.dense h3{font-size:9.5pt}.dense .option-card{padding:5px 6px}.dense .option-card p{font-size:8.5pt}.dense .option-card .src{font-size:8pt;padding:2px 4px}.dense .step{padding:4px 5px;font-size:8pt}.dense .step h3{font-size:8.5pt}.dense .chip{font-size:8pt;padding:2px 4px}.dense .small{font-size:8pt}}</style></head>').replace('<body>', '<body>' + controls)); document.close();
  document.querySelector(".skip-link").onclick = event => { event.preventDefault(); document.getElementById("main-content").focus(); document.getElementById("main-content").scrollIntoView(); };
  let timer;
  window.addEventListener("beforeprint", () => { clearTimeout(timer); document.getElementById("print-status").textContent = ""; });
  window.addEventListener("afterprint", () => history.replaceState(null, "", location.pathname));
  document.getElementById("print-guide").onclick = () => {
    timer = setTimeout(() => { document.getElementById("print-status").textContent = "Nothing happened? Open this page in Safari or Chrome."; }, 1000);
    window.print();
  };
} catch { document.body.textContent = "Open the print view from your career guide. This link does not contain a guide."; }
