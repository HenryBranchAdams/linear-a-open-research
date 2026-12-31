"""P44. Conditional support under fixed E=1/4, D=1/6. Vary counts and list boundaries."""
import json,runpy,itertools
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
p=Path(__file__).resolve().parent
r=next((a for a in p.parents if (a/'corpus/discovery_snapshot.json').exists()),Path('recovered/Linear_A_Research_Current'))
scr=runpy.run_path(str(r/'iterations/045/fractions/fraction_constraint_audit.py'))
rates=json.loads((p/'kh_rates.json').read_text())['1/4']['cases']
def valid(z,n):return int(z) if z.denominator==1 and 0<=z<=n else None
def index(k,l,n,t):return (t-n*l)/(k-l)
def exact(k,l,n,t):return valid(index(k,l,n,t),n)
def screen(k,l,b):
 a=F(1,8)-l
 vals=dict(J=F(1,2),E=F(1,4),F=F(1,8),D=F(1,6),H=a+F(1,4),A=a,K=k,L2=l,L3=2*l/3,L4=l/2,L6=l/3,B=b)
 return [x for x in scr['violations'](vals,True) if x['constraint']!='L_series']
def parts(weights,target):
 return [g for i in range(len(weights)+1)for g in itertools.combinations(weights,i)if sum(g)==target]
out={}
for name,case in rates.items():
 results=[];hist=Counter();patterns=Counter()
 for K,L,B,alloc,_ in case['rates']:
  k,l,b=map(F,(K,L,B))
  samples={'11a':(11,F(1,3)),'11b':(11,F(1,2)),'HT89':(87,F(11,4)),'HT100':(97,F(21,4)),'HT100_99':(99,F(21,4)),'HT27':(355,F(39,4)+b),'HT27_335':(335,F(39,4)+b)}
  samples.update({'HT94_'+str(n):(n,F(5)) for n in (88,89,90,99,100,110,111)})
  q={z:exact(k,l,n,t)for z,(n,t)in samples.items()}
  labels=['HT89','HT100','HT27'];both=['11a','11b']
  for subset in itertools.chain.from_iterable(itertools.combinations(both+labels,z)for z in range(1,6)):
   if all(q[t]!=None for t in subset):hist['+'.join(subset)]+=1
  if all(q[t]!=None for t in labels+both):
   for t in ('HT94_88','HT94_89','HT94_100','HT94_110','HT94_111'):
    if q[t]!=None:hist['full+'+t]+=1
   if not screen(k,l,b):hist['full+screen']+=1
  if all(q[t]!=None for t in labels):patterns[str(k)+','+str(l)]+=1
  if all(q[t]!=None for t in labels)or all(q[t]!=None for t in both):
   results.append(dict(k=k,l=l,b=b,composition=alloc,high=q,screen_fail=screen(k,l,b),
    ht89_whole=parts([23,22,24,13,5],q['HT89']),
    ht100_whole=parts([58,6,12,5,16],q['HT100']),ht100_all=parts([58,6,12,2,5,16],q['HT100_99']),
    ht27_listed_only=parts([90,50,51,20,43,21,5,42],q['HT27'])))
 out[name]=dict(n=len(case['rates']),filters=dict(hist),pattern_counts=patterns,results=results)
print(json.dumps(out,indent=1,default=str))
