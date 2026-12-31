"""Individually replace each target and test whether its local forecast is invariant."""
from copy import deepcopy
from collections import Counter

from predict import fit, raw, knossos, pylos


def replace(d, target, value):
    copy = deepcopy(d)
    line, i = target["pos"]
    l = copy["lines"][target["row"]]
    assert l["line"] == line
    t = l["tokens"][i]
    assert t["v"] == target["v"]
    t["v"] = value
    return copy


def audit(held):
    rates, freq, base = fit()
    cases = Counter()
    for d in raw("PY",held):
        old = pylos(d,rates)
        for name in ("pairs","schedule","coupled"):
            items = [old[name]] if name=="coupled" and old[name] else old[name] or []
            for i,row in enumerate(items):
                other = pylos(replace(d,row["target"],99417),rates)[name]
                if name=="coupled":
                    assert other["prior"]==row["prior"]
                else:
                    assert other[i]["forecast"]==row["forecast"] and other[i]["item"]==row["item"]
                    assert other[i]["strict"] == row["strict"]
                cases[name] += 1
    for d in raw("KN",held):
        old = knossos(d,freq,base)
        for i,row in enumerate(old["markers"]):
            other = knossos(replace(d,row["target"],"W_HELD_OUT"),freq,base)["markers"][i]
            assert other["forecast"]==row["forecast"] and other["strict"]==row["strict"]
            cases["word"] += 1
        reading = old["reading"]
        if not reading:
            continue
        p = old["pairs"][-1]
        tmp = replace(d,p["number"],99417)
        if p["small"]:
            line = tmp["lines"][p["number"]["row"]]
            i = p["number"]["pos"][1]+2
            assert line["tokens"][i]["v"]==p["small"]
            line["tokens"][i]["v"] = 94137
        other = knossos(tmp,freq,base)["reading"]
        assert {k:v for k,v in other.items() if k!="target"} == {k:v for k,v in reading.items() if k!="target"}
        cases[old["family"]] += 1
    print("Local target perturbations", "held out" if held else "development", dict(cases))


if __name__ == "__main__":
    import sys
    audit("--held" in sys.argv)
