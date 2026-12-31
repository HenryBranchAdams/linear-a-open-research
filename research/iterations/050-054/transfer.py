from itertools import product
from fractions import Fraction as F
from collections import Counter
import json
base=[62,20,7,18,4]
def fit(ns):
 return [t for t in product(range(4),repeat=5) if t[2] in (2,3) and sum(n*a for a,n in zip(t,ns))==140]
for i in [-1,0,1,2,3,4]:
 ns=[n-(j==i) for j,n in enumerate(base)]
 z=fit(ns)
 print(ns,Counter(t[2] for t in z))
assert {t[2] for t in fit(base)}=={2}
# Arithmetic feasibility only. Unknown remainder treated as one artificial group.
for count in [335,355]:
 ns=[90,50,51,20,43,21,5,42,count-322]
 assert sum(ns)==count
 for goal in [279,858]:
  print(count,goal,Counter(t[2]for t in product(range(4),repeat=9) if t[0]==t[7] and sum(x*y for x,y in zip(ns,t))==goal))
 for t in fit(base):
  examples=[a for a in product(range(4),repeat=9) if a[0]==a[7]==t[0] and a[2]==t[1] and sum(x*y for x,y in zip(ns,a))==279]
  print(count,t,len(examples),examples[:1])
