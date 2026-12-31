"""Two repeatable compositions. Compute sharp disagreements without counting people."""
import argparse
from fractions import Fraction as F
from itertools import product, combinations
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/"061"))
from proof import Study

# Rectangular relaxation. The lower value 6 is also tested with an unbounded
# upward ray. No shared value is imposed on the different fractional tails.
BOX = [(9,11),(10,11),(7,7), (2,3),(2,3),(6,6), (5,6),(2,3),(2,3)]
TAGS = [str(n)+g for n in (27,89,100) for g in "XYW"]


def det(t):
    a,b,c,x,y,z,g,h,i=t
    return a*(y*i-z*h)-b*(x*i-z*g)+c*(x*h-y*g)


def slope(t):
    return t[1]*t[6]-t[0]*t[7]


def change(t,p,v):
    return t[:p]+(v,)+t[p+1:]


def split(t):
    """Rank two with nonnegative entries. Find actual row generators and weights."""
    assert det(t)==0 and min(t)>=0
    rows = [t[j:j+3] for j in (0,3,6)]
    for i,j in combinations(range(3),2):
        a,b,x = rows[i],rows[j],rows[3-i-j]
        for u,v in combinations(range(3),2):
            den = a[u]*b[v]-a[v]*b[u]
            if den:
                s=F(x[u]*b[v]-x[v]*b[u],den)
                r=F(a[u]*x[v]-a[v]*x[u],den)
                if min(s,r)>=0:
                    assert all(s*k+r*l==m for k,l,m in zip(a,b,x))
                    return dict(rows=t,generators=[i,j],third=3-i-j,weights=[s,r])
    raise ValueError(t)


def scan(box):
    return [(t,det(t),slope(t)) for t in product(*box)]


def bounds(box):
    ans = scan(box)
    assert min(z for t,d,z in ans)>0
    # Parameterize W on HT 89 at fixed other coordinates. The unique
    # root is linear-fractional in each other coordinate separately.
    values = [(F(t[5])-F(d,z),t) for t,d,z in ans]
    limits = [min(values),max(values)]
    if limits[0][0]<0:
        # A nonnegative quantity cannot be less than zero. Both inputs
        # of the excluded subset can themselves be zero in this branch.
        assert box[3][0]==box[4][0]==0
        limits[0]=(F(0),next(t for v,t in values if v==0))
    return [dict(w=q,example=split(change(t,5,q))) for q,t in limits]


def corners():
    data=scan(BOX)
    assert min(d for t,d,z in data)==65 and min(z for t,d,z in data)==17
    cuts={}
    for p,name in enumerate(TAGS):
        # r is the retained fraction of this cell. Determinants at each
        # vertex interpolate between their values at r = 0 and r = 1.
        zero=[(t,det(change(t,p,0)),slope(change(t,p,0))) for t,d,z in data]
        key = min(d for t,d,z in zero),max(d for t,d,z in zero)
        item = cuts[name] = dict(zero_cell=key)
        if key[0]>0:
            assert min(z for t,d,z in zero)>=0
            continue
        assert key[1]<0
        if p!=5:
            assert max(z for t,d,z in zero)<0
        loss,t = min((F(d,d-k),t) for (t,d,z),(u,k,j) in zip(data,zero))
        # Increasing W89 further only changes the determinant according to
        # slope(). At this minimum loss the slope remains nonnegative.
        assert min(slope(change(t,p,t[p]*(1-loss))) for t,d,z in data)>=0
        item.update(min_loss=loss,example=split(change(t,p,t[p]*(1-loss))))
    assert {n:v["min_loss"] for n,v in cuts.items() if "min_loss" in v}=={
        "27Y": F(1,4),"89W": F(5,8),"100X": F(71,230)}
    # A closed box at e=5/14 contains a singular corner. At smaller e,
    # every point is strictly internal to that box, all vertices >=0
    # and some positive. W89 is separately extended using its slope.
    e=F(5,14)
    pad=scan([(x-e,y+e) for x,y in BOX])
    assert min(z for t,d,z in pad)>0
    assert min(d for t,d,z in pad)==0<max(d for t,d,z in pad)
    q=next(t for t,d,z in pad if d==0)
    assert all(min(d for t,d,z in scan(BOX[:i]+[(x-1,y+1)]+BOX[i+1:]))>0
               and min(z for t,d,z in scan(BOX[:i]+[(x-1,y+1)]+BOX[i+1:]))>0
               for i,(x,y) in enumerate(BOX))
    nominal=bounds(BOX)
    subset=bounds(BOX[:3]+[(0,3),(0,3)]+BOX[5:])
    assert [r["w"] for r in nominal]==[F(14,11),F(9,4)]
    assert subset[-1]["w"]==F(39,17)
    return dict(cuts=cuts,common_error=e,first=split(q),nominal=nominal,after_exclusion=subset)


