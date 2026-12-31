"""Apparent dark area from local grayscale samples only. Not incision depth."""
import json,math,statistics
from pathlib import Path
from itertools import product
data=json.loads(Path(__file__).with_name('patches.json').read_bytes())
def measure(name,radius,cut,blur,adaptive):
 x,y,v=data[name]
 def score(i,j):
  return sum(v[j+b+12][i+a+12]for a,b in product(range(-blur,blur+1),repeat=2))/(1+2*blur)**2
 bg=statistics.median([score(i,j)for i,j in product(range(-10,11),repeat=2)if radius**2<i*i+j*j<100])
 px={(i,j):score(i,j)for i,j in product(range(-radius,radius+1),repeat=2)if i*i+j*j<=radius**2}
 ref=min((p for p in px if p[0]**2+p[1]**2<=9),key=lambda p:px[p])
 t=bg-(cut*(bg-px[ref]) if adaptive else cut)
 q=[ref];seen=set()
 while q:
  a,b=q.pop()
  if (a,b)in seen or px.get((a,b),256)>t:continue
  seen.add((a,b));q.extend([(a+1,b),(a-1,b),(a,b+1),(a,b-1)])
 return len(seen)
out={}
for kind in ['photo','drawing']:
 rows=[]
 for r,blur,cut in product([6,8],[1,2],[.4,.5,.6,40,60,80]):
  a,b,c,d,e=[measure(kind+'_'+k,r,cut,blur,cut<1) for k in ('b3','b4','b6a','b6b','b2')]
  best='unstable'
  if min(a,b,c,d)>0 and min(c,d)>b:
   if abs(a-b)<min(abs(a-c),abs(a-d)):best='divider'
   if abs(a-b)>max(abs(a-c),abs(a-d)):best='ten'
  rows.append([r,blur,cut,a,b,c,d,e,best])
 out[kind]=rows
print(json.dumps(out,indent=1))
