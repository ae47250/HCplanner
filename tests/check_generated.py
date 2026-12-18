"""Data-derived plans and edits; Microsoft PICT constrained 3-way coverage (/o:3).
PICT: https://github.com/microsoft/pict/blob/main/doc/pict.md
Judging follows tests/sweep.py; relations follow the existing independent-oracle workflow.
No real student data. Models, generated rows, coverage and failures are retained in results/generated.
"""
import argparse, csv, hashlib, itertools, json, os, re, subprocess, sys, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; os.chdir(ROOT); sys.path.insert(0,str(ROOT))
from api._common import run_plan, AUTO, HAND, MINORS, DOUBLE, spec_path
DATA=Path('data/2026-27'); OUT=Path(os.environ.get('HC_GENERATED_OUTPUT','results/generated')); OUT.mkdir(parents=True,exist_ok=True)
load=lambda name:json.loads((DATA/name).read_text())
SPECS={m:json.loads(Path(spec_path(m)).read_text()) for m in sorted(AUTO|HAND)}
MS={m:json.loads(Path(p).read_text()) for m,p in MINORS.items()}
PRE=load('prerequisites.json'); CAT=load('catalogue-courses.json')
OFF=load('offerings.json')|load('offering-overrides.json'); SCH=load('schedule.json')['terms']
FIXED=['economics-ba','psychology-ba','biology-bs','music-ba','education-elementary-ba']
KINDS=['Fall','Winter','Spring']; OFFER_NAMES=['FALL','WINTER','MAY']
def track(m): return next(iter(SPECS[m].get('tracks') or {}),None)
def slots(m):
    s=SPECS.get(m) or MS[m]
    return s.get('common',[])+s.get('slots',[])+((s.get('tracks') or {}).get(track(m),[]) if m in SPECS else [])
def codes(m):return set(re.findall(r'[A-Z]{2,5} \d{3}[A-Z]?',json.dumps(slots(m))))
def weight(m):return sum(s.get('total_units') or s.get('n') or (len(s.get('courses',[])) if s.get('type')=='all' else min((sum(map(len,g)) for g in s.get('groups',[])),default=0)) for s in slots(m))
def pair_ok(a,b):
    if b=='none': return True
    if a==b or not a.endswith('-ba') or not b.endswith('-ba'): return False
    if any(set(x['majors'])=={a,b} for x in DOUBLE['barred_pairs']): return False
    return not any({x['major'],x['with']}=={a,b} and x['track'] in (track(a),track(b)) for x in DOUBLE['barred_tracks'])
def minor_ok(m,a,b='none'): return m=='none' or not ({a,b}&set(MS[m].get('not_with_majors',[])))
def second_values(m):
    pool=[b for b in SPECS if b!=m and pair_ok(m,b)]
    if not pool:return ['none']
    shared=max(pool,key=lambda b:(len(codes(m)&codes(b)),b))
    separate=[b for b in pool if not codes(m)&codes(b)]
    return list(dict.fromkeys(['none',shared]+([max(separate,key=lambda b:(weight(b),b)),min(separate,key=lambda b:(weight(b),b))] if separate else [])))
def minor_values(m):
    valid=[n for n in sorted(MS) if minor_ok(n,m)]
    return list(dict.fromkeys(['none',max(valid,key=lambda n:(len(codes(m)&codes(n)),n)),min(valid,key=lambda n:(len(codes(m)&codes(n)),len(codes(n)),n))]))
