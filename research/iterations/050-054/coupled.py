from bridge import *
from math import gcd
def pools(m,n,v,T,U,W):
 # amount for m is T/4, n is U/4 plus 11-group amount (for figs only), v is W/4+B
 out=defaultdict(list)
 for a,h in product(range(m+1),range(12)):
  for b in range(n+1):
   N=n-11 if U==8 else n
   b1=b-h if U==8 else b
   det=m*b1-N*a
   if not det:continue
   x=m*U-N*T
   l=T*b1-U*a
   if det<0:x,l,det=-x,-l,-det
   if x<=0 or l<=0:continue
   # low=l/(4det), premium=x/(4det), 2D=(11l+hx)/(4det)
   A=11*l+h*x
   if A>=2*det:continue
   start=v*l-W*det
   c=max(0,(-start)//x+1)
   while c<=v and start+c*x<det:
    B=F(start+c*x,4*det)
    D=F(A,8*det)
    out[B,D].append((F(l,4*det),F(l+x,4*det),a,b,c,h))
    c+=1
 return out
def solve(m,n,v,Y=9):
 X=pools(m,n,v,11,21,39)
 Z=pools(m,n,v,Y,8,40)
 keys=sorted(X.keys()&Z.keys())
 return dict(sizes=[len(X),len(Z),len(keys)],pairs=[dict(B=B,D=D,x=X[B,D][0],y=Z[B,D][0])for B,D in keys])
if __name__=='__main__':
 results={}
 for n,v,Y in product([97,99],[355,335],[9,10]):
  z=solve(87,n,v,Y)
  print(n,v,Y,z['sizes'],[(str(t['B']),str(t['D'])) for t in z['pairs'][:10]])
  results[f'{n}_{v}_{Y}']=z
 json.dump(results,open('coupled.json','w'),default=str,indent=1)
