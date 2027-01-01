"""Drawing placement only. A projection into lost clay cannot restore a digit."""
from csv import DictReader
from pathlib import Path
from statistics import mean


def main():
    assert __debug__
    with Path(__file__).with_name("marks.tsv").open(encoding="utf-8") as stream:
        marks = list(DictReader(stream, delimiter="\t"))
    data = {}
    for row in marks:
        key = row["site"], row["line"], row["part"]
        assert key not in data
        box = tuple(int(row[k]) for k in ("left", "top", "right", "bottom"))
        assert 0 < box[0] < box[2] < 1232 and 0 < box[1] < box[3] < 1624
        data[key] = box
    assert len(data) == 27
    a, b, c = ("KH6", "5"), ("KH6", "6"), ("KH7a", "1")

    def get(row, label):
        return data[(*row, label)]

    def centre(row, label):
        x, y, u, v = get(row, label)
        return mean((x, u)), mean((y, v))

    for row, name in ((a, "animal"), (b, "footed")):
        points = [centre(row, k) for k in (name, "unit", "fan", "modifier", "fraction")]
        gaps = [q[0] - p[0] for p, q in zip(points[:-2], points[1:-1])]
        print(row, "sign, upright, fan, D, J", points, "first three x steps", gaps)
        assert points[0][0] < points[1][0] < points[2][0] < points[4][0]
        assert points[3][1] > points[2][1]
        # The D box begins alongside the staff under the fan. The outside J
        # is separate even if it overlaps the fan's bounding box in x.
        assert get(row, "modifier")[0] <= get(row, "staff")[2]
        assert get(row, "modifier")[2] < get(row, "fraction")[0]
    print("KH 6 offset .6 minus .5")
    for m in ("unit", "fan", "staff", "modifier", "fraction"):
        x, y = centre(a, m)
        u, v = centre(b, m)
        print(m, u-x, v-y)

    for i in (1, 2):
        x, y = centre(c, f"top{i}")
        u, v = centre(c, f"base{i}")
        print("KH 7a.1 top vs lower", i, "dx", u-x, "dy", v-y)
        assert abs(u-x) <= 2 and 35 <= v-y <= 45
    pitches = [centre(c, k+"2")[0] - centre(c, k+"1")[0] for k in ("top", "base")]
    f = get(c, "final")
    edge = get(c, "edge")
    neighbour = get(("KH7a", "2"), "far")
    print("terminal x", centre(c, "final")[0], "intact next line x",
          centre(("KH7a", "2"), "far")[0], "right-edge box", edge)
    assert f[3] < edge[1] < neighbour[1]
    projected = [centre(c, "final")[0] + dx for dx in pitches]
    print("second unit at attested x pitch", projected)
    assert projected == [950.5, 953.5]
    assert all(x >= edge[0] - 1 for x in projected)
    print("An equally spaced neighbour needs missing surface or a shifted placement.")


if __name__ == "__main__":
    main()
