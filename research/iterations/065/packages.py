"""C065. Preserve slot order in the joint A578 and marked oil test."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path
import json
import runpy
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"061"))
from proof import Study  # noqa: E402

# U, K, M etc are local names for whole ligatures. K is not fraction K here.
SIGNS = dict(zip("GUKMVT", "𐛱𐜋𐜓𐜗𐜒𐜖"))
GAP = "𐝫"
SARA = "𐘞𐘽"
# Audited at GORILA I pp. 34–35, 52–53, 80–81, 84–85, 144–145,
# 166–167, 214–215, 326–327 and V pp. 71–76, 274, 284–285.
# Indices in C049. Require quantity tokens between adjacent oil signs.
RUNS = {
    "HT18": [(1, 4)], "HT28a": [(5, 8, 11, 14, 17)],
    "HT42+59": [(6, 9), (13, 16), (32, 35)], "HT44a": [(4, 7)],
    "HT91": [(11, 14, 17)], "HT101": [(1, 4, 7, 10)],
    "HT125a": [(4, 8, 10)], "TY3a": [(1, 5)],
}


def census():
    docs = runpy.run_path(str(HERE.parent/"061/corpus.py"))["reader"]()
    byface, hits = {}, {}
    for face, rec in docs.items():
        marks = {}
        for i, x, *_ in rec["tokens"]:
            for k, c in SIGNS.items():
                if c in x:
                    assert i not in marks
                    marks[i] = k
        if marks:
            byface[face] = marks
        if "U" in marks.values() and set("VK") & set(marks.values()):
            hits[face] = "".join(marks.values())
    assert sorted(hits) == sorted(["HT140", *[f for f in RUNS if f != "HT18"]])
    assert sorted(f for f, ms in byface.items() if "G" in ms.values()) == [
        "HT101", "HT18", "HT28a", "HT36", "HT99a"]
    # Adjacent in the *direct* rendering, even if a damaged value is
    # printed. No leaping a separate mark, name or rule.
    edges = {}
    for f, ms in byface.items():
        t = docs[f]["tokens"]
        for i, j in zip(ms, list(ms)[1:]):
            between = [x for _, x, *_ in t[i+1:j] if x != "\n"]
            if not all(c == GAP or 0x10107 <= ord(c) <= 0x10133 or
                       0x10740 <= ord(c) <= 0x1075f for x in between for c in x):
                continue
            edges.setdefault(f, []).append([i, j, ms[i]+ms[j],
                "".join(between) or "none", GAP in t[i][1]+t[j][1]+"".join(between)])
    # The three named SA-RA₂ scopes are tested before any intervening word.
    def trace(f, i, j):
        return "".join(x[1] for x in docs[f]["tokens"][i:j] if x[1] != "\n")
    certified = {"HT18": (1, 11, "𐛱𐄑𐜓𐄈𐙘𐄉"+SARA),
                 "HT28a": (5, 21, "𐛱𐄋𐜋𐄈𐜓𐝆𐜗𐄇𐜖𐝉"+SARA),
                 "HT101": (1, 14, "𐛱𐄓𐜋𐄎𐜗𐄎𐜓𐄈"+SARA),
                 "HT91": (11, 19, "𐜓𐝀𐜋𐝀𐜗𐝀"),
                 "TY3a": (1, 7, "𐜓𐄐𐄋𐝃𐜋𐄑𐄈"),
                 "HT125a": (4, 15, "𐝫𐜓𐄇𐝂𐜋𐝫𐝫𐜗𐄇𐝆𐝫𐝫"+SARA)}
    for f, (i, j, obs) in certified.items():
        assert trace(f, i, j) == obs
    runs = []
    for f, groups in RUNS.items():
        for group in groups:
            assert all([i, j] in [z[:2] for z in edges[f]]
                       for i, j in zip(group, group[1:]))
            symbols = "".join(byface[f][i] for i in group)
            # Free-standing signs or aliases cannot silently extend a run.
            runs.append([f, group, symbols, trace(f, group[0], group[-1]+1)])
    return dict(positions=byface, copresent=hits, edges=edges, inspected=runs)


def pairs(a):
    g, u, k, m = a
    return g/m, u/k


def permutations_test():
    # Count labelled permutations, including both numerically equal eights.
    # Candidate integer coefficients are selected AFTER observing the quantities.
    a = (Q(5), Q(2), Q(1, 2), Q(1))
    b = (Q(40), Q(8), Q(2), Q(8))
    assert pairs(a) == pairs(b) == (5, 4)
    out = {}
    for name, left, right in [
        ("oil_amounts", list((a[0], *p) for p in permutations(a[1:])),
         list((b[0], *p) for p in permutations(b[1:]))),
        ("including_T_as_possible_replacement", [(a[0], *p) for p in permutations(
            (*a[1:], Q(1, 20)), 3)], [(b[0], *p) for p in permutations(b[1:])]),
        ("all_four", list(permutations(a)), list(permutations(b))),
        ("fixed_28", [a], list(permutations(b))),
        ("fixed_101", list(permutations(a)), [b]),
        ("oil_fixed_28", [a], [(b[0], *p) for p in permutations(b[1:])]),
        ("oil_fixed_101", [(a[0], *p) for p in permutations(a[1:])], [b])]:
        same, given, alternatives, one = 0, 0, Counter(), 0
        for x, y in product(left, right):
            r, s = pairs(x), pairs(y)
            if r == s:
                same += 1
                given += r == (5, 4)
                alternatives[f"{r[0]} | {r[1]}"] += 1
            one += len({xx/yy for xx, yy in zip(x, y)}) == 1
        out[name] = dict(ways=len(left)*len(right), any_common_pair=same,
                         fixed_5_4=given, single_scale=one, alternatives=dict(alternatives))
    # All perfect matchings of observed product columns at the same two signs.
    combinations = {}
    for pos in [1, 2, 3]:
        order = [0, *[k for k in [1, 2, 3] if k != pos], pos]
        r, s = [pairs([row[i] for i in order]) for row in [a, b]]
        combinations["".join("GUKM"[i] for i in order)] = dict(ht28=r, ht101=s, hit=r==s)
    assert sum(z["hit"] for z in combinations.values()) == 1
    assert all(z["single_scale"] == 0 for z in out.values())
    return dict(permutations=out, column_orders=combinations)


def prove(save):
    st = Study(HERE/"package_check", "g u k m h v n w j a e d x y z t r q", write=save)
    # Known signs HT28a = g,u,k,m and HT101 = h,v,n,w, in G U K M order.
    # Keep ratios linear by fixing the second register, or cross-check
    # separately against its observed values. A common scale is tested
    # already on G and U. A witness for all four would project onto these.
    core = dict(grain_28="(= g 5)", U_28="(= u 2)", KI_28="(= k j)", MI_28="(= m 1)",
                grain_101="(= h 40)", U_101="(= v 8)", KI_101="(= n 2)", MI_101="(= w 8)",
                J_proper="(and (> j 0) (< j 1))")
    st.test("paired", core, "sat")
    ratio = "(and (= g (* 5 m)) (= h (* 5 w)) (= u (* 4 k)) (= v (* 4 n)))"
    st.pair("two_rates", core, ratio, "sat", "sat")
    st.pair("two_with_J", dict(core, J_half="(= (* 2 j) 1)"), ratio, "sat", "unsat")
    st.pair("solve_J", dict(core, transfer="(= (* 2 u) (* 8 k))"),
            "(= (* 2 j) 1)", "sat", "unsat")
    # An independent positive scale for each linked pair vs a common one.
    # The four scale equations substitute the observed amounts on face 28.
    rates = dict(core, G_scale="(= h (* 5 r))", U_scale="(= v (* 2 q))")
    st.pair("same_scale", rates, "(= r q)", "unsat", "sat")
    st.pair("split_scale", dict(rates, MI_scale="(= w r)", KI_half_scale="(= (* 2 n) q)"),
            "(and (= r 8) (= q 4))", "sat", "unsat")
    # Literal external and deletion controls. y denotes KI and x U.
    for key, obs, states in [
        ("HT91", dict(A_positive="(> a 0)", KI="(= y a)", U="(= x a)"), "001"),
        ("TY3", dict(E_proper="(and (> e 0) (< e 1))", KI="(= y (+ 15 e))",
                     U="(= x 22)"), "000"),
        ("HT42_minimum", dict(KI="(= y 8)", U_ending="(>= x 7)"), "101"),
        ("HT42_units_preserved", dict(KI="(= y 8)", U_ending="(= x (+ 7 (* 10 t)))",
                                       nominal_tens="(or (= t 0) (= t 1) (= t 2) (= t 3))"), "000"),
        ("HT42_second", dict(KI="(= y 8)", U_only_visible="(= x 2)"), "010"),
        ("HT42_open", dict(KI="(= y 8)", U_min="(>= x 2)"), "111"),
        ("HT44_variant", dict(KI_variant="(= y 3)", U_min="(>= x 5)"), "100"),
        ("HT125", dict(D_proper="(and (> d 0) (< d 1))", KI="(= y (+ 1 d))",
                       U_unknown="(> x 0)"), "111"),
    ]:
        st.test(key, obs, "sat")
        for (model, statement), possible in zip([("four", "(= x (* 4 y))"),
                                                   ("inverse", "(= y (* 4 x))"),
                                                   ("equal", "(= y x)")], states):
            forced = key in ("HT91", "HT42_second") and possible == "1"
            st.pair(key+"_"+model, obs, statement,
                    "sat" if possible == "1" else "unsat", "unsat" if forced else "sat")
    candidate = dict(J_half="(= (* 2 j) 1)", D_sixth="(= (* 6 d) 1)", MI="(= z (+ 1 j))",
                     KI="(= y (+ 1 d))", U_from_KI="(= x (* 4 y))", G_from_MI="(= t (* 5 z))")
    st.pair("predicted", candidate, "(and (= (* 3 x) 14) (= (* 2 t) 15))", "sat", "unsat")
    st.pair("extra_tail", dict(candidate, MI="(> z (+ 1 j))"), "(> (* 2 t) 15)", "sat", "unsat")
    st.pair("D_alternate", dict(candidate, D_sixth="(= (* 5 d) 1)"),
            "(= (* 5 x) 24)", "sat", "unsat")
    # An unweighted total covering every type cannot leave out positive goods.
    st.pair("plain_oil_101", dict(core, later_oil="(= x 10)"),
            "(>= x (+ v n w))", "unsat", "sat")
    st.pair("selected_pair_101", dict(core, later_oil="(= x 10)"),
            "(and (= x (+ v n)) (= x (+ w n)))", "sat", "unsat")
    st.pair("later_28", dict(core, later_DI="(= x 1)", TU="(> t 0)"),
            "(>= x (+ u k m t))", "unsat", "sat")
    st.pair("later_125", dict(D_proper="(and (> d 0) (< d 1))", KI="(= y (+ 1 d))",
                              later_oil="(= x 1)"), "(>= x y)", "unsat", "sat")
    st.finish()


def main():
    assert __debug__ and sys.argv[1:] in ([], ["--save"])
    save = bool(sys.argv[1:])
    data = {**census(), **permutations_test()}
    rendered = json.dumps(data, indent=1, ensure_ascii=False, default=str)+"\n"
    if save:
        (HERE/"packages.json").write_text(rendered)
    else:
        assert (HERE/"packages.json").read_text() == rendered
    prove(save)
    print("Checked common products, ratios, order and damaged controls on eight faces")


if __name__ == "__main__":
    main()
