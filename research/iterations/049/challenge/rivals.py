from fractions import Fraction as F
from itertools import product
factors = [2,3,1]+[F(1,k) for k in range(2,13)]
for wf in product(factors,repeat=3):
 x,y,z=wf
 lo,hi=[5*x+6*y+m*z for m in (6,7)]
 if 16<=lo<=18 and 16<=hi<=18:
  print(*wf,lo,hi)
print("one exact at least")
for wf in product(factors,repeat=3):
 x,y,z=wf
 lo,hi=[5*x+6*y+m*z for m in (6,7)]
 if 17 in (lo,hi):
  print(*wf,lo,hi)
