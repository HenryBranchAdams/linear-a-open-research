"""Inspect a list. No order hint overwrites source data. Usage: python order.py KH11"""
import json,sys
from pathlib import Path
p=Path(__file__).resolve().parent
m=json.loads((p.parent/'analysis/phrases.json').read_text())
o=sys.argv[1]
with (p/'annotated.jsonl').open()as f:
 v=next((t for t in map(json.loads,f)if t['id']==o),None)
if not v:sys.exit('Unknown indexed ID')
a,b='𐘝','𐙍'
runs=m['runs'];out=[]
for s in runs:
 if s['id']!=o:continue
 w=[x[0]for x in s['rows']]
 if not (a in w or b in w):continue
 train={k['obj']for k in runs if k['obj']!=s['obj']and any(t[0]==a and u[0]==b for t,u in zip(k['rows'],k['rows'][1:]))}
 both=a in w and b in w
 out.append(dict(index_positions=[x[2]for x in s['rows']],labels=[m['aliases'].get(g)for g in w],training_other_objects=sorted(train),order_if_both='AB030 immediately before AB131',observed=(w.index(b)==w.index(a)+1)if both else None))
print(json.dumps(dict(id=o,source=v['source'],notes=v['override_notes'],runs=out,warning='Conditional order only. No inference that both occur. Editorial tokenization. See analysis/ORDER.md.'),ensure_ascii=False,indent=1))
