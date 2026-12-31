"""Symmetry challenge. Freeze the 4/4/3 incidence pattern, release all B readings."""
from pathlib import Path
from collections import defaultdict
import csv,json
here=Path(__file__).resolve().parent
def read(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def triples(words):
 end=defaultdict(list);mid=defaultdict(list)
 for w in sorted(words):
  if len(w)==4:
   end[w[2],w[3]].append(w);mid[w[1],w[3]].append(w)
 for h in sorted(words):
  if len(h)!=3:continue
  c,g,d=h
  for l in end[c,d]:
   for r in mid[c,g]:
    if len(set(l+r))==7:yield l,r,h
def summarize(words):
 hits=list(triples(words))
 def ext(t):
  q,r,h=t
  return [w for w in sorted(words) if len(w)==3 and w[0] not in q+r and w[1:]==(h[0],q[1])]
 return [{'triad':['-'.join(x) for x in h],'extensions':['-'.join(x) for x in ext(h)]} for h in hits]
if __name__=='__main__':
 a=read(here.parent/'names/shapes.tsv')
 A={tuple(r['signs'].split()) for r in a if r['id'].rstrip('ab') not in ('HT97','HT120')}
 AA={tuple(r['signs'].split()) for r in a}
 kn=json.load((here.parent/'verify/index.json').open())['data']
 sources=dict(A_train=A,A_all=AA,places={tuple(r['name'].split('-')) for r in read(here.parent/'names/knossos.tsv')})
 names='SE-TO-I-JA DA-I-PI-TA I-TA-JA PA-I-TO'.split()
 fmt=lambda w:tuple(w.upper().split('-'))
 target=set(map(fmt,names))
 for S in ('KN','PY'):
  src={fmt(w) for w in kn[S] if w.count('-')>=2}
  print(S,len(src),'target absent',sorted(target-src))
  sources[S]=src
  if S=='KN':sources['KN_plus_targets']=src|target
 out={}
 for tag,words in sources.items():
  vals=summarize(words);out[tag]=vals
  print(tag,len(words),'triads',len(vals),'with extension',sum(bool(v['extensions']) for v in vals),'total quads',sum(len(v['extensions']) for v in vals),vals[:2])
 (here/'topology.json').write_text(json.dumps(out,indent=2)+'\n')
