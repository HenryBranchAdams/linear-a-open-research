"""P34. Permute amounts on counted entries. Exact including tied permutations."""
import json, itertools as it
from fractions import Fraction as Q
from collections import Counter
from pathlib import Path
base=Path(__file__).resolve().parent
data=json.loads((base/'transfer_kh.json').read_text())['intact_index_prefixes']
def eligible(x):
 d,i,sign,n,sub,tail,*_=x
 return (d,sign,n,sub,tail)
units={'𐝆':Q(1,2),'𐝁':Q(1,5),'𐝇𐝉':Q(3,20),'𐝇':Q(1,10)}
strict=[eligible(x)for x in data if x[5] in units]
assert len(strict)==5 and [x[2] for x in strict]==[1,10,4,3,4]
def scores(table):
 n=len(table); index=tuple(range(n))
 # For arbitrary equal ratios, occurrences of same numerator need same count.
 # Without J pick a positive sufficiently small scale, otherwise J fixes it.
 def flex(vals,m):
  tails={}
  for i in m:
   t=vals[i]; c=table[i][2]
   if t in tails and tails[t]!=c:return False
   tails[t]=c
  rate=Q(1,2*tails['𐝆']) if '𐝆' in tails else Q(1,1000)
  amounts={t:c*rate for t,c in tails.items()}
  for t in ('𐝁','𐝇𐝉'):
   if amounts.get(t,0)>=Q(1,4):return False
  if '𐝇' in amounts:
   if amounts['𐝇']>=Q(1,8):return False
   if '𐝇𐝉' in amounts and not amounts['𐝇']<amounts['𐝇𐝉']<2*amounts['𐝇']:return False
  return True
 def assess(p):
  tails=[table[j][4]for j in p]
  q=[units[t]/table[i][2]for i,t in enumerate(tails)]
  f=next(k for k in range(n,0,-1) if any(flex(tails,m) for m in it.combinations(index,k)))
  return (q.count(Q(1,20)),max(Counter(q).values()),f,sum(z==Q(1,20) for i,z in enumerate(q)if table[i][1]!='*334'))
 r={'records':table,'observed':assess(index),'fields':['1/20','best_equal','best_equal_with_free_values','1/20_excluding_334']}
 for name,attr in [('unrestricted',None),('within_document',0),('within_subtype',3)]:
  scores=[assess(p)for p in it.permutations(index)if attr==None or all(table[i][attr]==table[j][attr]for i,j in enumerate(p))]
  r[name]=dict(N=len(scores),at_least_observed=[sum(s[k]>=v for s in scores)for k,v in enumerate(r['observed'])],distribution=[dict(sorted(Counter(v).items()))for v in zip(*scores)])
 return r
print(json.dumps({'clean_index':scores(strict),'if_KH14_tail_ends_at_K':scores(strict+[('KH14','*336',2,'CYP','𐝇')])},indent=1,ensure_ascii=False))
