"""Reproduce the C056 two-quota test. Python 3.12, C055 engine, Z3 4.13.3.

By default recheck the saved predictions. --write exports fresh .smt2 queries
and JSON to a new directory. No source images are required.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import sys
import json
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "055" / "formal"))
from engine import query, version, read, ev

VARS = "m n t u v"
J, E = F(1, 2), F(1, 4)

def q(r):
    r = F(r)
    return f"(/ {r.numerator} {r.denominator})"

def scale(k):
    # A nonzero positive scale even when the relevant coefficient vanishes.
    return f"(ite (= {k} 0) 1 (ite (> {k} 0) {k} (- {k})))"

def product(k, term):
    return f"(ite (= {k} 0) 0 (ite (> {k} 0) {term} (- {term})))"

a, b = scale("m"), scale("n")
mA, nX, nY = product("m", "t"), product("n", "u"), product("n", "v")
sumXY = "(+ u v)"

def geo(j=J, e=E, ej=True):
    assert j + e == F(3, 4)
    extra = j if ej else 0
    r = f"(+ 31 (* {q(8+e)} m) n {nX})"
    s = f"(+ {q(31+j)} (* {q(8+e+extra)} m) {nY})"
    z = f"(+ 16 (* 4 m) {mA} (* (/ 3 4) n))"
    w = f"(+ 15 (* {q(4+e)} m) (* (/ 3 4) n))"
    H = f"(+ t (* {q(3*e+extra)} {a}) (- {a}))"
    return {
        "proper third goods tail": f"(and (> t 0) (< t {a}))",
        "proper first KI-RO tail": f"(and (> u 0) (< u {b}))",
        "positive second KI-RO": "(> v 0)",
        "first pair": f"(= {r} {s})",
        "last pair": f"(= {z} {w})",
        "two to one": f"(= {r} (* 2 {w}))",
        "goods closure": f"(and (> {H} 0) (< {H} {a}))",
        "positive quotas": f"(and (> {r} 0) (> {w} 0))",
        "equal quotas": f"(= {r} {w})",
        "ratio floor": f"(>= {r} (* (/ 477 241) {w}))",
        "ratio ceiling": f"(<= {r} (* (/ 456 215) {w}))",
        "low side near": f"(> {r} (* (- (/ 477 241) (/ 1 1000000)) {w}))",
        "high side near": f"(< {r} (* (+ (/ 456 215) (/ 1 1000000)) {w}))",
        "negative m": "(< m 0)",
        "positive m": "(> m 0)"
    }

def at_least(value):
    return f"(>= {sumXY} (* {q(F(value)-F(5,2))} {b}))"

def cases():
    for j,e,prefix in [(J,E,"regular"),(E,J,"interchanged")]:
        for ej in [True,False]:
            kind = "EJ" if ej else "E"
            opts = geo(j,e,ej)
            base = {k:opts[k] for k in ("proper third goods tail", "proper first KI-RO tail", "positive second KI-RO",
                                        "first pair", "last pair", "two to one")}
            high = {"visible KI-RO at least six": at_least(6)}
            small = {"Y at most three":f"(<= v (* 3 {b}))"}
            stable = {"goods closure":opts["goods closure"]}
            two = {"Y is two plus X":f"(= v (+ (* 2 {b}) u))"}
            three = {"Y is three plus X":f"(= v (+ (* 3 {b}) u))"}
            def add(suffix, clauses, status):
                return (f"{prefix}_{kind}_{suffix}", j, e, ej, clauses, status)
            yield add("base",base|small,"sat")
            yield add("closed",base|small|high,"unsat")
            yield add("open_Y",base|high,"sat")
            if j != J: continue
            yield add("goods",base|stable|high,"sat" if ej else "unsat")
            yield add("linked_two",base|two|{"at least 5.5":at_least("11/2")},"unsat")
            free = {k:v for k,v in base.items() if k!="two to one"}
            yield add("free_ratios",free|stable|high|small|{"positive quotas":opts["positive quotas"]},"sat")
            yield add("equal",free|stable|high|small|{"equal quotas":opts["equal quotas"]},"sat")
            yield add("equal_positive",free|stable|high|small|{"equal quotas":opts["equal quotas"],"positive quotas":opts["positive quotas"]},"unsat")
            yield add("free_fractional",free|stable|high|{"Y below three":f"(< v (* 3 {b}))","positive quotas":opts["positive quotas"]},"sat")
            flexible = free | stable | high | two | {"positive quotas":opts["positive quotas"]}
            def sub(*keys):
                return {k:opts[k] for k in keys}
            yield add("gap",flexible|sub("ratio floor","ratio ceiling"),"unsat")
            yield add("m_negative",flexible|sub("negative m","ratio ceiling"),"unsat")
            yield add("m_positive",flexible|sub("positive m","ratio floor"),"unsat")
            if not ej:
                yield add("high_near", flexible|sub("negative m","high side near"),"sat")
            if ej:
                yield add("low_near", flexible|sub("positive m","low side near"),"sat")
                yield add("linked_two_near",base|two|stable|{"at least 5.499":at_least("5499/1000")},"sat")
                g = base|stable|high|three
                yield add("linked_three",g,"sat")
                yield add("bound",g|{"A above 5/68":f"(> t (* (/ 5 68) {a}))"},"unsat")
                yield add("attained",g|{"A equals 5/68":f"(= t (* (/ 5 68) {a}))"},"sat")
                yield add("X_low",g|{"X below 1/4":f"(< u (* (/ 1 4) {b}))"},"unsat")
                yield add("X_high",g|{"X at least 1/2":f"(>= u (* (/ 1 2) {b}))"},"unsat")
                yield add("H_third",g|{"H one third":f"(= t (* (/ 1 12) {a}))"},"unsat")
                yield add("table7",g|{"A one twentieth":f"(= t (* (/ 1 20) {a}))"},"sat")

def check(model, j,e,ej,cx):
    # Independently substitute into the untransformed Cash and Cash equations.
    d = {k:F(v) for k,v in model.items()}
    m,n = d["m"],d["n"]
    A,X,Y = d["t"]/(abs(m) or 1), d["u"]/(abs(n) or 1), d["v"]/(abs(n) or 1)
    goods = [8+e, 8+e+(j if ej else 0),4+A,4+e]
    olive = [31,31+j,16,15]
    ki = [1+X,Y,j+e,j+e]
    H = sum(goods)-25
    N,N2,L,L2 = [o+m*g+n*k for o,g,k in zip(olive,goods,ki)]
    assert 0<A<1 and 0<X<1 and Y>0 and N==N2 and L==L2
    assert "goods closure" not in cx or 0<H<1
    assert "positive quotas" not in cx or min(N,L)>0
    assert "two to one" not in cx or N == 2*L
    assert "equal quotas" not in cx or N == L
    assert "visible KI-RO at least six" not in cx or sum(ki)>=6
    assert "Y below three" not in cx or Y<3
    assert "Y at most three" not in cx or Y<=3
    assert "Y is two plus X" not in cx or Y==2+X
    assert "Y is three plus X" not in cx or Y==3+X
    assert "at least 5.499" not in cx or sum(ki)>=F(5499,1000)
    assert "A equals 5/68" not in cx or A==F(5,68)
    assert "ratio floor" not in cx or N>=F(477,241)*L
    assert "ratio ceiling" not in cx or N<=F(456,215)*L
    assert "low side near" not in cx or N>(F(477,241)-F(1,1000000))*L
    assert "high side near" not in cx or N<(F(456,215)+F(1,1000000))*L
    assert "negative m" not in cx or m<0
    assert "positive m" not in cx or m>0
    if "A one twentieth" in cx:
        assert (A,X,Y,H,m,n,N,sum(ki)) == (F(1,20),F(1,3),F(10,3),F(3,10),5,F(-3,2),F(281,4),F(37,6))
    return {k:str(v) for k,v in dict(A=A,X=X,Y=Y,H=H,m=m,n=n,first=N,last=L,K=sum(ki)).items()}

def execute(dest):
    dest.mkdir(exist_ok=False)
    results = {}
    for name,j,e,ej,cx,status in cases():
        out = query(VARS,cx,dest/(name+".smt2"))
        assert out["status"]==status,(name,out)
        if status=="sat":
            out["unscaled"]=check(out["values"],j,e,ej,cx)
        else:
            part=dict(cx)
            for k in cx:
                trial={s:v for s,v in part.items() if s!=k}
                if query(VARS,trial)["status"]=="unsat": part=trial
            witnesses={}
            for k in part:
                other={s:v for s,v in part.items() if s!=k}
                w=query(VARS,other)
                assert w["status"]=="sat"
                witnesses[k]=w["values"]
            out.update(core=list(part),deletions=witnesses)
        results[name]=out
    (dest/"results.json").write_text(json.dumps(dict(z3=version,cases=results),indent=2)+"\n")
    return results

def main():
    if not __debug__: sys.exit("Run with assertions enabled")
    p=argparse.ArgumentParser()
    p.add_argument("--write",type=Path)
    opts=p.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        path=opts.write or Path(tmp)/"run"
        results=execute(path)
        if not opts.write:
            ref=HERE/"quota_queries"
            saved=json.loads((ref/"results.json").read_bytes())["cases"]
            assert set(saved)==set(results)
            for name,j,e,ej,cx,expected in cases():
                row=saved[name]
                assert row["status"]==expected
                assert (path/(name+".smt2")).read_bytes()==(ref/(name+".smt2")).read_bytes()
                if expected=="sat":
                    assert check(row["values"],j,e,ej,cx)==row["unscaled"]
                    assert all(ev(read(v),{k:F(x) for k,x in row["values"].items()}) is True for v in cx.values())
                else:
                    core={k:cx[k]for k in row["core"]}
                    assert set(core)==set(row["deletions"])
                    assert query(VARS,core)["status"]=="unsat"
                    for key,w in row["deletions"].items():
                        assert all(ev(read(v),{k:F(x) for k,x in w.items()}) is True for n,v in core.items() if n!=key)
        fits=sum(r["status"]=="sat" for r in results.values())
        drops=sum(len(r.get("deletions",{})) for r in results.values())
        print(f"Two quotas, Z3 {version}. {len(results)} cases, {fits} sat, {len(results)-fits} unsat, {drops} deletion witnesses.")
if __name__=="__main__":
    main()
