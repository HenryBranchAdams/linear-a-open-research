"""P26. Exact open rational polyhedra after equality elimination, excluding finite hyperplanes.
The test with KI-RO above six is strict. Union it with equality for a lower limit.
"""
import itertools as it, json, runpy
from pathlib import Path
from fractions import Fraction as R
from math import lcm,gcd
p=next((a for a in Path(__file__).resolve().parents if (a/'corpus/discovery_snapshot.json').exists()),Path('recovered/Linear_A_Research_Current'))
m=runpy.run_path(str(p/'iterations/045/fractions/fraction_constraint_audit.py'))
def c(x): return (0,0,0,0,0,R(x))
def mul(x,a):return tuple(x*y for y in a)
def plus(*terms):return tuple(map(sum,zip(*terms)))
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def canon(row):
 q=lcm(*(R(k).denominator for k in row))
 v=tuple(int(k*q) for k in row);g=gcd(*v) or 1
 return tuple(k//g for k in v)
def ev(v,s):return sum(x*y for x,y in zip(v,s+(1,)))
def feasible(rows,bad,eq,n):
 # Return one rational point or None. All inequalities >0. All bad forms != 0.
 rows={q for q in rows if any(q[:-1]) or q[-1]<=0}
 bad={q for q in bad if any(q[:-1]) or q[-1]==0}
 eq={q for q in eq if any(q)}
 if any(not any(q[:-1]) for q in rows|bad|eq):return
 if n==0: return ()
 piv=next((q for q in sorted(eq) if q[0]),None)
 if piv:
  if piv[0]<0:piv=mul(-1,piv)
  def proj(q):return canon(minus(mul(piv[0],q[1:]),mul(q[0],piv[1:]))) if q[0] else q[1:]
  s=feasible(set(map(proj,rows)),set(map(proj,bad)),set(map(proj,eq)),n-1)
  if s is None:return
  a=-ev(piv[1:],s)/R(piv[0])
 else:
  lo=[t for t in rows if t[0]>0];hi=[t for t in rows if t[0]<0]
  reduced={t[1:]for t in rows if not t[0]}
  for l,h in it.product(lo,hi):
   reduced.add(canon(plus(mul(l[0],h[1:]),mul(-h[0],l[1:]))))
  s=feasible(reduced,{q[1:]for q in bad if not q[0]},{q[1:]for q in eq},n-1)
  if s is None:return
  def b(v):return -ev(v[1:],s)/R(v[0])
  L=max(map(b,lo));U=min(map(b,hi))
  assert L<U
  reject={b(q)for q in bad if q[0]}
  a=next((L+(U-L)/r for r in range(2,len(reject)+3)if L+(U-L)/r not in reject))
 ret=(a,)+s
 assert all(ev(q,ret)>0 for q in rows) and all(ev(q,ret)!=0 for q in bad) and all(ev(q,ret)==0 for q in eq)
 return ret
def run(n,u,ej,mode,size):
 j=R(1,2);e=R(3-n-2*u,8);f=e/2
 if e<=0:return {}
 B,D,K,L,A=[tuple(int(i==k) for i in range(6)) for k in range(5)]
 H=plus(A,c(3*e+ej*j-1))
 v=dict(J=c(j),E=c(e),F=c(f),A=A,H=H,B=B,D=D,K=K,L2=L,L3=mul(R(2,3),L),L4=mul(R(1,2),L),L6=mul(R(1,3),L))
 rows=[v[x] for x in ('A','B','K','L2','H','D')]
 rows.extend([minus(v[x],v[y])for x,y in m['ORDER']])
 rows.append(minus(c(R(1,4)),D))
 eq=[]
 if mode=='eq':eq.append(minus(mul(2,A),c(1-e)))
 if mode=='gt':rows.append(minus(mul(2,A),c(1-e)))
 # 'free' chooses X=1-E independently of A. Local KI-RO then sums to 6.
 # 'same' chooses X=A, too small even at A=J.
 if mode=='same':rows.append(minus(A,c(1-e)))
 extra=[minus(H,K)]
 bad=[minus(a,b)for a,b in it.combinations(v.values(),2)]
 for comb in m['COMBOS']+[('H','K')]:
  t=plus(*(v[k] for k in comb))
  extra.append(minus(c(1),t))
  bad.extend(minus(t,x) for x in v.values())
 base={canon(q)for q in rows};full=base|{canon(q)for q in extra}
 bad={canon(q) for q in bad}
 ans={}
 for z in it.combinations_with_replacement(v,size):
  fill=plus(*(v[k]for k in z))
  target=minus(plus(A,L,fill),c(1-2*e-f))
  E={canon(t) for t in eq+[target]}
  sol=feasible(base,set(),E,5)
  if sol is None:continue
  opt=feasible(full,bad,E,5)
  s=opt or sol
  vals={k:ev(w,s)for k,w in v.items()}
  X=1-e if mode=='free' else (vals['A'] if mode=='same' else 2*vals['A'])
  ki=4+2*e+2*X
  assert 11+u+(5+n)*j+3*e+2*f==15
  assert (1+j)*(2+e)==3+e+f
  assert 24+3*e+ej*j+vals['A']==25+vals['H']
  assert 17+2*j+2*e+f+vals['A']+vals['L2']+1+ev(fill,s)==20
  assert ki>6 if mode=='gt' else ki==6
  if opt:
   assert not any(t['constraint']!='L_series' for t in m['violations'](vals,True))
  vals.update(X=X,KI=ki)
  ans['+'.join(z)]=dict(example={k:str(x)for k,x in vals.items()},expanded=bool(opt))
 return ans
out=[]
for u,ej,mode,size in [(0,1,'eq',1),(0,1,'gt',1),(0,1,'free',1),(0,1,'same',1),(1,1,'eq',1),(0,0,'eq',1),(0,1,'eq',2)]:
 for n in (0,1,2):
  z=run(n,u,ej,mode,size)
  out.append(dict(n=n,u=u,ej=ej,mode=mode,size=size,fills=z,strict=[k for k,x in z.items()if x['expanded']]))
print(json.dumps(out,indent=1))
