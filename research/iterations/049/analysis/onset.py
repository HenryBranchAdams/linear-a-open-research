"""C049 P12. Catalogue precedents such as JA-WA-PI are comparators, not facts."""
from pathlib import Path
import json,re,collections,html
p=Path(__file__).resolve().parents[1]
r=next((a for a in p.parents if (a/'corpus/discovery_snapshot.json').exists()),Path('recovered/Linear_A_Research_Current'))
v=json.loads((r/'iterations/047/analysis/overlays/working_discovery_snapshot.json').read_bytes())
def scan(gap=False,prefix=False):
 d=collections.defaultdict(lambda:collections.defaultdict(set))
 for k,row in v.items():
  for w,t in zip(row['words'],row['transliteratedWords']):
   if gap:w=w.strip('𐝫')
   if len(w)<2 or not re.fullmatch('[𐘀-𐜿]+',w) or w[0] not in '𐘇𐘱':continue
   for n in range(2 if prefix else len(w),len(w)+1):
    d[w[1:n]][w[0]].add(k+':'+t)
 return {k:{x:sorted(z)for x,z in y.items()}for k,y in d.items()if len(y)>1}
def stage():
 d=[];g=[]
 for file in sorted((r/'iterations/047/source').glob('younger*html')):
  for ss in re.split(r'(?i)<dt>',file.read_text()):
   s=' '.join(html.unescape(re.sub('<[^>]+>',' ',ss)).split())
   if not re.search('Zb',s[:40]) or not re.search('(?i)handle',s):continue
   d.append(s[:32])
   if re.search('(?i)(fir(ed|ing)|baking|graffit)',s):g.append(s[:32])
 return dict(handle=d,stage_candidate=g)
print(json.dumps(dict(edition=scan(),trimmed=scan(True),prefixes=scan(True,True),stage=stage()),ensure_ascii=False,indent=1))
