import template from "./career-guide-template.html";
import { fillGuide } from "./career-fill.js";
try {
  const guide = JSON.parse(decodeURIComponent(location.hash.slice(1)));
  const html = fillGuide(template, guide);
  const controls = '<aside id="print-controls"><button id="print-guide">Print / Save as PDF</button><p>iPhone: on the print screen tap the Share icon, then Save to Files. Android: choose Save as PDF as the printer.</p><p id="print-status" role="status"></p></aside>';
  document.open(); document.write(html.replace('</head>', '<style>#print-controls{padding:16px;text-align:center}@media print{#print-controls{display:none!important}.overview-dense .career-stack{gap:2px}.overview-dense .career-card{padding:4px 7px}.overview-dense .career-card p{font-size:9.5pt;line-height:1.14}.overview-dense h2{margin:5px 0 3px}.dense{font-size:8.5pt;line-height:1.13}.dense h2{font-size:11pt;margin:4px 0 2px}.dense h3{font-size:9.5pt}.dense .option-card{padding:5px 6px}.dense .option-card p{font-size:8.5pt}.dense .option-card .src{font-size:8pt;padding:2px 4px}.dense .step{padding:4px 5px;font-size:8pt}.dense .step h3{font-size:8.5pt}.dense .chip{font-size:8pt;padding:2px 4px}.dense .small{font-size:8pt}}</style></head>').replace('<body>', '<body>' + controls)); document.close();
  // Measure the paper layout, even when the visible page uses the phone layout.
  const frame = document.createElement("iframe");
  frame.setAttribute("aria-hidden", "true");
  frame.style.cssText = "position:fixed;left:-10000px;top:0;width:816px;height:1056px;border:0;visibility:hidden";
  document.body.appendChild(frame);
  const paper = frame.contentDocument;
  paper.open(); paper.write(html); paper.close();
  paper.querySelectorAll(".page").forEach((page, i) => {
    const footerTop = page.querySelector(".brand-footer").getBoundingClientRect().top;
    const reachesFooter = [...page.children].some(child => !child.matches(".brand-footer") && child.getBoundingClientRect().bottom >= footerTop);
    if (reachesFooter) document.querySelectorAll(".page")[i].classList.add(i === 0 ? "overview-dense" : "dense");
  });
  frame.remove();
  document.querySelector(".skip-link").onclick = event => { event.preventDefault(); document.getElementById("main-content").focus(); document.getElementById("main-content").scrollIntoView(); };
  let timer;
  window.addEventListener("beforeprint", () => { clearTimeout(timer); document.getElementById("print-status").textContent = ""; });
  window.addEventListener("afterprint", () => history.replaceState(null, "", location.pathname));
  document.getElementById("print-guide").onclick = () => {
    timer = setTimeout(() => { document.getElementById("print-status").textContent = "Nothing happened? Open this page in Safari or Chrome."; }, 1000);
    window.print();
  };
} catch { document.body.textContent = "Open the print view from your career guide. This link does not contain a guide."; }