def model(name,factors,valid):
    names=list(factors); allrows=[r for r in itertools.product(*factors.values()) if valid(dict(zip(names,r)))]
    assert allrows and all(factors.values()),name+': empty expected source values'
    # Enumerate invalid pairs as PICT constraints; all validity rules here are pairwise.
    constraints=[]
    for i,j in itertools.combinations(range(len(names)),2):
        allowed={(r[i],r[j]) for r in allrows}
        for a,b in itertools.product(factors[names[i]],factors[names[j]]):
            if (a,b) not in allowed: constraints.append(f'IF [{names[i]}] = "{a}" THEN [{names[j]}] <> "{b}";')
    path=OUT/(name+'.pict');path.write_text('\n'.join(k+': '+', '.join(map(str,v)) for k,v in factors.items())+'\n'+'\n'.join(constraints)+'\n')
    raw=subprocess.check_output([os.environ.get('PICT','pict'),str(path),'/o:3','/r:20261215','/t:1'],text=True)
    (OUT/(name+'.tsv')).write_text(raw); rows=list(csv.DictReader(raw.splitlines(),delimiter='\t'))
    assert rows and all(valid(r) for r in rows),name+': PICT generated invalid input'
    triples=list(itertools.combinations(range(len(names)),3))
    expected={(ix,tuple(r[i] for i in ix)) for r in allrows for ix in triples}
    actual={(ix,tuple(r[names[i]] for i in ix)) for r in rows for ix in triples}
    assert expected<=actual,(name,'missing valid 3-way tuples',len(expected-actual))
    (OUT/(name+'-coverage.json')).write_text(json.dumps({'cases':len(rows),'valid_triples':len(expected),'covered':len(expected&actual)}))
    return rows

def inp(m,row=None):
    r=row or {};b=r.get('second','none');return dict(major=m,track=track(m),major2=None if b=='none' else b,track2=None if b=='none' else track(b),minors=[r[k] for k in ('minor1','minor2') if r.get(k,'none')!='none'],math=r.get('math','basic'),strategy=r.get('pacing','balanced'),entry_year=int(r.get('entry','2026')),language=r.get('language','SPA'))
def term(t):return (t['year']-1)*3+KINDS.index(t['kind'].replace('/May',''))
def label(t):return f'{t//3+1}:{KINDS[t%3]}'
def positions(b):return {c:term(t) for t in b.get('terms') or [] for c in t['courses'] if re.fullmatch(r'[A-Z]{2,5} \d{3}[A-Z]?',c)}
def placed(p,b):return p.get('math')=='calc' if b=='placement:calc' else p.get('math') in ('precalc','calc') if b=='placement:precalc' else False
def prereqs(c,t,pos,p):
    q=PRE.get(c,{});con={f'{d.upper()} {n}' for d,n in re.findall(r'concurrent enrollment in ([A-Za-z]+) ?(\d{3})',q.get('text',''),re.I)}
    return [g for g in q.get('all_of',[]) if not any(placed(p,o) or o in pos and (pos[o]<=t if o in con else pos[o]<t) for o in g)]
def offered(c,t):
    stated=(OFF.get(c) or {}).get('terms');seen=set(SCH['2025-26'].get(c,[]))|set(SCH['2026-27'].get(c,[]))
    return OFFER_NAMES[t%3] in stated if stated else t%3!=2 or "MAY" in seen  # unseen May is excluded; other historical terms are estimates
def floor(c):
    text=(OFF.get(c) or {}).get('standing','')+' '+PRE.get(c,{}).get('text','')+' '+CAT.get(c,{}).get('title','')
    if re.search(r'junior\s+or\s+senior',text,re.I): return 2
    return 3 if re.search(r'\bsenior\b',text,re.I) else 2 if re.search(r'\bjunior\b',text,re.I) else 1 if re.search(r'\bsophomore\b',text,re.I) else 0
REFUSALS={r['id']:r for r in json.loads(Path('tests/round4_regressions.json').read_text()) if r.get('refusal')}
RESULTS=[];KNOWN={x['id']:x for x in json.loads(Path('tests/known_failures.json').read_text())}
def record(cid,p,expected,problems,**extra):
    assert expected and isinstance(expected,str),cid+': empty expected answer'
    old=KNOWN.get(cid);state='KNOWN' if old and problems and old['reason'] in '\n'.join(problems) else 'FAIL' if problems or old else 'PASS'
    if old and not problems:problems=['Known failure now passes; remove registry entry']
    row=dict(id=cid,input=p,expected=expected,result=state,problems=problems,**extra);RESULTS.append(row)
    with (OUT/'results.jsonl').open('a') as f:f.write(json.dumps(row)+'\n')
    print(cid,state,('; '.join(problems))[:220],flush=True)
