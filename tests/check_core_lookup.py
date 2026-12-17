"""Core lookup against the catalogue map and final Registrar schedule; no planner run."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from api.requirements import core_lookup, CORE_NAMES
core = json.loads(Path('data/2026-27/core-map.json').read_text())['courses']
cat = json.loads(Path('data/2026-27/catalogue-courses.json').read_text())
rp = core_lookup('RP'); rows = {c['code']: c for c in rp['courses']}
expected = {'ANTH 316':['Spring (May)'], 'ARTH 213':['Winter'], 'ENG 186':['Fall'], 'THS 173':['Winter'], 'THS 226':['Fall'], 'THS 231':['Winter'], 'THS 237':['Fall'], 'THS 239':['Winter'], 'THS 241':['Fall']}
assert set(expected) <= set(cat) and len(rows) == 20 and {c:v['terms_2026_27'] for c,v in rows.items() if v['terms_2026_27']} == expected
assert [c['code'] for c in rp['courses'][:9]] == sorted(expected, key=lambda c:(int(c.split()[1][0]),c))
assert rows['ANTH 316']['areas'] == ['CP','RP','W2'] and rows['ENG 186']['areas'] == ['LA','RP'] and rows['THS 239']['areas'] == ['CP','RP']
assert rows['THS 173']['sections_2026_27'][0] == {'term':'Winter','section':'J','times':'MWF 9:20-10:30'}
assert 'Spring (May)' in rows['THS 111']['later_years_estimate'] and rows['CLA 226']['catalogue_conflict'] == ['PP','RP'] and rows['THS 225']['restrictions'] == ['May be repeated for credit with permission of the instructor.']
assert rows['ANTH 316']['assumed'] and rows['ANTH 316']['prerequisites'] == 'Anth 162 or a Soc gateway course'
assert core_lookup(course='ths 173')['courses'] == rp['courses'] and core_lookup(course='THS 173')['areas'] == ['RP']
assert core_lookup('Religious Perspectives')['courses'] == rp['courses']
for area in ['QL','W1','WL']:
    result = core_lookup(area); expected_codes = {c for c,v in core.items() if area in v['areas']}
    assert expected_codes and {c['code'] for c in result['courses']} == expected_codes
    if area == 'WL': assert 'Not open to students with prior credit in SPA 227 or 228.' in next(c['restrictions'] for c in result['courses'] if c['code']=='SPA 219')
assert core_lookup('Writing')['areas'] == ['W1','W2'] and core_lookup(CORE_NAMES['SM'])['areas'] == ['SM','SL']
assert all(k in core_lookup('XX')['error'] for k in CORE_NAMES)
assert 'ECO 999' not in cat and 'not in the 2026-27 catalogue' in core_lookup(course='ECO 999')['error']
assert 'ECO 221' in cat and not core.get('ECO 221',{}).get('areas') and 'ECO 113' in core_lookup(course='ECO 221')['error']
for args in [(None,None),('RP','THS 173'),('',None)]: assert 'one Core area (such as RP) or one course' in core_lookup(*args)['error']
print('PASS Core lookup: RP 20/9, course and area aliases, QL/W1/WL, clock times, prerequisites and actionable errors')
# The live server function is not given the files vercel.json excludes; a lookup that reads one fails for every request
# (Dec 16 2026: course_info read catalogue-2026-27.md and took the whole /api/requirements down). Import it without them.
import os, subprocess, shutil, tempfile, fnmatch
ex = json.load(open('vercel.json'))['functions']['api/requirements.py']['excludeFiles'].strip('{}').split(',')
with tempfile.TemporaryDirectory() as tmp:
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules')]
        for f in files:
            rel = os.path.relpath(os.path.join(root, f))
            if not any(fnmatch.fnmatch(rel, pat) for pat in ex):
                os.makedirs(os.path.join(tmp, os.path.dirname(rel)), exist_ok=True); shutil.copy(rel, os.path.join(tmp, rel))
    out = subprocess.run([sys.executable, '-c', 'import sys; sys.path.insert(0, "api"); import requirements as r; assert r.course_facts("ECO 213")["courses"][0]["description"]; assert r.core_lookup("RP")["courses"]'], cwd=tmp, capture_output=True, text=True)
    assert out.returncode == 0, 'requirements.py needs a file the live server does not get: ' + out.stderr[-400:]
print('PASS requirements lookup runs with only the files the live server gets')
