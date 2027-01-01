"""Post-selection control on every 67 neighbour in an intact window of three."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations
import sys

from triple import FORMS, rows, site
from ki import HERE, write


def objects():
    signs, labels = defaultdict(set), {}
    for row in rows():
        layer,_,obj,_,seq,family,*_=row
        if layer!="source" or "?" in seq or FORMS[family] not in ("pithos","table","jar"):
            continue
        w=seq.split("-")
        idx=w.index("67")
        for i in (idx-1,idx+1):
            if 0<=i<3:
                signs[obj].add(w[i])
        labels[obj]=FORMS[family]=="table"
    assert len(labels)==10 and sum(labels.values())==5
    return signs,labels


def test(mode):
    signs,labels=objects()
    if mode=="formula":
        key=lambda obj:"one" if labels[obj] else obj
    elif mode=="site_formula":
        key=lambda obj:"PK_table" if labels[obj] and site(obj)=="PK" else obj
    else:
        key=lambda obj:obj
    units={key(obj) for obj in labels}
    tables={key(obj) for obj,v in labels.items() if v}
    loc={key(obj):site(obj) for obj in labels}
    if mode=="formula":
        loc["one"]="pooled"
    support=defaultdict(set)
    for obj,seen in signs.items():
        for char in seen:
            support[char].add(key(obj))
    assert len(support)==8
    sites=lambda objs:Counter(loc[obj] for obj in objs)
    proposals=[(a,b) for a,b in permutations(sorted(support),2)
               if len(sites(support[a]))>=2 and len(sites(support[b]))>=2
               and support[a].isdisjoint(support[b])]
    design=[(a,",".join(sorted(support[a])),len(sites(support[a]))) for a in sorted(support)]
    score=[]
    for scope in ("free","within_site"):
        null=[set(c) for c in combinations(sorted(units),len(tables))
              if scope=="free" or sites(c)==sites(tables)]
        hits=[y for y in null if any(support[a]<=y and support[b].isdisjoint(y)
                                    for a,b in proposals)]
        score.append([mode,scope,len(units),len(proposals),len(null),len(hits),
                      str(Fraction(len(hits),len(null))) if proposals else "-"])
        assert (tables in hits)==bool(proposals)
    return design,score


def run():
    ledger=[["grouping","neighbour","support","n_sites"]]
    grid=[["grouping","shuffle","units","ordered_pairs","allocations","perfect","fraction"]]
    for mode in ("objects","site_formula","formula"):
        seen,score=test(mode)
        ledger.extend([[mode,*r] for r in seen])
        grid.extend(score)
    assert [r[-1] for r in grid[1:]]==["1/126","1/5","1/21","1/2","-","-"]
    return {"neighbours.tsv":write(ledger),"shuffle.tsv":write(grid)}


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for name,text in run().items():
        if sys.argv[1:]==["--generate"]:
            (HERE/name).write_text(text)
        else:
            assert (HERE/name).read_text()==text
    print("DI–KI and KI–TA: 8/8 covered, 2 abstentions. Within-site grouped shuffle 1/2.")
