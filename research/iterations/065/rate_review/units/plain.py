"""Projection of the plain-*303 challenge onto S, with exact quadratic witnesses."""
from fractions import Fraction as F
from math import isqrt,lcm,gcd
from collections import Counter
from itertools import product
from typing import NamedTuple
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
LO,HI,TRIAL=F(3,20),F(23,148),F(229,1480)
B=F(1,5)
CAP=F(1,8)
SIZES=(18,28,38)
THETAS=(F(0),F(1,2),F(1))


class Quad:
    """Single quadratic extension for substitution in the original equations."""
    def __init__(self,a,b,d):
        self.a,self.b,self.d=F(a),F(b),d

    def __str__(self):
        if not self.b:return str(self.a)
        return f"{self.a}+({self.b})sqrt({self.d})"

    def parts(self,t):
        if isinstance(t,Quad):
            assert t.d==self.d
            return t.a,t.b
        return F(t),F(0)

    def __add__(self,t):
        x,y=self.parts(t)
        return Quad(self.a+x,self.b+y,self.d)
    __radd__=__add__

    def __neg__(self):
        return Quad(-self.a,-self.b,self.d)

    def __sub__(self,t):return self+(-t)
    def __rsub__(self,t):return (-self)+t

    def __mul__(self,t):
        x,y=self.parts(t)
        return Quad(self.a*x+self.d*self.b*y,self.a*y+self.b*x,self.d)
    __rmul__=__mul__

    def __rtruediv__(self,t):
        norm=self.a**2-self.d*self.b**2
        return Quad(self.a/norm,-self.b/norm,self.d)*t

    def __truediv__(self,t):
        return self*(1/t if isinstance(t,Quad) else F(1,t))

    def sign(self):
        a,b,d=self.a,self.b,self.d
        if not b:return int(a>0)-int(a<0)
        if a>=0 and b>0:return 1
        if a<=0 and b<0:return -1
        return 1 if (a*a>b*b*d)==(a>0) else -1

    def __lt__(self,t):return (self-t).sign()<0
    def __le__(self,t):return (self-t).sign()<=0
    def __gt__(self,t):return (self-t).sign()>0
    def __ge__(self,t):return (self-t).sign()>=0
    def __eq__(self,t):return (self-t).sign()==0

    def bracket(self,bits):
        k=isqrt(self.d << (2*bits))
        return sorted(self.a+self.b*F(i,1<<bits) for i in (k,k+1))


def roots(poly):
    """All real roots. Use primitive integer coefficients to deduplicate roots."""
    c,b,a=poly
    den=lcm(a.denominator,b.denominator,c.denominator)
    a,b,c=[int(i*den) for i in (a,b,c)]
    if not a:return [F(-c,b)] if b else []
    g=gcd(a,b,c)*(1 if a>0 else -1)
    a,b,c=a//g,b//g,c//g
    d=b*b-4*a*c
    if d<0:return []
    r=isqrt(d)
    if r*r==d:return [F(-b+j*r,2*a) for j in (-1,1)]
    return [Quad(F(-b,2*a),F(j,2*a),d) for j in (-1,1)]


def cells(low,high,pp):
    """A rational sample in each open cell cut by the given polynomials."""
    roots_by_key={str(x):x for p in pp for x in roots(p) if low<x<high}
    bits=12
    while True:
        iv=sorted(x.bracket(bits) if isinstance(x,Quad) else [x,x] for x in roots_by_key.values())
        ends=[[low,low]]+iv+[[high,high]]
        if all(a[1]<b[0] for a,b in zip(ends,ends[1:])):break
        bits*=2
        if bits>1024:raise ArithmeticError("unseparated algebraic roots")
    for a,b in zip(ends,ends[1:]):yield (a[1]+b[0])/2


def fit(fn):
    """Recover coefficients of a polynomial of degree ≤2 by exact interpolation."""
    x,y,z=(fn(F(i)) for i in (-1,0,1))
    p=(y,(z-x)/2,(x+z)/2-y)
    assert value(p,F(2))==fn(F(2))
    return p


