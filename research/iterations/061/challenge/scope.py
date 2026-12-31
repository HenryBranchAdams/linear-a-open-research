"""Exact continuous sensitivity by elementary interval projection, C061.

Four labelled coefficients in {-1,0,1} for each disputed whole part q.
All varying inputs are proper positive fractions. No decimal grid.
"""
from fractions import Fraction as F
from itertools import product
import json

HALF = F(1, 2)
JE = F(3, 4)
PATTERNS = tuple(product((-1, 0, 1), repeat=4))
SIGNS = {-1: '-', 0: '0', 1: '+'}
TESTS = {
    'five': (5, 5),
    'six': (6, 6),
    'seven': (7, 7),
    'six_or_over': (6, None),
    'within_half': (6-HALF, 6+HALF),
    'within_one': (5, 7),
    'carry_up_to_one': (5, 6),
    'carry_any_positive_or_zero': (None, 6),
}


def support(q, signs, fixed, tied):
    a, b, c, d = signs
    k = F(a+q*b)
    coeffs = [a+b] if tied else [a,b]
    if fixed:
        k += (c+d)*JE
    else:
        coeffs.append(c+d)
    lo = k+sum(min(0,z) for z in coeffs)
    hi = k+sum(max(0,z) for z in coeffs)
    return lo, hi, coeffs


def hit(q, signs, fixed, tied, left, right):
    """Exact intersection of a closed band with one open interval or singleton."""
    lo, hi, coeffs = support(q, signs, fixed, tied)
    if lo == hi:
        if (left is not None and lo < left) or (right is not None and hi > right):
            return False
        theta = HALF
    else:
        if (left is not None and hi <= left) or (right is not None and lo >= right):
            return False
        p = lo if left is None else max(lo, left)
        r = hi if right is None else min(hi, right)
        theta = ((p+r)/2-lo)/(hi-lo)
    assert 0 < theta < 1
    vals = [theta if weight > 0 else 1-theta if weight < 0 else HALF
            for weight in coeffs]
    x = vals[0]
    y = x if tied else vals[1]
    c = JE if fixed else vals[-1]
    amount = sum(w*v for w,v in zip(signs, [1+x, q+y, c, c]))
    assert (left is None or amount >= left) and (right is None or amount <= right)
    return True


def rounding(q, fixed, tied):
    """All whole-unit outputs. Summed absolute rows, no signed omissions.

    The midpoint of each permitted tail increment class witnesses that class.
    Rounding the sum uses open endpoints and half-up nearest.
    """
    lo, hi, _ = support(q, (1,1,1,1), fixed, tied)
    def floor(z):
        return z.numerator//z.denominator
    def ceil(z):
        return -floor(-z)
    modes = (floor, lambda z:floor(z+HALF), ceil)
    # The lower and upper endpoints are both open and differ by at least two.
    rounded_sum = [list(range(floor(lo),ceil(hi))),
                   list(range(floor(lo+HALF),ceil(hi+HALF))),
                   list(range(floor(lo)+1,ceil(hi)+1))]
    grid = (F(1,4), F(1,2), F(3,4))
    choices = [(1+x,q+y,c,c) for x,y,c in product(grid, repeat=3)
               if (not tied or x==y) and (not fixed or c==JE)]
    individual = [sorted({sum(map(mode,row)) for row in choices}) for mode in modes]
    return {'sum':rounded_sum, 'individual':individual}


def complete():
    table = {}
    for fixed, tied in product([False,True], repeat=2):
        group = ('JE=3/4' if fixed else 'JE open') + (', x=y' if tied else ', x,y free')
        table[group] = []
        for q in range(4):
            wins = {label:[''.join(map(SIGNS.get,pattern)) for pattern in PATTERNS
                           if hit(q,pattern,fixed,tied,*interval)]
                    for label,interval in TESTS.items()}
            exact = {k:wins[k] for k in ('five','six','seven','six_or_over')}
            if q < 2:
                assert not wins['six_or_over']
            elif q == 2:
                assert wins['six_or_over'] == ['++++'] and not wins['seven']
            else:
                expected = ['++0+', '+++0', '++++']
                assert wins['six_or_over'] == expected and wins['seven'] == ['++++']
            # Count all directed assignments and then unsigned subsets, including zero.
            counts = {k:[len(v),sum('-' not in name for name in v)] for k,v in wins.items()}
            full = {k:('++++' in v) for k,v in wins.items()}
            table[group].append(dict(q=q, exact=exact, counts=counts, full=full,
                                      rounding=rounding(q,fixed,tied)))
    return table


def comparisons():
    # HT 118. K missing on final row is omitted from the sum, not read as zero.
    sums = []
    for main in (4,5):
        for select in product([0,1], repeat=4):
            primary = sum(w*m for w,m in zip(select,(15,6,main,10)))
            ki = sum(w*m for w,m in zip(select[:3],(10,4,1)))
            assert primary != 30 or ki < 15
            if primary == 30 or ki >= 15:
                sums.append([main,''.join(map(str,select)),primary,ki])
    assert [s for s in sums if s[2]==30] == [[5,'1011',30,11]]
    # HT 34. Reconstruct publication branches independent of implied chronology.
    diffs = [[p,k,100-p-k] for p,k in product([65,70],[30,37])]
    assert [d for d in diffs if d[2]==0] == [[70,30,0]]
    rates = [F(35,32),F(25,32)]
    assert all(rates[0]*p+rates[1]*k == 100 for p,k in ((65,37),(70,30)))
    # HT 127b. Count the old ten only on the branch retaining it.
    main = [156,72,24,15,11]
    totals = [[pre,ten,erased,sum(main)+pre+ten+erased]
              for pre,ten,erased in product([0,13,14],[0,10],[0,14])]
    assert [t for t in totals if t[3]==292] == [[0,0,14,292],[14,0,0,292]]
    # HT 140. Include KA-PA's J in the OLE+U sum as a test. No other amounts.
    u = [3,1,2]
    ole = [[first,second,include] for first,second,include in product([0,1],repeat=3)
           if sum(u)+first+second+include*HALF==6+HALF]
    assert ole == [[0,0,1]]
    # HT 123a illustrative branch from C049, rival, and C055, ROUNDING.
    x, e = F(1,12), F(1,4)
    m, k = [8+e,8+JE,4+x,4+e], [1+x,2+x,JE,JE]
    gross = sum(m)+sum(k)
    assert gross == 30 and sum(k) == F(14,3)
    assert gross-sum(map(int,m)) == 6 and gross-int(sum(m)) == 5
    assert 6-sum(k) == F(4,3)
    return dict(ht118=sums, ht34=diffs, unequal_rates=rates, ht127b=totals,
                ht140=ole, ht123a=dict(m=m,k=k,gross=gross,carried=6-sum(k)))


if __name__ == '__main__':
    print(json.dumps(dict(scopes=complete(),comparisons=comparisons()), default=str, indent=1))
