"""Project photographic KH 22 or KH 29 contacts into the GORILA drawing frame.

Positive x right, positive y down. The observed interior points were read
by hand before fitting. This is a two-dimensional coordinate conversion,
not evidence of physical contact. Run with Python 3.12 and assertions on.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
import statistics as st

from chord import pair, rms

HERE = Path(__file__).resolve().parent
# Drawing origins match the specified 4200-pixel crops in ../syntax/SPACE.md
# for the disputed pair. Translate to the native crops in REGISTRATION.md.
K = 1624/4200
FRAMES = {
    "22": (((1950+38)*K-683, (2600+43)*K-971, 797*K, 612*K),
           (45,38,307,240),(53,39)),
    "41": (((2010+80)*K-755, (1700+54)*K-642, 433*K, 541*K),
           (55,19,155,189),(28,35)),
    "29": ((62,43,204,302), (41,53,191,294), (34,50)),
}
MODES = ("translation","similarity","affine")


def read_points():
    out = {k:[] for k in FRAMES}
    with (HERE/"registration.tsv").open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            k = r["id"]
            drawing,photo,size=FRAMES[k]
            def convert(tag, box):
                return tuple((int(r[tag+"_"+axis])-box[i])*size[i]/box[i+2]
                             for i,axis in enumerate("xy"))
            out[k].append((r["group"], bool(int(r["doubt"])), convert("draw",drawing),
                           convert("photo",photo)))
    assert [len(out[k]) for k in ("22","41","29")] == [29,15,20]
    return out


def apply(m, p):
    a,b,c,d,e,f = m
    x,y = p
    return a*x+b*y+e, c*x+d*y+f


def inverse(m):
    a,b,c,d,e,f = m
    s = a*d-b*c
    assert s>0  # no orientation reversal
    return d/s,-b/s,-c/s,a/s,(b*f-d*e)/s,(c*e-a*f)/s


def fit(rows, mode):
    assert mode in MODES and len(rows)>3
    mx,my = [st.mean(r[2][i] for r in rows) for i in (0,1)]
    mu,mv = [st.mean(r[3][i] for r in rows) for i in (0,1)]
    x,y,u,v = zip(*[(x-mx, y-my, u-mu, v-mv)
                    for _,_,(x,y),(u,v) in rows])
    def dot(p,q):
        return sum(i*j for i,j in zip(p,q))
    xx,xy,yy = dot(x,x),dot(x,y),dot(y,y)
    if mode=="translation":
        a,b,c,d = 1.,0.,0.,1.
    elif mode=="similarity":
        a=d=(dot(x,u)+dot(y,v))/(xx+yy)
        c=(dot(x,v)-dot(y,u))/(xx+yy)
        b=-c
    else:
        det=xx*yy-xy*xy
        assert det>1e-6
        def regress(z):
            return ((dot(x,z)*yy-dot(y,z)*xy)/det,
                    (dot(y,z)*xx-dot(x,z)*xy)/det)
        a,b=regress(u)
        c,d=regress(v)
    model=(a,b,c,d,mu-a*mx-b*my,mv-c*mx-d*my)
    inv=inverse(model)
    residual=[(apply(model,p)[0]-q[0],apply(model,p)[1]-q[1]) for _,_,p,q in rows]
    assert all(math.dist(apply(inv,apply(model,p)),p)<1e-8 for _,_,p,_ in rows)
    assert all(abs(sum(axis))<1e-8 for axis in zip(*residual))
    return model


def diagnostics(rows, mode):
    model=fit(rows,mode)
    residual=[math.dist(apply(model,p),q) for _,_,p,q in rows]
    single=[]
    for j,(_,_,p,q) in enumerate(rows):
        other=fit(rows[:j]+rows[j+1:],mode)
        single.append(math.dist(apply(other,p),q))
    grouped={}
    for code in sorted({r[0] for r in rows}):
        subset=[r for r in rows if r[0]!=code]
        other=fit(subset,mode)
        grouped[code]=[math.dist(apply(other,p),q) for group,_,p,q in rows if group==code]
    pooled=[v for group in grouped.values() for v in group]
    return dict(n=len(rows), matrix=model, in_sample=rms(residual),
                held_point=rms(single), held_point_worst=max(single),
                held_group=rms(pooled), held_group_worst=max(pooled),
                by_group={k:rms(v) for k,v in grouped.items()})


def map_right(left, right, photo_shift, p):
    """Map a local right-tablet drawing point to left-tablet drawing axes."""
    x,y = apply(right,p)
    return apply(inverse(left),(x+photo_shift,y))


def mapping(left,right,photo_shift):
    """Return coefficients for apply(), including location dependence."""
    def point(x,y):
        return map_right(left,right,photo_shift,(x,y))
    e,f=point(0,0)
    u,v=point(1,0)
    g,h=point(0,1)
    model=(u-e,g-e,v-f,h-f,e,f)
    assert math.dist(apply(model,(3,23)),point(3,23))<1e-9
    return model


def offset(m,p):
    u,v=apply(m,p)
    return u-p[0],v-p[1]


def registrations():
    obs=read_points()
    photos=json.loads((HERE/"photo_measurements.json").read_text())["series"]["axes/0"]
    photos.update(json.loads((HERE/"rival_measurements.json").read_text())["photos"]["series"]["axes/0"])
    placements={l:pair(photos[l],photos["41"]) for l in ("22","29")}
    result={}
    for sample in ("all","clear"):
        subset={k:[r for r in rows if sample=="all" or not r[1]] for k,rows in obs.items()}
        result[sample]={}
        for mode in MODES:
            models={k:diagnostics(v,mode) for k,v in subset.items()}
            grids={}
            for l,profile in placements.items():
                for source in ("shift","clear"):
                    m=mapping(models[l]["matrix"],models["41"]["matrix"],profile[source])
                    bands={}
                    for band,point in (("first",(6,8)),("second",(3,23))):
                        varied=[]
                        for k in (l,"41"):
                            for group in sorted({r[0] for r in subset[k]}):
                                left=models[l]["matrix"]
                                right=models["41"]["matrix"]
                                alternative=fit([r for r in subset[k] if r[0]!=group],mode)
                                if k==l:
                                    left=alternative
                                else:
                                    right=alternative
                                v=mapping(left,right,profile[source])
                                varied.append(offset(v,point))
                        bands[band]=dict(offset=offset(m,point),
                                         leave_group_range=[(min(a),max(a)) for a in zip(*varied)])
                    grids[l+"_"+source]=dict(mapping=m,photo_dx=profile[source],bands=bands)
            result[sample][mode]=dict(calibrations=models,placements=grids)
    return result


def show(r):
    for sample in r:
        for mode,body in r[sample].items():
            offsets=[body["placements"]["22_"+k]["bands"]["second"]["offset"] for k in ("shift","clear")]
            print(sample,mode,"second",*(tuple(round(x,3) for x in p) for p in offsets),
                  "held group RMS (22 41 29)",*(round(d["held_group"],3) for d in body["calibrations"].values()))


def canonical(x):
    if isinstance(x,float):
        return round(x,8)
    if isinstance(x,(tuple,list)):
        return [canonical(a) for a in x]
    if isinstance(x,dict):
        return {k:canonical(v) for k,v in x.items()}
    return x


if __name__=="__main__":
    assert __debug__
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    r=registrations()
    show(r)
    result=json.dumps(canonical(r),sort_keys=True,indent=1)+"\n"
    if args.out:
        with args.out.open("x") as f:
            f.write(result)
    else:
        assert result==(HERE/"registration.json").read_text()
