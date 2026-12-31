"""Independent rational witnesses for the C057 equations, with no KI-RO closing.

See AUDIT.md for the continuous proof. A witness reconstructs the four original
equalities and the *308 closing directly. Uses no C061 solver or solver models.
"""
import json
from fractions import Fraction as F
from math import isqrt

J = F(1, 2)


def signed(e, a, ej=True, c=None, extra=0):
    v = e+J if ej else e
    if c is None:
        c = e+J
    t = e+a
    o = [31, 31+J, 16, 15]
    m = [8+e, 8+v, 4+t, 4+e]
    h = sum(m)+extra-25
    slope = (a*o[-1]-m[-1])/c
    k = [(a*x-y)/slope for x, y in zip(o, m)]
    sign = 1 if slope > 0 else -1
    b = abs(slope)
    assert 0 < e < J and a > 0 and b > 0 and 0 < c < 1
    assert 0 < h < 1 and extra >= 0 and k[2:] == [c, c]
    assert h == a+4*e-1+(J if ej else 0)+extra
    assert 1 <= k[0] < 2 and k[1] > 0 and 25+h == sum(m)+extra
    assert all(a*x == y+sign*b*z for x, y, z in zip(o, m, k))
    return dict(E=e, V=v, C=c, a=a, sign=sign, b=b, t=t, H=h, extra=extra,
                k1=k[0], k2=k[1], K=sum(k))


def A(e):
    return e*(15+2*e)/(1+62*e)


def B(e):
    return (8-13*e-2*e*e)/(29-62*e)


def close_to(n):
    """For each irrational endpoint use a floor or ceiling of n*sqrt(rad)."""
    d = F(1, n)

    def low(rad):
        return isqrt(n*n*rad)*d

    def high(rad):
        return low(rad)+d

    p = F(71, 250)-d
    r = (67-4*high(179))/250
    u = (6+high(161))/250
    v = F(3, 8)-d
    x = (33-high(249))/100
    z = (227-high(1529))/500
    w = (21+low(521))/100
    return {
        'EJ+ low': signed(d, J),
        'EJ+ high, K': signed(p, (B(p)+1+J-4*p)/2),
        'EJ+ y-E': signed(r, J-4*r+d),
        'EJ- low': signed(u, A(u)),
        'EJ- high, K': signed(v, d),
        'E+ low': signed(d, 2-5*d, False),
        'E+ t<1 low': signed(d, 1-2*d, False),
        'E+ high': signed(x, 1-4*x+d, False),
        'E+ K': signed(z, (B(z)+2-4*z)/2, False),
        'E- low': signed(w, A(w), False),
        'E- high, K': signed(J-d, d, False)
    }


def check_limits():
    # Centres and radii enclose the corresponding exact algebraic numbers.
    # Entries are value + coeff sqrt(rad). Assert strict sidedness exactly.
    targets = [
        ('k2', 1, F(29,28), 0, 0),
        ('k2', -1, F(447,250), 0, 0),
        ('gap', 1, F(283,1000), F(-21,1000), 179),
        ('k2', 1, F(4397,4000), F(37,4000), 161),
        ('k2', -1, F(71,40), 0, 0),
        ('k2', 1, F(55,52), 0, 0),
        ('k2', 1, F(47,44), 0, 0),
        ('k2', -1, F(11861,5600), F(33,5600), 249),
        ('K', -1, F(11897,2000), F(-71,22000), 1529),
        ('k2', 1, F(4093,4400), F(-17,4400), 521),
        ('k2', -1, F(17,9), 0, 0),
    ]
    for n in (10**3, 10**5, 10**7):
        rows = close_to(n)
        for (name, w), (field, side, centre, coeff, rad) in zip(rows.items(), targets, strict=True):
            assert w['sign'] == (1 if '+' in name else -1)
            assert (w['t'] < 1) == (name != 'E+ low')
            got = w[field] if field != 'gap' else w['k2']-1-w['E']
            unit = F(1, 10**20)
            root = isqrt(rad*10**40)*unit
            distance = side*(got-centre-coeff*root)
            assert abs(coeff)*unit < distance < F(100, n)
        for name, bound in [('EJ+ high, K', F(1339,250)), ('EJ- high, K', F(26,5)),
                            ('E- high, K', F(52,9))]:
            assert 0 < bound-rows[name]['K'] < F(100,n)


def examples():
    e = F(1,4)
    ex = {
        'E plus': signed(e, F(7,20), False),
        'E minus': signed(e, F(31,132), False),
        'EJ plus 1+t': signed(e, F(2,5)),
        'EJ minus 1+t': signed(e, F(5,24)),
        'EJ plus repeated tails': signed(F(1,16), F(1)),
        'EJ extra goods': signed(F(1,100), F(7,25), extra=J),
        'modified C': signed(e, F(29,100), c=F(1,5))
    }
    assert ex['E plus']['k2'] == F(333,160) and ex['E minus']['k2'] == F(225,256)
    for w in (ex['EJ plus 1+t'], ex['EJ minus 1+t']):
        assert w['k2'] == 1+w['t']
    w = ex['EJ plus repeated tails']
    assert w['k2'] == w['k1'] and w['t'] > 1
    assert ex['EJ extra goods']['k2'] < 1 and ex['modified C']['k2'] < 1
    return ex


def audit():
    check_limits()
    return examples()


if __name__ == '__main__':
    print(json.dumps(audit(), default=str, indent=1))
