// Print the produced plans, using the same Chrome + pdftotext boundary as check_econ_guide.mjs.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {resolve} from 'node:path';
import vm from 'node:vm';
import {build} from 'esbuild';
import {planDocument,renderPlan,catalogueQuote,PLAN_CSS,sizeDocument} from '../web/plan-view.js';
const printRules=PLAN_CSS.slice(PLAN_CSS.indexOf('@media print')).replace(/@page[^]*?\n}\n/,'');
assert.ok(!/font-size|line-height|padding|margin|height|grid/.test(printRules),'print changes document geometry');
assert.ok(!readFileSync('web/plan-view.js','utf8').includes('fitPrint'),'obsolete print sizing remains');
const sizeContext={document:{fonts:{ready:{then(){}}}}};vm.createContext(sizeContext);
vm.runInContext(planDocument({programs:[],plan_text:''}).match(/<script>([^]*?)<\/script>/)[1],sizeContext);
const pitchSource=sizeDocument.toString().match(/const gridPitch=([^;]+);/)[1];
const pitches=[17,19,28].map(r=>vm.runInContext(`(${pitchSource})(${r},370)`,sizeContext));assert.ok(pitches[0]>pitches[1]&&pitches[1]>pitches[2]&&pitches[2]>=13&&28*pitches[2]<=370);
const python=process.env.PYTHON||'python3', chrome=process.env.CHROME||'google-chrome';
const out=resolve(process.env.PRINT_OUTPUT||'results/round3-print');mkdirSync(out,{recursive:true});
const catalogue=JSON.parse(readFileSync('results/catalogue-check.json'));
const ranked=catalogue.filter(p=>p.id.endsWith('-ba')).map(p=>({id:p.id,...p.planned.toSorted((a,b)=>b.courses-a.courses)[0]})).sort((a,b)=>b.courses-a.courses||a.id.localeCompare(b.id));
const pairs=[];for(let a=0;a<ranked.length;a++)for(let b=a+1;b<ranked.length;b++)pairs.push([ranked[a],ranked[b]]);
pairs.sort((a,b)=>b[0].courses+b[1].courses-a[0].courses-a[1].courses);
const cache=new Map();
function produced(args){
 const key=JSON.stringify(args);if(cache.has(key))return cache.get(key);
 const script=`import json\nfrom api._common import run_plan\nimport subprocess\noriginal=subprocess.run\ndef checked(*a,**kw):\n r=original(*a,**kw)\n assert 'UNMAPPED NOTE:' not in (r.stderr or ''),r.stderr\n return r\nsubprocess.run=checked\ns,d=run_plan(**json.loads(${JSON.stringify(key)}))\nassert s==200,d\nprint(json.dumps(d))`;
 const d=JSON.parse(execFileSync(python,['-c',script],{encoding:'utf8',env:{...process.env,PYTHONHASHSEED:'0'},maxBuffer:10e6}));cache.set(key,d);return d;
}
const requested=process.argv.filter(a=>a.startsWith("--case=")).map(a=>a.slice(7));
const largest=[];
const needLargest=!requested.length||requested.some(n=>n.startsWith("largest-double"));
for(const [a,b] of (needLargest?pairs:[])){
 const args={major:a.id,track:a.track,major2:b.id,track2:b.track,math:'calc'}, d=produced(args);
 if(!d.terms?.length){assert.ok(d.no_schedule_fit,'unexpected missing schedule');console.log('PARKED FOR ENGINE ROUND',JSON.stringify(args),d.plan_text.match(/STATUS:.*|SCHEDULE:.*/g));continue;}
 largest.push([`largest-double-${largest.length+1}`,args]);if(largest.length===2)break;
}
if(needLargest)assert.equal(largest.length,2);
const students=JSON.parse(readFileSync('tests/students.json')).students;
const returning=students.find(s=>s.expect.status===200&&s.input.completed&&s.input.major==='economics-ba');assert.ok(returning);
const cases=[['economics',{major:'economics-ba'}],['economics-business-art-history',{major:'economics-ba',major2:'business-ba',track2:'Business (no track)',minors:['art-history-minor']}],
 ...largest,
 ['psychology-business-explore',{major:'psychology-ba',minors:['business-minor'],strategy:'explore'}],['nursing',{major:'nursing-bs'}],['returning',returning.input],['four-choices',{major:'philosophy-ba'}],['music',{major:'music-ba'}],['theatre',{major:'theatre-ba'}],['certificate',{major:'economics-ba',certificate:'social-justice-leadership-certificate'}],['28-row',{major:'kinesiology-integrative-physiology-ba',major2:'music-ba',minors:['physics-minor','classics-minor'],math:'calc'}],['business-finance',{major:'business-ba',track:'Finance'}]];

