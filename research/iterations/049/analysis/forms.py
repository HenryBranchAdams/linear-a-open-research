"""Retrospective survey of four predefined sequences. Preserve visual line breaks in contexts."""
from pathlib import Path
import re,json
root=next((a for a in Path(__file__).resolve().parents if (a/'corpus/discovery_snapshot.json').exists()),Path('recovered/Linear_A_Research_Current'))
data=json.loads((root/'iterations/047/analysis/overlays/working_discovery_snapshot.json').read_bytes())
out={}
for name,g in [('69-13-28','𐘹𐘋𐘚'),('29-27','𐘜𐘙'),('08-31-31-60','𐘇𐘞𐘞𐘴'),('57-31-31-60','𐘱𐘞𐘞𐘴')]:
 o=[]
 for k,row in data.items():
  s=''.join(row['words'])
  for m in re.finditer(r'\n*'.join(g),s):
   i,j=m.span()
   o.append([k,i,s[max(i-8,0):i],s[i:j],s[j:j+8],row['support']])
 out[name]=o
print(json.dumps(out,ensure_ascii=False,indent=1))
