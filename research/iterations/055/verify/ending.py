"""Python 3, NumPy. Design and caveats in plan.md. All data retrospective."""
from pathlib import Path
import json, csv,itertools,collections,math
import numpy as np
here=Path(__file__).resolve().parent
db=json.loads((here/'index.json').read_text())
V=db['inventory']; seq={s:i for i,s in enumerate(V)}
def split(w):return w.rsplit('-',1)
def long(c):return sorted(w for w in c if w.count('-')>=2)
a,k,p=[long(db['data'][x]) for x in ('A','KN','PY')]
def bystem(data):
 c=collections.defaultdict(set)
 for w in data:
  h,s=split(w);c[h].add(s)
 return c
def pairs(a,b):
 a0=bystem(a);b0=bystem(b)
 return sorted((h,s,t) for h in a0.keys()&b0.keys() for s in a0[h] for t in b0[h])
def scores(links):
 z=collections.defaultdict(lambda:collections.defaultdict(set))
 for h,s,t in links:z[t][s].add(h)
 tops=sorted(((len(st),s,t) for t,v in z.items() for s,st in v.items()), reverse=True)
 two=sorted(((len(v[s]|v[r]),s,r,t) for t,v in z.items() for s,r in itertools.combinations(sorted(v),2)),reverse=True)
 return tops,two,z
def summarize(x):
 single,two,z=scores(x)
 obs=[len(z['ro']['ru']),len(z['ro']['ru']|z['ro']['re']),single[0][0],max(single[0][0],two[0][0] if two else 0)]
 return dict(n_links=len(x),n_stems=len({h for h,s,t in x}),single=single[:10],two=two[:10],obs=obs,
  matched=sorted(z['ro']['ru']|z['ro']['re']),other_same_consonant_o=[(h,s,t) for h,s,t in x if s!=t and t.endswith('o') and t!='ro' and s[:-1]==t[:-1]])
def simulate(a,b,N,seed,mode,restrict=False):
 rng=np.random.default_rng(seed)
 ends=[split(w)[1] for w in a]
 ah=[split(w)[0] for w in a]
 b0=bystem(b)
 groups=collections.defaultdict(list)
 for i,w in enumerate(a):
  h=ah[i];g=(len(w.split('-')),)
  if mode=='V':g+=(h[-1],)
  if mode=='sign':g+=(h.split('-')[-1],)
  if mode=='V+end':g+=(h[-1],w[-1])
  if mode=='end':g+=(w[-1],)
  groups[g].append(i)
 groups=[np.array(g) for g in groups.values() if len(g)>1]
 edges=[(i,h,t) for i,h in enumerate(ah) for t in b0.get(h,[])]
 def calc(f):
  z={};sr=set();sr2=set();mx=0;mt=0
  for i,h,t in edges:
   s=ends[f[i]]
   if t=='ro' and s in ('ru','re'):
    sr2.add(h)
    if s=='ru':sr.add(h)
   if t not in z:z[t]={}
   if s not in z[t]:z[t][s]=set()
   z[t][s].add(h)
  for q in z.values():
   if len(q)==1:
    mx=max(mx,len(next(iter(q.values()))));mt=max(mt,mx);continue
   q=sorted(q.values(),key=len,reverse=True)
   mx=max(mx,len(q[0]))
   if len(q[0])+len(q[1])>mt:
    for j,u in enumerate(q[:-1]):
     if len(u)+len(q[j+1])<=mt:break
     for v in q[j+1:]:
      if len(u)+len(v)<=mt:break
      mt=max(mt,len(u|v))
  return len(sr),len(sr2),mx,max(mx,mt)
 orig=np.arange(len(a));obs=np.array(calc(orig))
 agg=np.zeros((N,4),dtype=int)
 for j in range(N):
  f=orig.copy()
  for g in groups:f[g]=rng.permutation(g)
  agg[j]=calc(f)
 return dict(n=N,n_movable=sum(map(len,groups)),obs=obs.tolist(),mean=agg.mean(0).tolist(),ge=(agg>=obs).sum(0).tolist(),tail=((1+(agg>=obs).sum(0))/(1+N)).tolist())
def site(a):
 ro=lambda c:{split(w)[0] for w in c if w.endswith('-ro')}
 q={split(w)[0] for w in a if split(w)[1] in ['ru','re']}
 K,P=ro(k),ro(p)
 overlaps=K&P
 K=K-overlaps;P=P-overlaps
 # exact conditional test of geographical enrichment given total hit count at each length
 dist={0:1.};table=[]
 for L in sorted({s.count('-')+2 for s in K|P}):
  kn={s for s in K if s.count('-')+2==L};py={s for s in P if s.count('-')+2==L}
  M=len(kn)+len(py);n=len(kn);hits=len((kn|py)&q)
  table.append([L,len(kn),len(kn&q),len(py),len(py&q)])
  d=collections.Counter()
  for j in range(hits+1):
   prob=math.comb(n,j)*math.comb(M-n,hits-j)/math.comb(M,hits)
   for c,m in dist.items():d[c+j]+=m*prob
  dist=d
 return dict(shared=sorted(overlaps),sharedhits=sorted(overlaps&q),table=table,dist=dist,tail=sum(p0 for x,p0 in dist.items() if x>=len(K&q)))
def series(a):
 def has(w):return any(r[1].startswith(('KN D','KN As')) for r in db['data']['KN'][w])
 target={split(w)[0]+'-ro' for w in a if split(w)[1] in ['ru','re']}
 ds=[];tail=1
 for L in range(3,8):
  base={w for w in k if w.count('-')==L-1 and w.endswith('-ro')};yes={w for w in base if has(w)}
  if not base:continue
  ds.append([L,len(base),len(yes),len(base&target),len(yes&target)])
  assert base&target==yes&target
  tail*=math.comb(len(yes),len(base&target))/math.comb(len(base),len(base&target))
 return dict(table=ds,tail=tail)
def wider():
 with open(here.parent/'names/ab.tsv') as f:m={r['glyph']:r['label'].lower() for r in csv.DictReader(f,delimiter='\t')}
 with open(here.parent/'names/shapes.tsv') as f:g=list(csv.DictReader(f,delimiter='\t'))
 w={r['glyphs'] for r in g}
 return sorted({'-'.join(m[c] for c in x) for x in w if len(x)>=3 and all(m.get(c) in V for c in x)})
if __name__=='__main__':
 res={'site':site(a),'series':series(a)}
 with open(here/'connections.tsv','w') as f:
  writer=csv.writer(f,delimiter='\t');writer.writerow(['A','B','site','A_facing','B_record'])
  for site0,d in [('KN',k),('PY',p)]:
   for h,s,t in pairs(a,d):
    w=h+'-'+s;v=h+'-'+t
    writer.writerow([w,v,site0,', '.join(r[0] for r in db['data']['A'][w]),', '.join(r[1] for r in db['data'][site0][v])])
 for tag,A in [('primary',a),('broad',wider())]:
  for name,b in [('KN',k),('PY',p)]:
   label=tag+'_'+name;res[label]={'nA':len(A),'nB':len(b),**summarize(pairs(A,b))}
   if tag=='primary' or name=='KN':
    for i,m in enumerate(['length','V','sign','end','V+end']):
     res[label][m]=simulate(A,b,19999,311253+i,m)
    print(label,res[label]['nA'],res[label]['obs'],res[label]['two'][:2],res[label]['matched'])
    for m in ['length','V','sign','end','V+end']:print(m, res[label][m]['tail'])
 print(res['site'],res['series'])
 (here/'ending.json').write_text(json.dumps(res,indent=2)+'\n')
