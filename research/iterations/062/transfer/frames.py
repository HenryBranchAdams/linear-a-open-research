"""C062. Project structural matches before testing any arithmetic.

The reader's sign aliases and its fraction proxies never establish equality.
Keep the measurements as original token numbers so every match is recoverable.
"""
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/"061"))
from corpus import reader, carrier, KIR, KUR, KI, GAP
from layout import fields, raw, units

TARGETS = KIR, KI, "𐘰", "𐘞𐘽", KUR


@dataclass(frozen=True)
class Field:
    kind: str
    index: int
    value: str
    num: int | None
    soft: bool


def parse(doc,weak):
    """Reject internal losses, damaged-only groups, and other editorial matter.
    A qualified amount still identifies a field in the permissive screen.
    Separate its scope from a legible integer. Never read an erased quantity.
    """
    for kind,n,parts in fields(doc):
        if kind==".":
            continue
        visible = [t for t in parts if "[[" not in str(t[2])]
        x = "".join(t[1] for t in visible)
        y = x.strip(GAP)
        qual = (len(visible)<len(parts) or x!=y or
                any(t[3]=="qualified_or_gap" for t in visible))
        ok = bool(y) and GAP not in y and (weak or not qual)
        if kind=="sign" and ok and all(0x10600<=ord(c)<=0x1073f for c in y):
            yield Field("w",n,y,None,qual)
        elif kind=="#" and ok and all(
                0x10107<=ord(c)<=0x10133 or 0x10740<=ord(c)<=0x1075f for c in y):
            yield Field("#",n,"",None if GAP in x else units(visible),qual)
        else:
            yield Field("!",n,"",None,True)


def patterns(seq):
    kinds = "".join(z.kind for z in seq)
    for j,field in enumerate(seq):
        if field.kind!="w":
            continue
        if kinds.startswith("ww#",j) and len(seq[j+1].value)==1:
            # W, A and amount. Retain repeats whether W was written before A or not.
            left = [i for i in range(j-1) if kinds.startswith("w#",i)
                    and seq[i].value==seq[j+1].value]
            yield "explicit", j, j+3, left
        if len(field.value)!=1:
            continue
        if kinds.startswith("w#w#",j):
            yield "implicit", j, j+4, []
        if kinds.startswith("w#w#w#",j):
            yield "three", j, j+6, []


def extract(data,weak=False):
    rows = []
    for face,doc in data.items():
        seq = list(parse(doc,weak))
        for name,i,j,left in patterns(seq):
            part = seq[i:j]
            values = [z.value for z in part if z.kind=="w"]
            if name=="explicit":
                values.reverse()
            tags = []
            for l in left:
                prior = seq[l-1] if l>0 and seq[l-1].kind=="w" else None
                tags.append(dict(token=seq[l].index, adjacent=l==i-2,
                                 qualified=any(z.soft for z in seq[l:l+2]),
                                 previous=prior.value if prior else None,
                                 interruption="!" in "".join(z.kind for z in seq[l+2:i])))
            rows.append(dict(face=face, record=carrier(face), frame=name, terms=values,
                             indices=[z.index for z in part], soft=any(z.soft for z in part),
                             earlier=tags, integers=[z.num for z in part if z.kind=="#"]))
    return rows


def support(rows):
    allpairs, near, anyprior, unmarked, adj = [defaultdict(set) for _ in range(5)]
    triples = defaultdict(list)
    for k,row in enumerate(rows):
        a,w,*tail = row["terms"]
        record = row["record"]
        if row["frame"]=="three":
            triples[w,tail[0]].append(k)
        elif row["frame"]=="implicit":
            adj[w,a].add(record)
        else:
            allpairs[w,a].add(record)
            for t in row["earlier"]:
                anyprior[w,a].add(record)
                if t["adjacent"]:
                    near[w,a].add(record)
                    if t["previous"] is None:
                        unmarked[w,a].add(record)
    out = {}
    for kind,c in (("immediate",near),("initial_unmodified",unmarked),("any_prior",anyprior)):
        for n,m in ((3,2),(1,1)):
            # Disjoint witnesses for each role exist iff both individual lower
            # bounds and the lower bound on their union hold.
            out[f"{kind}_{n}_{m}"] = sorted([w,a,b] for (w,a),s in allpairs.items()
                for (u,b),t in c.items() if u==w and a!=b and len(s)>=n
                and len(t)>=m and len(s|t)>=n+m)
    out["multi"] = {key:sum(len(w)>1 for w,_,_ in pairs) for key,pairs in out.items()}
    def summary(d):
        return [[w,a,sorted(s)] for (w,a),s in sorted(d.items()) if w in TARGETS or len(s)>=2]
    for name,d in (("explicit",allpairs),("renewed",near),("earlier",anyprior),("implicit",adj)):
        out[name] = summary(d)
    out["implicit_multi_items"] = []
    for w in sorted({u for u,a in adj}):
        x = {a:sorted(v) for (z,a),v in sorted(adj.items()) if z==w}
        if len(x)>1 and len({d for v in x.values() for d in v})>1:
            out["implicit_multi_items"].append([w,x])
    winners = []
    for (w,x),idx in sorted(triples.items()):
        if len(set(rows[i]["record"] for i in idx))>=2 or {w,x}=={KIR,"𐘰"}:
            winners.append([w,x,idx])
    out["repeated_or_target"] = winners
    whole = [i for i,r in enumerate(rows) if r["frame"]=="three" and None not in r["integers"]]
    equal = [[i,[j for j,n in enumerate(rows[i]["integers"]) if 2*n==sum(rows[i]["integers"])]]
             for i in whole]
    out["integer_partition"] = dict(complete=len(whole),equal=[p for p in equal if p[1]],
                                    eligible_objects=len({rows[i]["record"] for i in whole}))
    out["frames"] = dict(Counter(r["frame"] for r in rows))
    out["eligible"] = {f:len({r["record"] for r in rows if r["frame"]==f}) for f in out["frames"]}
    return out


def main(save):
    data = reader()
    result = {}
    for weak in (False,True):
        rows = extract(data,weak)
        if not weak:
            assert all(not r["soft"] for r in rows)
        # Destroy all numeric values without altering number/damage classes.
        # The set of structural matches must be identical.
        from copy import deepcopy
        dummy = deepcopy(data)
        for d in dummy.values():
            for t in d["tokens"]:
                t[1] = "".join("𐄉" if 0x10107<=ord(c)<=0x10133 or
                               0x10740<=ord(c)<=0x1075f else c for c in t[1])
        def censor(rr):
            return [{k:v for k,v in r.items() if k!="integers"} for r in rr]
        assert censor(rows)==censor(extract(dummy,weak))
        info = support(rows)
        print("permissive" if weak else "primary",info["frames"],info["integer_partition"])
        result["broad" if weak else "strict"] = dict(summary=info,rows=rows)
    out = HERE/"frames.json"
    packed = json.dumps(result,ensure_ascii=False,separators=(",",":"))+"\n"
    if save:
        out.write_text(packed)
    else:
        assert packed==out.read_text()


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--save",action="store_true")
    main(ap.parse_args().save)
