"""Do not fix the lost sign. Start from the independent grid survey of possible one/two graph fills."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import runpy, json
r=next((a for a in Path(__file__).resolve().parents if (a/'corpus/discovery_snapshot.json').exists()),Path('recovered/Linear_A_Research_Current'))
m=runpy.run_path(str(r/'iterations/045/fractions/fraction_constraint_audit.py'))
d=m['DOMAIN'];fixed=m['FIXED']
opt=json.loads(Path(__file__).with_name('restoration.json').read_bytes())['full']
out=[]
for ej,tail in product((True,False),['A','double','free']):
 rows=[]
 for t in opt:
  a,l=Q(t['a']),Q(t['l'])
  ls={'L'+str(i):2*l/i for i in (2,3,4,6)}
  for h in d:
   term=h+(Q(-1,4) if ej else Q(1,4))
   if not 0<h<fixed['J'] or not 0<term<1:continue
   if tail!='free' and term!=(1 if tail=='A' else 2)*a:continue
   if tail=='free' and not fixed['K']<h:continue
   for fit in t['fits']:
    row=dict(A=t['a'],L2=t['l'],H=str(h),t=str(term),fill=fit,overflow='1' not in fit and sum(map(Q,fit))>=1,valid_D=[])
    has=all(v in d or v in fixed.values() for v in ls.values())
    if has and l<fixed['K']<h:
     for b in d:
      if 4*b>=1: continue
      vals={**fixed,**ls,'A':a,'H':h,'D':b}
      if any(Q(y)!=1 and Q(y) not in vals.values() for y in fit):continue
      if not any(v['constraint']!='L_series' for v in m['violations'](vals,True)):row['valid_D'].append(str(b))
    rows.append(row)
 out.append(dict(ej=ej,tail=tail,precheck=len(rows),usable=sum(bool(x['valid_D'])for x in rows),variants=rows))
print(json.dumps(out,indent=1))
