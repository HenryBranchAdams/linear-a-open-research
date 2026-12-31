"""Evaluate the predeclared ten extra samples, then all nine rival contacts."""
from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path
import statistics as st

from chord import pair, rms
from edges import render
from reverse import load

HERE = Path(__file__).resolve().parent


def nine(dataset, photos):
    for a,b in itertools.product(("22","29","60"),("41","12","54")):
        x,y = photos[a], photos[b]
        fit = pair(x,y)
        prefix = pair(x[:39],y[:39])
        matched = pair(x[:27],y[:27]) if len(x)>=27 and len(y)>=27 else None
        output = dict(dataset=dataset, left=a, right=b, **fit, first_n=prefix["n"],
                      first_shift=prefix["shift"], first_rms=prefix["horizontal"],
                      first_normal=prefix["normal"], same_25=matched["horizontal"] if matched else None)
        if min(len(x),len(y)) >= 50:
            d = [x[i]-y[i]-prefix["shift"] for i in range(39,49)]
            output.update(new_rms=rms(d), new_limit=2*prefix["horizontal"],
                          gap_max=-min(d), overlap=max(0,max(d)),
                          failure=int(rms(d)>2*prefix["horizontal"] or max(d)>3))
        else:
            output.update(new_rms=None, new_limit=None, gap_max=None, overlap=None, failure=None)
        yield output


def short_stress(dataset, photos):
    """Exploratory, equal lengths. Downward positive for the piece at right.

    Evaluate all 35 top-offset and slope combinations on the same 21 bins.
    Exclude two extra bins near the ends to accommodate the offset.
    """
    rows=[]
    for l,r in itertools.product(("22","29","60"),("41","12","54")):
        x,y = photos[l], photos[r]
        for down in (-2,-1,0,1,2):
            for angle in (-3,-2,-1,0,1,2,3):
                slope = math.tan(math.radians(angle))
                diffs = [x[i]-y[i-down]-i*slope for i in range(3,24)]
                rows.append(dict(dataset=dataset,left=l,right=r,down=down,angle=angle,
                                 rms=st.pstdev(diffs),noncross=rms([max(diffs)-z for z in diffs])))
    return rows


def evaluate():
    extra=json.loads((HERE/"rival_measurements.json").read_text())
    drawings=load()
    profiles={}
    for key in ("22","29","60","41","54","12"):
        side = "R" if key in ("22","29","60") else "L"
        profiles[key]=drawings[key][side]["x_mm"]+extra["additional_mm"].get(key,[])
    rows=list(nine("drawings", profiles))
    stress=short_stress("drawings", profiles)
    photos=json.loads((HERE/"photo_measurements.json").read_text())["series"]
    new=extra["photos"]
    for k,v in sorted(new["series"].items()):
        combined = photos[k] | v
        rows.extend(nine(k,combined))
        if k=="axes/0":
            stress.extend(short_stress(k,combined))
    print("Fixed continuation, drawings and photographs")
    for row in rows:
        if row["dataset"] in ("drawings", "axes/0") and row["new_rms"] is not None:
            print(row["dataset"],row["left"],"to",row["right"],
                  *(round(row[k],3) for k in ("first_rms","new_limit","new_rms","gap_max","overlap","failure")))
    d=[r for r in rows[:9] if r["failure"]]
    assert len(d)==2 and all(r["overlap"]<3 for r in d)
    assert [round(r["new_rms"],3) for r in d]==[4.595,10.658]
    for key in ("drawings","axes/0"):
        group=[r for r in stress if r["dataset"]==key]
        assert len(group)==315
        for metric in ("rms","noncross"):
            ordered=sorted(group,key=lambda r:r[metric])
            direct=next(r for r in ordered if (r["left"],r["right"])==("22","41"))
            first_alt=next(r for r in ordered if (r["left"],r["right"])!=("22","41"))
            print(key,metric,"21 common heights, best 22 41",
                  round(direct[metric],3),"best alternative",first_alt["left"],first_alt["right"],
                  round(first_alt[metric],3))
    assert len(rows)==117
    for label in sorted({r["dataset"] for r in rows}):
        variants=[r for r in rows if r["dataset"]==label]
        assert len(variants)==9
        for metric in ("normal","nearest","free_nearest"):
            winner=min(variants,key=lambda r:r[metric])
            assert (winner["left"],winner["right"])==("22","41")
    return {"rivals.tsv":render(rows), "top_stress.tsv":render(stress)}


if __name__ == "__main__":
    assert __debug__
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,help="two new files in this directory")
    args=parser.parse_args()
    for name,txt in evaluate().items():
        if args.out:
            with (args.out/name).open("x") as f:
                f.write(txt)
        else:
            assert (HERE/name).read_text()==txt
