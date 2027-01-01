"""Transfer a fixed photo fit to an independently sampled drawn edge.

Run with Python 3.12 and assertions enabled. Requires only the numerical
observations in this directory. Negative openings mean crossing in the
two-dimensional drawings, never demonstrated penetration of clay.
"""
import argparse
from itertools import product
import json
import math
from pathlib import Path
from statistics import mean

from chord import rms
from registration import FRAMES, apply, fit, mapping, read_points
from scale import HERE, NATIVE, STEPS, calib, canonical, common_scale, sample


def model(obs, key, entry, step, variant):
    wx,hy = FRAMES[key][2]
    sx,sy = calib(entry,key,step)
    px,py = entry["px"]
    xfactor,yfactor = sx*px/wx,sy*py/hy
    rows = [(g,d,p,(x*xfactor,y*yfactor)) for g,d,p,(x,y) in obs[key]
            if variant!="clear_picks" or not d]
    return fit(rows,"affine" if variant=="affine" else "similarity")


def gap_at_y(left, u, v):
    """Compare x at equal y by linear interpolation of left samples."""
    if not (1.5 <= v <= len(left)-1.5):
        return None
    t = v-.5
    j = math.floor(t)
    f = t-j
    x = (1-f)*left[j]+f*left[j+1]
    # Horizontal distance to the line through the two bracketing points
    # via its two-by-two determinant, since samples are 1 mm apart.
    det = (u-left[j])-(v-j-.5)*(left[j+1]-left[j])
    assert abs((u-x)-det)<1e-10
    return u-x


def summary(gaps):
    return {"n":len(gaps),"mean":mean(gaps),"rms":rms(gaps),
            "min":min(gaps),"max":max(gaps),"negative":sum(x<0 for x in gaps),
            "below_minus_one":sum(x< -1 for x in gaps)}


def transfer(drawings, k, m, keep):
    a,b = drawings[k],drawings["41"]
    n = min(len(a),len(b))-2
    levels = []
    for j in range(1,n+1):
        x,y = apply(m,(b[j],j+.5))
        delta = gap_at_y(a,x,y)
        levels.append((j,x,y,delta))
    valid = [(j,d) for j,_,_,d in levels if d is not None]
    out = {"omitted":n-len(valid)}
    for name,lo,hi in (("all",1,n),("upper",2,16),("lower",20,33)):
        gaps = [g for j,g in valid if lo<=j<=hi]
        assert len(gaps)>=9
        info = summary(gaps)
        if keep:
            out[name] = info
        else:
            out.update({name+"_"+key:x for key,x in info.items()})
    if keep:
        out["levels"] = levels
    return out


def run():
    data = json.loads((HERE/"scale_edges.json").read_text())
    summary_file = json.loads((HERE/"scale.json").read_text())
    obs = read_points()
    photos = data["photo"]
    drawings = {k:sample("drawing",k,v,(0,0)) for k,v in data["drawing"].items()}
    shared = common_scale(photos)
    trials = (NATIVE,shared)+STEPS
    contours = {(k,s):sample("photo",k,v,s) for k,v in photos.items() for s in trials}
    primary = {"axes":(0,0),"native":NATIVE,"common":shared}
    variants = ("similarity","clear_picks","affine")
    models = {(k,s,t):model(obs,k,v,s,t) for k,v in photos.items()
              for s in trials for t in variants}
    def test(k,left,right,source,variant,keep):
        a,b = contours[k,left],contours["41",right]
        d = [u-v for u,v in zip(a,b)][1:-1]
        dx = mean(d) if source=="fit" else max(d)
        m = mapping(models[k,left,variant],models["41",right,variant],dx)
        if left==right and left in primary.values() and variant=="similarity":
            name = next(n for n,v in primary.items() if v==left)
            old = summary_file["photo"]["pairs"][k][name]
            assert max(abs(old[source+"_"+letter]-x) for letter,x in zip("abcdef",m))<1e-6
        result = transfer(drawings,k,m,keep)
        if keep:
            result["mapping"] = m
        return result
    out = {}
    for k,src in product(("22","29"),("fit","clear")):
        variants_out = {v:{mode:test(k,step,step,src,v,v=="similarity")
                           for mode,step in primary.items()} for v in variants}
        grid = [test(k,a,b,src,"similarity",False) for a,b in product(STEPS,repeat=2)]
        stress = {name:[min(x[name] for x in grid),max(x[name] for x in grid)]
                  for name in grid[0]}
        stress["n_trials"] = len(grid)
        stress["no_crossing"] = sum(x["all_negative"]==0 for x in grid)
        stress["no_gt_1_crossing"] = sum(x["all_below_minus_one"]==0 for x in grid)
        drawn = summary_file["drawing"]["pairs"][k]["axes"]
        dx = drawn["shift" if src=="fit" else "clear"]
        local = transfer(drawings,k,(1,0,0,1,dx,0),False)
        expected = drawn["gap"] if src=="clear" else 0
        assert abs(local["all_mean"]-expected)<1e-5
        out[k+"_"+src] = dict(**variants_out,stress=stress,drawn_baseline=local)
    return out


if __name__ == "__main__":
    assert __debug__
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args = parser.parse_args()
    result = canonical(run())
    for k,v in result.items():
        s = v["stress"]
        print(k,"no crossing trials",s["no_crossing"],"of",s["n_trials"],"RMS",s["all_rms"])
        for label,row in v["similarity"].items():
            print(label,*(row["all"][j] for j in ("n","mean","rms","min","negative")),
                  row["upper"]["mean"],row["lower"]["mean"])
    out = json.dumps(result,indent=1)+"\n"
    if args.out:
        with args.out.open("x") as f:
            f.write(out)
    else:
        assert (HERE/"cross.json").read_text()==out
