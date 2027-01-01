"""Can one sign explain all surviving strokes of KA? or TA on KH 41?"""
from __future__ import annotations

import csv
import io
import math
import sys

from gap import HERE, MEAS, edges, points, ranges, shape


def local(name):
    s = shape(name)
    x0,y0,_,_ = ranges(s)
    return [[(x-x0,y-y0) for x,y in line] for line in s]


def samples(paths):
    for (x,y),(z,w) in edges(paths):
        n = max(1,math.ceil(math.hypot(x-z,y-w)/.4))
        for i in range(1,n):
            yield (x+(z-x)*i/n,y+(w-y)*i/n)


def dist2(edge,x,y):
    a,b,u,v,r = edge
    t = ((x-a)*u+(y-b)*v)*r
    t = 0 if t<0 else (1 if t>1 else t)
    return (x-a-u*t)**2 + (y-b-v*t)**2


def optimal(target,candidate):
    # Minimize the maximum distance from any sampled observation to a
    # translated reference path. Do not penalize a missing reference
    # stroke. This deliberately favours damaged and elaborate rivals.
    path = local(target)
    obs = points(path) + list(samples(path))
    ref = local(candidate)
    segments = [(a,b,c-a,d-b,1/((a-c)**2+(b-d)**2)) for (a,b),(c,d) in edges(ref)]
    _,_,w,h = ranges(path)
    _,_,u,v = ranges(ref)

    def error(x,y,limit=math.inf):
        cost = 0
        for i,j in obs:
            loss = min(dist2(s,i-x,j-y) for s in segments)
            if loss>limit:
                return math.inf
            cost = max(cost,loss)
        return cost

    tx,ty = round(2*(w-u))/4,round(2*(h-v))/4
    best = error(tx,ty),tx,ty
    # A better fit must cover every observed endpoint to within this
    # radius, even if the nearest position lies inside a reference line.
    cap = math.sqrt(best[0])+1e-8
    for i in range(math.ceil(4*(w-u-cap)),math.floor(4*cap)+1):
        for j in range(math.ceil(4*(h-v-cap)),math.floor(4*cap)+1):
            best = min(best,(error(i/4,j/4,best[0]),i/4,j/4))
    value,tx,ty = best
    losses = [min(dist2(s,i-tx,j-ty) for s in segments) for i,j in obs]
    assert abs(value-max(losses))<1e-9
    # For continuous translations a nearest quarter-mm grid point
    # would displace every sampled distance by at most sqrt(2)/8 mm.
    return dict(target=target,reference=candidate,samples=len(obs),
                width=round(u,4),height=round(v,4),
                minimax=round(math.sqrt(value),4),x=tx,y=ty,
                lower=round(max(0,math.sqrt(value)-math.sqrt(2)/8),4),
                beyond1=sum(loss>1 for loss in losses))


def table():
    out = io.StringIO()
    rows = []
    for target in ("KA41","TA41"):
        for k in MEAS:
            if k.startswith(("B","K","J","E","TA","A303")):
                rows.append(optimal(target,k))
    w = csv.DictWriter(out,fieldnames=list(rows[0]),delimiter="\t",lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return out.getvalue()


if __name__ == "__main__":
    result = table()
    if sys.argv[1:]:
        assert sys.argv[1:] == ["--new"]
        with (HERE/"visible.tsv").open("x") as f:
            f.write(result)
    else:
        assert result == (HERE/"visible.tsv").read_text()
    print(result,end="")
