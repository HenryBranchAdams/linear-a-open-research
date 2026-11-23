"""Enumerate whole-registration interpretations of the two written ZA 15 totals.

Data: GORILA III pp. 182–185. These are hypothetical common-unit, additive
models. Labels identify rows, irrespective of uncertain signs or segmentation.
The alternate fraction reading is modelled by 1/2; the gap argument in the
report holds for every proper positive fraction. This is not a translation.
"""
from fractions import Fraction
from itertools import combinations
import json

rows = [
    ("a2_QE-SI-*79-E", 57),
    ("a3_I-TI-NI-SA", 10),
    ("a4_MI-ZA-SE", 3),
    ("a4to5_Ib-NU-MA-RE", 6),
    ("a5_SI-PI(doubtful)-KI", 2),
    ("a6_JA-SA-MU", 5),
    ("a6to7_SA-MI-DA-E", 4),
    ("a7_*364-KE-MA-SE", 5),
    ("b1_KA-DI_plain-VIN", 3),
]
sign_row = 4
ka_di = 8
masks = [s for k in range(len(rows)+1) for s in combinations(range(len(rows)), k)]
model_results = {}
for added in (Fraction(0), Fraction(1,2)):
    amounts = [Fraction(amount) + (added if i == sign_row else 0)
               for i, (_, amount) in enumerate(rows)]
    sums = {s: sum(amounts[i] for i in s) for s in masks}
    exact = [s for s, value in sums.items() if value == 17 and sum(amounts) - value == 78]
    floor_bins = [s for s, value in sums.items() if int(value) == 17 and int(sum(amounts) - value) == 78]
    with_50 = [value + 50 for value in sums.values()]
    model_results[str(added)] = {
        "exact_partitions_17_members": [[rows[i][0] for i in s] for s in exact],
        "exact_ka_di_in_78": sum(ka_di not in s for s in exact),
        "floor_both_bins_count": len(floor_bins),
        "exact_one_cut_count": sum(s == tuple(range(i, len(rows))) for s in exact for i in range(len(rows)+1)),
        "min_with_50_above_95": str(min(value for value in with_50 if value>95)),
        "max_with_50_below_95": str(max(value for value in with_50 if value<95)),
        "with_50_exact_95_count": with_50.count(95),
    }
assert len(model_results["0"]["exact_partitions_17_members"]) == 12
assert model_results["0"]["exact_ka_di_in_78"] == 6
assert model_results["0"]["exact_one_cut_count"] == 1
assert model_results["1/2"]["exact_partitions_17_members"] == []
assert all(model["with_50_exact_95_count"] == 0 for model in model_results.values())
print(json.dumps(model_results, indent=2))
