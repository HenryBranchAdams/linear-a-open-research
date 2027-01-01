"""C064. What may follow A303? Signs are categorical, with unresolved gaps."""
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import runpy
import sys
import unicodedata as u

HERE = Path(__file__).parent.resolve()
cf = runpy.run_path(str(HERE.parents[1]/"061/corpus.py"))
gap, dot = cf["GAP"], cf["DOT"]
data = cf["reader"]()
site = "Khania"
def code(c):
    return u.name(c,"?").split()[-1]


def L(x):
    return "".join(c for c in x if 0x10600 <= ord(c) <= 0x1073f)


def links():
    """Projected reader positions. A gap on either facing side censors a transition.

    A damaged token may still show what kind of mark comes next. Header,
    label and commodity roles play no part. The sign after A303 inside
    a group counts separately. Never skip an erasure, ruling or divider.
    """
    controls = {"A303","A624","A626","A627","AB030","AB120","AB131A","AB122","A100-102","A302","AB077"}
    for key, d in data.items():
        if d["genre"] != "Tablet" or key in {"KH79","KH105"}:
            continue
        t = d["tokens"]
        for n,x,alias,_,_ in t:
            chars = L(x)
            if not chars:
                continue
            assert t[n][0] == n
            for j,g in enumerate(chars):
                name = code(g)
                if name not in controls:
                    continue
                if len(chars)>1 and name not in ("A303","A626"):
                    continue
                k = n+1
                while k < len(t) and t[k][1]=="\n":
                    k += 1
                z = t[k][1] if k<len(t) else ""
                word = L(z)
                stem = len(chars)>1
                if stem:
                    edge = "initial" if j==0 else "final" if j==len(chars)-1 else "medial"
                else:
                    edge = "solo"
                if not z or z==gap or x.endswith(gap) or z.startswith(gap):
                    confidence = "open"
                elif gap in z+x or "[[" in x+z:
                    confidence = "outer"
                else:
                    confidence = "intact"
                if cf["amount"](z):
                    dest = "number" if any(0x10107<=ord(c)<=0x10133 for c in z) else "fraction"
                elif word:
                    dest = "label" if len(word)>1 else "single"
                else:
                    dest = "mark" if z and z!=gap else "absent"
                yield dict(face=key,carrier=cf["carrier"](key),site=d["site"],hand=d["hand_index"],
                           slot=n,sign=name,group=x,place=edge,following=z,offset=k if z else None,
                           type=dest,confidence=confidence,wrap=k-n-1,source=d["source"])


def study():
    hits=list(links())
    counts = defaultdict(Counter)
    matches=[]
    for r in hits:
        scope="KH" if r["site"]==site else "else"
        label=".".join([scope,r["sign"],r["place"],r["confidence"]])
        counts[label][r["type"]]+=1
        if r["sign"] in {"A303","A624","A626","A627"}:
            matches.append(r)
    spans=defaultdict(list)
    series="𐘾𐘳𐘙"
    for i in range(3):
        for j in range(i+1,4):
            part=series[i:j]
            for k,d in data.items():
                if d["genre"]!="Tablet" or k in {"KH79","KH105"}:
                    continue
                for n,x,*_ in d["tokens"]:
                    if part not in x:
                        continue
                    spans[part].append([k,n,x,x.strip(gap)==part])
    comp=[]
    for row in csv.DictReader((HERE.parent/"challenge/edges.tsv").open(),delimiter="\t"):
        if row["flags"]!="primary":
            continue
        key="KH"+row["draw"]
        fields=[(n,x) for n,x,*_ in data[key]["tokens"] if x!="\n"]
        comp.append([key,row["top"],fields[:3]])
    assert len(comp)==16
    return {"counts":dict(counts), "links":matches,"windows":dict(spans),
            "ranked_fragment_openings":comp}


def summary(study):
    for k,r in study["counts"].items():
        if k.endswith(".intact") or ".A30" in k or ".A626" in k:
            print(k,dict(r))
    for seq,s in study["windows"].items():
        print(seq,len(s),sum(x[-1] for x in s),sum(x[0].startswith("KH") for x in s))


if __name__=="__main__":
    assert __debug__
    r=study()
    out=HERE/"registers.json"
    txt=json.dumps(r,ensure_ascii=False,indent=1,sort_keys=True)+"\n"
    if sys.argv[1:]==["--save"]:
        out.write_text(txt)
    else:
        assert txt==out.read_text()
    summary(r)
