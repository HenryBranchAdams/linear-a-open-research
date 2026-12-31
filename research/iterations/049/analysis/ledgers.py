"""P17, P18. Fixed sign-group choices before testing the alternatives. Units are 1/8 on HT8."""
from pathlib import Path
from itertools import combinations,permutations,product
from fractions import Fraction as Q
from collections import Counter
import json,re
root=next((a for a in Path(__file__).resolve().parents if (a/'corpus/discovery_snapshot.json').exists()),Path('recovered/Linear_A_Research_Current'))
data=json.loads((root/'iterations/047/analysis/overlays/working_discovery_snapshot.json').read_bytes())
def survey():
 groups={}
 for k,v in data.items():
  if v['support']!='Tablet' or not k.startswith('HT'):continue
  tg=v['transliteratedWords']
  a=next((i for i,t in enumerate(tg) if t=='PA'),None)
  b=[i for i,t in enumerate(tg) if '188' in t or '565' in t or v['words'][i] in ('𐙓','𐛥','𐜇')]
  if a is not None or b:
   z=groups.setdefault(re.sub('[ab]$','',k),dict(PA=[],family=[]))
   if a is not None:z['PA'].append([k,a])
   z['family'] += [[k,i,tg[i]]for i in b]
 return groups
def h8(n=1,shift=0,unit=0):
 # b order; void before 5. Only numbers on the labelled rows. Additional disputed PA3 unit optional.
 a=[12,28,16+8*shift,6,2,4]
 b=[8,16,11-8*shift,4,9,4*n]+([8]if unit else [])
 g=[0,1,5]
 selected=sum(b[i]for i in g)
 matches=[c for size in range(1,len(b)+1)for c in combinations(range(len(b)),size)if sum(b[i]for i in c)==28]
 tests=list(combinations(range(len(b)),3))
 cross=[c for c in tests if sum(b[i] for i in c) in a]
 return dict(n=n,shift=shift,unit=unit,assigned=selected,assigned_if_extra_in_class=selected+8*unit,PA=28,all_PA_matches=matches,three_matches=sum(len(m)==3 for m in matches),of=len(tests),any_a_row_matches=len(cross),labelled_gross=sum(a)+sum(b),dedup=sum(a)+sum(b)-selected)
def h123():
 # group label, value. Last A treated as a separate amount. Most favorable complete-data illustration only.
 names=['188 308','312','PI-SA','188','188-DU','TU-PA-DI-DA',']SI-DU','DU-MA-I-NA']
 vals=[11,Q(7,4),4,1,10,Q(11,20),Q(1,24),Q(3,8)]
 def val(t):return sum(w*x for w,x in zip(t,vals))
 models=[x for x in product((0,1,-1),repeat=8) if val(x)==20]
 partitions=[]
 # Exactly one of KU+, KU-, KI+, KI-, unused. No double use. Currencies shared.
 for t in models:
  free=[i for i,x in enumerate(t) if not x]
  for signs in product((0,1,-1),repeat=len(free)):
   u=[0]*8
   for i,q in zip(free,signs):u[i]=q
   if 5<=val(u)<6:
    partitions.append(dict(ku=t,ki=u,val=str(val(u)),unused=signs.count(0),minus=t.count(-1)+signs.count(-1)))
 table=Counter((x['unused'],x['minus'],x['val']=='5')for x in partitions)
 pos=[w for w in product((0,1),repeat=8) if val(w)==20]
 extra=[]
 for c in [()]+list(combinations(range(8),1)):
  for v in product((0,1),repeat=8):
   left=20-val(v)
   if left>0 and sum(v)==(8-len(c)) and all(not v[i]for i in c):
    extra.append([c,str(left)])
 z=(1,0,0,-1,1,0,0,0)
 assert z in models
 minomit=min((r['unused'] for r in partitions),default=None)
 return dict(names=names,values=list(map(str,vals)),positive_number=len(pos),signed_hits=models,signed_triples=sum(t.count(0)==5 for t in models),full_remainder=str(sum(w for i,w in enumerate(vals)if not z[i])),without_parent=str(sum(vals)-11),without_du=str(sum(vals)-10),partitions=len(partitions),histogram=[[list(k),v]for k,v in sorted(table.items())],fewest_omissions=minomit,fewest_examples=[r for r in partitions if r['unused']==minomit][:7],add_amount_if_drop_at_most_one=extra)
print(json.dumps(dict(survey=survey(),h8=[h8(*x) for x in product([1,2],[0,1],[0,1])],h123=h123()),ensure_ascii=False,indent=1))
