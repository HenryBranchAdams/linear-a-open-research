import json,random,unicodedata
from pathlib import Path
p=Path(__file__).resolve().parent
rows=[r for r in map(json.loads,(p.parent/'reader/annotated.jsonl').open())if r['site']=='Khania'and r['genre']=='Tablet']
gen=random.Random(49531); gen.shuffle(rows)
types=sorted({t[1].replace('𐝫','')for r in rows for t in r['tokens']if t[3] not in ('delimiter','integer')})
gen.shuffle(types);names={x:'u%03d'%i for i,x in enumerate(types) if x}
def mask(t):
 s=t[1]
 if t[3]=='delimiter':return '|' if s!='\n' else ''
 if t[3]=='integer':return str(sum(int(unicodedata.numeric(c))for c in s))
 z=s.replace('𐝫','')
 if not z:return '?'
 if all('𐄇'<=j<='𐄳'for j in z):value=str(sum(int(unicodedata.numeric(c))for c in z))
 else:value=names[z]
 return ('?' if s.startswith('𐝫')else '')+value+('?' if s.endswith('𐝫')else '')
out={};truth={}
for i,r in enumerate(rows):
 k='r%03d'%i;w=r['tokens'];m=[mask(t)for t in w]
 if r['id']=='KH11':
  truth['suffix']=[v for v in m[17:]if v];m=m[:17]+['X']; truth['target']=k
 out[k]=[u for u in m if u];truth[k]=r['id']
truth['mapping']=names
(p/'items.json').write_text(json.dumps(out,indent=1))
(p.parent/'pi/pre35key.json').write_text(json.dumps(truth,indent=1,ensure_ascii=False))
