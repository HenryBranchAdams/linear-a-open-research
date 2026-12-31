"""Optional remeasurement on privately held GORILA I and Montecchi PDFs.

Usage: python3 -B measure.py GORILA-Vol1.pdf Montecchi.pdf > measurements.tsv
Use Poppler pdfimages, without scaling. Table coordinates are zero-based pixels.
Known examples and hand assignments are editorial comparisons, not training truth.
"""
import hashlib
from fractions import Fraction as F
from pathlib import Path
import subprocess
import sys
import tempfile

G = "89a38b7174893b47cf250d89f9b10bab556170d367653c44389dc6966c9b01e4"
M = "9377d0dcca5742aa078aed6a0f5a3345d369eaecdd922a6f8858e2fc14ca5762"
THRESHOLDS = (140, 165, 190)
LIGHTS = (70, 80, 90)

# Approximate interior seeds in facsimiles, grouped by printed page and line.
# A point assigned to a group of tens need not have the size of a lone ten.
SEEDS = [
    (134, "86a.1", "separator", [(393, 895)]),
    (134, "86a.2", "linear", [(354, 970), (356, 990), (483, 973), (485, 992)]),
    (134, "86a.3", "linear", [(337, 1034), (337, 1055)]),
    (134, "86a.3", "single10", [(511, 1060)]),
    (134, "86a.4", "separator", [(304, 1157)]),
    (134, "86a.4", "tens", [(500, 1168), (504, 1195)]),
    (134, "86a.5", "tens", [(381, 1234), (377, 1261)]),
    (204, "120.1", "separator", [(970, 216)]),
    (204, "120.2", "tens", [(880, 286), (902, 283), (925, 281), (945, 283),
                            (882, 311), (908, 306), (928, 307)]),
    (204, "120.3", "tens", [(792, 388), (816, 387), (838, 384),
                            (791, 415), (819, 410), (838, 405)]),
    (204, "120.4", "seam_separator", [(848, 472)]),
    (204, "120.4", "tens", [(989, 489), (984, 515)]),
    (204, "120.5", "tens", [(1011, 558), (1034, 551), (1053, 546),
                            (1013, 581), (1035, 575), (1055, 569)]),
    (204, "120.6", "tens", [(842, 610), (863, 612), (842, 625), (860, 628)]),
    (210, "123a.1", "separator", [(650, 894)]),
    (210, "123a.1", "tens", [(722, 876), (743, 877), (720, 898)]),
    (210, "123a.3", "tens", [(645, 997), (663, 1000), (640, 1017)]),
    (210, "123a.4", "single10", [(736, 1085)]),
    (210, "123a.6", "single10", [(638, 1194)]),
    (210, "123a.8", "tens", [(505, 1303), (529, 1304), (549, 1304),
                             (498, 1331), (533, 1328), (557, 1324),
                             (502, 1347), (531, 1349), (557, 1343)]),
    (210, "123a.8", "post308", [(687, 1338)]),
    (210, "123a.9", "upper", [(677, 1385), (691, 1384), (706, 1384)]),
    (210, "123a.9", "edge", [(718, 1385)]),
    (210, "123a.9", "lower", [(676, 1411), (688, 1411), (699, 1407)]),
    (212, "123b.1", "linear", [(662, 901)]),
    (212, "123b.2", "separator", [(615, 978)]),
    (212, "123b.2", "aboveTA", [(577, 958)]),
    (212, "123b.2", "belowTA", [(570, 1012)]),
    (212, "123b.2", "four", [(705, 998), (719, 1001), (700, 1034), (717, 1036)]),
    (212, "123b.3", "post188DU", [(604, 1061)]),
    (212, "123b.4", "separator", [(568, 1138)]),
    (212, "123b.6", "tens", [(582, 1269), (577, 1292)]),
    (212, "123b.6", "five", [(728, 1283), (741, 1284), (762, 1280),
                             (726, 1327), (749, 1329)]),
]

# Horizontal projections. Use lines close to the comparison, avoiding contour,
# join lines and marginal dots. H touches the lower contour outside this strip.
# Rectangles are [left, right) by [top, bottom).
GAPS = [
    (210, "123a.2.E_KI", (584, 923, 613, 966), (615, 913, 656, 969)),
    (210, "123a.3.J_308", (673, 1013, 699, 1042), (703, 971, 731, 1024)),
    (210, "123a.7.JE_KU", (593, 1236, 624, 1289), (624, 1237, 673, 1291)),
    (210, "123a.8.J_308", (592, 1299, 625, 1336), (647, 1299, 682, 1348)),
    (210, "123a.9.H_KI", (540, 1381, 573, 1427), (583, 1367, 628, 1422)),
    (212, "123b.6.tens_KI", (570, 1262, 590, 1299), (611, 1259, 663, 1319)),
]


