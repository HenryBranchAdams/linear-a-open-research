"""Replay the HT 125a landmark comparisons. No image data required."""
import csv
from pathlib import Path
import runpy


def replay():
    base = Path(__file__).resolve().parent
    with (base / "angles.tsv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(rows) == 34
    assert len({(r["id"], r["reading"]) for r in rows}) == len(rows)
    def offset(r):
        return tuple(int(r[f"right_{k}"]) - int(r[f"fan_{k}"]) for k in "xy")
    target = offset(next(r for r in rows if r["id"] == "125a.4"))
    assert target == (28, 52)
    for code in ("618", "622"):
        allrows = [r for r in rows if r["reading"] == code]
        assert len(allrows) == 16
        for preserve in ("all", "continuous", "core", "point"):
            use = [r for r in allrows if r["fan_x"] != "?" and not r["id"].startswith("125a.")]
            if preserve == "continuous":
                use = [r for r in use if r["local"] != "interrupted"]
            if preserve == "core":
                use = [r for r in use if r["grade"] == "core"]
            if preserve == "point":
                use = [r for r in use if r["local"] == "point"]
            nearest = min((max(abs(x-y) for x,y in zip(target, offset(r))), r["id"]) for r in use)
            deepest = max((offset(r)[1], r["id"]) for r in use)
            print(code, preserve, len(use), "max_dy", deepest, "min_Linf", nearest)
            if preserve == "all":
                assert deepest == ((53, "56b.1") if code == "618" else (54, "100.5"))
            if preserve == "point":
                assert deepest[0] < target[1]
    reader = runpy.run_path(str(base.parents[1]/"049"/"reader"/"read.py"))
    a, b = [reader["annotate"]("HT125"+side)["tokens"] for side in "ab"]
    assert (a[8][2], a[10][2], a[14][2], a[18][2]) == ("OLE+U","OLE+MI","SA-RA₂","OLE")
    assert b[15][2] == "10" and b[14][2] == "*304"
    print("HT 125a.4 copy dx,dy", target, "HT 125b.4 corrected ten retained")


if __name__ == "__main__":
    replay()
