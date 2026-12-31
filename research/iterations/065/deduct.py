"""C065. HT 120, two ordered variant pairs, implications and independent controls."""
from fractions import Fraction as F
from itertools import product, permutations
from pathlib import Path
import json
import runpy
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"061"))
from proof import Study  # noqa: E402

# Corazza et al., JAS 125 (2021) 105214, section 2, pp. 5–6.
# An intentionally wider cross product than their final systems.
DEN = [3, 5, 6, 7, 9, 10, 12, 15, 16, 20, 24, 30, 32, 36, 40, 48,
       50, 60, 64, 70, 72, 80, 84, 90, 96, 108, 100, 120, 160, 200, 240, 300, 320]
DOMAIN = [F(5, 6), F(2, 3), F(3, 20)] + [F(1, n) for n in DEN]
BASE = [F(1, i) for i in (2, 4, 8)]
HALF = BASE[0]
assert len(set(DOMAIN)) == len(DOMAIN) == 36


def lit(v):
    return f"(/ {v.numerator} {v.denominator})"


def permitted(tag, choices):
    return "(or " + " ".join(f"(= {tag} {lit(q)})" for q in choices) + ")"


def census():
    d = runpy.run_path(str(HERE.parent / "061/corpus.py"))["reader"]()
    data = {}
    for k, doc in d.items():
        for n, x, *_ in doc["tokens"]:
            u = x.strip("𐝫")
            if any(c in u for c in "𐛷𐛳𐛭") or "𐝆𐝀" in u:
                data.setdefault(k, []).append([n, x, u in ("𐛷", "𐛳", "𐛭")])
    assert data["HT120"] == [[4, "𐛷", True], [7, "𐛭", True], [9, "𐝆𐝀", False],
                            [13, "𐘚𐛭", False], [17, "𐛳", True], [20, "𐛭", True]]
    assert {k for k, v in data.items() if any(x in ("𐛷", "𐛳") for n, x, _ in v)} == {
        "HT120", "HT86a", "HT86b"}
    assert [d["HT120"]["tokens"][i][1] for i in (5, 8, 14, 18, 21)] == [
        "𐄖𐄊", "𐄕𐄈", "𐄑", "𐄕", "𐄓𐄎"]
    assert [d["HT2"]["tokens"][i][1] for i in (3, 6, 9, 13, 16)] == [
        "𐄑𐝫", "𐄐𐄍", "𐄉𐝫", "𐄔𐄊𐝫", "𐄓𐄍"]
    return data


