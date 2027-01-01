"""KH22/41. Test measured strokes under fixed placements. All distances in mm.

A possible insertion means the centre traces fit at a position. It does
not imply that a tablet, sign, contact, value or language was recovered.
"""
from __future__ import annotations

import csv
import io
import json
import math
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from registration import FRAMES, apply

# Image measurements and labels, taken on the native crop of each page.
def read(name):
    with (HERE/name).open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


PATCH = {r["kh"]:r for r in read("patches.tsv")}
MEAS = {r["name"]:r for r in read("paths.tsv")}


def points(paths):
    return [p for line in paths for p in line]


def ranges(paths):
    xs,ys = zip(*points(paths))
    return min(xs),min(ys),max(xs),max(ys)


def shape(name, scale=1, native=False):
    r = MEAS[name]
    kh = r["kh"]
    crop = PATCH[kh]
    x0 = y0 = 0
    sx,sy = [float(crop["mm_"+a])/float(crop["draw_"+a]) for a in "wh"]
    if native:
        sx = sy = 1/6
    if kh in ("22","41"):
        (x0,y0,w,h),_,(W,H) = FRAMES[kh]
        sx,sy = W/w,H/h
    lines = [[tuple(map(int,xy.split(","))) for xy in line.split()] for line in r["path"].split("|")]
    if r["state"] in ("in","edge"):
        x0,y0,*_ = ranges(lines)
    return [[((x-x0)*sx*scale,(y-y0)*sy*scale) for x,y in line] for line in lines]


def placements():
    yield "drawing", (1,0,0,1,43.68,0)
    reg = json.loads((HERE.parent/"registration.json").read_text())
    for mode in ("similarity","affine"):
        for key in ("shift","clear"):
            m = reg["all"][mode]["placements"]["22_"+key]["mapping"]
            yield mode+"_"+key,m


def edges(paths):
    return [(p,q) for line in paths for p,q in zip(line,line[1:])]


def between(v,p,q):
    return min(p,q)-1e-8 <= v <= max(p,q)+1e-8


def at(p,q,y):
    # Non-horizontal segment only.
    return p[0] + (q[0]-p[0])*(y-p[1])/(q[1]-p[1])


def segment(a,b,c,d):
    """Precompute the two endpoints of each segment, ordered by height."""
    return (a,b,c,d) if b<=d else (c,d,a,b)


def walls(m):
    def right(name):
        return [[apply(m,p) for p in row] for row in shape(name)]
    left,rightedge = shape("margin22"),right("margin41")
    for w in left,rightedge:
        assert all(p[1]<q[1] for p,q in edges(w))
        assert ranges(w)[1] <= 18 and ranges(w)[3] >= 32, (m,ranges(w))
    return [edges(w) for w in (left,rightedge,shape("A303"),right("KA41"))]


def exact(path,wall,down):
    """One-sided x bounds for a polyline interposed at y offset down.

    Each difference is linear on the common y extent of a pair of
    segments. Its extrema occur at the endpoints. Horizontal segments
    contribute the most restrictive endpoint. No discretization of
    shape between the hand-picked vertices is needed.
    """
    result = []
    for j,side in enumerate(wall):
        bound = -1000
        sign = 1 if j%2 == 0 else -1
        for (x0,y0,x1,y1) in path:
            lo,hi = y0+down,y1+down
            for (a,b,c,d) in side:
                if d < lo-1e-9 or hi < b-1e-9:
                    continue
                first,last = max(lo,b),min(hi,d)
                for y in (first,last):
                    x = (x0+(x1-x0)*(y-lo)/(hi-lo)) if hi!=lo else (min if sign>0 else max)(x0,x1)
                    q = (a+(c-a)*(y-b)/(d-b)) if d!=b else (max if sign>0 else min)(a,c)
                    bound = max(bound,sign*(q-x))
        result.append(sign*bound)
    return tuple(result)


def intervals(path,wall):
    h = ranges(path)[3]
    segments = [segment(*p,*q) for p,q in edges(path)]
    wall = [[segment(*p,*q) for p,q in group] for group in wall]
    return [(i/4,*exact(segments,wall,i/4)) for i in range(72,129)
            if i/4+h<=32 and 21<=i/4+h/2<=29]


def score(d):
    # Largest edge slack with proposed sign to the left of all observed
    # KA strokes, and to the right of the preserved *303. The x origin
    # belongs to a quarter-mm grid. Expansion never crosses those strokes.
    best,floating,removed = None,None,None
    for y,l,r,a,b in d:
        opt = (l+r)/2
        x = min(b,max(a,opt))
        if a<=b:
            pos = min(x-l,r-x),x,y
            floating = pos if floating is None else max(floating,pos)
        low,hi = math.ceil(a*4-1e-8),math.floor(b*4+1e-8)
        for t in (math.floor(4*opt),math.ceil(4*opt)):
            x = t/4
            pos = min(x-l,r-x),x,y
            removed = pos if removed is None else max(removed,pos)
            if low<=hi:
                x = max(low,min(hi,t))/4
                pos = min(x-l,r-x),x,y
                best = pos if best is None else max(best,pos)
    return best,floating,removed


def measurements():
    for name,r in MEAS.items():
        if r["state"] not in ("in","edge"):
            continue
        for mode,m in placements():
            wall = walls(m)
            for size in ("full","native","three_quarters","half"):
                path = shape(name,{"half":0.5,"three_quarters":.75}.get(size,1),size=="native")
                d = intervals(path,wall)
                assert d
                values = score(d)
                row = dict(name=name,pose=mode,size=size)
                row["w"],row["h"] = [round(v,4) for v in ranges(path)[2:]]
                for key,pos in zip(("margin","continuous","no_ink_limit"),values):
                    row[key] = "-" if pos is None else round(pos[0],4)
                row["x"],row["y"] = ("-","-") if values[0] is None else values[0][1:]
                row["passes"] = "".join("+" if values[0] and values[0][0]>= -allow else "."
                                        for allow in (0,.5,1,2))
                yield row


def table():
    rows = list(measurements())
    out = io.StringIO()
    w = csv.DictWriter(out,fieldnames=list(rows[0]),delimiter="\t",lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return out.getvalue()


if __name__ == "__main__":
    result = table()
    if sys.argv[1:]:
        assert sys.argv[1:] == ["--new"]
        with (HERE/"gap.tsv").open("x") as f:
            f.write(result)
    else:
        assert result == (HERE/"gap.tsv").read_text()
    for line in result.splitlines():
        if "similarity_clear\tfull" in line or "passes" in line:
            print(line)
