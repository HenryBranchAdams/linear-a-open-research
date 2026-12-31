"""Exhaustive inverse solutions for two-face histories under free unit conversions."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

import sys
from pathlib import Path
from tempfile import TemporaryDirectory
import json

HERE = Path(__file__).resolve().parent
ITER = HERE.parents[1]
sys.path[:0] = [str(ITER / "056"),str(ITER)]
from cases import Study
from check_056_060 import replay

# Label, HT 95a, HT 95b, HT 86a, marked block, abbreviated for the equations.
FULL = [
    ("KU-NI-SU",10,10,20,"P"), ("SA-RU",20,10,20,"P"), ("DI-DE-RU",10,10,20,"P"),
    ("Q",7,10,10,"P"), ("DA-ME",10,10,20,"Q"), ("MI-NU-TE",10,10,20,"Q")]
MASKS = ((1,1),(1,0),(0,1))


def rowset(merge):
    return [r for r in FULL if merge or r[0]!="Q"]


def histories(merge=True):
    rows = rowset(merge)
    for flags in product(MASKS,repeat=len(rows)):
        refs = {}
        ignored = []
        fixed = set()
        for (name,a,b,c,g),(i,j) in zip(rows,flags):
            if not i: ignored.append(name+".a")
            if not j: ignored.append(name+".b")
            A,B = F(i*a,c),F(j*b,c)
            C,D = refs.setdefault(g,(A,B))
            if B != D: fixed.add((C-A)/(B-D))
            elif A!=C: break
        else:
            if len(fixed)>1: continue
            y = next(iter(fixed),None)
            if y is not None and y<=0: continue
            yield ignored,y,refs,flags


def ratios(ignored, y, refs, flags):
    if y is None: y=F(1)
    p,q = [a+b*y for a,b in refs.values()]
    for (name,a,b,c,g),(i,j) in zip(rowset(len(flags)==6),flags,strict=True):
        assert i*a+j*b*y==c*(p if g=="P" else q)
    return y,p,q


def algebra():
    merged=list(histories(True))
    basic=list(histories(False))
    assert Counter(len(i[0]) for i in merged)=={2:1,4:5,6:2}
    assert Counter(len(i[0]) for i in basic)=={1:1,3:9,5:18}
    assert all(t[1] is not None for t in merged)
    vectors={ratios(*r) for r in merged}
    assert {p/q for _,p,q in vectors}=={F(7,12),F(1),F(7,5),F(2)}
    assert min(p for _,p,q in vectors)==F(7,10) and min(q for _,p,q in vectors)==F(1,2)
    for group, omit in ((merged,["SA-RU.b","Q.a"]),(basic,["SA-RU.b"])):
        for r in group:
            x=ratios(*r)
            if len(r[0])==len(omit):
                assert r[0]==omit and x==(1,1,1)
    # Conservative envelopes. Even allowing nearest half-unit errors on
    # all four counts, or a whole unit on each A574 alone, misses all ratios.
    for h,k in [(0,0),(F(1,2),F(1,2)),(0,1)]:
        low=F((60-h)*(62-k),(74+h)*(48+k))
        high=F((60+h)*(63+k),(74-h)*(48-k))
        assert 1 < low < high < F(7,5)
    for a,b in product((0,20),(0,1)):
        lo=F(60*(62+a),74*(48+4*b))
        hi=F(60*(63+a),74*(48+3*b))
        ok={p/q for _,p,q in vectors if lo < p/q < hi}
        print("extra A517 first, extra 3D second",a,b,"viable",sorted(ok))
        assert ok=={(0,0):set(),(20,0):{F(7,5)},(0,1):{F(1)},(20,1):set()}[a,b]
    assert 60*(82+F(22,25))==74*48*F(7,5)
    assert 60*(62+F(19,20))==74*(51+F(3,74))
    # With I+A574 attached to the second A574 there is no viable scale.
    for b in (0,1):
        assert F(7,12)<F(60*62,74*(68+4*b))<F(60*63,74*(68+3*b))<1
    return merged


def constraints(merge):
    out={"units":"(and (> p 0) (> q 0) (> y 0))"}
    keys=[]
    for i,(name,a,b,c,g) in enumerate(rowset(merge)):
        u,v=f"a{i}",f"b{i}"
        keys.extend([u,v])
        out[f"mask_{name}"]=f"(and (or (= {u} 0) (= {u} 1)) (or (= {v} 0) (= {v} 1)) (> (+ {u} {v}) 0))"
        out[f"amount_{name}"]=f"(= (* {c} {g.lower()}) (+ (* {a} {u}) (ite (= {v} 1) (* {b} y) 0)))"
    return out,keys


def study(dest):
    algebra()
    s=Study(dest,"y p q z "+" ".join(f"a{i} b{i}" for i in range(6)))
    for merge in (False,True):
        rows=rowset(merge)
        base,keys=constraints(merge)
        tag="merged" if merge else "exact"
        def ask(suffix,extra,expect,core=False,split=False):
            name=tag+"_"+suffix
            equations=base.copy()
            if split:
                equations["amount_SA-RU"]=equations["amount_SA-RU"].replace("10 y","10 z")
                assert "10 z" in equations["amount_SA-RU"]
                equations["unit_before_break"]="(> z 0)"
            s.test(name,equations|extra,expect,core)
            if expect=="sat":
                vals={k:F(x) for k,x in s.answers[name]["values"].items()}
                mask=tuple((vals[f"a{i}"],vals[f"b{i}"]) for i in range(len(rows)))
                if "positive_JA" in extra:
                    x=F(296,5)*vals["p"]/vals["q"]-62
                    assert 0 < x < 1
                    assert (62+x)/(74*vals["p"]) == 48/(60*vals["q"])
                for (name,a,b,c,g),(m,n) in zip(rows,mask,strict=True):
                    rate = vals["z"] if split and name=="SA-RU" else vals["y"]
                    assert c*vals[g.lower()]==a*m+b*n*rate
                if not split:
                    assert any(flags==mask for *_,flags in histories(merge))
        got=len(keys)-(2 if merge else 1)
        budget={"at_least":f"(>= (+ {' '.join(keys)}) {got})"}
        ask("base",{},"sat")
        ask("full",{"all":f"(= (+ {' '.join(keys)}) {len(keys)})"},"unsat",True)
        ask("minimum",budget,"sat")
        ask("block",budget|{"different":"(not (and (= y 1) (= p 1) (= q 1) (= b1 0)"+
                       (" (= a3 0)" if merge else "")+"))"},"unsat")
        ask("small",{"subunits":"(and (< p (/ 1 2)) (< q (/ 1 2)))"},
            "unsat" if merge else "sat",merge)
        if not merge:
            ask("small_with_a",{"subunits":"(and (< p (/ 1 2)) (< q (/ 1 2)))",
                "some_a":"(> (+ a0 a1 a2 a3 a4) 0)"},"unsat")
        if merge:
            ask("bounds",{"any_below":"(or (< p (/ 7 10)) (< q (/ 1 2)))"},"unsat")
            ask("scales",{"outside":"(not (or (= (* 12 p) (* 7 q)) (= p q) (= (* 5 p) (* 7 q)) (= p (* 2 q))))"},"unsat")
        link={"positive_JA":"(> (* 148 p) (* 155 q))","proper_JA":"(< (* 296 p) (* 315 q))"}
        ask("HT120",link,"unsat" if merge else "sat",merge)
        if not merge:
            separate="(and (= a0 0) (= a1 0) (= a2 0) (= b3 0) (= b4 0) (= (* 2 p) y) (= (* 2 q) 1))"
            ask("HT120_block",link|{"different":f"(not {separate})"},"unsat",True)
            ask("HT120_witness",link|{"tail_half":"(= (* 592 y) 625)"},"sat")
        small={"subunits":"(and (< p (/ 1 2)) (< q (/ 1 2)))"}
        ask("split_full",{"all":f"(= (+ {' '.join(keys)}) {len(keys)})"},
            "unsat" if merge else "sat",split=True)
        ask("split_HT120",link,"unsat" if merge else "sat",split=True)
        ask("split_small",small,"unsat" if merge else "sat",split=True)
        ask("split_small_unequal",small|{"unequal":"(not (= p q))"},"unsat",split=True)
    s.save()
    return {k:v["status"] for k,v in s.answers.items()}


def check():
    with TemporaryDirectory() as temp:
        p=Path(temp)
        expected=study(p)
        stored=json.loads((HERE/"results.json").read_text())["cases"]
        assert expected=={k:v["status"] for k,v in stored.items()}
        assert {x.stem for x in (HERE/"queries").glob("*.smt2")}==set(expected)
        totals=Counter()
        for k in sorted(expected):
            rel=Path("queries")/(k+".smt2")
            assert (HERE/rel).read_bytes()==(p/rel).read_bytes()
            replay(HERE/rel,p/"again.smt2",totals)
        print("PASS ledger",dict(totals))


if __name__=="__main__":
    if len(sys.argv)>1:
        study(Path(sys.argv[1]))
    else:
        check()
