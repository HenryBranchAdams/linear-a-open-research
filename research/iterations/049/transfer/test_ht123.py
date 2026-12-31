"""Critical branch arithmetic for one published account. Python 3.10+, stdlib.
See NOTES.md for the sources, doubtful signs and the continuous proofs.
All inputs are short analytical transcriptions, not independent observations.
"""
from fractions import Fraction as F
from itertools import combinations
import json

J, E = F(1, 2), F(1, 4)
C = J+E
O = [F(31), 31+J, F(16), F(15)]
Qbase = [8, 8, 4, 4]
masks = [r for k in range(5) for r in combinations(range(4), k)]
def total(entries, mask):
    return sum(entries[i] for i in mask)

def forced():
    # Hide the JE values and the tens of *308. Use only 0 <= each tail < 1.
    # A gap of at most one in OLIV is allowed. Digit candidates have a tail too.
    out = []
    for r in masks:
        if abs(total(O, r) - (93+J)) > 1:
            continue
        lo = total(Qbase, r)
        hi = lo + len(r)
        # [lo,hi) intersects (d-1,d+2) if they can agree within one.
        digits = [d for d in range(5, hi+2, 10) if lo < d+2 and hi > d-1]
        out.append(dict(rows=[i+1 for i in r], q_half_open=[lo,hi], tens_restored=digits))
    assert out == [dict(rows=[1,2,3,4], q_half_open=[24,28], tens_restored=[25])]
    return out

def account(name, k, x, s, h, *, y=None, t=C, m=0, z=6, extra_K=0):
    # k+y is a.4 KI. 4+s+m is the SA-RU quantity of *308.
    # t is the entire PU-*131a tail of *308. z is the KI ending to test.
    if y is None:
        y = x
    assert all(0 < f < 1 for f in [x,s,h,y,t,C])
    assert m >= 0 and extra_K >= 0
    q = [8+E,8+t,4+s+m,4+E]
    ki = [1+x,k+y,C,C]
    dQ = sum(q)-(25+h)
    dK = sum(ki)+extra_K-z
    # Corresponding reference identity, also valid for unlike .4/.5 signs.
    implied = 5+2*h-4*E-2*m+2*dQ+(k-2)+(x+y-2*s)+2*(C-t)
    assert implied == sum(ki)
    assert sum(O) == 93+J
    return dict(name=name, Q=q, KI=ki, missing_Q=m, extra_KI=extra_K, totals_tested=[93+J,25+h,z],
                totals_visible=[sum(O),sum(q),sum(ki)], signed_errors_with_additions=[0,dQ,dK],
                worst=max(abs(dQ),abs(dK)), exact=bool(dQ==dK==0))

def linked(k,h,z=6,m=0,t=C):
    # Treat H as specified, hide X everywhere, and solve the *308 column first.
    x = 1+h-2*E-t-m
    return account(f"shared X, k={k}, H={h}, closing KI={z}, m={m}, t={t}",k,x,x,h,t=t,m=m,z=z)

def branches():
    r = [
        account("GORILA main with Cash and Cash fractions as reported",0,F(9,20),F(1,20),F(3,10)),
        account("GORILA alternative 1+A, same fractions",1,F(9,20),F(1,20),F(3,10),y=F(1,20)),
        linked(0,F(1,3)), linked(2,F(1,3)), linked(2,F(1,3),z=5),
        linked(2,F(1,3),m=F(1,24)), linked(2,F(1,3),t=J), linked(2,F(1,3),t=E),
        linked(2,F(1,2)), linked(2,F(1,2),z=5),
        # Mathematical witnesses only. They do not propose readings.
        account("separate .5 A with .4 2+X",2,F(3,4),F(1,20),F(3,10)),
        account("hidden KI addition",2,F(1,12),F(1,12),F(1,3),extra_K=F(4,3)),
        linked(2,F(1,3),t=F(1,12)),
        account("balanced error at H=1/3",2,F(19,36),F(19,36),F(1,3)),
        account("small denominator loose fit",2,F(1,2),F(1,2),F(1,3)),
    ]
    assert r[3]['totals_visible']==[93+J,25+F(1,3),F(14,3)]
    assert [i for i,a in enumerate(r) if a['exact']]==[9,10,11,12]
    assert r[13]['worst']==F(4,9)
    # Dropping one part of t is insufficient for exact agreement at H=1/3.
    assert all(r[i]['totals_visible'][2]<6 for i in (6,7))
    return r

def ratios():
    need_X1=O[0]/3-(8+E)-1
    need_X2={f'k={k}': O[1]/3-(8+C)-k for k in (0,2)}
    assert need_X1==F(13,12) and list(need_X2.values())==[F(7,4),F(-1,4)]
    # Countermodel for the distinct 1+A .4 reading. Coefficients can then fit
    # the four rows, yet the KI ending still fails.
    a,b=F(5,2),F(35,6)
    wt=account("different a.4 sign, coefficient witness",1,F(109,140),F(13,20),F(9,10),y=F(13,20))
    assert O==[a*q+b*k for q,k in zip(wt['Q'],wt['KI'])]
    assert not wt['exact']
    return dict(three_to_one_X_row1=need_X1, three_to_one_X_row2=need_X2,
                unequal_coefficient_counterexample=dict(a=a,b=b,account=wt))

if __name__ == "__main__":
    print(json.dumps(dict(J=J,E=E,JE=C,OLIV=O,common_mask=forced(),branches=branches(),ratios=ratios()),
                     indent=2,default=str,ensure_ascii=False))
