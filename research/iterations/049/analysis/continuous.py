"""Exact 2-variable feasibility with open rectangular boundaries and no fixed numeric domain."""
from fractions import Fraction as Q
from itertools import product
import json
# use eighths as units, x=8*A, y=8*L2. Each item belongs to exactly one account or is omitted.
v=[88,14,32,8,80,4,0,3]
def feasible(lines):
 # each line p*x + q*y = r
 if any(p==q==0 and r!=0 for p,q,r in lines):return
 z=[(p,q,r)for p,q,r in lines if p or q]
 if not z:return ['any']
 a,b,c=z[0]
 if len(z)==2:
  d,e,f=z[1];det=a*e-b*d
  if det:
   x=(c*e-b*f)/det;y=(a*f-c*d)/det
   if 0<x<4 and 0<y<1:return ['point',str(x/8),str(y/8)]
   return
  if a*f!=d*c or b*f!=e*c:return
 if a<0 or (a==0 and b<0):a,b,c=-a,-b,-c
 if min(0,4*a)+min(0,b)<c<max(0,4*a)+max(0,b):return ['line',a,b,str(c/8)]
def eq(w,t):return w[6],w[5],Q(t)-sum(x*y for x,y in zip(w,v))
out={}
hits=[]
for w in product((0,1,-1),repeat=8):
 u=eq(w,160)
 if feasible([u]):hits.append([w,u])
for h in [Q(0),Q(1,7),Q(1,9),Q(1,3)]:
 res=[]
 for w,u in hits:
  ids=[i for i,x in enumerate(w)if x==0]
  for s in product((0,1,-1),repeat=len(ids)):
   t=[0]*8
   for i,q in zip(ids,s):t[i]=q
   z=feasible([u,eq(t,40+8*h)])
   if z:
    res.append(dict(missed=t.count(0)+w.count(0)-8,neg=w.count(-1)+t.count(-1),ku=w,ki=t,condition=z))
 out[str(h)]=sorted(res,key=lambda x:(x['missed'],x['neg']))
print(json.dumps({'order':['A','L2'],'lines':'p*A+q*L2=r','ku_any':[[w,feasible([u])]for w,u in hits],'joint':out},indent=1))
