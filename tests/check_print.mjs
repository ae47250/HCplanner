// Print the produced plans, using the same Chrome + pdftotext boundary as check_econ_guide.mjs.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {resolve} from 'node:path';
import {planDocument,renderPlan} from '../web/plan-view.js';
const python=process.env.PYTHON||'python3', chrome=process.env.CHROME||'google-chrome';
const out=resolve(process.env.PRINT_OUTPUT||'results/round3-print');mkdirSync(out,{recursive:true});
const catalogue=JSON.parse(readFileSync('results/catalogue-check.json'));
const ranked=catalogue.filter(p=>p.id.endsWith('-ba')).map(p=>({id:p.id,...p.planned.toSorted((a,b)=>b.courses-a.courses)[0]})).sort((a,b)=>b.courses-a.courses||a.id.localeCompare(b.id));
const pairs=[];for(let a=0;a<ranked.length;a++)for(let b=a+1;b<ranked.length;b++)pairs.push([ranked[a],ranked[b]]);
pairs.sort((a,b)=>b[0].courses+b[1].courses-a[0].courses-a[1].courses);
const cache=new Map();
function produced(args){
 const key=JSON.stringify(args);if(cache.has(key))return cache.get(key);
 const script=`import json\nfrom api._common import run_plan\ns,d=run_plan(**json.loads(${JSON.stringify(key)}))\nassert s==200,d\nprint(json.dumps(d))`;
 const d=JSON.parse(execFileSync(python,['-c',script],{encoding:'utf8',env:{...process.env,PYTHONHASHSEED:'0'},maxBuffer:10e6}));cache.set(key,d);return d;
}
const largest=[];
for(const [a,b] of pairs){
 const args={major:a.id,track:a.track,major2:b.id,track2:b.track,math:'calc'}, d=produced(args);
 if(!d.terms?.length){assert.ok(d.no_schedule_fit,'unexpected missing schedule');console.log('PARKED FOR ENGINE ROUND',JSON.stringify(args),d.plan_text.match(/STATUS:.*|SCHEDULE:.*/g));continue;}
 largest.push([`largest-double-${largest.length+1}`,args]);if(largest.length===2)break;
}
assert.equal(largest.length,2);
const students=JSON.parse(readFileSync('tests/students.json')).students;
const returning=students.find(s=>s.expect.status===200&&s.input.completed&&s.input.major==='economics-ba');assert.ok(returning);
const cases=[['economics',{major:'economics-ba'}],['economics-business-art-history',{major:'economics-ba',major2:'business-ba',track2:'Business (no track)',minors:['art-history-minor']}],
 ...largest,
 ['nursing',{major:'nursing-bs'}],['returning',returning.input],['four-choices',{major:'philosophy-ba'}],['music',{major:'music-ba'}],['theatre',{major:'theatre-ba'}],['certificate',{major:'economics-ba',certificate:'social-justice-leadership-certificate'}]];
const requested=process.argv.filter(a=>a.startsWith("--case=")).map(a=>a.slice(7));
assert.ok(requested.every(n=>cases.some(([name])=>name===n)),"unknown print case");
for(const [name,args] of cases.filter(([n])=>!requested.length||requested.includes(n))){
 console.log('PRINT',name,JSON.stringify(args));
 const d=produced(args);
 assert.ok(d.terms?.length,name+': no term schedule');
 if(name==='four-choices')assert.ok(d.terms.reduce((n,t)=>n+t.free,0)>=4,name+': expected four separate choices');
 const html=planDocument(d,{entry_year:2026}), page=resolve(out,name+'.html'), pdf=resolve(out,name+'.pdf');writeFileSync(page,html);
 execFileSync(chrome,['--headless','--no-sandbox','--disable-gpu','--user-data-dir='+resolve(out,'chrome'), '--no-pdf-header-footer','--virtual-time-budget=3000','--print-to-pdf='+pdf,'file://'+page],{stdio:'ignore'});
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
 assert.equal((text.match(/Catalogue text \(2026-27/g)||[]).length,d.programs.length,name+': catalogue heading count');
 if(d.completed.length)assert.ok(text.includes('Already counted'),name+': completed marks missing');
 const choices=(pages[0].match(/Your choice/g)||[]).length;assert.equal(choices,d.terms.reduce((n,t)=>n+t.free,0),name+': separate choice boxes missing');
 // Check the glyph heights as well as page fit: no grid text below seven points.
 const bbox=execFileSync('pdftotext',['-bbox',pdf,'-'],{encoding:'utf8'}).split('<page ')[1].split('</page>')[0];
 const words=[...bbox.matchAll(/yMin="([\d.]+)"[^>]*yMax="([\d.]+)">([^<]*)</g)];
 for(const w of words)assert.ok(+w[2]- +w[1]>=6.5,name+': text smaller than seven points: '+w[3]);
 console.log('PASS',name,pages.length,'pages; all course codes and choice boxes on page 1');
}
// Every program, including those not in the ten plans: exact stored quote survives rendering and printing.
const all=Object.entries(JSON.parse(execFileSync(python,['-c',`import json,glob,os\nf={}\nfor folder in ['majors-auto','majors','minors','certificates']:\n for p in glob.glob('data/2026-27/'+folder+'/*.json'): f[os.path.basename(p)]=json.load(open(p))\nprint(json.dumps(f))`],{encoding:'utf8'})));
for(const [file,p] of all){
 const h=renderPlan({name:p.name,programs:[{role:'M1',name:p.name,groups:[],quote:p.quote,page:p.page}],plan_text:''});
 const quote=h.match(/<p class="catalogue-quote">([^]*?)<\/p>/)[1].replace(/<\/?b>/g,'').replace(/&amp;/g,'&').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&quot;/g,'"');
 assert.equal(quote,p.quote,file+': printed paragraph differs from stored quote');
}
const quotesPage=resolve(out,'catalogue-quotes.html'), quotesPdf=resolve(out,'catalogue-quotes.pdf');
writeFileSync(quotesPage,`<html><meta charset="utf-8"><style>@page{size:Letter;margin:.4in}body{font:9pt/1.4 Arial}article{break-before:page}article:first-child{break-before:auto}h2{font-size:11pt}</style>${all.map(([file,p])=>`<article><h2>${file}</h2>${renderPlan({name:p.name,programs:[{role:'M1',name:p.name,groups:[],quote:p.quote,page:p.page}],plan_text:''}).match(/<p class="catalogue-quote">[^]*?<\/p>/)[0]}</article>`).join('')}</html>`);
execFileSync(chrome,['--headless','--no-sandbox','--disable-gpu','--user-data-dir='+resolve(out,'chrome'),'--no-pdf-header-footer','--print-to-pdf='+quotesPdf,'file://'+quotesPage],{stdio:'ignore'});
const printed=execFileSync('pdftotext',['-layout',quotesPdf,'-'],{encoding:'utf8'}).split('\f').filter(p=>p.trim());assert.equal(printed.length,all.length);
for(const [i,[file,p]] of all.entries())assert.equal(printed[i].replace(file,'').replace(/-\s+/g,'-').replace(/\s+/g,' ').trim(),p.quote.replace(/-\s+/g,'-').replace(/\s+/g,' ').trim(),file+': PDF quote differs from stored text');
console.log('PASS',all.length,'program PDF paragraphs equal stored quotes');
