"""KH 7a / KH 22 conditional bounds. No arguments checks saved results without editing.
Pass --out NEW_DIRECTORY to materialize a fresh set of queries and witnesses.
"""
import argparse
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "055/formal"))
from engine import query, version, read, ev

if not __debug__:
    sys.exit("Run with Python assertions enabled.")

VARS = "u v k l b c t"
NS = (18, 28, 38)
CUTS = {18: F(7, 20), 28: F(7, 30), 38: F(7, 40)}


def sm(x):
    x = F(x)
    return f"(/ {x.numerator} {x.denominator})"


def pool(n, amount, continuous=False):
    if continuous:
        return f"(and (<= (* {n} u) {amount}) (<= {amount} (* {n} v)))"
    pieces = [f"(= (+ (* {n-i} u) (* {i} v)) {amount})" for i in range(n+1)]
    return "(or " + " ".join(pieces) + ")"


def model(counts, *, linked=False, exact=True, continuous=False, cap=True):
    # J=1/2, E=1/4. All amounts share one scale. k and l denote signs.
    # u and v denote the two rates. c denotes a possible additive continuation.
    clauses = {
        "rates": "(and (> u 0) (< u v))",
        "fraction signs": "(and (> l 0) (< l k) (< k (/ 1 8)) (> b 0) (< b (/ 1 4)))",
        "last tail": "(= c 0)" if exact else "(>= c 0)",
        "KH7a ten": pool(10, "(/ 1 2)", continuous),
        "KH7a four": pool(4, "b", continuous),
        "KH11 three": pool(3, "(+ k l)", continuous),
        "KH22 seven hypothetical": pool(7, "t", continuous),
    }
    if linked:
        clauses["rates equal signs"] = "(and (= u l) (= v k))"
    if cap:
        clauses["bounded ratio"] = "(<= v (* 2 u))"
    for n in counts:
        clauses[f"KH7a candidate {n}"] = pool(n, "(+ (/ 7 4) l c)", continuous)
    return clauses


def cases():
    for n in NS:
        for label, kw, ok in [
            ("linked_closed", dict(linked=True, cap=False), n == 38),
            ("linked_open", dict(linked=True, cap=False, exact=False), n != 18),
            ("bounded_closed", {}, n != 18),
        ]:
            yield f"{label}_{n}", model([n], **kw) | {"sub-quarter": "(< t (/ 1 4))"}, ok
        # In the weak model below, even the 4, 3 and 7 mixtures and signs are relaxed.
        # The lower cut still applies, so it also holds in all stronger models.
        weak = {"positive ordered": "(and (> u 0) (< u v))",
                "ratio": "(<= v (* 2 u))",
                "ten": pool(10, "(/ 1 2)"),
                "surviving amount": f"(> (* {n} v) (/ 7 4))",
                "seven floor": "(>= t (* 7 u))",
                "below cut": f"(< t {sm(CUTS[n])})"}
        yield f"below_{n}", weak, False
        yield f"attain_{n}", model([n]) | {"at cut": f"(= t {sm(CUTS[n])})",
                                           "B fifth": "(= b (/ 1 5))"}, True
    yield "continued_28", model([28], linked=True, exact=False, cap=False) | {
        "synthetic half tail": "(= (* 2 c) l)", "T": "(= t (/ 7 30))",
        "B fifth": "(= b (/ 1 5))"}, True
    yield "continuous_exclude", model([28], exact=False, continuous=True) | {
        "at or below continuous cut": "(<= t (/ 7 32))"}, False
    yield "continuous_near", model([28], continuous=True) | {
        "just above": "(< t (+ (/ 7 32) (/ 1 100000)))"}, True
    yield "common_28_38", model([28, 38]) | {"T": "(= t (/ 7 30))",
                                             "B fifth": "(= b (/ 1 5))"}, True
    for cap in (True, False):
        yield "triple_" + ("capped" if cap else "free"), model(NS, cap=cap) | {
            "T": "(= t (/ 7 40))", "share ceiling": "(< v (/ 1 8))",
            "low SU": "(and (= t (* 7 u)) (= (+ k l) (* 3 u)))"}, not cap
    yield "small_ratio_change", model([28], cap=False) | {
        "B fifth": "(= b (/ 1 5))", "slightly larger cap": "(<= v (* (/ 2001 1000) u))",
        "below cut": "(< t (/ 7 30))"}, True

    # Compare SU 3 and SU 7 without KH 7. The amounts are C = K + L2 and T.
    su = {"ordered": "(and (> u 0) (< u v))", "KH11": pool(3, "(+ k l)"),
          "KH22": pool(7,"t")}
    yield "repeat_capped", su | {"cap":"(<= v (* 2 u))","copy":"(= t (+ k l))"}, False
    yield "repeat_boundary", su | {"cap":"(<= (* 3 v) (* 7 u))","copy":"(= t (+ k l))",
                                  "signs":"(and (> l 0) (< l k) (< k (/ 1 8)))"}, True
    reverse = {"KH7b SI14":pool(14,"2")}
    yield "reverse_capped", reverse | {"ordered": "(and (> u 0) (< u v))",
                                     "ten":pool(10,"(/ 1 2)"), "ratio":"(<= v (* 2 u))"}, False
    for n in NS:
        # No recourse to either KH 11 or the lost KH 22 entry.
        side = model([n], cap=False)
        del side["KH11 three"], side["KH22 seven hypothetical"]
        side.update(reverse)
        side["fifth"] = "(= b (/ 1 5))"
        yield f"reverse_fifth_{n}", side, n != 38
    yield "reverse_fifth_open_38", model([38], cap=False, exact=False) | reverse | {
        "fifth":"(= b (/ 1 5))", "extension":"(= c (/ 1 10))"}, True
    yield "reverse_symbolic_B_38", model([38], cap=False) | reverse, True
    yield "reverse_common_18_28", model([18,28], cap=False) | reverse | {
        "fifth":"(= b (/ 1 5))", "K":"(= k (/ 1 10))", "L2":"(= l (/ 1 20))"}, True


