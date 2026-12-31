"""P40. Count ordered trigrams by objects. Retain prefix opportunities even when the run ends."""
import json,random
from pathlib import Path
from collections import Counter,defaultdict
p=Path(__file__).resolve().parent
m=json.loads((p/'phrases.json').read_text());rng=random.Random(40049)
r=m['runs'];a='𐙗';b='𐘝';c='𐙍';d='𐜚'
V=[[x[0]for x in row['rows']]for row in r];obj=[x['obj']for x in r]
def tab(v):
 hits=defaultdict(set);prefix=defaultdict(set)
 for i,s in enumerate(v):
  for h,j in zip(s,s[1:]):prefix[h,j].add(obj[i])
  for h,j,k in zip(s,s[1:],s[2:]):hits[h,j,k].add(obj[i])
 return hits,prefix
hits,prefix=tab(V)
def show(x):
 opportunities=[];positive=0;success=0
 for i,s in enumerate(V):
  for u in range(len(s)-1):
   if tuple(s[u:u+2])!=x[:2]:continue
   nxt=s[u+2]if u+2<len(s)else None
   pred=Counter({k[-1]:len(z-{obj[i]})for k,z in hits.items()if k[:2]==x[:2] and z-{obj[i]}})
   best=[k for k in pred if pred[k]==max(pred.values())]
   if best:positive+=1;success+=int(nxt in best)/len(best)
   opportunities.append([r[i]['id'],r[i]['rows'][u][2],nxt,best])
 return dict(labels=[m['aliases'][t] for t in x],objects=sorted(hits[x]),eligible=sorted(prefix[x[:2]]),opportunities=opportunities,predictions=positive,correct=success)
result=dict(selection=[show(x)for x in sorted(hits)if len(hits[x])>=3],ABC=show((a,b,c)),DBC=show((d,b,c)),reverse=[(r[i]['id'],s[j-1]if j else None)for i,s in enumerate(V)for j in range(len(s)-1)if s[j:j+2]==[b,c]])
def blocks(s):
 v=[]
 for x in s:
  if x==c and v and v[-1]==[b]:v[-1].append(c)
  else:v.append([x])
 return v
col=defaultdict(list)
for i,s in enumerate(V):
 for j in range(len(s)):col[r[i]['site'],len(s),j].append((i,j))
for kind in ('run','slot','bind'):
 z=[]
 for _ in range(999):
  if kind=='slot':
   w=[s[:]for s in V]
   for group in col.values():
    if len(group)<2:continue
    u=[V[i][j]for i,j in group];rng.shuffle(u)
    for (i,j),x in zip(group,u):w[i][j]=x
  else:
   w=[]
   for s in V:
    if kind=='run':
     q=s[:];rng.shuffle(q);w.append(q)
    else:
     u=blocks(s);rng.shuffle(u);w.append(sum(u,[]))
  sim,_=tab(w);z.append((len(sim[a,b,c]),max(len(v)for k,v in sim.items() if len(set(k))==3)))
 result[kind]=dict(N=len(z),fixed_plus_1=1+sum(i>=len(hits[a,b,c])for i,j in z),any_plus_1=1+sum(j>=len(hits[a,b,c])for i,j in z),maxima=sorted(Counter(j for i,j in z).items()))
op=[]
for rec in map(json.loads,(p.parent/'reader/annotated.jsonl').open()):
 w=[z for z in rec['tokens']if z[1]!='\n']
 for i,x in enumerate(w):
  if x[1].strip('𐝫')!=b:continue
  if any(a in u[1] or d in u[1] for u in w[max(0,i-3):i]):op.append([rec['id'],x[0],[[v[1],v[2]]for v in w[max(0,i-3):i+5]]])
result['loose_contexts']=op
print(json.dumps(result,ensure_ascii=False,indent=1))
