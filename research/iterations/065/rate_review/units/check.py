"""Run all literal-unit checks."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import direct,plain,fixed,shared

HERE=Path(__file__).resolve().parent

def singleton():
    # KH 6 and KH 7a fix x/D=1/20 and v/D=1/2. Closure leaves n=18.
    seen=[]
    L=F(1,20)
    for r,z in product(range(4),range(15)):
        W=F(3+9*r,5)
        U=F(14+9*z,40)
        if W<=U:continue
        d=L/(W-U)
        s=d*W
        k=d*U
        a=F(23,2)-74*s
        if not (0<d<=1 and 0<a<F(2,5) and L<k<F(1,8)):continue
        def mix(n,h):return F(n+9*h,20)*d
        assert mix(1,1)==d/2 and mix(10,0)==d/2 and mix(4,0)==d/5
        assert mix(3,r)==s/4 and mix(14,z)==2*k and mix(18,2)==(F(7,4)+L)*d
        assert s==k+L and 74*(1-s)==F(125,2)+a
        seen.append((r,z,d,s,k,a))
    assert seen==[(2,11,F(2,55),F(42,275),F(113,1100),F(109,550))]


def pair_bounds():
    # A common solution with the plain challenge would require a
    # positive integer between these two strict rational bounds.
    for w,step in product(range(1,5),(10,20)):
        lo=F(step*w,12)
        hi=F(115*step*w,1316)
        assert lo<hi and not any(lo<g<hi for g in range(1,39))
    # A closed triple would have to include the 18/38 pair.
    assert not any(y<plain.HI/2 for p,q,x,v,y,hh in shared.proposals((18,38)))


def verify():
    assert __debug__
    singleton()
    pair_bounds()
    direct.verify()
    assert fixed.render()==(HERE/"fixed.tsv").read_text()
    assert shared.render()==(HERE/"shared.tsv").read_text()
    print("PASS literal measures, joint histories and singleton")

if __name__=="__main__":verify()
