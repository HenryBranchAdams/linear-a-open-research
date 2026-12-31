"""SA-RA₂ first and later signs. Exact permutations within fixed product strata."""
from collections import defaultdict, Counter
from fractions import Fraction
from math import comb
from pathlib import Path
import sys
import rows
import forecast as f

HERE=Path(__file__).resolve().parent
SARA="𐘞𐘽"  # AB031 AB076
# GORILA V pp. 194-5, 274-8, 284-7. HT only. Multi-family A597,
# A625 and A630 are not classified as unambiguous marked forms.
MARKS={
    "AB030":set(),
    "AB120":{"A517","A555"}|{f"A{i}" for i in range(573,587)},
    "AB122":{"A518","A587"},
    "AB131A":{"A507","A522","A639"}|{f"A{i}" for i in range(588,597)},
    "A302":{f"A{i}" for i in range(608,624)},
    "A303":{"A533","A543","A624","A626","A627","A636","A647"},
    "A304":{"A628","A629","A631","A653"}}
ROOT={m:r for r,marks in MARKS.items() for m in {r}|marks}
INDEXED={"𐘚𐛭":"A517"}  # HT 43.2, 93a.3–5, 120.4
REVIEW={("HT101",0),("HT101",13),("HT94a",19),("HT128b",3)}


def sign(t):
    w=t[1]
    if t[3] not in ("pictogram_proxy","other_sign_group"):
        return None
    m=f.graph(w) if len(w)==1 else INDEXED.get(w)
    return m if m in ROOT else None


def rows_on(k):
    return [t for t in rows.d[k]["tokens"] if t[1]!="\n"]


def amount(ts,j):
    if j>=len(ts) or ts[j][3] not in ("integer","fraction_group"):
        return (),j
    i=j+1
    if ts[j][3]=="integer" and i<len(ts) and ts[i][3]=="fraction_group":
        i+=1
    if i<len(ts) and ts[i][3] in ("integer","fraction_group"):
        return (),j
    return tuple(x[1] for x in ts[j:i]),i


def postings(k):
    """Independent of the preceding label. Qualified amounts stop the chain."""
    ts=rows_on(k)
    ps={}
    for i,t in enumerate(ts):
        m=sign(t)
        if m:
            a,j=amount(ts,i+1)
            if a:
                ps[i]=(t[0],m,a,j)
    return ts,ps


def samples(div=False,review=False):
    for k,v in rows.d.items():
        ts,ps=postings(k)
        for i,t in enumerate(ts):
            if not rows.label(t) or rows.KIR in t[1] or sign(t):
                continue
            if t[1]!=SARA and t[1].endswith(SARA):
                continue
            if review and (k,t[0]) in REVIEW:
                continue
            j=i+1
            dot=j<len(ts) and ts[j][1]=="𐄁"
            if div and dot:
                j+=1
            chain=[]
            while j in ps:
                z,m,a,j=ps[j]
                chain.append((z,m,a))
            if not chain: continue
            initial=chain[0][1]
            yield dict(face=k,slot=t[0],object=rows.carrier(k),hand=v["hand_index"] or k,
                       label=t[2] or t[1],sara=int(t[1]==SARA),divider=int(dot),first=initial,
                       product=ROOT[initial],plain=int(initial==ROOT[initial]),
                       multi=int(len(chain)>1),later=int(any(m!=ROOT[m] for z,m,a in chain[1:])),
                       varies=int(any(MARKS[ROOT[m]] for z,m,a in chain[1:])),
                       chain=chain)


def permutation(xs,score,keys):
    """Count subsets with at least the observed successes, number of comparisons.
    score is binary. No sampling or unadjusted global inferential interpretation.
    """
    bins=defaultdict(list)
    for x in xs:
        bins[tuple(x[k] for k in keys)].append(x)
    observed=informative=choices=0
    counts=Counter({0:1})
    for b in bins.values():
        n=len(b)
        s=sum(r["sara"] for r in b)
        p=sum(r[score] for r in b)
        if not s:
            continue
        observed+=sum(r["sara"]*r[score] for r in b)
        if s<n:
            choices+=1
            informative+=0<p<n
        out=Counter()
        for j in range(max(0,p+s-n),min(p,s)+1):
            for q,c in counts.items():
                out[q+j]+=c*comb(p,j)*comb(n-p,s-j)
        assert sum(out.values())==comb(n,s)*sum(counts.values())
        counts=out
    assert counts[observed]>0
    hits=sum(c for j,c in counts.items() if j>=observed)
    return [choices,informative,observed,hits,sum(counts.values())]