def num(x):
    a=F(x)
    return str(a.numerator) if a.denominator==1 else f"(/ {a.numerator} {a.denominator})"


def plane(box,ray=True,strict=False):
    """Project each independently variable cell onto W = aX + bY.
    Interval image is continuous. No enumeration of signs of a,b required.
    For this projection x0 is a product a*X, never X itself.
    """
    rules={}
    for i,j in enumerate((0,3,6)):
        for u,k in enumerate(("a","b")):
            x,y=box[j+u]
            v=("x" if u==0 else "y")+str(i)
            # Always use a closed interval for a degenerate cell or coefficient.
            op="<" if strict and x!=y else "<="
            r,s=(f"(* {num(z)} {k})" for z in (x,y))
            rel=f"(or (and ({op} {r} {v}) ({op} {v} {s})) (and ({op} {s} {v}) ({op} {v} {r})))"
            if op=="<":
                rel=f"(or (and (= {k} 0) (= {v} 0)) {rel})"
            rules[TAGS[j+u]]=rel
        x,y=box[j+2]
        w=f"(+ x{i} y{i})"
        op="<" if strict and (x!=y or (i==1 and ray)) else "<="
        rules[TAGS[j+2]]=f"({op} {num(x)} {w})" if i==1 and ray else (
            f"(and ({op} {num(x)} {w}) ({op} {w} {num(y)}))")
    return rules


def reconstruct(model,box,ray):
    m={k:F(v) for k,v in model.items()}
    t=[]
    for i in range(3):
        for j,k in enumerate("ab"):
            v=m["xy"[j]+str(i)]
            x,y=box[3*i+j]
            h=v/m[k] if m[k] else F(x+y,2)
            assert x<=h<=y and m[k]*h==v
            t.append(h)
        w=m["x"+str(i)]+m["y"+str(i)]
        x,y=box[3*i+2]
        assert x<=w and (w<=y or (i==1 and ray))
        t.append(w)
    return split(tuple(t))


def main(save):
    audit=corners()
    s=Study(HERE/"robust","a b x0 y0 x1 y1 x2 y2",write=save)
    box=BOX.copy()
    rules=plane(box)
    w=rules.pop("89W")
    s.test("two_records_and_xy",rules,"sat")
    s.pair("actual",rules,w,"unsat","sat")
    for t,v in (("lo",F(14,11)),("hi",F(9,4))):
        op=">=" if t=="lo" else "<="
        s.pair(t,rules,f"({op} (+ x1 y1) {num(v)})","sat","unsat")
    cases={}
    for i,name in enumerate(TAGS):
        x,y=BOX[i]
        partial=BOX[:i]+[(0,y)]+BOX[i+1:]
        info=audit["cuts"][name]
        root="part_"+name
        ans="sat" if "min_loss" in info else "unsat"
        s.test(root,plane(partial),ans)
        if ans=="sat":
            cases[root]=partial
            lower=F(x)*(1-info["min_loss"])
            reduced=BOX[:i]+[(lower,y)]+BOX[i+1:]
            s.test(root+"_limit",plane(reduced),"sat")
            cases[root+"_limit"]=reduced
            rel=plane(reduced)
            # Only the one changed cell must lie above its lower bound.
            if i==5:
                rel["89W"]=f"(> (+ x1 y1) {num(lower)})"
            else:
                v="y0" if i==1 else "x2"
                k="b" if i==1 else "a"
                rel["strict_or_zero"]=f"(or (= {k} 0) (not (= {v} (* {num(lower)} {k}))))"
            s.test(root+"_better",rel,"unsat")
        s.test("omit_"+name,plane(BOX[:i]+[(0,0)]+BOX[i+1:],ray=i!=5),"unsat")
    pad=[(x-audit["common_error"],y+audit["common_error"]) for x,y in BOX]
    s.test("rounding",plane(pad),"sat")
    cases["rounding"]=pad
    s.test("rounding_strict",plane(pad,strict=True),"unsat")
    s.finish()
    audit["reconstructed"]={k:reconstruct(s.results[k]["values"],v,True) for k,v in cases.items()}
    f=HERE/"extrema.json"
    if save:
        f.write_text(json.dumps(audit,indent=1,default=str)+"\n")
    else:
        assert json.loads(f.read_text())==json.loads(json.dumps(audit,default=str))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--save",action="store_true")
    main(p.parse_args().save)
