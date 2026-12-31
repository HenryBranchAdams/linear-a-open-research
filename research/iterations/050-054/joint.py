"""Three-account test. Recompute with Python 3. Exact arithmetic."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import json
quarter=F(1,4)
def solutions():
 for n in (18,28,38):
  for p,r in product(range(11),range(n+1)):
   # J = 10L+p*x; 7/4 = (n-1)L+r*x; x=K-L
   det=10*r-(n-1)*p
   if not det:
    assert F(7,4)*10!=F(n-1,2)
    continue
   L=(F(r,2)-p*F(7,4))/det
   x=(10*F(7,4)-F(n-1,2))/det
   K=L+x
   if not 0<L<K<F(1,8):continue
   for q in range(5):
    B=4*L+q*x
    if B>=quarter:continue
    assert 10*L+p*x==F(1,2) and n*L+r*x==F(7,4)+L
    yield (n,p,q,r,K,L,B,B+L-quarter)
if __name__=='__main__':
 rows=list(solutions())
 print('row counts incl compositions',len(rows))
 for f in [lambda t:True,lambda t:t[-1]==0,lambda t:t[-1]>=0,lambda t:t[-1]==0 and t[4]==2*t[5]]:
  z=[t for t in rows if f(t)]
  print(Counter(t[0] for t in z),len(set(t[4:7]for t in z)))
  if len(z)<20:
   for t in z: print(*t)
 for B in [F(1,5),F(3,16),F(1,6),F(2,9),F(7,36)]:
  print('B',B)
  z=[t for t in rows if t[6]==B]
  for n in (18,28,38):
   y=[t[-1] for t in z if t[0]==n]
   if y:print(n,len(y),min(y),max(y))
 json.dump([dict(zip('n p q r K L2 B excess'.split(),row))for row in rows],open('joint.json','w'),default=str)
