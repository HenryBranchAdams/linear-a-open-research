"""C062, PY Ab. Fixed parser for the two separate prediction tasks."""
from pathlib import Path
from hashlib import sha256
import argparse
import copy
import json

HERE=Path(__file__).resolve().parent
A,B,U,P,G,H = "I1550063 I6303994 U2872818 I2444870 W6197183 W2903487".split()
GOODS={A,B}
PEOPLE={P,G,H}
CODES={A:"grain",B:"figs",U:"tenth",P:"women",G:"girls",H:"boys","W3518097":"place"}


def live(doc):
    return [z for line in doc["lines"] for z in line["tokens"]
            if "erased" not in z["flags"] and z["t"] not in {"divider","mark","vacat"}]


def codes(doc):
    obs={k:[] for k in PEOPLE|GOODS}
    others=[]
    for line in doc["lines"]:
        tokens=live({"lines":[line]})
        for i,t in enumerate(tokens):
            k=t["v"]
            if k not in obs:
                continue
            left=tokens[i-1] if i else None
            if k==P and left and left["t"]=="word":
                others.append([line["line"],left["v"],left["flags"]])
            j=i+1
            f=[]
            weak=bool(t["flags"])
            while j<len(tokens) and (tokens[j]["t"]=="number" or tokens[j]["v"]==U):
                weak |= bool(tokens[j]["flags"])
                f.append(tokens[j]["v"])
                j+=1
            if j<len(tokens) and tokens[j]["t"] in ("gap","trace"):
                weak=True
            typ="".join("u" if x==U else "n" for x in f)
            q=None
            if k in GOODS:
                if typ=="n":
                    q=10*f[0]
                if typ=="un":
                    q=f[1]
                if typ=="nun":
                    q=10*f[0]+f[2]
                if typ=="nn":
                    q=10*f[0]+f[1]
                    weak=True
            elif typ=="n":
                q=f[0]
            obs[k].append(dict(form=typ,values=f,amount=q,weak=weak))
    # A single unclassified count following a word immediately before
    # the first explicitly counted child, on the same electronic line.
    if not obs[P]:
        for line in doc["lines"]:
            t=live({"lines":[line]})
            for i in range(2,len(t)):
                if t[i]["v"] in (G,H) and t[i-1]["t"]=="number" and t[i-2]["t"]=="word" and t[i-2]["v"] not in PEOPLE:
                    q=t[i-1]["v"]
                    obs[P].append(dict(form="implicit",values=[q],amount=q,weak=True))
    return obs,others


def infer(doc):
    rows,labels=codes(doc)
    usable={k:l[0] for k,l in rows.items() if len(l)==1 and l[0]["amount"] is not None}
    m=usable[B]["amount"] if B in usable else None
    rev=usable[A]["amount"] if A in usable else None
    folk=[k for k in [P,G,H] if k in usable]
    population=None
    if P in usable:
        a=usable[P]["amount"]
        n=sum(usable[k]["amount"] for k in folk)-a
        population=dict(standard=2*a+n,adult3=3*a,adult2=2*a,single=a+n,double=2*(a+n))
    return dict(source=rows,labels=labels,mirror=m,reverse=rev,population=population,
                coverage=folk,role={t["v"]:CODES[t["v"]] for t in live(doc) if t["v"] in CODES})


def perturb(doc,targets):
    item=copy.deepcopy(doc)
    for line in item["lines"]:
        active=False
        for t in live({"lines":[line]}):
            if t["t"]=="number":
                if active:
                    t["v"]=923
            elif t["v"]!=U:
                active=t["v"] in targets
    return infer(item)


def run(held):
    f=HERE/("holdout.json" if held else "development.json")
    assert sha256(f.read_bytes()).hexdigest()+"  "+f.name in (HERE/"COMMITMENTS.sha256").read_text()
    data=json.loads(f.read_text())
    out={}
    for doc in data["documents"]:
        r=infer(doc)
        assert perturb(doc,{A})["mirror"]==r["mirror"]
        assert perturb(doc,{B})["reverse"]==r["reverse"]
        for key in ["coverage","population"]:
            assert perturb(doc,GOODS)[key]==r[key]
        out[doc["id"]]=r
    assert len(out)==(31 if held else 16)
    return dict(attribution=data["attribution"],objects=out)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--held",action="store_true")
    ap.add_argument("--save",action="store_true")
    args=ap.parse_args()
    res=run(args.held)
    line=json.dumps(res,sort_keys=True,ensure_ascii=False,indent=1)+"\n"
    dest=HERE/("predictions.json" if args.held else "training.json")
    if args.save:
        dest.write_text(line)
    else:
        assert line==dest.read_text()
    print(len(res["objects"]),"whole objects, mirrored and demographic forecasts verified")
