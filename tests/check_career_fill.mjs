import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {fillGuide, guideSchema} from '../web/career-fill.js';
const template=readFileSync(new URL('../web/career-guide-template.html',import.meta.url),'utf8');
export function fixture(count=4, maximum=false) {
 const s=n=>maximum?'Wide words '.repeat(n).slice(0,n):'Research business questions and explain findings.'.slice(0,n);
 const source={label:maximum?s(67):'O*NET: Example analyst',url:'https://example.org/'+(maximum?'a'.repeat(210):'career')};
 const career={fit:'Best fit',title:maximum?s(60):'Example analyst',summary:s(100),sources:[source]};
 const option={fit:'Best fit',title:career.title,work:s(60),why:s(60),watch:s(60),titles:s(60),skills:s(60),sources:career.sources};
 return {profile:s(100),careers:Array.from({length:count},(_,i)=>({...career,title:maximum?`Career ${i+1} ${career.title}`.slice(0,60):`Example analyst ${i+1}`})),top_two:[option,{...option}],marketable_skills:s(100),skills_to_add:s(100),search_terms:Array.from({length:maximum?10:3},()=>s(25)),next_steps:[s(80),s(80),s(80)],source_notes:s(100)};
}
for(const count of [4,5]) {
 const g=fixture(count);g.profile='<script>alert("fictional")</script> & text';
 const html=fillGuide(template,g);
 assert.ok(!html.includes('{{'));
 assert.equal((html.match(/class="card career-card"/g)||[]).length,count);
 assert.equal(html.includes('data-career-index="5"'),count===5);
 assert.ok(html.includes('&lt;script&gt;alert(&quot;fictional&quot;)&lt;/script&gt; &amp; text'));
 assert.ok(!html.includes('<script>'));
 assert.ok(html.includes('class="src"'));assert.ok(html.includes('class="chip"'));
 for(const [fit,css] of [['Best fit',''],['Worth a look','look'],['Stretch','stretch']]) {
  g.careers[0].fit=fit;assert.ok(fillGuide(template,g).includes(`class="fit ${css}">${fit}</span>`));
 }
}
for(const url of ['javascript:alert(1)','http://example.org','https://']) {
 const g=fixture();g.careers[0].sources=[{label:'Invalid link',url}];assert.throws(()=>fillGuide(template,g));
}
for(const bad of [null,{}, {...fixture(), careers:[]}, {...fixture(),top_two:[]}]) assert.throws(()=>fillGuide(template,bad));
assert.ok(guideSchema.safeParse(fixture()).success);
console.log('PASS career fill: four/five cards, escaping, fit classes, links and invalid input');

const longest=fixture(5,true);assert.ok(JSON.stringify(longest).length<=12000);assert.ok(!fillGuide(template,longest).includes('{{'));console.log('PASS maximum fixture',JSON.stringify(longest).length,'characters');

// Exercise the actual built print page offline, including browser-event behavior.
const {default:vm}=await import('node:vm');
const {PRINT_HTML}=await import('../app/career-print/print-html.js');
const events={},elements={'print-guide':{},'print-status':{textContent:''}};
let rendered='',cleared=0,timeout,printCalls=0;
const ctx={URL,location:{hash:'#'+encodeURIComponent(JSON.stringify(fixture(5,true))),pathname:'/career-print'},history:{replaceState(){cleared++;}},document:{querySelector(){return {};},open(){},write(h){rendered=h;},close(){},getElementById(id){return elements[id];},body:{textContent:''}},window:{addEventListener(name,fn){events[name]=fn;},print(){printCalls++;}},setTimeout(fn){timeout=fn;return 1;},clearTimeout(){timeout=null;}};
vm.runInNewContext(PRINT_HTML.match(/<script type="module">([\s\S]*)<\/script>/)[1],ctx);
assert.ok(rendered.includes('data-career-index="5"'));assert.equal(cleared,0);
elements['print-guide'].onclick();assert.equal(printCalls,1);timeout();assert.match(elements['print-status'].textContent,/Nothing happened/);
elements['print-guide'].onclick();events.beforeprint();assert.equal(timeout,null);assert.equal(elements['print-status'].textContent,'');
events.afterprint();assert.equal(cleared,1);
ctx.location.hash='#invalid';vm.runInNewContext(PRINT_HTML.match(/<script type="module">([\s\S]*)<\/script>/)[1],ctx);
assert.equal(ctx.document.body.textContent,'Open the print view from your career guide. This link does not contain a guide.');
console.log('PASS built print page: fragment retained until afterprint, fallback, beforeprint and invalid input');

