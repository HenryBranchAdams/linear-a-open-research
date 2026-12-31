"""Replay C061 physical comparisons with no source scans or web access."""
from collections import Counter
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def records(file):
    with (HERE / file).open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert rows and all(None not in r and all(r.values()) for r in rows)
    return rows


def next_field(entries, prefix, before, cue_every_time=False):
    """Conservative suffix prediction, with no access to amounts or answer.

    _ is a bare quantity after a label. ? is a missing or unassigned field.
    A KU-RO cue may precede or follow the field sign before its quantity.
    The explicit-cue rival withholds unless a fresh KU-RO licenses the mask.
    """
    if before != "same" or len(entries) < 2 or len(set(entries)) != 1:
        return None
    row = entries[0]
    words = prefix.split()
    if "?" in row or words[0] != "KU-RO":
        return None
    observed, field, cue = [], "_", False
    for token in words:
        if token == "#":
            observed.append(field)
            field, cue = "_", False
        elif token == "KU-RO":
            cue = True
        elif token != "·?":
            assert field == "_"
            field = token
    if field != "_" or (cue_every_time and not cue):
        return None
    n = len(observed)
    if n and n < len(row) and tuple(observed) == row[:n]:
        return row[n]
    return None


def layout():
    ledger = records("layout.tsv")
    loci = {r["locus"] for r in ledger}
    assert len(loci) == len(ledger) == 27
    faces = Counter()
    for r in ledger:
        face = r["locus"].split(".")[0]
        page = int(r["GORILA_I"].split("-")[0])
        assert page % 2 == 0
        faces[face] += r["sign_order_and_quantity"].count("KI-RO")
    assert faces["HT123a"] == 5 and faces["HT123b"] == 1
    assert sum(faces.values()) == 16 and sum(x > 0 for x in faces.values()) == 12
    data = records("mask.tsv")
    results = {}
    for row in data:
        face = row["face"]
        assert face in faces and face not in results
        entries = [tuple(r.split()) for r in row["repeated_entry_fields"].split("|")]
        assert len(entries) == len(row["anchors"].split())
        args = (entries, row["prefix"], row["before_mask"])
        results[face] = (next_field(*args), next_field(*args, True), row["unmask"])
    assert results["HT123a"] == ("KI-RO", None, "KI-RO")
    assert {face for face, (a, b, _) in results.items() if a or b} == {"HT123a"}
    assert set(results) == {"HT123a", "HT123b", "HT118", "HT116b", "HT88", "HT94b", "HT117a"}

    # What would change the answer? These are interventions, not new data.
    triple = ("OLIV", "*308", "KI-RO")
    entries = [triple]*4
    prefix = "KU-RO OLIV # *308 ·? KU-RO #"
    for boundary in ("rule", "turn_loss", "vacat", "new_label"):
        assert next_field(entries, prefix, boundary) is None
    assert next_field(entries, "KU-RO *308 # OLIV #", "same") is None
    assert next_field(entries, prefix+" KU-RO", "same", True) == "KI-RO"
    assert next_field(entries[:3]+[triple[:2]], prefix, "same") is None
    assert next_field([("_", "KI")]*3, "KU-RO #", "same") == "KI"
    print("Physical ledger: 16 indexed KI-RO sites on 12 faces, including damaged groups.")
    print("Retrospective mask: HT 123a KI-RO recovered. Six abstentions. Cue-per-field abstains.")


def measurements():
    rows = records("measurements.tsv")
    m = {}
    for r in rows:
        key = (r["operation"], r["feature"], int(r["threshold"]))
        assert key not in m
        m[key] = tuple(None if r[k] == "-" else int(r[k]) for k in "abcde")
    assert Counter(k[0] for k in m) == {
        "ink": 249, "gap": 18, "line": 9, "photo": 12, "background": 4}
    for t in (140, 165, 190):
        ink = {key: box for (kind, key, v), box in m.items() if kind == "ink" and v == t}
        for x0, y0, x1, y1, area in ink.values():
            assert 0 < area <= (x1-x0+1)*(y1-y0+1)
        point = ink["123b.3.post188DU.1"][-1]
        assert point == {140: 19, 165: 22, 190: 25}[t]
        for category in ("separator", "tens"):
            sizes = [box[-1] for name, box in ink.items() if name.split(".")[2] == category]
            assert min(sizes) <= point <= max(sizes)
        assert all(ink[f"123b.6.tens.{j}"][-1] > point for j in (1, 2))
        if t == 165:
            assert ink["123a.6.single10.1"][-1] == 23
            assert ink["123b.2.separator.1"][-1] == 21
        gaps = {}
        for (kind, name, v), (l, u, x, r, n) in m.items():
            if kind == "gap" and t == v:
                assert l <= u < x <= r and n == x-u-1
                gaps[name] = n
        assert sorted(gaps.values()) == [5, 7, 10, gaps["123a.9.H_KI"], 28, 31]
        assert gaps["123a.9.H_KI"] in (22, 23)
        # Two tiers of three secure marks, plus edge ink at a plausible pitch.
        upper = [ink[f"123a.9.upper.{j}"] for j in (1, 2, 3)]
        lower = [ink[f"123a.9.lower.{j}"] for j in (1, 2, 3)]
        assert max(x[3] for x in upper) < min(x[1] for x in lower)
        xs2 = [x[0]+x[2] for x in upper + [ink["123a.9.edge.1"]]]
        assert all(22 <= y-x <= 31 for x, y in zip(xs2, xs2[1:]))
        below = ink["123b.2.belowTA.1"]
        unit = [ink[f"123b.2.four.{j}"] for j in range(1, 5)]
        heights = [x[3]-x[1]+1 for x in unit]
        assert min(heights) <= below[3]-below[1]+1 <= max(heights)
        for bounds in ("963-995", "966-992", "966-995"):
            slope, top, bottom, wide, worst = m["line", f"123b.2.TA.{bounds}", t]
            assert -145 <= slope <= -138 and top == 3
            assert bottom >= 20 and wide == 21 and worst <= 1082
    for t in (70, 80, 90):
        hits = [m["photo", f"123a.9.upper.{j}", t][3] for j in range(1, 5)]
        assert min(hits[:3]) >= 22 and hits[3] <= 6
    assert [m["background", f"123a.9.contour.{y}", 235][0]
            for y in (1050, 1060, 1070, 1080)] == [725, 722, 718, 712]
    print("Measurement audit: 292 rows. Edge, under-TA stroke and lone b.3 point remain open.")


if __name__ == "__main__":
    assert __debug__
    layout()
    measurements()
    from wrap import ledger
    ledger()
