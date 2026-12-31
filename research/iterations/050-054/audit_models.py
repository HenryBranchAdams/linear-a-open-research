from joint import *
from math import lcm
from collections import defaultdict
from itertools import combinations
docs=json.load(open('coupled.json'))
def collisions(kg,L,B,D):
 vals=dict(J=F(1,2),E=quarter,F=F(1,8),K=kg,L=L,B=B,D=D)
 hits=[]
 for a,b in combinations(vals,2):
  if vals[a]==vals[b]:hits.append(a+'='+b)
 for s in ['JE','DD','BB','EF','KL','EL','JB','JEL','JL','DDDD','EB','FK','JEB','JF','JK']:
  t=sum(vals[c]for c in s)
  if t>=1:hits.append(s+'>=1')
  hits.extend(c+'='+s for c,v in vals.items() if t==v)
 return hits
def join(cases):
 kh=defaultdict(list)
 for t in solutions():kh[t[6]].append(t)
 for pair in cases:
  B=F(pair['B']);D=F(pair['D'])
  for n,p,q,r,K,L,b,e in kh[B]:
   yield dict(B=B,D=D,n=n,p=p,q=q,r=r,K=K,L=L,ratio=K/L,excess=e,grid=lcm(8,B.denominator,D.denominator,K.denominator,L.denominator),hits=collisions(K,L,B,D))
def report():
 out={}
 for key,v in docs.items():
  rr=list(join(v['pairs']))
  print(key)
  out[key]=rr
  for mode,cond in [('any',lambda x:True),('nearest',lambda x:abs(x['excess'])<F(1,2)),('floor',lambda x:x['excess']>=0),('exact',lambda x:x['excess']==0),('one_L',lambda x:x['excess']==-x['L'])]:
   z=[x for x in rr if cond(x)]
   pairs={(x['B'],x['D']) for x in z}
   clean=[x for x in z if not x['hits']]
   print(mode,len(pairs),len(z),len(clean),'no collision minimum',min([x['grid'] for x in clean],default=None),'2:1',len([x for x in z if x['ratio']==2]),'D=1/6',len([x for x in z if x['D']==F(1,6)]),'counts',sorted(set(x['n'] for x in clean)))
 return out
if __name__=='__main__':
 out=report()
 json.dump(out,open('audit_models.json','w'),default=str)
