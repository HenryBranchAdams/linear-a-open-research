"""HT 127b correction audit. Python 3.12 and campaign Z3 library."""
from collections import Counter
from csv import DictReader
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ITER = HERE.parents[3]
sys.path[:0] = [str(ITER / "056"), str(ITER)]
from cases import Study
from check_056_060 import replay


def registry():
    # C049 offline reader projection and C061's edition alignment.
    # Keep only the same HT faces in the existing AB81-02 inventory.
    mod = runpy.run_path(str(ITER / "049/reader/read.py"))
    ht = {k: mod["annotate"](k) for k in mod["d"] if k.startswith("HT")}
    held = {k: v for k, v in ht.items() if v["genre"] == "Tablet"
            and any("𐙂𐘁" in t[1] for t in v["tokens"])}
    with (HERE / "controls.tsv").open() as txt:
        checks = list(DictReader(txt, delimiter="\t"))
    with (ITER / "061/evidence/editions.tsv").open() as txt:
        aligned = {r["face"]: r for r in DictReader(txt, delimiter="\t")
                   if r["face"].startswith("HT") and "KU-RO" in r["fields_in_order"]}
    assert set(held) == set(aligned) == {r["face"] for r in checks}
    assert len(checks) == len(held) == 33
    assert all(r["page"] == aligned[r["face"]]["page"] for r in checks)
    assert {k for k,v in held.items() if any("[[" in (t[2] or "") for t in v["tokens"])} == {"HT127b"}
    assert [t[2] for t in held["HT127b"]["tokens"] if t[3] == "integer"] == [
        "156", "72", "24", "15", "11", "[[14]]", "292"]
    def labels(k):
        return [t[2] for t in ht[k]["tokens"] if t[2] and t[2] != "\n"]
    assert {k for k in ht if "U-*325-ZA" in labels(k)} == {"HT10a", "HT85a"}
    assert [(labels(k)[i],labels(k)[i+1]) for k in ["HT10a","HT85a"]
            for i,w in enumerate(labels(k)) if w in ("DA-RI-DA","DA-RE","U-*325-ZA")] == [
           ("DA-RE","16"), ("U-*325-ZA","4"), ("U-*325-ZA","14"),
           ("DA-RI-DA","8"), ("DA-RI-DA","12"), ("U-*325-ZA","6"), ("DA-RE","4")]
    assert labels("HTWc3024")[-1] == "6"
    print(len(held), "faces", Counter(r["result"] for r in checks))
    print("indexed hands", {r["face"]: held[r["face"]]["hand_index"] or "-"
                            for r in checks if r["result"] in {"row","closing","target"}})


def enumerate_readings():
    # Pre-join transcription and corrected edition are alternative sources,
    # not contemporaneous records. Crossed combinations are stress tests.
    yield "prefix\tKU\tcompound\tfull_without_14\tfull_with_14\tneeded\tsubsets\texact_masks"
    for p,k,m in product((0,3),(72,82),(15,16)):
        items = [p,156,k,24,m,11,14]
        masks = list(product(*(range(2 if x else 1) for x in items)))
        exact = ["".join(map(str, mask)) for mask in masks
                 if sum(a*b for a,b in zip(items,mask)) == 292]
        if p==0 and m==15:
            assert exact == (["0111111"] if k==72 else [])
        if (p,k,m)==(3,82,16):
            assert exact == ["0111101","1111110"]
        bare = sum(items[:-1])
        yield "\t".join(map(str,[p,k,m,bare,bare+14,292-bare,len(masks),",".join(exact) or "-"]))


def arithmetic():
    # No nominal values imported from reader fraction typography.
    j,e = Q(1,2),Q(1,4)
    nine = sum((5+j+e,10,4,2,2+j,2+j,4+e))
    assert nine == 31 and (30+j+e-nine,31+j+e-nine) == (-e,j+e)
    assert sum((3,3,8,2,2,2,4)) == 24  # companion b
    assert [62+x+7+18+4 for x in [20,22,30,32]] == [111,113,121,123]
    assert [15+6+x+10 for x in [4,5]] == [35,36]
    assert 10+4+1 == 15
    assert 45+j+20+j+29 == 95
    assert 12+12+6+24+5+3+4 == 66
    # Test the shared-label ratio against all three overlaps.
    assert Q(4,6)==Q(8,12) and (16+j)/4 != Q(4,6)
    assert Q(14,6) != Q(8,12) and Q(10,6) != Q(8,12)
    assert sum((4,16+j,6,14,2+j,8,3)) == sum((4,16+j,4,6,10,2+j,8,3)) == 54
    assert 82+4 == 72+14 and 156+86+24+15+11 == 292
    stamps = (7, 1, 6)  # BCH 113 (1989), 432, 434, 436 n.25
    gross, filled, written = stamps
    assert gross != written and gross - filled == written
    assert all(1+j != n for n in (1,2,4))
    assert 4*e == 1 and 4*j == 2


