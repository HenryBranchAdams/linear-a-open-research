"""Recompute from a.tsv, ab.tsv, knossos.tsv. No external packages."""
from collections import defaultdict, Counter
from itertools import permutations, product, combinations
from math import perm, factorial, comb, prod
from fractions import Fraction as F
import csv
from pathlib import Path

def read(name):
    with Path(__file__).with_name(name+'.tsv').open(encoding='utf8') as f:
        return list(csv.DictReader(f,delimiter='\t'))

word=lambda x:tuple(x.split('-'))
label='-'.join
arows=read('a')
B={word(r['name']):r for r in read('knossos')}
AB={r['label']:r['id'] for r in read('ab')}
A=defaultdict(list)
for r in arows: A[word(r['labels'])].append(r['id'])
reachable={w for w in B if set(w)<=AB.keys()}
known=set(A)&B.keys()
print('A tokens, types, lengths',len(arows),len(A),sorted(Counter(map(len,A)).items()))
print('B types, reachable',len(B),len(reachable))
print('reachable',sorted(map(label,reachable)))
for w in sorted(known): print('exact',label(w),A[w],B[w]['group'])
print('Extended A groups after removing all exact-match records')
removed={o for w in known for o in A[w]}
scrubbed={a for a in A if set(A[a])-removed}
print('Excluded',sorted(removed),'remaining',len(scrubbed),'types')
for w in sorted(B):
    for x in sorted(scrubbed):
        if len(x)>len(w) and w[:-1]==x[:len(w)-1]:print('extension',label(w),label(x),A[x])
print('Word-final I-JA',sorted(label(w) for w in A if w[-2:]==('I','JA')))
print('Single-sign non-identities')
for w in sorted(B):
    for x in sorted(A):
        if len(x)==len(w) and sum(a!=b for a,b in zip(x,w))==1:
            print(label(w),label(x),A[x])

def convolve(a,b):
    y=Counter()
    for i,p in a.items():
        for j,q in b.items():y[i+j]+=p*q
    return y

def inversion(m):
    """m[h]=E[binomial(N,h)]. Binomial inversion gives P(N=y)."""
    dist=Counter()
    for h,n in m.items():
        for y in range(h+1):dist[y]+=(-1)**(h-y)*comb(h,y)*n
    assert sum(dist.values())==1 and all(v>=0 for v in dist.values())
    return dist

def column_null(Bset,aset,stem=False):
    """Shuffle B columns independently within length. Optional joined stems.
    Counts matching rows, so duplicate rows after shuffling can both score.
    This upper-bounds the tail for distinct hits."""
    dist=Counter({0:F(1)})
    for n in sorted(set(map(len,Bset))):
        form=lambda w: (w[:-1],w[-1]) if stem else w
        rows=[form(w) for w in Bset if len(w)==n]
        N=len(rows)
        columns=list(map(Counter,zip(*rows)))
        choices=[form(w) for w in sorted(aset) if len(w)==n and all(col[v] for col,v in zip(columns,form(w)))]
        # For h matches assigned to h distinct row slots, a vector of pattern
        # multiplicities m uses (N)_h / prod m_j! slots. Its probability in
        # each column is prod (count_v)_(uses_v) / (N)_h.
        moments=Counter()
        def visit(idx,h,ways,used):
            if idx==len(choices):
                moments[h]+=F(ways,perm(N,h)**(len(columns)-1))
                return
            row=choices[idx]
            left=[col[v]-u[v] for col,v,u in zip(columns,row,used)]
            for m in range(min(left)+1):
                next_ways=ways*F(prod(perm(k,m) for k in left),factorial(m))
                visit(idx+1,h+m,next_ways,[u+Counter({v:m}) for v,u in zip(row,used)])
        visit(0,0,F(1),[Counter() for _ in columns])
        dist=convolve(dist,inversion(moments))
    return dist

def order_null(Bset,aset):
    dist=Counter({0:F(1)})
    for w in sorted(Bset):
        p=F(sum(y in aset for y in permutations(w)),factorial(len(w)))
        dist=convolve(dist,Counter({0:1-p,1:p}))
    return dist

def signs_null(Bset,aset,by):
    """Exact shared bijection, one shuffle per sign family (applies also to
    repeated signs). Freeze exceptional signs. Count distinct matching names."""
    key=lambda s: (s[:-1] if by=='onset' else s[-1]) if s.isalpha() and len(s)<=2 else s
    fam=Counter(map(key,AB))
    opts=[]
    for b in sorted(Bset):
        opts.append([a for a in sorted(aset) if len(a)==len(b) and all(key(x)==key(y) for x,y in zip(a,b))])
    tasks=[(b,possible) for b,possible in zip(sorted(Bset),opts) if possible]
    moments=Counter()
    def visit(i,h,assignment):
        if i==len(tasks):
            counts=Counter(map(key,assignment))
            moments[h]+=F(1,prod(perm(fam[k],v) for k,v in counts.items()))
            return
        visit(i+1,h,assignment)
        w,possible=tasks[i]
        for x in possible:
            d=assignment.copy()
            for b,a in zip(w,x):
                if (b in d and d[b]!=a) or (b not in d and a in d.values()):break
                d[b]=a
            else: visit(i+1,h+1,d)
    visit(0,0,{})
    return inversion(moments)

def tail(dist,k):return sum(p for j,p in dist.items() if j>=k)
def summary(models):
    for name,dist in models:
        print(name,'E',round(float(sum(k*p for k,p in dist.items())),6),'tails for 1/2/3',*[f'{float(tail(dist,n)):.8g}' for n in (1,2,3)],'exact',*[str(tail(dist,n)) for n in (1,2,3)])
for case,aset in [('base',set(A)),('read RA',set(A)-{word('SU-KI-RI-TA')}|{word('SU-KI-RA-TA')}),('drop PR',set(A)-{word('SE-TO-I-JA')}),('both',set(A)-{word('SU-KI-RI-TA'),word('SE-TO-I-JA')}|{word('SU-KI-RA-TA')})]:
    print(case,'observed',len(aset&B.keys()))
    summary([('positions (46)',column_null(B,aset)),('positions (17)',column_null(reachable,aset)),('ends (17)',column_null(reachable,aset,True)),('within words (17)',order_null(reachable,aset)),('fixed onset (17)',signs_null(reachable,aset,'onset')),('fixed vowel (17)',signs_null(reachable,aset,'vowel'))])
print('Group b conditional on length')
for pool in (set(B),reachable):
    p=F(1)
    for n,k in sorted(Counter(map(len,known)).items()):
        names=[b for b in pool if len(b)==n]
        good=sum(B[b]['group']=='b' for b in names)
        print(n,k,good,len(names))
        p*=F(comb(good,k),comb(len(names),k))
    print(float(p),p)
