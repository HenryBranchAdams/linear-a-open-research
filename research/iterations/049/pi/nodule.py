import pathlib,json,re,collections,html,math,itertools,random
from collections import Counter,defaultdict
path=pathlib.Path
root=next((p for p in path(__file__).resolve().parents if (p/'corpus/discovery_snapshot.json').exists()),path('recovered/Linear_A_Research_Current'))
here=path(__file__).resolve().parent
s=root/'iterations/047/source'
h=(s/'younger_ht.html').read_text()
d=json.load((root/'corpus/discovery_snapshot.json').open())
a=(s/'LinearAInscriptions.js').read_text()
matches=list(re.finditer(r'<dt>\s*<b>HT Wa\s*(\d+)(?:[-–](\d+))?[^<]*</b>',h,re.I))
def rows():
 for i,m in enumerate(matches):
  r=html.unescape(re.sub('<[^>]+>',' ',h[m.start():matches[i+1].start() if i+1<len(matches) else m.end()+420]));r=' '.join(r.split())
  x,y=m.groups(); end=int(y or x)
  if end<int(x) or end-int(x)>80:continue
  for j in range(int(x),end+1):
   key='HTWa'+str(j)
   if not key in d:continue
   at=re.findall(r'\bAT\s*(\d+)',r);cms=re.findall(r'CMS\s*II,?\s*6\s*no\.\s*(\d+)',r)
   hand=re.findall(r'Scribe\s+(\d+)',r)
   yield dict(id=j,sign=' '.join(d[key]['transliteratedWords']),hand=hand[0] if len(hand)==1 else None,AT=at[0] if len(at)==1 else None,CMS=cms[0] if len(cms)==1 else None,block=i,source=r)
if __name__=='__main__':
 data=list(rows()); print(len(matches),len(data),len(set(t['id'] for t in data)))
 train=[t for t in data if t['id']>=1031 and 'flor' not in t['source'].lower() and 'pigori' not in t['source'].lower()]
 print('train',len(train),'AT',sum(bool(t['AT']) for t in train),'CMS',sum(bool(t['CMS']) for t in train));print([t['source'][:150] for t in train if not t['CMS']][:5])
 for v,c in Counter(t['sign'] for t in train).most_common(11):print(v,c,Counter((t['AT'],t['CMS']) for t in train if t['sign']==v).most_common(6))
