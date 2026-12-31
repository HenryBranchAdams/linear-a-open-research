"""HT 123a scope and custody. Discrete projections over real-valued quantities."""
import argparse
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path

from proof import HERE, Study, omit

S = "i j k l".split()
VARS = "i j k l q x y C E J V H t w d n T"


def oneof(a, values):
    return "(or " + " ".join(f"(= {a} {v})" for v in values) + ")"


def add(args):
    return "(+ " + " ".join(args) + ")"


def signed(names):
    return add([f"(ite (= {s} 1) {v} (ite (= {s} 0) 0 (- {v})))"
                for s, v in zip(S, names, strict=True)])


def mask(q, signs):
    return "(and " + " ".join(f"(= {s} {x})" for s, x in zip(
        ["q"] + S, (q,) + signs, strict=True)) + ")"


def projection(lo, hi, limit=3, cap=1, fixed=None):
    """Compute all and only the intersecting open intervals, including cancellations."""
    ans = []
    for q in range(limit + 1):
        for p in itertools.product((-1, 0, 1), repeat=4):
            a, b, c, d = p
            total = a + b*q
            widths = [a, b]
            if fixed is None:
                widths.append((c+d)*cap)
            else:
                total += (c+d)*fixed
            left = total + sum(min(x, 0) for x in widths)
            right = total + sum(max(x, 0) for x in widths)
            possible = ((lo <= left and (hi is None or hi >= left)) if left == right else
                        (lo < right and (hi is None or hi > left)))
            if possible:
                ans.append((q, p))
    return ans


def membership(path=None):
    out = path or HERE / "membership"
    m = Study(out, VARS, write=path is not None)
    base = {
        "orientation": "(and " + " ".join(oneof(x, ["(- 1)", 0, 1]) for x in S) + ")",
        "count": oneof("q", range(4)),
        "first_X": "(and (> x 0) (< x 1))",
        "second_remainder": "(and (> y 0) (< y 1))",
        "equal_JE": "(and (> C 0) (< C 1))",
        "scope": "(= T (+ w " + signed(["(+ 1 x)", "(+ q y)", "C", "C"]) + "))",
        "no_opening": "(= w 0)",
    }
    m.test("base", base, "sat")
    all_four = "(and (= i 1) (= j 1) (= k 1) (= l 1))"
    expected = {}
    for label, lo, hi, limit, cap, fixed in [
        ("five", 5, 5, 3, 1, None), ("six", 6, 6, 3, 1, None),
        ("open_six", 6, None, 3, 1, None), ("seven", 7, 7, 3, 1, None),
        ("low_count", 6, None, 2, 1, None),
        ("overflow", 6, None, 2, 2, None),
        ("quarters", 6, None, 3, 1, Q(3,4)),
    ]:
        b = base | {"count": oneof("q", range(limit+1)),
                    "equal_JE": f"(and (> C 0) (< C {cap}))" if fixed is None else "(= (* 4 C) 3)"}
        claim = f"(= T {lo})" if hi == lo else f"(>= T {lo})"
        m.test(label + "_base", b, "sat")
        m.pair(label + "_claim", b, claim, "sat", "sat")
        b = dict(b, closing=claim)
        allowed = projection(lo, hi, limit, cap, fixed)
        expected[label] = [[q, "".join({-1:"-", 0:"0", 1:"+"}[v] for v in p)] for q, p in allowed]
        for idx, (q, p) in enumerate(allowed):
            # Use standard SMT-LIB syntax for negative numerals.
            expr = mask(q, p).replace(" -1)", " (- 1))")
            m.test(f"{label}_point_{idx}", dict(b, point=expr), "sat")
        block = "(or " + " ".join(mask(q, p) for q, p in allowed) + ")"
        m.pair(label + "_project", b, block.replace(" -1)", " (- 1))"), "sat", "unsat")
    assert expected["low_count"] == [[2,"++++"]]
    assert expected["open_six"] == [[2,"++++"],[3,"++0+"],[3,"+++0"],[3,"++++"]]

    o = signed(["31", "(+ 31 J)", "16", "15"])
    g = signed(["(+ 8 E)", "(+ 8 V)", "(+ 4 t)", "(+ 4 E)"])
    ext = base | {
        "J": "(and (> J 0) (< J 1))",
        "E": "(and (> E 0) (< E 1))",
        "V": "(and (>= V 0) (< V 1))",
        "third": "(and (> t 0) (< t 1))",
        "H": "(and (> H 0) (< H 1))",
        "olive": f"(= (+ 93 J) (+ {o} n))",
        "goods": f"(= (+ 25 H) (+ {g} d))",
        "no_lost_olive": "(= n 0)",
        "no_lost_goods": "(= d 0)",
    }
    for name, b in [("olive",omit(ext,"goods")), ("goods",omit(ext,"olive")), ("common",ext)]:
        m.test(name, b, "sat")
        m.pair(name + "_scope", b, all_four, "sat", "unsat")
    m.pair("common_six", ext, "(>= T 6)", "sat", "sat")
    m.pair("common_low_count", ext | {"closing":"(>= T 6)"}, "(<= q 1)", "unsat", "sat")
    m.pair("unbounded_q", omit(base, "count") | {"stress":"(= q 4)", "end":"(= T 6)"},
           all_four, "sat", "sat")
    # Can an opening or a positive complete fifth row rescue one stroke?
    low = omit(ext,"no_opening") | {"one":"(= q 1)", "closing":"(= T 6)",
                                  "quarters":"(= (* 4 C) 3)"}
    m.test("opening", low, "sat")
    m.pair("opening_bound", low, "(> w (/ 1 2))", "sat", "unsat")
    lost = omit(omit(low,"no_lost_olive"),"no_lost_goods") | {
        "missing": "(and (> d 0) (> n 0) (> w 0))"}
    m.test("replacement", lost, "sat")
    m.pair("fifth_row", lost, all_four, "unsat", "sat")
    # Gross, observed, and status are distinct dimensions. No transfer sign.
    ej = ext | {"half": "(= (* 2 J) 1)", "quarter": "(= (* 4 E) 1)",
                "additive": "(= C (+ J E))", "goods_tail": "(= V C)",
                "closing": "(>= T 6)", "two": "(= q 2)", "ceiling": "(<= (+ J H) 1)"}
    m.test("closed_two", ej, "sat")
    m.pair("closed_two_tails", ej, "(and (> x (+ t (/ 1 4))) (> y (+ t (/ 1 4))))", "sat", "unsat")
    m.pair("closed_two_equal", ej, "(= x y)", "sat", "sat")
    m.pair("no_ceiling", omit(ej,"ceiling"), "(or (<= x t) (<= y t))", "sat", "sat")
    m.pair("E_only", ej | {"goods_tail":"(= V E)"}, "(or (<= x t) (<= y t))", "sat", "sat")
    m.finish()
    f = out / "projections.json"
    data = json.dumps(expected, indent=1) + "\n"
    if path is not None:
        f.write_text(data)
    else:
        assert data == f.read_text()


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--write", type=Path)
    membership(args.parse_args().write)
