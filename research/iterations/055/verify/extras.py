"""Retrospective controls on the ending scan. Run here with Python 3."""
from ending import *
from fractions import Fraction as F
from random import Random
def exact(A,B):
 # Target ending set vs other endings. At most one RO counterpart per prefix.
 def group(w):return w.count('-'),w.split('-')[-2]
 hit=lambda w:split(w)[0]+'-ro' in B
 selected=lambda w:split(w)[1] in ('ru','re')
 out=[];mass={0:F(1)};observed=sum(selected(w) and hit(w) for w in A)
 for g,ws in itertools.groupby(sorted(A,key=group),key=group):
  W=list(ws);n=len(W);r=sum(map(selected,W));m=sum(map(hit,W))
  if min(r,m)==0: continue
  assert len(set(split(w)[0] for w in W if selected(w)))==r
  nxt=collections.Counter()
  hist=collections.Counter(len({split(w)[0] for w in selection if hit(w)}) for selection in itertools.combinations(W,r))
  for j,z in hist.items():
   prob=F(z,math.comb(n,r))
   for i,v in mass.items():nxt[i+j]+=prob*v
  out.append([g,n,r,m,sorted(W)]);mass=nxt
 tail=sum(x for j,x in mass.items() if j>=observed)
 return dict(observed=observed,tail=str(tail),prob=float(tail),strata=out)
def recode(A,B,N=19999):
 # Relabel only initial consonants of prefix signs. Preserve vowel and the ending under assessment.
 # The 50-sign set is incomplete. Treat invented syllables as misses, then rerun within rows of identical support.
 bases={s[:-1] for s in V if len(s)>1}
 by=collections.defaultdict(list)
 for c in sorted(bases):by[''.join(sorted(s[-1] for s in V if s[:-1]==c))].append(c)
 out={};rng=Random(558482);bs=bystem(B);ax=[(h.split('-'),s) for h,s in map(split,A)]
 for mode in ('all_rows','same_support'):
  gs=[sorted(bases)] if mode=='all_rows' else list(by.values())
  tot=collections.Counter();chosen=collections.Counter()
  choices=(itertools.product(*(itertools.permutations(g) for g in gs)) if mode=='same_support'
           else ([rng.sample(g,len(g)) for g in gs] for _ in range(N)))
  for aperm in choices:
   repl={'':''}
   for g,x in zip(gs,aperm):repl.update(zip(g,x))
   trans={s:repl[s[:-1]]+s[-1] for s in V}
   links=[]
   for h,s in ax:
    alt='-'.join(trans[l] for l in h)
    for t in bs.get(alt,[]):links.append((alt,s,t))
   one,two,z=scores(links)
   tot[max(one[0][0] if one else 0,two[0][0] if two else 0)]+=1
   chosen[len(z['ro']['ru']|z['ro']['re'])]+=1
  one=int(mode=='all_rows');den=one+sum(tot.values())
  out[mode]={'groups':gs,'scan':dict(sorted(tot.items())),'fixed':dict(sorted(chosen.items())),
             'tail_scan':(one+sum(v for i,v in tot.items() if i>=6))/den,
             'tail_fixed':(one+sum(v for i,v in chosen.items() if i>=6))/den}
 return out
def hold_stem(A,B):
 # Guess B ending from strongest A-ending association on other prefixes. No tie break. Count one per A word.
 x=pairs(A,B);acc=[];counts=collections.Counter()
 for w in A:
  h,s=split(w)
  ys=collections.Counter(t for g,r,t in x if g!=h and s==r)
  val=[t for t in ys if ys[t]==max(ys.values())]
  if len(val)!=1:continue
  v=h+'-'+val[0];acc.append([w,v,v in B])
  counts[s]+=1
 return dict(calls=acc,n=len(acc),hit=sum(r[2] for r in acc),n_base_ro=sum(split(r[0])[0]+'-ro' in B for r in acc),by_s=counts)
def left(A,B):
 ia=[w for w in A if split(w)[1] not in ('ru','re','ro')]
 ib=[w for w in B if split(w)[1]!='ro']
 return dict(n=[len(ia),len(ib)],**summarize(pairs(ia,ib)))
def drop(A,B):
 x=pairs(A,B);out=[]
 for h,s,t in x:
  if t!='ro' or s not in ('ru','re'):continue
  ranked=scores([v for v in x if v[0]!=h])[1]
  out.append([h, [v for v in ranked if v[0]==ranked[0][0]]])
 return out
if __name__=='__main__':
 o=long(json.loads((here/'other.json').read_text()))
 res=dict(exact=exact(a,k),left=left(a,k),other=summarize(pairs(a,o)),other_n=len(o),held=hold_stem(a,k),drop=drop(a,k),recode=recode(a,k))
 (here/'extra.json').write_text(json.dumps(res,indent=2)+'\n')
 print('exact',res['exact']['tail'],'left',res['left']['two'][:4],res['left']['other_same_consonant_o'],'other',len(o),res['other']['obs'])
 print('held',res['held']['n'],res['held']['hit'],res['held']['n_base_ro']);print(res['drop']);print(res['recode'])
