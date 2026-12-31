"""Independent exact checks for C064. No supplementary tablet readings are loaded."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


COUNTS = (18, 28, 38)
HALF = F(1, 2)
B = F(1, 5)
KL = F(3, 20)
LAST = F(9, 5)
MINIMUM = F(7, 40)


def solve(pair1, pair2):
    """Solve n*u + i*delta = amount twice. Return ordered rates only."""
    n, i, a = pair1
    m, j, b = pair2
    det = n*j - m*i
    if not det:
        # All uses have different average amounts.
        assert m*a != n*b
        return
    low = (a*j - b*i) / det
    step = (n*b - m*a) / det
    if low > 0 and step > 0:
        return low, low + step


def mixture(n, i, rates):
    u, v = rates
    assert 0 <= i <= n and 0 < u < v
    return (n-i)*u + i*v


def primitive(xs):
    den = lcm(*(x.denominator for x in xs))
    nums = [int(x*den) for x in xs]
    g = gcd(*nums)
    return [x//g for x in nums]


def triple(xs, values):
    """Find all integral high-count vectors in the necessary linear relation."""
    a, b, c = xs
    x, y, z = values
    coeffs = primitive([b*z - c*y, c*x - a*z, a*y - b*x])
    survivors = []
    for row in product(*(range(n+1) for n in xs)):
        if sum(p*q for p,q in zip(row, coeffs)) == 0:
            survivors.append(list(row))
    return coeffs, survivors


def conversions():
    # A literal reading of an attached sign as a fraction is our hypothesis.
    # The two source profiles supply numeric values, not this reading.
    result = {}
    for name, d, e, k, ell in (
        ('C', F(1,6), F(1,4), F(1,10), F(1,20)),
        ('S', F(1,5), F(1,4), F(1,16), F(1,24)),
    ):
        xs = (10, 3, 14)
        amounts = (d*HALF, e*(k + ell), 2*k)
        coeffs, rows = triple(xs, amounts)
        assert rows == [[0,0,0], list(xs)]
        means = [q/n for q,n in zip(amounts,xs)]
        assert len(set(means)) == 3 and max(means) <= 2*min(means)
        assert coeffs == ([9,-100,15] if name == 'C' else [5,72,-19])
        result[name] = dict(physical=amounts, means=means,
                            relation=coeffs, high_count_vectors=rows)
    return result


def head_options(n):
    """Project the D rows. Keep B explicit, and do not use KH 22 to select rates."""
    result = {}
    for i,j,r in product(range(11),range(5),range(n+1)):
        if 4*i != 10*j:
            continue
        rates = solve((10, i, HALF), (n, r, LAST))
        if rates is None or rates[1] > 2*rates[0]:
            continue
        assert rates not in result
        assert mixture(10, i, rates) == HALF
        assert mixture(4, j, rates) == B
        assert mixture(n, r, rates) == LAST
        # Reverse 14 in K. Assuming a free conversion, 7/20 always works.
        # A plain four at B can duplicate j. Neither step adds a restriction.
        t = (14*i)//10
        assert mixture(14, t, rates) == 2*F(7,20)
        result[rates] = (i,j,r,t)
    return result


def transfer():
    """The A626 multiplier is inferred from SU 3 in each model. Predict SU 7."""
    projections = defaultdict(set)
    endpoint = []
    rates = {}
    by_scale = defaultdict(set)
    by_count = defaultdict(set)
    for n in COUNTS:
        rates[n] = head_options(n)
        for (u,v), (i,j,r,t) in rates[n].items():
            for a, b in product(range(4),range(8)):
                m = mixture(3, a, (u,v))/KL
                T = mixture(7, b, (u,v))/m
                assert KL*m == (3-a)*u + a*v and T*m == (7-b)*u + b*v
                projections[T].add(n)
                by_scale[m].add(n)
                by_count[n].add(T)
                if T == MINIMUM:
                    assert (a,b) == (3,0)
                    endpoint.append(dict(M=m,n=n,u=u,v=v,
                                         D10=i,D4=j,Dlast=r,K14=t,E3=a,E7=b))
    assert {n:len(r) for n,r in rates.items()} == {18:1, 28:24, 38:52}
    assert (min(projections),max(projections)) == (MINIMUM,F(7,10))
    expected = {(F(2),18),(F(2),28),(F(4,3),28),(F(4,3),38),(F(1),38)}
    assert len(endpoint) == 5 and {(r['M'],r['n']) for r in endpoint} == expected
    assert by_count[18] < by_count[28] and by_count[18] < by_count[38]
    assert len(projections) == 889
    # This identity covers any additional A626 counts, including future ones.
    assert rates[18] == {(F(1,20),F(1,10)):(0,0,18,0)}
    assert rates[28][F(1,20),F(1,10)] == (0,0,8,0)
    assert rates[38][F(1,40),F(1,20)] == (10,4,34,14)
    def partitions(groups):
        return dict(sorted(Counter('/'.join(map(str, sorted(v))) for v in groups.values()).items()))
    parts = partitions(projections)
    assert parts == {'18/28/38':28,'28':247,'28/38':185,'38':429}
    examples = {str(k):sorted(projections[k]) for k in
                [MINIMUM,F(7,36),B,F(7,30),F(1,4),F(7,24),F(7,20),HALF]}
    return dict(endpoint=sorted(endpoint,key=lambda r:(r['M'],r['n'])),
                physical_rate_pairs={n:len(v) for n,v in rates.items()},
                T_support=parts, M_support=partitions(by_scale), examples=examples,
                T_common=sorted(k for k,v in projections.items() if len(v)==3))



def literal_K():
    """Test the cost of releasing only K within profile C on marked rows."""
    hold = defaultdict(set)
    records = []
    for n in COUNTS:
        for (u,v), (i,j,r,_) in head_options(n).items():
            # head_options normalized a marked D unit to 1. Convert back to 1/6.
            rates = (u/6, v/6)
            for s,t in product(range(4),range(15)):
                k = 4*mixture(3, s, rates) - F(1,20)
                if not F(1,20) < k < F(1,8) or mixture(14,t,rates) != 2*k:
                    continue
                assert mixture(10,i,rates) == HALF/6
                assert mixture(4,j,rates) == B/6
                assert mixture(n,r,rates) == LAST/6
                assert mixture(3,s,rates) == (k+F(1,20))/4
                records.append(dict(n=n,K=k,u=rates[0],v=rates[1],D10=i,D4=j,Dlast=r,E3=s,K14=t))
                hold[n].add(k)
    assert [len(hold[n]) for n in COUNTS] == [2,10,20]
    assert hold[18] == {F(1,12), F(7,60)} and hold[18] < hold[28]
    assert hold[28] & hold[38] == {F(11,180),F(1,15)}
    assert len(set.union(*hold.values())) == 28
    assert F(1,10) not in set.union(*hold.values())
    return dict(projections={n:sorted(values) for n,values in hold.items()}, witnesses=records)

def independent():
    return dict(literal=conversions(), unknown_E=transfer(), free_K=literal_K())


if __name__ == '__main__':
    import json
    print(json.dumps(independent(), default=str, indent=2))
