import json, glob, sys, re, os
sys.path.insert(0, '/home/claude/hcplanner/tests/oracle'); sys.path.insert(0, '/tmp/indep/cmp')
os.chdir('/home/claude/hcplanner')
import check_plan as O
from mapping import our_id
src = sys.argv[1]  # 'claude' or 'gpt'
progs = []
for f in sorted(glob.glob(f'/tmp/indep/{src}/p*.json')): progs += json.load(open(f))
norm = lambda c: re.sub(r'\s+', ' ', c.strip().upper())
def reader_sets(p):
    alln, named = set(), set(); count = 0.0
    for r in (p.get('requirements') or []) + (p.get('cognates') or []):
        cs = {norm(c) for c in (r.get('courses') or []) if re.match(r'^[A-Z]{2,5} \d{3}', norm(c))}
        named |= cs
        if r.get('type') == 'all': alln |= cs; count += len(cs)
        else:
            try: count += float(r.get('count') or 0)
            except: pass
    return alln, named, count
def our_sets(pid, track):
    path = (f'data/2026-27/majors/{pid}.json' if os.path.exists(f'data/2026-27/majors/{pid}.json') else f'data/2026-27/majors-auto/{pid}.json') if not pid.endswith('-minor') else f'data/2026-27/minors/{pid}.json'
    spec = json.load(open(path))
    slots = O.program_slots(spec, track)
    alln, named = set(), set(); count = 0.0
    for s in slots:
        cs = set(s.get('courses') or [])
        named |= cs
        if s.get('type') == 'all': alln |= cs; count += len(cs)
        else: count += float(s.get('n') or s.get('units') or 0)
    phs = len(spec.get('placeholders', [])) + len([x for x in (O.ADDITIONS.get(pid) or {}).get('placeholders', []) if not x.get('tracks') or track in x['tracks']])
    return alln, named, count, phs, spec.get('unparsed'), spec.get('approximations')
out = []
for p in progs:
    m = our_id(p)
    if m in ('UNMAPPED', 'NOT MODELLED', None):
        out.append({'reader': p['program'], 'kind': p['kind'], 'page': p.get('page'), 'status': str(m)}); continue
    pid, track = m
    ra, rn, rc = reader_sets(p)
    try: oa, on, oc, phs, unp, appr = our_sets(pid, track)
    except Exception as e:
        out.append({'reader': p['program'], 'ours': pid, 'status': f'ERROR {e}'}); continue
    out.append({'reader': p['program'], 'kind': p['kind'], 'page': p.get('page'), 'ours': pid, 'track': track,
        'only_reader': sorted(rn - on), 'only_ours': sorted(on - rn),
        'required_only_reader': sorted(ra - oa), 'required_only_ours': sorted(oa - ra),
        'count_reader': rc, 'count_ours': oc, 'placeholders_ours': phs, 'total_stated': p.get('total_stated'),
        'unclear': p.get('unclear'), 'quote': p.get('quote')})
json.dump(out, open(f'/tmp/indep/cmp/{src}_vs_ours.json', 'w'), indent=1)
diff = [o for o in out if o.get('only_reader') or o.get('only_ours') or o.get('required_only_reader') or o.get('required_only_ours') or ('count_reader' in o and abs(o['count_reader'] - o['count_ours']) > 0.01) or 'status' in o]
print(len(out), 'programs;', len(diff), 'with a difference')
for o in diff:
    if 'status' in o: print(f"  [{o['status']}] {o['kind']} {o['reader']} p{o.get('page')}"); continue
    bits = []
    if o['only_reader']: bits.append('reader only: ' + ','.join(o['only_reader']))
    if o['only_ours']: bits.append('ours only: ' + ','.join(o['only_ours']))
    if o['required_only_reader']: bits.append('REQUIRED by reader, not ours: ' + ','.join(o['required_only_reader']))
    if o['required_only_ours']: bits.append('REQUIRED by ours, not reader: ' + ','.join(o['required_only_ours']))
    if abs(o['count_reader'] - o['count_ours']) > 0.01: bits.append(f"count reader {o['count_reader']:g} vs ours {o['count_ours']:g} (+{o['placeholders_ours']} unnamed)")
    print(f"- {o['ours']}{' / ' + o['track'] if o['track'] else ''} (p{o['page']}): " + ' | '.join(bits))
