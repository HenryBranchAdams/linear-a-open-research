"""Selected contact. Space available for a wholly obscured narrow mark.

Millimetres along the exposed tangent plane only. The program is an
interval calculation on printed facsimiles. Read SPACE.md and TEXT.md.
"""
from itertools import product
from math import sqrt
from pathlib import Path
import json
import sys


HERE = Path(__file__).resolve().parent
# Manual image readings in the crops specified in SPACE.md. These select
# the approximate inside of the stippling, not a measured ancient surface.
# Their uncertainty is tested independently at both edges below.
# For 22 use the first dotted boundary. For 41 use the last clear stipple.
KH22 = [(310,737),(350,734),(380,725),(420,710),(450,700),(480,690),
        (515,681),(550,670),(575,660)]
KH41 = [(306,177),(337,189),(361,188),(385,196),(407,193),
        (420,192),(442,182),(462,167),(478,162),(503,146),(525,132),(552,161)]
# Include a deliberate upper envelope across the visible strokes of 303.
RAYS = [(310,520),(345,634),(360,676),(366,715),(376,715),(403,648),
        (419,615),(430,667),(451,669),(457,598),(540,597),(551,590),(575,550)]
sx,sy=53/(835-38),39/(655-43)
tx,ty=28/(513-80),35/(595-54)


def interp(profile,y):
    for (p,x),(q,z) in zip(profile,profile[1:]):
        if p<=y<=q:
            return x+(z-x)*(y-p)/(q-p)
    raise ValueError(y)


def sample(offset,cx,dy,expand=0):
    # Sweep every 0.1 mm. A circular approximation with the right bound
    # fixed at 223, y radius from the arc. No 3D reconstruction.
    out={}
    for i in range(180,300):
        y=i/10
        q=43+y/sy
        r=54+(y-dy)/ty
        left=(max(interp(RAYS,q),interp(KH22,q))-38)*sx
        z=(r-418)/56
        bound=cx-(223-cx)*sqrt(max(0,1-z*z)) if abs(z)<=1 else 268
        # The vertical TA stroke near 268 is a right limit outside KA.
        right=offset+(min(interp(KH41,r),bound)-80)*tx
        out[i]=(left-expand,right+expand)
    return out


def measure(bounds,length):
    # Maximal width of a vertical rectangle. A row at *each* endpoint
    # must be included in the test, hence length + one row.
    best=None
    for i in range(180,300-length):
        cells=[bounds[j] for j in range(i,i+length+1)]
        left=max(v[0] for v in cells)
        right=min(v[1] for v in cells)
        value=(right-left,i/10,left,right)
        best=max(best,value) if best else value
    return [round(v,3) for v in best]


def check():
    gaps=[]
    for dx,cx,dy in product((43.68,45.46,46.15),(153,160,165),(-1,0,1)):
        strict=dx+(2*cx-223-80)*tx-(712-38)*sx
        b=sample(dx,cx,dy)
        # Four units on KH 22 are about 60 to 84 pixels high on this scan
        # and about 6 to 10 pixels across. Values in mm below are probes.
        widths={str(k):measure(b,k) for k in (30,40,50,60)}
        widths0=[v[0] for v in widths.values()]
        assert widths0==sorted(widths0,reverse=True)
        # An independent check on whether a 0.6 x 4 mm stroke fits at
        # a grid of x values. Compare all possible vertical starts.
        brute=any(all(b[i][0]<=x/100 and x/100+0.6<=b[i][1] for i in range(j,j+41))
                  for x in range(3800,5300) for j in range(180,260))
        assert brute==(widths["40"][0]>=.6) or abs(widths["40"][0]-.6)<.011
        gaps.append(dict(dx=dx,cx=cx,dy=dy,strict=round(strict,3),widths=widths))
    return gaps


if __name__=="__main__":
    assert __debug__
    r=check()
    for dx in (43.68,45.46,46.15):
        cases=[v for v in r if v["dx"]==dx]
        for k in ("strict","30","40","50","60"):
            widths=[v["strict"] if k=="strict" else v["widths"][k][0] for v in cases]
            print(dx,k,min(widths),max(widths),sum(w>=.6 for w in widths))
    dest=HERE/"spacing.json"
    s=json.dumps(r,indent=1)+"\n"
    if sys.argv[1:]==["--save"]:
        dest.write_text(s)
    else:
        assert s==dest.read_text()
