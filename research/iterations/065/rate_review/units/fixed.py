"""Linear projection onto the high-low difference at each prespecified D, no plain control."""
from collections import Counter
from itertools import product
from fractions import Fraction as F
from pathlib import Path
import sys
from plain import LO,HI,TRIAL,CAP,B,SIZES,THETAS

HERE=Path(__file__).resolve().parent
TRIALS=(F(1,6),B,F(1,4),F(1,3))
EXAMPLES=(F(2,13),F(3,13),F(229,888))


def intersect(window,loose=(),equal=()):
    a,b,point=window
    for w,m in loose:
        if m>0:a=max(a,-w/m)
        elif m<0:b=min(b,-w/m) if b is not None else -w/m
        elif w<=0:return None
    for w,m in equal:
        if m:
            value=-w/m
            if point is not None and point!=value:return None
            point=value
        elif w:return None
    if b is not None and a>=b:return None
    if point is not None and (point<=a or (b is not None and point>=b)):return None
    return a,b,point


def solutions(d,reverse,fixed,mode):
    for t,r in product(THETAS,range(4)):
        a,b=3*d/5,4*(r-3*t)
        # S=a+b delta, x=D/20-theta delta. None means unbounded.
        bound=d/(20*t) if t else None
        fixed_s=[(a-TRIAL,b)] if fixed else []
        s=intersect((F(0),bound,None),[(a-LO,b),(HI-a,-b)],fixed_s)
        if not s:continue
        for z in (range(15) if reverse else (-1,)):
            if reverse:
                c,e=7*d/20,(z-14*t)/2
                # K=c+e delta.
                region=intersect(s,[(a-c,b-e),(2*c-a,2*e-b),(CAP-c,-e)])
            else:region=s
            if not region:continue
            for n in SIZES:
                for h in range(n+1):
                    f,g=F(n-35,20),(h-n*t)/d
                    # L+c = f+g delta.
                    loose=[(F(1,4)-f,-g)] if mode=="proper" else []
                    eq=[]
                    if reverse:
                        gap=(f-a+c,g-b+e)
                        (eq if mode=="closed" else loose).append(gap)
                    else:
                        loose.append((f+CAP-a,g-b))
                        if mode=="closed":loose.append((a/2-f,b/2-g))
                    w=intersect(region,loose,eq)
                    if not w:continue
                    delta=w[2] if w[2] is not None else ((w[0]+w[1])/2 if w[1] is not None else w[0]+1)
                    x=d/20-t*delta
                    v=x+delta
                    S=a+b*delta
                    A=F(23,2)-74*S
                    Y=f+g*delta
                    if reverse:L=S-c-e*delta
                    elif mode=="closed":L=Y
                    else:L=(S-CAP+min(S/2,Y))/2
                    K=S-L
                    C=Y-L
                    assert 0<A<F(2,5) and (not fixed or S==TRIAL) and 0<x<v
                    assert 0<L<K<CAP and C>=0 and (C==0)==(mode=="closed")
                    assert 74*(1-K-L)==F(125,2)+A
                    def total(j,i):return j*x+i*delta
                    assert total(10,10*t)==d/2 and total(4,4*t)==d/5
                    assert total(3,r)==S/4 and total(n,h)==d*(F(7,4)+L+C)
                    if reverse:assert total(14,z)==2*K
                    if mode=="proper":assert C+L<F(1,4)
                    yield n,(10*t,4*t,r,z,h,A,K,L,C,x,v,28*x,28*v)


def render():
    rows=["D trial SI fixed_A mode n projections p q r z h A K L c low high Tlow Thigh".split()]
    evidence={}
    for d,rev,fixed,mode in product(TRIALS+EXAMPLES,(0,1),(0,1),("closed","proper","positive")):
        best={}
        seen=Counter()
        for n,vals in solutions(d,rev,fixed,mode):
            best.setdefault(n,vals)
            seen[n]+=1
        evidence[d,rev,fixed,mode]=set(best)
        if mode=="closed":print("fixed",d,rev,fixed,dict(seen))
        for n in SIZES:rows.append([d,int(d in TRIALS),rev,fixed,mode,n,seen[n],*best.get(n,["-"]*13)])
    assert set.union(*(evidence[d,1,0,"closed"] for d in EXAMPLES))==set(SIZES)
    return "".join("\t".join(map(str,w))+"\n" for w in rows)

if __name__=="__main__":
    txt=render()
    if len(sys.argv)>1:(Path(sys.argv[1])/"fixed.tsv").write_text(txt)
    else:assert (HERE/"fixed.tsv").read_text()==txt
