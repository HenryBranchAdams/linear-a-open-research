"""P22. Lower bound on the number of additive signs for the lost quantity on HT 123b.
Use only one whole unit, a single fraction, 1 plus a fraction or two fractions. No extra syllabogram.
"""
from fractions import Fraction as Q
import json,collections
from itertools import combinations_with_replacement,product
from pathlib import Path
d=list(map(Q,json.loads(Path(__file__).with_name('robust.json').read_bytes())['grid']))
j,e,f=Q(1,2),Q(1,4),Q(1,8)
grid=sorted(set(d+[j,e,f]))
def test(domain,a,l):
 z=Q(11,8)-a-l
 # one or two fractions counted as one sign each. Repeated values allowed. Flag overflow at interpretation.
 pairs=[list(map(str,t))for n in [1,2]for t in combinations_with_replacement(domain+[Q(1)],n)if sum(t)==z]
 return dict(a=str(a),l=str(l),z=str(z),fits=pairs)
fixed=sorted(set([j,e,f]+[Q(1,v)for v in [5,6,10,20,30,40,60,24]]))
out={}
for h in [Q(1,7),Q(1,9)]:
 out[str(h)]=test(sorted(fixed+[h]),Q(1,24),Q(1,20))
out['Schrijver']=test(grid,Q(1,12),Q(1,24))
out['C045_enlarged']=test(grid,Q(1,24),Q(1,20))
clean=[(a,l) for a,l in product(grid,repeat=2) if a<j and l<f and len({a,l,j,e,f})==5]
routes=collections.Counter();singles=[];e_only=[];all_fits=[]
for a,l in clean:
 r=test(grid,a,l)
 if r['fits']:all_fits.append(r)
 for t in r['fits']:
  if len(t)==1:singles.append([str(a),str(l),*t]);routes['one']+=1
  elif '1' in t:
   routes['one_plus_fraction']+=1
   if '1/4' in t:e_only.append([str(a),str(l)])
  elif sum(map(Q,t))<1:routes['two_proper_subunit']+=1
  else:routes['two_overflow']+=1
out.update(trials=len(clean),any_fit=len(all_fits),routes=routes,singles=singles,E_solutions=e_only,full=all_fits)
print(json.dumps(out,indent=1))