def call(cid,p,expected='checked plan',refusal=None):
    if cid in REFUSALS: expected=REFUSALS[cid]['expected']; refusal=[REFUSALS[cid]['refusal']]
    before=time.monotonic();st,b=run_plan(**p);elapsed=round(time.monotonic()-before,3);bad=[]
    if elapsed>45:bad.append(f'45-second rule: {elapsed}s')
    elif elapsed>20:print('TIMING',cid,elapsed,flush=True)
    if refusal:
        msg=b.get('reason') or b.get('error','')
        if st not in (400,422) or not any(w.lower() in msg.lower() for w in refusal):bad.append(f'Expected {refusal}; status {st}: {msg}')
    elif p.get('strategy')=='explore' and st==422 and re.fullmatch(r"Explore (isn't shown: .*(tuition|approval|may not run|prerequisites leave no plan|nothing to make lighter).*\. Use Balanced\.|the Major is for a student planning from Year 1 or 2\. For your remaining years, use Balanced\.)",str(b.get('error') or b.get('reason') or ''),re.S):
        # Dec 18, 2026 owner rule: Explore is refused, with its reason, when a lighter start would cost tuition, an approval or an offering risk; Balanced must then work.
        sb,bb=run_plan(**{**p,'strategy':'balanced'})
        if sb!=200 or not bb.get('checked_by_oracle'):bad.append(f'Explore refused and Balanced failed too: status {sb}')
    elif st!=200 or not b.get('checked_by_oracle'):bad.append(f'Status {st}: '+str(b.get('error') or b.get('checker_problems')))
    record(cid,p,expected,bad,status=st,seconds=elapsed,free=b.get('free_courses'),message=b.get('reason') or b.get('error'))
    return st,b

