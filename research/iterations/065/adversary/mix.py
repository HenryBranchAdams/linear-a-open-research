"""HT 116/101 oil scale and fixed-inclusion rival. See MIX_PLAN.md."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter
import sys
import json
from ledger import Study,replay

HERE=Path(__file__).resolve().parent/"mix"


def exact():
    # Same mark mask on the two documents. x is free to have its own
    # identity or equal any of the other marks.
    for q in (5,6):
        A=(8,8,2)
        B=(5,1,q,5,1)
        def included(xs,total):
            return [mask for mask in product(range(2),repeat=len(xs))
                    if sum(a*b for a,b in zip(xs,mask,strict=True))==total]
        a,b=included(A,10),included(B,17)
        assert a==[(0,1,1),(1,0,1)]
        assert len(b)==(1 if q==5 else 2)
        good=[(d,k,m,u,x) for d,k,m,u,x in product(range(2),repeat=5)
              if (u,m,k) in a and (d,k,m,x,m) in b]
        assert good==([(1,1,1,0,1)] if q==5 else [])
    # Positive approaches to the open endpoint when q=6 and x is free.
    for den in [1,2,10,100,1000]:
        k=F(1,den)
        d=x=F(1)
        m=1-k/7
        u=F(1,4)-3*k/28
        assert 5*d+k+7*m+5*x==17 and 8*u+8*m+2*k==10
        assert all(0<r<=1 for r in (d,k,m,u,x))
    # When q=5, a common ceiling arbitrarily above 1 revives an
    # exhaustive fit. Construct witnesses with and without x=k.
    for den in (20,40,100,1000):
        e=F(1,den)
        for same in [False,True]:
            d=x=1+e
            k=1+e if same else 1-16*e
            u=19*e/12 if same else 3*e
            m=(5-k-4*u)/4
            assert 5*d+k+6*m+5*x==17 and 8*u+8*m+2*k==10
            assert all(0<r<=1+e for r in (d,k,m,u,x))


def run(folder):
    exact()
    s=Study(folder,"d k m u x t a b r h")
    # a = unmarked HT 101 count, b = HT 116 total, r = omitted
    # amount added at 116, h = amount lost from 101's plain entry.
    pos={v+"_pos":f"(> {v} 0)" for v in "dkmux"}
    cap={v+"_cap":f"(<= {v} t)" for v in "dkmux"}
    def case(name,extra=None,result="sat",q=5,base=None,core=False):
        facts=dict(A="(= a 10)",B="(= b 17)",unit="(= t 1)",
                   no_other116="(= r 0)",no_lost101="(= h 0)")
        if base:
            facts.update(base)
        constraints=pos|cap|facts|{
          "KU_RO":f"(= (+ (* 5 d) k (* {q+1} m) (* 5 x) r) b)",
          "summary":"(= (+ (* 8 u) (* 8 m) (* 2 k)) (+ a h))"}|(extra or {})
        s.test(name,constraints,result,core)
        if result=="sat":
            v={k:F(y) for k,y in s.answers[name]["values"].items()}
            d,k,m,u,x,t,a,b,r,h=(v[z] for z in "dkmuxtabrh")
            assert all(0<w<=t for w in (d,k,m,u,x))
            assert 5*d+k+(q+1)*m+5*x+r==b
            if not extra or "summary" not in extra:
                assert 8*u+8*m+2*k==a+h
            if "omit_U" in name: assert 8*m+2*k==a+h
            if "omit_MI" in name: assert 8*u+2*k==a+h
            if "omit_KI" in name: assert 8*u+8*m==a+h
            if extra and "same" in extra: assert x==k
    # Query claim and contrary from the same loose base.
    case("separate",{"summary":"(= a a)"})
    case("separate_not_summary",{"summary":"(not (= (+ (* 8 u) (* 8 m) (* 2 k)) (+ a h)))"})
    case("separate_alternate_sizes",{"summary":"(= a a)","not_all":
         "(not (and (= d 1) (= k 1) (= m 1) (= x 1)))"},"unsat",core=True)
    case("all",result="unsat",core=True)
    case("omit_U",{"summary":"(= (+ (* 8 m) (* 2 k)) a)"})
    case("omit_MI",{"summary":"(= (+ (* 8 u) (* 2 k)) a)"})
    case("omit_KI",{"summary":"(= (+ (* 8 u) (* 8 m)) a)"})
    case("all_6",q=6)
    case("all_6_limit",{"upper":"(>= (* 4 u) 1)"},"unsat",q=6,core=True)
    case("all_6_equal",{"same":"(= x k)","limit":"(= (* 7 u) 1)"},q=6)
    case("all_6_equal_limit",{"same":"(= x k)","upper":"(> (* 7 u) 1)"},"unsat",q=6,core=True)
    case("all_6_equal_DI",{"same_DI":"(= x d)"},q=6)
    case("larger",base={"unit":"(> t 1)"})
    case("larger_limit",{"too_large":"(> u (* 3 (- t 1)))"},"unsat",base={"unit":"(> t 1)"})
    case("larger_equal_limit",{"same":"(= x k)","too_large":"(> (* 12 u) (* 19 (- t 1)))"},
         "unsat",base={"unit":"(> t 1)"})
    case("unseen116",base={"no_other116":"(and (> r 0) (< r 1))"})
    case("lost101",base={"no_lost101":"(and (> h 0) (< h 1))"})
    case("lost101_quarter",{"quarter":"(>= (* 4 u) 1)"}, "unsat",
         base={"no_lost101":"(and (> h 0) (< h 2))"})
    case("lost101_two",{"quarter":"(= (* 4 u) 1)"},base={"no_lost101":"(= h 2)"})
    case("B_lower",base={"B":"(= b 16)"})
    case("B_higher",result="unsat",base={"B":"(= b 18)"})
    case("A_lower",result="unsat",base={"A":"(= a 9)"})
    case("A_higher",base={"A":"(= a 11)"})
    s.save()
    return {k:v["status"] for k,v in s.answers.items()}


def check():
    with TemporaryDirectory() as folder:
        p=Path(folder)
        expected=run(p)
        data=json.loads((HERE/"results.json").read_text())["cases"]
        assert expected=={k:v["status"] for k,v in data.items()}
        assert {x.stem for x in (HERE/"queries").glob("*.smt2")}==set(expected)
        count=Counter()
        for k in expected:
            rel=Path("queries")/(k+".smt2")
            assert (HERE/rel).read_bytes()==(p/rel).read_bytes()
            replay(HERE/rel,p/"again.smt2",count)
        print("PASS oil summary",dict(count))


if __name__=="__main__":
    if len(sys.argv)>1:
        run(Path(sys.argv[1]))
    else:
        check()
