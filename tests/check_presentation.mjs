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
 if(args.minors) assert.ok(h.includes('<b>MI</b>'));
 for(const p of d.programs) for(const g of p.groups) for(const c of g.courses) assert.ok(h.includes(d.labels[c]||c));
 let rendered='',requests=0;
 const ctx={location:{hash:'#'+encodeURIComponent(JSON.stringify({plan:d,args:a})),pathname:'/print'},history:{replaceState(){}},document:{open(){},write(s){rendered=s},close(){},body:{textContent:''}},fetch(){requests++;throw Error('API unavailable')}};
 vm.runInNewContext(PRINT_HTML.match(/<script type="module">([\s\S]*)<\/script>/)[1],ctx);
 assert.equal(requests,0);assert.equal(rendered,doc);assert.equal(JSON.stringify(d),snapshot);
 const hostile=renderPlan({...d,name:'<script>alert(1)</script>'},a);
 assert.ok(!hostile.includes('<script>alert'));assert.ok(hostile.includes('&lt;script&gt;'));
 console.log('PASS',args.major,args.major2||args.minors||'',count,'whole electives; identical offline export');
}
console.log('PASS presentation checks');
