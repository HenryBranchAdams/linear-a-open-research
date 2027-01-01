"""Retrospective registration check on ARKH 4 fragments, not a new join."""
import argparse
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path

from edges import SOURCE

HERE = Path(__file__).resolve().parent
MM = F(254,1500)
# Manual centreline endpoints, GORILA III pp.12,14. Coordinates use
# doubled native pixels, origins x456 y1078 and x647 y1090 respectively.
STEM = ((173,214),(166,243),(165,286),(163,383))
TICKS = ((160,148),(211,155),(271,159))
LOWER = ((149,285),(180,286),(217,288))


def extrapolate(a,b,y):
    return a[0]+F(y-a[1],b[1]-a[1])*(b[0]-a[0])


def displacement(pts):
    a,b,c,d = pts
    y = F(b[1]+c[1],2)
    return (extrapolate(a,b,y)-extrapolate(c,d,y))*MM/2


def middle(pts):
    a,b,c = pts
    return ((b[0]-F(a[0]+c[0],2))*MM/2,(b[1]-F(a[1]+c[1],2))*MM/2)


def sensitivity(points,measure):
    values = []
    for moves in product((-2,0,2),repeat=2*len(points)):
        shifted = [(x+i,y+j) for (x,y),i,j in zip(points,moves[::2],moves[1::2])]
        values.append(measure(shifted))
    return (min(values),max(values))


def run():
    docs = {d["document_face"]:d for d in json.loads(SOURCE.read_text())["documents"]}
    for side,target in (("a","DE-SU-[?]-*47-TE"), ("b","A-KI-RO")):
        assert target in [s["form"] for s in docs["ARKH 4"+side]["sequences"]]
    delta = displacement(STEM)
    assert abs(delta)<1
    ticks = {}
    for name,pts in (("fourth",TICKS),("fifth",LOWER)):
        x,y = middle(pts)
        ticks[name] = {"delta_mm":[x,y],"gaps_mm":[(b[0]-a[0])*MM/2 for a,b in zip(pts,pts[1:])],
                       "x_bounds_mm":sensitivity(pts,lambda p:middle(p)[0])}
    return {"stem_delta_mm":delta,"stem_bounds_mm":sensitivity(STEM,displacement),
            "stem_vertical_opening_mm":(STEM[2][1]-STEM[1][1])*MM/2,
            "ticks":ticks}


if __name__ == "__main__":
    assert __debug__
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args = parser.parse_args()
    text = json.dumps(run(),indent=1,default=lambda x:round(float(x),6))+"\n"
    print(text.strip())
    if args.out:
        with args.out.open("x") as f:
            f.write(text)
    else:
        assert (HERE/"ark4.json").read_text()==text
