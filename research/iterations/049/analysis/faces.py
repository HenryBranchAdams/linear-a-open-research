"""P21. Rational linear inequalities on A, L2, X with strict endpoints, eliminating in that order."""
from fractions import Fraction as Q
from itertools import product
import json
# [A,L2,X,constant] >= 0, optional strictness
def num(x):return (0,0,0,x)
A=(1,0,0,0);L=(0,1,0,0);X=(0,0,1,0)
def plus(*v):return tuple(map(sum,zip(*v)))
def mul(a,v):return tuple(a*t for t in v)
def eq(v):return [(v,False),(mul(-1,v),False)]
def solve(rows):
 u=[];d=[];z=[]
 for v,b in rows:
  if not any(v[:-1]):
   if v[-1]<0 or v[-1]==0 and b:return
   continue
  (u if v[0]>0 else d if v[0]<0 else z).append((v,b))
 if len(rows[0][0])==1:return ()
 nxt=[(v[1:],b)for v,b in z]
 for p,b in u:
  for m,c in d:
   nxt.append((plus(mul(-m[0],p[1:]),mul(p[0],m[1:])),b or c))
 s=solve(list(set(nxt)) or [((0,)*(len(rows[0][0])-1),False)])
 if s==None:return
 def bound(e):
  v=e[0];return -sum(q*t for q,t in zip(v[1:],s+(1,)))/Q(v[0])
 lo=max(map(bound,u));hi=min(map(bound,d))
 ans=((lo+hi)/2,)+s
 for v,b in rows:
  g=sum(q*t for q,t in zip(v,ans+(1,)));assert g>0 or g==0 and not b
 return ans
def reverse(e,f):
 vals=[num(11),num(Q(3,2)+e),num(4),num(1),num(10),plus(L,num(Q(1,2))),A,num(e+f)]
 # Filter KU first and require every amount be used on one side only.
 for ku in product((0,1,-1),repeat=8):
  k=plus(num(-20),*(mul(q,v)for q,v in zip(ku,vals)))
  if not solve(bounds+eq(k)):continue
  free=[i for i,x in enumerate(ku)if not x]
  for signs in product((1,-1),repeat=len(free)):
   t=plus(num(-5),*(mul(q,vals[i]) for i,q in zip(free,signs)))
   yield ku,free,signs,k,t
out=[]
for n in range(3):
 e=Q(3-n,8);f=e/2
 bounds=[(v,True)for v in [A,L,X,plus(num(Q(1,2)),mul(-1,A)),plus(num(f),mul(-1,L)),plus(num(1),mul(-1,X))]]
 cand=list(reverse(e,f))
 for j_present,goods,link,bare in product([True,False],['A','X'],['double','equal','free'],[True,False]):
  h=plus(num(3*e+(Q(1,2) if j_present else 0)-1),A if goods=='A' else X)
  g=plus(num(2*e-2),mul(2,X))
  u=bounds+[(h,True),(plus(num(Q(1,2)),mul(-1,h)),False)]+(eq(g)if bare else [(g,False)])
  if link!='free':u+=eq(plus(X,mul(-2 if link=='double'else -1,A)))
  r=solve(u)
  y=dict(n=n,ej=j_present,tail=goods,link=link,bare6=bare,front=bool(r),back={})
  if r:
   y['example']=list(map(str,r))
   for ext in (False,True):
    z=[]
    for ku,free,signs,k,t in cand:
     w=solve(u+eq(k)+eq(plus(t,mul(-int(ext),h))))
     if w:z.append(dict(ku=ku,free=free,ki_signs=signs,example=list(map(str,w))))
    y['back']['5+H' if ext else '5']=z
  out.append(y)
print(json.dumps(out,indent=1))
