"""Display metadata and note classification, without importing or changing the planner."""
import ast, re
from pathlib import Path
source = Path('engine/optimize.py').read_text()
tree = ast.parse(source)
names = {'_H', '_KIND', '_OFFER_SUBGROUPS'}
assignments = [n for n in tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in names for t in n.targets)]
functions = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name in {'requirement_need', '_label'}]
ctx = {'re': re}
exec(compile(ast.Module(body=assignments+functions, type_ignores=[]), '<display metadata>', 'exec'), ctx)
assert ctx['_H'] == ['What to do, and by when', 'Risks to your degree, time and money', 'When courses are offered', 'How this plan reads the rules']
kinds = ctx['_KIND']
keys = next(n.value.keys for n in assignments if any(t.id == '_KIND' for t in n.targets))
assert len(keys) == len(kinds), 'a note key appears more than once'
assert all(group in range(4) for group, label in kinds.values()), 'note outside four groups'
assert list(kinds)[0] == 'NEXT REGISTRATION'
assert kinds['TERM-LIMITED'][0] == kinds['EVERY TERM'][0] == 2
assert kinds['TOTAL PLANNED UNITS'][0] == 3
need = ctx['requirement_need']
assert need({'type':'all','courses':['ECO 113','ECO 114']}) == '2 courses'
assert need({'type':'choose','n':4,'department':'ECO'}) == '4 courses from ECO'
assert need({'type':'choose','n':1,'only_level':300}) == '1 course at the 300-level'
assert need({'type':'choose_group','groups':[[['A'],['B']],[['C'],['D']]]}) == '2 courses'
assert need({'type':'choose_group','groups':[[['A']],[['B'],['C']]]}) is None
assert need({'type':'choose_group','groups':[]}) is None
assert 'UNMAPPED NOTE:' in source and 'else _H[3]' in source, 'unmapped notes must be named and retained in group 4'
print('PASS four note groups, unique keys, offering subgroups and requirement sizes from data')
