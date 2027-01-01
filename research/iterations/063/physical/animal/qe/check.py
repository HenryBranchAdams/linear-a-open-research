"""Rebuild C063 QE checks offline. Evidence transcription remains a human judgment."""
from collections import Counter
import csv
from pathlib import Path
import runpy
from types import SimpleNamespace

BASE = Path(__file__).resolve().parent
s = SimpleNamespace(**runpy.run_path(str(BASE / "screen.py")))
Q = s.QE


def read(name):
    with (BASE / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def marks():
    results = Counter()
    circles = {}
    for r in read("marks.tsv"):
        name, role = r["siglum"], r["role"]
        x, y, w, h = (int(r[k]) for k in ("x", "y", "width", "height"))
        if role in ("disk", "hundred"):
            assert int(r["internal"]) == (3 if role == "disk" else 0)
            if role == "disk":
                circles[name] = x, y, x + w, y + h
        elif role == "enclosed":
            l, t, rr, b = circles[name]
            assert l < x and t < y and x+w < rr and y+h < b
            results[name, "inside"] += 1
        elif role != "class":
            ref = int(r["ref_height"])
            verdict = ("point" if 4*h < ref and h < 2*w else
                       "unit" if 2*h > ref and h > 2*w else "open")
            results[role, verdict] += 1
            if role == "target":
                assert circles[name][2] <= x
    assert results == Counter({
        ("HTWc3014b", "inside"): 3, ("HT54a.2", "inside"): 3,
        ("target", "point"): 1, ("control", "point"): 1,
        ("ambiguous", "point"): 1, ("unit", "unit"): 3, ("unit", "open"): 3})
    print("Disk controls and point pass. Strict size criterion calls 3/6 units, 3 open.")


def projection(docs):
    hits, near = s.windows(docs)
    assert not near and hits == {(n, 1, mode): {"HT54a", "HTWc3014"} |
                                 ({"ZA10a"} if n == 3 else set())
                                 for n in (3, 4) for mode in range(4)}
    for doc in docs.values():
        stream = "".join(u for _, u, *_ in doc["tokens"])
        for t in (stream.translate({ord(c): None for c in (s.GAP, s.DIV, "\n")}),
                  "".join(s.SIGNS.findall(stream))):
            for part in s.SIGNS.findall(t):
                assert not any(part[i+3] == Q and sum(a != b for a, b in
                               zip(part[i:i+3], s.KUMINA)) == 1 for i in range(len(part)-3))
    expected = {(r["reader"], int(r["i"])): r["key"] for r in read("qe.tsv")}
    observed = {(k, i): t for k, d in docs.items() for i, u, t, *_ in d["tokens"]
                if u.rstrip(s.GAP).endswith(Q)}
    assert expected == observed and len(expected) == 17
    assert sum(d["genre"] in s.ADMIN for d in docs.values()) - 1 == 1512
    f = s.collect(docs)
    assert len(f) == 709 and sum(map(len, f.values())) == 2407
    assert Q not in f
    summary = []
    for direction in (1, -1):
        counts, cases = s.matching(f, direction)
        for n in [3, 4]:
            for qe in (True, False):
                row = sum((v for (m, end), v in counts.items()
                           if n == m and (end == Q) == qe), Counter())
                summary.append(tuple(row[col] for col in ("types", "tokens", "base", "alternate")))
        if direction == 1:
            assert len(cases) == 5
            assert {k: b for k, (_, b, _) in cases.items() if b} == {
                "𐘾𐘂𐘿": {("HT8b", 14), ("HT94a", 0), ("HT102", 0), ("HT140", 44)}}
            assert not any(alt for _, _, alt in cases.values())
    assert summary == [
        (3, 3, 1, 0), (212, 284, 23, 42), (2, 2, 0, 0), (91, 108, 3, 4),
        (5, 7, 0, 3), (210, 280, 18, 39), (3, 5, 0, 0), (90, 105, 2, 0)]
    # Split the vessel component only, withhold PH.
    revised = dict(f)
    del revised["𐘡𐘷𐘿"]
    revised["𐘂𐘳𐘿"] = revised.pop("𐚢𐘂𐘳𐘿")
    _, adjusted = s.matching(revised, 1)
    assert {x: alt for x, (_, _, alt) in adjusted.items() if alt} == {
        "𐘂𐘳𐘿": {("HT94b", 6), ("HT122a", 37), ("HTWa1019", 0)}}
    assert docs["HT94b"]["hand_index"] == docs["HT122a"]["hand_index"] == "HT Scribe 9"
    print("17 terminal or right-broken QE keys. Two full runs, zero near additions.")
    return f


def insertion(forms):
    def distinct(x, y):
        return any(s.collapse(k) != s.collapse(j) for k, _ in x for j, _ in y)

    for order, expected in [(1, (21, 20, 9)), (-1, (28, 28, 15))]:
        f = {a[::order]: b for a, b in forms.items()}
        pairs = {x for x in f if len(x) > 2 and x[1:] in f}
        separate = {x for x in pairs if distinct(f[x], f[x[1:]])}
        double = {x for x in f if len(x) > 3 and x[2:] in f and distinct(f[x], f[x[2:]])}
        assert (len(pairs), len(separate), len(double)) == expected
        if order == 1:
            assert sum(x.startswith("𐘇") for x in pairs) == 6
            assert sum(x.startswith("𐘇") for x in separate) == 5
            assert not any(x.startswith("𐘇𐘬") for x in f if len(x)>3 and x[2:] in f)
        inserts = {x: (f[x], f[x[0] + x[2:]]) for x in f
                   if len(x) > 3 and x[0] + x[2:] in f}
        assert inserts == ({"𐘇𐘬" + s.KUMINA: ([("ZA10a", 15)], [("ZA10a", 6)])}
                           if order == 1 else {})
        assert not any(distinct(x, y) for x, y in inserts.values())


def carriers(docs):
    selected = {k: d for k, d in docs.items() if k != "SAMWa1" and
                (d["genre"] in {"Nodule", "Sealing", "Roundel", "Label"} or "W" in k)}
    assert len(selected) == 1062
    symbols = set("𐘏𐘐𐘑𐘒𐘓𐘔𐘕𐘖𐙄𐘿")
    positive = {k for k, d in selected.items() if any(symbols.intersection(x)
                for _, x, *_ in d["tokens"])}
    assert positive == {"HTWc3014", "HTWc3024", "KHWc2063", "KHWc2069", "KHWc2102",
                        "KNWc29", "PHWc44", "PHWg45", "ZAZg35", "GOWc1b"}
    assert docs["GOWc1b"]["tokens"][1][2] == "5" and docs["HTWc3024"]["tokens"][-1][2] == "6"
    assert not any(Q in x for k in positive - {"HTWc3014", "PHWg45"}
                   for _, x, *_ in docs[k]["tokens"])


def turns(docs):
    # b starts are supplied by the printed plates, never by an internal line break.
    where = {}
    for n in [3004, 3005, 3006, 3008, 3009, 3012, 3014, 3015, 3016, 3017]:
        k = f"HTWc{n}"
        tok = [x for _, x, *_ in docs[k]["tokens"]]
        a = tok[0] if n != 3014 else s.KUMINA
        b = {3014: Q, 3017: tok[-2]}.get(n, tok[1])
        assert len(a) >= 3

        def matches(x):
            return {(j, u) for j, d in docs.items() if j != k
                    for _, u, *_ in d["tokens"] if x in u}

        where[n] = {j for j, _ in matches(a)}
        options = {b[:1], b}
        if n in (3004, 3005):
            options.add("𐘚")  # I for SE
        if n == 3016:
            options.add(tok[1] + tok[2])  # reader's two-part handling
        if n == 3017:
            options.add(tok[-2] + tok[-1])
        for extension in options:
            assert not matches(extension + a)
            assert matches(a + extension) == (
                {("HT54a", s.GAP + s.FULL + s.GAP)} if n == 3014 else set())
            if n == 3017:
                assert not (matches(tok[2] + extension) | matches(extension + tok[2]))
    assert where == {3004: {"HTWc3005"}, 3005: {"HTWc3004"}, 3006: set(),
                     3008: {"HTWc3007"}, 3009: set(), 3012: {"HTWc3011"},
                     3014: {"HT54a", "ZA10a"}, 3015: {"HTWc3016", "HT16"},
                     3016: {"HTWc3015", "HT16"}, 3017: set()}
    print("10 two-face controls including target. Only joined hit is HT 54a, broken.")
    print("Only forward insertion after first graph is internal to ZA 10a. None reversed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep assertions enabled.")
    marks()
    records = s.documents()
    insertion(projection(records))
    carriers(records)
    turns(records)
