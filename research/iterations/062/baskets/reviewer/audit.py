"""Independent C062 audit. Exact determinant, projected LRA, and unprojected witnesses."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ITER = HERE.parents[2]
sys.path[:0] = [str(ITER / "056"), str(ITER)]
from cases import Study
from check_056_060 import replay

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

# Document order 27a, 89, 100, 94a. Product order A303, AB30, AB131.
# q and r are functions of D for the extension beyond HT 94a.3.
Z = F(0)
Q = F(1, 4)
HALF = F(1, 2)
SCOPES = {
    "main": (0, 0, 0),
    "fourth": (0, 2, 2),
    "fifth": (HALF, 0, 1),
    "both": (HALF, 2, 3),
    "fourth_x_only": (0, 2, 0),
    "six": (1, 0, 0)
}
BRANCHES = {"E": F(9, 4), "J": F(5, 2)}
RATE = {"E": F(1283, 1104), "J": F(1875, 1516)}
XSHIFT = {"E": F(179, 472), "J": F(359, 680)}
WMAX = {"E": F(879, 236), "J": F(349, 118)}
SCALES = [F(110, 97), F(111, 97), F(21, 20), F(17, 12)]


def rows(y, scope, b, d, h, w, z):
    q, x, r = SCOPES[scope]
    return ((F(39, 4)+b, 10+b, 7), (F(11, 4), y, w),
            (F(21, 4), 2+2*d, F(5, 2)), (5+q+x*d, 3+h+r*d, z))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def normal(a, b):
    return tuple(a[i-2]*b[i-1] - a[i-1]*b[i-2] for i in range(3))


def verify(a, b, c, d, scale, u, v):
    # c - scale*d = -u*a + v*b. Recover actual nonnegative bundle
    # counts for both marked rows and an unconstrained signed change.
    assert scale > 0 and all(x >= 0 for row in (a, b, c, d) for x in row)
    cc = (max(0, -u), max(0, v))
    dd = (max(0, u)/scale, max(0, -v)/scale)
    shift = tuple(t - dot(dd, pair) for t, pair in zip(d, zip(a, b)))
    assert c == tuple(dot(cc, pair) + scale*s for pair, s in zip(zip(a, b), shift))
    n = normal(a, b)
    assert dot(n, c) == scale * dot(n, d)
    return cc, dd, shift


def corners(branch, y):
    """Independent exact algebra. Each objective is separately affine.
    Box corners suffice when intercept and both ray slopes pass. No wz term.
    """
    sharp = {}
    for scope in list(SCOPES)[:-1]:
        nums = []
        for b, d, h in product((Z, Q), (Z, Q), (Z, F(1))):
            def vals(w):
                a, b89, c, t = rows(y, scope, b, d, h, w, Z)
                p, q, m = normal(a, b89)
                assert p > 0 > q and m < 0
                # n = (P, -Q, -M)
                diff = dot((p, q), (c[0]-t[0], c[1]-t[1]))
                return diff, -m, dot((p,q,m), c), dot((p,q,m), t), p
            low = vals(6)
            next_w = vals(7)
            slope = tuple(i-j for i,j in zip(next_w, low))
            assert slope[0] > 0 and slope[1] == 0
            nums.append(low[0]/low[1])
            if scope == "main":
                err = low[2]-low[3]
                assert err > 0
                for _, _, c, t, p in (low, slope):
                    assert c >= RATE[branch]*t
                    assert c-t >= XSHIFT[branch]*p
                assert err >= (6-WMAX[branch])*(slope[2]-slope[3])
                if (b, d, h) == (Z, Q, Z):
                    assert low[2] == RATE[branch]*low[3]
                    assert err == XSHIFT[branch]*low[4]
                    assert err == (6-WMAX[branch])*(slope[2]-slope[3])
        sharp[scope] = min(nums)
    assert list(sharp.values()) == ([F(491,89), F(451,89), F(294,89), F(254,89), F(137,89)]
                                    if branch == "E" else
                                    [F(242,25), F(229,25), F(301,50), F(11,2), F(72,25)])
    return sharp


def num(x):
    x = F(x)
    if x < 0:
        return f"(- {num(-x)})"
    if x.denominator == 1:
        return str(x)
    return f"(/ {x.numerator} {x.denominator})"


def checks(dest):
    study = Study(dest, "u v s t d h z")
    for branch, y in BRANCHES.items():
        sharp = corners(branch, y)
        print(branch, "minimum wine differences", {k:str(v) for k,v in sharp.items()})

        def case(label, outcome, scope="main", scale=F(1), low=6, shift=0, test=None):
            q, x, r = SCOPES[scope]
            q += shift
            # u and v can have either sign. s = b*u and t = w*v are
            # represented exactly, including either zero coefficient.
            constraints = {
                "B_0_to_quarter": "(or (and (<= 0 s) (<= s (/ u 4))) (and (<= (/ u 4) s) (<= s 0)))",
                "wine89_lower": f"(or (and (> v 0) (>= t (* {num(low)} v))) (and (< v 0) (<= t (* {num(low)} v))) (and (= v 0) (= t 0)))",
                "D_0_to_quarter": "(and (>= d 0) (<= d (/ 1 4)))",
                "H_0_to_one": "(and (>= h 0) (<= h 1))",
                "A303": f"(= (- (* (/ 11 4) v) (* (/ 39 4) u) s) (- (/ 21 4) (* {num(scale)} (+ {num(5+q)} (* {x} d)))))",
                "AB30": f"(= (- (* {num(y)} v) (* 10 u) s) (- (+ 2 (* 2 d)) (* {num(scale)} (+ 3 h (* {r} d)))))",
                "AB131": f"(= (- t (* 7 u)) (- (/ 5 2) (* {num(scale)} z)))",
                "wine94" if test is None else "threshold": test or "(>= z 0)",
            }
            name = branch + "_" + label
            study.test(name, constraints, outcome, core=outcome=="unsat" and label=="main")
            if outcome == "sat":
                a = {k:F(s) for k,s in study.answers[name]["values"].items()}
                u, v, s, t, d, h, z = (a[k] for k in study.variables.split())
                b, w = s/u if u else Z, t/v if v else F(low)
                assert s == u*b and t == v*w and 0 <= b <= Q and w >= low
                assert 0 <= d <= Q and 0 <= h <= 1
                if test is None:
                    inp = rows(y, scope, b, d, h, w, z)
                    a, b89, c, (base, ni, wine) = inp
                    verify(a, b89, c, (base+shift, ni, wine), scale, u, v)
                else:
                    # Here z is purely formal. A negative value cannot
                    # witness an admissible physical reading.
                    a, b89, c, target = rows(y, scope, b, d, h, w, z)
                    assert all(c[i]-target[i] == v*b89[i]-u*a[i] for i in range(3))

        for scope, dw in sharp.items():
            case(scope, "sat" if dw <= F(5,2) else "unsat", scope)
            top = num(F(5,2)-dw)
            case(scope+"_bound", "unsat", scope, test=f"(> z {top})")
            case(scope+"_attained", "sat", scope, test=f"(= z {top})")
        case("different_X", "sat", "six")
        case("X_boundary", "sat", shift=XSHIFT[branch])
        case("W_boundary", "sat", low=WMAX[branch])
        case("dose_boundary", "sat", scale=RATE[branch])
        for k in SCALES:
            for scale in (k, 1/k):
                case(f"dose_{scale.numerator}_{scale.denominator}",
                     "sat" if scale >= RATE[branch] else "unsat", scale=scale)
        # Two hand-checkable alternative readings for .3 if the amount
        # were 6, one using a wine estimate of exactly two.
        verify(*rows(y, "six", F(1,9), F(1,10), F(2 if branch=="E" else 1,9), 6, F(37,30)),
               F(1), F(1,5), F(4,9))
        verify(*rows(y, "six", F(1,32), F(1,8), F(30 if branch=="E" else 19,256), 8, F(2)),
               F(1), F(1,8), F(11,64))
    study.save()
    return {k: v["status"] for k,v in study.answers.items()}


def check():
    import portions
    portions.check()
    with TemporaryDirectory() as tmp:
        dest = Path(tmp)
        generated = checks(dest)
        stored = json.loads((HERE/"results.json").read_text())["cases"]
        assert generated == {k:v["status"] for k,v in stored.items()}
        assert {p.stem for p in (HERE/"queries").glob("*.smt2")} == set(generated)
        totals = Counter()
        for name in sorted(generated):
            rel = Path("queries") / (name+".smt2")
            assert (HERE/rel).read_bytes() == (dest/rel).read_bytes()
            replay(HERE/rel, dest/"replay.smt2", totals)
        print("PASS independent basket audit", dict(totals))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        assert len(sys.argv) == 2
        checks(Path(sys.argv[1]))
    else:
        check()
