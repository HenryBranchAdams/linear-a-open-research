"""Independent rational projection of all discrete KH rate assignments."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from typing import NamedTuple
from pathlib import Path
import sys
import csv
import io

HERE=Path(__file__).resolve().parent
SIZES=(18,28,38)
E_MAX=F(1,185)
E_MIN=F(3,1540)
MU=F(1,20)


class Window(NamedTuple):
    n:int
    p:int
    q:int
    r:int
    h:int
    lo:F
    hi:F
    mode:str

    def radius(self):
        return 10*self.r-3*self.p

    def T_slope(self,t):
        return F(10*t-7*self.p,self.radius())

    def B_slope(self):
        return F(10*self.q-4*self.p,self.radius())

    def witness(self,e=None):
        if e is None: e=(self.hi+self.lo)/2
        assert self.lo<e<self.hi
        n,p,q,r,h,*_=self
        a=F(2,5)-74*e
        u=MU-p*e/self.radius()
        v=MU+(10-p)*e/self.radius()
        b=(4-q)*u+q*v
        y=(n-h)*u+h*v-F(7,4)
        Llo=F(1,40)+e
        Lhi=F(3,40)+e/2
        if self.mode=="closed":l=y
        elif self.mode=="half":l=2*y/3
        else:l=(Llo+min(Lhi,y))/2
        c=y-l
        k=F(3,20)+e-l
        assert 0<a<F(2,5) and 0<l<k<F(1,8)
        assert 0<u<v and b==F(1,5)+self.B_slope()*e
        assert 74*(1-k-l)==F(125,2)+a
        assert (10-p)*u+p*v==F(1,2)
        assert (3-r)*u+r*v==k+l
        assert (n-h)*u+h*v==F(7,4)+l+c
        assert c>=0 and (c==0)==(self.mode=="closed")
        if self.mode=="half":assert 2*c==l
        for t in range(8):
            assert (7-t)*u+t*v==F(7,20)+self.T_slope(t)*e
        return a,b,k,l,c,u,v


def projection(n,mode="closed",fixed=True):
    """Every inequality is written as a + b*e > 0. Endpoints are open."""
    assert mode in ("closed","positive","half")
    factor=F(3,2) if mode=="half" else F(1)
    for p,q,r in product(range(11),range(5),range(4)):
        if fixed and 4*p!=10*q: continue
        d=10*r-3*p
        # r−3p/10 must be positive since e>0 and v>u.
        if d<=0:continue
        for h in range(n+1):
            a,b=F(n-35,20),F(10*h-n*p,d)
            planes=[
                (MU,F(-p,d)),                       # u>0
                (a-factor/40,b-factor)              # y>factor*(1/40+e)
            ]
            if mode!="positive":
                planes.append((factor*F(3,40)-a,factor/2-b))
            lo,hi=F(0),E_MAX
            for x,y in planes:
                if y>0:lo=max(lo,-x/y)
                elif y<0:hi=min(hi,-x/y)
                elif x<=0:hi=lo
            if lo<hi:
                w=Window(n,p,q,r,h,lo,hi,mode)
                for e in ((lo+hi)/2,(2*lo+hi)/3,(lo+2*hi)/3):
                    a0,b0,k,l,c,u,v=w.witness(e)
                    if fixed:assert 60*(1-b0)==48
                yield w


def merge(intervals):
    out=[]
    for a,b in sorted(intervals):
        assert a<b
        if out and a<out[-1][1]:
            out[-1]=(out[-1][0],max(out[-1][1],b))
        else: out.append((a,b))
    return out


def absolute_T(windows):
    radii=[]
    center=False
    for w in windows:
        for t in range(8):
            a=abs(w.T_slope(t))
            if a:radii.append((a*w.lo,a*w.hi))
            else:center=True
    return center,merge(radii)


def audit():
    exact=[w for n in SIZES for w in projection(n)]
    assert len(exact)==13 and {w.n for w in exact}=={38}
    for h,w in enumerate(exact):
        assert (w.p,w.q,w.r,w.h)==(5,2,2,h)
        assert w.lo==F(3,20*(77-4*h))
        assert w.hi==min(F(1,8*(39-2*h)),E_MAX)
    assert merge((w.lo,w.hi) for w in exact)==[(E_MIN,E_MAX)]
    assert absolute_T(exact)==(False,[(E_MIN,E_MAX),(3*E_MIN,7*E_MAX)])
    opened=[w for n in SIZES for w in projection(n,"positive")]
    assert len(opened)==195 and {w.n for w in opened}=={38}
    assert Counter((w.p,w.q,w.r) for w in opened)=={
        (0,0,1):39,(0,0,2):39,(0,0,3):39,(5,2,2):39,(5,2,3):39}
    assert absolute_T(opened)==(True,[(F(0),7*E_MAX)])
    half=[w for n in SIZES for w in projection(n,"half")]
    print("half-tail",Counter((w.n,w.p,w.q,w.r) for w in half),absolute_T(half))
    for mode in ["closed","positive","half"]:
        counts={n:sum(1 for _ in projection(n,mode)) for n in range(32,42)}
        print(mode,"without last digit",counts)
        if mode=="closed":
            assert {n for n,t in counts.items() if t}==set(range(33,41))
    for mode in ["closed","positive"]:
        free=[w for n in [18,28] for w in projection(n,mode,False)]
        assert {(w.n,w.p,w.r) for w in free}=={(28,3,1)}
        assert min(abs(w.B_slope())*w.lo for w in free)==F(1,260)
        assert min(w.B_slope()*w.lo for w in free if w.B_slope()>0)==F(1,65)
        print("B free",mode,merge((w.lo,w.hi) for w in free))
    witness=next(w for w in projection(28,"closed",False) if w.h==28 and w.q==1)
    assert witness.witness(F(1,480))==(F(59,240),F(47,240),F(3,32),F(7,120),0,F(7,160),F(31,480))
    # A single multiplier on SU/A626, preserving exact A, B, K, L,
    # c=0 and the same T across the three competing histories.
    for a in (F(1,20),F(1,6),F(1,4),F(39999,100000)):
        e=(F(2,5)-a)/74
        l,k=F(1,20),F(1,10)+e
        multiplier=1+F(20,3)*e
        if a==F(1,20):assert multiplier==F(229,222)
        assert 74*(1-k-l)==F(125,2)+a
        for n,h in [(18,9),(28,4),(38,28)]:
            u,v=(F(1,20),F(3,20)) if n<38 else (F(1,25),F(1,20))
            rate=u if n<38 else v
            assert (n-h)*u+h*v==F(7,4)+l
            assert 10*rate==F(1,2) and 4*rate==F(1,5)
            assert 3*rate*multiplier==k+l
            assert 7*rate*multiplier==7*(k+l)/3
            if n<38:assert u+13*v==2
    # A=2/5 gives an identical table with multiplier one.
    print("closed and positive",len(exact),len(opened))
    return exact+opened+half


def ledger():
    fields=list(Window._fields)+["a","b","k","l","c","u","v"]
    buf=io.StringIO()
    writer=csv.writer(buf,delimiter="\t",lineterminator="\n")
    writer.writerow(fields)
    for w in audit():
        writer.writerow([*w,*w.witness()])
    return buf.getvalue()


if __name__=="__main__":
    out=ledger()
    if len(sys.argv)>1:(Path(sys.argv[1])/"windows.tsv").write_text(out)
    else: assert out==(HERE/"windows.tsv").read_text()
