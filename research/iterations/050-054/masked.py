"""Construct the five choices before imposing the final amount or headcount."""
from bridge import *
from math import gcd
def possible(m,n,v,B):
 # eliminate low & high from *303 observations, via exact integer arithmetic
 d=B.denominator
 U=11*d;V=21*d;W=39*d+4*B.numerator
 # c=(W*(m*b-n*a)-v*(U*b-V*a))/(m*V-n*U)
 diff=m*V-n*U
 assert diff>0
 for a in range(m+1):
  for b in range(V*a//U+1,n+1):
   c=(W*m-v*U)*b+(v*V-W*n)*a
   if c%diff==0 and 0<=c<=diff*v:return True
 return False
if __name__=='__main__':
 choices={}
 opts=[]
 for p,q in product(range(11),range(5)):
  L=F(1,20+2*p);B=(4+q)*L
  if 0<B<quarter and B+L>=quarter:opts.append((p,q,L,B))
  if B+L==quarter:choices[B]=(p,q,L)
 print(choices)
 assert len(choices)==5
 ht=HT(97,355)
 for p,q,L,B in opts:
  assert possible(87,97,355,B)==(B in ht)
  if B in ht:print('floor',p,q,L,B,(F(7,4)+L)/L)
 hist=Counter()
 for m,n,v in product(range(80,90),range(90,100),range(350,360)):
  hist[tuple(str(B) for B in choices if possible(m,n,v,B))]+=1
 print('unique',sum(count for t,count in hist.items() if len(t)==1))
 for B in choices:print(B,sum(count for t,count in hist.items() if str(B) in t),hist[str(B),])
 print('none',hist[()])
 json.dump([dict(choices=r,n=k)for r,k in hist.items()],open('masked.json','w'),indent=1)
