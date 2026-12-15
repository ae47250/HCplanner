// Real API replies, then the widget's actual handlers with a small synthetic DOM (as check_reply.mjs).
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import {renderPlan} from '../web/plan-view.js';
const fixture=JSON.parse(execFileSync(process.env.PYTHON||'python3',['-c',`
import json
from api._common import run_plan
args=dict(major='economics-ba',math='calc')
s,p=run_plan(**args);assert s==200,p
key=lambda t:str(t['year'])+':'+t['kind'].replace('/May','')
course=next(c for t in p['terms'] for c in t['courses'] if 'Senior' in p['titles'].get(c,''))
origin=next(t for t in p['terms'] if course in t['courses'])
early=next(t for t in p['terms'] if t['year']<origin['year'] and t['kind']==origin['kind'])
change=dict(move_course=course,move_term=key(early))
s,refused=run_plan(**args,**change,current_schedule=p['current_schedule']);assert s==422 and refused['earliest_term'],refused
s,accepted=run_plan(**args,move_course=course,move_term=refused['earliest_term'],current_schedule=p['current_schedule']);assert s==200,accepted
print(json.dumps(dict(plan=p,refused=refused,accepted=accepted,change=change)))
`],{encoding:'utf8',env:{...process.env,PYTHONHASHSEED:'0'}}));
const classes=()=>{const s=new Set();return {add:c=>s.add(c),remove:c=>s.delete(c),contains:c=>s.has(c),toggle:(c,on)=>on?s.add(c):s.delete(c)}};
const elements={}, el=id=>elements[id]??={hidden:false,value:'',textContent:'',innerHTML:'',classList:classes(),addEventListener(){},querySelectorAll:()=>[]};
const card={dataset:{course:fixture.change.move_course},classList:classes(),focus(){},setAttribute(k,v){this[k]=v;}};
const destination={dataset:{target:fixture.change.move_term}};
const plan=el('.plan.editable');plan.querySelector=()=>card;plan.querySelectorAll=q=>q==='[data-course]'?[card]:q==='button.drop-target'?[destination]:[];
let finish;const calls=[];
const app={callServerTool:async call=>{calls.push(call);return new Promise(r=>{finish=r})},updateModelContext:async()=>{}};
const ctx={$:el,document:{},majors:[],renderPlan,app,root:{querySelector:q=>el(q.startsWith('#')?q.slice(1):q),querySelectorAll:()=>[]},__plan:fixture.plan};
vm.createContext(ctx);
const src=readFileSync('web/planner-widget.js','utf8');vm.runInContext(src.slice(src.indexOf('function esc('),src.indexOf('const app = new App('))+`;options=[__plan,{error:'unused'}];baseArgs={major:'economics-ba',math_placement:'calc',entry_year:2026};render();`,ctx);
const idle=()=>new Promise(resolve=>setImmediate(resolve));
card.onclick();assert.ok(card.classList.contains('selected'));assert.equal(el('cancelSelection').hidden,false);
destination.onclick();assert.ok(el('moveStatus').classList.contains('busy'));
finish({isError:true,structuredContent:fixture.refused});await idle();
assert.equal(card.classList.contains('selected'),false);assert.equal(card['aria-pressed'],'false');assert.equal(plan.classList.contains('moving'),false);
assert.equal(el('cancelSelection').hidden,true);assert.equal(el('moveInstead').hidden,false);assert.ok(el('moveStatus').textContent.includes(fixture.refused.reason));
assert.equal(el('moveStatus').classList.contains('busy'),false);
const move=el('moveInstead').onclick();assert.equal(calls.at(-1).arguments.edits.at(-1).move_term,fixture.refused.earliest_term);
finish({structuredContent:fixture.accepted});await move;await idle();
assert.equal(card.classList.contains('selected'),false);assert.equal(el('cancelSelection').hidden,true);assert.equal(el('moveInstead').hidden,true);
assert.ok(el('moveStatus').textContent.includes('Requirements checked'));
card.onclick();el('cancelSelection').onclick();assert.equal(card.classList.contains('selected'),false);
assert.ok(src.includes('prefers-reduced-motion:reduce'));
console.log('PASS accepted and refused moves exit selection; verified alternative button sends earliest_term; cancel and reduced-motion indicator');
