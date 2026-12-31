"""C049 P15. Exact conditional composition, on multiple grids. No assignment is a historical inference."""
import json
from fractions import Fraction as Q
def counts(n,relax):
 # unit = n. J fixed independently at half. C+E=1, D+F=1/2.
 j=n//2
 out={k:dict(designs=0,total=0,ge_six=0,bare_six=0,example=None) for k in ['one_match','at_most_double','double','free']}
 for e in range(1,j):
  c=n-e
  for f in range(1,j):
   d=j-f
   if relax!='no_EF_add' and d!=e+f: continue
   if relax!='no_order' and e<=f: continue
   assert 7*n+3*j+c+e+4*n+2*j+d+f==15*n
   for h in range(1,(n if relax=='no_H_bound' else j+1)):
    t=n+h-2*e-(e if relax=='no_J' else c)
    if not 0<t<n: continue
    target=3*n-2*c # x+y needed in KI-RO
    assert 24*n+2*e+(e if relax=='no_J' else c)+t==25*n+h
    for name,a in out.items():
     a['designs']+=1
     lim=min(n-1,2*t) if name=='at_most_double' else n-1
     if name=='double':
      if 2*t>=n:continue
      lo=hi=loy=hiy=2*t
     elif name=='one_match':lo=hi=t;loy=1;hiy=lim
     else:lo=loy=1;hi=hiy=lim
     a['total']+=(hi-lo+1)*(hiy-loy+1)
     for x in range(lo,hi+1):
      y=max(loy,target-x)
      if y>hiy:continue
      a['ge_six']+=hiy-y+1
      a['bare_six']+=int(target==x+y)
      if a['example']==None:
       a['example']={k:str(Q(v,n)) for k,v in zip(['J','E','F','C','D','H','t','x','y','K'],[j,e,f,c,d,h,t,x,y,3*n+2*c+x+y])}
 return out
out={str(n):{r:counts(n,r) for r in ['base','no_order','no_H_bound','no_EF_add','no_J']} for n in (24,48,96)}
for t in out.values():
 assert all(t['base'][k]['ge_six']==0 for k in ('at_most_double','double','one_match'))
 assert t['base']['free']['ge_six']>0
 assert all(v['double']['ge_six']>0 for k,v in t.items() if k!='base')
s=[]
for h in (Q(1,7),Q(1,9),Q(1,8),Q(1,3)):
 for ej in (True,False):
  a=h-Q(1,4) if ej else h+Q(1,4)
  x=2*a
  s.append(dict(H=str(h),EJ=ej,required_t=str(a),required_X=str(x),K=str(Q(9,2)+2*x) if 0<x<1 else None))
print(json.dumps(dict(grids=out,diagnostic_E_quarter_m_zero_X_double_t=s),indent=1))