def test_fractions(write):
    study = Study(HERE/"deduction", "K L B A J H U V R", write=write)
    yes, no = "sat", "unsat"
    base = {x+"_proper": f"(and (> {x} 0) (< {x} 1))" for x in "KLBAJ"}
    base.update(additive="(< (+ J A) 1)", marked="(< (+ K L) 1)")
    first, second = "(= (- 74 (* 74 (+ K L))) (+ 62 J A))", "(= (- 60 (* 60 B)) 48)"
    claim = f"(and {first} {second})"
    base["J_half"] = "(= J (/ 1 2))"
    study.test("base", base, yes)
    study.pair("both_deduct", base, claim, yes, yes)
    fit = dict(base, first=first, second=second)
    study.pair("rate_band", fit, "(and (> (+ K L) (/ 11 74)) (< (+ K L) (/ 23 148)))",
               yes, no)
    study.pair("tax", fit, "(= B (/ 1 5))", yes, no)
    series = dict(base, K_tenth="(= K (/ 1 10))", series_half="(= (* 2 L) K)",
                  B_fifth="(= B (/ 1 5))")
    study.test("standard", series, yes)
    study.pair("standard_pair", series, claim, yes, yes)
    fixed = dict(series, first=first, second=second)
    study.pair("standard_A", fixed, "(= A (/ 2 5))", yes, no)
    study.pair("distinct_BB", fixed, "(not (= A (* 2 B)))", no, yes)
    study.pair("integer_reciprocal_below_half", fixed, "(<= A (/ 1 3))", no, yes)
    # 123a olive-anchored additivity under E=1/4 and both tails at .3–4.
    # Distinct H is the final goods tail, not the +KL rate.
    cross = dict(series, closure="(= H (+ (/ 1 4) A))", JH_proper="(< (+ J H) 1)")
    study.test("outside", cross, yes)
    study.pair("outside_and_both", cross, claim, no, yes)
    study.pair("outside_unknown_KL", dict(base, closure=cross["closure"],
                                        JH_proper=cross["JH_proper"]), claim, yes, yes)
    # Counterfactual tests at a lower level of editorial commitment.
    alt = {k: v for k, v in series.items() if k != "J_half"}
    study.pair("unfixed_J", dict(alt, first=first), "(= (+ A J) (/ 9 10))", yes, no)
    study.pair("reading_J_alone", series, "(= (- 74 (* 74 (+ K L))) (+ 62 J))", no, yes)
    study.pair("equal_drop", base, "(= (- 74 (+ 62 J A)) (- 60 48))", no, yes)
    study.pair("one_rate", base, "(= (* 60 (+ 62 J A)) (* 74 48))", no, yes)
    study.pair("addition", base, "(= (+ 74 (* 74 (+ K L))) (+ 62 J A))", no, yes)
    study.pair("reversed_pairs", base, "(and (< 48 74) (< (+ 62 J A) 60))", no, yes)
    # In a common product, if A574 itself represents unit A, and B unit B,
    # the second pair alone imposes 60 B = 48 A. Check fixed K,L,B,J
    # independently against the first (NRA eliminated using solved A).
    study.pair("second_literal", dict(series, second_units="(= (* 60 B) (* 48 A))"),
               "(= A (/ 1 4))", yes, no)
    study.pair("both_literal", dict(series, second_units="(= (* 60 B) (* 48 A))"),
               "(= (* 74 (+ K L)) (* (/ 1 4) (+ 62 J A)))", no, yes)
    # Fully finite sensitivity and direct checks. No uniqueness/ordering imposed.
    grid = {}
    for key, vals in (("published", DOMAIN), ("extended", DOMAIN+BASE)):
        bound = {x+"_domain": permitted(x, vals) for x in "KLA"}
        test = dict(base, **bound)
        study.test(key, test, yes)
        study.pair(key+"_both", test, first, no, yes)
        grid[key] = {}
        for j in (HALF, F(1, 4), F(1, 3), F(3, 4)):
            named = {k: v for k, v in test.items() if k != "J_half"}
            named["J_value"] = "(= J " + lit(j) + ")"
            hits = [(k, l, 12-j-74*(k+l)) for k, l in product(vals, repeat=2)
                    if 12-j-74*(k+l) in vals and j+12-j-74*(k+l) < 1]
            assert all(0 < k+l < 1 and 74*(1-k-l) == 62+j+a for k, l, a in hits)
            if j != HALF:
                study.pair(key+"_J"+str(j).replace("/", "_"), named, first, yes if hits else no, yes)
            else:
                assert not hits
            grid[key][str(j)] = hits
    # All possible reciprocals, not a truncation at familiar small values.
    unit = dict(base, reciprocal_tail="(<= A (/ 1 3))", order="(>= K L)", first=first)
    study.test("unit", unit, yes)
    study.pair("unbounded_interval", unit,
               "(and (> K (/ 1 14)) (< K (/ 1 6)) (=> (<= K (/ 1 7)) (> L (/ 1 125))))",
               yes, no)
    ks = [F(1, n) for n in range(7, 14)]
    ls = [F(1, n) for n in range(7, 125)]
    disc = dict(unit, reciprocal_K=permitted("K", ks))
    study.pair("half_series", disc, "(= K (* 2 L))", no, yes)
    # Test every k,l directly, recovering the sole possible A. Check block
    # of all viable projections via a disjunction of rational equations.
    triples = []
    for k, l in product(ks, ls):
        a = F(23, 2)-74*(k+l)
        if k >= l and 0 < a < HALF and a.numerator == 1:
            triples.append([v.denominator for v in (k, l, a)])
    assert triples == [[7, 80, 280], [7, 84, 21], [8, 33, 132], [8, 37, 4], [12, 14, 21]]
    # A denominator is unbounded a priori. Once k,l are fixed the positive
    # possible reciprocals have integral denominator <= 2*x*y <= 3224.
    # SMT uses a necessary condition by enumerating *all* attainable values
    # for A before checking unit status, then blocks the projection.
    avail = {F(23, 2) - 74*(k+l) for k, l in product(ks, ls)}
    poss = sorted(a for a in avail if 0 < a < HALF and a.numerator == 1)
    unlimited = dict(disc, reciprocal_L=permitted("L", ls), supported_A=permitted("A", poss))
    projections = []
    for k, l, a in triples:
        hit = f"(and (= K (/ 1 {k})) (= L (/ 1 {l})) (= A (/ 1 {a})))"
        projections.append(hit)
        study.test(f"unit_{k}_{l}_{a}", dict(unlimited, projection=hit), yes)
    study.pair("block_unit", unlimited, "(or " + " ".join(projections) + ")", yes, no)
    # Cross-use of a % deduction vs HT 95 counts in place of A574.
    for label, amount, mark, sums in (("upper", 20, "(+ K L)", (10, 20, 30)),
                                      ("lower", 20, "B", (10, 20)),
                                      ("final", 10, "(+ K L)", (7, 10, 17))):
        for n in sums:
            study.pair(f"transfer_{label}_{n}", fit,
                       f"(= (- {amount} (* {amount} {mark})) {n})", no, yes)
    # HT 2. The two old counts are open on the right. U and V are missing
    # positive continuations or zero. R is the (also open) third item.
    oil = dict(U="(>= U 0)", V="(>= V 0)", R="(>= R 0)")
    a15 = "(= (* 17 (+ 20 U)) (* 20 17))"
    b15 = "(= (* 17 (+ 54 V)) (* 20 47))"
    both = f"(and {a15} {b15})"
    study.test("oil_base", oil, yes)
    study.pair("oil15", oil, both, yes, yes)
    study.pair("oil15_solved", dict(oil, first=a15, second=b15),
               "(and (= U 0) (= V (/ 22 17)))", yes, no)
    study.pair("oil_floor", dict(oil, U0="(= U 0)", V0="(= V 0)"), both, no, yes)
    study.pair("oil_exhaust", dict(oil, split="(= (+ 20 U) (+ 17 3 R))", first=a15),
               "(= R 0)", yes, no)
    oil_int = dict(oil, U_digit=permitted("U", range(10)), V_digit=permitted("V", range(6)))
    study.pair("oil15_whole", oil_int, both, no, yes)
    equal_r = "(= (* 17 (+ 54 V)) (* 47 (+ 20 U)))"
    equal_d = "(= (+ 3 U) (+ 7 V))"
    study.pair("oil_rate_whole", oil_int, equal_r, no, yes)
    study.pair("oil_loss_whole", oil_int, equal_d, yes, yes)
    whole = list(product(range(10), range(6)))
    assert not [(u, v) for u, v in whole if 17*(54+v) == 47*(20+u)]
    solutions = [(u, v) for u, v in whole if 3+u == 7+v]
    assert solutions == [(4+v, v) for v in range(6)]
    study.finish()
    return dict(grid=grid, reciprocal_denominators=triples, oil_equal_loss=solutions)


def rounding():
    # Attested fractional patterns (selected subset of Corazza table 1).
    opts = [F(1, n) for n in (24, 32, 36, 48, 64, 72, 84)]
    t = F(74*17, 20)
    rows = {}
    for a in opts:
        actual = F(125, 2) + a
        alternatives = {"62 J A": actual, "62 J": F(125, 2), "62 J E": F(251, 4),
                        "62 J E B": F(1259, 20), "63": F(63)}
        ranks = sorted((abs(t-q), k) for k, q in alternatives.items())
        assert ranks[0][1] == "62 J E B" and ranks[-2][1] == "62 J A"
        assert abs(t-actual) == F(2, 5)-a and 63-t < abs(t-actual)
        rows[str(a)] = ranks
    return rows


def main():
    assert __debug__ and sys.argv[1:] in ([], ["--save"])
    save = bool(sys.argv[1:])
    result = dict(census=census(), trials=test_fractions(save), rounding=rounding())
    s = json.dumps(result, default=str, indent=1, ensure_ascii=False)+"\n"
    p = HERE/"deduct.json"
    if save:
        p.write_text(s)
    else:
        assert p.read_text() == s
    print("HT 120 fraction, transfer, rounding and oil comparisons verified")


if __name__ == "__main__":
    main()
