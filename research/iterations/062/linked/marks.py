"""Compare printed mark shapes without reading account quantities."""
from fractions import Fraction as F
from statistics import median
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
TARGET="b_SARU"
BOTH={"a_SARU_top","a_SARU_bottom"}
DIV={"a_header","b_header"}


def measure(r,feature):
    return F(r["width"],r["height"]) if feature=="ratio" else F(r[feature])


def compare(rows,feature,extra):
    ten=rows.keys()-DIV-{TARGET}
    if not extra:
        ten=ten-BOTH
    assert len(ten)==(11 if extra else 9)
    def call(k):
        value=measure(rows[k],feature)
        ds=[abs(value-median(measure(rows[z],feature) for z in group if z!=k)) for group in (DIV,ten)]
        return "ten" if ds[1]<ds[0] else "divider" if ds[0]<ds[1] else "tie"
    misses={k:call(k) for k in sorted(DIV|ten)
            if call(k)!=("divider" if k in DIV else "ten")}
    return dict(target=call(TARGET),n=len(ten|DIV),wrong_or_tied=misses,
                upper=call("a_SARU_top"),lower=call("a_SARU_bottom"))


def score():
    data=json.loads((HERE/"measures.json").read_text())
    assert len(data)==84
    for r in data:
        assert 0<r["area"]<=r["width"]*r["height"]
        assert not r["edge"] and r["area"]>r["runner_up"]
    results=[]
    for source in ["I.154","SigLA"]:
        for cut in [94,150,205]:
            rows={r["mark"]:r for r in data if r["source"]==source and r["cut"]==cut}
            assert len(rows)==14
            for extra in (False,True):
                for feature in ["width","ratio","area"]:
                    results.append(dict(source=source,cut=cut,include_twenty_strokes=extra,
                                        feature=feature,**compare(rows,feature,extra)))
    return results


if __name__=="__main__":
    print(json.dumps(score(),indent=2))
