import assert from 'node:assert/strict';
import {readFileSync, mkdirSync, mkdtempSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {fillGuide, guideSchema, PRINT_ERROR} from '../web/career-fill.js';
const template=readFileSync(new URL('../web/career-guide-template.html',import.meta.url),'utf8');
const original=JSON.parse(readFileSync(new URL('./finance-guide.json',import.meta.url)));
const repeat=(n,label='')=>(label+' '+'wide words '.repeat(n)).slice(0,n);
const source=i=>({label:repeat(80,`O*NET source ${i}`),url:'https://example.org/'+'a'.repeat(280)});
function maximum(count) {
 const career=i=>({fit:'Best fit',title:repeat(80,`Career ${i+1}`),summary:repeat(1200/count,`Summary ${i+1}`),sources:[source(`career ${i+1}`)]});
 const top=i=>({fit:'Best fit',title:repeat(80,`Top ${i+1}`),work:repeat(170,`Work ${i+1}`),why:repeat(170,`Why ${i+1}`),watch:repeat(170,`Watch ${i+1}`),titles:repeat(170,`Titles ${i+1}`),skills:repeat(170,`Skills ${i+1}`),sources:[source(`top ${i+1}`)]});
 return {profile:repeat(300,'Profile'),careers:Array.from({length:count},(_,i)=>career(i)),top_two:[top(0),top(1)],marketable_skills:repeat(200,'Marketable skills'),skills_to_add:repeat(200,'Skills to add'),search_terms:Array.from({length:10},(_,i)=>repeat(30,`Search title ${i+1}`)),next_steps:Array.from({length:3},(_,i)=>repeat(170,`Next step ${i+1}`)),source_notes:repeat(280,'Source notes')};
}
const cases=[['finance-original',original],['four-at-limits',maximum(4)],['five-at-limits',maximum(5)]];
const squash=s=>s.replace(/\s+/g,'').replace(/\u00ad/g,'');
for(const [name,g] of cases) {
 assert.ok(guideSchema.safeParse(g).success,name+' should meet limits');
 assert.equal(g.careers.reduce((n,c)=>n+c.summary.length,0),name==='finance-original'?1133:1200);
 const html=fillGuide(template,g);
 assert.ok(!html.includes('{{'),name+': placeholder left');
 assert.equal((html.match(/class="card career-card"/g)||[]).length,g.careers.length);
 assert.equal(html.includes('data-career-index="5"'),g.careers.length===5);
}
const invalid=[
 g=>g.profile+='x',g=>g.careers[0].summary+='x'.repeat(321-g.careers[0].summary.length),
 g=>g.careers[0].summary+='x',g=>g.careers[0].title+='x',g=>g.top_two[0].title+='x',g=>g.top_two[0].work+='x',
 g=>g.top_two[0].why+='x',g=>g.top_two[0].watch+='x',g=>g.top_two[0].titles+='x',g=>g.top_two[0].skills+='x',
 g=>g.marketable_skills+='x',g=>g.skills_to_add+='x',g=>g.next_steps[0]+='x',g=>g.source_notes+='x',
 g=>g.search_terms[0]+='x',g=>g.search_terms.push('extra'),g=>g.careers[0].sources[0].label+='x',g=>g.careers[0].sources[0].url+='x',
 g=>g.careers[0].sources.push(source('extra')),g=>g.careers.push(g.careers[0]),g=>g.top_two.push(g.top_two[0]),
 g=>{const heavy=(v,k)=>typeof v==='string'?(['fit','url'].includes(k)?v:'\0'.repeat(v.length)):Array.isArray(v)?v.map(x=>heavy(x)):Object.fromEntries(Object.entries(v).map(([key,x])=>[key,heavy(x,key)]));Object.assign(g,heavy(g));}
];
for(const [i,change] of invalid.entries()) {
 const g=structuredClone(maximum(4));change(g);
 assert.equal(guideSchema.safeParse(g).success,false,'limit '+i);
 assert.throws(()=>fillGuide(template,g),e=>e.issues?.[0]?.message===PRINT_ERROR);
}
const at320=structuredClone(maximum(4));at320.careers[0].summary+='x'.repeat(20);at320.careers[1].summary=at320.careers[1].summary.slice(0,280);assert.ok(guideSchema.safeParse(at320).success);
const emoji=structuredClone(original);emoji.profile='😀'.repeat(300);assert.ok(guideSchema.safeParse(emoji).success);emoji.profile+='😀';assert.equal(guideSchema.safeParse(emoji).success,false);
const hostile=structuredClone(original);hostile.profile='<script>alert(1)</script> & text';
assert.ok(fillGuide(template,hostile).includes('&lt;script&gt;alert(1)&lt;/script&gt; &amp; text'));
for(const url of ['javascript:alert(1)','http://example.org','https://']) {
 const g=structuredClone(original);g.careers[0].sources[0].url=url;assert.equal(guideSchema.safeParse(g).success,false);
}
console.log('PASS guide data, all character boundaries, aggregate limit, source rule and escaping');
if(process.argv.includes('--print')) {
 const dir='/Users/agust/Documents/ChatGPT/output/career-print';mkdirSync(dir,{recursive:true});
 for(const [name,g] of cases) {
  const file=join(dir,name+'.pdf');
  const chrome='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
  execFileSync(chrome,['--headless','--disable-gpu','--no-first-run','--disable-extensions','--disable-background-networking','--user-data-dir='+mkdtempSync(join(tmpdir(),'career-chrome-')),'--no-pdf-header-footer','--timeout=10000','--print-to-pdf='+file,'http://localhost:3127/career-print#'+encodeURIComponent(JSON.stringify(g))],{timeout:60000,stdio:['ignore','ignore','pipe']});
  const info=execFileSync('pdfinfo',[file],{encoding:'utf8'}),pages=execFileSync('pdftotext',[file,'-'],{encoding:'utf8'}).split('\f');
  assert.match(info,/Pages:\s+2\b/,name+': page count');assert.match(info,/Page size:\s+612 x 792 pts \(letter\)/);
  const page1=squash(pages[0]),page2=squash(pages[1]),all=page1+page2;
  for(const c of g.careers) for(const t of [c.title,c.summary,c.sources[0].label]) assert.ok(page1.includes(squash(t)),name+': page 1 lost '+t.slice(0,40));
  for(const o of g.top_two) for(const t of [o.title,o.work,o.why,o.watch,o.titles,o.skills,o.sources[0].label]) assert.ok(page2.includes(squash(t)),name+': page 2 lost '+t.slice(0,40));
  for(const t of [g.profile,g.marketable_skills,g.skills_to_add,...g.search_terms,...g.next_steps,g.source_notes]) assert.ok(all.includes(squash(t)),name+': lost '+t.slice(0,40));
  const xml=execFileSync('pdftotext',['-bbox',file,'-'],{encoding:'utf8'});
  for(const page of xml.match(/<page\b[^>]*>[\s\S]*?<\/page>/g)||[]) {
   const words=[...page.matchAll(/<word\b[^>]*yMin="([\d.]+)"[^>]*yMax="([\d.]+)"[^>]*>(.*?)<\/word>/g)];
   const footer=words.find(w=>w[3]==='DISCLAIMER:');assert.ok(footer,name+': footer missing');
   for(const w of words) if(!/^(DISCLAIMER:|AI-generated|career|guidance|may|contain|errors\.|Verify|important|information|before|making|decisions\.)$/.test(w[3]))
    assert.ok(Number(w[2])<Number(footer[1])-8,name+': text overlaps footer: '+w[3]);
  }
  assert.ok(!all.includes('Print/SaveasPDF')&&!all.includes('iPhone:'));
  console.log('PASS',name,'2 Letter pages; all text present; no footer overlap;',file);
 }
}
if(process.argv.includes('--live')) {
 const rpc=async(g)=>{const r=await fetch('http://localhost:3127/api/career-mcp',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json, text/event-stream'},body:JSON.stringify({jsonrpc:'2.0',id:1,method:'tools/call',params:{name:'open_print_view',arguments:g}})});const s=await r.text();return JSON.parse(s.startsWith('event:')?s.split('\n').find(x=>x.startsWith('data: ')).slice(6):s).result;};
 assert.equal((await rpc(original)).content[0].text,'Print view ready.');
 for(const [i,change] of invalid.entries()){const g=structuredClone(maximum(4));change(g);const r=await rpc(g);assert.equal(r.isError,true,'live limit '+i);assert.equal(r.content[0].text,PRINT_ERROR,'live limit '+i);}
 console.log('PASS live tool returns exact error for every limit');
}
