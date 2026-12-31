"""KH 22. Chord-normal and nearest-polyline challenge on frozen edge samples."""
from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path
import statistics as st

from edges import grouping, number, render
from reverse import load, flags

HERE = Path(__file__).resolve().parent


def rms(xs):
    return math.sqrt(st.mean(x*x for x in xs))


def nearest(x, y, poly):
    """Euclidean distance to finite segments, including both endpoints."""
    minimum = math.inf
    prev = poly[0]
    for point in poly[1:]:
        dx, dy = point[0]-prev[0], point[1]-prev[1]
        xx, yy = x-prev[0], y-prev[1]
        t = min(1, max(0, (xx*dx+yy*dy)/(dx*dx+dy*dy)))
        minimum = min(minimum, (xx-t*dx)**2 + (yy-t*dy)**2)
        prev = point
    return math.sqrt(minimum)


def projection(left, right, shift, slope):
    diff = [x-y-shift for x,y in zip(left,right)]
    a = list(zip(left, range(len(diff))))
    b = list(zip([x+shift for x in right], range(len(diff))))
    distances = [nearest(x,y,a) for x,y in b] + [nearest(x,y,b) for x,y in a]
    return dict(horizontal=rms(diff), normal=rms(diff)/math.hypot(1, slope),
                nearest=rms(distances))


def fit(a, b):
    n = len(a)
    assert n == len(b) and n > 2
    ma = (a[-1]-a[0])/(n-1)
    mb = (b[-1]-b[0])/(n-1)
    slope = (ma+mb)/2
    diffs = [x-y for x,y in zip(a,b)]
    dx = st.mean(diffs)
    clear = max(diffs)
    result = dict(n=n, left_slope=ma, right_slope=mb, chord=slope, shift=dx, clear=clear)
    result.update(projection(a,b,dx,slope))
    result.update({"free_"+k:v for k,v in projection(a,b,clear,slope).items()})
    assert result["nearest"] <= result["horizontal"] + 1e-10
    assert result["free_nearest"] <= result["free_horizontal"] + 1e-10
    assert abs(result["horizontal"]-st.pstdev(diffs)) < 1e-9
    def fluctuations(x):
        k, z = st.linear_regression(range(n),x)
        return [y-z-k*i for i,y in enumerate(x)]
    ra, rb = fluctuations(a), fluctuations(b)
    result["detrended"] = rms([x-y for x,y in zip(ra,rb)])
    result["linear_a"], result["linear_b"] = rms(ra), rms(rb)
    result["r"] = st.correlation(ra,rb) if min(rms(ra), rms(rb))>1e-8 else None
    return result


def pair(ref, cand):
    n = min(len(ref), len(cand))
    if n < 11:  # no eight samples at 2.5 through 16.5 after trimming ends
        return None
    left, right = ref[1:n-1], cand[1:n-1]
    # Unknown samples would interrupt these polylines.
    assert None not in left and None not in right
    return fit(left, right)


def all_pairs(data):
    groups = [k for k in data if k not in ("7b", "93b", "97b", "79")]
    assert len(groups) == len(set(grouping(k) for k in groups)) == 101
    def suitable(k, side):
        return not {"continuous", "broken"}.intersection(flags(k, data[k], side))
    for l, r in itertools.permutations(groups, 2):
        if not suitable(l, "R") or not suitable(r, "L"):
            continue
        left, right = data[l], data[r]
        geom = pair(left["R"]["x_mm"], right["L"]["x_mm"])
        if not geom:
            continue
        primary = not flags(l,left,"R") and not flags(r,right,"L")
        large = abs(left["dims_mm"][2]-right["dims_mm"][2]) >= 3
        different = left["hand"].isdigit() and right["hand"].isdigit() and left["hand"] != right["hand"]
        opposite = geom["left_slope"]*geom["right_slope"] < 0
        yield dict(left=l, right=r, primary=int(primary), thick=int(large),
                   hand=int(different), opposite=int(opposite), **geom)


def evaluate():
    data = load()
    rows = sorted(all_pairs(data), key=lambda x:(x["normal"],number(x["left"]),number(x["right"])))
    original = next(r for r in rows if r["left"]=="22" and r["right"]=="41")
    assert original["primary"] and round(original["horizontal"],3)==.681
    assert sum(r["primary"] for r in rows) == 59
    assert sum(r["primary"] and r["n"]>=25 for r in rows) == 45
    print("Original", {k:round(v,3) for k,v in original.items() if isinstance(v,float)})
    fields = ("horizontal","normal","nearest","free_normal","free_nearest","detrended")
    print("Other pairs at or below original. Fields:", *fields)
    for min_n in (0,25):
        others = [r for r in rows if r!=original and r["n"]>=min_n]
        for cls in ("all","primary","thick","hand","opposite"):
            group = [r for r in others if cls=="all" or r[cls]]
            print(min_n, cls, len(group), *(sum(r[k]<=original[k] for r in group) for k in fields))
    photos=json.loads((HERE/"photo_measurements.json").read_text())["series"]["axes/0"]
    for r in ("41","54"):
        result = pair(photos["22"], photos[r])
        rows.append(dict(left="photo22", right=r, primary="-", thick="-", hand="-", opposite="-", **result))
        print("photo 22 vs",r, *(round(result[k],3) for k in fields))
    return rows


if __name__ == "__main__":
    assert __debug__
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    out = render(evaluate())
    if args.out:
        with args.out.open("x") as f:
            f.write(out)
    else:
        assert out == (HERE/"chord.tsv").read_text()
