"""Compare untreated GORILA III scan pixels and KH 10 scale stressors.

Reports effective distances in an image. No warp chosen from the proposed
join, and no assumption about inscription content or economic model.
"""
import argparse
from itertools import product
import json
import math
from pathlib import Path
from statistics import mean, pstdev

from chord import fit as fit_edges
from registration import FRAMES, apply, fit, map_right, mapping, read_points

HERE = Path(__file__).resolve().parent
NATIVE = 25.4/150
STEPS = tuple(product((-1,0,1),repeat=2))
KEYS = ("22","29","41")


def common_scale(rows):
    """Least squares common mm per native px, no intercept."""
    pairs = [(px,mm) for k in KEYS for px,mm in zip(rows[k]["px"],FRAMES[k][2])]
    p = sum(x*y for x,y in pairs)/sum(x*x for x,_ in pairs)
    assert abs(sum(x*(x*p-y) for x,y in pairs)) < 1e-8
    return p


def factors(step):
    i,j = step
    return (1+i*3/102,1+j*2/64)


def calib(entry, key, step):
    if isinstance(step,float):
        return (step,step)
    a,b = factors(step)
    w,h = FRAMES[key][2]
    width,height = entry["px"]
    return a*w/width,b*h/height


def sample(mode, key, entry, step):
    """One horizontal extremum per vertical mm, using fixed windows."""
    sx,sy = calib(entry,key,step)
    edge = entry["edge"]
    assert len(edge) == entry["px"][1]
    values = []
    radius = .5 if mode=="photo" else .85
    # The same bins as prior photo extraction, half-mm centres below h.
    # Use the full available overlapping length, trimmed at both ends later.
    select = min if key=="41" else max
    j = .5
    while j < len(edge)*sy:
        lo,hi = max(0,math.floor((j-radius)/sy)),math.ceil((j+radius)/sy)+1
        xx = [x for r,x in enumerate(edge[lo:hi],lo)
              if x is not None and abs(r*sy-j)<=radius+1e-12]
        assert xx, (mode,key,step,j)
        values.append(sx*select(xx))
        j += 1
    return values


def registration(obs, key, entry, step):
    """Calibrate from *original* drawing mm axes to tested photo scales."""
    sx,sy = calib(entry,key,step)
    wx,hy = FRAMES[key][2]
    px,py = entry["px"]
    rows = [(g,d,p,(x*px*sx/wx,y*py*sy/hy)) for g,d,p,(x,y) in obs[key]]
    return fit(rows,"similarity")


def compare(a,b,models):
    n = min(len(a),len(b))-2
    x,y = a[1:1+n],b[1:1+n]
    fitted = fit_edges(x,y)
    differences = [u-v for u,v in zip(x,y)]
    mean_x = mean(differences)
    safe = max(differences)
    assert math.isclose(mean_x,fitted["shift"])
    assert abs(pstdev(differences)/math.hypot(1,fitted["chord"])-fitted["normal"]) < 1e-9
    assert min(safe-d for d in differences)==0
    stats = {k:fitted[k] for k in ("n","shift","clear","normal","nearest","free_normal","r")}
    stats["gap"] = safe-mean_x
    stats["widest"] = safe-min(differences)
    first,second = differences[1:16],differences[19:33]
    stats["first_to_second"] = math.sqrt(mean((d-mean(first))**2 for d in second))
    stats["signed_band_change"] = mean(first)-mean(second)
    stats["upper_gap"] = safe-mean(first)
    stats["lower_gap"] = safe-mean(second)
    # Compare 30 fixed levels too. This is the smallest number
    # covered in any mode. A change in sample length may affect rank.
    n_fixed = 30
    assert n>=n_fixed
    fixed = differences[:n_fixed]
    fixed_chord = (x[n_fixed-1]-x[0]+y[n_fixed-1]-y[0])/(2*(n_fixed-1))
    stats["normal_30"] = pstdev(fixed)/math.hypot(1,fixed_chord)
    if models:
        for name,dx in (("fit",mean_x),("clear",safe)):
            model = mapping(*models,dx)
            for coeff,value in zip("abcdef",model):
                stats[f"{name}_{coeff}"] = value
            for band,point in (("upper",(6,8)),("lower",(3,23))):
                loc = map_right(*models,dx,point)
                assert math.dist(loc,apply(model,point))<1e-9
                for idx,coord in enumerate("xy"):
                    stats[f"{name}_{band}_{coord}"] = loc[idx]-point[idx]
    return stats


