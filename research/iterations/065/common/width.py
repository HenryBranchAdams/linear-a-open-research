"""C065. Test missing KI-RO amounts against spellings and space."""
from collections import Counter
from io import StringIO
from pathlib import Path
import csv
import runpy
import sys

HERE=Path(__file__).resolve().parent
GAP="𐝫"
UNIT=tuple(chr(0x10107+i) for i in range(9))
VALUES={s:v for s,v in zip("𐝆𐝃𐝄𐝕",(4,2,1,6))}
SECOND={s:v for s,v in zip("𐝆𐝃𐝄𐝕𐝇",(2,4,3,6,1))}


def samples():
    docs=runpy.run_path(str(HERE.parents[1]/"061/corpus.py"))["reader"]()
    rows=[]
    for face,d in docs.items():
        if face in {"KH79","KH105"} or d["genre"]!="Tablet":
            continue
        t=[(i,x) for i,x,*_ in d["tokens"] if x!="\n"]
        for i,(slot,raw) in enumerate(t):
            token=raw.strip(GAP)
            if not token or not set(token)<=SECOND.keys():
                continue
            p=t[i-1][1] if i else ""
            n=p.strip(GAP)
            before=n in UNIT
            prefix=UNIT.index(n)+1 if before else "-"
            joined=before and not p.endswith(GAP) and not raw.startswith(GAP)
            more=i+1<len(t) and any(0x10740<=ord(c)<=0x10755 for c in t[i+1][1])
            mixed=any(0x10107<=ord(c)<=0x10133 or 0x10740<=ord(c)<=0x10755 for c in n)
            free=not (GAP in raw or more or (mixed and (not before or GAP in p)))
            rows.append(dict(face=face,slot=slot,
                             layer0=sum(VALUES[s] for s in token) if set(token)<=VALUES.keys() else "-",
                             layer1=sum(SECOND[s] for s in token),unbroken=int(free),
                             preceding=p or "-",whole=prefix,joined=int(joined),tail=raw,source=d["source"]))
    return rows


def describe(rows):
    for chart,goal,whole in ((0,5,3),(1,1,4)):
        f="layer"+str(chart)
        for kind in ["HT","else"]:
            t=[x for x in rows if x[f]!="-" and (x["face"].startswith("HT"))==(kind=="HT")
               and x["face"] not in ("HT93a","HT93b")]
            obs=[x for x in t if x["unbroken"]==1]
            scores=Counter(x[f] for x in obs)
            print(chart,kind,"tails by eighths",[scores[i] for i in range(1,8)])
            print([(x["face"],x["slot"],x["whole"],x["unbroken"]) for x in t if x[f]==goal])
            print("exact",sum(x[f]==goal and x["joined"] and x["whole"]==whole for x in obs))


L=[(205,74),(210,73),(320,55),(380,49)]
R=[(205,362),(210,360),(265,341),(300,306),(325,284),(350,259),(375,224),(400,205)]
JF=[[(18,0),(6,70),(62,46)],[(1,102),(19,87),(38,85),(45,92),(41,113),(39,175)],
    [(1,134),(42,126),(75,136)]]
F=[[(0,28),(18,2),(29,0),(38,7),(38,19),(29,44),(29,94)],[(0,46),(51,43)]]
K=[[(0,0),(60,3)],[(30,17),(28,49)]]
TALL={
    "three":[[(x,0),(x-2,40)] for x in (2,29,56)],
    "three2":[[(x,y),(x-2,y+40)] for x,y in ((2,0),(29,0),(2,66))],
    "four":[[(x,y),(x-2,y+40)] for x in (2,29) for y in (0,66)],
    "four93":[[(x,y),(x-10,y+48)] for x,y in ((18,1),(54,0),(10,69),(33,66))],
}


def at(data,y):
    for (i,x),(j,z) in zip(data,data[1:]):
        if i<=y<=j:
            return x+(z-x)*(y-i)/(j-i)
    raise ValueError(y)


def extent(paths):
    return max(x for v in paths for x,y in v),max(y for v in paths for x,y in v)


def field(paths,top):
    # Width in x is 6. Clearance is affine between adjacent boundary
    # samples or stroke vertices, so the endpoints suffice.
    if top+extent(paths)[1]>380:
        return None
    edges=set(v[0] for v in L+R)
    lo,hi=-1e4,1e4
    for line in paths:
        for (x,i),(z,j) in zip(line,line[1:]):
            points=[(x,i+top),(z,j+top)]
            if i!=j:
                for h in edges:
                    if min(i,j)<h-top<max(i,j):
                        points.append((x+(z-x)*(h-i-top)/(j-i),h))
            for a,b in points:
                lo=max(lo,at(L,b)+3-a)
                hi=min(hi,at(R,b)-3-a)
    return lo,hi


def places():
    rows=[]
    for ident,body in TALL.items():
        tails=[("JF",JF)] if ident.startswith("three") else [("K",K),("F",F)]
        for name,tail in tails+[("none",[])]:
            for pct in ([100,80,60] if tail else [100]):
                x0=extent(body)[0]+26
                figure=body+[[(x0+x*pct/100,y*pct/100) for x,y in line] for line in tail]
                for trial,starts in (("main",range(250,311)),("early",range(205,250))):
                    checks=[(n,field(figure,n)) for n in starts]
                    eligible=[(x[1]-x[0],i,x[0]) for i,x in checks if x is not None]
                    for margin in (0,20,40):
                        entry=dict(shape=ident,tail=name,percent=pct,trial=trial,pad=margin,
                                   width=extent(figure)[0]+6,height=extent(figure)[1],inside=len(eligible),
                                   fits=sum(d>=margin for d,i,v in eligible))
                        if eligible:
                            d,i,v=max(eligible)
                            entry.update(max_room=round(d-margin,3),left=round(v+margin,3),top=i)
                        else:
                            entry.update(max_room="-",left="-",top="-")
                        rows.append(entry)
    return rows


def table(rows):
    f=StringIO()
    w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter="\t",lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return f.getvalue()


if __name__=="__main__":
    assert __debug__ and sys.argv[1:] in ([],["--save"])
    tails=samples()
    describe(tails)
    layout=places()
    for f,data in (("tails.tsv",tails),("placement.tsv",layout)):
        p=HERE/f
        value=table(data)
        if sys.argv[1:]:
            p.write_text(value)
        else:
            assert p.read_text()==value
    print("Main 20",[(x["shape"],x["tail"],x["percent"],x["fits"]) for x in layout
                     if x["pad"]==20 and x["trial"]=="main"])
