"""HT24. Enumerate the small candidate space; no libraries outside Python standard library.
Run python3 ht24.py > results.json. Units printed as fractions are exact.
Published and inferred inputs documented in REPORT.md. No input text is silently emended.
"""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
import json

J = Q(1,2)
B = (Q(7,4), Q(7,4), Q(1))
C = 10
targets = tuple(C*v for v in B)
N = 45
assert sum(targets) == N
def subsets(a):
    return [sum((v for v,include in zip(a,mask) if include),Q(0))
            for mask in product((0,1),repeat=len(a))]
def whole_assignments(a,b):
    # Canonicalize exchangeable first and second equal target slots by first occurrence.
    for codes in product(range(3),repeat=len(a)):
        if len(set(codes))<3 or codes.index(0)>codes.index(1): continue
        if all(sum(v for v,i in zip(a,codes) if i==k)==x for k,x in enumerate(b)):
            yield ''.join('ABC'[i] for i in codes)
def intact_ordered(a,b):
    for i,j in combinations(range(1,len(a)),2):
        if (sum(a[:i]),sum(a[i:j]),sum(a[j:]))==b: yield [i,j]
def headings(a):
    return [sum(a[:4]),a[4],a[5]]
def integer_accounts(a):
    return all(v==int(v) for v in headings(a))
def fmt(a):
    return ', '.join(str(v) for v in a)
def completions(grid=2,extras=False):
    # Total of 45 bounds stray tens at a1 or a3, imposes positive last rows.
    for i,k in product(range(2 if extras else 1),repeat=2):
        r1,r3=6+10*i,9+J+10*k
        for tt in range(10*grid,24*grid):
            t=Q(tt,grid)
            residual=N-r1-t-r3-6
            if residual<=0: continue
            assert (residual*grid).denominator==1
            for xx in range(1,int(residual*grid)):
                x=Q(xx,grid)
                yield (r1,t,r3,6,x,residual-x)
def enumerate_models(grid,extras):
    ct=0
    integer_rows=0
    ordered=[]
    integer_by_T={}
    for a in completions(grid,extras):
        ct+=1
        integer_rows+=all(v==int(v) for v in a)
        if integer_accounts(a):
            key=fmt(a[:4])
            integer_by_T[key]=integer_by_T.get(key,0)+1
        for b in sorted(set(permutations(targets))):
            for cuts in intact_ordered(a,b):
                ordered.append(dict(rows=a,targets=b,cuts_after=cuts,heading_totals=headings(a)))
    return dict(grid=grid,extra_tens_allowed=extras,tuples=ct,all_rows_integer=integer_rows,
                whole_tokens_by_heading=integer_by_T,whole_lots_consecutive=ordered)
def ki_case():
    # Del Freo 2020 p. 58 n. 16 applied to the entire initial group.
    T=sum(targets[:2])-6-(9+J)-6
    a=[6,T,9+J,6]
    sums=sorted(subsets(a))
    bound=min(abs(x-targets[0]) for x in sums)
    # Exact split witness, yielding both equal totals in order.
    left=[6,T-bound,0,0]
    right=[0,bound,9+J,6]
    assert [i+j for i,j in zip(left,right)]==a and sum(left)==sum(right)==targets[0]
    assert T==Q(27,2) and bound==2
    return dict(initial_lots=a,subset_sums=sums,nearest_gap=bound,
                witness=[left,right],last_pair_sum=targets[2])
def fixed_T():
    # Drop order only. T=10, no missing tens. No other half-grid restrictions
    # are needed when two unknowns must be assigned to distinct targets.
    observed=[6,10,9+J,6]
    out={}
    for a in completions():
        if a[1]!=10: continue
        groups=list(whole_assignments(a,targets))
        if groups: out[fmt(a[4:])]=groups
    assert set(out)=={'2, 23/2','23/2, 2','11/2, 8','8, 11/2'}
    # If both missing amounts go to one group, the two others must be
    # attained by disjoint subsets of observed. No observed subset gives 17.5.
    assert targets[0] not in subsets(observed)
    return out
def equal_lot_rivals():
    alternatives=[]
    for r1,r3 in [(16,9+J),(6,19+J)]:
        for t2 in range(20,40):
            t=Q(t2,2)
            a=[r1,t,r3,6]
            if sum(a)/2 in subsets(a):
                alternatives.append(dict(rows=a,paired_sum=sum(a)/2,
                                         factor_to_35=35/sum(a)))
    # If t can be >=20 there is a singleton exception.
    assert 21+J in subsets([6,9+J,6])
    return alternatives
def width_check():
    # Drawing spans at pdftoppm -scale-to 1570. Each span is x_right-x_left,
    # approximated to a few pixels. No transfer of true scribal limits assumed.
    avail=510-391
    length={"W":305-246,"W ME":362-246}
    tails={"10":0, "11J via HT8a":407-370,"13J via HT8a":501-473}
    return [dict(tail=t,following=s,available=avail,ink_span_plus_no_gap=w+u,
                 room_left=avail-w-u) for s,w in length.items() for t,u in tails.items()]
if __name__=='__main__':
    runs=[enumerate_models(g,extra) for g in [2,4] for extra in (False,True)]
    for m in runs:
        assert not m['all_rows_integer']
        assert len(m['whole_lots_consecutive'])==1
        assert m['whole_lots_consecutive'][0]['rows']==(6,Q(23,2),9+J,6,2,10)
    print(json.dumps(dict(KI=ki_case(),models=runs,fixed_T_unordered=fixed_T(),
        stress_hidden_tens_without_closure=equal_lot_rivals(),width_examples=width_check()),
        indent=2,default=str))
