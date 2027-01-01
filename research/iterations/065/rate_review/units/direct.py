"""SMT-LIB on the untransformed physical postings. Recheck algebraic SAT witnesses exactly."""
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter
import json
import sys
import plain

HERE=Path(__file__).resolve().parent
ITER=HERE.parents[2]
sys.path[:0]=[str(ITER/"056"),str(ITER)]
from cases import Study
import engine
from check_056_060 import replay

VARS="D x v a k l c s p q r h z w"
def mixture(n,y,h):
    return "(or "+" ".join(f"(and (= {h} {j}) (= (+ (* {n-j} x) (* {j} v)) {y}))"
                             for j in range(n+1))+")"

LINEAR={
    "rates":"(and (> x 0) (> v x))",
    "size":"(and (> D 0) (<= D 1))",
    "HT120":"(and (> a 0) (< (* 5 a) 2) (= (* 74 (- 1 s)) (+ 62 (/ 1 2) a)))",
    "parts":"(and (= s (+ k l)) (> l 0) (> k l) (< (* 8 k) 1))",
    "KH_7a_J":mixture(10,"(/ D 2)","p"),
    "KH_7a_B":mixture(4,"(/ D 5)","q"),
    "KH_11_SU":mixture(3,"(/ s 4)","r"),
    "KH_11_plain":mixture(4,"(/ 1 5)","w")}
REVERSE={"KH_7b_SI":mixture(14,"(* 2 k)","z")}


def run(facts,folder,name,expected):
    src="(set-logic QF_NRA)\n(set-option :timeout 30000)\n"
    src+="".join(f"(declare-const {z} Real)\n" for z in VARS.split())
    src+="".join(f"; {tag}\n(assert {clause})\n" for tag,clause in facts.items())
    src+="(check-sat)\n"
    (folder/(name+".smt2")).write_text(src)
    lib=engine.lib
    cfg=lib.Z3_mk_config()
    ctx=lib.Z3_mk_context(cfg)
    lib.Z3_del_config(cfg)
    try:result=lib.Z3_eval_smtlib2_string(ctx,src.encode()).decode().strip()
    finally:lib.Z3_del_context(ctx)
    assert result==expected,(name,result,expected)
    return result


def linear(folder):
    t=Study(folder,VARS)
    def query(name,extra,status="unsat",core=False):
        t.test(name,LINEAR|extra,status,core)
    query("base",{},"sat")
    query("reverse",REVERSE,"sat")
    query("unit_cap",{"quarter":"(<= (* 4 D) 1)"},core=True)
    query("third",{"third":"(= (* 3 D) 1)"},core=True)
    query("single",{"KH_6":mixture(1,"(/ D 2)","z")},core=True)
    query("SU_all_low",{"outside":"(not (= r 0))"},core=True)
    query("extra_highs",REVERSE|{"outside":"(>= (* 2 z) w)"})
    query("D_bands",{"outside":"(not (or (= (* 3 D) (* 5 s)) (= (* 6 D) (+ 3 (* 5 s))) "
          "(= (* 9 D) (+ 6 (* 5 s))) (= D 1)))"})
    query("seven_low",{"KH22":mixture(7,"(/ c 4)","z"),"outside":"(<= (* 20 c) 7)"})
    query("seven_same_mean",{"KH22":mixture(7,"(/ c 4)","z"),"prediction":"(= (* 3 c) (* 7 s))"},"sat")
    t.save()
    return {k:v["status"] for k,v in t.answers.items()}


def encode(n,mode,reverse=True):
    return LINEAR|(REVERSE if reverse else {})|{
        "KH_7a_last":mixture(n,"(* D (+ (/ 7 4) l c))","h"),
        "tail":{"closed":"(= c 0)","proper":"(and (> c 0) (< (* 4 (+ l c)) 1))"}[mode]}


def roots():
    # (n,q,w,z,h), coefficients of the primitive polynomial in s.
    return {
      plain.Mix(18,0,4,1,6):(275,675,108),
      plain.Mix(28,0,3,1,2):(425,405,72),
      plain.Mix(28,2,4,0,21):(125,390,63)}


def cover(n):
    out=[]
    for m,(a,b,c) in roots().items():
        if m.n!=n:continue
        out.append(f"(and (= p {5*m.q//2}) (= q {m.q}) (= r 0) (= w {m.w}) "
                   f"(= z {m.z}) (= h {m.h}) (= (+ (* {a} s s) (* {b} s)) {c}))")
    return "(or "+" ".join(out)+")" if out else None


def nonlinear(folder,records):
    folder.mkdir(exist_ok=True)
    answers={}
    for mode in ("closed","proper"):
        for n in plain.SIZES:
            fm=encode(n,mode)
            label=f"{mode}_{n}"
            actual=[r for r in records if r[0]==mode and r[2]==1 and r[3]==n]
            expected="sat" if actual else "unsat"
            answers[label]=run(fm,folder,label,expected)
            if mode=="closed":
                if n!=38:
                    answers[label+"_other"]=run(fm|{"outside":"(not "+cover(n)+")"},
                                                  folder,label+"_other","unsat")
                fixed="unsat"
            else:fixed="sat"
            answers[label+"_fixed"]=run(fm|{"A_trial":"(= (* 20 a) 1)"},folder,label+"_fixed",fixed)
            assert any(t[1] for t in actual)==(fixed=="sat")
    hits=set()
    for mode,fixed,rev,n,q,w,z,h,s,d,a,k,l,c,x,v,_ in records:
        vals=dict(zip(VARS.split(),(d,x,v,a,k,l,c,s,5*q//2,q,0,h,z,w)))
        fm=encode(n,"proper" if mode=="proper" else "closed",bool(rev))
        if mode=="positive":fm["tail"]="(> c 0)"
        if fixed:fm["A_trial"]="(= (* 20 a) 1)"
        if rev and mode=="closed":
            m=plain.Mix(n,q,w,z,h)
            hits.add(m)
            assert isinstance(s,plain.Quad)
            fm["covered"]=cover(n)
        for tag,expr in fm.items():
            assert engine.ev(engine.read(expr),vals) is True,(mode,n,tag)
    assert hits==set(roots())
    (folder/"status.json").write_text(json.dumps(answers,indent=2)+"\n")
    print("NRA",Counter(answers.values()))
    return answers


def build(folder):
    folder.mkdir(exist_ok=True)
    l=linear(folder)
    counts,records=plain.tally()
    (folder/'plain.tsv').write_text(plain.render(records))
    n=nonlinear(folder/"nra",records)
    return l,n


def verify():
    with TemporaryDirectory() as temp:
        p=Path(temp)
        l,n=build(p)
        assert l=={k:v["status"] for k,v in json.loads((HERE/"results.json").read_text())["cases"].items()}
        assert n==json.loads((HERE/"nra/status.json").read_text())
        assert (p/'plain.tsv').read_bytes()==(HERE/'plain.tsv').read_bytes()
        count=Counter()
        for group in ("queries","nra"):
            files=set((p/group).glob("*.smt2"))
            assert {f.name for f in files}=={f.name for f in (HERE/group).glob("*.smt2")}
            for f in files:
                q=HERE/group/f.name
                assert q.read_bytes()==f.read_bytes()
                if group=="queries":replay(q,p/"again.smt2",count)
        print("PASS units",dict(count))

if __name__=="__main__":
    if len(sys.argv)>1:build(Path(sys.argv[1]))
    else:verify()
