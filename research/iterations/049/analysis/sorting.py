"""P39. Leave object, hand or site out. Relearn the highest-frequency ordered pair each time.
Then evaluate how far raw marginal precedence alone would impose the observed adjacency.
"""
from collections import defaultdict,Counter
from itertools import combinations,permutations
import json,re
from pathlib import Path
p=Path(__file__).resolve().parent
j=json.loads((p/'phrases.json').read_text());r=j['runs'];amb=[];a='𐘝';b='𐙍';focal=a,b
def signs(z):return [e[0] for e in z['rows']]
def learn(rr):
 groups=defaultdict(set);rank=defaultdict(set);right=defaultdict(set)
 for rec in rr:
  w=signs(rec);key=rec['obj']
  for x,y in zip(w,w[1:]):
   if x!=y:groups[x,y].add(key)
   right[x].add((key,y))
  for x,y in combinations(w,2):
   if x!=y:rank[x,y].add(key)
 top=max(map(len,groups.values()),default=0)
 lead=sorted(x for x in groups if len(groups[x])==top)
 return rank,groups,lead,top
def ask(z,mode):
 if mode=='hand' and not z['hand']:return
 rr=[v for v in r if v['obj']!=z['obj'] and (mode!='hand' or v['hand']and v['hand']!=z['hand'])and(mode!='site' or v['site']!=z['site'])]
 rank,adj,lead,n=learn(rr);w=signs(z)
 other=[x for x in w if x not in focal]
 cand=[];sizes=len(w)
 def pref(x,y):return len(rank[x,y])-len(rank[y,x])
 for h,k in permutations(range(sizes),2):
  test=other[:]
  for i,x in sorted([(h,a),(k,b)]):test.insert(i,x)
  d=sum(pref(x,y) for x,y in combinations(test,2) if (x in focal or y in focal))
  cand.append([d,h,k])
 score=max(x for x,h,k in cand);m=[(h,k) for x,h,k in cand if x==score]
 return dict(source=z['id'],offset=z['rows'][0][2],hand=z['hand'],training_max=n,training_leaders=lead,selected=(lead==[focal]),pair_precedence=pref(a,b),witnesses=sorted(adj[focal]),partial_rank_between=[j['aliases'].get(t)for t in other if pref(a,t)>0 and pref(t,b)>0],rank_tied_best=len(m),rank_adjacent=sum(k==h+1 for h,k in m),rank_order=sum(k>h for h,k in m),rank_actual_in_best=(w.index(a),w.index(b))in m,observed=w.index(b)==w.index(a)+1)
out={}
rows=[v for v in r if a in signs(v)and b in signs(v)]
assert all(signs(v).count(a)==signs(v).count(b)==1 for v in rows)
for m in ('object','hand','site'):
 ans=[z for z in (ask(rec,m)for rec in rows)if z]
 out[m]=dict(n=len(ans),selected=sum(z['selected']for z in ans),order=sum(z['pair_precedence']>0 for z in ans),rank_forces_adjacency=sum(z['rank_adjacent']==z['rank_tied_best']for z in ans),rank_never_adjacent=sum(z['rank_adjacent']==0 for z in ans),rank_expected=sum(z['rank_adjacent']/z['rank_tied_best']for z in ans),forecasts=ans)
for key,x,y in [('forward',a,b),('reverse',b,a)]:
 events=[]
 for t in r:
  w=signs(t)
  for i,k in enumerate(w):
   if x!=k:continue
   l=w[::-1] if x==b else w
   q=len(w)-1-i if x==b else i
   events.append([t['id'],t['rows'][i][2],l[q+1]if q+1<len(l) else None])
 out[key]=dict(n=len(events),nonterminal=sum(z[2]!=None for z in events),hits=sum(z[2]==y for z in events),events=events)
def clean(t):return t[1].strip('𐝫')
for d in map(json.loads,(p.parent/'reader/annotated.jsonl').open()):
 w=[t for t in d['tokens']if t[1]!='\n']
 if d['genre']!='Tablet' or not set(focal)<=set(map(clean,w)):continue
 amb.append([d['id'],[(t[0],t[1])for t in w if clean(t)in focal]])
out['broader']=amb
rank,adj,top,n=learn(r)
out['conflicting_orders']=[[j['aliases'].get(x),j['aliases'].get(y),sorted(rank[x,y]),sorted(rank[y,x])]for x,y in sorted(list(rank)) if x<y and rank[x,y]and rank[y,x]]
print(json.dumps(out,ensure_ascii=False,indent=1))
