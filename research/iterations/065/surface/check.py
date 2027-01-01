"""Check the sample and a conservative visibility test on HT 95b.2."""
from collections import Counter
from csv import DictReader
from itertools import product
from math import cos, radians, sin
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent


def sample():
    reader = run_path(str(HERE.parent.parent / "049" / "reader" / "read.py"))
    expected = {}
    for item in reader["d"]:
        if not item.startswith("HT"):
            continue
        entry = reader["annotate"](item)
        if entry["genre"] != "Tablet":
            continue
        counts = Counter(t[2] for t in entry["tokens"])
        for code in ("KA", "GRA"):
            if counts[code] > 1:
                expected[item, code] = counts[code]

    with (HERE / "controls.tsv").open(encoding="utf-8") as fh:
        data = list(DictReader(fh, delimiter="\t"))
    assert len(data) == 40
    assert len({(r["page"], r["x"], r["y"]) for r in data}) == len(data)
    repeated = [r for r in data if r["group"] == "repeat"]
    assert Counter((r["object"], r["form"]) for r in repeated) == expected
    assert {r["object"] for r in data if r["form"] == "A326"} == {
        "HT35", "HT91", "HT128a"}
    for form in ("GRA", "KA", "A326", "GRA+"):
        rows = [r for r in data if r["form"] == form]
        assert all((r["cap"] == "wide") == form.startswith("GRA") for r in rows)
        print(form, len(rows), "positions,",
              len({r["object"].rstrip("ab") for r in rows}), "tablets",
              dict(Counter(r["cross"] for r in rows)))
    print("C049 repeated bare controls", sorted(expected.items()))


# Drawing coordinates of marks, by form. Each origin uses the leftmost
# recorded loop x and the highest loop y, excluding a transverse cap.
TRACES = {
    "95a cap": ((446, 866), ((443, 865), (451, 865), (468, 862), (479, 864))),
    "91 cap": ((979, 234), ((977, 230), (996, 232), (1015, 231))),
    "91 wheel, across": ((855, 248), ((857, 265), (870, 262), (885, 261))),
    "91 wheel, down": ((855, 248), ((871, 245), (871, 261), (873, 279))),
    "86a wheel, across": ((275, 871), ((283, 902), (297, 902), (312, 904))),
    "86a wheel, down": ((275, 871), ((288, 876), (296, 902), (301, 924))),
    "91 plain stem": ((919, 229), ((935, 230), (933, 257), (931, 277))),
    "95a grain stem": ((446, 866), ((460, 866), (463, 889), (467, 917))),
}


def path(pts):
    for (x, y), (u, v) in zip(pts, pts[1:]):
        n = max(abs(u - x), abs(v - y))
        for f in range(n):
            yield x + (u - x) * f / n, y + (v - y) * f / n
    yield pts[-1]


def projected(name, scale, sx, sy, angle):
    (a, b), pts = TRACES[name]
    c, s = cos(radians(angle)), sin(radians(angle))
    # Rotate about the source's left/top reference, then translate.
    for x, y in path(pts):
        yield (round(764 + sx + scale * ((x - a) * c - (y - b) * s)),
               round(936 + sy + scale * ((x - a) * s + (y - b) * c)))


def exposed(name, *placement):
    # Two conservative, unstippled upper windows. Results are distinct
    # nearest raster points entering either, without assuming an ink width.
    return {(x, y) for x, y in projected(name, *placement)
            if (762 <= x <= 802 and 923 <= y <= 933)
            or (787 <= x <= 795 and 934 <= y <= 936)}


# Secondary challenge after the two-window upper-bound test. Include
# observed left and lower arc in the match and a left clearance window.
LOOPS = {
    "95a": ((459,866),(451,870),(448,875),(446,882),(447,885),(451,888),
            (462,889),(470,889),(476,886),(478,881),(474,871),(467,866)),
    "91": ((992,234),(986,240),(980,246),(979,252),(983,257),(993,260),
           (1004,259),(1012,256),(1010,247),(1007,240),(998,235)),
    "90": ((752,916),(747,917),(744,920),(740,926),(739,929),(742,933),
           (751,934),(756,931),(760,926),(759,920),(755,916)),
}
TARGET = ((770,938),(766,945),(764,955),(765,962),(770,966))


def fit(loop, cap, n):
    scale, sx, sy, angle = n
    c, s = cos(radians(angle)), sin(radians(angle))

    def rotate(p):
        x, y = p
        return x*c-y*s, x*s+y*c

    ref = [rotate(p) for p in path(loop)]
    left = min(z[0] for z in ref)
    top = min(z[1] for z in ref)

    def place(p):
        x, y = rotate(p)
        return (round(764 + sx + scale*(x-left)),
                round(936 + sy + scale*(y-top)))

    line = [place(q) for q in path(cap)]
    arc = [place(q) for q in path(loop)]
    hits = {(x, y) for x, y in line
            if (761 <= x <= 764 and 934 <= y <= 944)
            or (762 <= x <= 802 and 923 <= y <= 933)
            or (787 <= x <= 795 and 934 <= y <= 936)}
    distance = max(min((x-u)**2+(y-v)**2 for x, y in arc)**0.5
                   for u, v in TARGET)
    return distance, len(hits), n, line[0], line[-1]


def challenge():
    for name, loop in LOOPS.items():
        cap = (((740, 912), (755, 915), (765, 916)) if name == "90"
               else TRACES[name+" cap"][1])
        trials = product((0.8, 1, 1.2, 1.4, 1.6, 1.8), (-2, 0, 2),
                         (-2, 0, 2, 4), (-10, 0, 10, 20))
        scores = [fit(loop, cap, n) for n in trials]
        for limit in (2, 4, 6):
            usable = [r for r in scores if r[0] <= limit]
            clear = [r for r in usable if not r[1]]
            print("with arc", name, limit, "no hit", len(clear), "/", len(usable),
                  "closest", min(clear) if clear else None)
            if limit == 4:
                assert usable and not clear
            if limit == 6 and name in ("95a", "90"):
                assert clear


def check():
    assert __debug__
    sample()
    for name in TRACES:
        central = exposed(name, 1, 0, 0, 0)
        print(name, "central hits", len(central))
        for angles in ((0,), (-10, 0, 10)):
            trials = list(product((0.8, 1, 1.2, 1.4), (-2, 0, 2), (-2, 0, 2), angles))
            scores = [len(exposed(name, *args)) for args in trials]
            print("  angles", angles, "no hit", scores.count(0), "/", len(scores),
                  "first no-hit", trials[scores.index(0)] if 0 in scores else None)
            if len(angles) == 3:
                assert 0 in scores, name
    # Plausible counterexamples for the missing central and lower features.
    for name in ("91 plain stem", "95a grain stem"):
        pts = list(projected(name, 1, 0, 0, 0))
        assert all(773 <= x <= 788 and 936 <= y <= 990 for x, y in pts)
        print(name, "centreline endpoint within the hatched join", pts[-1])


if __name__ == "__main__":
    check()
    challenge()
