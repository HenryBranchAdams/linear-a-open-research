"""Replay the label search, occurrence audit and pre-specified ZA and TY calls.

No generated reader, scans, network access or external dependency required.
Table annotations are edition-level human observations. The working reader
can check locations and transmitted strokes, not certify those readings.
"""
from collections import Counter, defaultdict
import csv
from pathlib import Path
import re
import runpy
from unicodedata import numeric

HERE = Path(__file__).resolve().parent
EDGES = runpy.run_path(str(HERE.parent / "edges.py"))
GAP = EDGES["GAP"]
GROUP = re.compile("[\U00010600-\U0001073F]{2,}")
NUMBER = re.compile("[\U00010107-\U00010133]+")
FRACTION = re.compile("[\U00010740-\U0001075F]")
ME = "𐘋"


def search(docs):
    # Deliberately overjoin the search as an upper envelope of runs over
    # reported graphs. This can destroy boundaries and cannot restore a gap.
    stems = {"𐘇𐘴𐘹", "𐘅𐘴𐘹"}
    runs = stems | {stem[::-1] for stem in stems}
    raw_hits, joined_hits = {}, set()
    forms = defaultdict(set)
    for key, doc in docs.items():
        all_signs = ""
        for i, u, *_ in doc["tokens"]:
            all_signs += "".join(c for c in u if 0x10600 <= ord(c) <= 0x1073F)
            if GROUP.fullmatch(u):
                forms[u].add((key, i))
            if any(run in u for run in runs):
                raw_hits[key, i] = u
        if any(run in all_signs for run in runs):
            joined_hits.add(key)
    assert raw_hits == {("HTWc3024", 0): "𐘇𐘴𐘹𐘋", ("ZA7a", 3): "𐘇𐘴𐘹"}
    assert joined_hits == {"HTWc3024", "ZA7a"}
    assert docs["ZA7a"]["tokens"][4][2] == "4"
    assert docs["ZA7a"]["tokens"][6][1] == "𐘇𐘙𐘹𐘻" + GAP
    # Secondary, post hoc challenge to -ME. Require a stem of >=2 encoded
    # signs, and keep writing on other carriers as a diagnostic of wrapping.
    assert len(forms) == 638
    pairs = {f: (forms[f], forms[f[:-1]]) for f in forms
             if f.endswith(ME) and f[:-1] in forms}
    assert set(pairs) == {"𐘇𐘴𐘹𐘋", "𐙁𐘘𐘋", "𐘱𐘞𐘞𐘴𐘋", "𐘞𐘴𐘋"}
    assert pairs["𐙁𐘘𐘋"] == ({("HT24a", 5), ("HT24a", 11)}, {("HT117a", 16)})
    assert pairs["𐘱𐘞𐘞𐘴𐘋"][1] == {("IOZa16", 2)}
    assert pairs["𐘞𐘴𐘋"] == ({("IOZa12", 4)}, {("SAMWa1", 1)})
    assert [x[1] for x in docs["IOZa16"]["tokens"][2:5]] == ["𐘱𐘞𐘞𐘴", "\n", ME]
    assert [x[1] for x in docs["IOZa12"]["tokens"][2:5]] == ["𐘱𐘞", "\n", "𐘞𐘴𐘋"]
    assert "Do not join" in docs["SAMWa1"]["override_notes"]
    # Secondary controls. Keep the C049 strings as transmitted for this test.
    assert forms["𐘌𐘯𐙁"] == {("HT116a", 50), ("KH88", 0)}
    four = "𐙂𐘻𐘅𐘿"
    strings = {four[:3], four[1:], four[:3][::-1], four[1:][::-1]}
    hits = {(k, i) for k, doc in docs.items() for i, u, *_ in doc["tokens"]
            if any(run in u for run in strings) or sorted(four) == sorted(u.strip(GAP))}
    assert hits == {("HTWc3014", 0), ("HT54a", 4), ("ZA10a", 6), ("ZA10a", 15)}
    assert docs["HT54a"]["tokens"][4][1] == GAP + four + GAP
    assert docs["HTWc3014"]["tokens"][0][1] == four
    assert docs["HTWc3014"]["tokens"][2][1] == "𐘒"
    assert [docs["ZA10a"]["tokens"][n][1] for n in (6, 15)] == [
        prefix + four[:3] for prefix in ["𐘇", "𐘇𐘬"]]
    print(f"{len(docs)} records, no second full label. -ME screen found {len(pairs)} raw pairs.")


