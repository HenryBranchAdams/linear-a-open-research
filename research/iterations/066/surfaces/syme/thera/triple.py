"""Either-direction carrier predictions. Hold out one site at a time retrospectively."""
from collections import defaultdict
import csv
import re
import sys
from ki import HERE, code, data, object_id, write, KI, q

TA, DI, TE = "𐘳","𐘆","𐘃"
assert code(TA+DI+TE) == "59-07-04"
TABLE = DI+KI+TE
POT = KI+TA
FORMS = {"HT158":"pithos", "KE3":"cup", "KKH1":"cup", "KN40":"jar", "MI1":"?",
         "PE3":"pithos", "PK21":"pithos", "SY7":"?", "TY4":"pithos", "formula":"table"}


def site(k):
    return re.split("Z",k,1)[0]


def tests(w):
    if len(w)!=3 or KI not in w or q.GAP in w:
        return set()
    return {name for name,condition in (
            ("table",w==TABLE), ("pithos", POT in w)) if condition}


def both(w):
    return tests(w) | tests(w[::-1])


def potential(w):
    changes=set()
    for i,c in enumerate(w):
        if c==KI or (q.GAP in w and c!=q.GAP):
            continue
        for new in (TA, DI, TE):
            if new!=c:
                changed=w[:i]+new+w[i+1:]
                for name in both(changed)-both(w):
                    changes.add(f"{name}.{i+1}>{code(new)}")
    return ",".join(sorted(changes)) or "-"


def rows():
    docs=data()
    assert docs["PEZb3"][0][3:5] == POT
    assert code(docs["SYZb7"][0])=="?-60-67-30-09"
    with (HERE / "ki_objects.tsv").open() as f:
        known={r["id"]:r["family"] for r in csv.DictReader(f,delimiter="\t")}
    for edit in ("index","source"):
        for k,words in sorted(docs.items()):
            if edit=="source" and k=="PEZb3":
                w=words[0]
                words=[w[:3], w[3:9], w[9:]]
            if edit=="source" and k=="SYZb7":
                w=words[0]
                words=[w[:3]+q.GAP+w[3:]]
            for word in words:
                for j in range(len(word)-2):
                    w=word[j:j+3]
                    if KI not in w:
                        continue
                    assert len(tests(w))<=1 and len(both(w))<=1
                    assert all(q.total_signs(c) or c==q.GAP for c in w)
                    forward=next(iter(tests(w)), "-")
                    reverse=next(iter(tests(w[::-1])), "-")
                    call=next(iter(both(w)), "-")
                    yield [edit,k,object_id(k),site(k),code(w),known[object_id(k)],forward,
                           reverse,call,potential(w)]


def result():
    survey=list(rows())
    current=[r for r in survey if r[0]=="source"]
    hit=defaultdict(set)
    tri=defaultdict(set)
    for r in current:
        if r[8]!="-":
            hit[r[8]].add(r[2])
        if "?" not in r[4]:
            s=r[4].split("-")
            tri[min(tuple(s),tuple(s[::-1]))].add(r[2])
    pots={"PEZb3","TYZb4","PKZb21"}
    tables={"PKZa8","PKZa11","PKZa12","PKZa15"}
    assert hit=={"pithos":pots,"table":tables}
    assert {k for k,v in tri.items() if len({site(x) for x in v})>1}=={("57","07","67")}
    # One additional recurring exact triple emerged in the search. Keep its
    # origin explicit when testing whether it survives holding a site out.
    hit["discovered_table"]=tri[("57","07","67")]
    assert hit["discovered_table"]=={"PKZa8","PKZa15","IOZa2"}
    held=[["rule","test","site","other_sites","prediction","form","grade"]]
    for label,objects in sorted(hit.items()):
        for k in sorted(objects):
            sites={site(j) for j in objects}-{site(k)}
            real=FORMS[next(r[5] for r in current if r[2]==k)]
            expected=label.removeprefix("discovered_")
            held.append([label,k,site(k),",".join(sorted(sites)) or "-",
                         expected if sites else "-",real,
                         ("hit" if expected==real else "miss") if sites else "unscored"])
    return {"triples.tsv":write([["layer","record","object","site","window","family","direct",
                                  "reverse","either","one_change"]]+survey),
            "triples_sites.tsv":write(held)}


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for name,text in result().items():
        if sys.argv[1:]==["--generate"]:
            (HERE/name).write_text(text)
        else:
            assert (HERE/name).read_text()==text
    print("Reversible carriers: three KI–TA pithoi at three sites. Four DI–KI–TE tables at one.")
