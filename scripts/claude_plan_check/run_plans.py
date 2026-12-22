"""Run HCplanner once for every program and track (2026-27) and save what it plans.

Majors run alone; a minor or the certificate runs on top of Economics BA
(History BA where the minor may not go with Economics), as tests/check_catalogue.py does.
Courses listed as 'Additional courses required for this program' (preparation, e.g. LAT 115-116
before LAT 217) are reported apart and not counted in the program's units.
A course taken more than once (THR 051) adds its repeat units (the plan's extra_units).
Output: results/claude-plan-check/plans.json (one row per program and track).
Written by Claude for the 120-program plan check (to-do row CARDS, step c).
"""
import json, os, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
D = ROOT/'data/2026-27'
files = {p.stem: p for folder in ['majors-auto', 'majors', 'minors', 'certificates'] for p in sorted((D/folder).glob('*.json'))}
majors = {p['id']: p for p in json.loads((D/'requirements-map.json').read_text())['majors']}
rows = []
base_extra = {}  # repeat units (a course taken twice) the base major adds by itself
with tempfile.TemporaryDirectory() as tmp:
    for pid, path in files.items():
        spec = json.loads(path.read_text())
        major = pid in majors
        tracks = list((spec.get('tracks') or {}).keys()) or [None]
        for track in tracks:
            out = Path(tmp)/'plan.json'
            base = path if major else files['history-ba' if 'economics-ba' in spec.get('not_with_majors', []) else 'economics-ba']
            cmd = [sys.executable, 'engine/optimize.py', str(base), '--math=calc', '--no-schedule', f'--plan-json={out}']
            if track: cmd.append('--track='+track)
            if not major: cmd.append(('--certificate=' if 'certificate' in pid else '--minor=')+str(path))
            r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, env={**os.environ, 'PYTHONHASHSEED': '0'}, timeout=180)
            row = {'id': pid, 'track': track, 'kind': 'major' if major else 'certificate' if 'certificate' in pid else 'minor'}
            if r.returncode or not out.exists():
                row['error'] = (r.stderr or r.stdout)[-600:]
            else:
                plan = json.loads(out.read_text()); out.unlink()
                if major and track is None: base_extra[pid] = plan.get('extra_units', 0)
                prog = plan['programs'][0 if major else -1]
                prep = [c for g in prog['groups'] if g['label'] == 'Additional courses required for this program' for c in g['courses']]
                courses = [c for g in prog['groups'] if g['label'] != 'Additional courses required for this program' for c in g['courses']]
                extra = plan.get('extra_units', 0) - (0 if major else base_extra[base.stem])
                row.update(base=None if major else base.stem,
                           groups=[{'label': g['label'], 'need': g['need'], 'courses': g['courses']} for g in prog['groups']],
                           program_units=round(sum(plan['course_units'][c] for c in set(courses)) + extra, 2),
                           preparation_courses=prep,
                           course_units={c: plan['course_units'][c] for c in courses},
                           core_groups={g['area']: g['courses'] for g in plan['core_groups']},
                           units_used=plan['units_used'], free_units=round(35 - plan['units_used'], 2),
                           all_course_units=plan['course_units'], extra_units=plan.get('extra_units', 0),
                           notes=[l for l in r.stdout.splitlines() if l.strip()][-40:])
            rows.append(row); print(pid, track or '', 'ERROR' if 'error' in row else row['program_units'], flush=True)
dest = ROOT/'results/claude-plan-check'; dest.mkdir(parents=True, exist_ok=True)
(dest/'plans.json').write_text(json.dumps(rows, indent=1)+'\n')
print(len(rows), 'runs,', sum('error' in r for r in rows), 'errors')