def opening_table(xs):
    table=defaultdict(Counter)
    for r in xs:
        for key in ("all",r["product"]):
            t=table[key,r["sara"]]
            t["n"]+=1
            t["plain"]+=r["plain"]
            t["multi"]+=r["multi"]
            t["both"]+=r["plain"] and r["multi"]
            t["allplain"]+=r["plain"] and not r["later"]
            t["later"]+=r["later"]
            t["varies"]+=r["varies"]
            t["allthree"]+=r["plain"] and r["later"]
    tags=("n","plain","multi","both","allplain","varies","later","allthree")
    print(tags)
    for key,v in sorted(table.items()):
        print(key,tuple(v[k] for k in tags))
    return table


def rawcoverage(xs):
    """Outside the current chain, any other product with documented integer part."""
    out=[]
    for r in xs:
        if not r["sara"]: continue
        k=r["face"]
        positions={i for i,_,_ in r["chain"]}
        ts,ps=postings(k)
        for z,m,a in r["chain"]:
            competitors=[(i,w,b) for i,w,b,_ in ps.values()
                         if i not in positions and ROOT[m]==ROOT[w]]
            def integer(b):
                return f.count(b[:1]) or 0
            for mode in ("whole_family","exact_form"):
                alt=[(i,w,b) for i,w,b in competitors if mode=="whole_family" or w==m]
                if not alt: continue
                top=integer(a)
                low=[integer(b) for i,w,b in alt]
                out.append(dict(face=k,product_slot=z,sign=m,amount=f.written(a),mode=mode,
                           alternatives=" | ".join(f"{i} {w} {f.written(b)}" for i,w,b in alt),
                           larger_integer=int(max(low)>top),sum_integers=sum(low),
                           sum_exceeds=int(sum(low)>top)))
    return out


def inverse():
    """All unmarked occurrences, including signs with damage."""
    out=[]
    for k,v in rows.d.items():
        ts,ps=postings(k)
        for j,t in enumerate(ts):
            if '𐙖' not in t[1]: continue
            before=[(i,m) for i,(_,m,a,e) in ps.items() if i<j and ROOT[m]=="AB120"]
            immediate=[(i,m) for i,m in before if ps[i][-1]==j]
            i,m=immediate[0] if immediate else (0,None)
            others=[x[0] for x in ts if sign(x) in MARKS["A302"]]
            out.append(dict(face=k,slot=t[0],hand=v["hand_index"],sign_complete=int(sign(t)=="A302"),
                    opening=ts[i-1][2] if i else "",preceding_grain=m or "",
                    posted=int(j in ps),earlier_grain=len(before),other_marks=" ".join(map(str,others))))
    return out


def count_oils():
    """Adjacent grain and oil including one-sign labels and headings as a sensitivity."""
    out=[]
    for k in rows.d:
        ts,ps=postings(k)
        for i,(z,m,a,j) in ps.items():
            if ROOT[m]!="A302":continue
            prev=[(u,w) for u,(p,w,b,e) in ps.items() if u<i and ROOT[w]=="AB120"]
            direct=[(u,w) for u,w in prev if ps[u][-1]==i]
            u,w=direct[0] if direct else (0,None)
            name=ts[u-1] if u else None
            out.append(dict(face=k,slot=z,sign=m,amount=f.written(a),immediate=w,
                       earlier=int(bool(prev)),opening=name[2] if name else "",
                       complete_label=int(bool(name and rows.label(name))),
                       sara=int(bool(name and name[1]==SARA))))
    return out


def report():
    xs=list(samples())
    scores=[]
    for name,opts in [("primary",{}),("divider",dict(div=True)),("sensitivity",dict(review=True))]:
        sample=list(samples(**opts))
        print(name,len(sample))
        table=opening_table(sample)
        for score in ("plain","multi","later"):
            for key in ([],["multi"],["object"],["hand"],["object","multi"],["hand","multi"]):
                if score=="multi" and "multi" in key: continue
                cols=["product"]+key
                values=permutation(sample,score,cols)
                scores.append(dict(scan=name,feature=score,strata="+".join(cols),
                                   mixed_strata=values[0],variable_strata=values[1],
                                   observed=values[2],at_least=values[3],ways=values[4]))
    output=[]
    for x in samples(div=True):
        x["chain"]=" | ".join(f"{i} {m} {f.written(a)}" for i,m,a in x["chain"])
        output.append(x)
    return {f"{key}.tsv":f.tsv(data) for key,data in [
        ("openings",output),("permutations",scores),("coverage",rawcoverage(xs)),
        ("unmarked",inverse()),("oils",count_oils())]}


def check():
    for key,content in report().items():
        assert (HERE/key).read_text()==content,key
    print("PASS first and later product signs")


if __name__=="__main__":
    if len(sys.argv)==2:
        for key,content in report().items():
            (Path(sys.argv[1])/key).write_text(content)
    else:
        check()
