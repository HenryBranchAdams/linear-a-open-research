"""Offline carrier and constituent tests for the six observed HT seal matrices."""
from collections import Counter, defaultdict
import csv
from pathlib import Path
import edges

HERE = Path(__file__).resolve().parent
# Exclude every Rome and Florence object, even the ones whose inventory
# correction changes no device, in the conservative sensitivity screen.
ABROAD = {1150, 1472, 1176, 1294, 1014, 1744, 1593, 1779, 1283, 1323, 1471, 1094}
# Unsettled RO/I, Wd designation, conflicting inventory, joined item.
UNSETTLED = {1062, 1663, 1662, 1733}


def tsv(name):
    with (HERE / name).open(encoding="utf8") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def links():
    rows = {}
    for s in tsv("carriers.tsv"):
        a, b, i, j = [int(s[k]) for k in ("firstWa","lastWa","firstDAI","lastDAI")]
        assert b - a == j - i >= 0
        for wa in range(a, b+1):
            assert wa not in rows
            rows[wa] = int(s["cms"]), s["form"], i + wa - a
    assert len(rows) == len({r[2] for r in rows.values()}) == 506
    assert Counter(r[0] for r in rows.values()) == {
        11:252, 13:6, 28:60, 85:24, 110:137, 134:27}
    return rows


def check():
    assert __debug__
    docs, records = edges.projection(), links()
    known = set()
    by_pair, by_field, by_pair_hand = (defaultdict(set) for _ in range(3))
    for s in tsv("pair_sources.tsv"):
        for n in range(int(s["first"]), int(s["last"])+1):
            assert n not in known
            known.add(n)
            if n == 1030:
                assert n not in records and s["CMS"] == "-"
                continue
            c = records[n][0]
            assert c == int(s["CMS"])
            p = s["graphs"]
            by_pair[p].add(c)
            by_field[p,s["fields"]].add(c)
            if s["scribe"].isdigit():
                by_pair_hand[p,s["scribe"]].add(c)
    assert known == set(range(1001,1019)) | {1022} | set(range(1025,1031))
    assert by_pair == {"DA+KA":{11}, "I+RA2":{11,13}, "SI+KA":{11,28},
                       "I+301":{11}, "arc+301":{110,134}, "301+301":{85}}
    assert by_field["SI+KA","one"] == {11} and by_field["SI+KA","two"] == {28}
    assert by_pair_hand["I+RA2","53"] == {11,13}
    assert records[1012][:2] == (11,"B") and records[1013][:2] == (13,"B")
    assert records[1015][:2] == (11,"O") and records[1028][:2] == (28,"O")
    # A cross-face sequence need not form a unit. Retain even the
    # stricter same-face challenge without the qualified arcs and pairs.
    assert by_field["I+RA2","one"] == {11,13}
    assert {p for (p,f), values in by_field.items() if f=="one" and 11 in values} == {
        "I+RA2","SI+KA","DA+KA"}
    print("25 pair carriers. 24 device links, three of six pairs span devices.")
    marks = defaultdict(Counter)
    strict = defaultdict(Counter)
    by_form = defaultdict(Counter)
    for n, (cms, form, _) in records.items():
        if n in known:
            continue
        row = docs["HTWd1663" if n==1663 else f"HTWa{n}"]
        t = row["tokens"]
        if edges.length(row) == 0:
            assert n in {1855,1859,1860}
            continue
        assert len(t) == edges.length(row) == 1
        label = t[0][2]
        marks[cms][label] += 1
        if n in ABROAD | UNSETTLED or "?" in form:
            continue
        strict[cms][label] += 1
        by_form[cms,form][label] += 1
    assert sum(map(Counter.total,marks.values())) == 479
    assert sum(map(Counter.total,strict.values())) == 479-11-4-4
    assert {c for c, group in marks.items() if {"SI","KA"} <= set(group)} == {11,13,28}
    assert [(marks[c]["SI"],marks[c]["KA"]) for c in (11,28)] == [(50,58),(3,27)]
    assert all(len(strict[c])>1 for c in marks)
    assert all({"SI","KA"} <= set(by_form[c,"B"]) for c in (11,28))
    for c in sorted(marks):
        print(c, dict(sorted(marks[c].items())), "stricter", dict(sorted(strict[c].items())))
    for key, counts in sorted(by_form.items()):
        if key[0] in (11,28):
            print(key, counts["SI"], counts["KA"])


if __name__ == "__main__":
    check()
