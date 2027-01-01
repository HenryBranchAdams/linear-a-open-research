"""Check explicit editorial readings, geometry constraints and plate measurements."""
from collections import Counter
import csv
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(path, sep="\t"):
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=sep))


def check():
    rows = read(HERE / "evidence.tsv")
    sy = {r["id"]: r for r in rows}
    assert len(rows) == len(sy) == 12
    assert {f"SYZa{k}" for k in range(1, 13)} - sy.keys() == {"SYZa7"}
    assert sy["SYZb7"]["carrier"] == "clay"
    circles = [r for r in rows if r["carrier"] == "round"]
    assert Counter(r["face"] for r in circles) == {"top": 6, "band": 2, "wall": 2}
    assert Counter(r["orientation"] for r in circles if r["face"] == "top") == {
        "in": 2, "out": 3, "in?": 1}
    old = {r["key"]: r["surface"] for r in
           read(HERE.parents[2] / "049/material/outcomes.csv", ",") if r["key"] in sy}
    assert len(old) == 11
    assert {k for k, v in old.items() if not v} == {"SYZa1", "SYZa3"}
    for k, surface in old.items():
        observed = "top" if sy[k]["face"] == "top" else "lateral"
        assert not surface or observed == surface
    assert sum(int(r["punct"]) for r in rows) == 10  # AE 201 and p. 221
    assert sy["SYZa2"]["index_or_trace"].count("|") == int(sy["SYZa2"]["punct"]) == 2
    assert sy["SYZa2"]["index_or_trace"].endswith("122?|")
    assert sy["SYZa4"]["index_or_trace"] == "08-59-28-301-54-57|57-28-48-17?|56-30-40"
    by_pair = {k: r for k, r in sy.items() if "28-301" in r["index_or_trace"].replace("?", "")}
    assert set(by_pair) == {"SYZa1", "SYZa2", "SYZa3", "SYZa4", "SYZa8"}
    assert sum(r["face"] != "top" for r in by_pair.values()) == 1
    assert sum("28-301" in r["index_or_trace"] for r in by_pair.values()) == 4
    assert sum("08-59-28-301-54-57|57" in r["index_or_trace"] for r in by_pair.values()) == 2
    assert sum("57|57" in r["index_or_trace"] for r in rows) == 4
    assert set(r["period"] for r in by_pair.values()) == {"U5", "U8", "Nmixed", "N"}
    # No lateral width can be inferred from sign heights or overall diameters.
    for drop in ("", "SYZa9"):
        mixed = [(a, b) for a in circles for b in circles if a["face"] == "top" and
                 b["face"] != "top" and b["id"] != drop]
        assert len(mixed) == (18 if drop else 24)
        assert not [(a, b) for a, b in mixed if "-" not in (a["rim_mm"], b["rim_mm"])]
    assert F(len(old), 600) < F(2, 100) and F(len(old), 600) > F(2, 10000)
    marks = read(HERE / "marks.tsv")
    key = {(r["layer"], r["mark"], int(r["threshold"])): r for r in marks}
    assert len(marks) == len(key) == 21
    for t in (80, 128, 176):
        for label in ("internal", "terminal"):
            r = key["drawing", label, t]
            assert 13 <= int(r["width"]) <= 16 and 16 <= int(r["height"]) <= 19
            r = key["tabular", label, t]
            assert 3 <= int(r["width"]) <= 4 and 11 <= int(r["height"]) <= 15
        r = key["tabular", "below_plant", t]
        assert (int(r["width"]), int(r["height"])) == (3, 3)
    print("SYME: 12 carriers, 10 punctuation entries, 2 on Za 2a, 1/5 lateral in broad opening set, "
          "0/24 mixed pairs with measured rim widths, 21 printed-mark measurements")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check()
