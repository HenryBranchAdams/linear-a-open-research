"""Constructive account histories. No optimization over sign values."""
from fractions import Fraction as Q
from itertools import product


def check():
    j, e, a, h, f, small_l = Q(1, 2), Q(1, 4), Q(1, 12), Q(1, 3), Q(1, 8), Q(1, 24)
    olives = (31, 31 + j, 16, 15)
    m = (8 + e, 8 + e + j, 4 + a, 4 + e)
    assert sum(olives) == 93 + j and sum(m) == 25 + h
    reverse = [11, 1 + j + e, 4, 1, j + small_l, a, e + f]
    assert sum(reverse) == 17 + 2*j + 2*e + f + small_l + a
    restored = 1 + e
    assert sum(reverse) + restored == 20
    assert sum(reverse) + 10 > 25 + h
    assert 20 + (5 + h) == sum(m)
    assert 20 + 5 < sum(m)
    for x in (j + e, a):
        k = (1 + x, 2 + x, j + e, j + e)
        carry = 6 - sum(k)
        assert carry == (0 if x == j + e else Q(4, 3))
        # Five accounts, office 0 and four indexed parties. A separate older
        # balance, when present, has no movement by this accounting period.
        for direction in [1, -1]:
            for values in [m, olives]:
                # Enough stock at the source, paired postings in one unit.
                before = ([0] + list(values) if direction == 1 else
                          [sum(values)] + [0]*4)
                delta = [direction * sum(values)] + [-direction*q for q in values]
                after = [q + d for q, d in zip(before, delta)]
                assert min(after) == 0 and sum(after) == sum(before)
                assert [abs(q) for q in delta[1:]] == list(values)
            gross = [q + t for q, t in zip(m, k)]
            assert sum(gross) + carry == sum(m) + 6 == 31 + h
            assert all(q - t == u for q, t, u in zip(gross, m, k))
    # HT 1. Check a prior published discrepancy against the four entries.
    amounts = [70, 52, 109, 105]
    assert sum(amounts) == 336
    totals = [sum(x*y for x, y in zip(amounts, signs))
              for signs in product([-1, 0, 1], repeat=4)]
    assert len(totals) == 81 and 197 not in totals
    assert {s for s in totals if abs(s - 197) == 1} == {196}
