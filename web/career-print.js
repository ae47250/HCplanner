import template from "./career-guide-template.html";
import { fillGuide } from "./career-fill.js";
try {
  const html = fillGuide(template, JSON.parse(decodeURIComponent(location.hash.slice(1))));
  const controls = '<aside id="print-controls"><button id="print-guide">Print / Save as PDF</button><p>iPhone: on the print screen tap the Share icon, then Save to Files. Android: choose Save as PDF as the printer.</p><p id="print-status" role="status"></p></aside>';
  document.open(); document.write(html.replace('</head>', '<style>#print-controls{padding:16px;text-align:center}@media print{#print-controls{display:none!important}}</style></head>').replace('<body>', '<body>' + controls)); document.close();
  document.querySelector(".skip-link").onclick = event => { event.preventDefault(); document.getElementById("main-content").focus(); document.getElementById("main-content").scrollIntoView(); };
  let timer;
  window.addEventListener("beforeprint", () => { clearTimeout(timer); document.getElementById("print-status").textContent = ""; });
  window.addEventListener("afterprint", () => history.replaceState(null, "", location.pathname));
  document.getElementById("print-guide").onclick = () => {
    timer = setTimeout(() => { document.getElementById("print-status").textContent = "Nothing happened? Open this page in Safari or Chrome."; }, 1000);
    window.print();
  };
} catch { document.body.textContent = "Open the print view from your career guide. This link does not contain a guide."; }
