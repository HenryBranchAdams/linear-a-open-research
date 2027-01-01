"""Selected counterfactual restoration of the missing KA arc on KH 41."""
from __future__ import annotations

import csv
import io
import sys

from gap import HERE, FRAMES, MEAS, apply, edges, intervals, placements, score, shape, walls


def reflected(cx,m):
    (x0,_,w,_),_,(W,_) = FRAMES["41"]
    centre = (cx-x0)*W/w
    arc = shape("KA41")[0]
    # Reflect the right part only. Close to its leftmost endpoints.
    left = [(2*centre-x,y) for x,y in arc if x>=centre]
    assert len(left)>=7
    return [apply(m,p) for p in ([arc[0]]+left+[arc[-1]])]


def combined(cx,m):
    wall = walls(m)
    if cx:
        wall[-1] += edges([reflected(cx,m)])
    return wall


def rows():
    for cx in (81,84,87):
        for mode,m in placements():
            wall = combined(cx,m)
            for name,r in MEAS.items():
                if r["state"] not in ("in","edge"):
                    continue
                for scale in (1,.75,.5):
                    d = intervals(shape(name,scale),wall)
                    b,f,_ = score(d)
                    # Independently enumerate grid positions with margin at each allowance.
                    assert min(v[1] for v in d)>30 and max(v[2] for v in d)<58
                    accepted = []
                    for delta in (0,.5,1,2):
                        ok = any(max(l-delta,a)<=i/4<=min(r+delta,c)
                                 for y,l,r,a,c in d for i in range(112,241))
                        assert ok == (b is not None and b[0]>=-delta)
                        accepted.append("+" if ok else ".")
                    yield dict(cx=cx,pose=mode,name=name,scale=scale,
                               margin=round(b[0],4) if b else "-",
                               continuous=round(f[0],4) if f else "-",
                               x=b[1] if b else "-",y=b[2] if b else "-",
                               passes="".join(accepted))


def table():
    out = io.StringIO()
    data = list(rows())
    w = csv.DictWriter(out,fieldnames=list(data[0]),delimiter="\t",lineterminator="\n")
    w.writeheader()
    w.writerows(data)
    return out.getvalue()


if __name__ == "__main__":
    result = table()
    if sys.argv[1:]:
        assert sys.argv[1:] == ["--new"]
        with (HERE/"arc.tsv").open("x") as f:
            f.write(result)
    else:
        assert result == (HERE/"arc.tsv").read_text()
    for line in result.splitlines():
        if line.startswith("84\tsimilarity_clear") and line.split("\t")[3]=="1":
            print(line)
