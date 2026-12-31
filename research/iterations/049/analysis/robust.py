"""Exact symbolic screen for HT123b. C045 fraction domain reused as a deliberately permissive sensitivity grid."""
from pathlib import Path
from itertools import product
from fractions import Fraction as Q
from collections import Counter,defaultdict
import json,ast,math
root=next((a for a in Path(__file__).resolve().parents if (a/'corpus/discovery_snapshot.json').exists()),Path('recovered/Linear_A_Research_Current'))
src=ast.parse((root/'iterations/045/fractions/fraction_constraint_audit.py').read_text())
d=[Q(i)for t in ast.walk(src)if isinstance(t,ast.Constant)and isinstance(t.value,str)and t.value.startswith('5/6 2/3')for i in t.value.split()]
assert len(d)==36
# amounts in eighths, plus L2 to index 5, A to index 6
vec=[88,14,32,8,80,4,0,3]
std=(1,0,0,-1,1,0,0,0)
s=defaultdict(list)
for z in product((0,1,-1),repeat=8):
 gap=160-sum(a*b for a,b in zip(z,vec))
 if abs(gap)<5:s[(gap,z[5],z[6])].append(z)
def runs(dist):
 count=Counter(); examples={};ties=Counter(); positive=0;sol=Counter();obs=Counter();sample=defaultdict(list)
 for a,l in product(d,d):
  if a>=Q(1,2) or l>=Q(1,8):continue
  if dist and len({a,l,Q(1,2),Q(1,4),Q(1,8)})<5:continue
  hits=[]
  for (g,u,v),zs in s.items():
   if 8*(l*u+a*v)==g:
    hits+=zs
    if (u or v) and g>=0:ties[str((g,u,v))]+=1
  assert std in hits
  count[len(hits)]+=1
  positive+=sum(-1 not in z for z in hits)
  if len(hits)>1:examples.setdefault(str(len(hits)),[str(a),str(l),hits[:4]])
  for h in (Q(0),Q(1,7),Q(1,9),Q(1,3)):
   n=0
   for z in hits:
    ii=[i for i,q in enumerate(z)if not q]
    for vv in product((1,-1),repeat=len(ii)):
     y=sum(q*(Q(vec[i],8)+(l if i==5 else a if i==6 else 0))for q,i in zip(vv,ii))
     if y==5+h:
      sample[str(h)].append([str(a),str(l),z,ii,vv])
      n+=1
   if n:sol[str(h)]+=1;obs[str(h)]+=n
 return dict(assignments=sum(count.values()),histogram=count,positive=positive,extra_relations=ties,examples=examples,full_coverage_assignment_hits=sol,full_coverage_solution_counts=obs,illustrations=sample)
print(json.dumps(dict(grid=list(map(str,d)),permissive=runs(False),distinct=runs(True)),indent=1))
