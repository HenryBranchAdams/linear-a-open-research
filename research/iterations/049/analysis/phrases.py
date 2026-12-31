"""P37–38. Prefix closure, complete groups, count permutations and direction of runs."""
import json,itertools,re,random
from pathlib import Path
from collections import defaultdict,Counter
p=Path(__file__).resolve().parent
data=[v for v in map(json.loads,(p.parent/'reader/annotated.jsonl').open())if v['genre']=='Tablet']
def sign(x):return bool(x) and all(0x10600<=ord(c)<=0x1073f for c in x)
def num(x):return bool(x) and all(0x10107<=ord(c)<=0x10133 for c in x)
def frac(x):return bool(x) and all(0x10740<=ord(c)<=0x10755 for c in x)
def money(x):return num(x)or frac(x)
runs=[]; aliases={};by_id={}
for r in data:
 w=[t for t in r['tokens']if t[1]!='\n'];by_id[r['id']]=w;s=[];prev=-1;i=0
 while i+1<len(w):
  if not sign(w[i][1])or not money(w[i+1][1]):i+=1;continue
  a=w[i][1];b=w[i+1][1];aliases[a]=w[i][2];aliases[b]=w[i+1][2]
  j=i+2
  if j<len(w) and num(b)and frac(w[j][1]):
   b+=w[j][1];j+=1
  if j<len(w)and(any(0x10107<=ord(x)<=0x10133 or 0x10740<=ord(x)<=0x10755 for x in w[j][1])or w[j][1]=='≈'):
   i=j;continue
  if i!=prev:
   s=[];runs.append(dict(id=r['id'],site=r['site'],obj=re.sub('[a-z.]+$','',r['id']),hand=r['hand_index'],rows=s))
  s.append((a,b,w[i][0]));prev=j;i=j
runs=[r for r in runs if len(r['rows'])>=2]
ni='𐘝';vin='𐙍';ce='𐜚'
query=[(ni,vin),(ce,ni)]
def compare(a,b):
 return sum(x==y for x,y in zip(a,b))
def exactpairs(v):
 tabs=defaultdict(list)
 for i,row in enumerate(v):
  for j,((a,b,_),(c,d,_))in enumerate(zip(row,row[1:])):tabs[(a,c)].append((i,j,b,d))
 edges=[];hits=[]
 for k,arr in tabs.items():
  for (i,j,b,d),(u,h,q,l)in itertools.combinations(arr,2):
   if runs[i]['obj']==runs[u]['obj']:continue
   cross=runs[i]['site']!=runs[u]['site']
   same=(b==q and d==l)
   if cross or same:
    edges.append([i,j,u,h,cross,same])
    if same:
     left=right=0
     while j>left and h>left and v[i][j-left-1][:2]==v[u][h-left-1][:2]:left+=1
     while j+2+right<len(v[i])and h+2+right<len(v[u])and v[i][j+2+right][:2]==v[u][h+2+right][:2]:right+=1
     hits.append([runs[i]['id'],runs[u]['id'],aliases[k[0]],aliases[k[1]],b,d,cross,left,right])
 return edges,hits
main=[r['rows']for r in runs]
edges,hits=exactpairs(main)
def diag(v):
 adj=defaultdict(set);far=defaultdict(set);raw=Counter();doc=defaultdict(list)
 for i,seq in enumerate(v):
  labels=[e[0]for e in seq];obj=runs[i]['obj']
  for a,b in zip(labels,labels[1:]):
   if a!=b:adj[a,b].add(obj);raw[a,b]+=1
  for a,b in itertools.combinations(labels,2):
   if a!=b:far[a,b].add(obj)
 return adj,far,raw
adj,far,raw=diag(main)
def summary(q):
 a,b=q;z=(b,a)
 return [aliases.get(a),aliases.get(b),raw[q],sorted(adj.get(q,[])),sorted(adj.get(z,[])),sorted(far.get(q,[])),sorted(far.get(z,[]))]
result={'n':len(runs),'rows':sum(len(v)for v in main),'windows':sum(len(v)-1 for v in main),'nobj':len(set(v['obj']for v in runs)),'types':len(adj),'top':[summary(q)for q in sorted(adj,key=lambda q:(-len(adj[q]),q))[:15]],'targets':list(map(summary,query)),'complete_exact':hits,'runs':runs,'comparisons':edges,'aliases':aliases}
candidates=[(i,j,u,h)for i,j,u,h,cross,same in edges if cross]
rng=random.Random(4938);N=1999
col=defaultdict(list);local=defaultdict(list)
for i,s in enumerate(main):
 for j,(a,b,_)in enumerate(s):
  col[runs[i]['site'],len(s),j].append((i,j))
  local[runs[i]['site'],a,('n' if num(b)else 'f')].append((i,j))
def counts(v):
 return sum(v[i][j][1]==v[u][h][1]and v[i][j+1][1]==v[u][h+1][1] for i,j,u,h in candidates)
for kind in ('order','slots','amount_in_run','amount_by_label'):
 stats=[]
 for rep in range(N):
  z=[s[:]for s in main]
  if kind=='order':
   for s in z:rng.shuffle(s)
  if kind=='amount_in_run':
   for s in z:
    q=[b for a,b,_ in s];rng.shuffle(q)
    for j,(a,b,t) in enumerate(s):s[j]=(a,q[j],t)
  if kind in ('slots','amount_by_label'):
   for group in (col if kind=='slots' else local).values():
    if len(group)==1:continue
    q=[z[i][j]for i,j in group];rng.shuffle(q)
    for (i,j),v in zip(group,q):
     a,b,t=z[i][j];z[i][j]=v if kind=='slots' else (a,v[1],t)
  if kind.startswith('amount'):stats.append(counts(z));continue
  d,_,_=diag(z)
  stats.append([len(d[q])for q in query]+[max(map(len,d.values()))])
 if kind.startswith('amount'):
  result[kind]=dict(N=N,actual=counts(main),atleast_plus_one=1+sum(x>=counts(main) for x in stats),distribution=sorted(Counter(stats).items()))
 else:
  result[kind]=dict(N=N,scores=[dict(pair=aliases[q[0]]+' '+aliases[q[1]],obs=len(adj[q]),atleast_plus_one=1+sum(x[i]>=len(adj[q])for x in stats),max_plus_one=1+sum(x[-1]>=len(adj[q])for x in stats)) for i,q in enumerate(query)],max_distribution=sorted(Counter(row[-1]for row in stats).items()))
print(json.dumps(result,ensure_ascii=False,separators=(',',':')))