def table(docs):
    with (HERE / "fields.tsv").open(encoding="utf8", newline="") as src:
        rows = list(csv.DictReader(src, delimiter="\t"))
    assert len(rows) == len({(r["id"], r["i"]) for r in rows}) == 23
    for r in rows:
        i = int(r["i"])
        tokens = docs[r["id"]]["tokens"]
        assert tokens[i][2] == r["reader"]
        word = tokens[i][1]
        if r["count"] == "-":
            assert word.endswith(GAP) and r["certainty"] == "lost"
            continue
        count = tokens[i + 1][1]
        assert NUMBER.fullmatch(count.replace(GAP, ""))
        assert int(r["count"]) == sum(int(numeric(c)) for c in count if c != GAP)
        # III 167 dots the 5 and leaves a break at ZA 9.2. C049 loses both.
        if (r["id"], i) == ("ZA9", 6):
            assert count == "𐄋" and r["certainty"] == "partial"
        else:
            assert count.endswith(GAP) == (r["certainty"] == "partial")
        following = tokens[i + 2][1] if i + 2 < len(tokens) else ""
        if r["tail"] == "J":
            assert following == "𐝆"
        else:
            assert r["tail"] == "-" and not FRACTION.search(following)
        if r["left"] in ("label", "label-end"):
            left = next(u for _, u, *_ in reversed(tokens[:i]) if u not in ("\n", "𐄁"))
            assert GROUP.fullmatch(left.lstrip(GAP))
            assert (r["left"] == "label-end") == left.startswith(GAP)
    return rows


def score(docs, rows):
    isolated = [r for r in rows if r["run"] in ("seed", "test")]
    assert len(isolated) == 13
    assert all(r["class"].startswith("21f") for r in isolated)
    assert Counter(r["reader"] for r in isolated) == {"*22F": 10, "*21F": 3}
    test = [r for r in rows if r["run"] == "test"]
    assert Counter(r["certainty"] for r in test) == {"full": 4, "partial": 2, "lost": 1}
    assert all(r["reader"] == "*22F" for r in test)
    objects = defaultdict(list)
    for row in test:
        objects[row["id"].rstrip("ab")].append(row)
    assert set(objects) == {"ZA9", "ZA22", "ZA26"}
    observed, omitted, heading = set(), set(), set()
    for k, group in objects.items():
        for r in group:
            if r["certainty"] == "full":
                if r["count"].isdigit() and int(r["count"]) > 0 and r["tail"] == "-":
                    observed.add(k)
                else:
                    heading.add(k)
        # Keep inaccessible left fields out of the omission test.
        if all(r["left"] in {"label", "label-end", "number", "start"} for r in group):
            omitted.add((k, any(r["left"] in {"number", "start"} for r in group)))
    assert observed == {"ZA9", "ZA26"} and not heading
    assert omitted == {("ZA9", False)}
    assert not any(r["left"] in {"number", "start"} for r in test)
    assert any(r["left"] == "number" and r["class"] == "21f" for r in isolated)
    print("ZA intact count fields 4/4, across 2 objects. ZA 22 has 2 qualified and one lost.")
    print("Omission predicted on ZA 9 fails if the surviving -MA-JU end counts as a label.")
    ty = [r for r in rows if r["run"] == "composite"]
    hits = {(k, i) for k, d in docs.items() for i, u, *_ in d["tokens"] if u == "𐜌"}
    assert hits == {(r["id"], int(r["i"])) for r in ty} == {("TY3a", 11), ("TY3a", 36)}
    assert all(r["certainty"] == "full" and r["tail"] == "J" for r in ty)
    assert {r["tail"] for r in rows if r["run"] == "control"} == {"J", "-"}
    assert {(k, i) for k, d in docs.items() for i, u, *_ in d["tokens"]
            if u == "𐘐𐙈"} == {("ZA5a", 0), ("ZA14", 3), ("KH88", 2)}
    print("TY 3 two A611 with J, one physical object. TY 3b.2 traces unscored.")


def main():
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    docs = EDGES["projection"]()
    docs = {k: v for k, v in docs.items() if not k.startswith(("HT27b", "KH79", "KH105"))}
    assert len(docs) == 1717
    search(docs)
    score(docs, table(docs))


if __name__ == "__main__":
    main()
