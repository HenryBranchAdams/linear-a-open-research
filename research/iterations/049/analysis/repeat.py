from pathlib import Path
import json,unicodedata as u
p=next((a for a in Path(__file__).resolve().parents if (a/'corpus/discovery_snapshot.json').exists()),Path('recovered/Linear_A_Research_Current'))
items=json.loads((p/'iterations/047/analysis/overlays/working_discovery_snapshot.json').read_bytes())
def number(t):return t and all(0x10107<=ord(c)<=0x10133 or 0x10740<=ord(c)<=0x1075F for c in t)
out={}
for region in ['HT','others']:
 hits=[];n=0;across=0
 for k,d in items.items():
  if (region=='HT')!=k.startswith('HT') or d['support']!='Tablet':continue
  n+=1;w=d['words']
  for i,x in enumerate(w):
   if not number(x):continue
   j=i+1
   while j<len(w) and w[j]=='\n':j+=1
   if j==len(w) or not number(w[j]):continue
   y=w[j]
   across+=int(j>i+1)
   hits.append(dict(id=k,i=i,x=x,y=y,line=j>i+1,exact=x==y,same_edge=x[-1]==y[0],any_fraction=any(ord(c)>=0x10740 for c in x+y)))
 out[region]=dict(records=n,adjacent_pairs=len(hits),across=across,same=sum(t['same_edge']for t in hits),exact=sum(t['exact']for t in hits),ledger=hits)
print(json.dumps(out,ensure_ascii=False,indent=1))
