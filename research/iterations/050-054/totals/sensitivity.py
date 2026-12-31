from scope import *
from collections import Counter
def endings(multi=True,loose=True,segmented=False,onlywhole=True):
 for face,url,ts in rows:
  parts=list(runs(ts,loose))
  gap=any("𐝫" in t[1] for t in ts)
  if not segmented and (len(parts)!=1 or (gap and not loose)):continue
  for p in parts:
   if len(p)<3 or not p[-1][-1] or (onlywhole and p[-1][2]):continue
   label=p[-1][-1][-1]
   glyphs=next(t[1] for t in reversed(ts) if t[2]==label)
   if multi and (len(glyphs.replace('𐝫',''))<2 or '+' in label):continue
   values=dict(base,B=F(1,5))
   if any(s not in values for _,n,signs,_ in p for s in signs):continue
   v=[F(n)+sum(values[s] for s in signs) for _,n,signs,_ in p]
   total=sum(v[:-1])
   residual=total-v[-1]
   tests=dict(exact=residual==0,pooled_floor=0<=residual<1,row_floor=sum(map(int,v[:-1]))==v[-1],nearest=F(-1,2)<=residual<F(1,2),max=max(v[:-1])==v[-1],last=v[-2]==v[-1])
   yield dict(face=face,gap=gap,label=label,amounts=list(map(str,v)),delta=str(residual),**tests)
if __name__=='__main__':
 cases=[{},dict(multi=False),dict(loose=False),dict(segmented=True),dict(segmented=True,loose=False),dict(onlywhole=False)]
 for case in cases:
  scores=list(endings(**case))
  print(case,len(scores))
  for key in ['KU-RO','DA-I','other']:
   selected=[r for r in scores if (r['label'] if r['label'] in ['KU-RO','DA-I'] else 'other')==key]
   print(key,len(selected),[sum(r[j] for r in selected) for j in ('exact','pooled_floor','row_floor','nearest','max','last')],[(r['face'],r['label']) for r in selected if r['pooled_floor']])
  if not case:Path('terminal.json').write_text(json.dumps(scores,ensure_ascii=False,indent=1))
