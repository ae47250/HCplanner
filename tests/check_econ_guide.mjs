// Economics guide: input limits always; with --print, every 3-gain combination must fit 3 Letter pages (needs Chrome and pdftotext).
import assert from 'node:assert/strict';
import {writeFileSync, readFileSync, mkdtempSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {guideSchema, COURSES, LIMITS} from '../web/econ-guide-schema.js';
import {PRINT_HTML} from '../app/econ-print/print-html.js';
import {renderGuide} from '../web/econ-guide.js';
const fill=(n,label)=>(label+' '+'wide words '.repeat(n)).slice(0,n);
const guide=(courses,track='other',extras=[])=>({major:fill(LIMITS.major,'Major'),business_track:track,said:fill(LIMITS.said,'Said'),
 gains:courses.map(course=>({course,for_you:fill(LIMITS.for_you,'Personal')})),extras,next_step:fill(LIMITS.next_step,'Step')});
const base=guide(COURSES.slice(0,3),'finance',COURSES.slice(3,5));
assert.ok(guideSchema.safeParse(base).success);
const invalid=[
 [g=>g.major+='x','major is over 60 characters'],[g=>g.said+='x','said is over 220 characters'],[g=>g.next_step+='x','next_step is over 170 characters'],
 [g=>g.gains[1].for_you+='x','gains[1].for_you is over 240 characters'],[g=>g.said='  ','said is empty'],
 [g=>g.gains.pop()&&g.gains.pop(),'gains must contain 2 or 3 courses'],[g=>g.gains.push({course:'ECO 331',for_you:'x'}),'gains must contain 2 or 3 courses'],
 [g=>g.extras=['ECO 461','ECO 333','ECO 234'],'extras contains more than 2 courses'],[g=>g.extras=['ECO 321'],'each course may appear only once across gains and extras']
];
for(const [change,message] of invalid){const g=structuredClone(base);change(g);assert.deepEqual(guideSchema.safeParse(g).error.issues.map(i=>i.message),[message]);}
for(const bad of [{...base,business_track:'marketing'},{...base,gains:[{course:'ECO 999',for_you:'x'},base.gains[0]]}]) assert.equal(guideSchema.safeParse(bad).success,false);
console.log('PASS input limits: every limit refused with its exact reason');
// Reading rule for 18- and 19-year-old students, set before measuring: in the fixed text no sentence is over 22 words,
// the average is 15 or under, the Flesch-Kincaid grade is 9 or under, and none of the listed jargon appears.
// The student's own lines, résumé lines and the source list are left out (a résumé line is meant to sound professional).
{
 const mark={major:'Zq',business_track:'other',said:'Zq.',gains:COURSES.slice(0,3).map(course=>({course,for_you:'Zq.'})),extras:COURSES.slice(3,5),next_step:'Zq.'};
 const html=[mark,{...mark,business_track:'finance',gains:COURSES.slice(4,7).map(course=>({course,for_you:'Zq.'})),extras:COURSES.slice(0,2)},{...mark,business_track:'not business'}].map(g=>renderGuide(g)).join('');
 const text=html.replace(/<p class="resume">[^]*?<\/p>|<p class="small">[^]*?<\/p>|<title>[^]*?<\/title>|<span class="code">[^]*?<\/span>/g,' ').replace(/<\/(p|li|h[123])>/g,'. ').replace(/<[^>]+>/g,' ').replace(/&#39;/g,"'").replace(/U\.S\./g,'US').replace(/D\.C\./g,'DC').replace(/(\d)\.(\d)/g,'$1point$2');
 const sentences=[...new Set(text.split(/[.:!?]+\s/).map(s=>s.trim()).filter(s=>/[a-z]/.test(s)&&!s.includes('Zq')))];
 const words=s=>s.split(/\s+/).filter(w=>/[A-Za-z0-9]/.test(w));
 const syllables=w=>{w=w.toLowerCase().replace(/[^a-z]/g,'');if(!w)return 1;const n=(w.replace(/(?:[^laeiouy]es|ed|[^laeiouy]e)$/,'').replace(/^y/,'').match(/[aeiouy]{1,2}/g)||[]).length;return Math.max(1,n);};
 const long=sentences.filter(s=>words(s).length>22);
 assert.deepEqual(long,[],'sentences over 22 words');
 const all=sentences.flatMap(words),average=all.length/sentences.length,grade=0.39*average+11.8*all.reduce((n,w)=>n+syllables(w),0)/all.length-15.59;
 assert.ok(average<=15,'average sentence is '+average.toFixed(1)+' words');
 assert.ok(grade<=9,'Flesch-Kincaid grade is '+grade.toFixed(1));
 const jargon=['prerequisite','intermediate','econometric','quantitative','elasticity','catalogue','balance of payments','rational choice','decision theory','consumers and firms','second major','build your edge','leverage','utilize','robust'];
 assert.deepEqual(jargon.filter(j=>text.toLowerCase().includes(j)),[],'jargon in fixed text');
 console.log('PASS reading rule:',sentences.length,'sentences, longest',Math.max(...sentences.map(s=>words(s).length)),'words, average',average.toFixed(1)+', Flesch-Kincaid grade',grade.toFixed(1));
}
if(process.argv.includes('--print')) {
 const dir=mkdtempSync(join(tmpdir(),'econ-guide-')),page=join(dir,'print.html');writeFileSync(page,PRINT_HTML);
 const triples=[];for(let a=0;a<7;a++)for(let b=a+1;b<7;b++)for(let c=b+1;c<7;c++)triples.push([COURSES[a],COURSES[b],COURSES[c]]);
 const cases=triples.flatMap(t=>['finance','not business'].map(track=>guide(t,track,COURSES.filter(c=>!t.includes(c)).slice(0,2))));
 const hostile=guide(COURSES.slice(0,2));hostile.said='<script>document.title="x"</script> & text';cases.push(hostile);
 for(const [i,g] of cases.entries()) {
  const pdf=join(dir,i+'.pdf');
  execFileSync('google-chrome',['--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--virtual-time-budget=3000','--print-to-pdf='+pdf,'file://'+page+'#'+encodeURIComponent(JSON.stringify(g))],{stdio:'ignore'});
  const name=g.gains.map(x=>x.course).join('+')+' '+g.business_track;
  const pages=execFileSync('pdftotext',['-bbox',pdf,'-']).toString().split('<page ').slice(1);
  assert.equal(pages.length,3,name+': expected 3 pages, got '+pages.length);
  for(const [n,p] of pages.entries()){
   const words=[...p.matchAll(/yMin="([\d.]+)" [^>]*yMax="([\d.]+)">([^<]*)</g)].map(m=>[+m[1],+m[2],m[3]]);
   const footer=words.findIndex((w,k)=>w[2]==='AI'&&words[k+1]?.[2]==='helped');
   assert.ok(footer>0,name+': footer missing on page '+(n+1));
   for(const w of words.slice(0,footer)) assert.ok(w[1]<words[footer][0]-4,name+': page '+(n+1)+' text overlaps footer: '+w[2]);
  }
  const text=execFileSync('pdftotext',[pdf,'-']).toString();
  assert.ok(!text.includes('Print / Save as PDF'),name+': print button printed');
  for(const x of g.gains) assert.ok(text.includes(x.course),name+': '+x.course+' missing');
  if(g===hostile) assert.ok(text.includes('<script>document.title="x"</script> & text'),'student text must print as text');
 }
 console.log('PASS',cases.length,'guides at the character limits: 3 Letter pages each, no text over the footer');
}
