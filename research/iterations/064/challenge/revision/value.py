"""KH 27.2. Test a selected equal-value interpretation of a correction.

p = grain units per plain *303 unit, a = grain units per A574,
b = earlier amount in grain units, z = later amount in grain units.
Recover old fraction by b/p, later written total by z/a when a,p>0.
No division or nonlinear assumption is needed in the search itself.
"""
from __future__ import annotations

from fractions import Fraction as F
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[2]/"055/formal"))
from engine import ev,query,read

ASSUMPTIONS = {
    "DOMAIN":"(and (> a 0) (> p 0) (> b 0) (> z 0))",
    "K27_THREE":"(>= z (* 3 a))",
    "K27_FOUR":"(>= z (* 4 a))",
    "K27_EXACT3":"(= z (* 3 a))",
    "K27_EXACT4":"(= z (* 4 a))",
    "OLD_FRACTION":"(< b p)",
    "J_HALF":"(= (* 2 b) p)",
    "SHARED":"(= p 1)",
    "HT102":"(> (* 67 a) 55)",
    "FULL":"(= a 1)",
    "SIXTH":"(= (* 6 a) 1)",
    "EIGHTH":"(= (* 8 a) 1)",
    "TWENTIETH":"(= (* 20 a) 1)",
    "CAP_TWO":"(<= p 2)",
    "BOUND3":"(<= (* 67 p) 330)",
    "BOUND4":"(<= (* 67 p) 440)",
    "WIDE3":"(<= (* 67 p) 331)",
    "WIDE4":"(<= (* 67 p) 441)",
    "SAME_VALUE":"(= z b)",
    "DIFFERENT_VALUE":"(not (= z b))",
}
# Each rationale belongs to a different layer. Written amount, inferred
# interpretation of the older trace, assumed base, imported unit, history.
CASES = {
    "damaged":"K27_THREE",
    "fraction":"K27_THREE OLD_FRACTION SHARED",
    "import":"K27_THREE OLD_FRACTION SHARED HT102",
    "no_fraction":"K27_THREE SHARED HT102",
    "no_link":"K27_THREE OLD_FRACTION HT102",
    "half":"K27_THREE J_HALF SHARED HT102",
    "capped":"K27_THREE OLD_FRACTION CAP_TWO HT102",
    "bounded3":"K27_THREE J_HALF HT102 BOUND3",
    "bounded4":"K27_FOUR J_HALF HT102 BOUND4",
    "above3":"K27_THREE J_HALF HT102 WIDE3",
    "above4":"K27_FOUR J_HALF HT102 WIDE4",
    "full":"K27_THREE J_HALF SHARED FULL",
    "sixth3":"K27_EXACT3 J_HALF SHARED SIXTH",
    "eighth4":"K27_EXACT4 J_HALF SHARED EIGHTH",
    "twentieth":"K27_THREE J_HALF SHARED TWENTIETH",
    "twentieth4":"K27_EXACT4 J_HALF SHARED TWENTIETH",
}
FORBID_SAME = {"import","half","capped","bounded3","bounded4","full","twentieth4"}
FORBID_CHANGE = {"sixth3","eighth4"}
V = "a p b z"


def test(names,example=None):
    cx = {n:ASSUMPTIONS[n] for n in names}
    out = query(V,cx,example)
    if out["status"]=="sat":
        d = {k:F(v) for k,v in out["values"].items()}
        if "DOMAIN" in names:
            a,p,b,z = [d[v] for v in V.split()]
            j,n = b/p,z/a
            assert n*a==z and p*j==b and j>0 and n>0
            if "OLD_FRACTION" in cx:
                assert j<1
            if "J_HALF" in cx:
                assert j==F(1,2)
            for v in (3,4):
                if "K27_EXACT"+str(v) in cx:
                    assert n==v
            if "K27_THREE" in cx:
                assert n>=3
            if "K27_FOUR" in cx:
                assert n>=4
            out["old_fraction_or_total"] = str(j)
            out["new_total"] = str(n)
    return out


def conflict(names):
    core = list(names)
    for k in names:
        probe = [n for n in core if n!=k]
        if test(probe)["status"]=="unsat":
            core = probe
    deletes = {k:test([n for n in core if n!=k]) for k in core}
    assert all(v["status"]=="sat" for v in deletes.values())
    return {"core":core,"omit":deletes}


def run(save=False):
    result = {}
    for k,case in CASES.items():
        base = ["DOMAIN",*case.split()]
        for which in ("BASE","SAME_VALUE","DIFFERENT_VALUE"):
            name = k+"-"+which
            names = base+([which] if which!="BASE" else [])
            model = None
            if k in ("import","above3","no_fraction") and which=="SAME_VALUE":
                path = HERE/(name+".smt2")
                if save:
                    assert not path.exists()
                    model = path
                else:
                    text = path.read_text()
                    assert all("(assert "+ASSUMPTIONS[v]+")" in text for v in names)
            row = test(names,model)
            expected = ((which=="SAME_VALUE" and k in FORBID_SAME) or
                        (which=="DIFFERENT_VALUE" and k in FORBID_CHANGE))
            assert (row["status"]=="unsat")==expected,name
            if expected:
                row.update(conflict(names))
            result[name] = {"premises":names,**row}
    return result


def verify(saved,current):
    assert saved.keys()==current.keys()
    for k,row in saved.items():
        for field in ("premises","status","core"):
            assert row.get(field)==current[k].get(field)
        def check(witness,names):
            d={k:F(v) for k,v in witness["values"].items()}
            assert all(ev(read(ASSUMPTIONS[n]),d) for n in names)
            if "DOMAIN" in names:
                assert F(witness["new_total"])==d["z"]/d["a"]
                assert F(witness["old_fraction_or_total"])==d["b"]/d["p"]
        if row["status"]=="sat":
            check(row,row["premises"])
        else:
            assert set(row["omit"])==set(row["core"])
            for omit,w in row["omit"].items():
                check(w,[t for t in row["core"] if t!=omit])


if __name__=="__main__":
    save = sys.argv[1:]==["--new"]
    results = run(save)
    if save:
        with (HERE/"value.json").open("x") as f:
            json.dump(results,f,sort_keys=True,indent=1)
            f.write("\n")
    verify(json.loads((HERE/"value.json").read_text()),results)
    print(len(results),"history checks",sum("core" in v for v in results.values()),
          "reduced conflicts",sum(len(v.get("core",[])) for v in results.values()),"deletions")
