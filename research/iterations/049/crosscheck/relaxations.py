"""P07 exact hypothetical witnesses. This script verifies identities, not readings.
Run with Python 3.8+ from any directory. Only the standard library is used.
"""
from fractions import Fraction as Q
import json

def witness(name, *, E="1/4", J="1/2", x="1/12", x1=None, x2=None, u=None,
            v=None, k=2, m=0, n=0, expect="14/3", hypothesis):
    E, J, x, x1, x2, m, n = map(Q, (E, J, x, x1 or x, x2 or x, m, n))
    U = J+E if u is None else Q(u)
    V = J+E if v is None else Q(v)
    assert 0<=k<=2 and min(m,n)>=0 and min(E,J,x,x1,x2,U,V)>0
    goods = [8+E,8+V,4+x+m,4+E]
    ki = [1+x1,k+x2,U,U]
    K = sum(ki)+n
    H = sum(goods)-25
    d = (x1+x2)/2-x+U-V
    assert K==Q(expect) and H==(K-3-k-n)/2+2*E+m-d
    assert (J+H<1)==(d+n/2 > J+(K-5-k)/2+2*E+m)
    if K>=6:
        assert H>=Q(1,2)+2*E+m-d-n/2
        if J+H<1:
            assert d+n/2>J-Q(1,2)+2*E+m
        if x1==x2==x and U==V and n==0:
            assert H>Q(1,2) and (J<H or J+H>1)
            if U==J+E and x<1:
                assert J+H>1
    return {"case":name, "assumption":hypothesis, 
            "J":str(J),"E":str(E),"X_KI":[str(x1),str(x2)],"X_308":str(x),
            "JE_KI":str(U),"EJ_308":str(V),"k":k,"m_extra_308":str(m),
            "n_extra_KI":str(n),"d":str(d),"goods_rows":list(map(str,goods)),
            "KI_rows":list(map(str,ki)),"goods_total":str(sum(goods)),
            "H":str(H),"K":str(K),"J_plus_H":str(J+H),
            "J_ge_H":J>=H,"proper_additive_JH":0<J+H<1,
            "proper_H":0<H<1, "proper_Xs":max(x1,x2,x)<1}

cases = [
    witness("published example",hypothesis="Montecchi 2019 p.147 illustration, X branch"),
    witness("five at boundary",x="1/4",expect=5,
            hypothesis="Keep conventional J and E. Bare five requires J+H=1 at k=2 and m=0"),
    witness("five with changed E",E="1/8",x="3/8",expect=5,
            hypothesis="Alter E, leaving other signs outside this test unfixed"),
    witness("six at boundary",x="3/4",expect=6,
            hypothesis="For conventional J and E, bare six forces H=1 at k=2 and m=0"),
    witness("overflow",J="5/6",E="1/12",x="7/12",expect=6,
            hypothesis="Uncalibrated countermodel if JH may overflow, J still exceeds H"),
    witness("improper X",J="1/4",E="1/16",x="19/16",expect=6,
            hypothesis="Uncalibrated countermodel if X>1 and descending JH order is waived"),
    witness("equal atomic pairs",J="1/4",E="1/16",x="11/16",u="13/16",v="13/16",expect=6,
            hypothesis="Equal non-additive JE and EJ, proper additive JH, reversed JH order"),
    witness("split X",x1="3/4",x2="3/4",expect=6,
            hypothesis="KI and *308 have different X values. KI X equals JE so this relaxes economy too"),
    witness("split X plus continuation",x1="13/16",x2="13/16",expect="49/8",
            hypothesis="Different X between columns and 6 + 1/8 continuation"),
    witness("single J ignored",x="3/4",v="1/4",expect=6,
            hypothesis="Removing only J from EJ still yields J+H=1"),
    witness("strong asymmetry",x="13/16",v="1/8",expect="49/8",
            hypothesis="EJ assigned 1/8 rather than its sum, JE still 3/4, with 6 + 1/8 continuation"),
    witness("extra KI",n="4/3",expect=6,
            hypothesis="A missing 4/3 outside the four KI entries with the published example values"),
]
assert [r["case"] for r in cases if Q(r["K"])>=6 and r["J_ge_H"] and r["proper_additive_JH"]]==[
    "split X", "split X plus continuation", "strong asymmetry", "extra KI"]
print(json.dumps(cases,indent=2))
