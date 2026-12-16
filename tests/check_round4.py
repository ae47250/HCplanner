"""Owner's fixed Round 4 sample; compare actual program units and schedules, never guessed terms."""
import json, os, re, sys, time
from pathlib import Path
ROOT = Path(os.environ.get("HC_REGRESSION_ROOT", Path(__file__).resolve().parents[1]))
os.chdir(ROOT); sys.path.insert(0, str(ROOT))
from api._common import run_plan, spec_path

SPREAD = [
    ('economics-ba', None, [], 'basic'), ('psychology-ba', None, [], 'basic'),
    ('economics-ba', 'business-ba', [], 'basic'), ('economics-ba', 'business-ba', ['art-history-minor'], 'basic'),
    ('psychology-ba', 'sociology-ba', ['statistics-minor'], 'basic'), ('english-ba', 'history-ba', [], 'basic'),
    ('mathematics-ba', 'computer-science-ba', [], 'calc'), ('biology-ba', 'chemistry-ba', [], 'precalc'),
    ('political-science-ba', 'international-studies-ba', ['spanish-minor'], 'basic'),
    ('economics-ba', None, ['mathematics-minor', 'statistics-minor'], 'calc'),
    ('history-ba', 'philosophy-ba', ['classics-minor'], 'basic'), ('communication-ba', 'business-ba', ['journalism-minor'], 'basic')]
def request(m, m2=None, minors=(), math='basic', **kw):
    track = lambda mid: next(iter(json.loads(Path(spec_path(mid)).read_text()).get('tracks') or {}), None) if mid else None
    return dict(major=m, track=track(m), major2=m2, track2=track(m2), minors=list(minors), math=math, **kw)
def cases():
    out = [(f'spread-{i+1:02}', request(*row)) for i,row in enumerate(SPREAD)]
    out += [(f'explore-{m}-{mn}-{s}', request(m, minors=[mn], strategy=s)) for m,mn in [('psychology-ba','business-minor'),('psychology-bs','business-minor'),('psychology-ba','biology-minor')] for s in ['balanced','explore']]
    out += [(f'AD-{i+1}',request('economics-ba','sports-management-ba',['business-minor',mn],math,entry_year=2027,strategy=s)) for i,(mn,math,s) in enumerate([('geology-minor','calc','balanced'),('world-religions-minor','precalc','explore')])]
    out += [('speed-'+m,request(m)) for m in ['economics-ba','psychology-ba','biology-bs','music-ba','education-elementary-ba']]
    return out
def measure(args):
    begin=time.monotonic(); status,b=run_plan(**args); seconds=round(time.monotonic()-begin,3)
    program={c for p in b.get('programs',[]) if p['role']!='CT' for g in p['groups'] for c in g['courses']}
    yearly=[sum(.25 if ' (' in c and int(c.split()[1])>=900 else b['course_units'].get(c.split(' (')[0],0) for t in b.get('terms') or [] if t['year']==y for c in t['courses'] if c.split(' (')[0] in program) for y in range(1,5)]
    late=sorted(c for t in b.get('terms') or [] if t['year']>=3 for c in t['courses'] if re.match(r'[A-Z]+ 1\d\d\b',c))
    return dict(status=status,seconds=seconds,yearly=yearly,spread=max(yearly)-min(yearly),free=b.get('free_courses'),late100=late,schedule=b.get('current_schedule'),body=b)
