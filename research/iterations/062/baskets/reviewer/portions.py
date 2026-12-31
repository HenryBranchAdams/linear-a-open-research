"""Separate exact and rounding tests of Schrijver §§3.2–3.6."""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import runpy
import unicodedata

if not __debug__:
    raise RuntimeError("Assertions required")

ITER = Path(__file__).resolve().parents[3]
VALUES = {"DD": F(2,5), "A": F(1,12), "B": F(1,6), "D": F(1,5), "E": F(1,4),
          "F": F(1,8), "H": F(1,3), "J": F(1,2), "K": F(1,16),
          "L2": F(1,24), "L4": F(1,48), "JE": F(3,4)}
OMIT = {"HT27a", "HT89", "HT100", "HT94a"}


def controls():
    rows = runpy.run_path(str(ITER/"061/corpus.py"))["reader"]()
    tails = defaultdict(set)
    unvalued = set()
    for key, row in rows.items():
        if key in OMIT or not key.startswith("HT"):
            continue
        for _, raw, _, typ, *_ in row["tokens"]:
            if typ == "fraction_group":
                units = [unicodedata.name(c, "?").split()[-1] for c in raw]
                tag = "".join(units)
                if not all(unit in VALUES for unit in units):
                    unvalued.add(tag)
                    continue
                tails[sum(VALUES[u] for u in units)].add(tag)
    assert unvalued == {"X", "JA301", "EA301"}, unvalued
    assert F(11,12) not in tails and tails[F(7,24)] == {"EL2"}
    return set(tails) | {F(0), F(1)}


def nearest(amount, menu):
    whole = amount // 1
    diff = min(abs(whole + x - amount) for x in menu)
    return {whole+x for x in menu if abs(whole+x-amount) == diff}


def check():
    # Each line has basic denominator, headcount eligible, number of
    # net bonuses (negative for a malus), and observed written amount.
    rows = [
        ("27a X", 30, 335, -47, F(119,12)),
        ("27a NI", 30, 335, 0, F(61,6)),
        ("89 X", 30, 87, -5, F(11,4)),
        ("89 NI", 40, 87, 5, F(9,4)),
        ("89 NI -1", 40, 86, 5, F(9,4)),
        ("100 X", 20, 96, 11, F(21,4)),
        ("100 NI", 40, 96, 0, F(12,5)),
    ]
    ctrl = controls()
    seen = ctrl | {F(11,12)}
    # GORILA V p. 318 A723 assigns HT 33.3 EL3. The reader has EL2.
    alt = (ctrl - {F(7,24)}) | {F(1,4) + F(1,36)}
    assert nearest(F(91,40), alt) == {F(41,18)}
    assert nearest(F(91,40), ctrl - {F(7,24)}) == {F(9,4)}
    expected = [F(-1,300), F(1), F(1,60), F(1,40), F(0), F(-1,100), F(0)]
    for (label, base, n, k, target), diff in zip(rows, expected, strict=True):
        got = F(5*n+4*k, 5*base)
        assert got-target == diff
        print(label, "calculated", got, "written", target, "difference", diff)
        print("  nearest external", sorted(nearest(got, ctrl)),
              "with JEB allowed", sorted(nearest(got, seen)))
        assert (target in nearest(got, ctrl)) == (label not in {"27a X", "27a NI", "89 NI"})
        assert (target in nearest(got, seen)) == (label not in {"27a NI", "89 NI"})
    # X cannot be exact even if the eligible headcount and number of
    # signed bonuses vary over all integers, including person-days.
    assert [150*x for x in (F(119,12),F(11,4))] == [F(2975,2), F(825,2)]
    # NI 2DD with no bonuses fixes 96 counted, while 5E would then
    # require 11.25 bonuses. If all 97 get X, ten bonuses would suffice.
    assert 40*F(12,5) == 96
    assert [(100*F(21,4)-5*n)/4 for n in [96,97]] == [F(45,4), 10]
    # Alternative aggregate. With no NI bonuses, 305 exactly. If any
    # integer bonus or malus allowed, the nearest lower eligible counts
    # require 35 and 45 net penalties bounded by 47.
    for n in [335,355]:
        assert (1525-5*n)%4
        feasible = [(n-t, (1525-5*(n-t))//4) for t in range(n+1)
                    if (1525-5*(n-t))%4 == 0 and abs(1525-5*(n-t)) <= 4*47]
        assert (305,0) in feasible
        print("27a NI", n, "closest lower count at cap 47", feasible[0])
        assert feasible[0] == ((333,-35) if n==335 else (341,-45))
    print("PASS separate portion tests")


if __name__ == "__main__":
    check()
