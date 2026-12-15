"""Catalogue reconciliation: exact quotes, scheduled units and bidirectional course coverage.
Uses the existing slot audit's pool/cross-list rules and the existing totals check's solver method.
Hyphens are preserved; whitespace after a hyphen is joined so a print line break cannot split 5-12.
All other whitespace is collapsed; no spelling or punctuation is corrected.
Run before check_print.mjs; results/catalogue-check.json also supplies the largest-major ranking.
"""
import importlib.util, json, os, re, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
spec = importlib.util.spec_from_file_location('slot_audit', ROOT/'scripts/audit-slots.py')
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
D = ROOT/'data/2026-27'
raw = (D/'catalogue-2026-27.txt').read_text()
norm = lambda s: ' '.join(re.sub(r'-\s+', '-', s).split())
files = {p.stem:p for folder in ['majors-auto','majors','minors','certificates'] for p in sorted((D/folder).glob('*.json'))}
requirements = {p['id']:p for p in json.loads((D/'requirements-map.json').read_text())['majors']}
allowed_path = ROOT/'tests/catalogue_disagreements.json'
allowed = json.loads(allowed_path.read_text()) if allowed_path.exists() else {}
words = dict(zip('one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen'.split(),range(1,19)))
def totals(q):
    out=[]
    for m in re.finditer(r'Total of\s+([^.;]*(?:\.\d+[^.;]*)*)',q):
        t=m.group(1); nums=re.findall(r'(?<!\w)\d+(?:\.\d+)?|\b(?:'+ '|'.join(words)+r')\b',t,re.I)
        ns=[float(words[n.lower()] if n.lower() in words else n) for n in nums]
        if ns: out.append(ns[-1] if '=' in t else ns[0])
    return sorted(set(out))
def declared_codes(value):
    if isinstance(value,dict): return set().union(*(declared_codes(v) for k,v in value.items() if k not in {'quote','source','note','notes','approximations','unparsed','label'}))
    if isinstance(value,list): return set().union(*(declared_codes(v) for v in value)) if value else set()
    return set(re.findall(r'\b[A-Z]{2,5} \d{3}[A-Z]?\b',str(value)))
# Catalogue shorthand follows its current discipline, with semicolons returning to the section discipline.
DEPARTMENTS={'art and design':'ARTD','art history':'ARTH','biochemistry':'BCH','biology':'BIO','chemistry':'CHE','computer science':'CS','data science':'DSCI','economics':'ECO','education':'EDU','engineering':'ENGR','english':'ENG','environmental science':'ENV','french':'FRE','gender studies':'GNDS','geology':'GEO','german':'GER','health and movement studies':'HMS','history':'HIS','international studies':'INS','kinesiology':'KIP','latin':'LAT','mathematics':'MAT','medieval-renaissance studies':'MRS','music':'MUS','nursing':'NUR','philosophy':'PHI','physics':'PHY','political science':'PLS','psychology':'PSY','sociology':'SOC','spanish':'SPA','sports management':'SMGT','sustainability studies':'SUST','theatre':'THR','theological studies':'THS','anthropology':'ANTH','business':'BUSN','communication':'COM','classical studies':'CLA','social justice':'SJ','art':'ARTD','design':'ARTD'}
def quote_codes(q,name):
    low=name.lower(); default=next((v for k,v in sorted(DEPARTMENTS.items(),key=lambda x:-len(x[0])) if k in low),'')
    # Expand English discipline headings before applying the existing audit's code/pool comparison.
    for word,dept in sorted(DEPARTMENTS.items(),key=lambda x:-len(x[0])):
        q=re.sub(r'\b'+re.escape(word)+r'(?= courses?\b| electives?\b|\s+\d{3})',dept,q,flags=re.I)
    q=re.sub(r'\bEngineering\s*[–-]\s*(?=\d)', 'ENGR courses: ', q)
    q=re.sub(r'\bAnthropology including ', 'ANTH courses: ', q)
    q=re.sub(r'\bGeo16[xX]', 'GEO courses: 16X', q)
    q=re.sub(r'\b('+'|'.join(sorted(set(DEPARTMENTS.values())|{'APHY','BIOL','NSGA'}))+r') (?=\d{3})',lambda m:m[1].upper()+' ',q,flags=re.I)
    section=current=default; out=set()
    pattern=r'([A-Z]{2,5}) (?:courses?|electives?)\b|([A-Z]{2,5})(?:/\s*([A-Z]{2,5}))?\s*:?[ ]*(\d{2,3}[A-Z]?)\b|(?<![\d.])(\d{3})\b(?![- ]*(?:level|or \d{3}[- ]*level))(?!\.\d)|([;.]|Track:)'
    for m in re.finditer(pattern,q):
        heading,dept,twin,num,bare,stop=m.groups()
        if heading: section=current=heading
        elif dept:
            current=dept;out.add(f'{dept} {num}')
            if twin:out.add(f'{twin} {num}')
        elif bare:
            if current:out.add(f'{current} {bare}')
        elif stop:current=section if stop==';' else default
    return {c for c in out if not c.endswith('16X')}
