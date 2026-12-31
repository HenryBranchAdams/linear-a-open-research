"""Rebuild C056. Example: python3 -B balance.py /tmp/c056"""
from cases import Study, Path, sys
from fractions import Fraction as Q

VARS = "j e c x y q u t m h k r"
BASIC = {
    "J": "(and (> j 0) (< j 1))",
    "E": "(and (> e 0) (< e 1))",
    "C": "(and (> c 0) (< c 1))",
    "first tail": "(and (> x 0) (< x 1))",
    "second tail": "(and (> y 0) (< y 1))",
    "third goods tail": "(and (> t 0) (< t 1))",
    "H": "(and (> h 0) (< h 1))",
    "continuation": "(>= m 0)",
    "extra after E": "(>= u 0)",
    "count": "(or (= q 0) (= q 1) (= q 2))",
    "goods": "(= (+ 24 (* 3 e) u t m) (+ 25 h))",
    "visible": "(= k (+ 1 x q y (* 2 c)))",
}
ADD = "(= c (+ j e))"
HALF = "(= (+ 45 j 20 j 29) 95)"
LINK = "(or (<= x t) (<= y t))"
LOW = "(<= q 1)"
COHERENT = f"(or {LOW} {LINK})"
RATIO = "(= r 0)"
DEF = "(= r (- (* 4 (+ 25 h)) (+ 93 j k)))"
BASE = dict(BASIC, additive=ADD, ht104=HALF, residual=DEF)
RULES = dict(low=LOW, shared=LINK, both="(and (= x y) (<= x t))",
             two_A="(and (= q 2) (= y t))",
             two_X="(and (= q 2) (= x y) (<= x t))",
             split="(and (= q 2) (= x y) (< t x))")
def independent():
    # Explicit sequences approach the open bounds. No solver values used.
    for n in [100, 1000, 10000]:
        d=Q(1,n)
        j=Q(1,2)
        for q,e,h,t,x,y,limit in [
            (2,d,d,1-2*d,1-2*d,1-2*d,Q(1,2)),
            (1,Q(1,3),d,d,1-d,1-d,Q(5,6))]:
            assert 3*e+t==1+h and j+e<1
            r=4*(25+h)-(93+j+1+x+q+y+2*(j+e))
            assert r==limit+6*d
        # Limiting rescue when E alone is counted. h approaches 1/20 from below.
        h=Q(1,20)-d
        t=2*d
        e=(1+h-t)/3
        x=y=1-d
        assert 93+j+3+x+y+2*(j+e)==4*(25+h) and j+e<1
        # Approach the forced x lower bound and t upper bound separately.
        for t,y in [(d,1-d),(Q(1,4)-8*d,1-d)]:
            h=d
            e=(1+h-t)/3
            x=Q(5,2)+4*h-2*e-y
            assert 0<e<Q(1,2) and Q(5,6)<x<1 and Q(5,6)<y<1
            assert 93+j+3+x+y+2*(j+e)==4*(25+h)

