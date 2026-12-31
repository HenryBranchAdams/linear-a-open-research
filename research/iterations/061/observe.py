"""Compare *predicted* physical distinctions rather than counting solver models."""
import argparse
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path
from proof import HERE, Study, solve, verify
from ledger import oneof

VARS = "q x y t H u K r d z"
FEATURES = ("a4_whole","a9_fraction","b6_fraction","b3_ten")
RULES = {
    "direct": "(= K (+ 6 d))",
    "independent": "(>= d 0)",
    "opening": "(and (> u 0) (= (+ u K) (+ 6 d)))",
    "reverse_full": "(and (= z 1) (= (+ d r) (+ q x y (/ 1 4))))",
    "reverse_short": "(and (= z 1) (= (+ d r) (- (+ q x y) (/ 1 2))))",
    "credit_individual": "(and (= (+ 25 H K) 30) (= d 0))",
    "ceil_each": "(and (= (+ q 5) 6) (= d 0))",
    "ceil_pairs": "(and (< 3 (+ 1 q x y)) (<= (+ 1 q x y) 4) (= d 0))",
}
BASE = {
    "count": oneof("q",range(4)),
    "first": "(and (< 0 x) (< x 1))",
    "second": "(and (< 0 y) (< y 1))",
    "third": "(and (< 0 t) (< t 1))",
    "goods": "(and (= H (+ (/ 1 4) t)) (> H 0) (< H 1))",
    "sum": "(= K (+ (/ 5 2) q x y))",
    "a9": "(and (>= d 0) (< d 1))",
    "b6": "(and (>= r 0) (< r 1))",
    "point": oneof("z",[0,1]),
}
LINKED = {"equal_tails":"(and (= x y) (= x t))", "continuation":"(= r H)",
          "HT93":"(<= H (/ 1 2))"}


def atom(code):
    q,d,r,z = code
    a = "(> d 0)" if d=="1" else "(= d 0)"
    b = "(> r 0)" if r=="1" else "(= r 0)"
    return f"(and (= q {q}) {a} {b} (= z {z}))"


def union(points):
    return "(or " + " ".join(atom(c) for c in sorted(points)) + ")"


def models(b):
    points = {}
    while True:
        tests = dict(b)
        if points:
            tests["block"] = f"(not {union(points)})"
        res = solve(VARS,tests,"QF_LRA")
        if res["status"] == "unsat":
            break
        vals = res["values"]
        code = vals["q"] + str(int(Q(vals["d"])>0)) + str(int(Q(vals["r"])>0)) + vals["z"]
        assert code not in points
        points[code] = vals
    return dict(sorted(points.items()))


def rank(support):
    results = {}
    for size in range(1,5):
        for cols in itertools.combinations(range(4),size):
            rows = {}
            for theory,options in support.items():
                for result in sorted({"".join(code[i] for i in cols) for code in options}):
                    rows.setdefault(result,[]).append(theory)
            worst = max(map(len,rows.values()))
            results[" ".join(FEATURES[i] for i in cols)] = {
                "guaranteed_removed":len(support)-worst, "survive":rows}
    return results


def run(folder=None):
    root = folder or HERE/"observations"
    s = Study(root,VARS,write=folder is not None)
    pts = root/"profiles.json"
    saved = json.loads(pts.read_text()) if folder is None else {}
    register, costs = {}, {}
    for branch,base in [("free",BASE),("linked",BASE|LINKED)]:
        s.test(branch,base,"sat")
        register[branch] = {}
        for name, expression in RULES.items():
            key = branch + "_" + name
            b = dict(base,rule=expression)
            s.pair(key,base,expression,"sat")
            points = saved[branch][name] if folder is None else models(b)
            assert points
            for code,witness in points.items():
                assert len(code)==4 and code[0] in "0123" and set(code[1:])<=set("01")
                verify(VARS,dict(b,profile=atom(code)),witness)
            s.pair(key+"_profiles",b,union(points),"sat","unsat")
            register[branch][name] = points
        costs[branch] = rank(register[branch])
    s.finish()
    for f,data in [(pts,register),(root/"ranking.json",costs)]:
        txt = json.dumps(data,indent=1)+"\n"
        if folder is not None:
            f.write_text(txt)
        else:
            assert f.read_text()==txt
    for branch in register:
        print(branch, "guaranteed eliminations", {x:costs[branch][x]["guaranteed_removed"] for x in FEATURES})
    assert set(register["linked"]["direct"])=={"3010","3011"}
    assert set(register["linked"]["reverse_full"])=={"0111"}
    assert set(register["linked"]["reverse_short"])=={"1111"}


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",type=Path)
    run(parser.parse_args().write)
