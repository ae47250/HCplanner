// Temporary pairing aid for the two protected draft previews. Only the
// static form crosses origins. No cookies, student selections or service keys.
export function GET() {
  if (process.env.VERCEL_ENV !== "preview" ||
      process.env.VERCEL_GIT_COMMIT_REF !== "codex/hc-readonly-stage3")
    return new Response(null,{status:404});
  return new Response(`<!doctype html><meta charset="utf-8"><title>HCplanner preview</title>
<p id="msg">Loading the checked form for Hanover Guide…</p>
<script>
const guide="https://hanover-guide-git-codex-hc-readonly-stage3-ea47243.vercel.app";
async function rpc(method,params){
 const response=await fetch("/api/mcp",{method:"POST",headers:{"Content-Type":"application/json","Accept":"application/json, text/event-stream"},
 body:JSON.stringify({jsonrpc:"2.0",id:1,method,params})});
 if(!response.ok)throw Error();
 return JSON.parse((await response.text()).split("data: ").at(-1)).result;
}
async function share(){
 const {tools}=await rpc("tools/list",{});
 const uri=tools.find(t=>t.name==="open_planner")._meta.ui.resourceUri;
 if(uri!=="ui://hcplanner/planner-v43.html")throw Error();
 const resource=await rpc("resources/read",{uri});
 const html=resource.contents[0].text;
 if(!window.opener)throw Error();
 window.opener.postMessage({kind:"hc-preview-form",html},guide);
 document.querySelector("#msg").textContent="Return to Hanover Guide.";
}
share().catch(()=>document.querySelector("#msg").textContent="Open this form from the protected Hanover Guide preview.");
</script>`,{headers:{"Content-Type":"text/html; charset=utf-8","Cache-Control":"no-store","Referrer-Policy":"no-referrer"}});
}
