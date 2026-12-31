"""C061. Conditional volumes in litres, with row assignments kept discrete.

Run check.py to replay the stored queries. No size convention is read from
Linear A. See STORAGE.md for the sources and the premise key.
"""
from fractions import Fraction as Q
from itertools import product
from math import ceil
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "056"))
from cases import Study

DRY, SMALL, J = 96, Q(144, 5), Q(1, 2)
CAP, UNITS = 3600, (31, 31 + J, 16, 15)
assert sum(UNITS) == Q(187, 2)


def partitions():
    """Canonical set partitions by first use of a numbered empty store."""
    for suffix in product(range(1, 5), repeat=3):
        p = (1,) + suffix
        if all(n <= 1 + max(p[:i]) for i, n in enumerate(p) if i):
            yield p


def loads(p, amounts):
    return [sum(a for i, a in zip(p, amounts) if i == n)
            for n in range(1, max(p) + 1)]


def exact():
    """Independent check. Each row stays intact, goods can fill multiple jars."""
    peaks = {}
    plans = {}
    for p in partitions():
        name = ''.join(map(str, p))
        stock = loads(p, UNITS)
        peaks[name] = max(stock) * DRY
        plans[name] = [int(x * DRY) for x in stock]
    assert len(peaks) == 15
    feasible = {str(c): [p for p, q in peaks.items() if q <= c]
                for c in [3000, 3024, 3120, 3500, 3600, 4512, 4560]}
    optimum = {str(n): int(min(q for p, q in peaks.items() if int(max(p)) == n))
               for n in range(1, 5)}
    assert list(optimum.values()) == [8976, 4512, 3024, 3024]
    assert not feasible["3000"]
    for c in ["3024", "3120", "3500", "3600"]:
        assert feasible[c] == ["1233", "1234"]
    assert [p for p in feasible["4512"] if max(p) == "2"] == ["1212"]
    assert "1221" in feasible["4560"]
    # Relaxing intact loads: exact *equal* amounts in each of three fills.
    assert sum(UNITS) * DRY / 3 == 2992 < 3000
    # Controls use different records independently. No implicit synchronism.
    controls = {k: [str(q), int(q * DRY), ceil(q * DRY / CAP)]
                for k, q in {"HT 102": 976, "HT 101": 41, "HT 116a": 40}.items()}
    assert [r[-1] for r in controls.values()] == [27, 2, 2]
    return dict(litres=plans, fits=feasible, minimum_peak_litres=optimum,
                grain_units_litres_fills=controls)


