"""Exhaustive comparator controls over whole rows. No random sampling.

The registered linkage precedes this retrospective comparison of alternatives.
The count of assignments describes the search space, not probabilities.
"""
from collections import Counter
from itertools import permutations
from pathlib import Path
from hashlib import sha256
import json

HERE = Path(__file__).resolve().parent
PIN = "998a6f902cb28963a07470b5caee34d3ee506c4d4eeef5b589c4824a7ef888fb"
raw = (HERE/"observed.json").read_bytes()
assert sha256(raw).hexdigest()==PIN
O = json.loads(raw)
VECTOR = O["vectors"]


def vector(n):
    return [v[1] for v in VECTOR[str(n)][1]]


def pylos():
    # Amount pairs were selected independently using printed lexemes, not
    # maximization. A name in Nn requires a numerical row as well in Na.
    assert {k:v for k,v in O["na_matches"].items() if v} == {
        "e-na-po-ro":["4868"], "te-tu-ru-we":["4877"], "a-pi-no-e-wi-jo":["4783"]}
    assert vector(4783)==[] and len(O["na_matches"])==9
    debt = vector(4888)
    assert len(debt)==9 and sum(debt)==239
    assert sum(vector(4889))==45
    alternatives={}
    for trial,cap,indices in [
        ("two_matching_place_names",[vector(4868)[0],vector(4877)[0]],(7,8)),
        ("adding_restored_ro_o_wa",[vector(4868)[0],vector(4877)[0],vector(4844)[1]],(7,8,1)),
    ]:
        def diffs(ii):
            return [a-debt[i] for a,i in zip(cap,ii)]
        board = Counter()
        for p in permutations(range(9),len(cap)):
            board[sum(x<0 for x in diffs(p))]+=1
        alternatives[trial]=dict(caps=cap, balances=[debt[i] for i in indices],
                                 slack=diffs(indices), failures=dict(sorted(board.items())))
    contrasts={}
    # Compare a *candidate* gross to releases. Net excludes them.
    for k in [4790,4795,4798,4799,4817,4828,4844,4857,4861,4886]:
        a=vector(k)
        q=a[0 if k==4886 else 1]
        relief=a[1:] if k==4886 else a[:1]+a[2:]
        contrasts[str(k)]={"candidate":q,"noncontribution":relief,"gross_margin":q-sum(relief)}
    assert {k:v["gross_margin"] for k,v in contrasts.items() if v["gross_margin"]<0}=={
        "4828":-4,"4844":-30}
    # Broader conditional lower bounds. Never sum releases themselves into
    # the Na candidate tally. Remove the ambiguous singleton terms altogether.
    release_only={66,69,185,195,197,248,334,395,520,542,567,848,924,1025}
    double={106,245,252,262,425,529,568,923,941}
    classes={"candidate":[], "qualified_candidate":[], "other":[], "no_number":[]}
    all_na=[]
    for k,(heading,fields) in VECTOR.items():
        if not heading.startswith("PY Na"):
            continue
        n=int(heading.split()[-1])
        all_na.extend(vector(k))
        if not fields:
            classes["no_number"].append(n)
            continue
        if n in release_only:
            classes["other"].append([n,sum(vector(k))])
            continue
        if n in double:
            i=1
            classes["other"].append([n,sum(vector(k))-fields[i][1]])
        else:
            assert len(fields)==1
            i=0
        _,qty,token=fields[i]
        key="candidate" if token==str(qty) else "qualified_candidate"
        classes[key].append([n,qty])
    totals={k:sum(q for _,q in pairs) for k,pairs in classes.items() if k!="no_number"}
    assert sum(totals.values())==sum(all_na)==1748
    assert totals["other"]==335
    return dict(local=contrasts, assignment=alternatives, classes=classes, sums=totals)


def mycenae(mode):
    assert mode in ("literal","augmented","without_fifth","without_vessels")
    names=O["ge_names"]
    sets={k:{v.replace("\u0323","") for l,v in rows} for k,rows in names.items()}
    same={k:sorted(s & sets["5574"]) for k,s in sets.items() if k!="5574"}
    assert same=={"5572":[],"5573":["a-ke-re-wi-jo"],"5575":[],"5576":[],"5577":[]}
    # Full conditional name assignments. Each index in order Ge 604 is
    # paired to the given Ge 603 number, using the variants in COVERAGE.
    assignment=(1,3,4,5,2)
    if mode=="without_fifth":
        assignment=assignment[:4]
    events={}
    for doc,tag,i,product,n,flag,raw_field in O["ge_products"]:
        if flag in ("compound Z","open"):
            # .6 KU V 1 Z 2 is not V 1. Never drop its following Z 2.
            continue
        if mode=="literal" and (flag or "\u0323" in raw_field or "[" in raw_field or "]" in raw_field):
            continue
        if mode=="without_vessels" and product=="*155VAS":
            continue
        key=(doc,i)
        assert product not in events.setdefault(key,{})
        events[key][product]=n

    def evidence(p):
        pairs=[]
        for j,i in enumerate(p,1):
            first=events.get(("5573",i),{})
            second=events.get(("5574",j),{})
            for product in sorted(set(first)&set(second)):
                pairs.append([i,j,product,first[product],second[product]])
        return pairs

    def score(p):
        rows=evidence(p)
        return (len(rows),sum(m==n for _,_,_,m,n in rows),sum(m<n for _,_,_,m,n in rows),
                len({j for _,j,*_ in rows}))

    def compare(pool):
        total, best, same_count, componentwise, full, eq = 0,0,0,0,0,0
        hist=Counter()
        c,e,f,w=score(assignment)
        for p in pool:
            total+=1
            n,h,z,a=score(p)
            hist[(n,h,z,a)]+=1
            best=max(best,n)
            same_count+= n>=c
            componentwise+= n>=c and h>=e and z<=f and a>=w
            full+= n>0 and z==0
            eq+= h>=e
        return dict(size=total, max_matches=best, at_least_as_many_matches=same_count,
                    at_least_as_many_equal_amounts=eq,
                    positive_matches_without_excess=full,
                    weakly_dominating_on_four_criteria=componentwise,
                    histogram=[list(k)+[v] for k,v in sorted(hist.items())])

    all_rows=compare(permutations(range(1,8),len(assignment)))
    fixed=compare(p for p in permutations(range(1,8),len(assignment)) if p[3]==5)
    names_only=evidence(assignment)
    assert all(i!=5 or j!=4 for i,j,*_ in names_only)
    return dict(ge603_rows_in_604_order=list(assignment),exact_name_match=same,
                comparisons=names_only,score=score(assignment),all_rows=all_rows,
                fixing_only_identical_name=fixed)


def register():
    return dict(source=O["attribution"],input_sha256=PIN,pylos=pylos(),
                mycenae={k:mycenae(k) for k in
                         ("literal","augmented","without_fifth","without_vessels")})


if __name__=="__main__":
    assert __debug__
    reg=register()
    for k,v in reg["mycenae"].items():
        print(k,v["score"],*[v[t]["weakly_dominating_on_four_criteria"]
              for t in ("all_rows","fixing_only_identical_name")])
    print(reg["pylos"]["assignment"],reg["pylos"]["sums"])