def independent():
    # Integer arithmetic and direct substitutions, independent of SMT.
    # 10u+p(v-u)=1/2 and v<=2u force u>=1/(20+2p), v<=1/(10+p).
    best = {}
    for n in NS:
        ps = [p for p in range(11) if F(n,10+p) > F(7,4)]
        best[n] = min(F(7,20+2*p) for p in ps)
    assert best == CUTS
    # All SU shares are u. Every tuple specifies a complete construction.
    # n, u, v, p, q, r, l, c. Compute k, b and t from these inputs.
    rows = []
    for name, n, u, v, p, q, r, l, c in [
        ("lower",18,F(1,20),F(1,10),0,0,18,F(1,20),0),
        ("lower",28,F(1,30),F(1,15),5,2,25,F(1,60),0),
        ("lower",38,F(1,40),F(1,20),10,4,33,F(1,40),0),
        ("continued",28,F(1,30),F(1,15),5,2,26,F(1,30),F(1,60)),
        ("ambiguity",38,F(1,30),F(1,15),5,2,15,F(1,60),0),
        *(("uncapped",n,F(1,40),F(13,120),3,1,16-3*i,F(1,30),0)
          for i,n in enumerate(NS))]:
        k, b, t = 3*u-l, 4*u+q*(v-u), 7*u
        assert 0 < l < k < F(1,8) and 0 < b < F(1,4) and 0 < u < v < F(1,8)
        assert 0<=p<=10 and 0<=q<=4 and 0<=r<=n
        assert 10*u+p*(v-u) == F(1,2) and n*u+r*(v-u) == F(7,4)+l+c
        if name=="uncapped":
            assert t == F(7,40) and b == F(11,60)
        else:
            assert v == 2*u and b == F(1,5)
        if name=="lower":
            assert t == CUTS[n]
        if name=="continued":
            assert 2*c == l == u and k == v and t == F(7,30)
        rows.append(dict(case=name,n=n,u=u,v=v,p=p,q=q,r=r,K=k,L2=l,B=b,extra=c,T=t))
    # Shared u,v on both faces. The high rate is independent of sign K.
    u, v = F(1,20), F(3,20)
    assert 10*u==F(1,2) and 4*u==F(1,5) and u+13*v==2
    assert 3*u==F(1,10)+F(1,20)
    for n,r,c in [(18,9,0),(28,4,0),(38,0,F(1,10))]:
        assert n*u+r*(v-u)==F(7,4)+F(1,20)+c
        rows.append(dict(case="reverse",n=n,u=u,v=v,p=0,q=0,r=r,K=F(1,10),
                         L2=F(1,20),B=F(1,5),extra=c,T=7*u,reverse_high=13))
    return json.loads(json.dumps(rows,default=str))


def verify_witness(clauses, values):
    d = {key: F(val) for key,val in values.items()}
    assert set(d) == set(VARS.split())
    for name,expr in clauses.items():
        assert ev(read(expr), d) is True, name


def run(out, checking):
    out.mkdir(parents=True, exist_ok=False)
    old = json.loads((ROOT/"results.json").read_text()) if checking else {}
    rows = {}
    for key, clauses, expected in cases():
        path = out / (key+".smt2")
        ans = query(VARS, clauses, path)
        assert ans["status"] == ("sat" if expected else "unsat"), key
        if key.startswith("below_"):
            keep = clauses.copy()
            for label in clauses:
                smaller = {a:b for a,b in keep.items() if a!=label}
                if query(VARS, smaller)["status"] == "unsat":
                    keep = smaller
            drops = {}
            for label in keep:
                smaller = {a:b for a,b in keep.items() if a!=label}
                alt = query(VARS, smaller)
                assert alt["status"] == "sat"
                drops[label] = alt["values"]
            ans.update(core=list(keep), after_dropping=drops)
        if checking:
            ref = old["results"][key]
            assert ref["status"] == ans["status"]
            assert path.read_bytes() == (ROOT/"queries"/path.name).read_bytes(), key
            if expected:
                verify_witness(clauses, ref["values"])
            if "core" in ans:
                assert ans["core"] == ref["core"]
                for drop in ref["core"]:
                    verify_witness({a:clauses[a] for a in ref["core"] if a!=drop},
                                   ref["after_dropping"][drop])
        rows[key] = ans
    result = dict(z3=version, exact=independent(), results=rows)
    if checking:
        assert set(rows)==set(old["results"])=={p.stem for p in (ROOT/"queries").glob("*.smt2")}
        assert result["exact"]==old["exact"]
    else:
        (out.parent/"results.json").write_text(json.dumps(result,indent=2)+"\n")
    print("C059",version,dict(Counter(ans["status"] for ans in rows.values())),
          "direct constructions",len(result["exact"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if args.out is None:
        with tempfile.TemporaryDirectory() as tmp:
            run(Path(tmp)/"queries", True)
    else:
        args.out.mkdir(parents=True,exist_ok=False)
        run(args.out/"queries", False)
