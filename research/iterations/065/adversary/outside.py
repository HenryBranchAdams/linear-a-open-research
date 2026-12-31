"""Outside-site opportunities for the marked-grain switch."""
from collections import defaultdict,Counter
from pathlib import Path
import sys
import rows
import forecast as f
import sara as s

HERE=Path(__file__).resolve().parent


def report():
    docs=defaultdict(list)
    groups=defaultdict(Counter)
    for k,v in rows.TABLETS.items():
        if k.startswith(("HT","PE","ZA","KH105")):continue
        groups[v["site"]]["faces"]+=1
        docs[v["site"],rows.carrier(k)].append(k)
    pairs=[]
    for (site,o),ks in docs.items():
        g=groups[site]
        g["objects"]+=1
        ts=[t for k in ks for t in rows.TABLETS[k]["tokens"]]
        # Deliberately liberal. Include all possible constituents and
        # damaged tokens even if the corresponding amount has perished.
        chars={f.graph(c) for t in ts for c in t[1]}
        plain="AB120" in chars
        marked=bool(chars&s.MARKS["AB120"])
        oil=bool(chars&(s.MARKS["A302"]|{"A302"}))
        g["sara"]+=any(s.SARA in t[1] for t in ts)
        g["A578"]+="A578" in chars
        g["oil"]+=oil
        g["plain"]+=plain
        g["marked"]+=marked
        g["A578_oil"]+="A578" in chars and oil
        g["marked_oil"]+=marked and oil
        g["with_ambiguous"]+=(marked or "A597" in chars) and oil
        g["plain_oil"]+=plain and oil
        if (plain or marked or "A597" in chars) and oil:
            pairs.append(o)
    assert set(pairs)=={"KH61","ARKH3"}
    assert all(g["with_ambiguous"]==0 and g["A578"]==0 for g in groups.values())
    combined=sum(groups.values(),Counter())
    print("outside",len(groups),combined,sorted(pairs))
    return f.tsv([dict(site=k,**v) for k,v in sorted(groups.items())])


def check():
    assert (HERE/"outside.tsv").read_text()==report()


if __name__=="__main__":
    if len(sys.argv)>1:
        (Path(sys.argv[1])/"outside.tsv").write_text(report())
    else:
        check()
