"""Revision for the drawing of THE Zb 13 and a repeated seal. No network required."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
import json
from math import pi, sqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from circle import Archive, both, engine, finite  # noqa: E402


def bounded(a):
    # Sensitivity at four bar totals fixed by the observed minima and by the
    # earlier arithmetic thresholds. No upper bound on ancient counts follows.
    vars = ["bars","seals","kept","circle","value"]
    for n in (12,13,14,24):
        domain = {
            "reported_or_test":f"(= bars {n})",
            "top_and_side":finite("seals",range(13,26)),
            "retained":finite("kept",range(n+1)),
            "read_enclosure":finite("circle",[0,100]),
            "units":"(= value (+ (* 10 kept) circle))",
        }
        rows = [(n,s,k,c,10*k+c) for s,k,c in product(range(13,26),range(n+1),(0,100))]
        for loss, label in [(0,"paired"),(1,"one_extra")]:
            trial = f"{label}_{n}"
            equivalents = [x for x in rows if x[1]==n+loss]
            pair = domain | {"paired":f"(= seals (+ bars {loss}))"}
            a.check(trial+"_base", vars, domain, rows)
            a.check(trial+"_rule", vars, pair, equivalents)
            a.check(trial+"_rival", vars, domain | {"independent":f"(not (= seals (+ bars {loss})))"},
                    [x for x in rows if x[1]!=n+loss])
            if not equivalents:
                continue
            for exact in (False, True):
                theory = pair.copy()
                models = equivalents
                if exact:
                    theory["valid"]="(= kept bars)"
                    models = [x for x in equivalents if x[2]==n]
                desired = [x for x in models if x[-1]==120]
                title = trial+("_all" if exact else "_subset")
                a.check(title+"_120",vars,theory | {"yes":"(= value 120)"},desired)
                a.check(title+"_other",vars,theory | {"no":"(not (= value 120))"},
                        [x for x in models if x[-1]!=120])
                if desired:
                    blocked = {"block"+str(i):"(not "+both(f"(= {v} {j})" for v,j in
                               zip(vars, x, strict=True))+")" for i,x in enumerate(desired)}
                    a.check(title+"_blocked", vars, theory | {"yes":"(= value 120)"} | blocked, [])


def actions(a):
    # Two pairs suffice to order the rival operations.
    variables = ["cut1","cut2","seal1","seal2"]
    domain = {"order_domain":both(finite(v,range(1,5)) for v in variables),
              "distinct":both(f"(not (= {v} {z}))" for i,v in enumerate(variables)
                              for z in variables[:i]),
              "numbering":"(and (< cut1 cut2) (< seal1 seal2))"}
    rows = [p for p in permutations(range(1,5)) if p[0]<p[1] and p[2]<p[3]]
    a.check("chronology",variables,domain,rows)
    for label, term, test in (
          ("batch","(< cut2 seal1)",lambda c,d,s,t: d<s),
          ("interleaved","(and (< cut1 seal1) (< seal1 cut2) (< cut2 seal2))",
           lambda c,d,s,t:c<s<d<t),
          ("same_order","(and (< cut1 seal1) (< cut2 seal2))",lambda c,d,s,t:c<s and d<t)):
        selected = [x for x in rows if test(*x)]
        a.check(label,variables,domain | {label:term},selected)
        a.check("without_"+label,variables,domain | {"rival":f"(not {term})"},
                [x for x in rows if not test(*x)])
        if label=="interleaved":
            a.check("interleaved_batch",variables,domain | {label:term,"batch":"(< cut2 seal1)"},[])


def capacity():
    height = F(6,5)
    rows = ["count\tL_assuming_28.8\tmin_width_m\tmin_width_per_height\tmax_unit_L_if_D_le_H"]
    # Width is the largest internal diameter anywhere, never the mouth alone.
    bound = 1000*F(22,7)*height**3/4
    for n in (100,120,130,140,220,240):
        volume = F(144,5)*n
        lower = sqrt(float(4*volume/(1000*height))/pi)
        assert bound < volume
        rows.append(f"{n}\t{volume}\t{lower:.4f}\t{lower/float(height):.4f}\t{bound/n}")
    return "\n".join(rows)+"\n"


def run():
    a=Archive()
    bounded(a)
    actions(a)
    proof, script = a.audit()
    return {"revision.json":json.dumps(proof,sort_keys=True,indent=2)+"\n",
            "revision.smt2":script,"bounds.tsv":capacity()}


def check(proof,script):
    stored = json.loads((HERE / "revision.json").read_text())["queries"]
    current = json.loads(proof)["queries"]
    assert set(current)==set(stored)
    total=0
    for case in script.split("(reset)")[:-1]:
        lines=case.strip().splitlines()
        name=lines[0][2:]
        row=stored[name]
        assert set(current[name])==set(row)
        assert all(row[k]==current[name][k] for k in set(row)-{"deletion_witnesses"})
        if row["status"]=="sat":
            continue
        assertions={lines[j-1][2:]:engine.read(line)[1] for j,line in enumerate(lines)
                    if line.startswith("(assert ")}
        assert set(row["core"])==set(row["deletion_witnesses"])
        for k,d in row["deletion_witnesses"].items():
            total+=1
            env={v:F(x) for v,x in d.items()}
            for term in row["core"]:
                assert engine.ev(assertions[term],env)==(term!=k)
    print("Scorpion rim:",len(current),"queries,",sum(r["status"]=="unsat" for r in current.values()),
          "conflicts,",total,"deletion witnesses")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    products=run()
    if sys.argv[1:]==["--generate"]:
        for name,text in products.items():
            (HERE/name).write_text(text)
    for name,text in products.items():
        if name!="revision.json":
            assert (HERE/name).read_text()==text
    check(products["revision.json"],products["revision.smt2"])
