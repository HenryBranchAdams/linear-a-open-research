"""Counterreadings across the HT 93 and 102 registers. Fractions are exact."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
from tempfile import TemporaryDirectory
import json,sys
HERE=Path(__file__).resolve().parent
ITER=HERE.parents[1]
sys.path[:0]=[str(HERE.parent/"adversary"),str(ITER/"056"),str(ITER)]
import rows,forecast
from cases import Study
from check_056_060 import replay
import dots,photo

def on_disk():
    # Preserve reader positions. A tab or physical line is not inferred from newline.
    paths=rows.SRC["reader"]()
    yield "match\tface\thand\tpos\tleft\tanchor\tright"
    for k,v in paths.items():
        if not k.startswith("HT"): continue
        ts=v["tokens"]
        ns=[forecast.written([t[1]]) if t[1]!="\n" else "/" for t in ts]
        for i,n in enumerate(ns):
            nxt=ns[i+1:i+4]
            prev=ns[max(0,i-3):i]
            def emit(tag):
                return "\t".join([tag,k,v["hand_index"] or "-",str(i),
                                   " ".join(prev) or "-",n," ".join(nxt) or "-"])
            if "AB003AB009AB057" in n: yield emit("PA-SE-JA")
            if k not in rows.d:continue
            if "A100-102" in n or "VIR" in (ts[i][2] or ""):yield emit("VIR-family")
            if n.endswith("AB028") and len(n)>5: yield emit("suffix-I")
            if n=="AB040":yield emit("WI")
            if n.rstrip("?").endswith("AB006"):yield emit("NA")
            if n=="DOT" and i and prev[-1]!="/" and nxt and nxt[0]!="/":
                if (len(nxt)>1 and ts[i+2][3] in ("integer","fraction_group")
                    and all(ts[pos][3] not in ("integer","fraction_group","delimiter") for pos in (i+1,i-1))):
                    yield emit("X-dot-Y-amount")
            if k in ("HT93a","HT93b","HT102") and n!="/":yield emit("text")


def subsets(seq):
    for size in range(len(seq)+1):
        yield from combinations(seq,size)


def sumcases():
    J,E,F=Q(1,2),Q(1,4),Q(1,8)
    # H is carried symbolically or receives the test values shown.
    yield "anchor\tH\ttarget\trows_1based\tcontiguous"
    for h in (Q(1,6),Q(1,3)):
        amts=[12,43+J,5+J+h,26+J+E,20,5,6,1+J,3,2,2,20,10+F,4]
        assert sum(amts)==Q(1291,8)+h
        for key,a,ts in (("93a",amts,(65+h,165+h)),
                         ("102",[976,33,33,10,3,10,5],(1060,1070))):
            if key=="102" and h!=Q(1,6):continue
            for idx in subsets(range(len(a))):
                z=sum(a[i] for i in idx)
                if z in ts:
                    row=",".join(str(i+1) for i in idx)
                    yield f"{key}\t{h if key=='93a' else '-'}\t{z}\t{row}\t{int(idx[-1]-idx[0]+1==len(idx))}"


def history():
    # Postings following A574 up to the sign change. Closed general sensitivity
    # lets their local scale either persist or clear, retaining each marked pair.
    yield "chart\tremove_two_rows\tcarry93\tq\tclose102\tkeep_D_W\tcarry102\ttail\tcontig93\tcontig102"
    for chart,j,e,f in [("JE",Q(1,2),Q(1,4),Q(1,8)),("EJ",Q(1,4),Q(1,2),Q(3,8))]:
        a=[20,6,1+j,3]
        for skip in range(3):
            # Skip 1 can mean either of the neighboring twos.
            for c in subsets(range(4)):
                m=31+j+e+sum(a[i] for i in c)
                gap=6-4*j-e-f+2*skip
                q=1+gap/m
                assert 159+4*j+e+f-2*skip-m+m*q==165
                for target,d,w in product((1060,1070),range(2),range(2)):
                    ids=[i for i,g in enumerate([d,1,w,1]) if g]
                    b=[10,3,10,5]
                    for kept in subsets(ids):
                        p=66+sum(b[i] for i in kept)
                        u=976+sum(b[i] for i in ids)+66-p
                        t=(target-u)/q-p
                        if 0<=t<1:
                            assert u+q*(p+t)==target
                            r=lambda ks:"".join(str(i+1) for i in ks) or "-"
                            # Once the first marker is written, carry may clear
                            # before row 5 and restart at the compulsory row 6.
                            chain93=tuple(i for i in c if i)!=tuple(range(1,1+sum(i!=0 for i in c)))
                            chain102=tuple(ids[:len(kept)])==kept
                            yield "\t".join(map(str,(chart,skip,r(c),q,target,f"{d}{w}",r(kept),t,
                                                    int(not chain93),int(chain102))))


def model(folder):
    s=Study(folder,"e x y z n k h j a f")
    d={"size":"(> e (- 1))",
       "carry93":"(or (and (> e 0) (>= x 0)) (and (<= e 0) (<= x 0)))",
       "close93":"(= (+ (* 254 e) (* 8 x)) 29)"}
    b={"dots":"(or (= n 0) (= n 1) (= n 2))",
       "carry102":"(or (and (>= e 0) (>= y 0) (<= y (* 28 e))) (and (< e 0) (<= y 0)))",
       "no_tens":"(=> (and (> e 0) (= n 0)) (<= y (* 8 e)))",
       "trace":"(and (>= z 0) (< z (+ 1 e)))",
       "close102":"(= (+ (* 10 n) (* 66 e) y z) 10)"}
    def test(name,defs,status="sat",core=False):
        s.test(name,defs,status,core)
    test("HT93",d)
    test("HT93_rate_max",d|{"exact":"(= (* 254 e) 29)"})
    test("HT93_above",d|{"higher":"(> (* 254 e) 29)"},"unsat",True)
    test("HT93_nonpositive",d|{"small":"(<= e 0)"},"unsat",True)
    test("HT102",b|{"size":"(> e (- 1))"})
    test("HT102_gap",b|{"small":"(and (> e 0) (<= (* 25 e) 3))"},"unsat",True)
    test("joint",d|b,"unsat",True)
    test("joint_chart2",d|b|{"close93":"(= (+ (* 254 e) (* 8 x)) 33)",
        "verification":"(and (= x 0) (= n 0) (= y (* 8 e)) (= (* 41 z) (* 14 (+ 1 e))))"})
    test("joint_lost_ten",d|b|{"close102":"(= (+ (* 10 n) (* 66 e) y z) 20)",
         "verify":"(and (= n 1) (= x 0) (= y (* 18 e)))"})
    # k arbitrary additional positive value beyond all 93a entries.
    full={"J":"(> j 0)","other":"(and (> h 0) (> a 0) (> f 0) (< f 1))",
          "tails":"(and (< (+ j h) 1) (< (+ j a) 1))",
          "account":"(= (+ 159 (* 4 j) a f h k) (+ 165 h))"}
    test("gross",full)
    test("short",full|{"small":"(<= k 1)"},"unsat",True)
    test("chart1",full|{"valuation":"(and (= (* 2 j) 1) (= (* 4 a) 1) (= (* 8 f) 1))",
           "missing":"(= (* 8 k) 29)"})
    # Status contrast after 10. In the two readings n=1 with all
    # retained amounts counted. h=1 means dot after DI-RI-NA is ten.
    sign={"amount":"(= (+ 976 33 33 3 5 (* 10 h) (* 10 j)) 1060)",
          "ten_or_stop":"(and (or (= h 0) (= h 1)) (or (= j 0) (= j 1)))"}
    test("ten",sign)
    test("D",sign|{"D":"(= h 1)"})
    test("W",sign|{"W":"(= h 0)"})
    test("equal",sign|{"same":"(= h j)"},"unsat",True)
    # The same terminal value in reversed custodial histories. k is free
    # opening balance at the store, x is closing and y the transfer sign.
    ledger=sign|{"reversal":"(or (= y 1) (= y (- 1)))","store":"(= k 1060)",
                 "move":"(= x (+ k (* y 1060)))","other":"(and (>= x 0) (<= x 2120))"}
    for flag,direction in [("in","1"),("out","(- 1)")]:
        test("ledger_"+flag,ledger|{"direction":f"(= y {direction})","D":"(= h 0)"})
    s.save()
    return {k:v["status"] for k,v in s.answers.items()}


def check(write=False):
    assert __debug__
    for name,reader in [("matches",on_disk),("selections",sumcases),("scales",history)]:
        target=HERE/(name+".tsv")
        txt="\n".join(reader())+"\n"
        if write:target.write_text(txt)
        assert txt==target.read_text()
        vals=[row.split("\t") for row in txt.splitlines()[1:]]
        print(name,len(vals),Counter(row[0] for row in vals))
        if name=="selections":
            assert sum(int(r[-1]) for r in vals)==1
            assert sum(r[0]=="102" for r in vals)==3
        if name=="scales":
            assert not any(r[0]=="JE" and r[1]=="0" and r[4]=="1060" for r in vals)
            assert any(r[0]=="EJ" and r[1]=="0" and r[7]=="14/41" for r in vals)
    assert sum(1 for r in on_disk() if r.startswith("X-dot-Y-amount"))==53
    print("PA-SE-JA", [3,3], "single or combined", [3,6], "adjusted", Q(11,2))
    assert all(x<20 for x in (3,6,Q(11,2)))
    dots.check()
    photo.check()
    if write:model(HERE)
    with TemporaryDirectory() as tmp:
        p=Path(tmp)
        assert model(p)=={k:v["status"] for k,v in json.loads((HERE/"results.json").read_text())["cases"].items()}
        assert {f.name for f in (HERE/"queries").glob("*.smt2")}=={f.name for f in (p/"queries").glob("*.smt2")}
        count=Counter()
        for f in (p/"queries").glob("*.smt2"):
            q=HERE/"queries"/f.name
            assert q.read_bytes()==f.read_bytes()
            replay(q,p/"again.smt2",count)
        print("PASS joint alternative",dict(count))


if __name__=="__main__":
    write=sys.argv[1:]==["--write"]
    sys.argv=sys.argv[:1]
    check(write)