// Exercise the widget's host interaction without requiring a live ChatGPT account.
let app,opened,fail=false;const button={},status={};
class App {constructor(){app=this;} connect(){assert.equal(typeof this.ontoolresult,'function');return Promise.resolve();} async openLink(v){opened=v;return {isError:fail};}}
vm.runInNewContext(readFileSync(new URL('../web/career-card.js',import.meta.url),'utf8').replace(/^import .*\n/,''),{App,document:{body:{},querySelector:s=>s==='button'?button:status}});
app.ontoolresult({structuredContent:{guide:fixture(),print_url:'https://example.org/career-print'}});assert.equal(button.disabled,false);
await button.onclick();assert.deepEqual(JSON.parse(decodeURIComponent(opened.url.split('#')[1])),fixture());assert.equal(opened.url.split('#')[0],'https://example.org/career-print');
fail=true;await button.onclick();assert.equal(status.textContent,'The print view could not open. Try again.');
app.openLink=async()=>{throw Error('Synthetic host failure');};await button.onclick();assert.equal(status.textContent,'The print view could not open. Try again.');
console.log('PASS card: fragment-only openLink and both failure paths');

if(process.argv.includes('--live')) {
 const origin='http://localhost:3127';
 const rpc=async(method,params={})=>{const r=await fetch(origin+'/api/career-mcp',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json, text/event-stream'},body:JSON.stringify({jsonrpc:'2.0',id:1,method,params})});const s=await r.text();return JSON.parse(s.startsWith('event:')?s.split('\n').find(x=>x.startsWith('data: ')).slice(6):s);};
 assert.equal((await rpc('server/discover')).result._meta['io.modelcontextprotocol/serverInfo'].name,'career-guide');
 const tools=(await rpc('tools/list')).result.tools;assert.deepEqual(tools.map(t=>t.name),['open_print_view']);
 const result=(await rpc('tools/call',{name:'open_print_view',arguments:fixture(5,true)})).result;
 assert.equal(result.content[0].text,'Print view ready.');assert.deepEqual(result.structuredContent.guide,fixture(5,true));assert.equal(result.structuredContent.print_url,origin+'/career-print');
 const expand=(value,key)=>typeof value==='string'?(['fit','url'].includes(key)?value:'\0'.repeat(value.length)):Array.isArray(value)?value.map(v=>expand(v)):Object.fromEntries(Object.entries(value).map(([k,v])=>[k,expand(v,k)]));
 const oversized=expand(fixture(5,true));
 assert.ok(JSON.stringify(oversized).length>12000);
 const tooLong=(await rpc('tools/call',{name:'open_print_view',arguments:oversized})).result;
 assert.equal(tooLong.isError,true);assert.equal(tooLong.content[0].text,'Guide too long for the print link. Shorten it and call again.');
 const response=await fetch(origin+'/career-print');assert.equal(response.headers.get('cache-control'),'no-store');assert.equal(response.headers.get('referrer-policy'),'no-referrer');
 assert.ok((await response.text()).includes('Career guide'));
 console.log('PASS live local MCP: discovery, sole tool, validated return, oversize error and print response headers');
}

if(process.argv.includes('--print')) {
 const {execFileSync}=await import('node:child_process');
 const {mkdtempSync}=await import('node:fs');
 const {tmpdir}=await import('node:os');
 const {join}=await import('node:path');
 const chrome='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
 const out=mkdtempSync(join(tmpdir(),'career-print-check-'));
 for(const [name,g] of [['short',fixture(4)],['maximum',fixture(5,true)]]) {
  const file=join(out,name+'.pdf');
  execFileSync(chrome,['--headless','--disable-gpu','--no-first-run','--disable-extensions','--disable-background-networking','--user-data-dir='+mkdtempSync(join(tmpdir(),'career-chrome-')),'--no-pdf-header-footer','--timeout=10000','--print-to-pdf='+file,'http://localhost:3127/career-print#'+encodeURIComponent(JSON.stringify(g))],{timeout:60000,stdio:['ignore','ignore','pipe']});
  assert.match(execFileSync('pdfinfo',[file],{encoding:'utf8'}),/Pages:\s+2\b/);
  const pages=execFileSync('pdftotext',[file,'-'],{encoding:'utf8'}).split('\f');
  const printed=pages.join(' ').replace(/\s+/g,' '), overview=pages[0].replace(/\s+/g,' ');
  for(const career of g.careers) assert.ok(overview.includes(career.title.trim()),name+': career missing from page 1: '+career.title);
  for(const heading of ['What You Already Bring','Source Notes','What to Do Next']) assert.ok(printed.includes(heading),name+': missing '+heading);
  assert.ok(!printed.includes('Print / Save as PDF')&&!printed.includes('iPhone:')&&!printed.includes('Nothing happened?'));
  console.log('PASS headless Chrome:',name,'2 Letter pages; every career and section present;',file);
 }
}
