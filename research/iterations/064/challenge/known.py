"""Replay the known contact from the two publication states of KH 79."""
import argparse
import json
from pathlib import Path
from statistics import median
from chord import fit, rms
from edges import render

HERE=Path(__file__).resolve().parent
PIXEL=25.4/150


def evaluate():
    data=json.loads((HERE/"known_measurements.json").read_text())
    for info in data["sources"].values():
        assert round((info["foreground"]+info["background"])/2)==info["threshold"]
    rows=[]
    for delta,run in sorted(data["runs"].items()):
        for key,coords in run["profiles"].items():
            diffs=run["upper"]+run["lower"] if key=="both" else run[key]
            assert median(diffs)==coords["shift"]
            a=[x*PIXEL for x in coords["old_right"]]
            b=[x*PIXEL for x in coords["seam"]]
            assert len(a)==len(b)==26
            geom=fit(a,b)
            rows.append(dict(delta=delta,align=key,y_shift=coords["shift"]*PIXEL,
                             before_shift=rms([x-y for x,y in zip(a,b)]),**geom))
    ref=next(r for r in rows if r["delta"]=="0" and r["align"]=="both")
    assert len(rows)==9 and round(ref["horizontal"],3)==.163
    print("KH 79 against seam of KH 79+89. Only one side in two states.")
    print("26 mm. RMS raw, translated, normal, nearest and r",
          *(round(ref[k],3) for k in ("before_shift","horizontal","normal","nearest","r")))
    return rows


if __name__ == "__main__":
    assert __debug__
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    result=render(evaluate())
    if args.out:
        with args.out.open("x") as f:
            f.write(result)
    else:
        assert (HERE/"known.tsv").read_text()==result
