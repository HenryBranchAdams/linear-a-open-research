"""Reproducible triage, never a source of restored signs or material joins.

Index offsets are zero-based and include punctuation and newline tokens.
The 047 snapshot is used through 049. See HISTORIES.md for attribution,
choices, editorial variants, physical evidence and limits.
"""
from collections import defaultdict
from pathlib import Path
from fractions import Fraction as Q
import json
import re
import runpy

HERE = Path(__file__).resolve().parent
INDEX = runpy.run_path(str(HERE.parents[1] / "049/reader/read.py"))
D = INDEX["d"]
GAP = "𐝫"
BLOCKS = {
    "HT123+124a": [0, 13, 25, 36],
    "HT123+124b": [7, 10, 16, 20, 23, 25, 28],
    "HT1": [0, 6, 9, 12, 15],
    "HT88": [15, 18, 21, 24, 27, 30],
    "HT117a": [7, 10, 13, 16, 19, 22, 25, 28, 31, 34],
    "HT94b": [3, 6, 9, 12, 15],
}
CONTROLS = {
    "HT86a": [3, 7, 10, 13, 21, 25],
    "HT87": [5, 8, 11, 14, 17, 20, 22],
}
# One alternative per cited editorial disagreement, never promoted to a hit.
ALT = {("HT123+124b", 20): "𐘹𐘁𐘆𐘀",  # TU-RO-DI-DA
       ("HT88", 27): "𐘞𐙁𐘀",           # SA-MA-DA
       ("HT117a", 31): "𐘃𐘰𐘙"}        # TE-*56-RE
# Sensitivity to choosing a larger block or recognizing one-sign groups.
EXT = {"HT123+124b": [3, 13], "HT88": [0, 4, 9],
       "HT117a": [0, 4, 42, 45, 48, 51, 54, 57],
       "HT117b": [0, 3, 6], "HT87": [0, 2]}


def carrier(k):
    """Merge only relevant indexed faces and known joins, no general truncation."""
    if re.fullmatch(r".+\d[ab]", k) and k[:-1] + "a" in D and k[:-1] + "b" in D:
        return k[:-1]
    if k in ("HTWa1845", "HTWa1733"):
        return "HTWa1845+1733"
    return k


def candidates():
    whole = defaultdict(list)
    qualified = defaultdict(list)
    split = defaultdict(list)
    for k, row in D.items():
        pieces = []
        for i, x in enumerate(row["words"]):
            if x == "\n":
                continue
            stripped = x.replace(GAP, "")
            if not INDEX["sign"](stripped):
                pieces = []
                continue
            if GAP in x:
                qualified[stripped].append([k, i])
                pieces = []
                continue
            whole[x].append([k, i])
            # Allow joins across a reader newline. Stop at numerals, damage,
            # punctuation, non-signs, and above the longest target (5 signs).
            pieces.append((i, x))
            pieces = pieces[-5:]
            for n in range(2, len(pieces) + 1):
                group = "".join(v for _, v in pieces[-n:])
                if len(group) <= 5:
                    split[group].append([k, pieces[-n][0], i])
    return whole, qualified, split


def triage():
    assert len(D) == 1721
    whole, qualified, split = candidates()
    def screen(k, pos):
        word = D[k]["words"][pos]
        key = word.replace(GAP, "")
        assert INDEX["sign"](key) and len(key) <= 5
        other = lambda vals: [v for v in vals if carrier(v[0]) != carrier(k)]
        exact = whole[key] if GAP not in word else []
        unsure = qualified[key] + (whole[key] if GAP in word else [])
        alt = ALT.get((k, pos), "")
        return dict(pos=pos, alias=D[k]["transliteratedWords"][pos],
                    exact=other(exact), damaged=other(unsure),
                    split=other(split[key]), variant=other(whole[alt]))
    def overlap(rows, fields):
        targets = defaultdict(set)
        for k, items in rows.items():
            for row in items:
                for col in fields:
                    for other, *_ in row[col]:
                        targets[carrier(k), carrier(other)].add((k, row["pos"]))
        return {f"{a} -> {b}": sorted(v)
                for (a, b), v in sorted(targets.items()) if len(v) >= 2}
    groups = {k: [screen(k, n) for n in ns] for k, ns in (BLOCKS | CONTROLS).items()}
    wide = {k: list(rows) for k, rows in groups.items()}
    for k, ns in EXT.items():
        wide.setdefault(k, []).extend(screen(k, n) for n in ns)
    # Object-level overlap can mix faces. Check core faces separately as well.
    maxima = {}
    for k, items in groups.items():
        by_object = defaultdict(set)
        for row in items:
            for other, i in row["exact"]:
                by_object[carrier(other)].add(row["pos"])
        maxima[k] = max(map(len, by_object.values()), default=0)
    assert all(maxima[k] <= 1 for k in BLOCKS)
    assert maxima["HT86a"] == 5 and maxima["HT87"] == 1
    assert len(overlap(groups, ["exact"])["HT86 -> HT95"]) == 5
    return dict(records=len(D), core=groups, maximum_per_face=maxima,
                multi=overlap(groups, ["exact"]),
                relaxed_multi=overlap(groups, ["exact", "damaged", "split", "variant"]),
                expanded_multi=overlap(wide, ["exact"]))


def olive():
    # Scope of *122 as an encoded component. Do not read a TU ligature as plain.
    screen = {k: [i for i, t in enumerate(row["words"]) if "𐙋" in t]
              for k, row in D.items() if k.startswith("HT")}
    screen = {k: v for k, v in screen.items() if v}
    known = {"HT91", "HT101", "HT116a", "HT123+124a", "HT131b", "HT154a"}
    assert set(screen) == known | {"HT14", "HT21", "HT44a", "HT50a", "HT58", "HTW231a"}
    # Nominal whole parts in the working index, checked against I and V
    # independently. Do not assert the completeness of a lacuna.
    units = {"HT101": [1], "HT116a": [3], "HT131b": [2],
             "HT123+124a": [31, 31, 16, 15, 93], "HT58": [41], "HT14": [13, 14]}
    for k, qs in units.items():
        amounts = [D[k]["words"][i + 1].strip(GAP) for i in screen[k]]
        assert all(INDEX["whole"](s) for s in amounts)
        assert [INDEX["num"](s) for s in amounts] == qs
    assert sum(units["HT123+124a"][:-1]) == units["HT123+124a"][-1]
    assert D["HT91"]["words"][screen["HT91"][0] + 1].strip(GAP) == "𐝀"
    for k, i, q in [("HT102", 3, 976), ("HT101", 14, 41), ("HT116a", 11, 40)]:
        assert D[k]["words"][i] == "𐙉" and INDEX["num"](D[k]["words"][i+1]) == q
    # Open proper tails for HT 91 A, HT 101 E, HT 123a J.
    upper = {"HT91": 1, "HT101": 2, "HT116a": 3, "HT131b": 2}
    assert all(n <= Q(75, 2) for n in upper.values())
    return dict(positions=screen, assigned_to_casa=sorted(known),
                visible_whole_parts=units, ceiling_other_visible=upper)


def save(output):
    obj = dict(links=triage(), olive=olive())
    (output / "links.json").write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")