def ranges(rows):
    return {k:[min(row[k] for row in rows),max(row[k] for row in rows)]
            for k in next(iter(rows))}


def run():
    data = json.loads((HERE/"scale_edges.json").read_text())
    obs = read_points()
    result = {}
    for mode in ("photo","drawing"):
        rows = data[mode]
        common = common_scale(rows)
        trials = (NATIVE,common)+STEPS
        samples = {(k,s):sample(mode,k,rows[k],s) for k in KEYS for s in trials}
        models = {(k,s):registration(obs,k,rows[k],s)
                  for k in KEYS for s in trials} if mode=="photo" else {}
        if mode=="photo":
            old = json.loads((HERE/"photo_measurements.json").read_text())
            rival = json.loads((HERE/"rival_measurements.json").read_text())["photos"]
            for k in KEYS:
                assert rows[k]["px"] == list(FRAMES[k][1][2:])
                for s,series in ((NATIVE,"scan/0"),((0,0),"axes/0")):
                    ref = (old if k!="29" else rival)["series"][series][k]
                    assert len(ref) == len(samples[k,s])
                    assert max(abs(a-b) for a,b in zip(samples[k,s],ref))<.0021, (k,s)
        def trial(k,a,b):
            pair = [models[k,a],models["41",b]] if models else None
            return compare(samples[k,a],samples["41",b],pair)
        pairs = {}
        stress = {}
        for k in ("22","29"):
            stress[k] = {(a,b):trial(k,a,b) for a,b in product(STEPS,repeat=2)}
            assert len(stress[k])==81
            pairs[k] = {"native":trial(k,NATIVE,NATIVE),
                        "common":trial(k,common,common),
                        "axes":stress[k][(0,0),(0,0)],
                        "range":ranges(stress[k].values())}
        # Both competitors use the same KH 41 scale in each comparison.
        def matched(score):
            differences = []
            for left,rival,right in product(STEPS,repeat=3):
                delta = stress["29"][rival,right][score]-stress["22"][left,right][score]
                differences.append((delta,left,rival,right))
            assert len(differences)==9**3
            reversals = [x for x in differences if x[0]<0]
            same = [x[0] for x in differences if x[1]==x[2]==x[3]]
            assert len(same)==9
            return {"n":len(differences),"reversals":len(reversals),
                    "reversal_cases":reversals, "common_stress_range":[min(same),max(same)],
                    "least_advantage":min(differences),"most_advantage":max(differences)}
        stats = {score:matched(score) for score in ("normal","normal_30")}
        result[mode] = {"native_mm_per_px":NATIVE,"shared_mm_per_px":common,
                        "pairs":pairs,"matched_stress":stats}
    return result


def canonical(item):
    if isinstance(item,float):
        return round(item,6)
    if isinstance(item,(list,tuple)):
        return [canonical(v) for v in item]
    if isinstance(item,dict):
        return {k:canonical(v) for k,v in item.items()}
    return item


if __name__ == "__main__":
    assert __debug__
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args = parser.parse_args()
    result = canonical(run())
    for name,row in result.items():
        print(name,row["shared_mm_per_px"],
              *(row["matched_stress"][key]["reversals"] for key in ("normal","normal_30")))
        for k,p in row["pairs"].items():
            print(k,*(p[mode]["normal"] for mode in ("axes","native","common","range")))
    out = json.dumps(result,indent=1)+"\n"
    if args.out:
        with args.out.open("x") as f:
            f.write(out)
    else:
        assert (HERE/"scale.json").read_text()==out