def models(output):
    study = Study(output, "u j c overflow p h k")

    def pair(name, clauses, claim, possible, opposite):
        study.test(name + "_base", clauses, "sat")
        for suffix, expr, ok in [("_yes", claim, possible),
                                 ("_no", f"(not {claim})", opposite)]:
            study.test(name + suffix, {**clauses, name: expr},
                       "sat" if ok else "unsat", core=not ok)

    # u = litres per unit. j = that one fractional olive tail in litres.
    # For u>0, J=j/u. No product of two unknowns and no discrete scale grid.
    amount = "(+ (* 93 u) j)"
    base = dict(physical="(> u 0)", tail="(and (>= j 0) (< j u))",
                capacity="(and (> c 0) (<= c 3600))")
    dry = dict(base, imported="(= u 96)")
    half = "(= (* 2 j) u)"
    ref = dict(dry, half=half)
    fits = f"(<= {amount} c)"
    pair("one_fill", dry, fits, False, True)
    pair("small_scale", dict(base, half=half, low="(= c 3000)",
                             small="(= u (/ 144 5))"), fits, True, False)
    pair("scale_bound", dict(base, half=half, full=fits),
         "(<= (* 187 u) 7200)", True, False)
    pair("extra_storage", dict(ref, extra="(>= overflow 0)",
                               full=f"(<= {amount} (+ c overflow))"),
         "(>= overflow 5376)", True, False)
    # Endpoints ensure sharp bounds rather than just necessary inequalities.
    study.test("tight_scale", dict(base, half=half, full=fits,
                                   endpoint="(= (* 187 u) 7200)"), "sat")
    study.test("tight_extra", dict(ref, extra="(= overflow 5376)",
                                   full=f"(<= {amount} (+ c overflow))"), "sat")
    # If the putative 6[ is a small olive deduction rather than a third lot,
    # let 6+k go missing. A longer lacuna is NOT constrained by this branch.
    ktail = "(and (>= k 0) (< k 1))"
    pair("smaller_receipt", dict(dry, short=ktail),
         f"(<= (- {amount} (* 96 (+ 6 k))) c)", False, True)
    # Counterfactual modern bulk packing envelope: body density at upper end,
    # measured apparent density at lower end, all voids eliminated.
    pair("repacked", ref, f"(<= (* 58347 {amount}) (* 105851 c))",
         False, True)
    pair("divisible", dict(ref, low="(= c 3000)"),
         f"(<= {amount} (* 3 c))", True, False)
    pair("grain_102", dry, "(<= (* 976 u) c)", False, True)

    # Finite disjunction over row assignments. Compose loads afresh from
    # the SMT terms, then test uniqueness after blocking the whole partition.
    choices, projected = [], []
    for p in partitions():
        if max(p) > 3:
            continue
        pid = ''.join(map(str, p))
        clauses = [f"(= p {pid})"]
        for g in range(1, max(p) + 1):
            xs = [x for group, x in zip(p, ("(* 31 u)", "(+ (* 31 u) j)",
                                             "(* 16 u)", "(* 15 u)")) if group == g]
            term = xs[0] if len(xs) == 1 else "(+ " + " ".join(xs) + ")"
            clauses.append(f"(<= {term} c)")
        projected.append("(and " + " ".join(clauses[1:]) + ")")
        choices.append("(and " + " ".join(clauses) + ")")
    groups = "(or " + " ".join(choices) + ")"
    some_partition = "(or " + " ".join(projected) + ")"
    pair("intact_at_low", dict(ref, low="(= c 3000)"), some_partition, False, True)
    pair("intact_at_low_unknown", dict(dry, low="(= c 3000)"),
         some_partition, True, True)
    pair("intact_at_low_limit", dict(dry, low="(= c 3000)", intact=groups),
         "(<= j 24)", True, False)
    study.test("tight_tail", dict(dry, low="(= c 3000)", intact=groups,
                                   endpoint="(= j 24)"), "sat")
    pair("only_partition", dict(dry, intact=groups), "(= p 1233)", True, False)
    pair("minimum_peak", dict(ref, intact=groups), "(>= c 3024)", True, False)
    study.test("tight_peak", dict(ref, intact=groups, endpoint="(= c 3024)"), "sat")
    # Availability for *all* 0<=J<1 at 3120–3600, not just some J:
    # p fixed to the claimed assignment, so the negation cannot choose
    # a different, invalid p.
    pair("robust", dict(dry, census="(>= c 3120)", chosen="(= p 1233)"),
         groups, True, False)

    # Exploratory role-sensitive consequence of making *all* totals lots
    # physically present together in the same (smaller) volume scale.
    # h, k are dimensionless proper tails. 25 is a supplied reading.
    mixed = dict(base, half=half, small="(= u (/ 144 5))",
                 htail="(and (> h 0) (< h 1))", short=ktail)
    two = f"(<= (+ {amount} (* (/ 144 5) (+ 25 h))) c)"
    three = f"(<= (+ {amount} (* (/ 144 5) (+ 25 h 6 k))) c)"
    pair("two_3500", dict(mixed, point="(= c 3500)"), two, True, False)
    pair("three_3500", dict(mixed, point="(= c 3500)"), three, False, True)
    pair("three_3600", dict(mixed, point="(= c 3600)"), three, True, True)
    pair("three_tail", dict(mixed, full=three),
         "(<= (+ h k) (/ 1 2))", True, False)
    study.test("tight_three", dict(mixed, full=three,
                                   endpoint="(= (+ h k) (/ 1 2))"), "sat")

    study.save()
    (output / "partitions.json").write_text(json.dumps(exact(), indent=2) + "\n")
