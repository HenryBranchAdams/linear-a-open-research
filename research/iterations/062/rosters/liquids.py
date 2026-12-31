"""Retrospective exact test. MY Fo 101 and KN Fp 1, see EVIDENCE.md."""
from itertools import product
from fractions import Fraction as Q
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "056"))
from cases import Study

# V = 1 at each site. M, K are the corresponding full oil unit, T is MY S,
# S is KN S. H5..H8 are disputed small contributions in V. X6,X7 are the
# entire two damaged KN entries in V. Z is any other hidden KN contribution.
VARS = "M K T S H5 H6 H7 H8 X6 X7 Z"
BASE = {
    "MY_hierarchy": "(and (> M T) (> T 1))",
    "MY_101_1_to_10_against_15": "(= (+ M T 15 H5 H6 H7 H8) (+ (* 2 M) T 1))",
    "MY_5_second_as_V1": "(= H5 1)",
    "MY_6_second_supply": "(= H6 1)",
    "MY_7_second_supply": "(= H7 1)",
    "MY_8_one_complete": "(= H8 1)",
}
FP = {
    "KN_hierarchy": "(and (> K S) (> S 1))",
    "KN_Fp1_2_to_10_against_12": "(= (+ K (* 4 S) X6 X7 8 Z) (+ (* 3 K) (* 2 S) 2))",
    "KN_6_one_or_two": "(or (= X6 S) (= X6 (* 2 S)))",
    "KN_7_one_or_two": "(or (= X7 S) (= X7 (* 2 S)))",
    "no_other_contribution": "(= Z 0)",
}
SHARED = BASE | FP | {"transfer_full_to_V_ratio": "(= M K)"}
RADIX = {"integer_large_to_S_2_or_3": "(or (= K (* 2 S)) (= K (* 3 S)))"}
# When M=K=18, Z=0 and X6, X7 each denote S or 2S, K/S is in
# [12/5,18/5]. Thus only 3 can be integral, and including 2 is harmless.
NORMAL = SHARED | RADIX


def generate(dest):
    s = Study(Path(dest), VARS)

    def ask(name, data, ok=True):
        s.test(name, data, "sat" if ok else "unsat", core=not ok)

    def check(name, data, expr, yes, no):
        ask(name+"_claim", data | {"claim": expr}, yes)
        ask(name+"_rival", data | {"rival": "(not "+expr+")"}, no)

    ask("MY_only", BASE)
    check("MY_full", BASE, "(= M 18)", True, False)
    check("MY_secondary", BASE, "(= T 6)", True, True)
    check("MY_local", {"order":BASE["MY_hierarchy"]}, "(= 4 (+ (* 2 M) T 1))", False, True)
    ask("KN_only", FP)
    check("KN_full", FP, "(= K 18)", True, True)
    ask("shared", SHARED)
    check("secondary", SHARED, "(= S 6)", True, True)
    for n in (0,1,2):
        block = SHARED | {"total_damaged_rows": "(= (+ X6 X7) (* "+str(2+n)+" S))"}
        num = "(= S (/ 30 "+str(4+n)+"))"
        check("extra_"+str(n), block, num, True, False)
    ask("radix", NORMAL)
    check("joint", NORMAL, "(and (= M 18) (= K 18) (= S 6))", True, False)
    check("which_row", NORMAL, "(= X7 (* 2 S))", True, True)
    check("MY_S_not_transferred", NORMAL, "(= T 6)", True, True)
    check("both_ratios", NORMAL | {"second_bridge":"(= S T)"}, "(= T 6)", True, False)
    # A fourth or higher integer ratio implies K <= 12 even with no
    # constraint tying the disputed MY rows to exactly one unit each.
    check("larger_radix", FP | {"floor_from_MY":"(> K 14)"},
          "(>= K (* 4 S))", False, True)
    # Replace qualified amounts one at a time and together by positive
    # unknowns. Hidden KN additions relax the ratio bound, so we give
    # that sensitivity a separate larger-ratio witness below.
    for k, name, substitute in [
        ("transfer_full_to_V_ratio", "modifier_or_site_break", {}),
        ("MY_5_second_as_V1", "uncertain_measure", {"small_positive":"(> H5 0)"}),
        ("MY_6_second_supply", "unsupplied_6", {"unknown_positive":"(> H6 0)"}),
        ("MY_7_second_supply", "unsupplied_7", {"unknown_positive":"(> H7 0)"}),
        ("MY_8_one_complete", "open_8", {"at_least_one":"(>= H8 1)"}),
        ("no_other_contribution", "hidden_KN", {"unknown_nonnegative":"(>= Z 0)"}),
    ]:
        rule = {j:v for j,v in NORMAL.items() if j!=k} | substitute
        check(name, rule, "(= S 6)", True, k=="transfer_full_to_V_ratio")
    relaxed = {j:v for j,v in NORMAL.items() if "MY_" not in j or j in
               ("MY_hierarchy","MY_101_1_to_10_against_15")}
    relaxed["qualified_open"] = "(and (> H5 0) (>= H6 0) (>= H7 0) (>= H8 1))"
    check("all_small_open", relaxed, "(and (= M 18) (= S 6))", True, False)
    check("restored_rows_not_unique", relaxed, "(= H6 1)", True, True)
    hidden = {j:v for j,v in NORMAL.items() if j!="no_other_contribution"}
    check("unseen_V", hidden | {"positive_extra":"(> Z 0)"},
          "(and (= X6 S) (= X7 S) (= Z 6))", True, False)
    check("hidden_fourfold", {j:v for j,v in SHARED.items() if j!="no_other_contribution"} |
          {"extra":"(> Z 0)", "fourfold":"(= K (* 4 S))"}, "(= S 6)", False, True)
    # Independent exact enumeration of allowed completions before and after
    # the integer constraint. Different entries can create the same total.
    exact = []
    for a,b in product((1,2), repeat=2):
        small = Q(30,2+a+b)
        assert 18+(4+a+b)*small+8 == 54+2*small+2
        exact.append((a,b,small,18/small))
    assert set(q for _,_,q,_ in exact) == {Q(15,2),Q(6),Q(5)}
    assert [(a,b) for a,b,_,r in exact if r.denominator==1] == [(1,2),(2,1)]
    s.save()


if __name__ == "__main__":
    assert __debug__
    generate(sys.argv[1])
