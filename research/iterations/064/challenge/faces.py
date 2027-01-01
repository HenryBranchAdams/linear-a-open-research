"""Audit paired SigLA face dimensions without changing the frozen input."""
import argparse
from collections import Counter
from decimal import Decimal
import itertools
import json
from pathlib import Path
import re

from edges import SOURCE

HERE = Path(__file__).resolve().parent


def dim(row):
    values = re.findall(r"([0-9]+(?:\.[0-9]+)?)\s+cm\b",row["metadata_text"] or "")
    return [float(10*Decimal(v)) for v in values]


def classify(a,b):
    if len(a)!=3 or len(b)!=3:
        return "incomplete"
    if a==b:
        return "equal"
    if a[2]!=b[2]:
        return "thickness"
    if a[:2]==b[:2][::-1]:
        return "transpose"
    return "span"


def audit():
    docs = json.loads(SOURCE.read_text())["documents"]
    index = {d["document_face"]:d for d in docs}
    assert len(index)==len(docs)==802
    dims = {k:dim(row) for k,row in index.items()}
    pairs = {}
    for k in sorted(index):
        if k.endswith("a") and k[:-1]+"b" in index:
            stem = k[:-1]
            a,b = dims[k],dims[stem+"b"]
            item = {"site":k.split()[0],"a":a,"b":b,"status":classify(a,b)}
            if item["status"]!="equal":
                for suffix in ("a","b"):
                    key = stem+suffix
                    item[suffix+"_other_matches"] = [
                        n for n in sorted(index)
                        if n not in (k,stem+"b") and n.split()[0]==item["site"]
                        and len(dims[n])==3 and dims[n]==dims[key]]
                    item[suffix+"_source"] = index[key]["url"]
            pairs[stem] = item
    assert set(pairs)=={k[:-1] for k in index if k.endswith("b") and k[:-1]+"a" in index}
    by_status = Counter(row["status"] for row in pairs.values())
    statuses = {name:[k for k,r in pairs.items() if r["status"]==name] for name in sorted(by_status)}
    by_site = {}
    for group,items in itertools.groupby(sorted(pairs.values(),key=lambda d:d["site"]), key=lambda d:d["site"]):
        by_site[group] = dict(sorted(Counter(row["status"] for row in items).items()))
    assert sum(sum(counts.values()) for counts in by_site.values())==len(pairs)
    return {"records":len(index),"pair_count":len(pairs),
            "status_count":dict(sorted(by_status.items())),
            "site_counts":by_site,"stems":statuses,
            "exceptions":{k:r for k,r in pairs.items() if r["status"]!="equal"}}


if __name__=="__main__":
    assert __debug__
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args = parser.parse_args()
    result = audit()
    print("Paired entries",result["pair_count"],result["status_count"])
    for k,v in result["exceptions"].items():
        print(k,v["a"],v["b"])
    text = json.dumps(result,indent=1,ensure_ascii=False)+"\n"
    if args.out:
        with args.out.open("x") as f:
            f.write(text)
    else:
        assert (HERE/"faces.json").read_text()==text
