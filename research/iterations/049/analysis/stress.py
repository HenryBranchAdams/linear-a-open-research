"""P45. Re-optimize over all KH fits on each possible digit or assignment, fit *303 only."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict,Counter
import json,itertools as it
p=Path(__file__).resolve().parent
cases=json.loads((p/'kh_rates.json').read_text())['1/4']['cases']
patterns={n:[tuple(map(F,t[:3]))for t in case['rates']]for n,case in cases.items()}
def big(n,q,k,l):
 a=(q-n*l)/(k-l)
 return int(a)if a.denominator==1 and 0<=a<=n else None
def choices(t):
 return set(sum(v)for r in range(len(t)+1)for v in it.combinations(t,r))
subs=choices([23,22,24,13,5]);sub100=choices([58,6,12,5,16])
def amounts(b):return [F(11,4),F(21,4),F(39,4)+b]
counts=(87,97,355)
def one(n,bank):
 ids=list(it.permutations(range(3)));perm=[0]*6
 digit=Counter();other=[Counter()for i in range(3)];whole=[];two=[]
 for k,l,b in bank:
  q=amounts(b)
  for i,z in enumerate(ids):
   if all(big(h,q[v],k,l)!=None for h,v in zip(counts,z)):perm[i]+=1
  allowed=[[h for h in range(c-c%10,c-c%10+10)if big(h,v,k,l)!=None]for c,v in zip(counts,q)]
  digit.update(it.product(*allowed))
  for i in range(3):
   if not all(big(h,v,k,l)!=None for j,(h,v)in enumerate(zip(counts,q))if j!=i):continue
   for j in range(-5,6):
    if big(counts[i],q[i]+j,k,l)!=None:other[i][j]+=1
  high=[big(h,v,k,l)for h,v in zip(counts,q)]
  if None not in high and high[0]in subs:
   whole.append([k,l,b,high])
   if high[1]in sub100:two.append([k,l,b,high])
 return dict(systems=len(bank),assignment_fits=perm,units_digit_1000=len(digit),actual_count=digit[counts],same_or_more=sum(v>=digit[counts] for v in digit.values())if digit[counts]else 1000,
  digits_sorted=sorted(['-'.join(map(str,x)) for x in digit.keys()]),perturbations=[sorted(d.items())for d in other],ht89_whole=whole,both_whole=two)
res={n:one(n,bank)for n,bank in patterns.items()}
pool=set(it.chain.from_iterable(patterns.values()));res['union']=one(0,pool)
k,l=F(1,18),F(1,36)
res['joint']=one(0,[z for z in pool if z[:2]==(k,l)])
res['NI_sensitivity']={n:{str(v):big(n,v,k,l) for v in amts}for n,amts in [(87,[F(9,4),F(5,2)]),(97,[F(7,3)]),(11,[F(1,3),F(1,6)]),(355,[10+F(i,36)for i in range(4,9)])]}
res['fixed_grid']=dict(ht89_allowed_high=sorted(subs),ht89_exact_whole_amounts=sorted((F(87+i,36) for i in subs)),attested=F(11,4),ht100_97_whole=sorted(sub100))
print(json.dumps(res,indent=1,default=str))
