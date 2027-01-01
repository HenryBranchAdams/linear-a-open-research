"""Rebuild material eligibility and scores, and verify THE Zb 13 mark allocations."""
from collections import Counter
import csv
from pathlib import Path
import sys
import unicodedata

from circle import HERE, verify

sys.path.insert(0, str(HERE.parents[1]))
import selection as q  # noqa: E402


def table(path):
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def normalized(word):
    if word and all(unicodedata.name(c, "").startswith("AEGEAN NUMBER ") for c in word):
        return str(sum(int(unicodedata.numeric(c)) for c in word))
    group = []
    for c in word:
        if c == q.GAP:
            group.append("?")
        else:
            label = unicodedata.name(c).split()[-1]
            group.append(f"{int(label.lstrip('AB')):02}")
    return "-".join(group)


def reconstruct():
    docs, _, _ = q.source()
    inventory = {r["id"]:r for r in table(HERE.parents[1] / "forecast.tsv")}
    fields = {r["id"] for r in table(HERE.parents[1] / "fields.tsv")}
    rows = table(HERE / "evidence.tsv")
    assert len(rows) == len({r["id"] for r in rows}) == 14
    for r in rows:
        k = r["id"]
        assert r["observation"] and r["source"] and r["reading"]
        if k == "PHWc45":
            assert k not in docs and r["index"] == "absent"
            continue
        words = docs[k]["words"]
        if k == "KNZb35":
            assert words[2] == "𐄙" and words[-1] == "𐄈"
            continue
        assert r["index"] == "/".join(map(normalized, words)), k
        if k in inventory:
            assert r["narrow"] == inventory[k]["surface"], k
    starts = (q.OPEN[:2], q.OPEN[0]+q.GAP+q.OPEN[1])
    opened = {k for k in inventory if any(w.startswith(starts) for w in docs[k]["words"])}
    assert opened-fields == {"THEZb6"} and len(opened & fields) == 12
    thera = {k for k,r in inventory.items() if k.startswith("THEZb") and int(r["groups"])}
    assert thera == {r["id"] for r in rows if r["scope"] in ("local", "target")}
    remaining = {k for k in inventory if k not in fields and not k.startswith(("KH", "PH"))
                 and q.S in "".join(docs[k]["words"])}
    assert remaining == {"TIZb1", "IOZa4"}
    assert docs["THEZb13"]["words"][1::2] == ["𐄙𐄑"]*2
    assert docs["THEZb6"]["words"][0][2:] != q.TARGET
    assert docs["THEZg16"]["support"] == "Triton" and "THEZg16" not in inventory
    assert all(q.TARGET not in w for w in docs["THEZg16"]["words"])
    return rows


def score(rows):
    # The sole body-wall call from A-TA modifies the narrow rule only on the primary target.
    # E? on an unattributed rim is omitted in the first run. B on a basal ring
    # is recorded both as base and (in a separate sensitivity) as lateral.
    for scope in ("target", "local", "selected"):
        for key in ("narrow", "ata", "wall"):
            if scope == "selected" and key == "ata":
                continue
            for test in ("primary", "include_rim", "ring_lateral"):
                n = Counter()
                for r in rows:
                    if r["scope"] != scope:
                        continue
                    face = r["face"]
                    if test == "include_rim" and face == "E?":
                        face = "E"
                    if test == "ring_lateral" and face == "B":
                        face = "L"
                    if key == "ata":
                        call = r["wall"] if r["index"].startswith("08-59") else r["narrow"]
                    else:
                        call = r[key]
                    if call == "-":
                        n["abstain"] += 1
                    elif face.endswith("?"):
                        n["unscored"] += 1
                    else:
                        n["hit" if face == call else "miss"] += 1
                yield scope, key, test, n["hit"], n["miss"], n["abstain"], n["unscored"]


def scores():
    results = list(score(reconstruct()))
    assert ("target", "ata", "primary", 1, 0, 0, 0) in results
    assert ("target", "narrow", "primary", 0, 1, 0, 0) in results
    assert ("local", "wall", "primary", 1, 1, 0, 2) in results
    assert ("local", "narrow", "primary", 0, 2, 0, 2) in results
    assert ("selected", "narrow", "primary", 1, 0, 1, 0) in results
    assert ("selected", "wall", "primary", 0, 2, 0, 0) in results
    return "scope\trule\ttest\thit\tmiss\tabstain\tunscored\n"+"".join(
            "\t".join(map(str,r))+"\n" for r in results)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    assert scores() == (HERE / "scores.tsv").read_text()
    print("Thera: one new A-TA shoulder hit ties form. Four local controls, two selected, two open starts.")
    verify()
    import subprocess
    subprocess.run([sys.executable, "-B", str(HERE / "rim/replay.py")], check=True)
