import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
d=json.loads((root/'data/catalog.json').read_text(encoding='utf-8'))
for key in ['devices','stages','methods','cases','profiles','chapters']:
    assert len({x['id'] for x in d[key]})==len(d[key]),key
D={x['id'] for x in d['devices']}; S={x['id'] for x in d['stages']}; M={x['id']:x for x in d['methods']}
for m in M.values():
    assert set(m['devices'])<=D and set(m['stages'])<=S,m['id']
for r in d['relations']:
    assert r['from_'] in D and r['to'] in D and r['from_']!=r['to'],r
assert len({(r['kind'],r['from_'],r['to'],r['label']) for r in d['relations']})==len(d['relations'])
for p in d['profiles']: assert set(p['devices'])<=D
for t in d['cases']:
    assert t['method'] in M and t['device'] in M[t['method']]['devices'] and t['stage'] in M[t['method']]['stages'],t['id']
power={(r['from_'],r['to']):r for r in d['relations'] if r['kind']=='power'}
pv=['PV-MOD','PV-INV','PV-LV','PV-TX','MV-FDR','MV-BUS','HV-TX','GRID']
bess=['BAT','PCS','B-LV','B-TX','MV-BUS']
assert all((a,b) in power for a,b in zip(pv,pv[1:]))
assert all(power[a,b]['direction']=='双向' for a,b in zip(bess,bess[1:]))
assert ('PV-INV','BAT') not in power and ('PV-INV','PCS') not in power
assert {r['kind'] for r in d['relations']}=={'power','network','control','feedback','safety','aux'}
raw=(root/'data/catalog.js').read_text(encoding='utf-8').strip()
assert json.loads(raw.removeprefix('window.CATALOG = ').removesuffix(';'))==d
print('PASS: 主键、引用、阶段/设备适用性、六类关系、能量路径、JSON同步')
print({k:len(v) for k,v in d.items() if isinstance(v,list)})
