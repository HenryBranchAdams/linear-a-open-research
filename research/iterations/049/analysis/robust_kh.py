"""P46. Set J=1/2. Independent low rate l, high k and optional sign value s=L2.
First 10 and m>10 give identical J, so h=(p-b)/(m-10)>0 and l=h(k-l).
"""
import json
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
def solutions(m,r,e,cap,tail):
 out=defaultdict(list)
 for p,b in product(range(11),range(m+1)):
  if p<=b:continue
  h=F(p-b,m-10);x=F(1,2)/(10*h+p);l=h*x;k=(h+1)*x
  assert 10*l+p*x==m*l+b*x==F(1,2)
  if cap and not k<e/2:continue
  A=[(a,11*l+a*x)for a in range(12)if (11*l+a*x==r if isinstance(r,F)else 11*l+a*x<(1 if r=='proper' else F(1,2)))]
  if not A:continue
  for n in [18,28,38]:
   v=F(3,2)+e
   vals=[(z,n*l+z*x-v)for z in range(n+1)]
   if tail=='same':vals=[t for t in vals if t[1]==l]
   if tail=='free':vals=[t for t in vals if 0<t[1]<k]
   if tail=='positive':vals=[t for t in vals if t[1]>0]
   if not vals:continue
   out[n].append(dict(l=l,k=k,p=p,b=b,A=A,z=vals,ratio=k/l))
 return out
def key(m,r,e,cap,tail):return '|'.join(map(str,(m,r,e,cap,tail)))
out={};sample={}
for q in product([11,21,31,41], [F(1,3),F(2,5),F(1,30),'proper','half'],[F(1,4),F(1,8)],[True,False],['same','free','positive']):
 a=solutions(*q);c=key(*q)
 out[c]=[len(a[n])for n in (18,28,38)]
 if q[0]==11 and q[2]==F(1,4) and q[3] and q[4]!='positive':
  sample[c]=a
assert out['11|1/3|1/4|True|positive']==[0,0,1]
# 10 J alone: a fixed counterexample even at K < F and B < E from the earlier fit.
a=json.loads((Path(__file__).resolve().parent/'kh_rates.json').read_text())['1/4']['cases']['18']['rates'][0]
print(json.dumps(dict(columns=['m','R','E','cap K<E/2','tail'],counts=out,selected_examples=sample,ten_alone_not_enough=a),separators=(',',':'),default=str))
