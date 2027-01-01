"""SMT-LIB check of quarter-mm placement inequalities for four KH fractions.

Use C055's Z3 engine for row disjunctions. Each side gives a lower or
upper bound on x conditional on the y grid choice. Scaling by 4 and
rounding the one-sided bounds to integers yields integral endpoints.
Checking real overlap therefore suffices for a grid witness. This does
not check the clay, the hand tracing or the registration itself.
"""
from __future__ import annotations

from fractions import Fraction
import json
import math
import sys

from arc import combined
from gap import HERE, intervals, placements, score, shape

sys.path.insert(0, str(HERE.parents[2]/"055/formal"))
from engine import query


def formulas(data,delta):
    bounds = [(round(4*y),math.ceil(4*max(l-delta,a)),math.floor(4*min(r+delta,b)))
              for y,l,r,a,b in data]
    assert all(0<lo<300 and 0<hi<300 for _,lo,hi in bounds)
    left = [f"(and (= y {y}) (>= x {lo}))" for y,lo,_ in bounds]
    right = [f"(and (= y {y}) (<= x {hi}))" for y,_,hi in bounds]
    return bounds,{"LEFT_22":"(or "+" ".join(left)+")",
                   "RIGHT_41":"(or "+" ".join(right)+")"}


def one(data,delta,dump=None):
    bounds,cx = formulas(data,delta)
    result = query("x y",cx,dump)
    candidates = [(y,x) for y,lo,hi in bounds for x in range(lo,hi+1)]
    assert bool(candidates)==(result["status"]=="sat")
    top = score(data)[0]
    assert bool(candidates)==(top is not None and top[0]>=-delta)
    if candidates:
        x,y = [Fraction(result["values"][k]) for k in "xy"]
        # A satisfying rational solution yields a grid solution by ceiling x.
        assert (y,math.ceil(x)) in candidates
        y,x = min(candidates)
        return {"status":"sat","xy":[x,y],"n_xy":len(candidates)}
    # Reduced conflict consists of the two complete side requirements.
    # Neither side by itself is contradictory. Endpoints are canonical
    # deletion witnesses, inverse to the omitted side.
    y,l,r = bounds[0]
    assert l>r
    return {"status":"unsat","omit_LEFT_22":[r,y],"omit_RIGHT_41":[l,y]}


def run(make=False):
    out = {}
    for pos,m in placements():
        for c in (0,81,84,87):
            for name in ("B11","B12","B13","K14","K16","J12b","J15a","J29","unit22"):
                data = intervals(shape(name),combined(c,m))
                for delta in (0,1):
                    key = f"{pos}-{c}-{name}-{delta}"
                    save = pos=="similarity_clear" and c in (0,84) and name in ("B11","B12") and not delta
                    target = HERE/(key+".smt2")
                    if make and save:
                        assert not target.exists()
                    out[key] = one(data,delta,target if save and make else None)
                    if save and not make:
                        bounds,cx = formulas(data,delta)
                        text = target.read_text()
                        assert all("(assert "+v+")" in text for v in cx.values())
    return out


if __name__ == "__main__":
    save = sys.argv[1:]==["--new"]
    results = run(save)
    if save:
        with (HERE/"smt.json").open("x") as f:
            json.dump(results,f,sort_keys=True,indent=1)
            f.write("\n")
    else:
        assert results==json.loads((HERE/"smt.json").read_text())
    print(len(results),"quarter-mm row disjunctions checked")