def raster(path, page, w, h, image=0):
    with tempfile.TemporaryDirectory() as tmp:
        stem = Path(tmp) / "plate"
        subprocess.run(["pdfimages", "-f", str(page), "-l", str(page),
                        str(path), str(stem)], check=True)
        s = Path(f"{stem}-{image:03}.ppm").read_bytes()
    magic, size, maximum, rgb = s.split(b"\n", 3)
    assert (magic, size, maximum) == (b"P6", f"{w} {h}".encode(), b"255")
    assert len(rgb) == w*h*3
    if w == 1232:
        return rgb[::3]  # same black plate channel as in C056
    return bytes((299*r + 587*g + 114*b) // 1000
                 for r, g, b in zip(rgb[::3], rgb[1::3], rgb[2::3]))


def component(data, threshold, x0, y0):
    """8-connected ink containing nearest seed within 2 pixels each axis."""
    def dark(x, y):
        return data[1232*y + x] < threshold

    _, sx, sy = min(((x - x0)**2 + (y - y0)**2, x, y)
                    for x in range(x0-2, x0+3) for y in range(y0-2, y0+3)
                    if dark(x, y))
    todo = [(sx, sy)]
    seen = set(todo)
    while todo:
        x, y = todo.pop()
        for a in range(x-1, x+2):
            for b in range(y-1, y+2):
                if (a, b) not in seen and dark(a, b):
                    seen.add((a, b))
                    todo.append((a, b))
        assert len(seen) < 1000, (x0, y0, threshold, "check joined component")
    xs, ys = zip(*seen)
    return min(xs), min(ys), max(xs), max(ys), len(seen)


def projection(data, t, box):
    l, top, r, bottom = box
    cols = [x for x in range(l, r) for y in range(top, bottom)
            if data[1232*y + x] < t]
    return min(cols), max(cols)


def extrapolate(data, t, first, last):
    """Fit only the stem of TA. Test the two separate strokes above and below."""
    def ink(y):
        return [x for x in range(567, 580) if data[1232*y + x] < t]

    mid = F(first+last, 2)
    rows = range(first, last+1)
    xbars = [F(sum(ink(y)), len(ink(y))) for y in rows]
    slope = sum(x*(y-mid) for x, y in zip(xbars, rows)) / sum((y-mid)**2 for y in rows)
    xbar = sum(xbars) / len(rows)

    def distance(y):
        return min(abs(x - xbar - slope*(y-mid)) for x in ink(y))

    above = [distance(y) for y in range(957, 960)]
    below = [distance(y) for y in range(1003, 1024)]
    return (round(1000*slope), sum(d <= 1 for d in above),
            sum(d <= 1 for d in below), sum(d <= F(3, 2) for d in below),
            round(1000*max(below)))


def emit(*values):
    assert len(values) == 9
    print(*values, sep="\t")


def measure(gorila, montecchi):
    for path, digest in ((gorila, G), (montecchi, M)):
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            sys.exit(f"Wrong scan: expected SHA-256 {digest}")
    print("operation\tpage\tfeature\tthreshold\ta\tb\tc\td\te")
    for p in (134, 204, 210, 212):
        data = raster(gorila, p+36, 1232, 1618)
        for t in THRESHOLDS:
            for page, line, reading, seeds in SEEDS:
                if page == p:
                    for i, (x, y) in enumerate(seeds, 1):
                        emit("ink", p, f"{line}.{reading}.{i}", t, *component(data, t, x, y))
            for page, label, first, second in GAPS:
                if page == p:
                    x, y = projection(data, t, first)
                    u, v = projection(data, t, second)
                    emit("gap", p, label, t, x, y, u, v, u-y-1)
            if p == 212:
                for a, b in ((963, 995), (966, 992), (966, 995)):
                    emit("line", p, f"123b.2.TA.{a}-{b}", t, *extrapolate(data, t, a, b))

    photo = raster(montecchi, 438, 895, 1208, 1)
    for t in LIGHTS:
        for i, (l, r) in enumerate(((627, 642), (652, 668), (684, 700), (700, 725)), 1):
            dark = [sum(photo[895*y+x] < t for x in range(l, r)) for y in range(1041, 1074)]
            emit("photo", 427, f"123a.9.upper.{i}", t, l, r-1, sum(dark),
                 sum(n > 0 for n in dark), max(dark))
    for y in (1050, 1060, 1070, 1080):
        x = next(x for x in range(695, 742) if photo[895*y+x] > 235)
        emit("background", 427, f"123a.9.contour.{y}", 235, x, y, "-", "-", "-")


if __name__ == "__main__":
    assert __debug__
    measure(*map(Path, sys.argv[1:]))
