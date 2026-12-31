"""Apply locked A pair forecasts to the actual indexed quantities."""
import csv
import hashlib
import io
import itertools
import json

import a_select as select
from a_select import HERE, INPUT, META, shape


def qty(tokens, start):
    """Compare exactly the written whole and attached tail, with no conversions."""
    k = shape(tokens[start])
    assert k in ("number", "tail")
    stop = start + 1
    while stop < len(tokens) and shape(tokens[stop]) == "tail":
        stop += 1
    return "".join(tokens[start:stop])


def parse(slot):
    w, offsets, kind, flags, _, _ = slot.split(":")
    (u, p), (v, q) = [map(int, x.split(">")) for x in offsets.split(",")]
    return w, u, p, v, q, kind, flags


def spelling(docs, key, offset, w):
    assert docs[key]["words"][offset] == w
    return docs[key]["transliteratedWords"][offset]


def run():
    raw, counts = select.stage()
    assert raw == (HERE / "a_mask.tsv").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == "18084775a3e0c65d41fa3ac57bc610b2d808c7d88f224aa049539559304fe7e2"
    assert counts == json.loads((HERE / "a_counts.json").read_bytes())
    docs = json.loads(INPUT.read_bytes())
    meta = json.loads(META.read_bytes())
    output = io.StringIO()
    write = csv.writer(output, delimiter="\t", lineterminator="\n").writerow
    write(("left", "right", "hand_A", "hand_B", "label", "signs", "pos_A", "pos_B",
           "rank_A", "rank_B", "amount_A", "amount_B", "order_B", "reverse_B"))
    with (HERE / "a_apparatus.tsv").open(encoding="utf-8", newline="") as handle:
        notes = list(csv.DictReader(handle, delimiter="\t"))
    lookup = {(r["record"], int(r["position"])): r for r in notes}
    assert len(notes) == len(lookup)
    visited = set()
    retained = {}
    outcomes = {}
    for r in csv.DictReader(io.StringIO(raw.decode()), delimiter="\t"):
        if r["slots"] == "-":
            continue
        rows = [parse(slot) for slot in r["slots"].split()]
        if len({w for w, *_, flags in rows if flags == "UD"}) < 2:
            continue
        assert all(cl == "-" and f == "UD" for *_, cl, f in rows)
        a, b = r["left"], r["right"]
        left, right = docs[a]["words"], docs[b]["words"]
        rows.sort(key=lambda x: x[1])
        rank = sorted(v for _, _, _, v, *_ in rows)
        a_qty = [qty(left, x[2]) for x in rows]
        b_qty = [qty(right, x[4]) for x in rows]
        pos = [rank.index(x[3]) for x in rows]
        forward = [b_qty[pos.index(j)] for j in range(len(pos))]
        reverse = forward[::-1]
        strict = []
        for i, (w, u, _, v, *_) in enumerate(rows):
            code = spelling(docs, a, u, w)
            assert spelling(docs, b, v, w) == code
            visited.update(((a, u), (b, v)))
            locus = [lookup[(a, u)], lookup[(b, v)]]
            assert all(x["label"] == code for x in locus)
            if all(x["status"] == "core" for x in locus):
                strict.append((code, a_qty[i] == b_qty[i]))
            write((a, b, meta[a][1], meta[b][1], code, w, u, v, i + 1, pos[i] + 1,
                   a_qty[i], b_qty[i], forward[i], reverse[i]))

        def hits(target):
            return sum(s == t for s, t in zip(a_qty, target, strict=True))

        retained[a + "/" + b] = {k: v for k, v in strict}
        outcomes[a + "/" + b] = {
            "slots": len(pos), "name": hits(b_qty), "order": hits(forward), "reverse": hits(reverse),
            "any_permutation": max(map(hits, itertools.permutations(b_qty))),
            "positions": [p + 1 for p in pos],
        }
    assert visited == set(lookup)
    assert len(outcomes) == counts["counts"]["two_unique_main"]
    fields = ("slots", "name", "order", "reverse", "any_permutation")
    totals = {key: sum(obj[key] for obj in outcomes.values()) for key in fields}

    def basket(key, offset):
        words = docs[key]["words"]
        assert words[offset - 1] == "𐘞𐘽"
        return [(w, qty(words, j + 1)) for j, w in enumerate(words[offset:], offset)
                if shape(w) == "class"]

    x, y = basket("HT114a", 3), basket("HT121", 5)
    assert len(x) == len(y) == 5
    assert [i for i, _ in x] == [i for i, _ in y]
    same = [a for a, b in zip(x, y) if a == b]
    return output.getvalue(), {"totals": totals, "pairs": outcomes, "restricted": retained, "basket": {
        "HT114a": dict(x), "HT121": dict(y), "same_order": True, "same_amount": dict(same)}}


def check():
    assert __debug__
    rows, data = run()
    assert rows == (HERE / "a_rows.tsv").read_text(encoding="utf-8")
    assert data == json.loads((HERE / "a_results.json").read_bytes())
    print("A copy", data["totals"], "basket", len(data["basket"]["same_amount"]), "equal of five")


if __name__ == "__main__":
    check()
