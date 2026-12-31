"""Post-hoc test after the two endpoint readings. V varies continuously, t has no ceiling."""
import argparse
from pathlib import Path

from proof import HERE, Study, omit
from rates import VARS, base, WINDOW, SAME

LINK = (f"(or (= t (- k1 1)) (and (< t 1) "
        f"(or (= t k2) (= t (- k2 1)) (= t (- k2 2)) (= t (- k2 3)))) "
        f"(and (> k1 1) {SAME}))")
PAIRED = f"(=> {LINK} {WINDOW})"
ABOVE = "(=> (>= k2 2) (and (< (- k2 2) t) (< t (- k1 1))))"
BELOW = "(=> (<= k2 1) (and (< (- k1 1) t) (< t k2)))"
DISTANCE = "(and (< (- k2 k1) 1) (< (- k1 k2) 1))"


def run(output=None):
    study = Study(output or HERE / "comparisons", VARS, "QF_NRA", write=output is not None)
    for sign in ("plus", "minus"):
        d = base(sign) | {
            "second_tail": "(and (>= V E) (<= V (+ E J)))",
            "third_tail": "(> t 0)",
        }
        pos = sign == "plus"
        study.test(sign, d, "sat")
        study.pair(sign + "_window", d, WINDOW, "sat", "sat")
        study.pair(sign + "_low", d, "(<= k2 1)", "unsat" if pos else "sat", "sat")
        study.pair(sign + "_high", d, "(>= k2 2)", "sat" if pos else "unsat", "sat")
        study.pair(sign + "_order", d, ABOVE if pos else BELOW, "sat", "unsat")
        study.pair(sign + "_distance", d, DISTANCE, "sat", "unsat")
        study.pair(sign + "_ceiling", d, "(< (* 2 k2) 5)", "sat", "unsat")
        study.pair(sign + "_link", d, LINK, "sat", "sat")
        study.test(sign + "_linked", dict(d, early_match=LINK), "sat")
        study.pair(sign + "_linked_count", dict(d, early_match=LINK), WINDOW, "sat", "unsat")
        # A stress test on the qualified sign following 31. With no olive J,
        # olive closure itself would require a change of scope or a lost term.
        no_olive = d | {"row2": d["row2"].replace("(+ 31 J)", "31")}
        for label, diff in [
            ("olive", no_olive),
            ("no_balance", omit(d, "goods_closure")),
            ("free_V", omit(d, "second_tail")),
            ("lost_goods", d | {"no_unwritten_goods": "(> w 0)"}),
            ("intercept", omit(d, "linear")),
        ]:
            name = sign + "_" + label
            study.test(name, diff, "sat")
            study.pair(name + "_link", diff, PAIRED, "sat",
                       "sat" if pos or label in {"free_V", "intercept"} else "unsat")
    study.finish()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path)
    run(parser.parse_args().write)
