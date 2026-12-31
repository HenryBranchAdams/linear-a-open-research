"""C049 P30-33. Exact searches on the frozen indexed variants, not physical joins."""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations,combinations
from collections import Counter,defaultdict
import json,runpy,unicodedata as ud
base=Path(__file__).resolve().parent
root=next((a for a in base.parents if (a/'corpus/discovery_snapshot.json').exists()),Path('recovered/Linear_A_Research_Current'))
ref=runpy.run_path(str(root/'iterations/045/fractions/fraction_constraint_audit.py'))
rows={r['id']:r for r in map(json.loads,(base.parent/'reader/annotated.jsonl').open())}
def tokens(d):return [t for t in d['tokens']if t[1]!='\n']
def num(t):return sum(int(ud.numeric(c))for c in t[1])
w=tokens(rows['HT94a'])
g=[(u[1],num(v))for u,v in zip(w,w[1:])if v[3]=='integer'][:6]
assert g[3]==('𐛪',18) and g[5]==('𐙂𐘁',110)
def perm(v):
 z=list(permutations(v));target={18,28,38}
 return [len(z),sum(t[3] in target for t in z),sum(bool(set(t)&target)for t in z)]
amt=[v[1]for v in g[:5]]
o={'HT94a':dict(index=g,opening_sum=sum(amt),permutation_N_fixed_any=perm(amt),minus_one_at_571=perm(amt[:3]+[17,amt[4]]))}
cases=json.loads((base/'kh_rates.json').read_text())
for e,a in cases.items():
 groups=defaultdict(list);z={}
 for n,c in a['cases'].items():
  stats=Counter();avg=[]; results=[]
  for k,l,b,alloc,opt in c['rates']:
   groups[(k,l,b)].append(int(n));k,l,b=map(F,(k,l,b))
   # KH11.3 duplicates the same B and count as KH7a.4.
   su=[i for i in range(4) if 3*l+i*(k-l)==k+l]
   assert bool(su)==(k==2*l)
   if su:
    assert su==[0]
    stats['su3']+=1
    stats['su3_both_7a_intact_mixed']+=int(all(x in range(1,10)and y in range(1,4)for x,y,r in alloc))
    stats['su3_HT_screen']+=int(bool(opt))
    results.append([str(k),str(l),str(b),alloc,str(7*l)])
    if b==F(1,5):
     avg.append([str(k),str(l),str(b),alloc])
     stats['su3_same_average_in_7a_first_two']+=1
     stats['su3_same_average_in_all_four_short_groups']+=int(l==F(1,20))
  z[n]=dict(counts=stats,avg=avg,all_su=results)
 o[e]=dict(unique=len(groups),all_three=[list(t)for t,v in groups.items() if len(v)==3],
  overlaps_K2L=Counter('/'.join(map(str,v))for t,v in groups.items() if F(t[0])==2*F(t[1])),
  conditional=z,uniform_l={n:str(F(int(n),20)-1-F(1,2)-F(e)) for n in z})
 # J=.5. If K=2L a cohort of 10x and 4y equal means allow just these 3.
 if e=='1/4':
  o[e]['equal_rate_test']=[dict(x=x,y=y,L=str(F(1,2*(10+x))),N_plus_high=str(1+F(7,4)*2*(10+x))) for x,y in [(0,0),(5,2),(10,4)]]
vals=ref['FIXED']
def combos(n):
 target=F(n,20);return dict(amount=str(target),matches=['+'.join(k)for k in [(z,) for z in vals]+ref['COMBOS'] if all(x in vals for x in k) and sum(vals[x]for x in k)==target],mixed=[str(F(n+i,20))for i in range(n+1)])
o['SU_hypothetical']={i:combos(i) for i in (3,7,10,12)}
o['SU_hypothetical']['note']='C045 list and fixed signs, H unresolved outside FIXED. J+H would exceed 7/20. Mixed = 0 through N high at 1/10.'
kh=[d for d in rows.values()if d['site']=='Khania'and d['genre']=='Tablet']
o['tablets']=len(kh);o['all_indexed_leads']=[];o['near_windows']=[];o['intact_index_prefixes']=[];o['334']=[];o['624']=[];o['A571']=[]
def lead(t):return t[1].replace('𐝫','')
def fmt(ts):return [[u[0],u[1],u[2]] for u in ts]
for d in rows.values():
 w=tokens(d)
 for i,t in enumerate(w):
  if '𐙺' in t[1]:o['334'].append([d['id'],t[0]])
  if '𐛪' in t[1]:o['A571'].append([d['id'],t[0]])
  if '𐜙' in t[1] and d['genre']=='Tablet':
   o['624'].append([d['id'],t[0],w[i+1][1] if len(w)>i+1 else '',i>=2 and lead(w[i-2])=='𐙺'])
  if d['site']!='Khania' or d['genre']!='Tablet':continue
  if any(h in t[1] for h in '𐘲𐙚𐘤'):o['all_indexed_leads'].append([d['id'],d['hand_index'],fmt(w[i:i+5])])
  if i<2 or not any(h in t[1]for h in '𐙗𐜙𐜚') or not any('𐄇'<=j<='𐄳' for j in w[i-1][1]):continue
  o['near_windows'].append([d['id'],d['hand_index'],fmt(w[i-2:i+3])])
  if t[1] not in ('𐙗','𐜙','𐜚') or w[i-1][3]!='integer' or not all(0x10600<=ord(u)<=0x1073f for u in w[i-2][1]):continue
  n=num(w[i-1]);tail=w[i+1][1] if i+1<len(w) else ''
  z={'𐝆':F(1,2),'𐝁':F(1,5),'𐝇𐝉':F(3,20)}.get(tail)
  o['intact_index_prefixes'].append([d['id'],t[0],w[i-2][2],n,t[2],tail,str(z),str(z/n)if z else None,(F(n,20)<=z<=F(n,10))if z else None])
o['334_prediction']=str(4*F(1,2))
o['J_controls']={k:dict(Counter(v[2]for v in o['624']if (k=='all' or not v[3])and (k!='KH6_other' or v[0]=='KH6')))for k in ['all','other','KH6_other']}
assert len(o['1/4']['all_three']) and sum(o['1/4']['overlaps_K2L'].get(k,0)for k in ['18/28/38','18/38'])==0
print(json.dumps(o,ensure_ascii=False,indent=1))
