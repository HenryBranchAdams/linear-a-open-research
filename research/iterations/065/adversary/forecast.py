"""Retrospective register and changed-commodity controls from NEW and CHANGE."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import csv
import io
import sys
import unicodedata as ud
import rows

T = rows.TABLETS
ROOT = Path(__file__).resolve().parent
FAMILY = {"AB120","AB120B","A517","A555","A597"}|{"A"+str(i) for i in range(573,587)}


def graph(s):
    return ud.name(s,"").split(" ")[-1]


def grain(token):
    return any(graph(c) in FAMILY for c in token)


def count(a):
    if not a or len(a)!=1 or not all(0x10107<=ord(c)<=0x10133 for c in a[0]):
        return None
    return sum(int(ud.numeric(c)) for c in a[0])


def written(a):
    def component(x):
        val=count((x,))
        return str(val) if val is not None else "".join(graph(s) or "?" for s in x)
    return " ".join(component(x) for x in a)


def reaches(a,m):
    # Proper fractional tail. Only integer mode m is used, so knowing
    # whether a posting qualifies requires no exact fraction chart.
    return (count(a[:1]) or 0)>=m


def active(div=False,no_grain_labels=False):
    return {k:[r for r in rows.rows(k,div=div)
               if r[-1] and not (no_grain_labels and grain(r[1]))] for k in T}


def endrow(k,i,face):
    # Only on sections delimited by a face edge or explicit rule.
    ts=T[k]["tokens"]
    limits=[-1]+[j for j,w,*_ in ts if w=="—"]+[len(ts)]
    lo=max(j for j in limits if j<i)
    hi=min(j for j in limits if j>i)
    if any(t[3] in ("qualified_or_gap","other_edition_mark") for t in ts[lo+1:hi]):
        return None
    local=[a for a,*_ in face if lo<a<hi]
    if len(local)<2:
        return None
    return i==max(local)


def predictions(div=False,no_grain_labels=False):
    faces=active(div,no_grain_labels)
    objects=defaultdict(list)
    for k,rs in faces.items():
        if rs:
            objects[rows.carrier(k)].append(k)
    by_label={o:{w for k in ks for i,w,t,a in faces[k]} for o,ks in objects.items()}
    goods={o:any(grain(t[1]) for k in ks for t in T[k]["tokens"]) for o,ks in objects.items()}
    for source,ks in objects.items():
        if len(ks)!=2: continue
        prior=defaultdict(dict)
        mode=rows.unique_mode(a for k in ks for _,_,_,a in faces[k])
        lot=count(mode)
        for k in ks:
            for _,w,_,a in faces[k]:
                prior[w].setdefault(k,a)
        for target,ts in objects.items():
            if target==source or T[ks[0]]["site"]!=T[ts[0]]["site"]: continue
            overlap=len(by_label[source]&by_label[target])
            if not overlap or len(by_label[target])<2: continue
            for k in ts:
                for i,w,t,a in faces[k]:
                    n=len(prior[w])
                    cap=None
                    if lot and n==2:
                        cap=lot*sum(reaches(j,lot) for j in prior[w].values())
                    local=rows.unique_mode(x for j,_,_,x in faces[k] if j!=i)
                    final=endrow(k,i,faces[k])
                    actual=count(a)
                    yield dict(source=source,target=target,face=k,slot=i,overlap=overlap,
                              ht=int(source.startswith("HT")),grain=int(goods[source] and goods[target]),
                              amount=written(a),lot=lot,prior=n,constant=int(actual==lot) if lot else None,
                              register=int(actual==max(1,n)*lot) if lot else None,
                              double=int(actual==lot*2) if lot else None,
                              cap=int(actual==cap) if cap is not None else None,
                              terminal=int(actual==(1 if final else 2)*lot) if lot and final is not None else None,
                              mode=int(local==a) if local else None)


def pair(x):
    return x["source"],x["target"]


def totals(frame):
    pairs=defaultdict(list)
    forecasts=defaultdict(set)
    for x in frame:
        pairs[pair(x)].append(x)
        if x["lot"]:
            forecasts[x["face"],x["slot"]].add(x["lot"]*max(1,x["prior"]))
    def score(key,rs):
        valid=[x[key] for x in rs if x[key] is not None]
        return sum(valid),len(valid)
    result=dict(pairs=len(pairs),rows=len(frame),abstain=sum(not v[0]["lot"] for v in pairs.values()),
                full=sum(all(x["register"] for x in v) for v in pairs.values()),
                conflicts=(sum(len(v)>1 for v in forecasts.values()),len(forecasts)))
    for n in range(3):
        result["seen"+str(n)]=score("register",[x for x in frame if x["prior"]==n])
    for key in ("register","constant","double","cap","terminal","mode"):
        result[key]=score(key,frame)
    result["new_double"]=score("double",[x for x in frame if x["prior"]==0])
    return result


def changed(div=False, singles=False, inherit=False):
    """Direct label, optional divider, AB120 form, complete amount."""
    out=[]
    for k,v in rows.d.items():
        tokens=v["tokens"]
        for i,t in enumerate(tokens):
            if not rows.label(t) and not (singles and t[3]=="other_sign_group" and len(t[1])==1):
                continue
            j=i+1
            if div and j<len(tokens) and tokens[j][1]=="𐄁":
                j+=1
            mark=None
            if j<len(tokens) and grain(tokens[j][1]) and tokens[j][3] in ("other_sign_group","pictogram_proxy"):
                mark=tokens[j][1]
                j+=1
            elif inherit and k in ("HT86a","HT95a") and i in {r[0] for r in rows.rows(k)}:
                mark="𐙉" if k=="HT95a" else "𐛷" if i<16 else "𐛳"
            if not mark or j>=len(tokens) or tokens[j][3] not in ("integer","fraction_group"):
                continue
            end=j+1
            if end<len(tokens) and tokens[end][3]=="fraction_group":
                end+=1
            if end<len(tokens) and tokens[end][3]!="delimiter":
                continue
            out.append((k,i,t[1],mark,tuple(a[1] for a in tokens[j:end])))
    return out


def newmarks(sample):
    table=Counter()
    pairs=[(a,b) for a,b in combinations(sample,2) if rows.carrier(a[0])!=rows.carrier(b[0])]
    eligible={tuple(sorted((rows.carrier(a[0]),rows.carrier(b[0])))) for a,b in pairs if a[2]==b[2]}
    same=[]
    for a,b in pairs:
        scope=tuple(sorted((rows.carrier(a[0]),rows.carrier(b[0]))))
        tags=["matched"] if a[2]==b[2] else (["unmatched","local"] if scope in eligible else ["unmatched"])
        if a[2]==b[2]:
            same.append((a[0],a[1],b[0],b[1],rows.WORDS.get(a[2],a[2])))
        for tag in tags:
            table[tag,"pairs"]+=1
            table[tag,"mark"]+=a[3]!=b[3]
            table[tag,"amount"]+=a[4]!=b[4]
            table[tag,"both"]+=a[3]!=b[3] and a[4]!=b[4]
    summary={k:tuple(table[k,i] for i in ("pairs","mark","amount","both"))
             for k in ("matched","local","unmatched")}
    return summary,same


def tsv(data):
    f=io.StringIO()
    w=csv.DictWriter(f,fieldnames=list(data[0]),delimiter="\t",lineterminator="\n")
    w.writeheader()
    w.writerows(data)
    return f.getvalue().replace('\t\n','\t""\n')


def report():
    frame=list(predictions())
    by_pair=defaultdict(list)
    for r in frame:
        by_pair[pair(r)].append(r)
    table=[]
    for (source,target),data in sorted(by_pair.items()):
        head=data[0]
        fields={k:head[k] for k in ("source","target","overlap","grain","lot")}
        for k,v in totals(data).items():
            if k not in ("conflicts","pairs","abstain"):
                fields[k]=f"{v[0]}/{v[1]}" if isinstance(v,tuple) else v
        table.append(fields)
    discovery=totals(by_pair["HT95","HT86"])
    assert discovery["register"]==(6,6) and discovery["double"]==(5,6)
    ext=[r for r in frame if r["ht"] and pair(r)!=("HT95","HT86")]
    for overlap,spec in [(3,(6,83,22,83,23)),(2,(12,139,25,139,26)),(1,(99,719,126,539,128))]:
        data=[r for r in ext if r["overlap"]>=overlap]
        n=totals(data)
        assert (n["pairs"],n["rows"],*n["register"],n["constant"][0])==spec
        print("HT outside discovery",overlap,n)
        if overlap==3:
            assert n["seen0"]==(20,58) and n["new_double"]==(5,58)
            assert n["seen2"]==(0,3) and n["cap"]==(1,3)
    print("outside HT",totals([r for r in frame if not r["ht"]]))
    print("co-occurrence",totals([r for r in ext if r["grain"]]))
    for options in ({"div":True},{"no_grain_labels":True}):
        other=[r for r in predictions(**options) if pair(r)!=("HT95","HT86") and r["ht"]]
        print(options,"primary",totals([r for r in other if r["overlap"]>=3]))
        print(options,"grain",totals([r for r in other if r["grain"]]))
    sample=changed()
    chart=[dict(face=k,slot=i,label=rows.WORDS.get(w,w),mark="+".join(graph(t) for t in m),
                amount=written(a)) for k,i,w,m,a in sample]
    primary,paired=newmarks(sample)
    assert primary=={"matched":(22,1,20,1),"local":(33,17,30,15),"unmatched":(241,132,221,120)}
    assert Counter(r[-1] for r in paired)=={"DA-ME":1,"SA-RA₂":21}
    print("changed product controls",primary)
    for options in ({"div":True},{"singles":True},{"inherit":True}):
        print(options,newmarks(changed(**options))[0])
    return {"controls.tsv":tsv(table),"grain.tsv":tsv(chart)}


def check():
    for name,contents in report().items():
        assert contents==(ROOT/name).read_text(),name
    print("PASS label transfer and grain controls")


if __name__=="__main__":
    if len(sys.argv)==2:
        for name,contents in report().items():
            (Path(sys.argv[1])/name).write_text(contents)
    else:
        check()
