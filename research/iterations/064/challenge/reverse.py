"""Check whether the right-outline search and the left-outline search agree."""
from __future__ import annotations

import argparse
import json
import math
import re
import statistics
from pathlib import Path

from edges import best, grouping, number, records, render, site

HERE = Path(__file__).resolve().parent


def load():
    primary, _ = records()
    additional = json.loads((HERE/"reverse_measurements.json").read_text())["complement"]
    assert set(primary) == set(additional)
    for key, obs in primary.items():
        extra = additional[key]
        assert extra["side"] != obs["side"]
        assert len(extra["x_mm"]) == len(obs["x_mm"]) == len(extra["stroke"])
        assert all(v is None or 0 <= v <= obs["dims_mm"][0] for v in extra["x_mm"])
        obs[obs["side"]] = {k:obs[k] for k in ("stroke", "x_mm")}
        obs[extra["side"]] = extra
    return primary


def flags(key, obs, side):
    out = []
    if site(grouping(key)) != "Katre73":
        out.append("site")
    if key == "79":
        out.append("superseded")
    if not 7 <= obs["dims_mm"][2] <= 9:
        out.append("thick")
    if obs["hand"] not in ("1", "1?", "?"):
        out.append("hand")
    if re.search("s{6}", obs[side]["stroke"]):
        out.append("continuous")
    if obs["top_mm"] < 5:
        out.append("broken")
    return out


def first_to_rest(ref, cand, down):
    # "ref" is the left envelope of the piece to be placed on the right.
    # The sampled right edge (cand) moves down where permitted.
    d = [(j+down, x-ref[j+down]) for j,x in enumerate(cand)
         if 0 < j < min(len(cand),len(ref)-down)-1
         and x is not None and ref[j+down] is not None]
    first = [v for i,v in d if 2 <= i < 17]
    lower = [v for i,v in d if i >= 17]
    shift = statistics.mean(first)
    other = statistics.mean(lower) if lower else None
    def error(values, center):
        return math.sqrt(statistics.mean((v-center)**2 for v in values))
    return dict(first_shift=shift, first_fit=error(first, shift), lower_n=len(lower),
                lower_shift=other, lower_fit=error(lower, other) if lower else None,
                pred_lower=error(lower, shift) if lower else None,
                pred_first=error(first, other) if lower else None)


def score(data, left, right):
    # In the object pair, left supplies the right outline. Right supplies the left outline.
    assert grouping(left) != grouping(right)
    reasons = flags(left, data[left], "R")
    ref = data[right]["L"]["x_mm"]
    cand = data[left]["R"]["x_mm"]
    fit = best(ref, cand, range(10) if "broken" in reasons else [0])
    if fit is None:
        reasons.append("short")
    row = dict(left=left, right=right, left_group=grouping(left), flags=",".join(reasons) or "primary")
    row.update(dict(shift_y=fit["shift"], n=fit["n"], n1=fit["n1"], shift_x=-fit["offset"],
                    rms=fit["rms"]) if fit else dict(shift_y=None,n=0,n1=0,shift_x=None,rms=None))
    projected = first_to_rest(ref, cand, row["shift_y"]) if fit else {}
    for k in ("first_shift","first_fit","lower_n","lower_shift","lower_fit","pred_lower","pred_first"):
        row[k] = projected.get(k)
    return row


def rank(data):
    key = lambda r:(r["rms"] if r["rms"] is not None else math.inf,
                    number(r["left"]), number(r["right"]), r["left"], r["right"])
    reverse = sorted([score(data, l, "41") for l in data if l != "41"], key=key)
    lefts = [l for l in data if not flags(l, data[l], "R")]
    rights = [r for r in data if not flags(r, data[r], "L")]
    assert all(len(a)==len({grouping(k) for k in a}) for a in (lefts, rights))
    pairs = sorted([score(data,l,r) for l in lefts for r in rights if grouping(l)!=grouping(r)], key=key)
    orig = next(r for r in reverse if r["left"]=="22")
    assert orig in pairs and round(orig["rms"], 3) == .681
    print("matrix", len(lefts), "by", len(rights), "excluding self,", len(pairs), "evaluated")
    for label, rows in (("reverse",[r for r in reverse if r["flags"]=="primary"]),
                        ("forward",[r for r in pairs if r["left"]=="22" and r["flags"]=="primary"]),
                        ("all",[r for r in pairs if r["flags"]=="primary"])):
        for cutoff in [8,25]:
            eligible = [r for r in rows if r["n"] >= cutoff]
            print(label, cutoff, "mm", len(eligible), "rank (all, first fit, lower prediction)",
                  *(1+sum(r[k]<orig[k] for r in eligible if r[k] is not None)
                    for k in ("rms", "first_fit", "pred_lower")))
    return {"reverse.tsv":reverse, "matrix.tsv":pairs}


if __name__ == "__main__":
    assert __debug__
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="write two new files in this directory")
    args = parser.parse_args()
    for filename, rows in rank(load()).items():
        output = render(rows)
        if args.out:
            with (args.out/filename).open("x") as f:
                f.write(output)
        else:
            assert output == (HERE/filename).read_text()
