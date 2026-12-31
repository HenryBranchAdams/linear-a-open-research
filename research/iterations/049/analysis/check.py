"""Small independent replay. All generated examples are arithmetic hypotheses."""
from fractions import Fraction as F
import csv,pathlib,itertools,json,collections
p=pathlib.Path(__file__).resolve().parents[1]
def ht116():
 vals=[[16,0,0],[40,0,5],[16,0,6],[5,0,6],[12,12,0],[20,3,0]]
 cases=[]
 for z in itertools.product([0,1],repeat=6):
  a,b,c=[sum(i*j for i,j in zip(col,z))for col in zip(*vals)]
  if a>=100: cases.append([a,b,c])
 assert cases==[[104,15,11],[109,15,17]]
 return cases
def six():
 # Linear forms in order constant, k, J, E, H, X, m
 unit=[F(1)]+[0]*6
 def sumvec(*t):return [sum(col)for col in zip(*t)]
 def mul(c,t):return [c*s for s in t]
 one,k,j,e,h,x,m=[[F(a==b)for a in range(7)]for b in range(7)]
 S=sumvec(j,mul(3,e),x,m,mul(-1,one),mul(-1,h))
 K=sumvec(one,k,mul(2,j),mul(2,e),mul(2,x))
 L=sumvec(mul(6,one),mul(-1,K))
 # 6-K + S = (2-k)+(1-J-H)+(1-X)+E+m
 assert sumvec(L,S)==sumvec(mul(2,one),mul(-1,k),one,mul(-1,j),mul(-1,h),one,mul(-1,x),e,m)
 assert sumvec(L,mul(2,S))==sumvec(mul(3,one),mul(-1,k),mul(-2,h),mul(4,e),mul(2,m))
 # Exact escape witnesses. These values are generated, not readings.
 z={}
 for name,J,E,H,X,T,k,m in [
 ('preferred',F(1,2),F(1,4),F(1,3),F(1,12),F(1,12),2,0),
 ('permit_JH_overflow',F(1,2),F(1,8),F(3,4),F(7,8),F(7,8),2,0),
 ('five_at_end',F(1,2),F(1,6),F(1,3),F(1,3),F(1,3),2,0),
 ('different_tail_in_308',F(1,2),F(1,4),F(3,10),F(3,4),F(1,20),2,0),
 ('distinct_tails_no_JE_collision',F(1,2),F(1,5),F(3,10),F(4,5),F(1,5),2,0),
 ('minimax_fixed',F(1,2),F(1,4),F(1,3),F(19,36),F(19,36),2,0)]:
  s=24+J+3*E+T+m; u=1+k+2*(J+E+X)
  assert 0<X<1 and 0<T<1 and J+E<1
  if name=='minimax_fixed':assert s-25-H==6-u==F(4,9)
  else:assert s==25+H
  z[name]=dict(zip('J E H X_KI tail308 k m sum308 sumKI JH'.split(),map(str,[J,E,H,X,T,k,m,s,u,J+H])))
 assert [v['sumKI']for v in z.values()]==['14/3','6','5','6','6','50/9']
 return z
def matched():
 d=list(csv.DictReader((p/'pi/nine.csv').open()))
 assert len(set(x['id']for x in d))==len(d)==810
 ok=[x for x in d if x['sign'] in ('*301','ZE','KA','KU','RO','SI') and x['genre']!='?']
 counts=collections.Counter((x['sign']in('*301','ZE'),x['genre']=='P')for x in ok)
 assert [counts[g,f]for g in (0,1) for f in (0,1)]==[477,4,38,227]
 pairs=[]
 for step in [0,1,2]:
  group=collections.defaultdict(list)
  for x in ok:
   i=int(x['id']); a=int(x['levi'])
   if not a:continue
   if step and 1817<=i<=1820:a=38
   if step and i==1450:a=44
   group[a].append((x['sign']in ('*301','ZE'),x['genre']=='P' or (step==2 and i==1779)))
  c=collections.Counter()
  for a,z in group.items():
   if len({w for q,w in z})>1:c.update(w-y for q,w in z if q for g,y in z if not g)
  pairs.append([c[1],c[0],c[-1]])
 assert pairs==[[22,23,5],[0,18,5],[0,19,4]]
 return dict(index=len(d),typed=len(ok),correct=counts[0,0]+counts[1,1],diagnostic_pairs=pairs)
if __name__=='__main__': print(json.dumps(dict(HT116=ht116(),HT123=six(),tags=matched()),indent=2))
