"""Terminal sign control. One object per stratum, with editorial alternatives."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from pathlib import Path
import sys
import scan as s

HERE=Path(__file__).resolve().parent
P=s.r.carrier
G=s.G
GROUPS=("Tablet","Roundel")

def object_codes():
    return {P(k) for k,ts in s.FACES.items()
            if any(s.is303(t) and not s.edge(t) for t in ts)}

def extract(ht=True,edge=False):
    codes=object_codes()
    for k,ts in s.FACES.items():
        v=s.D[k]
        if k.startswith("HT")!=ht or v["genre"] not in GROUPS:continue
        for i,t in enumerate(ts):
            if not s.sign(t) or (s.edge(t) and not edge) or s.is303(t):continue
            w=t[1].strip(G)
            if len(w)<2:continue
            # Keep any-direction cross-object presence apart from immediate order.
            whole=P(k) in codes
            if v["genre"]=="Tablet":
                local=(i+2<len(ts) and ts[i+1][3]=="integer" and s.is303(ts[i+2])
                       and not s.edge(ts[i+2]))
            else:
                # GORILA II pp.76-78. The objects with *303 in
                # the group have only one other face starting with *303.
                # A625 on 3017 counts by the first of the two components.
                local=(k=="HTWc3015" and t[0]==0) or (k=="HTWc3017" and t[0] in (0,2))
                if ht and whole:assert k in ("HTWc3015","HTWc3016","HTWc3017","HTWeWc3020")
                if not ht:local=None
            yield dict(face=k,obj=P(k),genre=v["genre"],slot=t[0],word=s.sign(t),
                       start=s.f.graph(w[0]),end=s.f.graph(w[-1]),
                       middle="A306" in (s.f.graph(c) for c in w[1:-1]),whole=whole,local=local)

def stats(rows,field="end"):
    out=defaultdict(lambda:defaultdict(lambda: [None,False,False]))
    for q in rows:
        r=out[q[field]][q["obj"]]
        r[0]=q["genre"]
        r[1]|=q["whole"]
        r[2]|=bool(q["local"])
    yield ("sign","tablets","roundels","broad","local","objects")
    for x,group in sorted(out.items()):
        counts=Counter(r[0] for r in group.values())
        yield (x,counts["Tablet"],counts["Roundel"],sum(r[1] for r in group.values()),
               sum(r[2] for r in group.values()),",".join(sorted(group)))

def opportunities(rows):
    for genre in GROUPS:
        g=[q for q in rows if q["genre"]==genre]
        obj={q["obj"] for q in g}
        byend={(q["end"],q["obj"]) for q in g}
        hits={k:sum(any(q[k] for q in g if q["obj"]==o and q["end"]==e)
                    for e,o in byend) for k in ("whole","local")}
        print(genre,len(obj),"terminal assignments",len(byend),hits,
              "local hits",[(q["face"],q["slot"],q["word"]) for q in g if q["local"]])

def conditioned(rows):
    # Restrict tablets to actual visible slots. Restrict roundels to
    # GORILA II pp.73–78 with a face-a field and face-b observation.
    for single in (False,True):
        seen={}
        for q in rows:
            if q["genre"]!="Tablet": continue
            ts=s.FACES[q["face"]]
            i=next(i for i,t in enumerate(ts) if t[0]==q["slot"])
            if (i+2>=len(ts) or ts[i+1][3]!="integer" or not s.sign(ts[i+2])
                or s.edge(ts[i+2]) or (single and len(ts[i+2][1])!=1)):continue
            key=q["end"],q["obj"]
            seen[key]=q["local"] or seen.get(key,False)
        assert len(seen)==(29 if single else 154) and sum(seen.values())==3
    two_sides={"HTWc30"+str(i).zfill(2) for i in (4,5,6,8,9,12,14,15,16,17)}|{"HTWeWc3020"}
    r=[q for q in rows if q["face"] in two_sides and (q["slot"]==0 or q["face"]=="HTWc3017")]
    assert len(r)==12 and sum(t["local"] for t in r)==3
    assert len({q["face"] for q in r})==11
    # The two segmentations differ on the count of eligible endings
    # on 3017. Both keep A306 final. A625 vs two-component analysis
    # can remove both local 3017 hits if an independent mark is required.
    merged=[q for q in r if q["face"]!="HTWc3017" or q["slot"]==2]
    assert len(merged)==11 and sum(t["local"] for t in merged)==2
    print("one tablet and one roundel, independent slot null",
          F(3*3,29*12),F(3*2,29*11))

def verify():
    for ht,edge in [(True,False),(True,True),(False,False),(False,True)]:
        rows=list(extract(ht,edge))
        print("HT" if ht else "outside","edge",edge)
        end=list(stats(rows))[1:]
        eq=[t for t in end if t[1]+t[2]==2]
        strat=[t for t in eq if t[1]==t[2]]
        print("end",len(end),"equal exposure",len(eq),"both broad",[(i[0],i[4]) for i in eq if i[3]==2],
              "stratified",[(i[0],i[3],i[4]) for i in strat])
        print("306",[(e["face"],e["word"],e["whole"],e["local"]) for e in rows
                     if e["start"]=="A306" or e["middle"] or e["end"]=="A306"])
        if ht and not edge:
            opportunities(rows)
            conditioned(rows)
            assert len(end)==69 and len(eq)==13 and len(strat)==1
            assert [i[0] for i in eq if i[3]==2]==["A306"]
            out=list(stats(rows))
            txt=s.render(" ".join(out[0]),out[1:])
            if len(sys.argv)>1:(Path(sys.argv[1])/"endings.tsv").write_text(txt)
            else:assert (HERE/"endings.tsv").read_text()==txt
            assert [w for w in strat if w[0]=="A306"]==[("A306",1,1,2,2,"HT94,HTWc3017")]
    # HT 94a.4. If the four of KH 11 and eleven produce B and DD
    # of the same thing at the same rate, D=11B/8.
    b=F(1,5)
    assert 11*b/8==F(11,40)>F(1,4)
    d=F(1,4)
    assert 8*d/11==F(2,11)
    assert 60*(1-8*d/11)-48==F(12,11)

if __name__=="__main__":verify()
