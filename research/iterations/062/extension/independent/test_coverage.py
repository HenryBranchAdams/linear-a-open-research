"""Exact tests for independent reader. Read REVIEW.md before interpretation."""
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import combinations
import json
import re
import sys

from permutations import O, register, vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[2]/"056"))
from cases import Study
from engine import ev, read


def packed(op, parts):
    parts=list(parts)
    assert parts
    return parts[0] if len(parts)==1 else "("+op+" "+" ".join(parts)+")"


def match_expressions():
    """Counts over the expanded MY table by row, independently of permutations.py."""
    d={}
    for doc,tag,idx,name,q,qual,raw in O["ge_products"]:
        if qual not in ("open","compound Z"):
            d.setdefault((doc,idx),{})[name]=q
    total,excess,equal,linked = [],[],[],[]
    for j in range(1,6):
        for i in range(1,8):
            u=d["5573",i]
            v=d["5574",j]
            same=set(u)&set(v)
            if not same:
                continue
            cond=f"(= X{j} {i})"
            total.append(f"(ite {cond} {len(same)} 0)")
            linked.append(f"(ite {cond} 1 0)")
            for key in sorted(same):
                if u[key]<v[key]:
                    excess.append(f"(ite {cond} 1 0)")
                elif u[key]==v[key]:
                    equal.append(f"(ite {cond} 1 0)")
    return {"matches":"(= N "+packed("+",total)+")",
            "equal_values":"(= E "+packed("+",equal)+")",
            "excesses":"(= D "+packed("+",excess)+")",
            "shared_rows":"(= R "+packed("+",linked)+")"}


