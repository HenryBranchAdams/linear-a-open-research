"""Campaign 051. Exact conditional hypotheses and sequence checks. Python 3.10+.
Pass the extracted 049 directory or run with ht16_inputs.json beside this script.
"""
import json,sys,itertools as it
from fractions import Fraction as Q
from pathlib import Path
here=Path(__file__).resolve().parent
if len(sys.argv)>1:
 root=Path(sys.argv[1])
 src=[d for d in map(json.loads,(root/'reader/annotated.jsonl').read_text().splitlines()) if d['genre']=='Tablet' and not d['lacuna_proxy']]
 # Fraction-only faces, no integers or supplementary marks, all quantities in the calibrated symbol set.
 data={}
 for d in src:
  w=[t[1] for t in d['tokens'] if t[1]!='\n']
  if not all(all(0x10600<=ord(c)<=0x1073f or c in '𐝁𐝃𐝄𐝆𐝇𐄁' for c in token) for token in w): continue
  if sum(t[3]=='fraction_group' for t in d['tokens'])>=4:data[d['id']]=w
 (here/'ht16_inputs.json').write_text(json.dumps(data,ensure_ascii=False,indent=1)+'\n')
else:data=json.loads((here/'ht16_inputs.json').read_text())
J,E,F=Q(1,2),Q(1,4),Q(1,8)
B=E*(E+F)/J
def fit(b,k=None,su=False):
 out=[]
 for p,q in it.product(range(11),range(5)):
  # 10l+p(k-l)=J, 4l+q(k-l)=b
  den=10*q-4*p
  if not den:
   if 10*b!=4*J:continue
   if su:lo=J/(10+p);hi=2*lo
   elif k and p<10:hi=k;lo=(J-p*k)/(10-p)
   else:raise ValueError('unconstrained')
  else:
   lo=(J*q-b*p)/den
   hi=lo+(10*b-4*J)/den
  if not 0<lo<hi<F or (k and k!=hi) or (su and 2*lo!=hi):continue
  candidates=[]
  for n in [18,28,38]:
   r=(1+J+E+lo-n*lo)/(hi-lo)
   if 0<=r<=n and r.denominator==1:candidates.append((n,int(r)))
  out.append((str(hi),str(lo),p,q,candidates))
 return out
print('AB54 ratio yields',B)
print('SU3 optional, allow arbitrary K',fit(B))
print('SU3 optional, K fixed',fit(B,Q(1,16)))
for b in [B,Q(1,5),Q(1,6),Q(7,36)]:
 print('SU3 required, B',b,fit(b,su=True))
assert fit(B,su=True)==[('1/16','1/32',6,2,[(38,19)])]
def get(w):
 vals={'𐝁':B,'𐝃':E,'𐝄':F,'𐝆':J,'𐝇':Q(1,16)}
 return [(i,w[i-1],sum(vals[c] for c in s)) for i,s in enumerate(w) if set(s)<=set(vals)]
print('Pure fraction comparison faces')
for name,w in data.items():
 q=get(w);tail=q[-4:]
 tight=all(a[0]+2==b[0] for a,b in zip(tail,tail[1:]))
 pair=[i for i,(a,b) in enumerate(zip(tail,tail[1:])) if a[1]=='𐘮' and b[1]=='𐜇']
 hits=[]
 for i in pair:
  if tail[i][2]*2==tail[i+1][2]==sum(r[2] for r in tail)/2:hits.append(i)
 print(name,' '.join(map(str,[v[2]for v in q])),'strict',tight,'pair',pair,'hits',hits)
for name in ['HT16','HT20']:
 q=get(data[name]);tail=q[-4:]
 vals=[v[2] for v in tail]
 i=next(j for j,v in enumerate(tail) if v[1]=='𐘮')
 perms=set(it.permutations(vals))
 print(name,'permutations of last four, fixed pair positions',len(perms),sum(2*t[i]==t[i+1]==sum(t)/2 for t in perms))
def choices(b):
 rows=fit(b)
 return sorted(set(n for *_,c in rows for n,_ in c))
print('3/16 rows and final fits',len(fit(B)),sum(bool(s[-1])for s in fit(B)))
print('3/16 positive tail candidates ignoring final size',[(k,l,n)for k,l,*_ in fit(B)for n in [18,28] if n*Q(k)>1+J+E])
from collections import Counter
for D in [16,36,60,120]:
 pool=sorted({Q(a,d)for d in range(1,D+1)for a in range(1,d)if 0<Q(a,d)<E and Q(a,d) not in [F,Q(1,5)]})
 print('Denominator',D,'excluding F,1/5',len(pool),Counter(tuple(choices(b))for b in pool))
 if D==16:print([(str(b),choices(b))for b in pool])
hi,lo=Q(5,64),Q(3,64)
assert 9*lo+hi==J and 4*lo==B and 12*lo+16*hi==1+J+E+lo+lo/3
assert B==F+Q(1,16) and B*2==E+F and 2*F==E
for n in [335,355]:
 assert n*Q(1,32)>9+J+E+B
# Positive ordered shares, no upper bound. Independent parity proof.
for n in (18,28,38):
 eligible=[]
 for p,q in it.product(range(11),range(5)):
  s=2*p-5*q
  if s<=0 or 3*s<=q:continue
  rhs=(115-3*n)*s+(n-1)*q
  if rhs<=4*n:eligible.append((s,q,Q(rhs,4)))
 if n==18:assert not eligible
 if n==28:assert set(eligible)=={(1,1,Q(29,2)),(2,0,Q(31,2))}
 if n==38:assert (2,2,19) in eligible
