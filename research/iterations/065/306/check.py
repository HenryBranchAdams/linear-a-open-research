"""Recompute sign/group controls and independent exact arithmetic in SMT-LIB."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import combinations
import sys
import json
import scan
import ending

HERE=Path(__file__).resolve().parent
ITER=HERE.parents[1]
sys.path[:0]=[str(ITER/"056"),str(ITER)]
from cases import Study
from check_056_060 import replay


def build(out):
    s=Study(out,"a b k l d x y p q")
    base={"four_plain":"(= (* 4 x) b)",
          "one_marked":"(= y (+ k l))",
          "fractions":"(and (> b 0) (<= (* 4 b) 1) (> l 0) (< l k) (< (* 8 k) 1))"}
    ht74={"marked74":"(and (> a 0) (< (* 5 a) 2) (= (* 74 (- 1 k l)) (+ 62 (/ 1 2) a)))"}
    ht60={"marked60":"(= (* 60 (- 1 b)) 48)"}
    ht=ht74|ht60
    fixed={"fixed":"(= y b)"}
    proportional={"one_unit":"(= y x)"}
    s.test("base",base|ht,"sat")
    for tag,rate in (("fixed",fixed),("proportional",proportional)):
        s.test(tag+"_unanchored",base|ht60|rate,"sat")
        s.test(tag+"_anchored",base|ht|rate,"unsat",True)
    s.test("proportional_free_B",base|ht74|proportional,"unsat",True)
    s.test("fixed_free_B",base|ht74|fixed,"sat")
    s.test("two_units",base|ht|{"both":"(= y (* 2 x))"},"unsat")
    s.test("three_units",base|ht|{"three":"(= y (* 3 x))"},"unsat")
    s.test("outside_ratio",base|ht|{"outside":"(or (<= y (* 3 x)) (>= (* 37 y) (* 115 x)))"},"unsat",True)
    for n in range(1,5):
        s.test("allow_extra_"+str(n),base|ht|{"nonnegative":f"(>= y (* {n} x))"},"sat" if n<4 else "unsat")
    # Reversal between assessment and allocation on existing bundles.
    # p,q are independently modelled event directions; no sign constrains them.
    both=base|ht|{"directions":"(and (or (= p 1) (= p (- 1))) (or (= q 1) (= q (- 1))))",
                  "example":"(and (= (* 20 a) 1) (= (* 20 l) 1))"}
    s.test("opposite",both|{"reverse":"(and (= p 1) (= q (- 1)))"},"sat")
    s.test("aligned",both|{"same":"(= p q)"},"sat")
    s.save()
    return {k:v["status"] for k,v in s.answers.items()}


def audit():
    ps=list(scan.postings())
    pairs=list(scan.paired(ps))
    assert len(ps)==51 and len(pairs)==28
    assert Counter((p[-2],p[-1]) for p in pairs)=={
        (0,0):10,(0,"unknown"):7,(1,0):4,(0,1):3,(1,1):2,(1,"unknown"):2}
    assert {(p[0],p[2],p[4]) for p in pairs if p[-2:]==(1,1)}=={
         ("KH4","KH11","A306"),("KH11","KH84","A301")}
    clean=[p for p in ps if p[6]==p[7]==0]
    assert not any(p[-2:]==(1,1) for p in scan.paired(clean))
    assert [(p[0],p[3],p[4]) for p in ps if p[2]=="A306"]==[
        ("KH4",4,"A303"),("KH6",1,"unknown"),("KH11",4,"A303"),("KH11",1,"AB041A303")]
    assert not any(p[9] for p in ps if p[2]=="A306")
    assert [(p[0],p[4]) for p in scan.controls() if p[3]=="1"]==[
        ("HT55a","AB041AB026"),("KH11","A306"),("KH84","A306?")]
    # Hold the reader's ambiguous edges fixed. Reassign exactly two
    # occurrences of the candidate sign among same-count hand-2 starts.
    for a,n,right in (("A306",4,"A303"),("A301",1,"A306")):
        pool=[p for p in ps if p[-1]=="KH Scribe 2" and p[3]==n and p[4]!="unknown"]
        assert [p[4] for p in pool if p[2]==a]==[right,right]
        choices=list(combinations(pool,2))
        distinct=[(p,q) for p,q in choices if scan.r.carrier(p[0])!=scan.r.carrier(q[0])]
        for c in (choices,distinct):
            print(a,"matches for specified and any successor",
                 sum(p[4]==q[4]==right for p,q in c),sum(p[4]==q[4] for p,q in c),len(c))
    a,b,l=F(1,20),F(1,5),F(1,20)
    k=(F(23,2)-a)/74-l
    assert 0<l<k<F(1,8) and 60*(1-b)==48
    x,y=b/4,k+l
    assert 3*x<y<F(115,37)*x
    assert F(37,115)<x/y<F(1,3)
    for rate in (x,b):
        assert 0<F(2,5)*rate<F(3,5)*rate<F(1,8)
    # As recorded numbers, all four *303-family amounts B, S, S, S
    # and their assigned labels are invariant to economic reversal.
    for sgn in (-1,1):
        delta=[sgn*z for z in (b,y,y,y)]
        assert [abs(z) for z in delta]==[b,y,y,y]


def verify():
    assert __debug__
    scan.main()
    ending.verify()
    audit()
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
        print("PASS *306",dict(count))

if __name__=="__main__":
    if len(sys.argv)>1:build(Path(sys.argv[1]))
    else:verify()
