"""HT 123a. Exact original-variable nonlinear system, including the other closing only."""
import argparse
from pathlib import Path
from proof import HERE, Study, omit

VARS = "k1 k2 C J E t V H a b p w"
K = "(+ k1 k2 (* 2 C))"
SIX = f"(>= {K} 6)"
WINDOW = "(and (> k2 1) (< k2 2))"
SAME = "(or (= k2 (- k1 1)) (= k2 k1) (= k2 (+ k1 1)) (= k2 (+ k1 2)))"
E_ONLY = {"second_tail": "(= V E)"}
SHARP = {
    "plus": ("(> (* 28 k2) 29)", "(< (* 250 k2) 447)", f"(< (* 250 {K}) 1339)"),
    "minus": ("(and (> (* 4000 k2) 4397) (> (* (- (* 4000 k2) 4397) (- (* 4000 k2) 4397)) 220409))",
              "(< (* 40 k2) 71)", f"(< (* 5 {K}) 26)"),
}


def base(sign):
    op = {"plus": "+", "minus": "-"}[sign]
    tests = {
        "rates": "(and (> a 0) (> b 0))",
        "linear": "(= p 0)",
        "J_proper": "(and (> J 0) (< J 1))",
        "J_half": "(= (* 2 J) 1)",
        "E_proper": "(and (> E 0) (< E 1))",
        "V_proper": "(and (>= V 0) (< V 1))",
        "C_proper": "(and (> C 0) (< C 1))",
        "third_tail": "(and (> t 0) (< t 1))",
        "H_proper": "(and (> H 0) (< H 1))",
        "first_count": "(and (>= k1 1) (< k1 2))",
        "second_positive": "(> k2 0)",
        "second_tail": "(= V (+ E J))",
        "last_two": "(= C (+ J E))",
        "no_unwritten_goods": "(= w 0)",
        "goods_closure": "(= (+ (* 2 E) V t w) (+ 1 H))",
    }
    for i, (o, m, k) in enumerate([
        ("31", "(+ 8 E)", "k1"), ("(+ 31 J)", "(+ 8 V)", "k2"),
        ("16", "(+ 4 t)", "C"), ("15", "(+ 4 E)", "C"),
    ], 1):
        tests[f"row{i}"] = f"(= (+ (* a {o}) p) ({op} {m} (* b {k})))"
    return tests


def algebraic(n, x, k, mult, root, upper):
    """Strict inequality against (k + mult*sqrt(root))/n, exact on either branch."""
    z = f"(- (* {n} {x}) {k})"
    side = "<" if upper else ">"
    below = upper == (mult > 0)
    op, test = ("or", "<") if below else ("and", ">")
    return f"({op} ({side} {z} 0) ({test} (* {z} {z}) {mult**2*root}))"


ALT = {
    "plus": ("(> (* 44 k2) 47)", algebraic(5600, "k2", 11861, 33, 249, True),
             algebraic(22000, K, 130867, -71, 1529, True)),
    "minus": (algebraic(4400, "k2", 4093, -17, 521, False), "(< (* 9 k2) 17)",
              f"(< (* 9 {K}) 52)"),
}


def run(output=None):
    study = Study(output or HERE / "proportions", VARS, "QF_NRA", write=output is not None)
    for sign in ("plus", "minus"):
        pos = sign == "plus"
        d = base(sign)
        for scenario, b, bounds in [("ej", d, SHARP[sign]), ("e", d | E_ONLY, ALT[sign])]:
            label = sign + "_" + scenario
            study.test(label, b, "sat")
            for tag, claim in zip(("low", "high", "sum"), bounds, strict=True):
                study.pair(label + "_" + tag, b, claim, "sat", "unsat")
            study.pair(label + "_common", b, SAME, "unsat", "sat")
            study.pair(label + "_six", b, SIX, "unsat", "sat")
            study.pair(label + "_count", b, WINDOW, "sat", "sat" if scenario == "e" else "unsat")
        for tag, claim, expected in [
            ("tail_above_e", "(> k2 (+ 1 E))", "sat"),
            ("order", "(< k2 k1)" if pos else "(> k2 k1)", "sat"),
            ("quarter_ceiling", "(and (= (* 4 E) 1) (<= (+ H J) 1))", "unsat"),
            ("JA", "(= k2 (+ 1 J t))", "unsat"),
        ]:
            study.pair(sign + "_" + tag, d, claim, expected, "unsat" if expected == "sat" else "sat")
        for tag, claim in [
            ("t_x", "(= k1 (+ 1 t))"),
            ("t_a", "(= k2 (+ 1 t))"),
            ("ceiling", "(<= (+ H J) 1)"),
            ("quarter", "(= (* 4 E) 1)"),
            ("five", f"(>= {K} 5)"),
        ]:
            study.pair(sign + "_" + tag, d, claim, "sat", "sat")
        study.pair(sign + "_EA", d, "(= k2 (+ 1 E t))", "unsat" if pos else "sat", "sat")
        for tag, b in [
            ("free_C", omit(d, "last_two")),
            ("unread", omit(d, "second_tail")),
            ("affine", omit(d, "linear")),
            ("free_J", omit(d, "J_half")),
            ("lost", d | {"no_unwritten_goods": "(> w 0)"}),
            ("no_balance", omit(d, "goods_closure")),
            ("large_t", d | {"third_tail": "(> t 0)"}),
        ]:
            name = sign + "_" + tag
            study.test(name, b, "sat")
            study.pair(name + "_count", b, WINDOW, "sat")
            study.pair(name + "_common", b, SAME, negative="sat")
            if tag in {"affine", "free_C", "free_J"}:
                study.pair(name + "_six", b, SIX, negative="sat")
    study.finish()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path)
    run(parser.parse_args().write)