rows=[]; failures=[]
with tempfile.TemporaryDirectory() as tmp:
 for pid,path in files.items():
    p=json.loads(path.read_text()); q=p.get('quote',''); page=p.get('page'); issues={}
    assert q.strip() and isinstance(page,int), f'{pid}: empty quote or missing page'
    for part in q.split('\n\n'):
        assert norm(part) in norm(raw), f'{pid}: stored quote not in catalogue: {part[:90]}'
    assert norm(q.split('\n\n')[0]) in norm('\f'.join(raw.split('\f')[page-1:page+1])),f'{pid}: wrong cited page {page}'
    slots=A.slot_list(p); add=A.ADD.get(pid,{})
    slots += [('hand',s) for s in add.get('slots',[])]
    named=declared_codes({'slots':[s for _,s in slots]})
    # The existing audit distinguishes exclusions and permits courses selected from department pools.
    cat=quote_codes(q,p['name'])
    missing=sorted(c for c in cat if c not in named and not A.can_fill(c,slots) and not any(A.can_fill(t,slots) for t in A.twin(c)))
    extra=sorted(c for c in named-cat if not (A.twin(c)&cat))
    if missing:issues['quote_codes_not_in_data']=missing
    if extra:issues['data_codes_not_in_quote']=extra
    limits=[m.group().strip() for m in re.finditer(r'[^.;]*(?:only one|one of|at least|at most|no more than|not more than|different disciplines|different departments)[^.;]*',q,re.I)]
    planned=[]
    for track in list((p.get('tracks') or {}).keys()) or [None]:
        out=Path(tmp)/'plan.json'
        major=pid in requirements
        base=path if major else files['history-ba' if 'economics-ba' in p.get('not_with_majors',[]) else 'economics-ba']
        cmd=[sys.executable,'engine/optimize.py',str(base),'--math=calc','--no-schedule',f'--plan-json={out}']
        if track:cmd += ['--track='+track]
        if not major:cmd += [('--certificate=' if 'certificate' in pid else '--minor=')+str(path)]
        result=subprocess.run(cmd,capture_output=True,text=True,env={**os.environ,'PYTHONHASHSEED':'0'},timeout=120)
        assert 'UNMAPPED NOTE:' not in result.stderr, result.stderr
        assert result.returncode==0 and out.exists(), f'{pid}/{track}: planner failed: {result.stderr[-400:]}'
        plan=json.loads(out.read_text());out.unlink()
        program=plan['programs'][0 if major else -1]
        courses={c for g in program['groups'] for c in g['courses']}
        units=sum(plan['course_units'][c] for c in courses)+plan.get('extra_units',0)
        candidates=totals(q)
        if major:
            r=next((r for r in requirements[pid]['tracks'] if r['track']==track),{})
            quoted=r.get('catalogue_total') or ''
            if quoted and norm(quoted) in norm(q): candidates=totals(quoted)
        if not candidates: issues.setdefault('total_not_explicit',[]).append(track or 'general')
        elif len(candidates)>1:issues.setdefault('total_needs_interpretation',[]).append({'track':track,'printed':candidates,'planned':units})
        elif abs(units-candidates[0])>1e-9:issues.setdefault('total_differs',[]).append({'track':track,'printed':candidates[0],'planned':units})
        planned.append({'track':track,'units':units,'courses':len(courses)})
    row={'id':pid,'page':page,'planned':planned,'limits_for_round4':limits,'issues':issues};rows.append(row)
    if issues:
        entry=allowed.get(pid,{})
        if entry.get('issues')!=issues or not entry.get('reason') or not entry.get('evidence'):failures.append(pid)
    elif pid in allowed:failures.append(pid+': stale disagreement')
    print(pid, 'LISTED' if issues and pid not in failures else 'REVIEW' if issues else 'AGREES',flush=True)
Path('results').mkdir(exist_ok=True)
Path('results/catalogue-check.json').write_text(json.dumps(rows,indent=1)+'\n')
print(f'{len(rows)} programs: {sum(not r["issues"] for r in rows)} agree, {sum(bool(r["issues"]) for r in rows)} have disagreements; {len(failures)} unreviewed or changed')
assert not failures, 'Catalogue disagreements need review: '+', '.join(failures)
