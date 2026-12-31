"""Small inverse ration problem. All equalities and strict bounds rational. No approximations.
N in {18,28,38}. The variable unit digit is a specificity control, not a reading.
"""
from fractions import Fraction as Q
from itertools import product,combinations
from pathlib import Path
from collections import Counter
import json,runpy
p=next((a for a in Path(__file__).resolve().parents if (a/'corpus/discovery_snapshot.json').exists()),Path('recovered/Linear_A_Research_Current'))
m=runpy.run_path(str(p/'iterations/045/fractions/fraction_constraint_audit.py'))
J=Q(1,2)
def inv(n,e,t=10,s=4):
 f=e/2;v=1+J+e
 points={};lines=[]
 for x,z in product(range(t+1),range(n+1)):
  den=t*z-(n-1)*x
  if not den:
   if t*v==J*(n-1) and J<t*f:
    # L close to J/t, a small positive premium gives admissible K, L and B if s*J/t < E
    assert s*J<t*e
    lines.append((x,z))
   continue
  l=(J*z-v*x)/den;h=(t*v-J*(n-1))/den;k=l+h
  if not 0<l<k<f:continue
  for y in range(s+1):
   b=s*l+y*h
   if not b<e:continue
   assert t*l+x*h==J and n*l+z*h==v+l
   points.setdefault((k,l,b),[]).append((x,y,z))
 return points,lines
def constrain(k,l,b):
 e=Q(1,4); a=Q(1,8)-l; h=e+a
 vals=dict(K=k,L2=l,L3=2*l/3,L4=l/2,L6=l/3,J=J,E=e,F=e/2,B=b,A=a,H=h)
 vals['D']=Q(1,1009)
 # change a free D to sufficiently small prime until there is no D-specific equality
 for d in [1009,1013,1019]:
  vals['D']=Q(1,d)
  fails=[t for t in m['violations'](vals,True)if t['constraint']!='L_series']
  if not fails:return True
  if all(t.get('sign')!='D' and 'D'not in t.get('signs',[]) and 'D'not in t.get('phrase',[]) for t in fails):return False
 return False
ratios=sorted({Q(i,j) for i in range(2,7)for j in range(1,i)})
def dist(ps,e):
 tests={'all':lambda k,l,b:True,'3:2':lambda k,l,b:2*k==3*l,'L=1/24':lambda k,l,b:l==Q(1,24),'L=1/20':lambda k,l,b:l==Q(1,20),'K=1/16':lambda k,l,b:k==Q(1,16),'B=1/5':lambda k,l,b:b==Q(1,5),'B=1/6':lambda k,l,b:b==Q(1,6),'Schrijver':lambda k,l,b:(k,l,b)==(Q(1,16),Q(1,24),Q(1,6)),'Corazza':lambda k,l,b:(k,l,b)==(Q(1,10),Q(1,20),Q(1,5)),'small_rates':lambda k,l,b:k/l in ratios}
 counts={q:sum(f(*v)for v in ps)for q,f in tests.items()}
 if e==Q(1,4):
  ext=[v for v in ps if constrain(*v)]
  counts.update({'joint_grid_free':len(ext),'joint_grid_free_3:2':sum(2*k==3*l for k,l,b in ext)})
 rows=[]
 for (k,l,b),w in sorted(ps.items()):
  rows.append([str(k),str(l),str(b),w,constrain(k,l,b)if e==Q(1,4)else None])
 return dict(counts=counts,by_ratio={str(r):sum(k/l==r for k,l,b in ps) for r in ratios},rates=rows)
out={}
for e in (Q(1,4),Q(1,8)):
 cases={}
 for n in [18,28,38]:
  ps,lines=inv(n,e);assert not lines
  cases[n]=dist(ps,e)
  rev,segments=inv(n,e,4,10);assert not segments and not rev
  cases[n]['swapped']=len(rev)
 # specificity of reconstructing a count with final digit d and tens 1,2 or 3
 control={}
 for n in range(10,40):
  ps,lines=inv(n,e)
  control[n]=[len(ps),len(lines),sum(2*k==3*l for k,l,b in ps),sum(k/l in ratios for k,l,b in ps),int((Q(1,16),Q(1,24),Q(1,6))in ps)]
  if lines: # can test specific ratio directly even when underdetermined
   def explicit(r):
    ans=[]
    for x in range(11):
     l=J/(10+(r-1)*x);k=l*r
     z=(1+J+e-(n-1)*l)/(k-l)
     if not (0<l<k<e/2 and 0<=z<=n and z.denominator==1):continue
     for y in range(5):
      b=4*l+(k-l)*y
      if b<e:ans.append((k,l,b))
    return ans
   control[n][2]=len(explicit(Q(3,2)))
   control[n][3]=sum(len(explicit(r)) for r in ratios)
   control[n][4]=int((Q(1,16),Q(1,24),Q(1,6))in explicit(Q(3,2)))
 digits={k:[d for d in range(10) if any(sum(row[t] for t in idx)>0 for n,row in control.items()if n%10==d)]for k,idx in [('any',[0,1]),('3:2',[2]),('small',[3]),('fixed',[4])]}
 out[str(e)]=dict(cases=cases,control=control,possible_last_digits=digits)
print(json.dumps(out,indent=1))
