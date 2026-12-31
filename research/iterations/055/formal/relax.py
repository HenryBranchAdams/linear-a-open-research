"""Compare every positional pattern with the selected multiplicities and lengths."""
from topology import read,here,json,defaultdict
from itertools import combinations
import re,collections,hashlib,functools
def ab(w):return '-'.join(w)
def load():
 A=defaultdict(set)
 for r in read(here.parent/'names/shapes.tsv'):
  A[tuple(r['signs'].split())].add(re.sub(r'(?<=\d)[ab]$','',r['id']))
 v=json.load((here.parent/'verify/index.json').open())['data']
 data={'A':A}
 for site in ('KN','PY'):
  data[site]={tuple(w.upper().split('-')):{z[0] for z in ids} for w,ids in v[site].items() if w.count('-')>=2}
 return data
def canon(a,b,c,d):
 def enc(xx):
  out={}
  return tuple(out.setdefault(t,len(out)) for y in xx for t in y)
 z=[(a,b,c,d),(b,a,c,d),(a,b,d,c),(b,a,d,c)]
 return min((enc(x),x) for x in z)
def collect(db):
 groups=defaultdict(lambda: [[],[]]);out=defaultdict(list);n=0
 for w in sorted(db):
  if len(w) in (3,4) and len(set(w))==len(w):
   for s in w:groups[s][len(w)-3].append(w)
 for s,(short,long) in groups.items():
  def parts(ws):
   for a,b in combinations(ws,2):
    u=set(a)-{s};v=set(b)-{s}
    yield a,b,u&v,u^v
  L=list(parts(long))
  for a,b,twice,once in parts(short):
   for c,d,t2,o2 in L:
    if twice & (t2|o2) or t2 & once:continue
    if len(twice)+len(t2)+len(o2&once)!=3:continue
    key,quad=canon(a,b,c,d)
    out[key].append(quad);n+=1
 return out,n
def predict(aq,bq,A,B):
 mapping=dict(zip(sum(aq,()),sum(bq,())))
 assert len(mapping)==len(set(mapping.values()))==8
 other=eligible(aq)
 return mapping,len(other),[ab(w) for w in other if tuple(mapping[c] for c in w) in B]
@functools.lru_cache(maxsize=None)
def eligible(aq):
 m=set(sum(aq,()))
 return [w for w in Aglobal if w not in aq and set(w)<=m]
def run():
 global Aglobal
 Aglobal=load()['A']
 d=load();A=d['A'];ix,n=collect(A);print('A',len(ix),n)
 chart={r['id']:r['label'] for r in read(here.parent/'names/ab.tsv')}
 res={}
 for site in ['KN','PY']:
  B=d[site];bx,n=collect(B)
  hist={z:collections.Counter() for z in ('all','rep3','rep34')}
  best=[];print(site,len(bx),n,'intersection',len(set(ix)&set(bx)))
  for key in sorted(set(ix)&set(bx)):
   for aq in ix[key]:
    for bq in bx[key]:
     # Include both correspondences if a pattern is symmetric.
     for alt in [bq,(bq[1],bq[0],bq[2],bq[3]),(bq[0],bq[1],bq[3],bq[2]),(bq[1],bq[0],bq[3],bq[2])]:
      m=dict(zip(sum(aq,()),sum(alt,())))
      if not all(tuple(m[s] for s in a)==b for a,b in zip(aq,alt)):continue
      m,na,hits=predict(aq,alt,A,B)
      freq=[len(B[w]) for w in alt];freqA=[len(A[w]) for w in aq]
      ar=any(freq[i]>1 and freqA[i]>1 for i in [0,1])
      br=max(freq[2:])>1
      sc=sum(chart.get(t)==s for t,s in m.items())
      for cat,ok in [('all',True),('rep3',ar),('rep34',ar and br)]:
       if ok:hist[cat][(sc,len(hits))]+=1
      if sc>=7 or (ar and br and hits):
       best.append(dict(A=list(map(ab,aq)),B=list(map(ab,alt)),freqA=freqA,freqB=freq,repeated_three=ar,repeated_four=br,score=sc,unused=na,hits=hits))
  res[site]=dict(examples=best,counts={z:[[a,b,n] for (a,b),n in sorted(H.items())] for z,H in hist.items()})
  for nm,T in hist.items():
   print(nm,sum(T.values()),'by chart', [sum(n for (s,h),n in T.items() if s==k) for k in range(9)], 'any transfer', sum(n for (s,h),n in T.items() if h))
  print('chart',[r for r in best if r['score']==8][:2])
 (here/'loose.json').write_text(json.dumps(res,indent=1)+'\n')
if __name__=='__main__':run()
