"""Requirement headings stay readable; source-backed complete 48-character names are allowed."""
import ast, json, re
from pathlib import Path
node = next(n for n in ast.parse(Path('scripts/build-majors.py').read_text()).body if isinstance(n, ast.FunctionDef) and n.name == 'label_of')
ctx = {'re': re}; exec(compile(ast.Module(body=[node], type_ignores=[]), '<label_of>', 'exec'), ctx); label_of = ctx['label_of']
assert label_of('Capstone Seminar (remark: not a thesis): KIP 463.') == 'Capstone Seminar'
assert label_of(' Electives (choose 4) (remark): courses. ') == 'Electives (choose 4)'
assert label_of('Options (any 2): courses.') == 'Options (any 2)'
assert label_of('word '*17 + 'unbrokenword '*4) == ('word '*17).strip() + '…'
complete48 = {('geology-bs', '66'), ('education-secondary-ba', '63'), ('education-studies-ba', '60'), ('geology-ba', '67'), ('chemistry-ba', '67')}
ellipses = {'Two 300-level courses in Greek and/or Latin. The catalogue prints no list of specific courses for this requirement.'}
checked = 0
for folder in ['majors-auto', 'majors', 'minors', 'certificates']:
    for path in Path('data/2026-27', folder).glob('*.json'):
        data = json.loads(path.read_text())
        for track, slots in [('top level', data.get('slots', []))] + list((data.get('tracks') or {}).items()):
            for slot in slots:
                if 'label' not in slot: continue
                label = slot['label']; where = f'{path}:{track}:{slot["id"]}: {label}'
                stack = []
                for c in label:
                    if c in '([{': stack.append(c)
                    elif c in ')]}': assert stack and stack.pop() == dict(zip(')]}', '([{'))[c], where
                assert not stack, where
                assert '…' not in label or label in {label_of(s) for s in ellipses}, where
                assert folder != 'majors-auto' or len(label) != 48 or (track == 'top level' and (path.stem, slot['id']) in complete48), where
                checked += 1
print(f'PASS {checked} slot labels: balanced brackets, whole-word ellipses and complete names')
