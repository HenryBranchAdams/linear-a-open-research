"""HT 125a. Recheck fixed photographic probes and drawing location."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import statistics as st
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from registration import apply, fit, rms, canonical


def probes():
    data = json.loads((HERE/"profiles.json").read_text())
    assert data["ledger"]==hashlib.sha256((HERE/"probes.tsv").read_bytes()).hexdigest()
    assert all(data[k] in (HERE/"MARKS.md").read_text() for k in ("book","photo"))
    result = {}
    for label,profiles in data["profiles"].items():
        values = profiles["0.93"]["5"]
        medians = [st.median(series) for runs in profiles.values() for series in runs.values()]
        assert len(medians)==6
        result[label] = {"n":len(values),"median":st.median(values),
                         "positive":sum(x>0 for x in values),
                         "median_range":[min(medians),max(medians)]}
    assert len(result)==21
    return result


def points():
    with (HERE/"landmarks.tsv").open() as f:
        return [(row["glyph"],False,(int(row["photo_x"]),int(row["photo_y"])),
                 (int(row["ink_x"]),int(row["ink_y"])))
                for row in csv.DictReader(f,delimiter="\t")]


def transfer():
    rows = points()
    points_of_interest = {"gap3_top":(194,230),"gap3_base":(192,249),
                          "third_or_ray":(232,284),"small2":(215,190),"small4":(262,318)}
    result = {}
    for mode in ("translation","similarity","affine"):
        m = fit(rows,mode)
        omitted = {}
        errors = []
        for group in sorted({r[0] for r in rows}):
            alt = fit([r for r in rows if r[0]!=group],mode)
            omitted[group] = alt
            errors.extend(math.dist(apply(alt,p),q) for g,_,p,q in rows if g==group)
        assert len(errors)==len(rows)
        targets = {}
        for k,p in points_of_interest.items():
            refs = [apply(a,p) for a in omitted.values()]
            targets[k] = {"at":apply(m,p),
                          "omission_range":[[min(vals),max(vals)] for vals in zip(*refs)]}
        result[mode] = {"matrix":m,"held_group_rms":rms(errors),"largest":max(errors),
                        "locations":targets}
    return result


def run():
    assert __debug__
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args = parser.parse_args()
    result = canonical({"profiles":probes(),"mapping":transfer()})
    for k,p in result["mapping"].items():
        print(k,round(p["held_group_rms"],2),
              *(tuple(round(u,1) for u in x["at"]) for x in p["locations"].values()))
    out = json.dumps(result,indent=1)+"\n"
    if args.out:
        with args.out.open("x") as f:
            f.write(out)
    else:
        assert out==(HERE/"results.json").read_text()


if __name__=="__main__":
    run()
