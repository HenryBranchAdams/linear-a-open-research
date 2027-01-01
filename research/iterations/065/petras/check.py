"""Replay PE 1 line geometry from measured axes, independent of any forecast."""
import csv
from itertools import combinations
from math import atan2, degrees, hypot
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open(encoding="utf-8") as stream:
        data = list(csv.DictReader(stream, delimiter="\t"))
    d = {(r["cluster"], int(r["index"])): r for r in data}
    assert len(d) == len(data)
    return d


def axis(r):
    return tuple(int(r[k]) for k in ("x0", "y0", "x1", "y1"))


def centre(r):
    x, y, u, v = axis(r)
    return (x + u) / 2, (y + v) / 2


def triple(rows):
    assert len(rows) == 3
    assert all(r["shape"] == "V" and r["visibility"] == "clear" for r in rows)
    xs = [x for r in rows for x in axis(r)[::2]]
    return max(xs) - min(xs)


def place(strokes):
    # Recorded axes occupy no width themselves. Allowing them to touch the
    # neighbouring grooves or the outer contour favours restoration.
    spans = [triple([strokes[c, i] for i in range(j, j + 3)])
             for c, j in (("3L", 3), ("3L", 6), ("5L", 1), ("5L", 4))]
    assert spans == [101, 105, 123, 109], spans
    ends = [axis(strokes["2R", i])[2] for i in (3, 5)]
    print("Triple spans .3 upper/lower, .5 upper/lower", spans)
    # Left or right guard values are per side and take effect together.
    # In the drawing the right edge is extrapolated over a loss.
    copy_spans = [1103 - 1036, 1103 - 1039, 932 - 857, 924 - 858]
    for name, boundary, anchors, widths, guards in (
        ("258614 y824", 1444, ends, spans, (0, 6, 10, 15, 20)),
        ("258614 y854", 1439, ends, spans, (0, 6, 10, 15, 20)),
        ("11a copy", 1525, [1510, 1457], copy_spans, (0, 4, 6, 9, 12)),
    ):
        available = [boundary - x for x in anchors]
        feasible = {g: tuple(sum(w + 2 * g <= a for w in widths)
                              for a in available) for g in guards}
        print(name, "after/under", available, "feasible triples by guard", feasible)
        assert all(count[0] == 0 for count in feasible.values())
        assert feasible[0][1] > 0 and feasible[guards[-1]][1] == 0
    # ZA 4a.4 (GORILA III p. 148), measured centres in the drawing.
    ten = (1105, 1140)
    upper, lower = (1165, 1179), (1080, 1102, 1124, 1147, 1164, 1181)
    assert len(upper) + len(lower) + 10 == 18
    assert lower[0] < ten[0] < lower[2] < ten[1] < upper[0]
    print("ZA 4a.4 ten, upper, lower, first three lower span/ten width",
          ten, upper, lower, round((lower[2] - lower[0]) / (ten[1] - ten[0]), 2))


def describe(strokes):
    for group in dict.fromkeys(k[0] for k in strokes):
        pitch = []
        details = []
        for (c, i), r in strokes.items():
            if c != group or r["shape"] == "loop":
                continue
            x, y, u, v = axis(r)
            angle = degrees(atan2(v - y, u - x))
            assert 55 < angle < 125 if r["shape"] == "V" else abs(angle) < 30
            details.append(f"{i}{r['shape']} {hypot(u-x, v-y):.1f}@{angle:.1f}")
            if group == "4M" and i in (1, 2, 3, 6, 7):
                a, b = centre(r)
                p, q = centre(strokes[c, i+1])
                pitch.append((p - a, q - b))
        print(group, "axis length@degrees", " | ".join(details))
        if pitch:
            print("4M adjacent x,y pitches", pitch)
    for c, first, last in (("2R", 1, 2), ("2R", 2, 3),
                           ("2R", 4, 5), ("4R", 1, 2)):
        x, y = centre(strokes[c, first])
        u, v = centre(strokes[c, last])
        print(f"{c} {first}->{last} x,y pitch", u - x, v - y)


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def project(triangle, xy, minimum):
    # Barycentric interpolation is affine. Reject near-singular triangles
    # using a conservative bound on the determinant.
    (a, p), (b, q), (c, r) = triangle
    u, v, w = sub(b, a), sub(c, a), sub(xy, a)
    denom = det(u, v)
    if abs(denom) < minimum:
        return None
    f = det(w, v) / denom
    g = det(u, w) / denom
    return tuple(i + f * (j - i) + g * (k - i) for i, j, k in zip(p, q, r))


