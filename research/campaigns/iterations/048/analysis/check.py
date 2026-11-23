"""Exact checks on edition-coded observations. Run from any working directory."""
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import json
import subprocess
import sys

def subsets(values):
    for size in range(len(values) + 1):
        for indices in combinations(range(len(values)), size):
            yield indices, sum(values[i] for i in indices)

def ht89():
    values = [23, 22, 24, 13, 5]
    totals = [67, 77, 87]
    answers = {}
    for toler in [0, 1, 2, 4, 9]:
        answers[toler] = [[list(indices), s, t] for indices, s in subsets(values)
                          for t in totals if abs(s - t) <= toler]
    assert answers[1] == [[[0, 1, 2, 3, 4], 87, 87]]
    thresholds = {}
    for excluded in [(4,), (2,), (2, 4)]:
        thresholds[str(excluded)] = min(abs(s - t) for idx, s in subsets(values)
                                        if not set(excluded).intersection(idx) for t in totals)
    assert list(thresholds.values()) == [2, 4, 9]
    return {"values": values, "cases": answers, "error_needed_to_exclude": thresholds,
            "weaker_countermodel": {"candidate_total": 57, "selected": [23, 22, 13], "sum": 58}}

def meza():
    # Rank numbers from Davis and Valerio tables 6 and 8. HT10a is in their
    # reverse-reading order. It is the sole other face containing rank 9.
    seq = (9, 1, 3, 7)
    others = [i for i in range(1, 20) if i != 9]
    candidates = []
    for i, prior in enumerate(others):
        circle = others[:i + 1] + [9] + others[i + 1:]
        seen = [v for v in circle if v in seq]
        start = seen.index(9)
        if tuple(seen[start:] + seen[:start]) == seq:
            candidates.append(prior)
    assert len(candidates) == 12 and 8 in candidates and 13 in candidates
    return {"permitted_gaps_after_rank": candidates, "published_gap_after": 8,
            "ht10a_final_amounts_for_repeated_label": [4, 10],
            "ht10a_frozen_index_amounts": [4, 14]}

def other_controls():
    rows = [62, 20, 7, 18, 4]
    near94 = [s for _, s in subsets(rows) if abs(s - 110) <= 1]
    assert near94 == [111]
    sub = {"included": 97 - 91 - 2, "outside": 97 - 91, "deducted": 97 - 91 + 2}
    kh = [[a,b,8-4-1-a-b] for a,b in product((0,1),repeat=2)]
    # Fractions here illustrate the symbolic identities proved in the report.
    f = Fraction(1,2)
    roundels = [5 + f, 6 + f]
    assert all(x < 20 and x.denominator == 2 for x in roundels)
    q_range = [t - (10 + 4 + 1) for t in range(15, 20)]
    assert q_range == [0, 1, 2, 3, 4]
    return {"HT118_four_row_conditional_q": q_range, "HT94a": near94, "HT100_missing_x": sub, "KH6_stroke_cases": kh,
            "HT93_two_roundels_at_one_half": list(map(str, roundels))}

if __name__ == "__main__":
    za = subprocess.check_output([sys.executable, str(Path(__file__).with_name("za15.py"))])
    result = {"HT89": ht89(), "ZA15": json.loads(za), "HT85b": meza(), **other_controls()}
    print(json.dumps(result, indent=2, ensure_ascii=False))