def value(p,s):return p[0]+s*(p[1]+s*p[2])


class Mix(NamedTuple):
    n:int
    q:int
    w:int
    z:int
    h:int

    def data(self,s):
        x=s/12
        diff=(B-s/3)/self.w
        d=5*(4*x+self.q*diff)
        k=(14*x+self.z*diff)/2 if self.z>=0 else None
        y=self.n*x+self.h*diff-F(7,4)*d
        return d,x,diff,k,y

    def test(self,s,closed,proper):
        d,x,diff,k,y=self.data(s)
        out=[d/4-y] if proper else []
        if self.z>=0:
            if not closed:out.append(y-d*(s-k))
        else:
            out.append(y-d*(s-CAP))
            if closed:out.append(d*s/2-y)
        return out

    def samples(self,mode,fixed):
        closed=mode=="closed"
        proper=mode=="proper"
        def ok(s):return all(x>0 for x in self.test(s,closed,proper))
        if self.z>=0 and closed:
            def gap(s):
                d,x,diff,k,y=self.data(s)
                return y-d*(s-k)
            p=fit(gap)
            assert any(p)
            yield from [x for x in roots(p) if LO<x<HI and (not fixed or x==TRIAL)]
        elif fixed:
            if ok(TRIAL):yield TRIAL
        else:
            ps=[fit(lambda x:self.test(x,closed,proper)[i])
                for i in range(len(self.test(TRIAL,closed,proper)))]
            yield from (s for s in cells(LO,HI,ps) if ok(s))

    def witness(self,s,mode):
        d,x,diff,k,y=self.data(s)
        if k is None:
            l=y/d if mode=="closed" else ((s-CAP)+min(s/2,y/d))/2
            k=s-l
        else:l=s-k
        c=y/d-l
        a=F(23,2)-74*s
        v=x+diff
        assert LO<s<HI and 0<a<F(2,5) and 0<l<k<CAP and 0<x<v
        assert F(1,4)<d<=1
        assert 74*(1-k-l)==F(125,2)+a and 60*(1-B)==48
        def total(n,h):return (n-h)*x+h*v
        assert total(10,5*self.q//2)==d/2 and total(4,self.q)==B*d
        assert total(3,0)==(k+l)/4 and total(4,self.w)==B
        if self.z>=0:assert total(14,self.z)==2*k
        assert total(self.n,self.h)==d*(F(7,4)+l+c)
        assert c>=0 and (c==0)==(mode=="closed")
        if mode=="proper":assert l+c<F(1,4)
        t0=4*total(7,0)
        assert t0==7*s/3 and t0>F(7,20)
        assert all(4*total(7,j)==t0+4*j*diff for j in range(8))
        return (s,d,a,k,l,c,x,v,t0)


def choices(reverse):
    for n,w,q in product(SIZES,range(1,5),(0,2,4)):
        if q>w:continue
        for z in (range((w+1)//2) if reverse else (-1,)):
            for h in range(n+1):yield Mix(n,q,w,z,h)


def tally():
    rows=[]
    counts=Counter()
    for rev,fixed,mode in product((0,1),(0,1),("closed","positive","proper")):
        hist=Counter()
        for m in choices(rev):
            s=next(m.samples(mode,fixed),None)
            if s is None:continue
            vals=m.witness(s,mode)
            hist[m.n]+=1
            counts[rev,fixed,mode,m.n]+=1
            if (rev and mode=="closed") or hist[m.n]==1:
                rows.append((mode,fixed,rev,*m,*vals))
        print("plain",rev,fixed,mode,dict(hist))
    return counts,rows


def render(rows=None):
    if rows is None:counts,rows=tally()
    header="mode fixed_A reverse n q w z h S D A K L c low high T0"
    text="\t".join(header.split())+"\n"
    return text+"".join("\t".join(map(str,r))+"\n" for r in rows)

if __name__=="__main__":
    t=render()
    if len(sys.argv)>1:(Path(sys.argv[1])/"plain.tsv").write_text(t)
    else:assert (HERE/"plain.tsv").read_text()==t