def run(dest):
    out=Path(dest)
    s=Study(out,"X1 X2 X3 X4 X5 N E D R P B Q U V F H O Z")
    ledger=register()
    (out/"coverage.json").write_text(json.dumps(ledger,ensure_ascii=False,indent=1)+"\n")
    def verify(name,b,ok=True):
        s.test(name,b,"sat" if ok else "unsat",core=not ok)
    def pair(name,base,h,can,cannot):
        verify(name+"_claim",base|{"claim":h},can)
        verify(name+"_contrary",base|{"contrary":f"(not {h})"},cannot)

    # Rows specify individuals symbolically. Integers 1..7 identify rows
    # of Ge 603. They have no linguistic distance. Entire assignments are
    # distinct, and the sole common literal personal label is either fixed
    # or released. No event is chosen on the size of its amount.
    people={f"row_{i}":packed("or",(f"(= X{i} {n})" for n in range(1,8))) for i in range(1,6)}
    people["different_rows"]=packed("and",(f"(not (= X{i} X{j}))"
                            for i,j in combinations(range(1,6),2)))
    people.update(match_expressions())
    exact=people|{"same_a_ke_re_wi_jo":"(= X4 5)"}
    actual=packed("and",(f"(= X{i} {n})" for i,n in enumerate([1,3,4,5,2],1)))
    verify("Ge_free",people)
    verify("Ge_exact",exact)
    pair("Ge_cap_free",people,"(and (> N 0) (= D 0))",True,True)
    pair("Ge_cap_exact",exact,"(and (> N 0) (= D 0))",True,False)
    bound="(and (>= N 5) (>= E 4) (= D 0) (>= R 2))"
    pair("Ge_all_four",exact,bound,True,True)
    verify("Ge_compared",exact|{"four_criteria":bound})
    pair("Ge_label_identified",exact|{"four_criteria":bound},actual,True,True)
    augmented=ledger["mycenae"]["augmented"]["fixing_only_identical_name"]
    assert augmented["positive_matches_without_excess"]==augmented["size"]==360
    assert augmented["weakly_dominating_on_four_criteria"]==58

    # Read a single item at a time, never add unlike commodities.
    # Ge 604 supplies the B reading under the proposed link. Only .5
    # requires restoring the very status word. The shared patterns repeat.
    for label,amounts in [("KU_V",(1,1)),("ko_no",(10,2)),("MA_Z_or_SA_Z",(2,2))]:
        a,b=amounts
        assert any((m,n)==amounts for _,_,_,m,n in ledger["mycenae"]["literal"]["comparisons"])
        terms={"first_amount":f"(= Q {a})","deficit":f"(= B {b})","unseen_credit":"(>= P 0)",
               "unseen_relief":"(>= E 0)"}
        verify("Ge_"+label,terms)
        pair("Ge_"+label+"_reverse_bound",terms,"(>= B Q)",b>=a,b<a)
        gross=terms|{"target":"(= Q (+ P B E))"}
        verify("Ge_"+label+"_target",gross)
        pair("Ge_"+label+"_paid",gross,"(> P 0)",a>b,True)
        pair("Ge_"+label+"_both_unavailable",gross,"(and (= P 0) (= E 0))",a==b,a>b)
        # Now Q may instead be a recorded credit on 603. The unknown
        # original assessment U includes the separate balance and any relief.
        credit=terms|{"already_paid":"(= P Q)","gross_assessment":"(= U (+ P B E))"}
        verify("Ge_"+label+"_as_credit",credit)
        pair("Ge_"+label+"_floor",credit,f"(>= U {a+b})",True,False)

    # Two different readings of KN Ga 1530.6. The assignment of the upper
    # two quantities and the membership of .7 are assumptions in both.
    a,b,c,d,q,r=vector(1364)
    assert (a,b,c,d,q,r)==(11,2,11,1,58,31)
    base={"printed6":f"(= Q {q})","printed7":f"(= B {r})",
          "third_row_maybe_11":f"(= U {a})","fourth_row":f"(= V {c})",
          "additional_nonnegative":"(>= Z 0)","member_payments":"(= P (+ U V Z))",
          "row3_open":f"(= X1 {b})","row4_open":f"(>= X2 {d})",
          "unassigned_balance_nonnegative":"(>= X3 0)","member_balances":"(= B (+ X1 X2 X3))"}
    verify("Ga1530",base)
    for mode,eq,limit in [("target","(>= Q (+ P B))",q-r-a-c),
                          ("credit","(= Q P)",q-a-c)]:
        group=base|{"line6_as_"+mode:eq}
        verify("Ga1530_"+mode,group)
        pair("Ga1530_"+mode+"_cap",group,f"(<= Z {limit})",True,False)
        pair("Ga1530_"+mode+"_fixed",group,f"(= Z {limit})",True,mode=="target")
        # No independent link to 1532. If its payment proved to be a
        # distinct member of .6, the same observations would decide.
        x,y=vector(1365)[:2]
        assert x==13 and y==11
        pair("Ga1530_"+mode+"_Ga1532",group,
             f"(and (>= Z {x}) (>= X3 {y}))",mode=="credit",True)
        weaker=group.copy()
        del weaker["third_row_maybe_11"]
        weaker["row3_uncertain_positive"]="(> U 0)"
        verify("Ga1530_"+mode+"_free3",weaker)
        pair("Ga1530_"+mode+"_free3_Ga1532",weaker,
             f"(and (>= Z {x}) (>= X3 {y}))",True,True)
        pair("Ga1530_"+mode+"_if_at_least_four",weaker,
             f"(and (>= U 4) (>= Z {x}) (>= X3 {y}))",mode=="credit",True)
        # All remainders are modeled as reals. Check integer matches
        # separately, as the clay permits strokes in this comparison.
        survivors=[(u,z) for u in range(1,q+1) for z in range(q+1)
                   if (u+c+z+r<=q if mode=="target" else u+c+z==q)]
        assert max(z for u,z in survivors if u==a)==limit
        if mode=="target":
            assert max(u for u,z in survivors if z>=x)==3

    # PY stress test on the sums of all recorded fields, including no
    # manufacture of entries in breaks. F is a conditional contribution
    # floor. H is Ng 332.1. Z aggregates unobserved additions beyond that
    # floor. O permits overlap of non-giving and outstanding quantities.
    plain=ledger["pylos"]["sums"]["candidate"]
    whole=plain+ledger["pylos"]["sums"]["qualified_candidate"]
    assert (plain,whole)==(1259,1413)
    gross,excused=vector(4886)
    debt=sum(vector(4888))
    ng={"hither_total":f"(= Q {gross})","hither_nongiving":f"(= E {excused})",
        "further_minimum":f"(>= H {vector(4887)[0]})","two_register_ceiling":"(<= H 899)",
        "Nn_228_total":f"(= B {debt})","unseen_nonnegative":"(>= Z 0)"}
    verify("Ng_register",ng)
    for mode,terms,floor,f,e,b in [
        ("receipts","(+ F B E Z)",whole+debt+excused-gross,whole,excused,debt),
        ("strict_numbers","(+ F B E Z)",plain+debt+excused-gross,plain,excused,debt),
        ("forecast","(+ F E Z)",whole+excused-gross,whole,excused,0),
        ("net_on_both","(+ F Z)",whole-gross,whole,0,0),
    ]:
        cells = ng|{"candidate_floor":f"(= F {f})","scope":f"(= (+ Q H) {terms})"}
        cap=899-floor
        minimum=max(200,floor)
        verify("Ng_"+mode,cells)
        pair("Ng_"+mode+"_smallest",cells,f"(>= H {minimum})",True,False)
        pair("Ng_"+mode+"_largest_hidden",cells,f"(<= Z {cap})",True,False)
        # If all Nn 831 figures proved additional, disjoint contributions
        # with the same scope and date, they would have to fit in Z.
        pair("Ng_"+mode+"_additional_831",cells,
             f"(>= Z {sum(vector(4889))})",cap>=45,True)
        # Integer completions, exhaustive over the only surviving inclusive
        # interval for H under these exact branch premises.
        valid=[(h,gross+h-f-e-b) for h in range(200,900) if gross+h>=f+e+b]
        assert valid[0][0]==minimum and valid[-1][1]==cap
    with_overlap=ng|{"candidate_floor":f"(= F {whole})",
        "overlap":"(and (>= O 0) (<= O B) (<= O E))","scope":"(= (+ Q H O) (+ F B E Z))"}
    verify("Ng_overlap",with_overlap)
    pair("Ng_overlap_lower",with_overlap,"(>= H 631)",True,False)
    pair("Ng_overlap_previous_test",with_overlap,"(>= H 870)",True,True)
    pair("Ng_overlap_needed",with_overlap,"(=> (< H 870) (> O 0))",True,False)
    s.save()


