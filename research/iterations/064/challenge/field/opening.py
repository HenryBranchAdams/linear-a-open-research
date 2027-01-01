"""Intersection tests for the whole proposed opening, plus narrow amounts."""
from __future__ import annotations

import csv
import io
import sys

from arc import combined
from gap import (HERE, MEAS, apply, edges, exact, intervals, placements,
                 ranges, read, score, segment, shape)

UP = {r["name"]:r for r in read("upper.tsv")}


def tests(m,cx):
    def compare(first,second):
        def seg(group):
            return [segment(*p,*q) for p,q in group]
        # Maximally violated lower bound for a fixed right-hand path.
        return -exact(seg(second),[seg(first)],0)[0]
    def source(k):
        return shape(k,records=UP)

    upper = edges([[apply(m,p) for p in line] for line in source("three41")])
    limit = edges(source("marginTop22"))
    assert min(p[1] for s in upper for p in s)>=limit[0][0][1]
    assert max(p[1] for s in upper for p in s)<=limit[-1][1][1]
    a = compare(limit,upper)
    b = compare(edges(source("A626")),upper)
    c = compare(edges(source("edge22")),upper)
    left,_,ink,ka = combined(cx,m)
    d,e = compare(left,ka),compare(ink,ka)
    return a,b,c,d,e


def narrow(wall,name):
    path = shape(name)
    h = ranges(path)[3]
    data = intervals(path,wall)
    restricted = [row for row in data if row[0]+h<=29.9]
    def yes(rows,width):
        if not rows:
            return "x"
        best = score([(y,l+width/2,r-width/2,a+width,b-width)
                      for y,l,r,a,b in rows])[0]
        return "+" if best and best[0]>=0 else "."
    return "".join(yes(choices,w) for choices in (data,restricted) for w in (0,.6))


def rows():
    for pose,m in placements():
        for cx in (0,81,84,87):
            a,b,c,d,e = tests(m,cx)
            row = dict(pose=pose,cx=cx)
            for name,v in zip(("top_field","top_A626","top_trace","lower_field","lower_A303"),
                              (a,b,c,d,e)):
                row[name]=round(v,4) if v<999 else "-"
            row["centre"] = int(min(a,b,c,d,e)>=0)
            row["broad"] = int(min(a,d)>=.3 and min(b,c,e)>=.6)
            wall = combined(cx,m)
            for name,r in MEAS.items():
                if r["state"] in ("in","edge"):
                    row[name] = narrow(wall,name)
            yield row


def table():
    out = io.StringIO()
    data = list(rows())
    w = csv.DictWriter(out,fieldnames=list(data[0]),delimiter="\t",lineterminator="\n")
    w.writeheader()
    w.writerows(data)
    return out.getvalue()


if __name__=="__main__":
    result=table()
    if sys.argv[1:]:
        assert sys.argv[1:]==["--new"]
        with (HERE/"opening.tsv").open("x") as f:
            f.write(result)
    else:
        assert result==(HERE/"opening.tsv").read_text()
    for line in result.splitlines():
        print(*line.split("\t")[:9])
