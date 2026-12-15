import { App } from "@modelcontextprotocol/ext-apps";
document.body.innerHTML = '<h2>Your economics guide</h2><button disabled>Open printable guide</button><p role="status"></p>';
const app = new App({ name: "econ-guide", version: "0.1.0" }), button = document.querySelector("button"), status = document.querySelector("p");
let data;
app.ontoolresult = result => { data = result?.structuredContent; button.disabled = !data?.guide || !data?.print_url; };
button.onclick = async () => {
  status.textContent = "";
  try { if ((await app.openLink({ url: data.print_url + "#" + encodeURIComponent(JSON.stringify(data.guide)) })).isError) throw Error(); }
  catch { status.textContent = "The print view could not open. Try again."; }
};
app.connect().catch(() => { status.textContent = "The print view could not open. Try again."; });