def check():
    with TemporaryDirectory() as temp:
        d=Path(temp)/"formal"
        run(d)
        ref=HERE/"formal"
        assert (d/"coverage.json").read_bytes()==(ref/"coverage.json").read_bytes()
        loaded=json.loads((ref/"results.json").read_text())
        current=json.loads((d/"results.json").read_text())
        assert loaded["variables"]==current["variables"]
        assert set(loaded["cases"])==set(current["cases"])
        assert set(p.stem for p in (ref/"queries").glob("*.smt2"))==set(loaded["cases"])
        for name,gold in loaded["cases"].items():
            now=current["cases"][name]
            assert gold["status"]==now["status"]
            assert gold.get("conflict")==now.get("conflict")
            path="queries/"+name+".smt2"
            assert (ref/path).read_bytes()==(d/path).read_bytes()
            clauses=dict(re.findall(r"; ([^\n]+)\n\(assert (.*)\)",(d/path).read_text()))
            assert clauses
            def valid(model, keys):
                assert set(model)==set(loaded["variables"].split())
                env={k:Fraction(v) for k,v in model.items()}
                return all(ev(read(clauses[k]),env) is True for k in keys)
            if gold["status"]=="sat":
                assert valid(gold["values"],clauses)
            else:
                conflict=set(gold["conflict"])
                assert set(gold["delete_one"])==conflict
                for omitted,m in gold["delete_one"].items():
                    assert valid(m,conflict-{omitted})
    print("Independent coverage, same-name and whole-row controls verified.")


if __name__=="__main__":
    assert __debug__
    if sys.argv[1:]==["--regenerate"]:
        run(HERE/"formal")
    else:
        assert not sys.argv[1:]
        check()
