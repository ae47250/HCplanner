import json,sys
sys.path.insert(0,'/tmp/indep/cmp')
c={ (o.get('ours'),o.get('track')):o for o in json.load(open('/tmp/indep/cmp/claude_vs_ours.json')) if o.get('ours')}
g=[o for o in json.load(open('/tmp/indep/cmp/gpt_vs_ours.json'))]
agree=0; rows=[]
for o in g:
    if not o.get('ours'): rows.append(f"[GPT {o.get('status')}] {o['kind']} {o['reader']} p{o.get('page')}"); continue
    k=(o['ours'],o.get('track')); co=c.get(k)
    go_r=set(o['only_reader']); go_o=set(o['only_ours'])
    if not co: rows.append(f"[no Claude copy] {k}"); continue
    co_r=set(co['only_reader']); co_o=set(co['only_ours'])
    both_r=go_r&co_r; both_o=go_o&co_o
    cnt = (abs(o['count_reader']-o['count_ours'])>0.01, abs(co['count_reader']-co['count_ours'])>0.01)
    if both_r or both_o or (go_r-co_r) or (co_r-go_r):
        rows.append(f"- {k[0]}{'/'+k[1] if k[1] else ''}: BOTH readers name, ours lacks: {sorted(both_r)} | ours names, both lack: {sorted(both_o)} | only GPT names: {sorted(go_r-co_r)} | only Claude names: {sorted(co_r-go_r)} | count diff GPT/Claude: {cnt}")
    else: agree+=1
print(len(g),'GPT programs;',agree,'with no named-course difference beyond what Claude also saw')
print('\n'.join(rows))
