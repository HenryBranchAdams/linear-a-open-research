"""The original iteration-16 derive function, transcribed from retrieved text.
Source P03. Whitespace/docstring are local. Not an authenticated raw source file.
The historical executable wrapper and all its assertions are NOT reproduced.
This deliberately preserves the defect for mutation regression tests.
"""
def derive(e):
    h = e["ht34"]
    ref = h["critical_sequence"][0]["quantity"]
    pa3 = h["critical_sequence"][1]["quantity"]
    kiro = h["critical_sequence"][2]["quantity"]
    erased = h["critical_sequence"][3]["quantity"]
    t = e["ht118"]
    kis = t["ki_subtotal"]["components"]
    return {
        "ht34_reference": ref,
        "ht34_pa3": pa3,
        "ht34_kiro_current": kiro,
        "ht34_erased": erased,
        "ht34_residual": ref-pa3,
        "ht34_current_closes": pa3+kiro == ref,
        "ht34_erased_state_closes": pa3+kiro+erased == ref,
        "ht118_ki_sum": sum(kis),
        "ht118_written_ki_total": t["ki_subtotal"]["written_total"],
        "ht118_ki_closes": sum(kis) == t["ki_subtotal"]["written_total"],
        "participant_class": t["participant_anchor"]["classification"]
    }
