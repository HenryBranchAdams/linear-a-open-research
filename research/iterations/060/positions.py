"""Retrospective out-of-panel position diagnostic from C058. See BRIEF.md."""
from pathlib import Path
import json, sys, re, itertools, csv
from fractions import Fraction as F
from collections import Counter
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'056'))
from cases import Study

def record(file):return json.loads((here.parent/file).read_bytes())
ref=record("058/results.json")
data=record("055/verify/index.json")
panels={k:next(c for c in ref[k]["cases"] if c["pairs"]) for k in ("A","KN")}
def panel_words(k):
    d=panels[k]
    return set(d["quartet"]+sum(d["pairs"],[]))
anchors=ref["fixed_over_all_maps"]
def base(s): return re.sub(r'(?<=\d)[ab]$','',s.replace(' ',''))
def samples():
    with (here.parent/'055/names/shapes.tsv').open() as stream:
        rows=[(base(r["id"]),r["object"],r["signs"].replace(' ','-')) for r in csv.DictReader(stream,delimiter="\t")]
    ban={i for i,g,w in rows if w in panel_words("A")}|{base("HTZb158b")}
    a=[r for r in rows if r[0] not in ban]
    groups={"A":a,"tablets":[r for r in a if r[1]=="Tablet"],
            "outside_HT":[r for r in a if not r[0].startswith("HT")],
            "HT":[r for r in a if r[0].startswith("HT")]}
    excluded={"A":sorted(ban)}
    for site in ("KN","PY"):
        rows=[(r[0],site,w.upper()) for w,tags in data["data"][site].items() if w.count("-")>=2 for r in tags]
        ban={i for i,_,w in rows if w in panel_words("KN")}
        excluded[site]=sorted(ban)
        groups[site]=[r for r in rows if r[0] not in ban]
    return groups,excluded

def counts(words):
    seq=[w.split('-') for w in sorted(words)]
    initial=Counter(w[0] for w in seq)
    total=Counter(s for w in seq for s in w)
    return {s:(initial[s],n) for s,n in sorted(total.items())}
def compare(stats,u,v):
    if u not in stats or v not in stats:return None
    diff=F(*stats[u])-F(*stats[v])
    return (diff>0)-(diff<0)
def stability(rows,u,v):
    counts0=counts({w for _,_,w in rows})
    versions=Counter()
    for id0 in sorted({i for i,g,w in rows if u in w.split("-") or v in w.split("-")}):
        sample=counts({w for i,_,w in rows if i!=id0})
        versions[str(compare(sample,u,v))]+=1
    return {"first_total":[counts0.get(u),counts0.get(v)],"order":compare(counts0,u,v),
            "delete_one_relevant":dict(versions)}

def concordance(X,Y,key):
    out=Counter()
    for u,v in itertools.combinations(sorted(key),2):
        l=compare(X,key[u],key[v])
        r=compare(Y,u,v)
        out["missing" if l is None or r is None else "tie" if not l*r else "agree" if l==r else "reverse"]+=1
    return dict(out)

def large_gaps(tables):
    # Post-hoc challenge. Exclude both focal signs throughout these controls.
    label={s.upper():v[0] for s,v in data["signs"].items()
           if len(v)==1 and s.upper() not in ("A","SU")
           and min(tables[k].get(v[0] if k=="A" else s.upper(),(0,0))[1]
                   for k in ("A","KN","PY"))>=5}
    def initial(s):return F(*tables["A"][s])
    gap=initial("AB008")-initial("AB058")
    comparisons=[]
    for x,y in itertools.permutations(sorted(label),2):
        diff=initial(label[x])-initial(label[y])
        if diff<F(1,2):continue
        comparisons.append([x,y,str(diff),compare(tables["KN"],x,y),compare(tables["PY"],x,y)])
    allowed=[]
    for s in sorted(label.keys()|{"SU"}):
        if all(compare(tables[w],"A",s)==1 for w in ["KN","PY"]):
            allowed.append(s)
    return dict(gap=str(gap),control_signs=len(label),at_least_target=sum(
        F(row[2])>=gap for row in comparisons),over_half=comparisons,
        agree_both=sum(row[3:]==[1,1] for row in comparisons),
        reverse_both=sum(row[3:]==[-1,-1] for row in comparisons),
        possible_lower_ranked=allowed)

def readout(out):
    rows,banned=samples()
    tables={k:counts({w for _,_,w in rr}) for k,rr in rows.items()}
    contrasts={}
    for k,rr in rows.items():
        contrasts[k]={"types":len({w for _,_,w in rr})}
        for n,(u,v) in enumerate([("A","SU"),("WA","RI")]):
            if k not in ("PY","KN"):
                u,v=data['signs'][u.lower()][0],data['signs'][v.lower()][0]
            contrasts[k][("initial","third")[n]]=stability(rr,u,v)
    checks={}
    for k in ["A","tablets","outside_HT","HT"]:
        for site in ["KN","PY"]:
            a,b=tables[k],tables[site]
            broad={s.upper():v[0] for s,v in data['signs'].items() if len(v)==1
                   and a.get(v[0],(0,0))[1]>=5 and b.get(s.upper(),(0,0))[1]>=5}
            checks[k+"_"+site]={"fixed":concordance(a,b,anchors),
                           "chart_n":len(broad),"chart":concordance(a,b,broad)}
    # Choose independently between the two A and two Knossos completions.
    # 0 means AB008 or A, 1 means AB058 or SU. The order prior on the two
    # initial signs supposes an injective pairing even of the unused alternative.
    A=[p[0].split('-')[0] for p in panels['A']['pairs']]
    B=[p[0].split('-')[0] for p in panels['KN']['pairs']]
    assert A==['AB008','AB058'] and B==['A','SU']
    study=Study(out,"a b")
    base0=dict(A_choice="(or (= a 0) (= a 1))",B_choice="(or (= b 0) (= b 1))")
    for k in ['A','tablets','outside_HT','HT']:
        for site in ['KN','PY']:
            o=compare(tables[k],*A)
            p=compare(tables[site],*B)
            if not o or not p:continue
            clause="(= a b)" if o==p else "(not (= a b))"
            for av,bv in itertools.product(range(2),repeat=2):
                key=f"{k}_{site}_{av}{bv}"
                panel0=dict(base0,groupA=f"(= a {av})",groupB=f"(= b {bv})")
                study.test(key+"_free",panel0,"sat")
                fit=((av==bv)==(o==p))
                study.test(key+"_ordered",dict(panel0,order=clause),"sat" if fit else "unsat",not fit)
    study.save()
    (out/"profiles.json").write_text(json.dumps(dict(banned=banned,contrasts=contrasts,controls=checks,gap_test=large_gaps(tables)),indent=2)+"\n")
    for k,r in contrasts.items():print(k,r['types'],r['initial'],r['third'])
    print(checks["A_KN"],checks["A_PY"])
if __name__=="__main__":readout(Path(sys.argv[1]))
