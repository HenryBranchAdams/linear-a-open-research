"""Offline verification of transformations and the post-release calibration."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from administrative import score,K,D


def check():
    assert (HERE/"administrative.json").read_text()==json.dumps(score(),ensure_ascii=False,indent=2)+"\n"
    for fold,expected in [("development",16),("holdout",31)]:
        assert sum(r["split"]==fold for r,d in D.values())==expected
    assert len({r["id"] for r,d in D.values()})==47
    for uid,src in K["documents"].items():
        doc=D[src["number"]][1]
        assert doc["id"]==uid
        for line in doc["lines"]:
            for t in line["tokens"]:
                if t["t"] in ("word","unit","item"):
                    assert t["v"] in K["vocabulary"]
                if t["t"]=="number":
                    assert type(t["v"])==int and t["v"]>0
    print("C062 PY Ab commitments, 47 records and post-release schedule passed")


if __name__=="__main__":
    check()
    if len(sys.argv)>1:
        assert len(sys.argv)==2
        from prepare import generate,save,VOCAB,ATTRIBUTION,SOURCE
        from roles import key
        with TemporaryDirectory() as tmp:
            out=Path(tmp)
            rows,docs=generate(Path(sys.argv[1]),out)
            save(out/"key.json",key(rows,docs,VOCAB,ATTRIBUTION,SOURCE))
            for name in ("key","development","holdout"):
                assert (out/(name+".json")).read_bytes()==(HERE/(name+".json")).read_bytes()
        print("All three files reproduced from the pinned DĀMOS release")
