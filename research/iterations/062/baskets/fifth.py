"""C062. Conditional limits on HT 94a and a transfer to HT 99a.
All computations exact. See FIFTH.md, LIMIT.md and FIFTH_RESULT.md.
"""
import argparse
from fractions import Fraction as F
from pathlib import Path
import json
from addition import (Study, VARIABLES, ADDED, FREE, BASE, LOOSE, B5, NOMINAL,
                      box, recover, generators, num)

HERE=Path(__file__).resolve().parent
E,J=F(9,4),F(5,2)
Q=F(1,4)
A=F(21,4)
C=F(5,2)


def wall(ni,B,D):
    # W89=6. Necessary (a,b) at the edge of attainable W.
    dx,dy=7+B,10+B-ni
    Y=2+2*D
    den=A*dy-Y*dx
    a,b=(C*dy-Y)/den,(A-C*dx)/den
    assert den>0 and a>0>b and A*a+Y*b==C and a*dx+b*dy==1
    return a,b


def limits(ni,B,D):
    a,b=wall(ni,B,D)
    return dict(a=a,b=b,s=6-F(11,4)*a,w_only=6-F(11,4)*a-ni*b,
                q=5*a+3*b, hmax=(2-5*a)/b-3, x94=(2-3*b)/a,
                x99_y4=(1-4*b)/a,x99_y5=(1-5*b)/a)


def make_point(ni,B,D,H,X,Y,w=6,x94=5):
    # Direct construction. No aggregate or label in the fitted unknowns.
    V=2+2*D
    t=(F(w)-7+(7+B)*C/A)/(10+B-ni-(7+B)*V/A)
    a,b=(C+t*V)/A,-t
    q=a*x94+b*(3+H)
    assert a>0>b and w>=6 and 0<H<1
    if X is None:
        X=(1+H-b*Y)/a
    rows=[(F(39,4)+B,10+B,F(7)),(F(11,4),ni,F(w)),(A,V,C),
          (F(x94),3+H,q),(X,Y,1+H)]
    supplement=w-F(11,4)*a-ni*b
    assert 0<=supplement<=min(7,w)
    core=[(x,y,z-(supplement if i<2 else 0)) for i,(x,y,z) in enumerate(rows)]
    assert all(x*a+y*b==z for x,y,z in core)
    return dict(B=B,D=D,H=H,rows=rows,a=a,b=b,W=supplement,core=core,
                **generators(core))


def run(save):
    path=HERE/"fifth"
    st=Study(path,VARIABLES+ADDED,write=save)
    witnesses={}
    boundaries={}
    shared={}
    def branch(tag,ni,B=B5,D=NOMINAL,H=FREE,X=5,wine=True):
        opts=dict(B=B,D=D,H=H,NI=ni,X=X)
        base=box(BASE,False,**opts)
        if not wine:
            del base["W89"]
        def query(name,expect=None,**terms):
            label=tag+"_"+name
            status=st.test(label,dict(base,**terms),expect)
            if status=="sat":
                assert wine
                witnesses[label]=recover(st.results[label]["values"],BASE,False,opts)
            return status
        return query

    for suffix,y in (("E",E),("J",J)):
        v=limits(y,F(1,5),F(1,6))
        edges=limits(y,0,Q)
        boundaries[suffix]=dict(nominal=v,closure=edges)
        n=branch("nominal"+suffix,y)
        n("start","sat")
        n("ceiling","unsat",reach=f"(>= q {num(v['q'])})")
        n("below","sat",reach=f"(< q {num(v['q'])})")
        n("lower","unsat",reach=f"(< s {num(v['s'])})")
        n("least","sat",reach=f"(= s {num(v['s'])})")
        only={"one_item":"(and (= p 0) (= r 0))"}
        n("w_min","sat",**only,reach=f"(= s {num(v['w_only'])})")
        n("w_lower","unsat",**only,reach=f"(< s {num(v['w_only'])})")
        branch("X94"+suffix,y,X=v["x94"])("at","unsat",two="(>= q 2)")
        branch("X94"+suffix,y,X=v["x94"]+F(1,1000))("over","sat",two="(= q 2)")
        cap=F(71 if y==E else 81,376)
        branch("Dlimit"+suffix,y,D=(0,cap))("under","unsat",two="(>= q 2)")
        branch("Dlimit"+suffix,y,D=(cap,cap))("edge","unsat",two="(>= q 2)")
        branch("Dlimit"+suffix,y,D=(cap,cap+F(1,1000)))("more","sat",two="(= q 2)")
        f=F(289 if y==E else 283,49)
        branch("wine"+suffix,y,wine=False)("limit","unsat",two="(>= q 2)",
                                            lower=f"(>= w {num(f)})")
        boundary=edges["hmax"]
        assert boundary==F(5 if y==E else 3,49)
        l=branch("broad"+suffix,y,LOOSE,LOOSE)
        l("start","sat")
        l("two","sat",q2="(= q 2)")
        l("four","unsat",q4="(>= q 4)")
        l("negative","unsat",wrong="(or (<= a 0) (>= b 0))")
        l("H_limit","unsat",q2="(>= q 2)",high=f"(<= h (* {num(boundary)} b))")
        l("H_attained","sat",q2="(= q 2)",almost=f"(< h (* {num(boundary-F(1,1000))} b))")
        for run_case,vals in ((n,v),(l,edges)):
            for Y in (4,5):
                x=vals[f"x99_y{Y}"]
                # a>0 and b<0. This necessary condition needs no shared
                # value of H across objects. VIN 1 H entails W>1.
                run_case(f"under{Y}","unsat",first=f"(> (+ (* {num(x)} a) (* {Y} b)) 1)")
                run_case(f"near{Y}","sat",first=f"(> (+ (* {num(x+F(1,1000))} a) (* {Y} b)) 1)")
        # X>=6, NI<=5 J and q>=2, linked H requires
        # 6a+5.5b <= 1+H. Relax H up to its proven bound.
        l("six","unsat",q2="(>= q 2)",third=f"(<= (+ (* 6 a) (* (/ 11 2) b)) {num(1+boundary)})")
        for name,x in (("J",F(9,2)),("E",F(17,4)),("JE",F(19,4)),("third",F(13,3))):
            w=f"(+ (* {num(x)} a) (* 4 b))"
            l("four_"+name,q2="(>= q 2)",top=f"(<= {w} {num(1+boundary)})",
              above=f"(> {w} 1)")
        # Exact linked constructions: no relaxation for H.
        for i in (5,1000,10**6):
            # Approach the H ceiling from the interior.
            B=F(1,i*i)
            D=Q-B
            z=limits(y,B,D)
            if z["hmax"]<=0:
                continue
            p=make_point(y,B,D,z["hmax"],None,4)
            assert p["rows"][3][2]==2 and 4<p["rows"][4][0]<5
            shared[f"q2_{suffix}_{i}"]=p
        for Y in (4,5,F(21,4),F(11,2)):
            X=6
            H=v["a"]*X+v["b"]*Y-1
            if 0<H<1:
                shared[f"unforced_{suffix}_{Y}"]=make_point(y,F(1,5),F(1,6),H,X,Y)
        shared["small_"+suffix]=make_point(y,F(1,5),F(1,6),F(1,6),None,4)
    st.finish()
    name=path/"originals.json"
    data=json.dumps(dict(limits=boundaries,exact=shared,projections=witnesses),
                    indent=1,default=str)+"\n"
    if save:
        name.write_text(data)
    else:
        assert name.read_text()==data


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--save",action="store_true")
    run(ap.parse_args().save)
