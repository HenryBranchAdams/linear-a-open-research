"""P36. Whole-object out, same or different sites, no training on gaps unless flagged."""
from collections import defaultdict,Counter
from pathlib import Path
import json,re,random,itertools
base=Path(__file__).resolve().parent
r=[v for v in map(json.loads,(base.parent/'reader/annotated.jsonl').open())if v['genre']=='Tablet']
def sign(x):return x and all(0x10600<=ord(c)<=0x1073f for c in x)
def amount(x):return x and (all(0x10107<=ord(c)<=0x10133 for c in x)or all(0x10740<=ord(c)<=0x10755 for c in x))
def windows(mode):
 rows=[]
 for d in r:
  w=[t for t in d['tokens']if t[1]!='\n']
  for i,(a,b,c,g) in enumerate(zip(w,w[1:],w[2:],w[3:])):
   p=a[1];q=g[1];tk=d['id'];whole=re.sub('[a-z.]+$','',tk)
   if mode=='edges':p=p.lstrip('𐝫');q=q.rstrip('𐝫')
   if not(sign(p) and b[3]=='integer' and sign(c[1]) and amount(q)):continue
   tail=i+4<len(w) and any(0x10740<=ord(x)<=0x10755 for x in w[i+4][1])
   if mode=='no_tail' and tail and g[3]=='integer':continue
   rows.append((p,b[1],c[1],q,d['site'],whole,d['hand_index'],tk,a[0],int(b[4].split()[0]) if b[4].isdigit() else int(b[2])if b[2] and b[2].isdigit() else 0,tail,[u[2]for u in [a,b,c,g]]))
 return rows
def fit(w,group):
 t=[[j for j,b in enumerate(w) if a[5]!=b[5] and (a[4]!=b[4] if group=='cross' else a[4]==b[4]) and (group!='hand' or (a[6] and b[6]and a[6]!=b[6]))] for a in w]
 return t
def mode(table,truth):
 if not table:return (0,0)
 c=Counter(table);best=max(c.values())
 return (1,(1/sum(k==best for k in c.values())) if c[truth]==best else 0)
def evalset(w,t,task):
 truth=[(v[2],v[3]) if task=='pair'else v[2]if task=='sign'else v[3]for v in w]
 record=[]
 for i,a in enumerate(w):
  pool=[j for j in t[i]if task!='amount' or a[2]==w[j][2]]
  strict=[j for j in pool if w[j][0]==a[0]and w[j][1]==a[1]]
  label=[j for j in pool if w[j][0]==a[0]];number=[j for j in pool if w[j][1]==a[1]]
  record.append([mode([truth[j]for j in ids],truth[i])for ids in (pool,label,number,strict,strict or label or number or pool, label or number or pool)])
 return record
def score(table,idx):
 return [[sum(a[0]for a in v),round(sum(a[1]for a in v),5)]for v in zip(*(table[i]for i in idx))]
def null(w,t):
 # For each matching first label compare a guarded exact-count replacement with its own no-count local mode.
 # Use strongest of both abstention-on-singleton and any-match guards, rescored on each shuffle.
 rng=random.Random(49036);bins=defaultdict(list)
 for i,v in enumerate(w):bins[v[4],0 if v[9]==1 else 1 if v[9]<10 else 2 if v[9]<100 else 3].append(i)
 source=[v[1]for v in w]
 def candidate(task):
  targets=[v[2:4]if task=='pair'else v[2] if task=='sign' else v[3]for v in w]
  cases=[]
  for i,a in enumerate(w):
   ids=[j for j in t[i]if a[0]==w[j][0]and (task!='amount' or a[2]==w[j][2])]
   if not ids:continue
   prior=mode([targets[j]for j in ids],targets[i])[1]
   cases.append((i,ids,prior))
  def one(q):
   delta=[0,0]
   for i,ids,prior in cases:
    src=[targets[j]for j in ids if q[j]==q[i]]
    if not src:continue
    d=mode(src,targets[i])[1]-prior
    delta[0]+=d
    if len(src)>1:delta[1]+=d
   return [round(g,7)for g in delta]
  return one
 tests=list(map(candidate,['pair','sign','amount']))
 def calc(q):return [z for f in tests for z in f(q)]
 obs=calc(source);sim=[]
 for _ in range(999):
  a=source[:]
  for ids in bins.values():
   u=[a[j]for j in ids];rng.shuffle(u)
   for j,z in zip(ids,u):a[j]=z
  sim.append(calc(a))
 return dict(observed=obs,sim_N=len(sim),max_all_at_least_plus_one=1+sum(max(row)>=max(obs)for row in sim),max_by_task_at_least_plus_one=[1+sum(max(row[i:i+2])>=max(obs[i:i+2])for row in sim)for i in [0,2,4]],max_distribution=sorted(max(v)for v in sim))
out={'models':['pool','label','number','joint','joint>label>number>pool','label>number>pool'],'score':['predicted','correct_credit'],'row_fields':['label','number','next','tail_onset','site','object','hand','id','offset','number_alias','tail_follows','aliases']}
for m in ['strict','no_tail','edges']:
 w=windows(m);n=len(w)
 groups={'all':range(n),'outsideHTKH':[i for i,v in enumerate(w) if v[4] not in ['Haghia Triada','Khania']]}
 for loc in sorted(set(v[4]for v in w)):groups[loc]=[i for i,v in enumerate(w)if v[4]==loc]
 d=out[m]=dict(n=n,objects=len({v[5]for v in w}),n_by_site={loc:len(ids)for loc,ids in groups.items()})
 if m=='strict':d['rows']=w
 for name in ['same','hand','cross']:
  t=fit(w,name);z=d[name]={}
  for task in ['pair','sign','amount']:
   table=evalset(w,t,task);z[task]={k:score(table,ii)for k,ii in groups.items()}
   if name=='same' and m in ('strict','edges'):
    z[task]['joint_cases']=[[i,v[7],v[8],v[11],[w[j][7]for j in t[i]if v[:2]==w[j][:2]and(task!='amount' or v[2]==w[j][2])],table[i][3][1],table[i][1][1]]for i,v in enumerate(w) if table[i][3][0]]
   if name=='same' and m=='strict':z[task]['per_case']=table
  if name=='same' and m=='strict':z['null']=null(w,t)
print(json.dumps(out,ensure_ascii=False,separators=(',',':')))