def robust(pairs, xy, minimum=0.15 * 660 * 660):
    projected = [pt for tri in combinations(pairs, 3)
                 if (pt := project(tri, xy, minimum)) is not None]
    assert len(projected) > 30
    return tuple(median(z) for z in zip(*projected))


def show(pt):
    return tuple(round(i, 1) for i in pt)


def compare(strokes):
    pose = read("pose.tsv")
    assert len(pose) == 15
    test = [("2R", 3), ("4R", 2)]
    assert all(t not in pose for t in test)
    for target in ("photo11a", "copy11a", "z613", "z611"):
        pairs = [(centre(strokes[k]), tuple(map(int, r[target].split(","))))
                 for k, r in pose.items()]
        errors = []
        for i, (xy, truth) in enumerate(pairs):
            guess = robust(pairs[:i] + pairs[i+1:], xy)
            errors.append(hypot(*sub(guess, truth)))
        print(target, "held landmark median/max radial offset",
              show((median(errors), max(errors))))
        for t in test:
            predicted = robust(pairs, centre(strokes[t]))
            print(" ", t, show(predicted))
            if target == "copy11a":
                drawn = {("2R", 3): (1494, 1356), ("4R", 2): (1469, 1688)}
                miss = hypot(*sub(predicted, drawn[t]))
                print("    drawing displacement", show(sub(drawn[t], predicted)),
                      "radial", round(miss, 1))


def copy_to_photos(strokes):
    # Keep the same area threshold in copy-space for all direct transfers.
    pose = read("pose.tsv")
    ends = (((1479, 1353), (1494, 1356), (1510, 1360)),
            ((1455, 1684), (1469, 1688), (1484, 1694)))
    for target in ("photo11a", "258614"):
        pairs = [(tuple(map(int, r["copy11a"].split(","))),
                  centre(strokes[k]) if target == "258614"
                  else tuple(map(int, r[target].split(","))))
                 for k, r in pose.items()]
        errors = []
        for i, (xy, truth) in enumerate(pairs):
            guess = robust(pairs[:i] + pairs[i+1:], xy)
            errors.append(hypot(*sub(guess, truth)))
        print("copy11a ->", target, "held landmark median/max radial offset",
              show((median(errors), max(errors))))
        for segment in ends:
            print("  copied start, centre, end",
                  [show(robust(pairs, point)) for point in segment])


def illumination():
    with (HERE / "tone.tsv").open(encoding="utf-8") as stream:
        points = list(csv.DictReader(stream, delimiter="\t"))
    assert len(points) == len({(p["view"], p["mark"]) for p in points}) == 16
    for p in points:
        levels = list(map(int, p["means_top_to_bottom"].split(",")))
        assert len(levels) == 11 and all(0 <= n <= 255 for n in levels)
        flank = min(levels[3], levels[7]) - levels[5]
        print(p["view"], p["mark"], "weaker flank minus centre", flank)
        if p["mark"][-1].isdigit():
            assert flank > 0
        if p["mark"] == "2Rpoint":
            assert flank > 0
        if p["mark"] == "4Rpoint" and p["view"] == "11a":
            assert flank <= 1
        if p["mark"].endswith("copy"):
            assert flank < 0


def main():
    assert __debug__
    strokes = read("strokes.tsv")
    assert len(strokes) == 37
    describe(strokes)
    place(strokes)
    compare(strokes)
    copy_to_photos(strokes)
    illumination()


if __name__ == "__main__":
    main()
