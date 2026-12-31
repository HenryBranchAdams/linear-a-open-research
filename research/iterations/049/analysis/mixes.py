"""P43. Can the same two sizes account for 11? Uses candidate rates from kh_rates.json."""
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import json,itertools
p=Path(__file__).resolve().parent
cases=json.loads((p/'kh_rates.json').read_text())
def high(x,t,k,l):return (t-x*l)/(k-l)
def valid(x,h):return h.denominator==1 and 0<=h<=x
out={}
for e,o in cases.items():
 for n,cs in o['cases'].items():
  for model in (['split','pooled','free'] if e=='1/4' else ['gap']):
   hist=Counter();save=[]
   for k,l,b,alloc,_ in cs['rates']:
    k,l,b=map(F,(k,l,b));h=F(3,8)-l
    J=F(1,2)
    ds={'split':[F(1,6)],'pooled':[(3+h)/(18-4*h)],'gap':[F(1,4)-l],'free':sorted(set((11*l+i*(k-l))/2 for i in range(12) if 11*l+i*(k-l)<J))}[model]
    q=high(4,b,k,l);assert valid(4,q)
    seen=set()
    for d in ds:
     u=high(11,2*d,k,l);v=high(11,J,k,l);w=high(11,2*d+J,k,l)
     if 11*b==8*d:
      assert 4*u==11*q
      if valid(11,u):assert (q,u)in [(0,0),(4,11)]
     tags={'same_average':11*b==8*d,'first':valid(11,u),'second':valid(11,v),'pooled11':valid(11,w),'both':valid(11,u)and valid(11,v),'same_mix':valid(11,u) and 11*b==8*d,'same_both':valid(11,u)and valid(11,v)and 11*b==8*d}
     if any(tags.values()):
      ts=[t for t,hit in tags.items() if hit]
      if k==2*l:ts+=['SU_'+t for t in ts]
      seen.update(ts);save.append([k,l,b,d,alloc,q,u,v,w,ts])
    hist.update(sorted(seen))
   out[e+'_'+n+'_'+model]=dict(counts=hist,witnesses=save)
print(json.dumps(out,default=str,separators=(',',':')))
