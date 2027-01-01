"""Recover two printed Wa records independently of the 1,721 indexed rows."""
import csv
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent


def check():
    assert __debug__
    docs = runpy.run_path(str(HERE.parent / "edges.py"))["projection"]()
    gaps = {i for i in range(1001, 1862) if "HTWa" + str(i) not in docs}
    assert gaps == {1071, 1072, 1617, 1663, 1845}
    assert {"HTWd1617", "HTWd1663", "HTWa1845+1733", "HTWa1733"} <= set(docs)
    assert not any(str(i) in k for i in (1071, 1072) for k in docs)
    with (HERE / "hm454.tsv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(rows) == len({r["entity"] for r in rows}) == 31
    assert {r["cms"] for r in rows} == {"101"}
    assert [int(r["hm454"]) for r in rows] == list(range(1, 32))
    assert [r["wa"] for r in rows[16:21]] == ["1238", "1758", "1406", "1541", "-"]
    assert [r["wa"] for r in rows[28:]] == ["1856","1857","1858"]
    block = rows[:16] + rows[21:28]
    assert [int(r["wa"]) for r in block] == list(range(1063, 1086))
    assert [int(r["entity"]) for r in block[8:10]] == [1163033, 1163034]
    indexed = [docs["HTWa"+r["wa"]] for r in block if int(r["wa"]) not in gaps]
    assert len(indexed) == 21 and all([t[1] for t in d["tokens"]] == [chr(0x10601)]
                                     for d in indexed)
    print("HT Wa 1063–1085. MUSINT printed count 19, indexed 21, plate and CMS links 23.")
    print("Supplement only. HT Wa 1071 and 1072, HMs 454/9 and /10, CMS II,6.101.")


if __name__ == "__main__":
    check()