def major_cases(m,generate_only=False):
    prefix='C1:'+m+':'
    factors=dict(second=second_values(m),minor1=minor_values(m),minor2=minor_values(m),math=['basic','precalc','calc'],pacing=['balanced','explore'],entry=['2026','2027'],language=['SPA','FRE'])
    valid=lambda r:pair_ok(m,r['second']) and all(minor_ok(r[k],m,r['second']) for k in ('minor1','minor2')) and (r['minor1']=='none' or r['minor1']!=r['minor2'])
    rows=model(m,factors,valid)
    if generate_only:return
    p=inp(m);st,b=call(prefix+'base',p)
    for i,r in enumerate(rows[:2] if args.sample else rows):call(prefix+f'pict-{i:03}',inp(m,r))
    forbidden=next((n for n in sorted(MS) if m in MS[n].get('not_with_majors',[])),None)
    if forbidden:call(prefix+'forbidden-minor',{**p,'minors':[forbidden]},'same-discipline/catalogue refusal',['discipline','cannot go'])
    bs=next(x for x in SPECS if x.endswith('-bs') and x!=m)
    call(prefix+'forbidden-bs',{**p,'major2':bs,'track2':track(bs)},'BS double-major refusal',['Bachelor of Arts','BS major'])
    if st!=200:return
    record(prefix+'base-has-term-plan',p,'a single major with no minor has a term plan, unless the program has none by design',[] if b.get('terms') or SPECS[m].get('no_term_plan') else ['the base plan has no terms'])  # Dec 17, 2026: an empty schedule used to pass
    pos=positions(b);bad=[f'{c} at {label(t)} lacks {prereqs(c,t,pos,p)}' for c,t in pos.items() if prereqs(c,t,pos,p)]
    record(prefix+'independent-prerequisites',p,'every source prerequisite earlier, or concurrent when explicitly allowed',bad)
    for name,change,relation in [('repeat',{},lambda v:v.get('current_schedule')==b.get('current_schedule')),('explore',{'strategy':'explore'},lambda v:v['free_courses']==b['free_courses']),('higher-math',{'math':'calc'},lambda v:v['free_courses']>=b['free_courses']),('add-minor',{'minors':[next(n for n in factors['minor1'] if n!='none')]},lambda v:v['free_courses']<=b['free_courses'])]:
        s,v=call(prefix+name,{**p,**change})
        if s==200:record(prefix+name+'-relation',{**p,**change},name+' preserves its stated free-unit/schedule relation',[] if relation(v) else [f"{name} relation failed: free units {b['free_courses']} -> {v['free_courses']}; baseline reserves an unspecified minor: {b.get('needs_minor',False)}"])
    second=next((x for x in factors['second'] if x!='none'),None)
    if second:
        pp={**p,'major2':second,'track2':track(second)};s,v=call(prefix+'swap-forward',pp)
        qq={**pp,'major':second,'track':track(second),'major2':m,'track2':track(m)};s2,v2=call(prefix+'swap-reverse',qq)
        if s==s2==200:record(prefix+'swap-relation',qq,'swapping majors preserves free units',[] if v['free_courses']==v2['free_courses'] else [f"free units differ: {v['free_courses']} vs {v2['free_courses']}"])
    if not pos:return
    major_courses={c for program in b['programs'] if program['role']=='M1' for g in program['groups'] for c in g['courses']}
    if SPECS[m].get('no_term_plan'):
        c=next(c for c in pos if c!='FY 101');call(prefix+'fixed-sequence',{**p,'edits':[{'move_course':c,'move_term':label((pos[c]+1)%12)}]},'fixed program sequence refuses moves',['fixed course sequence'])
        (OUT/(m+'-not-applicable.txt')).open('a').write('move-rule edges: fixed program sequence prevents isolating prerequisite, offering, standing or full-term moves\n')
    for rule in (() if SPECS[m].get('no_term_plan') else ('prerequisite','offering','standing','full-term')):
        found=None
        for c,origin in sorted(pos.items()):
            if c not in major_courses or c=='FY 101' or c.startswith('HFA ') or c in {x['course'] for x in load('exclusions.json')['first_year']}:continue
            for t in range(3,12):
                if t==origin or ((c.startswith(('SPA ','FRE ','GER ','LAT ')) and int(c.split()[1][:3])<200 or c in ('ECO 113','ECO 114','PSY 220')) and t>=6) or c=='EDU 221' and t>=3:continue
                target=next((x for x in b['terms'] if term(x)==t),{'courses':[]})
                extra={r['course'] for r in load('order-rules.json')['same_term'] if set(r['with_any'])&set(target['courses']+[c])}
                term_units=sum(b['course_units'].get(x,0) for x in target['courses']+[c] if x not in extra and not x.startswith('HFA ') and not (x.startswith('MUS ') and b['course_units'].get(x,0)<1))
                violations=[r for r,yes in [('prerequisite',bool(prereqs(c,t,pos,p))),('offering',not offered(c,t)),('standing',t//3<floor(c)),('full-term',term_units>(1 if t%3==2 else 5.25))] if yes]
                changed={**pos,c:t}
                if any(prereqs(x,q,changed,p) for x,q in pos.items() if x!=c):continue
                if violations==[rule]:found=(c,t,target);break
            if found:break
        if not found:
            (OUT/(m+'-not-applicable.txt')).open('a').write(rule+': no single-rule counterexample in the baseline course list and available terms\n');continue
        c,t,target=found
        pins=[{'move_course':x,'move_term':label(pos[x])} for x in (target['courses'] if rule=='full-term' else {o for g in PRE.get(c,{}).get('all_of',[]) for o in g if o in pos}) if x!=c and x in pos and x!='FY 101']
        pp={**p,'current_schedule':b['current_schedule'],'edits':pins+[{'move_course':c,'move_term':label(t)}]}
        words={'prerequisite':['prerequisite','before','needs'],'offering':['offered','runs','class schedule'],'standing':['senior','junior','sophomore','standing','or later'],'full-term':['load','full','room']}[rule]
        s,v=call(prefix+rule,pp,'only '+rule+' violated in a one-course counterfactual',words)
        if s==422 and v.get('earliest_term'):
            call(prefix+rule+'-suggestion',{**pp,'edits':pins+[{'move_course':c,'move_term':v['earliest_term']}]})
    completed=[re.sub(r' \(\d+/\d+\)$','',c) for t in b['terms'] if t['year']<=2 for c in t['courses']]
    call(prefix+'year3-follow',{**p,'completed':', '.join(completed),'transfer_units':sum(t['free'] for t in b['terms'] if t['year']<=2),'next_year':3,'next_term':'Fall'})
    def depth(c,seen=()):
        if c in seen:return 0
        return 1+max((min((depth(o,seen+(c,)) for o in g if o in CAT),default=0) for g in PRE.get(c,{}).get('all_of',[]) if not any(placed(p,o) for o in g)),default=0)
    if max(map(depth,pos),default=0)>3:
        pp={**p,'next_year':4,'next_term':'Fall'};started=time.monotonic();s,v=run_plan(**pp);elapsed=time.monotonic()-started
        ok=(s==200 and v.get('no_schedule_fit')) or s in (422,504) and any(w in v.get('error','').lower() for w in ('term','search','prerequisite'))
        record(prefix+'year4-chain',pp,'flag prerequisite chain longer than remaining terms',([] if ok else ['Year 4 chain was not flagged'])+([] if elapsed<=45 else ['45-second rule exceeded']),status=s,seconds=round(elapsed,3),message=v.get('error'))

def move_cases(generate_only=False):
    course_values={}
    for m in FIXED:
        cs=sorted(c for c in codes(m) if c in CAT and int(c.split()[1][:3])<900);assert cs
        course_values[m]={cs[0],cs[len(cs)//2],cs[-1]}
    factors=dict(major=FIXED,second=['none','economics-ba'],minor1=['none','business-minor'],math=['basic','precalc','calc'],entry=['2026','2027'],earlier=['none','first'],course=sorted(set.union(*course_values.values())),term=[label(t) for t in range(12)])
    valid=lambda r:pair_ok(r['major'],r['second']) and minor_ok(r['minor1'],r['major'],r['second']) and r['course'] in course_values[r['major']]
    rows=model('moves',factors,valid)
    if generate_only:return
    cache={}; earlier_cache={}
    for i,r in enumerate(rows[:8] if args.sample else rows):
        cid=f'C2:{i:04}';p=inp(r['major'],r);key=json.dumps(p,sort_keys=True)
        if args.case and cid not in args.case: continue
        if key not in cache:cache[key]=run_plan(**p)
        st,b=cache[key];pos=positions(b);cs=sorted(c for c in pos if c!='FY 101')
        if st!=200 or not cs:
            record(cid,p,'baseline plan with a course to move',[f'Cannot test move: baseline status {st}: '+str(b.get('error') or 'no term schedule')]);continue
        c=r['course'];edits=[]
        if r['earlier']=='first':
            prior_key=(key,c)
            if prior_key not in earlier_cache:
                earlier_cache[prior_key]=None
                for other in (x for x in cs if x!=c):
                    for destination in range(12):
                        if destination==pos[other]:continue
                        trial={'move_course':other,'move_term':label(destination)};s,v=run_plan(**p,edits=[trial],current_schedule=b['current_schedule'])
                        if s==200 and v.get('current_schedule'):
                            earlier_cache[prior_key]=(trial,v);break
                    if earlier_cache[prior_key]:break
            moved=earlier_cache[prior_key] is not None
            if moved:trial,b=earlier_cache[prior_key];edits=[trial]
            if not moved:
                record(cid,p,'a previously accepted move before the new move',['No accepted earlier move could be generated']);continue
        pp={**p,'current_schedule':b['current_schedule'],'edits':edits+[{'move_course':c,'move_term':r['term']}]}
        start=time.monotonic();s,v=run_plan(**pp);bad=[];reason=v.get('reason','')
        if s==200:
            if not v.get('checked_by_oracle'):bad.append('Plan lacks independent check')
        elif s!=422 or not reason or 'so no single rule can be named' in reason or not any(w in reason.lower() for w in ('offered','needs','before','after','senior','junior','standing','load','room','term','prerequisite',"isn't in your plan")):bad.append(f'Status {s}: '+str(v.get('error')))
        if v.get('earliest_term'):
            suggestion={**pp,'edits':edits+[{'move_course':c,'move_term':v['earliest_term']}]};ss,vv=run_plan(**suggestion)
            if ss!=200 or not vv.get('checked_by_oracle'):bad.append('Suggested term failed: '+str(vv.get('error')))
        record(cid,pp,'checked move or specific refusal; every suggested term works',bad,status=s,seconds=round(time.monotonic()-start,3),message=v.get('error'))

def timeline_edges():
    base=inp('economics-ba')
    st,plain=run_plan(**{**base,'strategy':'explore'})
    se,early=run_plan(**{**base,'strategy':'explore','early_graduation':True})
    record('C3:edges:explore-comparison',base,'Explore keeps its standard terms and returns the requested early comparison',
           [] if st==se==200 and early.get('early_plan') and plain['terms']==early['terms'] else ['Explore lost its schedule or early comparison'])
    # AP or dual credit with no Hanover course number (transfer_units) is not transfer: it counts toward an early plan (Dec 17 2026).
    sa,ap=run_plan(**{**base,'early_graduation':True,'transfer_units':2})
    record('C3:edges:ap-credit',{**base,'early_graduation':True,'transfer_units':2},'AP credit keeps One Year Early available',
           [] if sa==200 and (ap.get('early_plan') or {}).get('terms') and 'transfer students' not in str(ap.get('early_plan')) else [f'{sa}: {(ap.get("early_plan") or {}).get("error") or ap.get("error")}'])
    # Owner decision Dec 17 2026: transfer students may ask for the early plan; it is a checked plan or a refusal with the numbers.
    tr={**base,'early_graduation':True,'transfer_core':'HS, SM, W1, LA','transfer_units':4,'completed':'ECO 113, ECO 114','transfer_courses':'ECO 113, ECO 114'}
    stt,trp=run_plan(**tr);tep=trp.get('early_plan') or {}
    record('C3:edges:transfer-early',tr,'a transfer student gets a checked one-year-early plan',
           [] if stt==200 and tep.get('checked_by_oracle') and max(t['year'] for t in tep['terms'])==3 else [f'{stt}: {tep.get("error") or trp.get("error")}'])
    paid={**base,'strategy':'early','completed':'ECO 113, ECO 114','next_year':1,'next_term':'Fall'}
    sp,plan=run_plan(**paid)
    record('C3:edges:early-tuition',paid,'checked three-year plan with explicit overload and extra-tuition terms',
           [] if sp==200 and plan.get('checked_by_oracle') and plan.get('tuition_terms') and max(t['year'] for t in plan['terms'])==3 and 'no three-year timetable' in plan['plan_text'] else ['Early tuition plan or horizon wording missing'])
    for name,change,status,words in [
        ('junior-only',{'study_abroad_term':'2:Fall'},400,'junior-year'),
        ('spring',{'study_abroad_term':'3:Spring'},400,'Year 3, Fall or Winter'),
        ('past',{'entry_year':2024,'next_year':3,'next_term':'Winter','study_abroad_term':'3:Fall'},400,'before the next term'),
        ('move-abroad',{'study_abroad_term':'3:Fall','move_course':'ECO 113','move_term':'3:Fall'},422,'set aside for study abroad'),
        ('move-year4',{'strategy':'early','move_course':'ECO 461','move_term':'4:Winter'},422,'after the one-year-early target'),
    ]:
        p={**base,**change};st,b=run_plan(**p);message=(b.get('early_plan') or b).get('error','')
        record('C3:edges:'+name,p,words,[] if st==status and words in message else [f'{st}: {message}'],status=st,message=message)

def timeline_cases(m):
    assert m in SPECS and codes(m), 'C3 source expectations must resolve to a program'
    p=inp(m); baseline_status,baseline=run_plan(**p)
    for name,choice in [('fall',{'study_abroad_term':'3:Fall'}),('winter-may',{'study_abroad_term':'3:Winter'}),('early',{'early_graduation':True})]:
        pp={**p,**choice};before=time.monotonic();st,b=run_plan(**pp);elapsed=time.monotonic()-before;bad=[]
        candidate=b.get('early_plan',{}) if name=='early' and st==200 else b
        reason=candidate.get('reason') or candidate.get('error') or ''
        if elapsed>45:bad.append(f'45-second rule: {elapsed:.3f}s')
        elif elapsed>20:print('TIMING','C3:'+m+':'+name,elapsed,flush=True)
        if candidate.get('error'):
            if 'load limits, prerequisite order, term limits' in reason:bad.append('Broad scheduling fallback is not a specific refusal')
            if st not in (200,422) or not reason or not re.search(r'fixed course sequence|(?:units|course|load|prerequisite|offered|standing|Study abroad|request budget)',reason,re.I) or not re.search(r'\d|Fall|Winter|May|term|fixed course sequence',reason):bad.append(f'Non-specific refusal ({st}): {reason}')
        elif st!=200 or not candidate.get('checked_by_oracle') or not candidate.get('terms') or candidate.get('no_schedule_fit'):bad.append(f'No checked plan or specific refusal ({st}): {reason}')
        else:
            if name=='early' and any(t['year']>3 for t in candidate['terms']):bad.append('Early plan includes Year 4')
            reserved={6} if name=='fall' else {7,8} if name=='winter-may' else set()
            if any(t['courses'] for t in candidate['terms'] if term(t) in reserved):bad.append('Hanover course in abroad term')
            units=sum(t['free']+sum(candidate['course_units'].get(c, candidate['course_units'].get(c.split(' (')[0], 1) if c.split(' (')[0] in CAT else .25) for c in t['courses']) for t in candidate['terms'])
            if units<35:bad.append(f'Only {units} units including abroad')
        if name=='early' and st==baseline_status==200 and b.get('terms')!=baseline.get('terms'):bad.append('Early request changed standard plan')
        record('C3:'+m+':'+name,pp,'source program requirements and 35 units; checked timeline or specific rule refusal',bad,status=st,seconds=round(elapsed,3),message=reason or 'checked plan')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--timeline',action='store_true');ap.add_argument('--all',action='store_true');ap.add_argument('--sample',action='store_true');ap.add_argument('--major');ap.add_argument('--moves',action='store_true');ap.add_argument('--generate-only',action='store_true');ap.add_argument('--case',action='append');args=ap.parse_args()
    (OUT/'results.jsonl').write_text('')
    assert len(SPECS)==49 and all(codes(m) for m in SPECS), 'source data gate'
    assert 'concurrent enrollment in MAT 101' in PRE['MAT 113']['text'] and not prereqs('MAT 113',0,{'MAT 101':0},{'math':'basic'})
    if (args.all or args.timeline) and not args.generate_only:timeline_edges()
    if args.case and not args.moves:
        assert all(cid in KNOWN and ':pict-' in cid for cid in args.case), 'C1 replay needs a recorded generated combination'
        for cid in args.case:call(cid,KNOWN[cid]['input'],KNOWN[cid]['expected'])
    elif args.timeline:
        for m in ([args.major] if args.major else FIXED):timeline_cases(m)
    elif args.moves:move_cases(args.generate_only)
    else:
        for m in ([args.major] if args.major else sorted(SPECS) if args.all else FIXED):
            major_cases(m,args.generate_only)
            if args.all and not args.generate_only:timeline_cases(m)
    if not args.generate_only and not args.sample and not args.timeline:
        relevant={cid for cid in KNOWN if cid.startswith('C2:' if args.moves else 'C1:') and (args.moves or args.all or cid.split(':')[1] in ([args.major] if args.major else FIXED))}
        assert (relevant & set(args.case) if args.case else relevant)<={r['id'] for r in RESULTS}, 'registry contains an ungenerated case'
        assert not args.case or set(args.case)<={r['id'] for r in RESULTS}, 'unknown requested case'
    counts={k:sum(r['result']==k for r in RESULTS) for k in ('PASS','KNOWN','FAIL')};print('RESULT',counts);sys.exit(bool(counts['FAIL']))
