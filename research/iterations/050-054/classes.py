from itertools import product
from fractions import Fraction as F
from collections import defaultdict,Counter
import json
A=[23,22,24,13,5]
# align *305 and A570 as first and fourth positions
C=[5,58,12,16,6]
def patterns(ns,cap):
 d=defaultdict(list)
 for v in product(range(cap+1),repeat=len(ns)):
  z=sum(i*j for i,j in zip(ns,v))
  if z:d[z].append(v)
 return d
def enumerate_cases(cap):
 a=patterns(A,cap);c=patterns(C,cap)
 out={}
 for name,u,v in [('X',F(11,4),F(21,4)),('Y',F(9,4),F(7,3)),('W',F(6),F(5,2))]:
  rows=[]
  for z in a:
   rate=u/z;other=v/rate
   if other not in c:continue
   for x,y in product(a[z],c[other]):
    if (x[0],x[3])!=(y[0],y[3]):continue
    rows.append((rate,x,y))
  out[name]=rows
 return out
if __name__=='__main__':
 for cap in range(1,5):
  cases=enumerate_cases(cap)
  for k,rr in cases.items():
   print(cap,k,len(rr),len(set(x[0] for x in rr)),rr[:2])
  if cap==3:json.dump(cases,open('classes.json','w'),default=str,indent=1)
