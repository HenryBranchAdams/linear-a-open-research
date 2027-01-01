"""Independent SMT verification, alternate sign premises and rate controls."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import json

import rates
import kh
HERE=Path(__file__).resolve().parent
ITER=HERE.parents[1]
sys.path[:0]=[str(ITER/"056"),str(ITER)]
from cases import Study
from check_056_060 import replay


def sm(x):
    z=F(x)
    return f"(/ {z.numerator} {z.denominator})"


def mixture(n,sign,count):
    return "(or "+" ".join(
        f"(and (= {count} {i}) (= (+ (* {n-i} u) (* {i} v)) {sign}))"
        for i in range(n+1))+")"


BASE={
   "HT_120_74":"(= (* 74 (- 1 k l)) (+ 62 (/ 1 2) a))",
   "HT_120_60":"(= (* 60 (- 1 b)) 48)",
   "A_open":"(and (> a 0) (< (* 5 a) 2))",
   "KL_order":"(and (> l 0) (< l k) (< (* 8 k) 1))",
   "rates":"(and (> u 0) (< u v))",
   "KH_7a_10":mixture(10,"(/ 1 2)","p"),
   "KH_7a_4":mixture(4,"b","q"),
   "KH_11_SU":mixture(3,"(+ k l)","r")}


def build(folder):
    s=Study(folder,"a b k l c u v p q r h t T z")
    def test(name,ext=None,status="sat",core=False,n=None,tail=None,T=False):
        facts=BASE.copy()
        if n:
            facts["KH_7a_last"]=mixture(n,"(+ (/ 7 4) l c)","h")
            facts["continuation"]=tail or "(>= c 0)"
        if T:facts["KH_22_SU"]=mixture(7,"T","t")
        for k,y in (ext or {}).items():
            if y is None:facts.pop(k)
            else:facts[k]=y
        s.test(name,facts,status,core)
    test("admissible")
    test("excluded_rate",{"outside":"(or (<= (* 740 u) 33) (>= (* 740 v) 41))"},"unsat",True)
    test("excluded_group",{"outside":"(not (or (and (= p 0) (= q 0) (>= r 1)) "
        "(and (= p 5) (= q 2) (>= r 2))))"},"unsat")
    test("excluded_32",{"need":"(>= (* 32 v) (+ (/ 7 4) l))"},"unsat",True)
    test("excluded_41_closed",{"need":"(<= (* 41 u) (+ (/ 7 4) l))"},"unsat",True)
    for n in (18,28,38):
        test(f"candidate_{n}",status="sat" if n==38 else "unsat",n=n)
        test(f"closed_{n}",status="sat" if n==38 else "unsat",n=n,tail="(= c 0)")
        test(f"boundary_{n}",{"A_open":"(= (* 5 a) 2)"},n=n,tail="(= c 0)")
    test("nearest_reverse",{"KH_7b":mixture(14,"2","z")},"unsat")
    # Projection onto all four high counts and sharp exclusion intervals.
    closed=dict(n=38,tail="(= c 0)")
    positive=dict(n=38,tail="(> c 0)")
    test("closed_other",{"outside":"(not (and (= p 5) (= q 2) (= r 2) (<= h 12)))"},
         "unsat",**closed)
    test("positive_other",{"outside":"(>= c (/ 13 40))"},"unsat",**positive)
    test("closed_T",{"outside":"(or (<= (* 740 T) 231) (>= (* 740 T) 287))"},
         "unsat",T=True,**closed)
    test("closed_center",{"gap":f"(and (>= T {sm(F(7,20)-rates.E_MIN)}) (<= T {sm(F(7,20)+rates.E_MIN)}))"},
         "unsat",T=True,**closed)
    for sign,tag in [(1,"high"),(-1,"low")]:
        low,high=sorted(F(7,20)+sign*y for y in [rates.E_MAX,3*rates.E_MIN])
        test("closed_gap_"+tag,{"gap":f"(and (>= T {sm(low)}) (<= T {sm(high)}))"},
             "unsat",T=True,**closed)
        test("positive_gap_"+tag,{"gap":f"(and (>= T {sm(low)}) (<= T {sm(high)}))"},
             T=True,**positive)
    test("positive_center",{"center":"(= T (/ 7 20))"},T=True,**positive)
    # Without the second deduction, using only the groups of ten and
    # three, the 18 exclusion survives and 28 has a measurable cost.
    free={"HT_120_60":None}
    test("free18",free|{"needed":"(>= (* 18 v) (+ (/ 7 4) l))"},"unsat",True)
    test("free28_other",free|{"outside":"(not (and (= p 3) (= r 1)))"},"unsat",n=28)
    test("free28_small",free|{"small":"(and (>= (* 260 b) 51) (<= (* 65 b) 14))"},
         "unsat",True,n=28)
    test("free28_quarter",{"HT_120_60":"(= (* 240 (- 1 b)) 193)"},n=28,tail="(= c 0)")
    # The scaled SU witness takes all three SU at equal rates of 1/20
    # before applying factor 229/222. The seven entry does the same.
    for n in (18,28,38):
        alt={"trial_A":"(= (* 20 a) 1)","trial_L":"(= (* 20 l) 1)",
             "KH_11_SU":mixture(3,"(* (/ 222 229) (+ k l))","r"),
             "KH_22_SU":mixture(7,"(* (/ 222 229) T)","t"),
             "same_mean":"(= (* 3 T) (* 7 (+ k l)))"}
        if n<38:alt["reverse"]=mixture(14,"2","z")
        test(f"scaled_{n}",alt,n=n,tail="(= c 0)",T=True)
    # Same A624, changed subject. Separate the direct control from SU.
    local={"KH_11_SU":None,"KH_6_single":mixture(1,"(/ 1 2)","z")}
    test("single_rate",local|{"outside":"(not (and (= (* 20 u) 1) (= (* 2 v) 1)))"},
         "unsat",True)
    test("single_plus_SU",{"KH_6_single":local["KH_6_single"]},"unsat",True)
    test("single_plus_reverse",local|{"KH_7b":mixture(14,"2","r")},"unsat")
    test("single_plus_broken",local|{"KH_8":mixture(2,"(/ 1 2)","r")},"unsat",True)
    test("single_plain",local|{"KH_11_plain":mixture(4,"b","r")})
    for n,g in [(18,2),(28,1),(38,0)]:
        test(f"single_closed_{n}",local,"sat" if n==18 else "unsat",
             core=n==28,n=n,tail="(= c 0)")
        test(f"single_half_{n}",local,"sat" if n<38 else "unsat",n=n,tail="(= (* 2 c) l)")
        test(f"single_open_{n}",local,n=n,tail="(and (> c 0) (< (* 4 (+ l c)) 1))")
        test(f"single_other_{n}",local|{"outside":f"(not (= h {g}))"},"unsat",
             n=n,tail="(and (>= c 0) (< (* 4 (+ l c)) 1))")
    for num in (20,22,31,40):
        test(f"four_{num}",local|{"KH_7a_start":mixture(4,sm(F(num,20)),"r")},
             "unsat" if num==20 else "sat")
    test("four_other",local|{"KH_7a_start":mixture(4,"T","r"),
         "outside":"(and (>= T 1) (not (or (= (* 10 T) 11) (= (* 20 T) 31) (= T 2))))"},
         "unsat")
    s.save()
    return {k:v["status"] for k,v in s.answers.items()}


def verify():
    kh.verify()
    assert (HERE/"windows.tsv").read_text()==rates.ledger()
    with TemporaryDirectory() as temp:
        p=Path(temp)
        expected=build(p)
        old=json.loads((HERE/"results.json").read_text())["cases"]
        assert expected=={k:v["status"] for k,v in old.items()}
        assert {f.stem for f in (HERE/"queries").glob("*.smt2")}==set(expected)
        count=Counter()
        for k in sorted(expected):
            q=Path("queries")/(k+".smt2")
            assert (p/q).read_bytes()==(HERE/q).read_bytes()
            replay(HERE/q,p/"again.smt2",count)
        print("PASS independent rates",dict(count))


if __name__=="__main__":
    if len(sys.argv)>1:build(Path(sys.argv[1]))
    else:verify()
