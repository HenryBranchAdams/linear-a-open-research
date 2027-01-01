"""C062: a physically possible addition to the two *307 accounts?

Original unknowns X,Y,W of the supplement have been projected onto
aX,bY,W. Reconstruct all original amounts, extreme rays and coefficients.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse
import json
from four import (Study, VARIABLES, LOOSE, NOMINAL, FREE, proj, num, dot,
                  unpack, generators)

HERE=Path(__file__).resolve().parent
BASE=(1,1,0,0)
B5=(F(1,5),)*2
ADDED=" p r s"


def box(z,vertical,B,D,H,NI,X):
    rules=proj(z,vertical=vertical,B=B,D=D,H=H,NI=NI,X=X,open_=True)
    # p=a*ex, r=b*ey, s=ew. A row with z>0 imposes componentwise
    # 0<=z*ex<=x etc. The b*Y bounds can share b*H and b*D.
    rules["nonnegative94"]="(>= q 0)"
    rules["displacement"]="(= c (- "+("0" if vertical else "s")+" p r))"
    rules["nonnegativeW"]="(>= s 0)"
    rows=[(f"(* {num(F(39,4)+B[0])} a)", f"(* {num(10+B[0])} b)","7"),
          ("(* (/ 11 4) a)",f"(* {num(NI)} b)","w"),
          ("(* (/ 21 4) a)","(+ (* 2 b) (* 2 d))","(/ 5 2)"),
          (f"(* {num(X)} a)","(+ (* 3 b) h)","q")]
    for k,(t,(x,y,w)) in enumerate(zip(z,rows)):
        if not t:
            continue
        tag=["27","89","100","94"][k]
        rules["W"+tag+"_fit"]=f"(<= (* {num(t)} s) {w})"
        if k==0 and B[0]!=B[1]:
            # Only used in the equal *307 case. HT 89 has smaller
            # fixed X and Y and so already implies these two bounds.
            assert z==BASE and NI<10
            continue
        for v,limit in (("p",x),("r",y)):
            d=f"(* {num(t)} {v})"
            rules[v+tag+"_fit"]=(f"(or (and (<= 0 {d}) (<= {d} {limit}))"
                                 f" (and (<= {limit} {d}) (<= {d} 0)))")
    return rules

def recover(m,z,vertical,opts):
    d=unpack(m,z,vertical=vertical,open_=True,**opts)
    a,b,p,r,s=(F(m[k]) for k in "abprs")
    e=(p/a if a else 0, r/b if b else 0, s)
    assert min(e)>=0 and a*e[0]==p and b*e[1]==r
    rows=d["rows"]
    core=[tuple(v-t*u for v,u in zip(row,e)) for row,t in zip(rows,z)]
    assert all(dot(d["normal"],row)==0 for row in core)
    d.update(extra=e,core=core,**generators(core))
    return d


def run(save):
    out=HERE/"addition"
    st=Study(out,VARIABLES+ADDED,write=save)
    examples={}
    tests={}
    def trial(name,z=BASE,*,B=B5,D=NOMINAL,H=FREE,X=5,NI=F(9,4),more=False,options=None):
        opts=dict(B=B,D=D,H=H,X=X,NI=NI)
        for vertical in (False,True):
            prefix=name+("_vert" if vertical else "")
            base=box(z,vertical,**opts)
            if not any(z):
                base["null"]="(and (= p 0) (= r 0) (= s 0))"
            def test(key,claim=None):
                key=prefix+"_"+key
                status=st.test(key,base if claim is None else dict(base,probe=claim))
                if status=="sat":
                    examples[key]=recover(st.results[key]["values"],z,vertical,opts)
                return status
            state=tests[prefix]={"base":test("base")}
            if state["base"]=="unsat":
                continue
            probes={"two":"(= q 2)","four":"(= q 4)"}
            if more:
                probes.update(bare="(= w 6)",extended="(> w 6)",below="(< q 2)",
                              above="(> q 4)",mid="(and (> q 2) (< q 4))")
            probes.update(options or {})
            for key,claim in probes.items():
                state[key]=test(key,claim)
                if more:
                    state["not_"+key]=test("not_"+key,f"(not {claim})")

    restricted={}
    for k,m in (("X","rs"),("Y","ps"),("W","pr"),("noX","p"),("noY","r"),("noW","s")):
        term="(and "+" ".join(f"(= {v} 0)" for v in m)+")"
        restricted[k]=term
        restricted[k+"2"]=f"(and (= q 2) {term})"
    for letter,NI in (("E",F(9,4)),("J",F(5,2))):
        for z in product((0,1),repeat=4):
            focus=z==BASE
            trial(letter+"_"+"".join(map(str,z)),z,NI=NI,more=focus,
                  options=restricted if focus else None)
        for n in (335,355):
            trial(f"{letter}_{n}",(n,87,0,0),NI=NI,more=True,options=restricted)
        for x in (4,6,7):
            trial(f"{letter}_other{x}",NI=NI,X=x)
        trial(letter+"_ranges",NI=NI,B=LOOSE,D=LOOSE,more=True,options=restricted)
        trial(letter+"_rations",NI=NI,B=NOMINAL,D=B5,H=(F(1,3),)*2)
    st.finish()
    report=json.dumps(dict(tests=tests,examples=examples),indent=1,default=str)+"\n"
    dest=out/"summary.json"
    if save:
        dest.write_text(report)
    else:
        assert dest.read_text()==report
    for name,test in tests.items():
        if test["base"]=="sat":
            print(name," ".join(k for k,v in test.items() if v=="sat" and not k.startswith("not_")))


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--save",action="store_true")
    run(ap.parse_args().save)
