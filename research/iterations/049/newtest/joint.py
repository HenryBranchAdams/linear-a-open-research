"""Exact checks of selected branches. The symbolic proof is in JOINT.md."""
from fractions import Fraction as F
import json
from itertools import product
J=F(1,2)
E=F(1,4)

def fit(m,D,second=True,cap=True,link=True):
    # m is the count for the DD entry. The second HT count is 11 if used.
    # Solve these rows first, leaving no denominator or sign grid to choose.
    assert m*J!=20*D
    out=[]
    for p,a in product(range(11),range(m+1)):
        det=m*p-10*a
        if not det:
            continue
        x=(m*J-20*D)/det
        l=(2*D*p-J*a)/det
        k=l+x
        if not 0<l<k or (cap and not k<F(1,8)):
            continue
        b=(J-11*l)/x
        if second and not (0<=b<=11 and b.denominator==1):
            continue
        assert 10*l+p*x==J and m*l+a*x==2*D
        for n in (18,28,38):
            for r in range(n+1):
                sign=n*l+r*x-1-J-E
                if (sign!=l if link else not 0<sign<F(1,8)):
                    continue
                Bs={q:str(4*l+q*x) for q in range(5) if 4*l+q*x<E}
                if Bs:
                    out.append(dict(K=str(k),lower=str(l),symbol_L2=str(sign),
                                    p=p,a=a,b=int(b) if second else None,n=n,r=r,B_by_q=Bs))
    return out

if __name__=='__main__':
    base=fit(11,F(1,6))
    assert base==fit(11,F(1,6),cap=False)
    assert len(base)==len(fit(11,F(1,6),second=False,cap=False))==1
    rival=fit(11,F(1,6),second=False,link=False)
    rival=[v for v in rival if v['p']==3 and v['a']==1 and v['r'] in {15,13,10}]
    assert {(v['n'],v['r'],v['symbol_L2']) for v in rival}=={(18,15,'5/92'),(28,13,'1/12'),(38,10,'5/276')}
    print(json.dumps({
        'selected_counterexamples_if_both_relaxed':rival,
        'baseline':base,
        'no_cap_no_second_11':fit(11,F(1,6),second=False,cap=False),
        'first_count_10':fit(10,F(1,6)),
        'D_1over5':fit(11,F(1,5)),
        'D_3over14':fit(11,F(3,14)),
        'L2_free_below_1over8':fit(11,F(1,6),link=False)
    },indent=2))
