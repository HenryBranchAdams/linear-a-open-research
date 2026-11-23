"""Reproduce the independent challenge's arithmetic countermodels.

Ancient observed numerals are preserved separately from model assignments.
Finite grids below illustrate nonidentifiability; they are not priors or estimates.
Run with Python 3; no dependencies.
"""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json


def main():
    out = {}
    f = Fraction(1, 2)  # illustrative accepted J value, not estimated here
    unmarked = 3
    replacement = unmarked - 1 + f
    addition = unmarked + f
    assert replacement < unmarked < addition
    out["HT3001_3002"] = {
        "observed_stamps_each": 3,
        "observed_fraction_HT3001": "J",
        "observed_fraction_HT3002": None,
        "assumed_fraction_for_example": str(f),
        "replacement_model_HT3001": str(replacement),
        "additive_model_HT3001": str(addition),
        "unmodified_control_if_one_unit_per_stamp": unmarked,
        "conclusion": "Even the direction of the quantity contrast reverses between published models.",
        "symbolic_for_0_lt_J_lt_1": "2+J < 3 < 3+J",
    }

    names = ["MA-DI", "QA-QA-RU", "A-RI-SU", "RI-RU-MA"]
    primary = {}
    for third in (4, 5):
        values = [15, 6, third, 10]
        matches = []
        for n in range(1, 5):
            for idx in combinations(range(4), n):
                if sum(values[i] for i in idx) == 30:
                    matches.append([names[i] for i in idx])
        primary[str(third)] = {
            "observed_or_alternative_primary_values": values,
            "sum_all_four": sum(values),
            "observed_KURO": 30,
            "pure_subsets_summing_to_30": matches,
        }
    assert primary["4"]["pure_subsets_summing_to_30"] == []
    assert primary["5"]["pure_subsets_summing_to_30"] == [["MA-DI", "A-RI-SU", "RI-RU-MA"]]
    out["HT118_primary"] = primary

    written_ki = [10, 4, 1]
    observed_sum = sum(written_ki)
    out["HT118_secondary"] = {
        "written_KI_values": written_ki,
        "unwritten_entire_KI_group_RI_RU_MA": None,
        "visible_lower_KI_total": "15[",
        "sum_written": observed_sum,
        "exact_total_15_all_four_included_same_units": {"q": 0},
        "exact_total_15_fourth_outside_scope": {
            "q": "unconstrained; may be inapplicable rather than an ancient quantity",
            "numeric_counterexample_if_q_exists": 5,
            "total": observed_sum,
        },
        "open_total_15_plus_k_all_four_included": {
            "q": "k",
            "constraint": "k>=0; no finite upper bound supplied by this script",
        },
        "illustrative_positive_open_total_witness": {"q": 1, "T": 16},
        "conclusion": "q=0 follows only after exact total, inclusive scope, common units, and existence of slot are assumed.",
    }
    assert observed_sum == 15
    assert observed_sum + 0 == 15
    assert observed_sum + 1 == 16

    out["MA5_diagnostic_not_restoration"] = [
        {"fraction_E_assumed": str(e), "operation_assumed": op,
         "quantity": str(e*4 if op == "4_times_E" else 4+e),
         "stamp_count_branch": count,
         "quantity_equals_count": (e*4 if op == "4_times_E" else 4+e) == count}
        for e in (Fraction(1, 4), Fraction(1, 2))
        for op in ("4_times_E", "4_plus_E")
        for count in (1, 2)
    ]
    out["HT3024_sequence"] = {
        "observed_final_face_numeral": 6,
        "source_reported_original_impressions": 7,
        "source_reported_covered_impressions": 1,
        "source_reported_final_visible_impressions": 6,
        "necessary_partial_order": ["seventh impression precedes its covering"],
        "unknown_order": ["incision of numeral6 versus covering"],
        "unobserved": ["earlier incised numeral7", "change in actual sheep count", "transaction direction"],
    }

    ht89_values = [23, 22, 24, 13, 5]
    ht89_labels = ["*305", "JU+*317-QE/*542", "MA-I-MI", "VIR+*313a/*570", "TA-RA"]
    ht89_syllabic_only = {2, 4}
    ht89_subsets = []
    for mask in range(32):
        idx = [i for i in range(5) if mask & (1 << i)]
        ht89_subsets.append({
            "mask": mask,
            "included_labels": [ht89_labels[i] for i in idx],
            "sum": sum(ht89_values[i] for i in idx),
            "includes_syllabic_only_registration": bool(set(idx) & ht89_syllabic_only),
        })
    exact = [r for r in ht89_subsets if r["sum"] == 87]
    units7 = [r for r in ht89_subsets if r["sum"] % 10 == 7]
    excluded = [r for r in ht89_subsets if not r["includes_syllabic_only_registration"]]
    assert len(exact) == 1 and exact[0]["mask"] == 31
    assert {r["sum"] for r in units7} == {27, 37, 47, 87}
    assert all(r["includes_syllabic_only_registration"] for r in units7)
    assert not any(r["sum"] % 10 == 7 for r in excluded)
    out["HT89"] = {
        "observed_upper_quantities": ht89_values,
        "syllabic_group_only_registrations": [ht89_labels[i] for i in sorted(ht89_syllabic_only)],
        "numerical_omissions": [],
        "total_reading": "87, with tens8 underdotted and units7 not underdotted in GORILA I141",
        "model_assumptions": [
            "KURO sums a subset of these five upper registrations",
            "same numerical unit; ordinary unweighted addition",
            "each selected registration enters at most once",
            "no external terms, unrecorded adjustments, or scribal arithmetic error",
            "seven unit strokes correctly read",
        ],
        "all_32_subsets": ht89_subsets,
        "exact_87_solutions": exact,
        "units7_solutions": units7,
        "syllabic_only_both_excluded_sums": sorted(r["sum"] for r in excluded),
        "error_sensitivity": {
            "if_units_reading_is_8": "The classifier-only subtotal58 becomes possible.",
            "if_scope_includes_an_external_29": "Classifier-only58 plus an external29 gives87, but no such29 is observed here.",
        },
        "conclusion": "Under the stated model, at least one syllabic-only registration enters the total; exact87 requires both. No mandatory classifier slot or administrative status is inferred.",
    }
    dest = Path(__file__).parent / "results" / "independent_challenge_constraints.json"
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
    print(dest)
    print("Verified arithmetic countermodels; no statistical inference performed.")


if __name__ == "__main__":
    main()
