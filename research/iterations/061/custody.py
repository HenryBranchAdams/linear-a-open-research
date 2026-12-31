"""Paired HT 123a histories, with counterfactual discriminators. All stocks hypothetical."""
import argparse
from fractions import Fraction as Q
from pathlib import Path

from proof import Study, HERE
from ledger import add, oneof

LABELS = ("KI-TA-I", "PU-*131a", "SA-RU", "DA-TU")
GOODS = ("o", "m")
OFFICES = ("a", "b")  # two possible worlds, never tablet faces
ITEMS = tuple("omk")
ROWS = range(1,5)
START = dict(o=100, m=40)
PEER = dict(o=40, m=10)


def symbols(prefix, item):
    return [f"{prefix}{item}{i}" for i in ROWS]


def system():
    variables = "E J V C x t H "
    cx = {
        "illustration": "(and (= (* 2 J) 1) (= (* 5 E) 1) (= (* 5 x) 4) (= (* 12 t) 1))",
        "tails": "(and (= C (+ J E)) (= V (+ E J)) (> H 0) (< H 1))",
        "KI_TA_I": "(and (= o1 31) (= m1 (+ 8 E)) (= k1 (+ 1 x)))",
        "PU_131a": "(and (= o2 (+ 31 J)) (= m2 (+ 8 V)) (= k2 (+ 2 x)))",
        "SA_RU": "(and (= o3 16) (= m3 (+ 4 t)) (= k3 C))",
        "DA_TU": "(and (= o4 15) (= m4 (+ 4 E)) (= k4 C))",
        "close": "(and (= (+ o1 o2 o3 o4) (+ 93 J)) (= (+ m1 m2 m3 m4) (+ 25 H)) (= (+ k1 k2 k3 k4) 6))",
    }
    variables += " ".join(s for item in ITEMS for s in symbols("",item)) + " "
    observation = {"a": [], "b": []}
    for w in OFFICES:
        variables += f"{w} {w}external "
        cx["direction_" + w] = oneof(w, ["(- 1)", 0, 1])
        for g in GOODS:
            moves = symbols(w+"f",g)
            observed = symbols(w+"r",g)
            peers = symbols(w+"stock",g)
            house = w + "final" + g
            variables += " ".join(moves + observed + peers + [house]) + " "
            outside = w+"external" if g == "m" else "0"
            for i, (entry, f, r, p) in enumerate(zip(symbols("",g), moves, observed, peers, strict=True),1):
                cx[f"post_{w}_{g}{i}"] = (
                    f"(and (= {f} (ite (= {w} 1) {entry} (ite (= {w} 0) 0 (- {entry}))))"
                    f" (= {p} (- {PEER[g]} {f})) (>= {p} 0))")
                # The projection publishes magnitudes, unless it is a stationary schedule.
                cx[f"register_{w}_{g}{i}"] = (
                    f"(= {r} (ite (= {w} 0) {entry} (ite (>= {f} 0) {f} (- {f}))))")
            cx[f"stock_{w}_{g}"] = (
                f"(and (= {house} (+ {START[g]} {add(moves)} {outside})) (>= {house} 0))")
            observation[w].extend(observed)
        # One shared-unit completion of *308 plus a yet unposted balance.
        gross = symbols(w+"gross","m")
        unposted = symbols(w+"r","k")
        variables += " ".join(gross + unposted) + " "
        for i, (z, r) in enumerate(zip(gross, unposted, strict=True), 1):
            cx[f"pending_{w}_{i}"] = f"(and (= {z} (+ m{i} k{i})) (= {r} (- {z} {w}rm{i})))"
        observation[w].extend(unposted)
    equal = "(and " + " ".join(f"(= {a} {b})" for a,b in zip(*observation.values(), strict=True)) + ")"
    return variables.strip(), cx, equal


def independent(study, label):
    values = study.results[label]["values"]
    v = {k: Q(x) for k,x in values.items()}
    amounts = {"o": [31, Q(63,2), 16, 15],
               "m": [Q(41,5), Q(87,10), Q(49,12), Q(21,5)],
               "k": [Q(9,5), Q(14,5), Q(7,10), Q(7,10)]}
    assert sum(amounts["m"]) == 25 + Q(11,60)
    assert sum(amounts["o"]) == 93 + Q(1,2) and sum(amounts["k"]) == 6
    for w in OFFICES:
        for g in GOODS:
            stocks = [v[n] for n in symbols(w+"stock",g)]
            outside = v[w + "external"] if g == "m" else 0
            house = v[w+"final"+g]
            assert house + sum(stocks) == START[g] + 4*PEER[g] + outside
            assert all(s == PEER[g] - v[w]*q for s,q in zip(stocks,amounts[g], strict=True))
        for g in ITEMS:
            assert [v[n] for n in symbols(w+"r",g)] == amounts[g]
        assert sum(v[n] for n in symbols(w+"gross","m")) == 31 + Q(11,60)


def run(output=None):
    variables, cx, equal = system()
    s = Study(output or HERE/"histories", variables, write=output is not None)
    stationary = {"inventory": "(and (= a 0) (= b 0))"}
    reverse = {"opposite": "(and (= a 1) (= b (- 1)))"}
    no_other = {"exclusive": "(and (= aexternal 0) (= bexternal 0))"}
    ordinary = cx | no_other
    s.test("base", ordinary, "sat")
    s.pair("written", ordinary, equal, "sat", "unsat")
    s.pair("inward", ordinary | {"same_record":equal}, "(= a 1)", "sat", "sat")
    for tag, scenario in [("reverse", reverse), ("still", stationary),
                          ("not_yet_posted", {"scheduled":"(and (= a 0) (= b 1))"})]:
        b = ordinary | scenario
        s.test(tag, b, "sat")
        s.pair(tag+"_observed", b, equal, "sat", "unsat")
        independent(s, tag)
    # Each test adds just one new kind of observation to a common written record.
    counter = cx | reverse | {"same_record":equal}
    for tag, ext, feature, expect in [
        ("gross", no_other, "(= agrossm2 bgrossm2)", "sat"),
        ("dated_ledger", no_other, "(= afinalm bfinalm)", "unsat"),
        ("dated_plus_other", {}, "(= afinalm bfinalm)", "sat"),
        ("matched_handover", {}, "(= afm2 bfm2)", "unsat"),
        ("unoriented_seal", {}, "(= arm2 brm2)", "sat"),
    ]:
        b = counter | ext
        s.test(tag, b, "sat")
        s.pair(tag+"_equal", b, feature, expect, "sat" if tag=="dated_plus_other" or expect=="unsat" else "unsat")
    # A positive audit change identifies inward flow only in an exclusive interval.
    for tag, ext in [("exclusive",no_other), ("allow_other",{})]:
        b = cx | ext | {"increase":"(> afinalm 40)"}
        s.test(tag, b, "sat")
        s.pair(tag+"_inward", b, "(= a 1)", "sat", "unsat" if ext else "sat")
    s.finish()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path)
    run(parser.parse_args().write)
