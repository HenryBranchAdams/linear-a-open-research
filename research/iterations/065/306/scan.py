"""Registered order and amount audit. Reader-level predictions, plus source qualifications."""
import sys
import json
from collections import Counter,defaultdict
from itertools import combinations
from fractions import Fraction as F
from math import comb
from pathlib import Path

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"adversary"))
import rows as r
import forecast as f

D=r.SRC["reader"]()
G=r.SRC["GAP"]
SKIP=("KH105","PE6","ZA11","ZA13")
D={k:v for k,v in D.items() if not k.startswith(SKIP)}
FACES={k:[t for t in v["tokens"] if t[1]!="\n"] for k,v in D.items()}
A306="𐙚"
A301="𐙕"
COMPS={"A634","A635","A636"}
FAMILY={"A303","A533","A543","A624","A625","A626","A627","A630","A632","A633","A636","A647"}
def glyph(t):
    return f.written((t[1],))

def sign(t):
    w=t[1].strip(G)
    return f.written([w]) if w and all(0x10600<=ord(c)<=0x1073f for c in w) else None

def edge(t):
    return G in t[1]

def is303(t):
    return any(f.graph(c) in FAMILY for c in t[1])

def visible(ts,i):
    return glyph(ts[i]) if 0<=i<len(ts) else "none"

def rows():
    for k,ts in FACES.items():
        for i,t in enumerate(ts):
            w=t[1]
            if A306 in w or "306" in (t[2] or "") or any(f.graph(c) in COMPS for c in w):
                kind="isolated" if w==A306 else "edge" if w.strip(G)==A306 else "complex"
                yield (k,t[0],kind,D[k]["hand_index"] or "unknown",visible(ts,i-2),visible(ts,i-1),
                       glyph(t),visible(ts,i+1),visible(ts,i+2),visible(ts,i+3))

def controls():
    for k,ts in FACES.items():
        if D[k]["genre"]!="Tablet":continue
        for i,t in enumerate(ts):
            if sign(t)!="A301":continue
            yield (k,t[0],glyph(t),visible(ts,i+1),visible(ts,i+2),visible(ts,i+3))

def postings():
    # One trial per explicit numerical entry. Do not count the
    # integer part of an obviously composite amount as the full amount.
    for k,ts in FACES.items():
        if not k.startswith("KH") or D[k]["genre"]!="Tablet":continue
        for i,t in enumerate(ts[:-1]):
            a=sign(t)
            if not a or t[1].endswith(G) or ts[i+1][3]!="integer":continue
            if i+2<len(ts) and (ts[i+2][3] in ("integer","fraction_group") or
               (ts[i+2][1].endswith(G) and r.SRC["amount"](ts[i+2][1]) and
                not ts[i+2][1].startswith(G))):
                continue
            n=f.count((ts[i+1][1],))
            z=ts[i+2] if i+2<len(ts) else None
            b=sign(z) if z and not z[1].startswith(G) else None
            fam=bool(b and is303(z))
            prev=ts[i-2] if i>=2 and ts[i-1][3] in ("integer","fraction_group") else None
            rev=bool(prev and is303(prev) and not prev[1].endswith(G) and not edge(t))
            yield (k,t[0],a,n,b or "unknown",visible(ts,i+3),int(edge(t)),int(bool(b and edge(z))),
                   int(fam),int(rev),D[k]["hand_index"] or "unknown")

def concordance():
    docs=json.loads(r.SRC["SIGLA"].read_text())["documents"]
    return sorted((d["document_face"],s["form"]) for d in docs
                  if not d["document_face"].replace(" ","").startswith(SKIP)
                  for s in d["sequences"] if "A306" in s["signs"])

def paired(ps):
    for u,v in combinations(ps,2):
        if r.carrier(u[0])==r.carrier(v[0]):continue
        if u[2]!=v[2]:continue
        yield (u[0],u[1],v[0],v[1],u[2],u[3],v[3],u[4],v[4],int(u[3]==v[3]),
               "unknown" if "unknown" in (u[4],v[4]) else int(u[4]==v[4]))

def render(fields,rows):
    return "\n".join(["\t".join(fields.split())]+["\t".join(map(str,t)) for t in rows])+"\n"

def ledger():
    ps=list(postings())
    hits=list(rows())
    cs=list(controls())
    sig=concordance()
    return {"inventory.tsv":render("face slot form hand prev2 prev field after after2 after3",hits),
            "sigla.tsv":render("face form",sig),
            "kh.tsv":render("face slot sign n next following left_broken next_broken next303 prev303 hand",ps),
            "order.tsv":render("face slot sign after after2 after3",cs),
            "repeat.tsv":render("face slot face2 slot2 sign n m next next2 same_n same_next",paired(ps))}

def audit():
    ps=list(postings())
    pairs=list(paired(ps))
    hits=list(rows())
    print("hits",Counter(h[2] for h in hits),len({r.carrier(h[0]) for h in hits}))
    print("SigLA",len(concordance()))
    print("301 without count",Counter(v["genre"] for k,v in D.items() if v["genre"]!="Tablet"
          and any(sign(t)=="A301" for t in FACES[k])))
    print("repeated",len(pairs),Counter((p[-2],p[-1]) for p in pairs))
    print("overlap",[(p[0],p[2],p[4],p[5],p[7]) for p in pairs if p[-2:]==(1,1)])
    print("counts",len(ps),Counter((p[8],p[9]) for p in ps))
    for mask in (False,True):
        sub=[p for p in ps if not mask or (p[6]==0 and p[7]==0)]
        byhand=[p for p in sub if p[-1]=="KH Scribe 2"]
        print("hands",mask,len(sub),len(byhand))
        for n in (1,4):
            print(n,[(p[0],p[2],p[4]) for p in byhand if p[3]==n])
    print("adjacencies",[(p[0],p[2],p[3],p[4]) for p in ps if p[8] or p[9]])

def main():
    for name,t in ledger().items():
        if len(sys.argv)>1:(Path(sys.argv[1])/name).write_text(t)
        else:assert (HERE/name).read_text()==t
    audit()

if __name__=="__main__":main()
