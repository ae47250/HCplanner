import re, glob, json
def parse_req(seg):
    seg = seg.strip()
    if not seg: return None
    m = re.match(r'^(ALL|CH([\d.]+)(u?)):(.*)$', seg)
    if not m: return None
    body = m.group(4); exc = re.findall(r'-\[(.*?)\]$', body); body = re.sub(r'-\[.*?\]$', '', body)
    frm = re.findall(r'\{(.*?)\}', body); body = re.sub(r'\{.*?\}', '', body)
    courses = [c.strip() for c in body.split(',') if c.strip()]
    r = {'type': 'all' if m.group(1) == 'ALL' else 'choose', 'courses': courses}
    if m.group(2): r['count'] = float(m.group(2)); r['unit'] = 'units' if m.group(3) else 'courses'
    if frm: r['from'] = frm[0]
    if exc: r['except'] = [x.strip() for x in exc[0].split(',')]
    return r
out = []
for f in sorted(glob.glob('/tmp/indep/gpt/r*.txt')):
    for line in open(f):
        if not line.startswith('@@'): continue
        parts = [x.strip() for x in line.rstrip('\n').split('|')]
        _, kind, prog, deg, parent, page, reqs, cogs, total = (parts + [''] * 9)[:9]
        out.append({'program': prog, 'kind': kind, 'degree': deg or None, 'parent': parent or None, 'page': int(page) if page.isdigit() else page,
            'requirements': [r for r in map(parse_req, reqs.split(' ; ')) if r], 'cognates': [r for r in map(parse_req, cogs.split(' ; ')) if r],
            'total_stated': total, 'quote': ''})
json.dump(out, open('/tmp/indep/gpt/p_all.json', 'w'), indent=0)
print(len(out), 'GPT programs parsed')
