"""P27/P28 corpus audit. Compare tokenized and continuous Unicode strings. No alias numeric fractions used."""
import json,collections,re
from pathlib import Path
r=Path(__file__).resolve().parents[3]/'campaigns'
items=json.loads((r/'iterations/047/analysis/overlays/working_discovery_snapshot.json').read_bytes())
recs=[json.loads(x)for x in (Path(__file__).resolve().parent.parent/'reader/annotated.jsonl').read_text().splitlines()]
def integer(z):return bool(z)and all(0x10107<=ord(c)<=0x10133 for c in z)
def frac(z):return bool(z)and all(0x10740<=ord(c)<=0x10755 for c in z)
def frame(z):
 return ''.join(chr(i) for i in map(ord,z) if i!=10)
def form(t):
 return t[1] if not integer(t[1]) else t[2]
out={};quals=[]
for g in ['𐝂','𐝃','𐝎','𐝀','𐝓']:
 tab=[]
 for row in recs:
  if row['genre']!='Tablet':continue
  w=row['tokens']
  for j,t in enumerate(w):
   if g not in t[1]:continue
   prev=w[j-1] if j else None
   i=prev[2] if prev and integer(prev[1]) else None
   tab.append([row['id'],row['hand_index'],t[0],t[1],i,frac(t[1]),row['source']])
 out[g]=dict(n=len(tab),single_after_integer=[t[:5]for t in tab if t[3]==g and t[4]!=None],all=tab)
for row in recs:
 if row['genre']!='Tablet':continue
 w=[t for t in row['tokens']if t[1]!='\n']
 if '𐜙'not in ''.join(t[1] for t in w) and not row['copy_hits']:continue
 for i,t in enumerate(w):
  if '𐜙'not in t[1]:continue
  pair=i>=2 and w[i-2][1]=='𐛪'and integer(w[i-1][1])and t[1]=='𐜙'
  quals.append([row['id'],t[0],[form(y)for y in w[max(0,i-2):i+3]],pair])
out['ligature']=quals
out['sensitivity']=[]
for row in recs:
 if row['genre']!='Tablet':continue
 if row['copy_hits']:out['sensitivity'].append([row['id'],'copy',row['copy_hits']])
 tokens=frame(''.join(t[1] for t in row['tokens']))
 for cat,s in [('tokens',tokens)]:
  hits=[(i,s[max(0,i-3):i+5])for i,v in enumerate(s)if v=='𐜙']
  if hits:out['sensitivity'].append([row['id'],cat,hits])
out['tablets']=sum(x['genre']=='Tablet'for x in recs)
out['index_records']=len(items)
print(json.dumps(out,ensure_ascii=False,indent=1))