assert.ok(requested.every(n=>cases.some(([name])=>name===n)),"unknown print case");
for(const [name,args] of cases.filter(([n])=>!requested.length||requested.includes(n))){
 console.log('PRINT',name,JSON.stringify(args));
 const d=produced(args);
 assert.ok(d.terms?.length,name+': no term schedule');
 if(name==='four-choices')assert.ok(d.terms.reduce((n,t)=>n+t.free,0)>=4,name+': expected four separate choices');
 const proof=`<script>document.fonts.ready.then(()=>{
 const grid=document.querySelector('.schedule'),main=document.querySelector('.plan-main');
 const cells=Array.from(grid.querySelectorAll('td')).map(td=>Array.from(td.querySelectorAll('[data-code]')).map((c,index)=>{const r=c.querySelector('strong').getBoundingClientRect();return {code:c.dataset.code,index,x:(r.x-main.getBoundingClientRect().x)*.75,y:(r.y-main.getBoundingClientRect().y)*.75};}));
 const plain=Array.from(document.querySelectorAll('.requirements,.requirements *')).every(e=>{const s=getComputedStyle(e);return s.color==='rgb(0, 0, 0)'&&[s.backgroundColor,s.borderTopColor].every(c=>{const n=c.match(/[\\d.]+/g).map(Number);return n[3]===0||n[0]===n[1]&&n[1]===n[2];});});
 const p=document.createElement('script');p.type='application/json';p.id='layout-proof';p.textContent=JSON.stringify({overflow:document.documentElement.scrollWidth>innerWidth,cells,listColumns:getComputedStyle(document.querySelector('.program-columns')).columnCount,coreColumns:getComputedStyle(document.querySelector('.core-groups')).columnCount,listDisplay:getComputedStyle(document.querySelector('.program-columns')).display,codeOrder:(main.innerText.split('Courses by term')[1]||'').match(/\\b[A-Z]{2,5} \\d{3}[A-Z]?\\b/g)||[],plain,...main.dataset});document.body.append(p);
});</script>`;
 const html=planDocument(d,{entry_year:2026}).replace('</body>',proof+'</body>'), page=resolve(out,name+'.html'), pdf=resolve(out,name+'.pdf');writeFileSync(page,html);
 const dom=execFileSync(chrome,['--headless','--no-sandbox','--disable-gpu','--user-data-dir='+resolve(out,'chrome'),'--window-size=816,1100','--dump-dom','--no-pdf-header-footer','--virtual-time-budget=3000','--print-to-pdf='+pdf,'file://'+page],{encoding:'utf8',maxBuffer:10e6,stdio:['ignore','pipe','ignore']});
 const layout=JSON.parse(dom.match(/<script type="application\/json" id="layout-proof">([^]*?)<\/script>/)[1]);
 assert.equal(layout.plain,true,name+': course list has colour');assert.equal(layout.fits,'true',name+': grid exceeds page 1');assert.ok(+layout.pitch>=13&&+layout.pitch<=20);
 for(const p of d.programs)for(const g of p.groups)if(g.need&&!/\(choose \d/i.test(g.label||''))assert.ok(dom.includes('· '+g.need),name+': missing requirement size '+g.label);
 assert.ok(!/planned \d+ of \d+/i.test(dom),name+': tautological requirement count');
 for(const m of dom.matchAll(/(Fall|Winter|May) (\d{4}): a lab is required/g))assert.ok(['Fall 2026','Winter 2027','May 2027'].includes(m[1]+' '+m[2]),name+': lab note outside the 2026-27 schedule: '+m[0]);
 writeFileSync(resolve(out,name+'-screen.html'),dom);
 const text=execFileSync('pdftotext',['-layout',pdf,'-'],{encoding:'utf8'}), pages=text.split('\f').filter(p=>p.trim());
 const norm=s=>s.replace(/-\s+/g,'-').replace(/\s+/g,' ').trim();
 for(const t of d.terms)for(const c of t.courses){const base=c.replace(/ \(\d+\/\d+\)$/,'');assert.ok(norm(pages[0]).includes(d.labels[base]||base),name+': page 1 missing '+c);}
 for(const c of d.unplaced?.required||[])assert.ok(norm(pages[0]).includes(d.labels[c]||c),name+': unplaced course missing from page 1: '+c);
 for(const [i,p] of pages.entries()){
  assert.ok(norm(p).includes('Planning guide, not an official degree audit. Confirm with your advisor and the Registrar.'),name+': missing footer on page '+(i+1));
  assert.ok(norm(p).includes(`Page ${i+1} of ${pages.length}`),name+': missing page counter');
  assert.ok(p.split('\n').filter(l=>l.trim()).length>=5,name+': nearly empty page '+(i+1));
 }
 assert.ok(pages[1]?.includes('Courses for your programs'),name+': checklist must start on page 2');
 const listEnd=pages.findIndex(p=>p.includes('A course may appear under more than one requirement'));
 const listExceptions=new Set(['largest-double-1','largest-double-2','28-row']); // Larger lists retain 9pt type and may use page 3.
 assert.ok(listEnd===1||(listExceptions.has(name)&&listEnd===2),name+': course list ends on page '+(listEnd+1));
 assert.ok(!pages.slice(0,1).join('').includes('Courses for your programs')&&listEnd>=1,name+': missing list boundary');
 if(d.major2)assert.ok(pages[1].split('\n').some(l=>/M1 · .+\s+M2 · /.test(l)),name+': major headings are not side by side');
 console.log('LIST',name,'pages 2–'+(listEnd+1));
 assert.equal((text.match(/Catalogue text \(2026-27/g)||[]).length,d.programs.length,name+': catalogue heading count');
 if(d.completed.length)assert.ok(text.includes('Already counted'),name+': completed marks missing');
 const choices=(pages[0].match(/Your choice/g)||[]).length;assert.equal(choices,d.terms.reduce((n,t)=>n+t.free,0),name+': separate choice boxes missing');
 // Check the glyph heights as well as page fit: no grid text below seven points.
 const bbox=execFileSync('pdftotext',['-bbox',pdf,'-'],{encoding:'utf8'}).split('<page ')[1].split('</page>')[0];
 const words=[...bbox.matchAll(/yMin="([\d.]+)"[^>]*yMax="([\d.]+)">([^<]*)</g)];
 for(const w of words)assert.ok(+w[2]- +w[1]>=6.5,name+': text smaller than seven points: '+w[3]);
 const raw=execFileSync('pdftotext',['-raw','-bbox',pdf,'-'],{encoding:'utf8'}).split('<page ')[1].split('</page>')[0];
 const ww=[...raw.matchAll(/<word xMin="([\d.]+)" yMin="([\d.]+)"[^>]*>([^]*?)<\/word>/g)].map(m=>({x:+m[1],y:+m[2],t:m[3]}));
 const start=ww.findIndex((w,i)=>w.t==='Courses'&&ww[i+1]?.t==='by'&&ww[i+2]?.t==='term');assert.ok(start>=0);
 const codes=ww.slice(start).flatMap((w,i,ws)=>/^[A-Z]{2,5}$/.test(w.t)&&/^\d{3}[A-Z]?$/.test(ws[i+1]?.t||'')?[{code:w.t+' '+ws[i+1].t,x:w.x,y:w.y}]:[]);
 const normal=c=>/^[A-Z]{2,5} \d{3}[A-Z]?$/.test(c.code);
 assert.deepEqual(codes.map(c=>c.code),layout.codeOrder,name+': screen/PDF code order differs');
 for(const cell of layout.cells){const cc=cell.filter(normal);for(let i=1;i<cc.length;i++){
  const at=c=>codes.filter(w=>w.code===c.code).sort((a,b)=>(Math.abs(a.x-c.x-21.6)+Math.abs(a.y-c.y-21.6))-(Math.abs(b.x-c.x-21.6)+Math.abs(b.y-c.y-21.6)))[0];
  const pitch=(at(cc[i]).y-at(cc[i-1]).y)/(cc[i].index-cc[i-1].index);assert.ok(Math.abs(pitch-layout.pitch)<=1,name+': PDF pitch '+pitch+' differs from screen '+layout.pitch);
 }}
 if(name==='business-finance'){const q=catalogueQuote(d.programs[0],args.track);assert.ok(norm(text).includes(norm(q)),name+': selected quote missing from PDF');for(const other of ['Major Tracks: Business.','Business: Analytics Track.','International Business.','Business: Management.','Business: Marketing.','Business: Technology & Design Management Track.'])assert.ok(!text.includes(other),name+': other track printed');}
 if(name==='economics-business-art-history'){
  const formSource=readFileSync('web/planner-widget.js','utf8').replace('import { App } from "@modelcontextprotocol/ext-apps";','class App {connect(){return Promise.resolve()}}')+`\noptions=[${JSON.stringify(d)},${JSON.stringify(produced({...args,strategy:"explore"}))}];baseArgs=${JSON.stringify(args)};render();`;
  const built=await build({stdin:{contents:formSource,resolveDir:resolve('web'),sourcefile:'form-check.js'},bundle:true,write:false,format:'iife'});
  const formPage=resolve(out,'form-760.html');writeFileSync(formPage,`<html><meta charset="utf-8"><body><script>${built.outputFiles[0].text.replace(/<\/script/gi,'<\\/script')}</script>${proof}</body></html>`);
  const screen=execFileSync(chrome,['--headless','--no-sandbox','--disable-gpu','--user-data-dir='+resolve(out,'chrome'),'--window-size=760,2400','--dump-dom','--virtual-time-budget=3000','--screenshot='+resolve(out,'form-760.png'),'file://'+formPage],{encoding:'utf8',maxBuffer:10e6,stdio:['ignore','pipe','ignore']});
  assert.ok(screen.includes('class="document"')&&screen.includes('HC - Planner'));
  const formProof=JSON.parse(screen.match(/<script type="application\/json" id="layout-proof">([^]*?)<\/script>/)[1]);assert.ok(formProof.plain);assert.ok(!formProof.overflow,'form overflows at 760px');
 }

 if(name==='economics-business-art-history'){
  const phone=execFileSync(chrome,['--headless','--no-sandbox','--disable-gpu','--user-data-dir='+resolve(out,'chrome'),'--window-size=390,1100','--dump-dom','--virtual-time-budget=3000','file://'+page],{encoding:'utf8',maxBuffer:10e6,stdio:['ignore','pipe','ignore']});
  const mobile=JSON.parse(phone.match(/<script type="application\/json" id="layout-proof">([^]*?)<\/script>/)[1]);assert.deepEqual([mobile.listColumns,mobile.coreColumns,mobile.listDisplay],['1','1','block'],'phone lists must use one column');
 }
 const notesPage=pages.find(p=>p.includes('Notes for you and your advisor'));assert.ok(notesPage?.trimStart().startsWith('Notes for you and your advisor'),name+': notes need a new page');
 if(name==='economics-business-art-history'){const sub=d.plan_text.split('Runs only in set terms: already built into this plan')[1]?.split('How this plan reads the rules')[0];assert.ok(sub?.includes('Offered in one term only: ECO 461'));}
 console.log('PASS',name,pages.length,'pages; all course codes and choice boxes on page 1');
}
// Every program, including those not in the ten plans: exact stored quote survives rendering and printing.
const all=Object.entries(JSON.parse(execFileSync(python,['-c',`import json,glob,os\nf={}\nfor folder in ['majors-auto','majors','minors','certificates']:\n for p in glob.glob('data/2026-27/'+folder+'/*.json'): f[os.path.basename(p)]=json.load(open(p))\nprint(json.dumps(f))`],{encoding:'utf8'})));
for(const [file,p] of all){
 const h=renderPlan({name:p.name,programs:[{role:'M1',name:p.name,groups:[],quote:p.quote,page:p.page}],plan_text:''});
 const quote=h.match(/<p class="catalogue-quote">([^]*?)<\/p>/)[1].replace(/<\/?b>/g,'').replace(/&amp;/g,'&').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&quot;/g,'"');
 assert.equal(quote,catalogueQuote(p),file+': printed paragraph differs from stored quote');
}
const quotesPage=resolve(out,'catalogue-quotes.html'), quotesPdf=resolve(out,'catalogue-quotes.pdf');
writeFileSync(quotesPage,`<html><meta charset="utf-8"><style>@page{size:Letter;margin:.4in}body{font:9pt/1.4 Arial}article{break-before:page}article:first-child{break-before:auto}h2{font-size:11pt}</style>${all.map(([file,p])=>`<article><h2>${file}</h2>${renderPlan({name:p.name,programs:[{role:'M1',name:p.name,groups:[],quote:p.quote,page:p.page}],plan_text:''}).match(/<p class="catalogue-quote">[^]*?<\/p>/)[0]}</article>`).join('')}</html>`);
execFileSync(chrome,['--headless','--no-sandbox','--disable-gpu','--user-data-dir='+resolve(out,'chrome'),'--no-pdf-header-footer','--print-to-pdf='+quotesPdf,'file://'+quotesPage],{stdio:'ignore'});
const printed=execFileSync('pdftotext',['-layout',quotesPdf,'-'],{encoding:'utf8'}).split('\f').filter(p=>p.trim());assert.equal(printed.length,all.length);
for(const [i,[file,p]] of all.entries())assert.equal(printed[i].replace(file,'').replace(/-\s+/g,'-').replace(/\s+/g,' ').trim(),catalogueQuote(p).replace(/-\s+/g,'-').replace(/\s+/g,' ').trim(),file+': PDF quote differs from stored text');
console.log('PASS',all.length,'program PDF paragraphs equal stored quotes');

const business=all.find(([f])=>f==='business-ba.json')[1];
for(const [track,opener,next] of [['Finance','Business: Finance.','International Business.'],['Business (no track)','Major Tracks: Business.','Business: Analytics Track.']]){
 const expected=business.quote.slice(business.quote.indexOf(opener),business.quote.indexOf(next)).trim();assert.ok(expected);
 const d=produced({major:'business-ba',track});const h=renderPlan(d);assert.equal(h.match(/<p class="catalogue-quote">([^]*?)<\/p>/)[1].replace(/<\/?b>/g,'').replace(/&amp;/g,'&').replace(/&quot;/g,'"'),expected);
 assert.equal(catalogueQuote(d.programs[0],track),expected);assert.ok(!h.includes(next));
}
