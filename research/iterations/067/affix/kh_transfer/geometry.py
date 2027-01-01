"""Planar compatibility of KH 9 (left) and KH 16 (upper right), GORILA III.
Millimetres from two independently normalized drawings. No bitmap inputs.
"""
from bisect import bisect_right
from fractions import Fraction as Q
from itertools import product
from math import atan, degrees
from statistics import median
import json

# Top-left crop offsets (625,580) on p.34 and (670,890) on p.46.
# Center of stipple-band estimates, no invented hidden contours.
LEFT=[(476,57),(478,76),(489,102),(473,132),(440,151),(399,187),
      (367,213),(341,240),(316,274),(302,303),(277,327),(258,356),
      (239,381),(224,408),(239,444),(246,478)]
RIGHT=[(86,106),(87,151),(92,192),(104,224),(114,249),(132,278),
       (157,303),(176,329),(189,358),(197,384),(211,409),(246,424)]
# Approximate vertical centres for visible signs or grouped amounts, by row.
# Use medians to avoid choosing only the signs closest to the break.
LROWS=[[(148,108),(207,102),(269,101),(320,110),(380,99),(462,97)],
       [(132,176),(189,185),(239,200),(287,185),(363,184)],
       [(117,250),(167,271),(234,278),(278,284)]]
RROWS=[[(113,147),(189,166),(266,173),(316,180)],
       [(135,266),(188,275),(239,289),(302,286),(347,303)],
       [(229,389),(271,398),(315,389)]]


def interpolate(curve,y):
    # Curves ordered by y, (y,x) pairs.
    i=bisect_right(curve,(y,Q(10000)))
    if i==len(curve):
        assert y==curve[-1][0]
        return curve[-1][1]
    assert i>0
    ya,xa=curve[i-1]
    yb,xb=curve[i]
    return xa+(y-ya)*(xb-xa)/(yb-ya)


def fit(sl,sr,turn,shift):
    # Half-angle tangent allows exact rational rotations.
    t=Q(turn,100)
    cs=(1-t*t)/(1+t*t)
    sn=2*t/(1+t*t)
    def left(x,y):
        return ((y-55)/sl,(x-83)/sl)
    def right(x,y):
        return (((x-86)*sn+(y-99)*cs)/sr+shift,((x-86)*cs-(y-99)*sn)/sr)
    lc=[left(x,y) for x,y in LEFT]
    rc=[right(x,y) for x,y in RIGHT]
    for curve in (lc,rc):
        assert all(r[0]<s[0] for r,s in zip(curve,curve[1:]))
    lo=max(lc[0][0],rc[0][0])
    hi=min(lc[-1][0],rc[-1][0])
    def need(y):
        return interpolate(lc,y)-interpolate(rc,y)
    # The maximum of the piecewise linear difference is at a vertex.
    levels=sorted({y for y,x in lc+rc if lo<=y<=hi})
    bound=max(need(y) for y in levels)
    # Gaps at nominal heights on the closest non-overlapping placement.
    selected=[7,23,38]
    gaps={str(y):bound-need(Q(y)) for y in selected}
    # Even a placement with <=2 mm separation everywhere requires no more
    # than 2 mm variation in the clearance. Report the actual minimum needed.
    span=bound-min(need(y) for y in levels)
    ly=[median(left(x,y)[0] for x,y in pts) for pts in LROWS]
    ry=[median(right(x,y)[0] for x,y in pts) for pts in RROWS]
    pitch_l=ly[2]-ly[0]
    pitch_r=ry[2]-ry[0]
    delta=[b-a for a,b in zip(ly,ry)]
    return dict(scale=[sl,sr],angle_index=turn,dy=shift,X=bound,
                holes=bound-48,width=bound+49,gaps=gaps,span=span,
                L=ly,R=ry,misalignment=delta,third_drift=pitch_r-pitch_l,
                worst=max(map(abs,delta)))


def shortening(r):
    if isinstance(r,dict):return {k:shortening(v) for k,v in r.items()}
    if isinstance(r,list):return list(map(shortening,r))
    if isinstance(r,Q):return round(float(r),4)
    return r


def run():
    # Approximately -11.42, -8.01, -4.58, 0, +4.58 degrees.
    scales=[Q(57,10),Q(6),Q(63,10)]
    samples=[fit(a,b,t,h) for a,b,t,h in product(scales,scales,[-10,-7,-4,0,4],[-3,0,3])]
    def summary(rows):
        ranges={k:[min(r[k] for r in rows),max(r[k] for r in rows)] for k in
                ['X','holes','width','span','third_drift','worst']}
        gap={y:[min(r['gaps'][y] for r in rows),max(r['gaps'][y] for r in rows)]
             for y in ('7','23','38')}
        return shortening(dict(n=len(rows),ranges=ranges,gaps=gap,
                    best_rows=min(rows,key=lambda r:r['worst']),
                    least_separation=min(rows,key=lambda r:r['X'])))
    basic=[fit(Q(6),Q(6),t,0) for t in (-7,0)]
    return dict(nominal=shortening(basic),all=summary(samples),
                fitted_to_top=summary([r for r in samples if r['angle_index'] in (-10,-7,-4)]),
                exact_bound_low=str(min(r['X'] for r in samples)),
                integer_floor=min(r['X'] for r in samples)//1)


if __name__=='__main__':
    print(json.dumps(run(),indent=1))
