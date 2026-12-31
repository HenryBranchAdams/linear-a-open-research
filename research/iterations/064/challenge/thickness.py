"""Check the granularity and discriminatory power of published thicknesses.

The original catalogue field is a reported thickness, measured location
unknown. No assumption about a local cross-section enters these counts.
"""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

from edges import grouping, records, site

HERE=Path(__file__).resolve().parent


def inventory():
    data,_=records()
    objects = {grouping(k):v for k,v in data.items() if k not in ("7b","93b","97b","79")}
    assert len(objects)==101
    groups={"all":objects,
            "Katre73":{k:v for k,v in objects.items() if site(k)=="Katre73"},
            "1_KH":{k:v for k,v in objects.items() if v["hand"]=="1"},
            "2_KH":{k:v for k,v in objects.items() if v["hand"]=="2"}}
    result={}
    for label,rows in groups.items():
        t={k:obs["dims_mm"][2] for k,obs in rows.items()}
        hist=Counter(t.values())
        total=len(t)*(len(t)-1)//2
        widths=Counter(abs(a-b) for a,b in combinations(t.values(),2))
        assert sum(widths.values())==total
        assert widths[0]==sum(n*(n-1)//2 for n in hist.values())
        # An analytic count over unique thickness bins.
        assert sum(widths[d] for d in widths if 0<d<=1)==sum(
            hist[a]*hist[b] for a,b in combinations(hist,2) if abs(a-b)<=1)
        result[label]={"n":len(t),"objects_by_mm":dict(sorted(hist.items())),
                       "unordered_pairs":total,"pair_delta_mm":dict(sorted(widths.items())),
                       "within_one":sum(n for d,n in widths.items() if d<=1)}
    assert result["Katre73"]["n"]==66
    assert [objects[k]["dims_mm"][2] for k in ("22","41","29")]==[8,9,10]
    assert data["79"]["dims_mm"][2]==7 and data["79+89"]["dims_mm"][2]==9
    return result


if __name__=="__main__":
    assert __debug__
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    results=inventory()
    for k,v in results.items():
        print(k,v["n"],"objects,",v["within_one"],"/",v["unordered_pairs"],"pairs within 1 mm")
    text=json.dumps(results,indent=1)+"\n"
    if args.out:
        with args.out.open("x") as f:
            f.write(text)
    else:
        assert (HERE/"thickness.json").read_text()==text
