"""Non-tablet A307 and AB51. Rebuild discovery counts and challenge the object models."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import sys
import screen as q

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]/"063/physical/copy"))
from formal import Archive, engine, finite  # noqa: E402


def missing():
    rows = [["id","object","support","basic_or_compound","gap","empty","tokens"]]
    compounds = {}
    contacts = []
    for k,(s,ws) in sorted(q.material().items()):
        if s not in q.ADMIN:
            continue
        w = "".join(ws)
        for c in w:
            if q.q.total_signs(c) and not q.q.basic(c):
                compounds.setdefault(q.label(c),set()).add(q.obj(k))
        labels = [q.label(c) for c in w]
        if set(labels) & {"A624","A629","AB188"}:
            contacts.append(k)
        sig = q.q.total_signs(w)
        if q.q.GAP in w or sig == 0:
            rows.append([k,q.obj(k),s,sig,int(q.q.GAP in w),int(not w)," ".join(map(q.code,ws)) or "-"])
    assert len(rows)==29
    assert sum(r[4] for r in rows[1:])==20
    assert sum(r[5] for r in rows[1:])==2
    assert set(contacts)=={"HTWa1020","HTWa1021","HTWa1021bis","HTWb229","HTWc3009",
                           "HTWc3013","HTWc3016","HTWc3017","HTWc<3018>","HTWeWc3020"}
    print("Administrative gaps or no A-code",len(rows)-1,"compounds",len(compounds))
    return {"missing.tsv":q.write(rows),
            "compound.tsv":q.write([["code","distinct","records"]]+[
                [s,len(v),",".join(sorted(v))] for s,v in sorted(compounds.items())])}


def seals(a):
    # These rival records substitute for one another. They are never counted together.
    # Front codes 1=188-51, 2=77-81-03, 3=16-81-27 + 07-306.
    # Back codes 1=629 624, 2=624 629, 3=other (no identity claim).
    # Type numbers per Levi in GORILA II xxviii and Perna 1994, table 2.
    facts = {
        "W1021":(1,3,107,None),
        "W3020":(1,1,15,1),
        "W3016":(2,1,112,2),
        "W3017":(3,2,112,1),
        "W3017_tbl":(3,2,112,4),   # rival value in Montecchi 2019 p. 304
        "W3017_levi":(3,2,112,5),  # C062 and Levi per Perna
    }
    for claim,records,x,y in [
        ("front_matrix",["W1021","W3020"],0,2),
        ("matrix_front",["W3016","W3017"],2,0),
        ("back_matrix",["W3020","W3016"],1,2),
        ("matrix_order",["W3016","W3017"],2,1),
        ("back_count",["W3020","W3016"],1,3),
        ("matrix_count",["W3016","W3017"],2,3),
        ("matrix_count_table",["W3016","W3017_tbl"],2,3),
        ("matrix_count_levi",["W3016","W3017_levi"],2,3),
        ("front_back",["W1021","W3020"],0,1),
    ]:
        terms, values = {}, []
        for k, (p,r) in zip(records,[("x","y"),("z","w")],strict=True):
            v = facts[k]
            terms[k+"_in"] = f"(= {p} {v[x]})"
            terms[k+"_out"] = f"(= {r} {v[y]})"
            values.extend((v[x],v[y]))
        variables = ["x","y","z","w"]
        left, right, left2, right2 = values
        result = left!=left2 or right==right2
        assert not result
        a.check(claim+"_base",variables,terms,[tuple(values)])
        rule = "(=> (= x z) (= y w))"
        a.check(claim+"_function",variables,terms|{"one_to_one_way":rule},[])
        a.check(claim+"_violation",variables,terms|{"counter":f"(not {rule})"},[tuple(values)])
    # Same face label, unlike seals. Two owners can coincide or differ.
    vars = ["m1","m2","owner1","owner2"]
    base = {"W1021":"(= m1 107)","W3020":"(= m2 15)",
            "people":"(and (= owner1 1) (or (= owner2 1) (= owner2 2)))"}
    models = [(107,15,1,x) for x in (1,2)]
    a.check("owners",vars,base,models)
    a.check("same_owner",vars,base|{"same_person":"(= owner1 owner2)"},models[:1])
    a.check("different_owner",vars,base|{"other_person":"(not (= owner1 owner2))"},models[1:])
    a.check("one_seal_owner",vars,base|{"same_person":"(= owner1 owner2)",
            "one_matrix_each":"(=> (= owner1 owner2) (= m1 m2))"},[])
    # ZA Wc 2. Distinguish physical strokes, editorial choices and a register rule.
    variables = ["stamps","rows","copies","reads_two","erase73"]
    base = {"Perna_stamps":"(= stamps 2)","GORILA_lines":"(= rows 2)",
            "layout":"(= copies 1)","editorial_alternatives":finite("reads_two",[0,1]),
            "parses":"(= erase73 (- 1 reads_two))"}
    models = [(2,2,1,v,1-v) for v in (0,1)]
    a.check("zakros",variables,base,models)
    for key,term,ok in [
        ("copy_each_line","(= copies rows)",[]),
        ("copy_each_stamp","(= copies stamps)",[]),
        ("one_posting","(not (= copies stamps))",models),
        ("two_strokes","(= reads_two 1)",models[1:]),
        ("erasure","(= erase73 1)",models[:1])]:
        a.check("zakros_"+key,variables,base|{key:term},ok)


def exact(v):
    return f"(/ {v.numerator} {v.denominator})"


def optimum(items):
    # q_i*u in C_i*(1 +/- e) iff max(C_i/q_i)*(1-e) <= min(C_i/q_i)*(1+e).
    vals=[F(c,n) for k,c,n in items]
    lo,hi=min(vals),max(vals)
    eps=(hi-lo)/(hi+lo)
    u=lo*(1+eps)
    assert u==hi*(1-eps)
    assert all(abs(n*u-c)<=c*eps for k,c,n in items)
    return eps,u


def certify(a,title,items):
    # At min e there is exactly one rational model. Leave u and e real-valued.
    terms={"error":"(and (>= e 0) (<= e 1))","positive":"(> u 0)"}
    for k,c,n in items:
        terms[k+"_low"]=f"(>= (* {n} u) (* {c} (- 1 e)))"
        terms[k+"_high"]=f"(<= (* {n} u) (* {c} (+ 1 e)))"
    e,u=optimum(items)
    for how,bound,rows in [
            ("attain",f"(= e {exact(e)})",[(u,e)]),
            ("better",f"(< e {exact(e)})",[]),
            ("exact","(= e 0)",[(u,e)] if e==0 else []),
            ("block",f"(and (= e {exact(e)}) (not (= u {exact(u)})))",[])]:
        a.check(title+"_"+how,["u","e"],terms|{"test":bound},rows)
    return e,u


def scaling(a):
    out=[["kn27_L","kn27_count","za_count","include302","za_factor","kn35_factor",
          "min_error","percent","unit_L","rank","within_1pct","within_5pct","within_11pct"]]
    stress=[["kn27_L","kn27_count","za_count","min_za_multiplier","max_za_multiplier",
             "za_possible","kn35_min","kn35_max","kn35_possible"]]
    for c,k,z in product((32,34),(117,17),(32,22,21)):
        title=f"kn{c}_{k}_za{z}"
        pair=[("KN27",c,k),("ZA3",556,z)]
        common=certify(a,title+"_single",pair)
        candidates=[]
        # Boundaries use integer cross products for speed, recompute selected minima as fractions.
        for m in range(1,121):
            qz = z*m
            lo=(c,k) if c*qz <= 556*k else (556,qz)
            hi=(556,qz) if lo==(c,k) else (c,k)
            assert lo[0]*hi[1] <= hi[0]*lo[1]
            candidates.append((F(hi[0]*lo[1]-lo[0]*hi[1],hi[0]*lo[1]+lo[0]*hi[1]),m,0))
        assert candidates[0][0]==common[0]
        for extra in (False,True):
            if extra:
                candidates=[]
                for m,n in product(range(1,121),repeat=2):
                    vals=[(c,k),(556,z*m),(516,100*n)]
                    # Integer-only comparisons to compute extrema for each triple.
                    lo=hi=vals[0]
                    for v in vals[1:]:
                        if v[0]*lo[1]<lo[0]*v[1]:
                            lo=v
                        if v[0]*hi[1]>hi[0]*v[1]:
                            hi=v
                    x,y=hi[0]*lo[1],lo[0]*hi[1]
                    candidates.append((F(x-y,x+y),m,n))
            candidates.sort()
            counts=[sum(t[0]<=F(maxp,100) for t in candidates) for maxp in (1,5,11)]
            for rank,(e,m,n) in enumerate(candidates,1):
                if rank>2 and (m,n)!=(60,18 if extra else 0):
                    continue
                items=[("KN27",c,k),("ZA3",556,z*m)]
                if extra:
                    items.append(("KN35",516,100*n))
                check,u=optimum(items)
                assert check==e
                if k==117 and z==32:
                    certify(a,title+f"_m{m}_n{n}",items)
                out.append([c,k,z,int(extra),m,n,e,f"{float(100*e):.5f}",u,rank,*counts])
        # Independent +/- 11% challenge. Reported for ZA only. KN35 is a sensitivity.
        def limits(volume,count):
            r=F(volume*k,count*c)
            opts=[i for i in range(1,121) if r*F(89,100)<=i<=r*F(111,100)]
            return [min(opts,default="-"),max(opts,default="-"),len(opts)]
        stress.append([c,k,z,*limits(556,z),*limits(516,100)])
    return {"scale.tsv":q.write(out),"stress.tsv":q.write(stress)}


def results():
    data=missing()
    a=Archive()
    seals(a)
    data.update(scaling(a))
    proof,script=a.audit()
    data["audit.json"]=json.dumps(proof,sort_keys=True,indent=2,default=str)+"\n"
    data["audit.smt2"]=script
    return data


def verify(data):
    bank=json.loads((HERE/"audit.json").read_text())["queries"]
    current=json.loads(data["audit.json"])["queries"]
    assert set(bank)==set(current)
    nw=0
    for case in data["audit.smt2"].split("(reset)")[:-1]:
        lines=case.strip().splitlines()
        key=lines[0][2:]
        prior,now=bank[key],current[key]
        assert set(prior)==set(now)
        assert all(prior[k]==now[k] for k in set(now)-{"deletion_witnesses"})
        if now["status"]=="sat":
            continue
        assertions={lines[i-1][2:]:engine.read(line)[1] for i,line in enumerate(lines)
                    if line.startswith("(assert ")}
        assert set(prior["core"])==set(prior["deletion_witnesses"])
        for omit,values in prior["deletion_witnesses"].items():
            nw+=1
            env={k:F(v) for k,v in values.items()}
            for term in prior["core"]:
                assert engine.ev(assertions[term],env)==(omit!=term)
    print("Non-tablet challenge",len(bank),"queries",sum(x["status"]=="unsat" for x in bank.values()),
          "conflicts",nw,"deletion witnesses")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with assertions")
    data=results()
    if sys.argv[1:]==["--generate"]:
        for name,value in data.items():
            (HERE/name).write_text(value)
    for name,value in (q.products()|data).items():
        if name!="audit.json":
            assert (HERE/name).read_text()==value
    verify(data)
