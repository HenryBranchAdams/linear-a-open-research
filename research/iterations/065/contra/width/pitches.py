"""Use all eight front pitches, requiring one shared placement at both scales."""
from fractions import Fraction as Q
from collections import defaultdict
from statistics import median
from pathlib import Path
import sys
import width as w

HERE=Path(__file__).resolve().parent

def joined(step,label,size,style="ink",gap=Q(3,2),align=Q(1,2)):
    w.lines["direct"]=step
    try:
        ends=[w.placement(k,"direct",label,style,size,gap,align)[:2] for k in w.sources]
    finally:
        del w.lines["direct"]
    return max(min(w.margin),*(a for a,b in ends)),min(max(w.margin),*(b for a,b in ends))


def output():
    yield "step\tlabel\tstyle\tscale\tminimum_mm\tmaximum_mm\tpossible\tat_median"
    for step in w.steps:
        for label in w.LAYOUT:
            for style in ("ink","box"):
                for size in (Q(1),Q(4,5)):
                    a,b=joined(step,label,size,style)
                    yield "\t".join(map(str,(step,label,style,w.fixed(size),w.fixed(a),w.fixed(b),
                                            int(a<=b),int(a<=median(w.margin)<=b))))


def alignment():
    yield "label\talign\tpositions_fitting\tpitches"
    for label in w.LAYOUT:
        for align in (Q(0),Q(1,2),Q(1)):
            steps=[p for p in w.steps if (lambda pair:pair[0]<=pair[1])(joined(p,label,Q(1),align=align))]
            yield "\t".join((label,str(align),str(len(steps)),",".join(map(str,steps)) or "-"))


def check(write=False):
    aux=HERE/"alignment.tsv"
    a="\n".join(alignment())+"\n"
    if write:aux.write_text(a)
    assert aux.read_text()==a
    file=HERE/"pitches.tsv"
    data="\n".join(output())+"\n"
    if write:file.write_text(data)
    assert file.read_text()==data
    counts=defaultdict(list)
    for r in w.read('pitches'):
        if r["possible"]=="1":counts[r["label"],r["style"],r["scale"]].append(int(r["step"]))
    assert counts["3JF","ink","1.000"]==[140]
    assert sorted(counts["4K","ink","1.000"])==[140,150,172,174]
    assert not counts["3JF","box","1.000"]
    assert len(counts["4K","box","1.000"])==2
    for label in w.LAYOUT:
        print(label,counts[label,"ink","1.000"],counts[label,"box","1.000"],
              counts[label,"ink","0.800"])


if __name__=="__main__":
    check(sys.argv[1:]==["--write"])
