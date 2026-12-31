"""Post-release check of the Palmer schedule as reported in Ruijgh 1963 p. 231.

This is literature-assisted and independent of the principal investigator's
blind rules. All observations come from the released Ab masks and key. The
apparatus layer is isolated from the main score. See SOURCES.md.
"""
from collections import Counter
from hashlib import sha256
from itertools import product, permutations
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
for line in (HERE/"COMMITMENTS.sha256").read_text().splitlines():
    sha,filename=line.split()
    assert sha256((HERE/filename).read_bytes()).hexdigest()==sha
K=json.loads((HERE/"key.json").read_text())
V=K["vocabulary"]
D={}
for fold in ("development","holdout"):
    data=json.loads((HERE/(fold+".json")).read_text())
    assert data["attribution"]==K["attribution"]
    for doc in data["documents"]:
        src=K["documents"][doc["id"]]
        assert src["split"]==fold
        n=src["number"]
        assert n not in D
        D[n]=(src,doc)
assert len(D)==len(K["documents"])==47

# Fixed manual exclusions. Scope is a current, exact GRA amount with explicit
# women and both child categories, reading only what is written for TA/DA.
# Personnel and GRA are scored independently of NI.
EXCLUDE={
    "one_child_or_no_explicit_children": {372,388,745,746},
    "missing_MUL": {553},
    "qualified_or_incomplete_amount_or_adjunct": {190,210,217,356,382,417,554,555,559,563,586,789},
    "no_complete_schedule": {355,468,560,562,564,575,580,582,584,585,946,978,1099,1102,1103,1109,1115},
    "reclassified_by_LiBER": {368,1107,1444},
}
PRIMARY={186,189,194,277,379,515,558,573,578,899}
assert PRIMARY==D.keys()-set().union(*EXCLUDE.values())
assert len(PRIMARY)+sum(map(len,EXCLUDE.values()))==len(D)


def tokens(n):
    src,doc=D[n]
    for row in doc["lines"]:
        for t in row["tokens"]:
            if "erased" in t["flags"]:
                continue
            item=V[t["v"]]["form"] if t["v"] in V else t["v"]
            yield item,t["flags"],row["line"]


def exact(n):
    t=list(tokens(n))
    seq=[x for x,_,_ in t]
    def val(s):
        assert seq.count(s)==1
        i=seq.index(s)
        assert not t[i][1] and not t[i+1][1] and type(seq[i+1])==int
        assert t[i][2]==t[i+1][2]
        return seq[i+1]
    a,g,b=map(val,["MUL","ko-wa","ko-wo"])
    for s in ("TA","DA"):
        assert seq.count(s)<=1
        if s in seq:
            assert not t[seq.index(s)][1]
    measured=10*val("GRA")
    if "T" in seq:
        i=seq.index("T")
        assert i==seq.index("GRA")+2 and not t[i][1] and not t[i+1][1]
        assert type(seq[i+1])==int and 0<seq[i+1]<10
        measured+=seq[i+1]
    return [a,g,b,seq.count("TA"),seq.count("DA"),measured]


def book(rows):
    for n,(a,g,b,t,d,q) in rows.items():
        base=2*a+g+b
        yield dict(Ab=n,fold=D[n][0]["split"],inputs=[a,g,b,t,d],GRA_in_T=q,
                   residuals={"no_extra":q-base,
                              "Palmer":q-(base+2*t+5*d),
                              "reverse":q-(base+5*t+2*d),
                              "count_TA_inside":q-(base+5*d)})


def score():
    rows={n:exact(n) for n in sorted(PRIMARY)}
    records=list(book(rows))
    assert [(r["Ab"],r["residuals"]["Palmer"]) for r in records
            if r["residuals"]["Palmer"]]==[(573,2)]
    scores={}
    for name,include in (("all",PRIMARY),("holdout",{n for n in PRIMARY if D[n][0]["split"]=="holdout"}),
                         ("both_goods_explicit",PRIMARY-{573}),("both_adjuncts",PRIMARY-{578,899}),
                         ("without_578",PRIMARY-{578})):
        records1=[r for r in records if r["Ab"] in include]
        counts={k:sum(r["residuals"][k]==0 for r in records1) for k in records1[0]["residuals"]}
        # Units in integer T. No optimization over other fields. List all best
        # solutions to exhibit what dropping the single-TA case does.
        free=Counter()
        for t,d in product(range(11),repeat=2):
            free[t,d]=sum(2*a+g+b+tc*t+dc*d==q for n,(a,g,b,tc,dc,q) in rows.items() if n in include)
        scores[name]=dict(n=len(include),hits=counts,best=max(free.values()),
                          rates_TA_DA=[list(z) for z,ct in free.items() if ct==max(free.values())])
    # Exact multiset reassignments of the coded TA/DA pairs, preserving rows,
    # the eight paired adjuncts, the single TA and the absence of both.
    assert Counter((t,d) for a,g,b,t,d,q in rows.values())=={(1,1):8,(1,0):1,(0,0):1}
    shuffle=Counter()
    for x,y in permutations(sorted(PRIMARY),2):
        k=sum(2*a+g+b+(2 if n==x else 0 if n==y else 7)==q
              for n,(a,g,b,t,d,q) in rows.items())
        shuffle[k]+=1
    # Reductions of the most relevant complete apparatus examples.
    assert 2*6+3+1+5==21 and 2*6+3+2+5==22   # 356
    assert 2*54+31+20+7==166 and 2*54+32+20+7==167   # 382
    assert 2*37+13+15+7==109   # 553
    assert 2*9+3+1+7==29       # 190, proposed earlier 2 T 9
    assert 2*38+20+19+2*2+5==124 and 12+4==16   # 555
    return dict(source=K["attribution"],scores=scores,records=records,
                exclusions={k:sorted(v) for k,v in EXCLUDE.items()},
                paired_adjunct_shuffles=dict(sorted(shuffle.items())))


if __name__=="__main__":
    print(json.dumps(score(),ensure_ascii=False,indent=2))
