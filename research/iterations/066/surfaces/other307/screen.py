"""Free signs and substitution controls outside the tablet corpus."""
from collections import Counter, defaultdict
import csv
from io import StringIO
from itertools import combinations
from pathlib import Path
import re
import sys
from unicodedata import name

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import selection as q  # noqa: E402

SIGNS=("𐙛","𐘬")
ADMIN={"Nodule","Roundel","Sealing","Label"}
EXCLUDE={"Tablet","Lames (short thin tablet)","3-sided bar","4-sided bar"}
KNOWN={"PKZa8","PKZa15"}
NO_SITES=("KH","ZA10","PE1")


def material():
    docs,_,_=q.source()
    return {k:(r["support"],r["words"]) for k,r in docs.items()
            if not k.startswith(NO_SITES) and r["support"] not in EXCLUDE}


def obj(k):
    if k in {"HTZb158a","HTZb158b"}:
        return "HTZb158"
    if k in {"GOWc1a","GOWc1b"}:
        return "GOWc1"
    if k=="LAZb1(bis)":
        return "LAZb1"
    return k


def label(c):
    if c==q.GAP:
        return "?"
    if c==q.DIV:
        return "·"
    if c=="\n":
        return "/"
    tag=name(c,"")
    if tag.startswith("LINEAR A SIGN "):
        return tag.split()[-1]
    if tag.startswith("AEGEAN NUMBER "):
        return "#"+tag.removeprefix("AEGEAN NUMBER ").replace(" ","_")
    return f"U+{ord(c):04X}"


def code(w):
    return "-".join(map(label,w))


def write(rows):
    out=StringIO()
    csv.writer(out,delimiter="\t",lineterminator="\n").writerows(rows)
    return out.getvalue()


def hits(ds):
    for k,(s,words) in sorted(ds.items()):
        for n,w in enumerate(words):
            for p,c in enumerate(w):
                if c not in SIGNS:
                    continue
                if w==c:
                    shape="sole" if all(j==n or t in (q.DIV,"\n") for j,t in enumerate(words)) else "unit"
                else:
                    shape="in_word" if q.exact(w) else "marked"
                yield [k,obj(k),s,label(c),n+1,p+1,shape,code(w),
                       " ".join(code(z) for z in words)]


def frequencies(ds):
    seen=defaultdict(set)
    for k,(s,words) in ds.items():
        seen[s].add(obj(k))
    for s,objects in sorted(seen.items()):
        for sign in SIGNS:
            rows=[x for x in hits(ds) if x[2]==s and x[3]==label(sign)]
            by_type={key:{x[1] for x in rows if x[6]==key} for key in ("sole","unit","in_word","marked")}
            with_sign={x[1] for x in rows}
            yield [s, label(sign),len(objects),len(with_sign),len(objects-with_sign),
                   *map(len,by_type.values())]


def frames(ds,drop):
    """Exact internal substitution, no word breaks crossed. Whole context also accepts end slots."""
    seen=defaultdict(lambda:defaultdict(set))
    for k,(s,words) in sorted(ds.items()):
        if drop and k in KNOWN:
            continue
        for w in words:
            for i,c in enumerate(w):
                if not q.basic(c):
                    continue
                left=w[i-1] if i and q.basic(w[i-1]) else ""
                right=w[i+1] if i+1<len(w) and q.basic(w[i+1]) else ""
                keys=[]
                if left and right:
                    keys.append(("both",left+"_"+right))
                if left:
                    keys.append(("left",left+"_"))
                if right:
                    keys.append(("right","_"+right))
                if q.basic(w) and len(w)>=2:
                    keys.append(("whole",w[:i]+"_"+w[i+1:]))
                for key in keys:
                    seen[key][c].add(obj(k))
    return seen


def context_code(ctx):
    return "-".join(label(c) if c!="_" else "[]" for c in ctx)


def context_tables(ds):
    keys=[["sample","scope","context","sign","objects","alternatives"]]
    pairs=[["sample","scope","first","second","contexts","distinct_objects","by_context"]]
    for drop in (False,True):
        where="external" if drop else "all"
        options=defaultdict(list)
        for (scope,ctx),m in sorted(frames(ds,drop).items()):
            for c in SIGNS:
                if c not in m:
                    continue
                keys.append([where,scope,context_code(ctx),label(c),",".join(sorted(m[c])),
                             ",".join(label(x) for x in sorted(m) if x!=c) or "-"])
            for a,b in combinations(sorted(m),2):
                if len(m[a]|m[b])<2:
                    continue
                options[scope,a,b].append((ctx,m[a]|m[b]))
        for (scope,a,b), matches in sorted(options.items()):
            support=set.union(*(objs for ctx,objs in matches))
            pairs.append([where,scope,label(a),label(b),len(matches),len(support),
                          ",".join(context_code(ctx) for ctx,objs in matches)])
    return {"frames.tsv":write(keys),"rivals.tsv":write(pairs)}


def products():
    ds=material()
    assert len(ds)==1134
    assert list(map(label,SIGNS))==["A307","AB051"]
    count=Counter(s for s,w in ds.values() if s in ADMIN)
    assert count=={"Nodule":869,"Roundel":50,"Sealing":12,"Label":1}
    result={"free.tsv":write([["id","object","support","sign","word","position","kind","token","grouping"]]+
                             list(hits(ds))),
            "counts.tsv":write([["support","sign","objects","positive","negative","sole","unit","word","marked"]]+
                               list(frequencies(ds)))}
    return result | context_tables(ds)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for path,data in products().items():
        if sys.argv[1:]==["--generate"]:
            (HERE/path).write_text(data)
        else:
            assert (HERE/path).read_text()==data
    print("Outside tablets: 1,134 records. Free signs and matching frames rebuilt.")
