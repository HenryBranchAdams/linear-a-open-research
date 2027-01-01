"""Continue surviving sides and rims around the Archanes corner fragment.

Geometry in a single panel is converted by 150 dpi. Infer contact from
no glyph, place name or arithmetic premise. Standard library replay.
"""
import argparse
from itertools import product
import json
import math
from pathlib import Path
import statistics as st

from chord import rms
from scale import canonical

HERE = Path(__file__).resolve().parent


def line(pts):
    """Least squares second coordinate on first coordinate."""
    x,y = zip(*pts)
    slope,intercept = st.linear_regression(x,y)
    residuals = [z-slope*t-intercept for t,z in pts]
    assert abs(sum(residuals))<1e-8 and abs(sum(x*y for x,y in zip(x,residuals)))<1e-7
    return slope,intercept,rms(residuals)


def rotate(p, angle):
    x,y = p
    u,v = math.cos(angle),math.sin(angle)
    return u*x-v*y,v*x+u*y


def place(side,rim,flake,apex,pivot,angle,horizontal,vertical):
    """Match the chosen outer side pivot and apex to two independent lines."""
    a,b,_ = side   # x = a*y+b
    m,t,_ = rim    # y = m*x+t
    u,v,_ = flake
    side_point = rotate((u*pivot+v,pivot),angle)
    corner = rotate(apex,angle)
    k = b + horizontal - side_point[0] + a*side_point[1]
    p = t + vertical - corner[1] + m*corner[0]
    dx = (k+a*p)/(1-a*m)
    dy = p+m*dx
    x,y = side_point
    assert abs(x+dx-(a*(y+dy)+b)-horizontal)<1e-8
    x,y = corner
    assert abs(y+dy-(m*(x+dx)+t)-vertical)<1e-8
    return dx,dy


def projection(host,flake,side,rim,outer,theta,shift,down):
    pivot = st.mean(y for y,x in flake["outer"])
    dx,dy = place(side,rim,outer,flake["apex"],pivot,theta,shift,down)
    pts = host["contact"]
    observed = []
    for i,q in enumerate(flake["contact"]):
        if i==0 or i==len(flake["contact"])-1:
            continue
        x,y = rotate((q,i+.5),theta)
        x,y = x+dx,y+dy
        if y<.5 or y>len(pts)-.5:
            continue
        j = min(int(y-.5),len(pts)-2)
        f = y-.5-j
        delta = pts[j]+f*(pts[j+1]-pts[j])-x
        observed.append((i+.5,x,y,delta))
    assert len(observed)>=8
    gaps = [x[-1] for x in observed]
    out = {"n":len(observed),"dx":dx,"dy":dy,
           "mean":st.mean(gaps),"rms":rms(gaps),"minimum":min(gaps),
           "maximum":max(gaps),"clearance_added":max(0,-min(gaps)),
           "negative":sum(d<0 for d in gaps),"within_mm":sum(abs(d)<=1 for d in gaps)}
    return out,observed


def summarize(rows):
    return {"n":len(rows),
            "all_clear":sum(row["minimum"]>=0 for row in rows),
            "max_overlap_one":sum(row["minimum"]>=-1 for row in rows),
            "within_one":sum(row["minimum"]>=-1 and row["maximum"]<=1 for row in rows),
            "ranges":{name:[min(row[name] for row in rows),max(row[name] for row in rows)]
                      for name in rows[0]}}


def evaluate(data):
    flake,host = data["flake"],data["host"]
    side,rim,outer = line(host["outer"]),line(host["rim"]),line(flake["outer"])
    angle = math.atan(outer[0])-math.atan(side[0])
    x,y = rotate((outer[0],1),angle)
    assert abs(x-side[0]*y)<1e-9
    out = {"side":side,"rim":rim,"outer":outer,"match_degrees":math.degrees(angle)}
    for label,theta in (("fixed",0),("turned",angle)):
        result = {}
        for horizontal,vertical in product(range(-2,3),range(-4,7)):
            info,observed = projection(host,flake,side,rim,outer,theta,horizontal/2,vertical/2)
            result[horizontal,vertical] = info
            if not horizontal and not vertical:
                out[label] = {"nominal":info,"observed":observed}
        out[label]["same_side"] = summarize([r for (h,v),r in result.items() if h==0])
        out[label]["stress"] = summarize(list(result.values()))
    return out


def run():
    sources = json.loads((HERE/"ark_measures.json").read_text())
    return {k:evaluate(v) for k,v in sources["profiles"].items()}


if __name__=="__main__":
    assert __debug__
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args = parser.parse_args()
    result = canonical(run())
    for k,v in result.items():
        print(k,v["match_degrees"])
        for mode in ("fixed","turned"):
            info = v[mode]["nominal"]
            print(mode,*(info[w] for w in ("n","mean","rms","minimum","maximum")),
                  v[mode]["stress"]["all_clear"])
    text = json.dumps(result,indent=1)+"\n"
    if args.out:
        with args.out.open("x") as f:
            f.write(text)
    else:
        assert (HERE/"ark_margin.json").read_text()==text
