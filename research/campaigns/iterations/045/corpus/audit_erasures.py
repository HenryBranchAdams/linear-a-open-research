#!/usr/bin/env python3
"""Reproduce sensitivity of an externally proposed erasure/arithmetic table.

This is an audit of coding and model assumptions, not a fresh significance test.
Source observations are manually reconstructed from GORILA I page images.
"""
from fractions import Fraction
from math import comb
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent

def fisher_two_sided(a, b, c, d):
    n, row, col = a+b+c+d, a+b, a+c
    def p(x):
        return Fraction(comb(col,x)*comb(n-col,row-x),comb(n,row))
    observed = p(a)
    exact = sum((p(x) for x in range(max(0,row-(n-col)),min(row,col)+1)
                 if p(x) <= observed), Fraction())
    return {"table":[[a,b],[c,d]], "p_exact_fraction":str(exact),
            "p_decimal":float(exact)}

scenarios = {
    "external_reported_5_of_6_vs_0_of_8": (5,1,0,8),
    "broad_numeric_line_rule_HT104_and_HT117a_positive": (5,1,2,6),
    "broad_rule_omit_damaged_HT94b_exact_total": (5,1,2,5),
    "specific_numeral_modification_excluding_general_palimpsests": (3,3,0,8),
    "specific_numeral_modification_include_possible_HT118_unit_deletion": (4,2,0,8),
}

results = {k:fisher_two_sided(*v) for k,v in scenarios.items()}
results["exposure"] = "Retrospective audit. Rule sensitivities chosen after inspecting author data and original pages."
results["sampling_limit"] = "Fourteen face records include twelve ancient objects; HT9a/b and HT94a/b are paired faces. These nominal Fisher values do not repair selection, dependence or reading uncertainty."
results["within_object_descriptive_check"] = {
    "discordant_pairs":["HT9a versus HT9b","HT94a versus HT94b"],
    "direction":"In both pairs the deviating face has reported numeric alteration and the exact face does not.",
    "two_sided_exact_sign_test":0.5,
    "limit":"Two selected pairs, not an independent causal validation."
}

(ROOT/'erasure_sensitivity_results.json').write_text(json.dumps(results,indent=2)+"\n")
print(json.dumps(results,indent=2))
