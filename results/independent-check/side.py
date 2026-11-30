import json,sys,os
sys.path.insert(0,'/home/claude/hcplanner/tests/oracle'); os.chdir('/home/claude/hcplanner')
import check_plan as O
d=json.load(open('/tmp/indep/cmp/claude_vs_ours.json'))
progs=[]; import glob
for f in sorted(glob.glob('/tmp/indep/claude/p*.json')): progs+=json.load(open(f))
want=sys.argv[1:]
for o,p in zip(d,progs):
    key=(o.get('ours') or '')+'/'+(o.get('track') or '')
    if not any(w in key for w in want): continue
    print('='*100); print(key, 'p', p.get('page')); print('QUOTE:', p['quote'][:900])
    print('READER:'); [print('  ',json.dumps(r)[:240]) for r in (p.get('requirements') or [])+[{'COGNATE':c} for c in (p.get('cognates') or [])]]
    print('  total:', p.get('total_stated'))
    pid=o['ours']; path=(f'data/2026-27/majors/{pid}.json' if os.path.exists(f'data/2026-27/majors/{pid}.json') else f'data/2026-27/majors-auto/{pid}.json') if not pid.endswith('-minor') else f'data/2026-27/minors/{pid}.json'
    spec=json.load(open(path)); print('OURS:')
    for s in O.program_slots(spec,o['track']): print('  ',{k:v for k,v in s.items() if k not in('id','source')}.__repr__()[:330])
    print('  placeholders:', [ph['label'][:60] for ph in (O.ADDITIONS.get(pid) or {}).get('placeholders',[])+spec.get('placeholders',[])])
