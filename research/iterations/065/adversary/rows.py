"""Frozen HT label tests. Recover objects from the C049 reader without updating it."""
from collections import defaultdict, Counter
from pathlib import Path
from itertools import combinations
import runpy
import unicodedata
from itertools import permutations

HERE = Path(__file__).resolve().parent
SRC = runpy.run_path(str(HERE.parents[1] / "061/corpus.py"))
KIR, KUR = SRC['KIR'], SRC['KUR']
TABLETS = {k:v for k,v in SRC["reader"]().items()
           if v["genre"]=="Tablet" and k not in ("HT86b","KH105")}
d = {k:v for k,v in TABLETS.items() if k.startswith("HT")}
carrier = SRC["carrier"]
WORDS = {raw:name for a in TABLETS.values() for _,raw,name,_,_ in a["tokens"] if name}


def label(t):
    return (t[3]=="other_sign_group" and len(t[1])>=2 and KUR not in t[1]
            and t[1] != KIR)


def rows(k, optional=True, div=False):
    ts = TABLETS[k]["tokens"]
    out = []
    for n,t in enumerate(ts):
        if not label(t):
            continue
        i=n+1
        if div and i<len(ts) and ts[i][1]=="𐄁":
            i+=1
        if optional and i<len(ts) and ts[i][3] in ("other_sign_group","pictogram_proxy") and len(ts[i][1]) == 1:
            i += 1
        if i >= len(ts) or ts[i][3] not in ("integer","fraction_group"):
            continue
        j = i+1
        if j<len(ts) and ts[j][3]=="fraction_group":
            j+=1
        amt = tuple(x[1] for x in ts[i:j])
        if j < len(ts) and ts[j][3]!="delimiter":
            amt = None  # a boundary is missing or there is further material
        out.append((t[0], t[1], ts[i-1][1] if i>n+1 and ts[i-1][3]!="delimiter" else "",amt))
    return out


def display(amt):
    if amt is None:
        return "?"
    return "".join(WORDS.get(x,x) for x in amt)


def scan(optional=True, div=False):
    faces = {k:rows(k,optional,div) for k in d}
    ids = defaultdict(set)
    for k,rs in faces.items():
        ids[carrier(k)].update(w for _,w,_,_ in rs)
    matches = [(a,b,ids[a]&ids[b]) for a,b in combinations(ids,2) if len(ids[a]&ids[b])>=3]
    focus = ids["HT95"] & ids["HT86"]
    extra = {k:ids[k]&focus for k in ids if len(ids[k]&focus)>=2 and k not in ("HT95","HT86")}
    return faces,ids,matches,extra


def unique_mode(amounts):
    c=Counter(amounts)
    if not c:
        return None
    choices=[a for a in c if c[a]==max(c.values())]
    return choices[0] if len(choices)==1 else None


def edges(k, rs):
    # Direct neighbors, not pairs made adjacent by removing other labels.
    ts=d[k]["tokens"]
    return {(w,v) for (i,w,_,_),(j,v,_,_) in zip(rs,rs[1:])
            if all(t[3] in ("integer","fraction_group","pictogram_proxy","delimiter")
                   or (p==i+1 and t[3]=="other_sign_group" and len(t[1])==1)
                   for p,t in enumerate(ts[i+1:j],i+1))}


def summary(faces, matches):
    population = [a for rs in faces.values() for _,_,_,a in rs if a]
    print("eligible amounts",len(population),"global",display(unique_mode(population)))
    parts={}
    eligible = {k for i,j,_ in matches for k in faces if carrier(k) in (i,j)}
    for k in sorted(eligible):
        local = [a for _,_,_,a in faces[k] if a]
        # Report all retained rows on each included face. Holding out
        # an amount leaves its neighboring rows observable.
        hits = abstain = glob = nonmodal = nonhits = 0
        full = unique_mode(local)
        for i,a in enumerate(local):
            vote = unique_mode(local[:i]+local[i+1:])
            hits += vote==a
            abstain += vote is None
            elsewhere=population.copy()
            elsewhere.remove(a)
            glob+=unique_mode(elsewhere)==a
            nonmodal+=full is not None and full!=a
            nonhits+=full is not None and full!=a and vote==a
        parts[k]=(len(local),hits,abstain,glob,nonmodal,nonhits)
    for a,b,common in matches:
        def connections(car):
            return set().union(*(edges(k,rs) for k,rs in faces.items() if carrier(k)==car))
        links = connections(a)&connections(b)
        print(a,b,sorted(WORDS[w] for w in common),"links",
              sorted((WORDS[w],WORDS[v]) for w,v in links))
    return parts


def focused(faces):
    fa,fb,ft=("HT95a","HT95b","HT86a")
    def vals(k):
        return {w:sum(int(unicodedata.numeric(c)) for c in a[0]) for _,w,_,a in faces[k]}
    a,b,t=map(vals,(fa,fb,ft))
    joint=a.keys()&b.keys()&t.keys()
    eligible=edges(fa,faces[fa])&edges(fb,faces[fb])
    candidates={(u,v) for u,v in eligible if u in joint and v in joint}
    assert len(candidates)==2
    # Preserve the place of the unmatched label inside section one,
    # the rule, and the section sizes. Enumerate all permutations of
    # the five labels and score either pre-existing adjacency.
    def permtest(r):
        it=iter(r)
        trial=[(i,next(it) if w in joint else w,p,z) for i,w,p,z in faces[ft]]
        return len(candidates & edges(ft,trial))
    dist=Counter(permtest(r) for r in permutations(sorted(joint)))
    print("matched pairs, controls",dist)
    print("amount fit",[(WORDS[w],a[w],b[w],t[w]) for w in sorted(joint)])
    assert sum(a[w]+b[w]==t[w] for w in joint)==4
    assert sum(2*b[w]==t[w] for w in joint)==5
    assert sum(2*a[w]==t[w] for w in joint)==4
    assert (sum(a.values()),sum(b.values()),sum(t.values()))==(67,60,110)
    return dist


def check():
    faces,ids,matches,extra=scan()
    print("all primary HT tablet faces, carriers",len(faces),len(ids))
    assert not extra
    assert {(a,b) for a,b,_ in matches}=={
        ("HT9","HT122"), ("HT10","HT85"), ("HT85","HT122"), ("HT86","HT95")}
    parts=summary(faces,matches)
    print("face  N local abstain global nonmodal nonmodal_hits")
    for k,p in parts.items():
        print(k,*p)
    dist=focused(faces)
    for optional,div in [(False,False),(True,True)]:
        fr,_,comp,extr=scan(optional,div)
        print("variant",optional,div, [(a,b,len(s)) for a,b,s in comp],extr)
    all_names=ids["HT95"]&ids["HT86"]
    extras={k:{WORDS[w] for _,w,*_ in row["tokens"] if w in all_names} for k,row in d.items()
            if carrier(k) not in ("HT86","HT95")}
    print("all positions",{k:sorted(v) for k,v in extras.items() if v})
    assert max(map(len,extras.values()))==1
    assert sum(dist.values())==120 and dist=={0:88,1:28,2:4}
    assert tuple(map(sum,zip(*parts.values())))==(72,34,15,18,23,0)
    return parts,dist


if __name__ == "__main__":
    check()
