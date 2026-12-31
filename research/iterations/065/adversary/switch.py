"""Switch, plain-oil and unrelated equal-sum controls. See SWITCH_PLAN and OIL_PLAN."""
from collections import defaultdict,Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb,prod
from pathlib import Path
import sys
import rows
import sara as s
import forecast as f

HERE=Path(__file__).resolve().parent


def switches():
    for k,v in rows.d.items():
        ts,ps=s.postings(k)
        order=0
        for i,(z,m,a,j) in ps.items():
            if s.ROOT[m]!="AB120":continue
            order+=1
            chain=[]
            while j in ps:
                t,mt,b,j=ps[j]
                chain.append((t,mt,f.written(b)))
            has=any(mt in s.MARKS["A302"] for _,mt,_ in chain)
            nxt=ts[j] if j<len(ts) else None
            name=bool(nxt and rows.label(nxt) and not s.sign(nxt))
            start=nxt[2] or nxt[1] if nxt else "end"
            renewed=ps.get(j+1)
            actual=next((row for p,row in ps.items() if p>=j and s.ROOT[row[1]]=="AB120"),None)
            yield dict(face=k,slot=z,object=rows.carrier(k),hand=v["hand_index"] or k,
                   grain=m,quantity=f.written(a),first=int(order==1),
                   prior_sara=int(any(t[1]==s.SARA for t in ts[:i])),
                   oil=int(has),chain=" | ".join(f"{x} {y} {w}" for x,y,w in chain),
                   next=start,label=int(name),sara=int(bool(nxt and nxt[1]==s.SARA)),
                   following=renewed[1] if renewed else "",
                   next_grain=actual[1] if actual else "",next_amount=f.written(actual[2]) if actual else "")


def chance(xs,hand_key):
    """All assignments with as many hits as observed. Here A578 iff a SA-RA₂ switch."""
    groups=defaultdict(list)
    for x in xs:
        assert x["sara"]==(x["grain"]=="A578")
        groups[x[hand_key] if hand_key else "all"].append(x)
    return prod(comb(len(g),sum(x["sara"] for x in g)) for g in groups.values())


def support():
    groups=[]
    for k,v in rows.d.items():
        ts,ps=s.postings(k)
        chains={}
        for i,(z,m,a,j) in ps.items():
            if i not in chains:
                chains[i]=z
            if j in ps:
                chains[j]=chains[i]
            if s.ROOT[m]!="A302":continue
            # A formal sum in whole units and uninterpreted fraction signs.
            # On the second pass give J and E their working numerical values.
            symbols=Counter()
            for token in a:
                n=f.count((token,))
                if n is None:
                    for c in token:
                        symbols[f.graph(c)]+=1
                else: symbols["1"]+=n
            groups.append(dict(face=k,object=rows.carrier(k),slot=z,sign=m,
                block=(k,sum(1 for t in ts[:i] if t[1]=="—")),
                chain=(k,chains[i]),amount=f.written(a),symbols=symbols))
    return groups


def repr_sum(symbols,working):
    out=symbols.copy()
    if working:
        out["1"]+=F(out.pop("J",0),2)+F(out.pop("E",0),4)
    return out


def controls():
    data=support()
    for row in data:
        for scope in ["chain","block","face","object"]:
            options=[r for r in data if r is not row and r[scope]==row[scope] and r["sign"]!="A302"]
            if not options:continue
            def key(r):
                return r["face"]+"."+str(r["slot"])
            for working in [False,True]:
                hits=[]
                for size in range(1,len(options)+1):
                    for co in combinations(options,size):
                        syms=sum((r["symbols"] for r in co),Counter())
                        if repr_sum(syms,working)==repr_sum(row["symbols"],working):
                            hits.append(co)
                yield dict(face=row["face"],slot=row["slot"],sign=row["sign"],amount=row["amount"],
                    scope=scope,working=int(working),others=len(options),ways=2**len(options)-1,
                    matches=len(hits),multi=sum(len(g)>1 for g in hits),full=int(options in [list(g) for g in hits]),
                    solutions=" | ".join("+".join(key(r) for r in g) for g in hits))


def report():
    xs=list(switches())
    focus=[x for x in xs if x["oil"]]
    true=[x for x in focus if x["sara"]]
    assert [x["face"] for x in true]==["HT18","HT28a","HT101"]
    assert [x["following"] for x in true]==["AB120","A608","AB120"]
    assert all(x["next_grain"]=="AB120" for x in true)
    assert {F(int(x["next_amount"]),int(x["quantity"])) for x in true}=={F(1,2),F(1),F(41,40)}
    alternatives=[focus,[x for x in focus if x["label"]],[x for x in focus if x["first"]],
                  [x for x in focus if not x["prior_sara"]],
                  [x for x in focus if x["first"] and not x["prior_sara"]]]
    for alt in alternatives:
        print(len(alt),[chance(alt,key) for key in [None,"hand","object"]])
    assert [chance(focus,key) for key in [None,"hand","object"]]==[220,9,3]
    oils=s.count_oils()
    for purpose in ("all","AB120","wider","earlier","full_label"):
        relevant=[z for z in oils if (purpose=="all" or purpose=="AB120" and z["immediate"]=="AB120"
             or purpose=="wider" and z["immediate"] or purpose=="earlier" and z["earlier"]
             or purpose=="full_label" and z["complete_label"])]
        print(purpose,Counter((z["sara"],z["sign"]=="A302") for z in relevant))
    vals=list(controls())
    for collective in [0,1]:
        for name in ["chain","block","face","object"]:
            sample=[q for q in vals if q["scope"]==name and q["working"]==collective]
            print(collective,name,len(sample),sum(q["ways"] for q in sample),
                  sum(q["multi"]>0 for q in sample),sum(q["multi"] for q in sample))
    return {"switch.tsv":f.tsv(xs),"subsets.tsv":f.tsv(vals)}


def check():
    for name,contents in report().items():
        assert (HERE/name).read_text()==contents,name
    print("PASS switches and oil subsets")


if __name__=="__main__":
    if len(sys.argv)>1:
        for name,contents in report().items():
            (Path(sys.argv[1])/name).write_text(contents)
    else:
        check()