if __name__=='__main__':
    if '--regressions' in sys.argv:
        cache={}; output=[]; failures=[]
        for case in json.loads((Path(os.environ.get('HC_REGRESSION_FILE', Path(__file__).with_name('round4_regressions.json')))).read_text()):
            if os.environ.get('HC_REGRESSION_ONLY') and case['id'] not in os.environ['HC_REGRESSION_ONLY'].split(','): continue
            key=json.dumps(case['input'],sort_keys=True)
            if key not in cache:
                started=time.monotonic(); st,b=run_plan(**case['input']); cache[key]=dict(status=st,seconds=round(time.monotonic()-started,3),body=b)
            row={**case,**cache[key]}
            if row['body'].get('earliest_term'):
                started=time.monotonic(); st,b=run_plan(**{**case['input'],**({'edits':case['input']['edits'][:-1]+[{**case['input']['edits'][-1],'move_term':row['body']['earliest_term']}]} if case['input'].get('edits') else {'move_term':row['body']['earliest_term']})}); row['replay']=dict(status=st,seconds=round(time.monotonic()-started,3),checked=b.get('checked_by_oracle'),error=b.get('error'))
            if not os.environ.get('HC_REGRESSION_ROOT'):
                b=row['body']; good=(row['status']==422 and case['refusal'] in (b.get('error') or b.get('reason',''))) if case.get('refusal') else (row['status'] in (200,422) and bool(b.get('reason') or b.get('checked_by_oracle'))) if case['id'].startswith('biochemistry-') else row['status']==200 and b.get('checked_by_oracle')
                if not good or row['seconds']>45 or case.get('expected')=='checked timetable' and not b.get('terms') or case.get('main',{}).get('terms') and not b.get('terms') or row.get('replay',{}).get('status',200)!=200: failures.append(case['id'])
            output.append(row); print(case['id'],row['status'],row['seconds'],row['body'].get('free_courses'),flush=True)
            Path(os.environ.get('HC_REGRESSION_OUTPUT','results/round4-regressions.json')).write_text(json.dumps(output,indent=2))
        from unittest.mock import patch
        import subprocess
        with patch('api._common.subprocess.run',side_effect=subprocess.TimeoutExpired('engine',45)):
            st,b=run_plan('biochemistry-ba'); assert st==504 and 'one major at a time' not in b['error'] and 'advisor' in b['error']
        print('REGRESSION FAILURES',failures); sys.exit(bool(failures))
    baseline=json.loads(Path('tests/round4_baseline.json').read_text()) if Path('tests/round4_baseline.json').exists() else {}
    output={}; failures=[]
    for name,args in cases():
        if os.environ.get('HC_ROUND4_ONLY') and not any(name.startswith(p) for p in os.environ['HC_ROUND4_ONLY'].split(',')): continue
        r=measure(args)
        if '--speed' in sys.argv and r['seconds']>45: failures.append(name+': exceeded 45 seconds')
        if '--speed' in sys.argv and r['status']!=200 and ('search' not in r['body'].get('error','').lower() or not any(w in r['body']['error'].lower() for w in ('remove','choose','advisor'))): failures.append(name+': no specific search explanation and alternative')
        if 20 < r['seconds'] <= 45: print('TIMING',name,r['seconds'],flush=True)
        if name.startswith('spread-'):
            again=measure(args); r['repeat_identical']=r['schedule']==again['schedule']
            if r['status']!=200 or not r['schedule']: failures.append(name+': '+str(r['body'].get('error','no schedule')))
            if baseline and (r['free']!=baseline[name]['free'] or set(r['late100'])-set(baseline[name]['late100'])): failures.append(name+': free units or late 100-level courses regressed')
            if '--deterministic' in sys.argv and not r['repeat_identical']: failures.append(name+': repeated schedule differs')
            if '--spread' in sys.argv and (args.get('major2') or args.get('minors')) and r['status']==200:
                note=r['body']['plan_text']
                if r['spread']>2 and 'Major and minor units by year:' not in note: failures.append(name+': spread above 2 has no explanation')
                if (r['body']['approval_terms'] or r['body']['tuition_terms']) and 'Spreading your major and minor courses evenly needs' not in note and r['spread']<=2: failures.append(name+': heavier load has no spread explanation')
        output[name]={'input':args,**r}; print(name, json.dumps({k:v for k,v in r.items() if k not in ('body','schedule')}),flush=True)
    if '--explore' in sys.argv:
        for name,r in output.items():
            if name.startswith('explore-') and name.endswith('-explore'):
                b=output[name[:-7]+'balanced']
                if r['status']!=200 or r['free']!=b['free'] or r['yearly'][0]>=b['yearly'][0]: failures.append(name+': Explore is not lighter with equal free units')
    if '--rules' in sys.argv:
        inp=request('education-elementary-ba','biochemistry-ba',math='calc'); inp['track']='K-6 licensure + Mild Interventions licence (Teaching Diverse Learners)'
        r=measure(inp); output['capacity-50']={'input':inp,**r}
        if not r['body'].get('no_schedule_fit') or not all(w in r['body'].get('plan_text','') for w in ('50 units','46.5 units','summer courses')): failures.append('50-unit capacity explanation')
        for major,course in [('economics-ba','ECO 461'),('psychology-ba','PSY 401'),('psychology-ba','PSY 462')]:
            inp=request(major); st,b=run_plan(**inp,move_course=course,move_term='1:Fall')
            if st!=422 or not b.get('earliest_term') or not any(w in b.get('reason','') for w in ('offered','seniors')): failures.append(course+': refusal lacks rule and earliest term')
            elif run_plan(**inp,move_course=course,move_term=b['earliest_term'])[0]!=200: failures.append(course+': suggested term failed')
            output[course]={'status':st,'body':b}
    Path('results').mkdir(exist_ok=True); Path('results/round4-sample.json').write_text(json.dumps(output,indent=2))
    print('FAILURES',failures); sys.exit(bool(failures))
