"""C057. Compare directions and pricing rules. Execute with a fresh output path."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"056"))
from cases import Study
from balance import BASIC, ADD, LINK, HALF, VARS
RANK = {
    "additive":ADD, "closing":"(>= k 6)", "one_component":LINK,
    "ceiling":"(<= (+ j h) 1)", "line":"(or (= u 0) (= u j))"
}
def order(sign):
    # F at 15,16,31,31+j and D at C, 1+x, q+y. No linearity in either.
    s="+" if sign=="short" else "-"
    return dict(
        first=f"(= f1 ({s} (+ 8 e) d1))",
        second=f"(= f2 ({s} (+ 8 e u) d2))",
        third=f"(= f3 ({s} (+ 4 t) d))",
        fourth=f"(= f4 ({s} (+ 4 e) d))",
        increasing="(and (> f4 0) (> f3 f4) (> f1 f3) (> f2 f1))",
        response="(and (> d 0) (> d1 d) (> d2 d) (= (< d1 d2) (< (+ 1 x) (+ q y))) (= (= d1 d2) (= (+ 1 x) (+ q y))))")
# The response() order of d2 vs d assumes K2>C. The tested rankings below use
# q=2, forced by the six and proper tails. For controls, impose this explicitly.
def rank(out):
    vars=VARS.replace(" r","")+" d d1 d2 f1 f2 f3 f4"
    study=Study(out,vars)
    test=study.test
    base={**BASIC,**RANK}
    test("common_scope",base,"sat")
    test("q_forced",dict(base,other="(not (= q 2))"),"unsat")
    test("line_forced",dict(base,other="(not (= u 0))"),"unsat",True)
    free={k:v for k,v in base.items() if k!="line"}
    test("partial_limit",dict(free,denial="(>= u (- j e))"),"unsat",True)
    test("partial_possible",dict(free,partial="(> u 0)"),"sat")
    for sign in ("short","over"):
        model={**base,**order(sign),"count":"(= q 2)"}
        test("rank_"+sign,model,"sat" if sign=="short" else "unsat",sign=="over")
        test("rank_"+sign+"_half",dict(model,ht104=HALF),"sat" if sign=="short" else "unsat")
    short=dict(base,**order("short"),ht104=HALF)
    test("identity",dict(short,scale="(and (= d c) (= d1 (+ 1 x)) (= d2 (+ q y)))"),"sat")
    test("proportional_F",dict(short,scale="(and (= (* 15 f3) (* 16 f4)) (= (* 15 f1) (* 31 f4)) (= (* 30 f2) (* 63 f4)))"),"sat")
    test("common_tails",dict(short,same="(and (= x y) (<= x t))"),"sat")
    test("E_limit_both",dict(short,same="(and (= x y) (<= x t))",denial="(> e (/ 1 4))"),"unsat")
    test("E_over_quarter_one",dict(short,denial="(> e (/ 1 4))"),"sat")
    over=dict(base,**order("over"),count="(= q 2)",ht104=HALF)
    for release in ["ceiling","one_component","closing","goods","line","additive"]:
        reduced={k:v for k,v in over.items() if k!=release}
        test("over_release_"+release,reduced,"sat")
    test("over_no_closing_figure",dict(over,closing="(and (>= k 5) (< k 6))"),"sat")
    # A fixed correction and F proportional to OLIV are tested separately below.
    study.save()

# Project the physical equations onto a larger LINEAR region. Every real solution
# maps into it. SAT of the projection alone is never used as a physical witness.
def prices(out):
    study=Study(out,"a z e u b d d1 d2 p")
    test=study.test
    base={
        "positive slope":"(and (> a 0) (> z 0) (< z a))",
        "E":"(> e 0)",
        "increment":"(and (>= u 0) (< u 1))",
        "price":"(> b 0)",
        "first amount":"(and (>= d1 b) (< d1 (* 2 b)))",
        "proper C":"(and (> d 0) (< d b))",
        "scope":"(>= (+ d1 d2 (* 2 d)) (* 6 b))",
    }
    # D=b*K. F(O)=a*O+p. z=a*J. p=0 is tested as a separate restriction.
    for sign,op in [("short","+"),("over","-")]:
        row=dict(base,first=f"(= (+ (* 31 a) p) ({op} (+ 8 e) d1))",
                 second=f"(= (+ (* 31 a) z p) ({op} (+ 8 e u) d2))",
                 fourth=f"(= (+ (* 15 a) p) ({op} (+ 4 e) d))")
        test(sign+"_domain",row,"sat")
        model=dict(row,origin="(= p 0)")
        if sign=="short":
            test("short_intercept",dict(row,violate="(<= p (+ (- a z) u e))"),"unsat",True)
            test("short_constant",model,"unsat",True)
            test("short_without_six",dict(model,scope="(>= (+ d1 d2 (* 2 d)) (* 5 b))"),"sat")
        else:
            # Necessary consequences of C <= 1/2+E, no products of variables.
            # If b<=1/2 then 2bC<=b+E. If b>1/2 then b(1-C)>=(1/2)(1/2-E).
            cap={"low price":"(=> (<= b (/ 1 2)) (<= (* 2 d) (+ b e)))",
                 "high price":"(=> (> b (/ 1 2)) (>= (* 2 (- b d)) (- (/ 1 2) e)))"}
            test("over_free_C",model,"sat")
            test("over_constant",{**model,**cap},"unsat",True)
            test("over_increment_floor",dict(model,**cap,increment="(<= (+ u e) (/ 3 2))"),"unsat")
            test("over_without_six",dict(model,**cap,scope="(> (+ d1 d2 (* 2 d)) 0)"),"sat")
    # If E as well as J is uncertain on a.3-4, allow 0 <= E+u < 1.
    # The linear projection still excludes a proportional fit in BOTH directions.
    # This final pass retains only the conditions used by the pencil proof.
    for sign,op in [("short","+"),("over","-")]:
        c=dict(base,increment="(and (>= (+ e u) 0) (< (+ e u) 1))",
               first=f"(= (* 31 a) ({op} (+ 8 e) d1))",
               second=f"(= (+ (* 31 a) z) ({op} (+ 8 e u) d2))",
               fourth=f"(= (* 15 a) ({op} (+ 4 e) d))")
        if sign=="over":c.update(cap)
        test(sign+"_unreadable",c,"unsat",True)
    study.save()

def construct():
    # Work back from the original unprojected equations and check exact accounts.
    for mode,sign,a,p,e,u,b,c in [
        ("five",1,Q(7,20),0,Q(1,4),0,Q(4,3),Q(3,4)),
        ("free_compound",-1,Q(1,10),0,Q(1,100),Q(1,2),Q(63,25),Q(251,252)),
        ("offset",1,Q(53,200),Q(17,40),Q(1,4),0,Q(1,5),Q(3,4))]:
        j=Q(1,2)
        t=e+a
        goods=[8+e,8+e+u,4+t,4+e]
        olives=[31,31+j,16,15]
        k=[(a*o+p-m)/(sign*b) for o,m in zip(olives,goods)]
        assert k[2]==k[3]==c and 1<=k[0]<2 and 0<k[1]<3 and 0<t<1, (mode,k)
        assert (5<=sum(k)<6 if mode=="five" else sum(k)>=6), (mode,k,sum(k))
        assert all(a*o+p==g+sign*b*l for o,g,l in zip(olives,goods,k))
        print(mode, [str(v) for v in k], str(sum(k)))

if __name__=="__main__":
    target=Path(sys.argv[1])
    rank(target/"rank")
    prices(target/"prices")
    construct()