def model(folder):
    study = Study(folder,"k m z d h x t u s r j e")
    def ask(name, defs, sat=True):
        study.test(name,defs,"sat" if sat else "unsat",not sat)
    base = {
        "b5_KU":"(or (= k 72) (= k 82))",
        "b5_compound":"(= m 15)",
        "b6_erased":"(or (= z 0) (= z 14))",
        "b6_retained":"(= d 11)",
        "outside":"(= h 0)",
        "b4_scope":"(or (= x 0) (= x 156))",
        "subtotal":"(= t (+ x k 24 m d z h))"}
    exact = base | {"b7":"(= t 292)"}
    ask("base",base)
    ask("exact",exact)
    ask("exact_other",exact|{"other":"(not (and (= k 72) (= z 14) (= x 156)))"},False)
    ask("current",base|{"excluded":"(= z 0)"})
    ask("current_exact",exact|{"excluded":"(= z 0)"},False)
    ask("strict_retention",exact|{"retention":"(= z 14)"})
    ask("separate",exact|{"first":"(= x 0)"},False)
    ask("superseded15",exact|{"b5_compound":"(= m 0)"},False)
    ask("superseded11",exact|{"b6_retained":"(= d 0)"},False)
    ask("both_erased_once",exact|{"earlier":"(= k 82)","retention":"(= z 14)"},False)
    ask("unknown4",exact|{"b6_erased":"(= z 4)","earlier":"(= k 82)"})
    ask("carry_above",exact|{"outside":"(= h 13)","excluded":"(= z 0)"},False)
    ask("carry_unbounded",exact|{"outside":"(> h 0)","excluded":"(= z 0)"})
    ask("peruzzi",exact|{"outside":"(= h 3)","b5_compound":"(= m 16)",
                        "earlier":"(= k 82)","excluded":"(= z 0)"})
    # Timestamps use an arbitrary order axis. Regional erasure u precedes
    # current closing s. Cancellation of the distinct .6 entry r is free.
    time = exact | {"reuse":"(< u s)","deletion":"(< u r)","distinct":"(not (= r s))"}
    ask("gross_written_before",time|{"early":"(< s r)"})
    ask("gross_written_after",time|{"late":"(< r s)"})
    fractions={"proper":"(and (> j 0) (> e 0) (< (+ j e) 1))"}
    # 29+(J+E)+2J+E compared to (30 or 31)+(J+E).
    for title,n in [("before",1),("after",2)]:
        ctrl=fractions|{"closure":f"(= (+ (* 2 j) e) {n})"}
        ask("HT9_"+title,ctrl,n==1)
        ask("HT9_"+title+"_half",ctrl|{"half":"(= (* 2 j) 1)"},False)
    ask("HT94",{"tens":"(or (= x 0) (= x 10))","units":"(or (= z 0) (= z 2))",
                "all":"(= (+ 62 20 7 18 4 x z) 110)"},False)
    ask("HT118",{"row":"(or (= x 4) (= x 5))",
                 "all":"(= (+ 15 6 x 10) 30)"},False)
    study.save()
    return {k:v["status"] for k,v in study.answers.items()}


def verify(write=False):
    registry()
    arithmetic()
    out=HERE/"variants.tsv"
    text="\n".join(enumerate_readings())+"\n"
    if write:
        out.write_text(text)
        model(HERE)
    assert out.read_text()==text
    with TemporaryDirectory() as tmp:
        p=Path(tmp)
        saved=json.loads((HERE/"results.json").read_text())["cases"]
        assert model(p)=={k:v["status"] for k,v in saved.items()}
        files={f.name for f in (p/"queries").glob("*.smt2")}
        assert files=={f.name for f in (HERE/"queries").glob("*.smt2")}
        count=Counter()
        for name in sorted(files):
            q=HERE/"queries"/name
            assert q.read_bytes()==(p/"queries"/name).read_bytes()
            replay(q,p/"again.smt2",count)
        print("PASS HT127b",dict(count))


if __name__=="__main__":
    write=sys.argv[1:]==["--write"]
    sys.argv=sys.argv[:1]
    verify(write)
