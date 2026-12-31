"""Check HT fraction comparisons. Optional facsimile test with GORILA I."""
from collections import Counter
from csv import DictReader
from hashlib import sha256
from pathlib import Path
import sys

from measure import G, THRESHOLDS, raster

HERE = Path(__file__).resolve().parent


def ledger():
    with (HERE / "wrap.tsv").open(encoding="utf-8", newline="") as f:
        data = list(DictReader(f, delimiter="\t"))
    assert all(None not in row and all(row.values()) for row in data)
    classes = Counter(r["class"] for r in data)
    assert classes == {"inline": 11, "whole": 5, "digits": 5, "loss": 5, "repeat": 1, "target": 1}
    h = [r for r in data if "H" in r["field"].split(".")[0]]
    assert sum(r["field"].count(".") for r in h) == 15
    assert len({r["face"].rstrip("ab") for r in h}) == 10
    assert all(r["class"] == "inline" and r["V"] == "319" for r in h)
    assert [r["face"] for r in data if r["class"] == "repeat"] == ["HT8b"]
    assert [r["face"] for r in data if r["class"] == "target"] == ["HT123a"]
    print("HT fraction audit: 15 H loci on ten objects. No isolated H continuation.")


def fits(a, b, t):
    """Translate a.9 H at native scale beside b.6 without touching dark ink.

    Retain the bottom of H but stop above the contour. The placement is a test
    of horizontal clearance on a drawing, not an attempt to restore a mark.
    """
    mark = {(x-540, y-1384) for y in range(1384, 1427)
            for x in range(540, 572) if a[1232*y+x] < t}
    ink = {(x, y) for x in range(721, 790) for y in range(1258, 1356)
           if b[1232*y+x] < t}
    # At the right edge stay left of x=782 before the seam and x=776 below.
    # The coordinate window starts at the last lower unit and ends inside
    # the contour. Include a ten-pixel extension towards the vacant field.
    candidates = [(x, y) for x in range(747, 760) for y in range(1263, 1311)
                  if x + 24 <= 775 or (x + 24 <= 781 and y + 42 <= 1310)]
    assert max(i for i, j in mark) <= 24 and max(j for i, j in mark) == 42
    counts = []
    for radius in range(4):
        blocked = {(x+i, y+j) for x, y in ink for i in range(-radius, radius+1)
                   for j in range(-radius, radius+1)}
        possible = [(x, y) for x, y in candidates
                    if not any((x+i, y+j) in blocked for i, j in mark)]
        if radius == 1:
            assert (750, 1300) in possible
        counts.append((sum(y <= 1300 for x, y in possible), len(possible)))
    # Test a 25x43 bounding box at the lower-left break against the leftmost
    # surviving contour in ten-pixel strips. Clay need not have extended there.
    edge = [min(x for x in range(455, 600) for j in range(10)
                if b[1232*(y+j)+x] < t) for y in range(1350, 1400, 10)]
    assert all(x > 504 for x in edge)
    return tuple(counts)


def plates(path):
    if sha256(path.read_bytes()).hexdigest() != G:
        sys.exit(f"Expected GORILA I SHA-256 {G}")
    a, b = [raster(path, p+36, 1232, 1618) for p in (210, 212)]
    expected = {
        140: ((15, 63), (2, 42), (0, 19), (0, 3)),
        165: ((11, 59), (2, 42), (0, 18), (0, 2)),
        190: ((7, 53), (1, 39), (0, 16), (0, 1)),
    }
    for t in THRESHOLDS:
        counts = fits(a, b, t)
        assert counts == expected[t], (t, counts)
        print(t, counts)


if __name__ == "__main__":
    assert __debug__
    ledger()
    if len(sys.argv) > 1:
        plates(Path(sys.argv[1]))
