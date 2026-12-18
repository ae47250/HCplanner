// Synthetic plans: exact export parity, whole electives, category roles, and escaped content.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import {renderPlan,planDocument} from '../web/plan-view.js';
import {PRINT_HTML} from '../app/print/print-html.js';
const cases=[{}, {major2:'business-ba',track2:'Finance',math:'calc'}, {minors:['history-minor']}, {major:'nursing-bs'}];
for(const input of cases){
 const args={major:'economics-ba',...input};
 const code=`import json\nfrom api._common import run_plan\ns,d=run_plan(**json.loads(${JSON.stringify(JSON.stringify(args))}))\nassert s==200,d\nprint(json.dumps(d))`;
 const d=JSON.parse(execFileSync(process.env.PYTHON||'python3',['-c',code],{encoding:'utf8',env:{...process.env,PYTHONHASHSEED:'0'}}));
 const a={entry_year:2026}, h=renderPlan(d,a), doc=planDocument(d,a), snapshot=JSON.stringify(d);
 assert.ok(doc.includes(h));
 const editable=renderPlan(d,a,true);
 if(d.terms?.some(t=>t.courses?.some(c=>c!=="FY 101"&&/^[A-Z]{2,5} \d{3}[A-Z]?$/.test(c)))) {
   assert.ok(editable.includes('class="drop-target"') && editable.includes('aria-pressed="false"'));
   assert.ok(!doc.includes('class="drop-target"') && !doc.includes('id="replaceBox"'));
 }
 const count=(d.terms||[]).reduce((s,t)=>{assert.ok(Number.isInteger(t.free)&&t.free>=0);return s+t.free;},0);
 assert.equal((h.match(/class="course f choice/g)||[]).length,count);
 assert.ok(!h.includes('<b>S</b> First-Year Seminar'));
 assert.ok(h.includes(args.major2?'<b>M1</b>':'<b>M</b>'));
 if(args.major2) assert.ok(h.includes('<b>M2</b>'));
 if(args.minors) assert.ok(h.includes('<b>Mi</b>'));
 for(const p of d.programs) for(const g of p.groups) for(const c of g.courses) assert.ok(h.includes(d.labels[c]||c));
 let rendered='',requests=0;
 const ctx={location:{hash:'#'+encodeURIComponent(JSON.stringify({plan:d,args:a})),pathname:'/print'},history:{replaceState(){}},document:{open(){},write(s){rendered=s},close(){},body:{textContent:''}},fetch(){requests++;throw Error('API unavailable')}};
 vm.runInNewContext(PRINT_HTML.match(/<script type="module">([\s\S]*)<\/script>/)[1],ctx);
 assert.equal(requests,0);assert.equal(rendered,doc);
 for(const page of [rendered,doc]){
  const grid={tBodies:[{rows:[],getBoundingClientRect:()=>({top:100})}],style:{setProperty(k,v){this[k]=v}},getBoundingClientRect:()=>({bottom:300})};
  const main={querySelector:()=>grid,getBoundingClientRect:()=>({top:0,bottom:400,height:400}),dataset:{}};
  vm.runInNewContext(page.match(/<script>([^]*?)<\/script>/)[1],{document:{querySelector:()=>main,fonts:{ready:{then:f=>f()}}}});
  assert.equal(grid.style['--pitch'],'20pt');assert.equal(main.dataset.fits,'true');
 }assert.equal(JSON.stringify(d),snapshot);
 // The printed date (to-do EP1): shown on the form and the print view when the server sends it, escaped like any text.
 assert.ok(renderPlan({...d,prepared:'December 16, 2026'},a).includes('not an official degree audit</b> · Prepared December 16, 2026'));assert.ok(!renderPlan({...d,prepared:'<b>x</b>'},a).includes('<b>x</b>'));
 const hostile=renderPlan({...d,name:'<script>alert(1)</script>'},a);
 assert.ok(!hostile.includes('<script>alert'));assert.ok(hostile.includes('&lt;script&gt;'));
 console.log('PASS',args.major,args.major2||args.minors||'',count,'whole electives; identical offline export');
}
console.log('PASS presentation checks');
// Every role uses its legend colour, including two- and three-way sharing.
const {PLAN_CSS}=await import('../web/plan-view.js');
for(const roles of [['M1','C'],['Mi','C'],['M1','M2','C']]){
 const code='ECO 113',d={major2:'business-ba',programs:roles.filter(r=>r!=='C').map(role=>({role,name:role,groups:[{label:'Required',courses:[code]}]})),core_groups:roles.includes('C')?[{label:'Core',courses:[code]}]:[],plan_text:'Year 1 Fall 2026: ECO 113  1 required + 0 free',titles:{[code]:'Economics'}};
 const h=renderPlan(d);const card=h.match(/class="course [^"]+ combo" style="([^"]+)"/);assert.ok(card,roles.join('+'));
 assert.equal((card[1].match(/#[a-f0-9]{6}/g)||[]).length,roles.length);
}
const lum=hex=>hex.match(/\w\w/g).map(v=>parseInt(v,16)/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4).reduce((s,v,i)=>s+v*[.2126,.7152,.0722][i],0);
for(const fill of [...PLAN_CSS.matchAll(/--fill:#([a-f0-9]{6})/g)].map(m=>m[1]))for(const ink of ['19232d','4b5663'])assert.ok((lum(fill)+.05)/(lum(ink)+.05)>=4.5,fill+' contrast');
const widget=readFileSync('web/planner-widget.js','utf8');assert.ok(widget.includes('<div class="document">${renderPlan'));
assert.ok(PLAN_CSS.includes('.document .requirements .cards { display:block; }'));
assert.ok(widget.includes('<h2>HC - Planner</h2>')&&widget.includes('args.hanover_start_term = $("hstartTerm").value'));
const real=JSON.parse(execFileSync(process.env.PYTHON||'python3',['-c',`import json\nfrom api._common import run_plan\ns,d=run_plan(major='business-ba',track='Finance',major2='economics-ba')\nassert s==200,d\nprint(json.dumps(d))`],{encoding:'utf8'}));
for(const words of ['Each major and minor needs a GPA of at least 2.0','MAT 113 math cognate','one additional unique Economics course'])assert.ok(real.plan_text.includes(words),words);
assert.ok(!real.plan_text.includes('Declare each minor'),'minor note on a plan without a minor');
const filler=JSON.parse(execFileSync(process.env.PYTHON||'python3',['-c',`import json\nfrom api._common import run_plan\ns,d=run_plan(major='history-ba',major2='philosophy-ba',minors=['classics-minor'])\nassert s==200,d\nprint(json.dumps(d))`],{encoding:'utf8'}));
assert.ok(renderPlan(filler).includes('extra course'),'real filler chip');
assert.ok(filler.plan_text.includes('Declare each minor with the Registrar'),'minor note on a plan with a minor');
console.log('PASS shared colours, contrast, document wrapper, Winter field and real advisor notes / filler');

const noFit=JSON.parse(execFileSync(process.env.PYTHON||'python3',['-c',`import json\nfrom api._common import run_plan\ns,d=run_plan(major='education-elementary-ba',track='K-6 licensure + Mild Interventions licence (Teaching Diverse Learners)',major2='biochemistry-ba',math='calc')\nassert s==200,d\nprint(json.dumps(d))`],{encoding:'utf8'}));
assert.match(renderPlan(noFit),/<p class="warn">no four-year placement[^<]*50 units[^<]*46\.5 units[^<]*Choose one major[^<]*<\/p>/,'specific no-timetable reason must appear before the advisor notes');

// EP2: the actual API result renders the same abroad term on screen and in print.
for(const choice of [{study_abroad_term:'3:Fall'},{study_abroad_term:'3:Winter'}]){
 const data=JSON.parse(execFileSync(process.env.PYTHON||'python3',['-c',`import json
from api._common import run_plan
s,d=run_plan(major='economics-ba',**json.loads('${JSON.stringify(choice)}'))
assert s==200,d
print(json.dumps(d))`],{encoding:'utf8'}));
 const screen=renderPlan(data,{entry_year:2026}),printed=planDocument(data,{entry_year:2026});
 assert.equal((screen.match(/>Study abroad</g)||[]).length,choice.study_abroad_term==='3:Winter'?2:1);
 assert.ok(printed.includes(screen));
}
console.log('PASS EP2 Study abroad screen / print identity');
