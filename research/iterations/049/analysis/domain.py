from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import runpy, json
r=next((a for a in Path(__file__).resolve().parents if (a/'corpus/discovery_snapshot.json').exists()),Path('recovered/Linear_A_Research_Current'))
m=runpy.run_path(str(r/'iterations/045/fractions/fraction_constraint_audit.py'))
d=m['DOMAIN'];fixed=m['FIXED']
out=[]
for rel in ('plus','minus'):
 for a,l in product(d,d):
  if not (a<Q(1,2) and l<fixed['F'] and a+(1 if rel=='plus'else -1)*l==Q(1,8)):continue
  ls={'L'+str(i):2*l/i for i in (2,3,4,6)}
  record=dict(relation=rel,A=str(a),L2=str(l),original_parent=l==Q(1,20),in_grid=all(v in d or v in fixed.values() for v in ls.values()),surviving_D_by_H={})
  for h in d:
   if not fixed['K']<h<fixed['J']:continue
   for b in d:
    if 4*b>=1:continue
    vals={**fixed,**ls,'A':a,'H':h,'D':b}
    fails=[s for s in m['violations'](vals,True) if s['constraint']!='L_series']
    if not fails:record['surviving_D_by_H'].setdefault(str(h),[]).append(str(b))
  record['EJ_with_A']=record['surviving_D_by_H'].get(str(a+Q(1,4)),[])
  record['E_only_with_A']=record['surviving_D_by_H'].get(str(a-Q(1,4)),[])
  out.append(record)
print(json.dumps(out,indent=1))
