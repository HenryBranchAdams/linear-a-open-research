"""Bridge under challenge. All limits are conditional on the specified ledger assumptions."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sys

from deduct import DOMAIN, BASE, lit, permitted
from proof import Study, verify

HERE = Path(__file__).resolve().parent
NAMES = "K L J A B E u v p q r s t n c T d"
N = (18, 28, 38)
ZERO = F(0)
AVG = F(1, 20)
CEILING = F(1, 185)
YES, NO = "sat", "unsat"


def amount(n, i):
    return f"(+ (* {n-i} u) (* {i} v))"


def mix(n, tag, out):
    return "(or " + " ".join(
        f"(and (= {tag} {i}) (= {amount(n, i)} {out}))"
        for i in range(n+1)) + ")"


def premises():
    return {
        "values": "(and (> A 0) (< (+ J A) 1) (> L 0) (< L K) (< K (/ 1 8)))",
        "fractions": "(and (= J (/ 1 2)) (= E (/ 1 4)))",
        "DA_ME": "(= (- 74 (* 74 (+ K L))) (+ 62 J A))",
        "KI_RE_TA_NA": "(= (- 60 (* 60 B)) 48)",
        "difference": "(= d (- (+ K L) (/ 3 20)))",
        "shares": "(and (> u 0) (< u v))",
        "KH7_ten": mix(10, "p", "J"),
        "KH7_four": mix(4, "q", "B"),
        "tail": "(>= c 0)",
        "KH7_lost": "(or " + " ".join(
            f"(and (= n {n}) {mix(n, 'r', '(+ 1 J E L c)')})" for n in N) + ")",
        "KH11_three": mix(3, "s", "(+ K L)"),
        "KH22_seven": mix(7, "t", "T"),
    }


def omit(d, *keys):
    return {k: v for k, v in d.items() if k not in keys}


def admissible(n, target, low, high):
    return [i for i in range(n+1) if (n-i)*low + i*high == target]


def witness(a, b, which, n, high, c, t, lowK, highK):
    j = F(1, 2)
    u, v, p, q, s = which
    d = lowK + highK - 3*AVG
    w = dict(K=highK, L=lowK, J=j, A=a, B=b, E=F(1, 4), u=u, v=v,
             p=p, q=q, r=high, s=s, t=t, n=n, c=c, T=(7-t)*u+t*v, d=d)
    assert 74*(1-highK-lowK) == 62+j+a and 60*(1-b) == 48
    for size, count, qty in [(10,p,j), (4,q,b), (3,s,highK+lowK),
                             (n,high,F(7, 4)+lowK+c), (7,t,w["T"])]:
        assert count in admissible(size, qty, u, v)
    verify(NAMES, premises(), w)
    return w


def closed_projection():
    # Algebra proved in FRACTIONS.md. Exhaust every r and intersect bounds.
    rows = []
    for r in range(39):
        k = 39-2*r
        if k <= 0:
            continue
        # K=k*d, L=3/20-(k-1)*d, from r high shares on the closed last row.
        minimum = 3*AVG / (2*k-1)
        maximum = min(CEILING, F(1, 8)/k)
        if minimum >= maximum:
            continue
        d = (minimum+maximum)/2
        a = F(2, 5)-74*d
        assert 0 < a < F(2, 5)
        kl = 3*AVG-(k-1)*d, k*d
        assert 0 < kl[0] < kl[1] < F(1, 8)
        shows = [witness(a, F(1, 5), (AVG-d, AVG+d, 5, 2, 2), 38,
                         r, ZERO, t, *kl) for t in range(8)]
        rows.append(dict(r=r, more_than=minimum, below=maximum, examples=shows))
    assert [x["r"] for x in rows] == list(range(13))
    return rows


def literal():
    # When the *rates* are L and K, the first two KH7 pairs and
    # A>0, J+A<1 fix L to 1/20. Compare the last if complete.
    rows = []
    for n in N:
        for r in range(1, n+1):
            h = AVG + (F(7, 4)+AVG-n*AVG)/r
            a = F(23, 2)-74*(h+AVG)
            if not (AVG < h < F(1, 8) and 0 < a < F(1, 2)):
                continue
            assert admissible(4, F(1, 5), AVG, h) == [0]
            assert admissible(10, F(1, 2), AVG, h) == [0]
            assert r in admissible(n, F(7, 4)+AVG, AVG, h)
            s = admissible(3, AVG+h, AVG, h)
            rows.append(dict(n=n, r=r, K=h, A=a, possible_KH11=s))
    assert [(r["n"], r["r"], r["A"]) for r in rows] == [
        (18,17,F(31,170)), (18,18,F(2,5)), (28,8,F(2,5))]
    return rows


def ratio_control(rows):
    out = {}
    for ratio in (F(2), F(3, 2)):
        variants = []
        for row in rows:
            r = row["r"]
            f = 1/(1+ratio)
            d = 3*AVG*(1-f)/(38-2*r+f)
            if row["more_than"] < d < row["below"]:
                a = F(2,5)-74*d
                lowK = f*(3*AVG+d)
                assert a.numerator != 1 and a not in DOMAIN
                variants.append(witness(a,F(1,5),(AVG-d, AVG+d, 5, 2, 2),
                                        38,r,ZERO,0,lowK,ratio*lowK))
        out[str(ratio)] = variants
    return out


def solve(write):
    z = Study(HERE/"bridge", NAMES, write=write)
    base = premises()
    first = omit(base, "KH11_three", "KH22_seven", "KH7_lost")
    unit = dict(first, literal="(and (= u L) (= v K))")
    z.test("literal", unit, YES)
    z.pair("literal_low", unit, "(and (= L (/ 1 20)) (= p 0) (= q 0))", YES, NO)
    more = dict(unit, KH7_lost=base["KH7_lost"], closed="(= c 0)")
    z.test("literal_complete", more, YES)
    projection = "(or " + " ".join(
        f"(and (= n {x['n']}) (= r {x['r']}) (= A {lit(x['A'])}))"
        for x in literal()) + ")"
    z.pair("literal_block", more, projection, YES, NO)
    z.pair("literal_open_A", omit(more, "closed"), "(< A (/ 2 5))", YES, YES)
    z.pair("literal_KH11", dict(unit, KH11_three=base["KH11_three"]),
           "(and (= K (/ 1 10)) (= A (/ 2 5)) (= s 0))", YES, NO)
    joint = dict(base, literal=unit["literal"])
    z.test("literal_full", joint, YES)
    z.pair("literal_last", dict(joint, closed="(= c 0)"), "(or (= n 18) (= n 28))", YES, NO)
    z.pair("literal_38", joint, "(= n 38)", YES, YES)
    z.pair("literal_38_tail", dict(joint, n38="(= n 38)"), "(>= c (/ 1 10))", YES, NO)
    z.pair("literal_SU", joint, "(and (>= T (/ 7 20)) (<= T (/ 7 10)))", YES, NO)
    z.test("free", base, YES)
    z.pair("free_no_small_A", base, "(= n 38)", YES, YES)
    small = dict(base, small="(< A (/ 2 5))")
    core = omit(small, "KH7_lost", "KH22_seven")
    z.test("small_base", core, YES)
    z.pair("small_d", core, "(and (> d 0) (< d (/ 1 185)))", YES, NO)
    z.pair("small_rates", core, "(and (<= v (+ (/ 1 20) d)) (>= u (- (/ 1 20) d)))",
           YES, NO)
    z.pair("small_placements", core,
           "(or (and (= p 0) (= q 0) (>= s 1)) (and (= p 5) (= q 2) (>= s 2)))", YES, NO)
    z.test("open", small, YES)
    z.pair("only_38", small, "(= n 38)", YES, NO)
    z.pair("open_p", small, "(= p 0)", YES, YES)
    z.pair("open_seven", small, "(and (> T (/ 231 740)) (< T (/ 287 740)))", YES, NO)
    z.pair("contact", small, "(>= T 3)", NO, YES)
    z.pair("only_fraction_transfer", omit(small, "KH11_three", "KH22_seven"),
           "(= n 38)", YES, YES)
    z.pair("only_fraction_18", omit(small, "KH11_three", "KH22_seven"), "(= n 18)", YES, YES)
    z.pair("only_fraction_28", omit(small, "KH11_three", "KH22_seven"), "(= n 28)", YES, YES)
    z.pair("unlinked_ten", omit(small, "KH7_ten"), "(= n 38)", YES, YES)
    z.pair("unlinked_four", omit(small, "KH7_four"), "(= n 38)", YES, YES)
    z.pair("rates_literal_again", small, joint["literal"], NO, YES)
    closed = dict(small, complete="(= c 0)")
    z.test("closed", closed, YES)
    z.pair("closed_mixture", closed,
           "(and (= p 5) (= q 2) (= s 2) (= u (- (/ 1 20) d)) (= v (+ (/ 1 20) d)))",
           YES, NO)
    z.pair("closed_r", closed, "(and (>= r 0) (<= r 12))", YES, NO)
    z.pair("closed_A", closed, "(< A (/ 197 770))", YES, NO)
    z.pair("closed_a24", closed, "(= A (/ 1 24))", YES, YES)
    z.pair("closed_a12", closed, "(= A (/ 1 12))", YES, YES)
    z.pair("gap_and_cross", closed, "(= (+ A L) (/ 1 8))", YES, YES)
    z.pair("old_point", closed, "(and (= A (/ 1 12)) (= L (/ 1 24)))", NO, YES)
    z.pair("published_KL", closed,
           "(and (= K (/ 1 9)) (= L (/ 1 24)))", NO, YES)
    alternate = dict(small, other="(and (= K (/ 1 9)) (= L (/ 1 24)))")
    z.test("alternate", alternate, YES)
    z.pair("alternate_slack", alternate, "(>= c (/ 1 360))", YES, NO)
    z.pair("alternate_at_bound", alternate, "(= c (/ 1 360))", YES, YES)
    z.finish()


def main():
    assert __debug__ and sys.argv[1:] in ([], ["--save"])
    write = bool(sys.argv[1:])
    solve(write)
    rows = closed_projection()
    dom = [(k, l) for k,l in product(DOMAIN+BASE, repeat=2)
           if 0 < l < k < F(1,8) and 3*AVG < k+l < F(23,148)]
    assert dom == [(F(1,9), F(1,24))]
    out = dict(projection=rows, ratios=ratio_control(rows), literal=literal(), band=dom)
    result = json.dumps(out, default=str, indent=1)+"\n"
    p = HERE/"cross.json"
    if write:
        p.write_text(result)
    else:
        assert result == p.read_text()
    print("Verified original rates, all 13 closed high counts × 8 SU 7 mixes, and competing assumptions")


if __name__ == "__main__":
    main()
