"""C065. HT 93 and HT 102. No cross-tablet equations inferred from a good fit."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import csv
import io
import json
import runpy
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]/"061"))
from proof import Study  # noqa: E402

# Ledger in the order of GORILA I pp. 147 and 169. The .4 ten variant
# is separate. H appears once on each side. Use a single free JE first.
A = [
    (5,12,"","PA3-NI-NA · AB120-PA3 · A515"),
    (10,43,"J","DI-RI-NA · A502"),
    (14,5,"JH","KI-DI-NI"),
    (20,26,"W","A-SE · I A574"),
    (24,20,"","SA-RA2"),
    (29,5,"","QA-QA-RU · I A574"),
    (32,6,"","A100-102 I"),
    (35,1,"J","DE-JU-KU"),
    (40,3,"","O-TI-?"),
    (44,2,"","DA-RI-DA A406"),
    (47,2,"","A343"),
    (52,20,"","PA3-NI-NA[ ]PA-SE-JA"),
    (55,10,"F","A100-102"),
    (59,4,"","]KA"),
]
B = [(4,976,"","SA-RA2 AB120"),(8,33,"p","PA3-NI A574"),
     (12,33,"","]A100-102 A574"),(15,10,"","DI-RI-NA"),
     (18,3,"","MA-ZU"),(21,10,"","WI"),(24,5,"","I-KA")]
GAP="𐝫"
RAW = {"HT93a":{"J":"𐝆","JH":"𐝆𐝅","W":"𐝕","F":"𐝄"}}
CHART = [(12,6,3),(6,12,9)]  # J,E,F /24. Illustrations, not values inferred here.
M1 = {3,5}
M2 = {1,2}
def ledger():
    docs=runpy.run_path(str(HERE.parents[1]/"061/corpus.py"))["reader"]()
    out = {}
    for key,rows in (("HT93a",A),("HT102",B)):
        t=docs[key]["tokens"]
        assert "Scribe 5" in docs[key]["hand_index"]
        for i,n,s,name in rows:
            assert t[i][2]==str(n) and t[i][0]==i
            if s and s!="p":
                assert t[i+1][1].strip(GAP)==RAW[key][s]
        assert sum(n for _,n,*_ in rows)==(159 if key=="HT93a" else 1070)
        out[key]=rows
    t=docs["HT93b"]["tokens"]
    assert t[0][2]=="165" and t[1][1]=="𐝅" and t[3][1]=="𐘸𐘁"+GAP
    assert docs["HT102"]["tokens"][27][2]=="1060"
    # Retain punctuation, outer gaps and one field on both sides. Suppress
    # confidential forms even in scans. A window is not a segmentation.
    relevant=[]
    for key,d in docs.items():
        if d["genre"]!="Tablet" or key in ("KH79","KH105"):
            continue
        s=[(i,x) for i,x,*_ in d["tokens"] if x!="\n"]
        for j,(i,x) in enumerate(s):
            if "𐛭" in x or x.strip(GAP) in {"𐘚","𐘆𐘭𐘅","𐙇𐘚","𐚿","𐚴"}:
                relevant.append(dict(face=key,slot=i,sign=x,context=[a for _,a in s[max(0,j-2):j+4]],
                                     hand=d["hand_index"],source=d["source"]))
    assert [(a["face"],a["slot"]) for a in relevant if a["sign"]=="𐘚𐛭"]==[
        ("HT93a",19),("HT93a",28),("HT120",13)]
    assert Counter(a["face"] for a in relevant if a["sign"]=="𐘆𐘭𐘅")=={"HT93a":1,"HT102":1}
    out["windows"]=relevant
    return out


def idx(mask,size):
    return [i for i in range(size) if (1<<i)&mask]


def runs(xx):
    return sum(x-1 not in xx for x in xx)


def tab(rows):
    f=io.StringIO()
    w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter="\t",lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return f.getvalue()


def masks():
    # A point sum at 24ths is a diagnostic only. Existence tests use
    # strict intervals and retain H on the right even when .2-3 drops.
    exact=[]
    counts=Counter()
    for mask in range(1<<14):
        xx=idx(mask,14)
        n=sum(A[i][1] for i in xx)
        a=sum(A[i][2].count("J") for i in xx)
        b=int(3 in xx)
        c=int(12 in xx)
        h=int(2 not in xx)
        # For independent proper J, W, F, H, S - H lies in
        # (n-h,n+a+b+c) if variable, or exactly n otherwise.
        kind="empty" if not xx else "full" if len(xx)==14 else (
            "initial" if runs(xx)==1 and 0 in xx else
            "terminal" if runs(xx)==1 and 13 in xx else
            "middle" if runs(xx)==1 else
            "wrap" if runs(xx)==2 and {0,13}<=set(xx) else "separated")
        for T in (65,165):
            variable=a+b+c+h>0
            possible=n-h<T<n+a+b+c if variable else n==T
            if not possible:
                continue
            counts[T,"free",kind]+=1
            for t,(j,e,f) in enumerate(CHART):
                # Quantify H, and separately report a conventional H=1/6.
                gap=24*(n-T)+a*j+b*(j+e)+c*f
                if (0<gap<24 if h else gap==0):
                    counts[T,str(t),kind]+=1
                    exact.append(dict(goal=T,chart=t,kind=kind,mask=format(mask,"014b")[::-1],
                                      row_numbers=",".join(str(i+1) for i in xx),H=str(F(gap,24)) if h else "any",
                                      H_sixth=int(gap==4*h),bothI=int(M1<=set(xx))))
    assert all(c[0]!=165 for c in counts)
    print("HT93",sorted(counts.items()))
    return exact


def second():
    # For each interpretation of the dots, each subset of the four
    # subsequent amounts can use the marked unit. p >= 0 follows first 33.
    rows=[]
    for da,wi in product((0,1),repeat=2):
        val=[10*da,3,10*wi,5]
        for mask in range(16):
            selected=idx(mask,4)
            if any(not val[j] for j in selected):
                continue
            m=66+sum(val[j] for j in selected)
            u=1042+sum(val)-m
            for T in (1060,1070):
                for j,e,f in CHART:
                    req=F(37*24-3*j-f,31*24+j+e)
                    max_r=F(T-u,m)
                    p=(T-u)/req-m
                    assert u+req*(m+p)==T
                    rows.append(dict(tens=str(da)+str(wi),goal=T,mixed=format(mask,"04b")[::-1],
                                     ordinary=u,marked=m,ratio_93=str(req),max_ratio_102=str(max_r),
                                     exact_p=str(p),proper=int(0<=p<1),point=int(p==0),
                                     extra_total=str(u+req*m-T)))
    print("HT102 exact transfer, unrestricted p>=0",Counter(
        (z["tens"],z["goal"],z["ratio_93"]) for z in rows if F(z["exact_p"])>=0))
    print("HT102 proper p",Counter((z["tens"],z["goal"],z["ratio_93"]) for z in rows if z["proper"]))
    assert len(rows)==144
    return rows


def proofs(save):
    # J F H W in native notation, z=rW measured in unmarked units,
    # p first 33 continuation expressed in the units of the total.
    # a and b are optional losses on HT 93 and the HT 102 total.
    # d ... variation in the 10 interpretations. g covers one possible
    # additional rescaling of otherwise unclassified amounts.
    sim = Study(HERE/"tests", "r J F H z a b p g w", write=save)
    core={
        "positive_rate":"(> r 0)",
        "proper_J":"(and (> J 0) (< J 1))",
        "proper_F":"(and (> F 0) (< F 1))",
        "proper_H":"(and (> H 0) (< H 1))",
        "scaled_proper_JE":"(and (> z 0) (< z r))",
    }
    def eq(target=165,ia=31,rest=128):
        return f"(= (+ {rest} (* 3 J) F (* {ia} r) z a g) {target})"
    assert sum(n for i,(_,n,*_) in enumerate(A) if i in M1)==31
    assert sum(n for i,(_,n,*_) in enumerate(B) if i in M2)==66
    base={**core,"A574_only":"(= g 0)","all_visible":"(= a 0)","high_aggregate":eq()}
    sim.test("closed",base,"sat")
    sim.pair("strong",base,"(> (* 32 r) 33)","sat","unsat")
    sim.pair("weak",base,"(> r 1)","sat","unsat")
    sim.pair("open_strong",base,"(> (* 8 r) 9)","sat","sat")
    for j,(ia,rest) in enumerate(((31,128),(21,128),(31,118))):
        lost={**core,"simple":"(= g 0)","nonnegative":"(>= a 0)","target":eq(ia=ia,rest=rest)}
        sim.test(f"loss_{j}",lost,"sat")
        sim.pair(f"loss_{j}_rate",lost,"(> r 1)","sat","sat")
        sim.pair(f"loss_{j}_bound",{**lost,"no_larger":"(<= r 1)"},f"(> a {1+10*(j>0)})","sat","unsat")
    # In the flexible assignment every positive retained term contributes
    # at most max(1,r) times its face value. This covers omissions and
    # signed reversals. H need not cancel. The looser envelope cannot
    # itself certify existence, so use concrete choices for counterexamples.
    # Use both ends for H separately. If 0 < r <= 1 all coefficients
    # are at most 1. If 1 < r, use a strict upper envelope on extra g
    # over the common-unit sum, including H if allowed to scale.
    envelope={**core,"W":"(and (> w 0) (< w 1))",
              "full_A":"(<= (+ 165 H) (+ 159 (* 3 J) F w H g))",
              "extra_bound":"(or (and (<= r 1) (<= g 0)) (and (> r 1) (<= g (* 164 (- r 1)))))"}
    broad={**envelope,"extra_bound":"(or (and (<= r 1) (<= g 0)) (and (> r 1) (<= g (* 165 (- r 1)))))"}
    sim.test("envelope_base",envelope,"sat")
    sim.pair("envelope",envelope,"(> (* 164 r) 165)","sat","unsat")
    sim.test("envelope_any_base",broad,"sat")
    sim.pair("envelope_any",broad,"(> (* 165 r) 166)","sat","unsat")
    # A concrete reassignment of 43 J, 20, 20, 10 F, 4 and 3.
    # The reading of 43 J as possibly marked is only a sensitivity
    # example. Its actual item is A502. No row is split by the change.
    reassigned={1,4,11,12,13,8}
    assert sum(A[i][1] for i in reassigned)==100
    assert {A[i][2] for i in reassigned}=={"J","F",""}
    reclass={**core,"all_visible":"(= a 0)","high_aggregate":eq()}
    reclass.update(nom_j="(= (* 2 J) 1)",nom_f="(= (* 8 F) 1)",
                   nom_W="(= (* 4 z) (* 3 r))",reclass_others="(= (* 8 g) (* 805 (- r 1)))")
    sim.test("reassigned",reclass,"sat")
    sim.pair("reassigned_strong",reclass,"(> (* 32 r) 33)","unsat","sat")
    for i,(j,e,f) in enumerate(CHART):
        nom={**core,"nom_J":f"(= (* 24 J) {j})","nom_F":f"(= (* 24 F) {f})",
             "nom_W":f"(= (* 24 z) (* {j+e} r))","plain":"(= g 0)"}
        exact=F(37*24-3*j-f,31*24+j+e)
        obs={**nom,"visible":"(= a 0)","high":eq()}
        sim.test(f"chart{i}",obs,"sat")
        sim.pair(f"unique{i}",obs,f"(= (* {exact.denominator} r) {exact.numerator})","sat","unsat")
        # Post KI-RO as the entire difference, in either orientation.
        for high in (165,65):
            for mode,(ia,sgn) in enumerate([(31,1),(0,0),(-31,-1)]):
                amount=F(high-128-ia)-F(3*j+f+sgn*(j+e),24)
                tail=["z","0","(- z)"][mode]
                num=str(ia) if ia>=0 else f"(- {-ia})"
                rhs=f"(= (+ 128 (* 3 J) F {num} {tail} a) {high})"
                query={**nom,"same_unit":"(= r 1)","net":rhs}
                label=f"chart{i}_{high}_{mode}"
                sim.test(label,query,"sat")
                yes,no=("sat","unsat") if amount>0 else ("unsat","sat")
                sim.pair(label+"_kiro_positive",query,"(> a 0)",yes,no)
                sim.pair(label+"_kiro_exact",query,f"(= (* {amount.denominator} a) {literal(amount.numerator)})",
                         "sat","unsat")
                assert amount.denominator>1
    # At 976, two 33s and d optional tens, the four final amounts
    # total t=8+10d. For a given rate, minimum total is achieved by
    # converting all t if r<1, none if r>=1. Extra p can be arbitrary.
    # This is necessary and sufficient for uncapped loss.
    for d in range(3):
        t=8+10*d
        low=(f"(or (and (>= r 1) (= (+ {976+t} (* 66 r) p) (+ 1060 b))) "
             f"(and (< r 1) (= (+ 976 (* {66+t} r) p) (+ 1060 b))))")
        for b in (0,10):
            obs={"rate":"(> r 0)","p_nonnegative":"(>= p 0)",
                 "total":f"(= b {b})","best_case":low}
            label=f"d{d}_b{b}"
            sim.test(label,obs,"sat")
            unity=1042+t
            sim.pair(label+"_rate",obs,"(> r 1)","sat" if unity<1060+b else "unsat","sat")
            sim.pair(label+"_unity",obs,"(= r 1)","sat" if unity<=1060+b else "unsat","sat")
            max_r=F(1060+b-976-t,66) if unity<=1060+b else F(84+b,66+t)
            yes="sat" if max_r>F(33,32) else "unsat"
            sim.test(label+"_common",{**base,**obs},yes)
            # Below 33/32 is not required to prove inconsistency in the
            # crucial two-ten case. Use even the looser bound.
            sim.test(label+"_all_reassigned_relaxation",{**broad,**obs},
                     "sat" if max_r>F(166,165) else "unsat")
    unrestricted={"two_tens":"(= (+ 1004 (* 66 r) p) (+ 1060 b))","tail":"(>= p 0)"}
    sim.test("padded",{**base,**unrestricted},"sat")
    sim.pair("padded_lower",{**base,**unrestricted},"(> (* 16 b) 193)","sat","unsat")
    # Free H, simultaneous proper W and J+H, assigning every other
    # posting to the ordinary measure. Closure at equal units fails
    # in the putative high branch even when W=J+E could exceed one.
    addons={k:v for k,v in core.items() if k!="scaled_proper_JE"}
    addons.update(unit="(= r 1)",additive="(and (> w 0) (< w 1) (= z (+ J w)))",
                  no_loss="(= a 0)",common="(= g 0)")
    sim.test("additive_base",addons,"sat")
    sim.pair("additive",addons,eq(),"unsat","sat")
    sim.finish()


def literal(n):
    return str(n) if n>=0 else f"(- {-n})"


def main():
    assert __debug__ and sys.argv[1:] in ([],["--save"])
    save=len(sys.argv)>1
    obs=ledger()
    a,b=masks(),second()
    assert len(a)==177 and sum(x["H_sixth"] for x in a)==20
    assert sum(x["proper"] for x in b)==17 and not any(x["point"] for x in b)
    for name,txt in (("windows.json",json.dumps(obs,indent=1,ensure_ascii=False)+"\n"),
                     ("low.tsv",tab(a)),("rates.tsv",tab(b))):
        path=HERE/name
        if save:
            path.write_text(txt)
        else:
            assert path.read_text()==txt
    proofs(save)


if __name__=="__main__":
    main()
