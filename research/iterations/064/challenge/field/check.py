"""Replay all C064 field tables and the solver cross-check from the repository."""
import json
import sys

import arc
import gap
import opening
import smt
import visible


def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    for mod in gap,arc,visible,opening:
        name = mod.__name__+".tsv"
        assert mod.table() == (gap.HERE/name).read_text(), name
    assert smt.run() == json.loads((gap.HERE/"smt.json").read_text())
    tests = [r for r in gap.read("opening.tsv") if r["cx"]!="0"]
    assert len(tests)==15
    assert sum(int(r["centre"]) for r in tests)==7
    passing = [r for r in tests if r["broad"]=="1"]
    assert len(passing)==6
    narrow = {k:sum(r[k][-1]=="+" for r in passing)
              for k,v in gap.MEAS.items() if v["state"] in ("in","edge")}
    assert {k:v for k,v in narrow.items() if v} == {
        "unit11":6, "unit22":6, "divider22":3, "J29":2}
    print("KH 22.2 and KH 41.2 physical tests replayed, 360 Z3 cases")


if __name__ == "__main__":
    main()
