"""Rebuild the conditional arithmetic tests in C062. Source IDs are DĀMOS v2."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/"056"))
from cases import Study
from engine import ev, read

REG_SHA = "919a9cc8cdf4ef55a993f7d7eb4f29824daa7091a56384dc0a5d82adeadb9564"
RAW = (HERE/"register.json").read_bytes()
assert sha256(RAW).hexdigest()==REG_SHA
REGISTER = json.loads(RAW)
R = {int(row["id"]):row for row in REGISTER["documents"]}
assert len(R)==367 and sum(r["selected"]=="primary" for r in R.values())==362

# Candidate first quantity Q and independently associated explicit noncontribution(s).
# Indices count SA numeral fields from zero in text order, NOT accounting order.
# The two predicates on Na 568 may cover one and the same shipbuilders' field.
QE = {
    4790:(1,[0]), 4795:(1,[0]), 4798:(1,[0]), 4799:(1,[0]), 4817:(1,[0]),
    4828:(1,[0,2]), 4844:(1,[0]), 4857:(1,[0]), 4861:(1,[0]), 4886:(0,[1])
}
DOUBLE = {4784,4785,4791,4867}  # two status clauses without an independent Q
assert {k for k,r in R.items() if len(r.get("sa",()))>1}==QE.keys()|DOUBLE|{4888,4889}
assert R[4888]["overlap"]=={"4783":["a-pi-no-e-wi-jo"],"4868":["e-na-po-ro"],"4877":["te-tu-ru-we"]}
assert R[4889]["overlap"]=={}
assert "erased" in R[4889]["terms"][0][-1]


def amount(k,n):
    return R[k]["sa"][n][1]


def lexical():
    # Assess the broad reading at the lexical level. Surface grades alone never
    # certify that a shipment took place or that a relief was permanent.
    cells = Counter()
    docs = {}
    all_terms = set()
    forms = {}
    for k,r in R.items():
        for line,n,form,role,flags in r["terms"]:
            all_terms.add(k)
            if "erased" in flags:
                grade = "erased"
            elif role=="fragment":
                grade = "fragment"
            elif form=="o":
                if k in (1364,1365) or (k==395 and line==".2"):
                    grade = "contextual_o"
                elif (k==2323 or (k==2338 and "break_or_supply" not in flags)):
                    grade = "possible_o"
                else:
                    grade = "indeterminate_o"
            elif "break_or_supply" in flags or "underdot" in flags:
                grade = "qualified"
            elif flags:
                grade = "variant"
            else:
                grade = "plain"
            key = (form,grade)
            cells[key]+=1
            docs.setdefault(key,set()).add(k)
            forms.setdefault(form,set()).add(k)
    return dict(n_documents=len(all_terms),n_terms=sum(cells.values()),
                n_forms=len(forms),by_form={k:len(v) for k,v in sorted(forms.items())},
                cells=[dict(form=f,grade=g,tokens=cells[f,g],documents=sorted(docs[f,g]))
                       for f,g in sorted(cells)])


def classify():
    rows=[]
    for k,(i,indices) in QE.items():
        rows.append(dict(id=k,Q=amount(k,i),E=[amount(k,j) for j in indices],B=None,P=None,
                         Q_open=k==4799))
    # Na/Nn links based on explicit names or a named published restoration.
    for k,j in [(4783,5),(4868,7),(4877,8),(4844,1)]:
        q=None if k==4783 else amount(k,1 if k==4844 else 0)
        rows.append(dict(id=k,Nn228_index=j,Q=q,B=amount(4888,j),
                         E=[amount(k,0)] if k==4844 else None,P=None,
                         restored_place=k==4844))
    for row in rows:
        row["gross_floor"] = sum(row["E"] or []) + (row["B"] or 0)
        row["net_floor"] = row["B"] or 0
        if row["Q"] is not None:
            row["gross_shortfall"] = max(0,row["gross_floor"]-row["Q"])
            row["net_shortfall"] = max(0,row["net_floor"]-row["Q"])
    return rows


def run(out):
    rows=classify()
    st=Study(out,"A Q P E B D U V X")
    def test(name,c,good=True):
        st.test(name,c,"sat" if good else "unsat",core=not good)
    domain = {z+"_nonnegative":f"(>= {z} 0)" for z in "AQPEB"}
    for r in rows:
        k=r["id"]
        name="s"+str(k)+("_Nn228" if "Nn228_index" in r else "")
        c=domain.copy()
        q=r["Q"]
        if q is not None:
            op=">=" if r.get("Q_open") else "="
            c[str(k)+"_schedule_reading"]=f"({op} Q {q})"
        if r["E"]:
            parts=" ".join(map(str,r["E"]))
            expr=f"(+ {parts})" if len(r["E"])>1 else parts
            c[str(k)+"_distinct_excluded_terms"]=f"(= E {expr})"
        if r["B"] is not None:
            c["Nn228_same_stage_and_account"]=f"(= B {r['B']})"
        test(name+"_base",c)
        # A represents the displayed schedule under each rival. All other fields
        # are independent nonnegative variables unless separately observed.
        base=dict(c,same_scope="(= A Q)")
        formulas=dict(gross="(= A (+ P E B))",net="(= A (+ P B))",
                      charge="(= (+ A E) (+ P B))")
        for model,h in formulas.items():
            if model=="charge" and not r["E"]:
                continue
            okay=(q is None or r.get("Q_open") or
                  (q+(sum(r["E"] or []) if model=="charge" else 0)
                   >=r["gross_floor" if model=="gross" else "net_floor"]))
            test(name+"_"+model,dict(base,**{model:h}),okay)
            test(name+"_outside_"+model,dict(base,**{"outside_"+model:f"(not {h})"}))

    # Na 529. Only vary the scopes of the 5 and the 17 or the earlier numeral.
    q=amount(4828,1)
    u,v=amount(4828,0),amount(4828,2)
    assert (q,u,v)==(18,5,17)
    pre=dict(domain,na529_upper="(= U 5)",na529_lower="(= V 17)",
             joint="(= E (- (+ U V) X))",overlap_nonnegative="(>= X 0)",
             upper_cap="(<= X U)",lower_cap="(<= X V)",gross="(= Q (+ P E B))")
    final=dict(pre,na529_active="(= Q 18)")
    test("na529_any_overlap",final)
    test("na529_overlap_under_four",dict(final,small_overlap="(< X 4)"),False)
    test("na529_overlap_four",dict(final,threshold="(= X 4)"))
    test("na529_earlier_if_same_releases",dict(pre,old_30="(= Q 30)",disjoint="(= X 0)"))
    for var in "UV":
        test("na529_single_"+var,dict(domain,**{var+"_only":f"(= E {u if var=='U' else v})"},
                                      active="(= Q 18)",gross="(= Q (+ P E B))"))

    # Na 568 alone and with the proposed restoration. D is additional assessed
    # linen outside this entry. It is never observed. A smaller D is impossible.
    assert (amount(4844,0),amount(4844,1),amount(4888,1))==(50,20,35)
    for held_b in (False,True):
        c=dict(domain,Na568_active="(= Q 20)",released_once="(= E 50)",
               enlarged_schedule="(= A (+ Q D))",extra_nonnegative="(>= D 0)")
        if held_b:
            c["ro_o_wa_restored_and_same_period"]="(= B 35)"
        for gross in (False,True):
            c1=dict(c,account="(= A (+ P E B))" if gross else "(= A (+ P B))")
            needed=max(0,35*int(held_b)+50*int(gross)-20)
            name="na568_"+("Nn228_" if held_b else "")+("gross" if gross else "net")
            test(name+"_least_extra",dict(c1,least=f"(= D {needed})"))
            if needed:
                test(name+"_too_little",dict(c1,less=f"(< D {needed})"),False)
    test("na568_net_another_period",dict(domain,Na568="(= A 20)",released="(= E 50)",
         Nn228_in_other_period="(= X 35)",net="(= A (+ P B))"))

    # Ga 1530. Hold the recap and branch on its meaning. Each complete pair
    # contributes once. X is P outside these two rows, D is B outside them.
    ar=dict(domain,reported="(= Q 58)",reported_opero="(= B 31)",paid_ra="(= U 11)",
            paid_pu="(= V 11)",other_paid_nonnegative="(>= X 0)",paired="(= P (+ U V X))",
            open_1="(>= E 1)",other_open="(>= D 0)",both_open="(= B (+ 2 E D))",
            no_other_status="(= A (+ P B))")
    for text,formula,total in [("posted","(= Q P)",89),("gross","(= Q A)",58)]:
        c=dict(ar,first_recap=formula)
        test("ga1530_"+text,c)
        test("ga1530_"+text+"_different_total",dict(c,different=f"(not (= A {total}))"),False)
        test("ga1530_"+text+"_only_two_postings",dict(c,none_else="(= X 0)"),False)
    st.save()
    summary=dict(source=REGISTER["attribution"],lexical=lexical(),pylos=rows,
                 Nn_minimum={k:sum(v for _,v,_ in R[k]["sa"]) for k in (4888,4889)})
    (out/"summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n")
    return st.answers


def audit_witnesses(path,answer):
    clauses = {}
    label = None
    for line in path.read_text().splitlines():
        if line.startswith("; "):
            label=line[2:]
        if line.startswith("(assert "):
            assert label and label not in clauses
            clauses[label]=read(line)[1]
    def holds(values,keys):
        d={k:Fraction(v) for k,v in values.items()}
        return all(ev(clauses[key],d) is True for key in keys)
    if answer["status"]=="sat":
        assert holds(answer["values"],clauses)
    else:
        keys=set(answer["conflict"])
        assert set(answer["delete_one"])==keys
        for key,values in answer["delete_one"].items():
            assert holds(values,keys-{key}) and not holds(values,{key})


def check():
    with TemporaryDirectory() as d:
        folder=Path(d)
        now=run(folder)
        old=json.loads((HERE/"results.json").read_text())["cases"]
        assert now.keys()==old.keys()
        for n,r in old.items():
            audit_witnesses(HERE/"queries"/(n+".smt2"),r)
            assert now[n]["status"]==r["status"]
            assert now[n].get("conflict")==r.get("conflict")
            assert (folder/"queries"/(n+".smt2")).read_bytes()==(HERE/"queries"/(n+".smt2")).read_bytes()
        assert (folder/"summary.json").read_bytes()==(HERE/"summary.json").read_bytes()
        assert {p.stem for p in (HERE/"queries").glob("*.smt2")}==set(now)
    print("C062 extension checked, 367 records and no complete four-role comparison.")


if __name__=="__main__":
    if sys.argv[1:]==["--regenerate"]:
        run(HERE)
    else:
        assert not sys.argv[1:]
        check()