def main(out):
    independent()
    study=Study(out,VARS)
    test=study.test
    test("domain",BASE,"sat")
    for name,rule in RULES.items():
        for mode,after in [("E","0"),("EJ","j")]:
            c=dict(BASE,reading=rule,after=f"(= u {after})")
            test(name+"_"+mode+"_base",c,"sat")
            test(name+"_"+mode+"_exact",dict(c,exact=RATIO),
                 "sat" if name=="split" and mode=="E" else "unsat")
    for name,rule,bound in [("envelope",COHERENT,"(/ 1 2)"),("small_count",LOW,"(/ 5 6)"),
                            ("one_shared",LINK,"(+ (/ 1 2) e (* 3 h) u m)")]:
        c=dict(BASE,reading=rule)
        test(name+"_bound",dict(c,violate=f"(<= r {bound})"),"unsat",True)
        test(name+"_near",dict(c,near=f"(< r (+ {bound} (/ 1 10000)))"),"sat")
    exact=dict(BASE,exact=RATIO)
    test("unlinked_rescue",exact,"sat")
    restrictions={"q_two":"(= q 2)", "tiny_H":"(< h (/ 1 20))",
                  "large_tails":"(and (> x (/ 5 6)) (> y (/ 5 6)))",
                  "small_goods":"(< (+ t m u) (/ 1 4))",
                  "large_E":"(> e (+ (/ 1 4) (* 2 h)))",
                  "large_gap":"(and (> (- x t) (/ 3 4)) (> (- y t) (/ 3 4)))",
                  "beyond_six":"(and (> k (/ 13 2)) (< k (/ 67 10)))"}
    for name,condition in restrictions.items():
        test("forced_"+name,dict(exact,denial=f"(not {condition})"),"unsat",name in ("tiny_H","large_gap"))
    for name,cond in {"H":"(> h 0.04999)","t":"(> t 0.24999)","x":"(< x 0.83334)",
                      "E":"(< e 0.25001)","gap":"(< (- x t) 0.75001)"}.items():
        test("sharp_"+name,dict(exact,near=cond),"sat")
    # Removing each critical premise may permit the equality.
    narrow=dict(exact,reading=COHERENT)
    for prem in ["ht104","goods","additive","reading","count"]:
        c={k:v for k,v in narrow.items() if k!=prem}
        if prem=="count": c.update(reading=LINK,count="(= q 3)")
        test("release_"+prem,c,"sat")
    for mode,cond in {"H_floor":"(>= h (/ 1 20))","C_proper":"(<= c (/ 3 4))",
                      "JA_on_HT120":"(<= (+ j y) 1)"}.items():
        test(mode,dict(exact,control=cond),"unsat")
    # C may be independent of J+E. H floor weakens to 1/8 without additivity.
    atom={k:v for k,v in exact.items() if k!="additive"}
    test("atomic_shared",dict(atom,reading=LINK),"sat")
    test("atomic_necessary",dict(atom,denial="(or (>= h (/ 1 8)) (<= c (/ 3 4)) (<= x (/ 1 2)) (<= y (/ 1 2)))"),"unsat",True)
    test("hidden_half_insufficient",dict(BASE,reading=COHERENT,missing="(and (>= r 0) (<= r (/ 1 2)))"),"unsat")
    test("hidden_near_half",dict(BASE,reading=COHERENT,missing="(and (> r 0) (< r 0.5001))"),"sat")
    test("terminal_only",dict(BASE,reading=COHERENT,terminal="(and (>= (+ k r) 6) (< (+ k r) 7))"),"sat")
    # V qualifies both E and J across the break. Allow ANY nonnegative second tail,
    # even zero. Variable u is the difference from E and can now be negative.
    weak=dict(BASE,**{"extra after E":"(>= (+ e u) 0)","ht104":"(<= j (/ 1 2))",
                      "additive":"(<= c (+ j e))","reading":COHERENT})
    test("both_signs_uncertain",weak,"sat")
    test("both_signs_bound",dict(weak,violate="(<= r (/ 1 2))"),"unsat",True)
    test("both_signs_low_limit",dict(weak,reading=LOW,near="(< r 0.50001)",empty="(= (+ e u) 0)"),"sat")
    test("q3_copied_X",dict(exact,count="(= q 3)",same="(and (= x y) (= y t))",missing_J="(= u 0)"),"sat")
    test("q3_copied_EJ",dict(exact,count="(= q 3)",same=LINK,with_J="(= u j)"),"unsat",True)
    test("q3_no_link_EJ",dict(exact,count="(= q 3)",with_J="(= u j)"),"sat")
    # Widen C, with two possible breaks in HT 104 transfer. The broad result is
    # conditional on the upper bound for C, even when the second tail is open.
    released=dict(weak,additive="(> c (+ j e))",exact=RATIO)
    test("both_signs_free_compound",released,"sat")
    study.save()

if __name__=="__main__":
    main(Path(sys.argv[1]))
