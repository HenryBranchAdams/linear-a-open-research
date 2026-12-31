"""P41-42. Critical transcription in ELEVEN.md. Exact alternatives and compatibility.
Do not read any result as identifying a recipient, rate of exchange or physical unit.
"""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from collections import Counter
import json,runpy
p=Path(__file__).resolve().parent
root=next((a for a in p.parents if (a/'corpus/discovery_snapshot.json').exists()),Path('recovered/Linear_A_Research_Current'))
screen=runpy.run_path(str(root/'iterations/045/fractions/fraction_constraint_audit.py'))
rates=json.loads((p/'kh_rates.json').read_text())
J=Q(1,2)
def pooled(h,t=Q(0)):return (J*(3+h)-5*t)/(9-2*h)
def same(t=Q(0)):return (J+t)/3
def joint(h):
 d=(8+h)/(48-4*h);t=3*d-J
 assert d==same(t)==pooled(h,t)
 return dict(d=d,t=t)
def test(d,h,t=Q(0)):
 x,y=2*d+J,3*d+t
 assert (x*(3+h)==5*y)==(pooled(h,t)==d)
 assert (4*d==J+d+t)==(same(t)==d)
 return dict(D=d,H=h,t=t,totals=[4*d,J+d+t],equal_weight_total=(4*d==J+d+t),relative_fig_weight=(J-2*d)/(d-t)if d!=t else None,pooled=[x,y],pooled_vs_first=[x/5,y/(3+h)],ratio_defect=x*(3+h)-5*y,ratio_works=pooled(h,t)==d,KH11_required_B=8*d/11,eleven_rate=(2*d)/11)
def ok(k,l,b,d,h,a,e):
 v=dict(J=J,E=e,F=e/2,A=a,H=h,D=d,K=k,L2=l,L3=2*l/3,L4=l/2,L6=l/3,B=b)
 return [x['constraint']for x in screen['violations'](v,True)if x['constraint']!='L_series']
def second(l):
 # P26, D + H = 9/16 - L. 4H^2 - (19+4u)H + (18u-3)=0.
 u=Q(9,16)-l;disc=(19+4*u)**2-16*(18*u-3)
 if disc<0:return []
 sq=Q(isqrt(disc.numerator),isqrt(disc.denominator))
 if sq*sq!=disc:return []
 roots=[(19+4*u+sgn*sq)/8 for sgn in (-1,1)]
 return [h for h in roots if Q(5,16)<=h<Q(3,8) and u-h==pooled(h) and u-h<Q(1,4)]
results={}
for E in rates:
 e=Q(E);cs=rates[E]['cases'];results[E]={}
 for n,g in cs.items():
  agg=Counter();samples={}
  for K,L,B,alloc,aux in g['rates']:
   k,l,b=map(Q,(K,L,B))
   def count(key,d,h,a):
    assert d>0
    filters={'all':True,'SU':k==2*l,'K3:2':2*k==3*l,'D=1/5':d==Q(1,5),'D=1/6':d==Q(1,6),'KH306':11*b==8*d,'S2014':(k,l,b)==(Q(1,16),Q(1,24),Q(1,6)),'C2021KH':(k,l,b)==(Q(1,10),Q(1,20),Q(1,5))}
    for tag,admit in filters.items():
     if not admit:continue
     for strict in (False,True):
      if strict and ok(k,l,b,d,h,a,e):continue
      field=key+'_'+tag+('_screened'if strict else '')
      agg[field]+=1;samples.setdefault(field,[k,l,b,d,h,a,alloc])
   if e==Q(1,4):
    a=Q(1,8)-l;h=Q(1,4)+a
    count('pooled',pooled(h),h,a);count('split',Q(1,6),h,a)
   else:
    a=Q(7,16);h=Q(5,16);d=Q(1,4)-l
    count('exact_6',d,h,a)
    if d==pooled(h):count('pooled',d,h,a)
    if d==Q(1,6):count('split',d,h,a)
    for h in second(l):count('pooled_at_least_6',pooled(h),h,h+Q(1,8))
  results[E][n]=dict(counts=agg,examples=samples)
d=Q(1,5);h=Q(1,3)
samples={str(q):dict(bare=test(q,h),common_t=joint(h),pooled_D=pooled(h))for q in [Q(1,6),Q(1,5),Q(1,8)]}
sweep=[]
for n in [88,89,99,100,110,111]:
 for z in [Q(1,6),Q(1,5)]:
  for f in [Q(1,16),Q(1,3),Q(5,16)]:
   w=(J-2*z)/z
   intervals={'first':(Q(5,n),(3+f)/n),'second':(2*z/11,2*z/11),'third':(J/11,z/11)}
   val=[u+w*v for u,v in intervals.values()]
   assert val[1]==val[2]
   if n<=110:assert intervals['first'][0]>=intervals['third'][0]and intervals['first'][1]>intervals['third'][1]
   sweep.append(dict(n=n,D=z,H=f,weights=[1,w],per_head=intervals,weighted=val,implied_equal_n=11*(5+w*(3+f))/(J+w*z)))
other={}
for n in range(1,12):
 premium=Q(18,n)-1
 assert n*(1+premium)==18
 other[n]=dict(extra=premium,total_eligible=100+n,printed_total=110,delta=n-10)
eq=pooled(Q(5,16));ell=Q(1,4)-eq
assert eq==Q(53,268) and ell==Q(7,134) and 10*ell>J
# All exact near group leads in discovery. No inferred meaning, no index repair silently injected.
occ=[]
for row in map(json.loads,(p.parent/'reader/annotated.jsonl').open()):
 w=[v for v in row['tokens']if v[1]!='\n']
 for i,t in enumerate(w):
  if '𐙚'in t[1]:
   occ.append([row['id'],t[0],[[u[1],u[2]]for u in w[i:i+7]]])
print(json.dumps(dict(pooled_or_split=results,examples=samples,rate_choices=other,sweep=sweep,critical_6=[eq,ell],all_306=occ),ensure_ascii=False,default=str,indent=1))
