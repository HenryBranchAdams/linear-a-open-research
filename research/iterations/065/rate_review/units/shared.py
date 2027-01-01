"""Common rates and measures for different counts with identical written outcomes."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from plain import LO,HI,TRIAL,CAP,B
import sys

HERE=Path(__file__).resolve().parent
PAIRS=((18,28),(28,38),(18,38),(18,28,38))


def proposals(nums,proper=True):
    n,m=nums[:2]
    gap=m-n
    for p in (0,5,10):
        q=2*p//5
        for g in range(1,n//(len(nums)-1)+1):
            x=F(g,20*g+2*p*gap)
            v=F(g+gap,20*g+2*p*gap)
            assert (10-p)*x+p*v==F(1,2) and (4-q)*x+q*v==B
            assert v!=F(1,2) and x!=F(1,2)
            for h in range((len(nums)-1)*g,n+1):
                y=(n-h)*x+h*v-F(7,4)
                if y<=F(1,40) or (proper and y>=F(1,4)):continue
                hh=tuple(h-i*g for i in range(len(nums)))
                assert all((s-j)*x+j*v==F(7,4)+y and 0<=j<=s for s,j in zip(nums,hh))
                yield p,q,x,v,y,hh


def intervals(W,U,y,closed,fixed,measured):
    # S=D W and K=D U where the SI reverse is imposed.
    known=[]
    if measured is not None:known.append(measured)
    if fixed:known.append(TRIAL/W)
    if U is not None:
        if not U<W<2*U:return None
        if closed:known.append(y/(W-U))
        lo=LO/W
        hi=min(HI/W,CAP/U,y/(W-U) if not closed else F(2))
    else:
        lo=max(LO/W,2*y/W if closed else F(0))
        hi=min(HI/W,(CAP+y)/W)
    if len(set(known))>1:return None
    if lo>=min(hi,1):return None
    d=known[0] if known else (lo+min(hi,1))/2
    if not (lo<d<hi and d<=1):return None
    s=d*W
    if U is not None:l=s-d*U
    elif closed:l=y
    else:l=((s-CAP)+min(y,s/2))/2
    k=s-l
    assert 0<l<k<CAP and (l==y if closed else l<y)
    return d,s,k,l


def systems(nums,mode,rev,plain,fixed):
    for p,q,x,v,y,hh in proposals(nums,mode!="positive"):
        for r in range(4):
            W=4*((3-r)*x+r*v)
            if W<=LO:continue
            for w in (range(5) if plain else (-1,)):
                d0=B/((4-w)*x+w*v) if plain else None
                if plain and (d0>1 or not LO<d0*W<HI):continue
                for z in (range(15) if rev else (-1,)):
                    U=((14-z)*x+z*v)/2 if rev else None
                    result=intervals(W,U,y,mode=="closed",fixed,d0)
                    if not result:continue
                    d,s,k,l=result
                    a=F(23,2)-74*s
                    c=y-l
                    assert 0<a<F(2,5) and (not fixed or s==TRIAL) and 0<d<=1
                    assert 74*(1-k-l)==F(125,2)+a
                    def total(n,i):return d*((n-i)*x+i*v)
                    assert total(10,p)==d/2 and total(4,q)==B*d
                    assert all(total(n,i)==d*(F(7,4)+l+c) for n,i in zip(nums,hh))
                    assert total(3,r)==(k+l)/4
                    if rev:assert total(14,z)==2*k
                    if plain:assert total(4,w)==B
                    assert c>=0 and (mode=="closed")== (c==0)
                    if mode=="proper":assert l+c<F(1,4)
                    yield (d,a,k,l,c,d*x,d*v,p,q,r,z,w,",".join(map(str,hh)),4*total(7,0),4*total(7,7))


def render():
    out=["numbers\ttail\tSI\tplain\tfixed_A\tprojections\tD\tA\tK\tL\tc\tx\tv\tp\tq\tr\tz\tw\th\tT_low\tT_high"]
    seen=Counter()
    for nums in PAIRS:
        for mode,rev,plain,fixed in product(("closed","proper","positive"),(0,1),(0,1),(0,1)):
            cases=list(systems(nums,mode,rev,plain,fixed))
            seen[nums,mode,rev,plain,fixed]=len(cases)
            best=min(cases,key=lambda u:max(x.denominator for x in u[:7])) if cases else ["-"]*15
            row=[",".join(map(str,nums)),mode,rev,plain,fixed,len(cases),*best]
            out.append("\t".join(map(str,row)))
        for mode in ("closed","proper","positive"):
            print(nums,mode,[seen[nums,mode,*m] for m in product((0,1),repeat=3)])
    return "\n".join(out)+"\n"

if __name__=="__main__":
    txt=render()
    if len(sys.argv)>1:(Path(sys.argv[1])/"shared.tsv").write_text(txt)
    else:assert (HERE/"shared.tsv").read_text()==txt
