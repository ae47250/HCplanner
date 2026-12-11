import { planDocument } from "./plan-view.js";
try {
 const {plan,args}=JSON.parse(decodeURIComponent(location.hash.slice(1)));
 if(!plan?.plan_text) throw Error("No plan");
 const html=planDocument(plan,args);
 document.open(); document.write(html); document.close();
 history.replaceState(null,"",location.pathname);
} catch {
 document.body.textContent="Open the print view from your selected plan. This link does not contain a plan.";
}
