"""One-hop record links. Preserve reader hits, even incorrect or duplicate ones."""
from collections import defaultdict
import json
import unicodedata as ud

from links import ALT, BLOCKS, D, GAP, carrier


def find():
    a, b = "HT123+124a", "HT123+124b"
    target = {}
    for face in [a, b]:
        for n in BLOCKS[face]:
            if n != 16:  # exclude *188-DU itself
                x = D[face]["words"][n]
                target[x.replace(GAP, "")] = (D[face]["transliteratedWords"][n], GAP in x)
    target[ALT[b, 20]] = ("TU-RO-DI-DA", False)
    for x, alias in [("𐙓", "*188"), ("𐙢", "*312?"), ("𐙋", "OLIV"), ("𐙜", "*308")]:
        target[x] = (alias, False)
    probes = {"We 1021": {"𐛉𐛔": "A529 A541", "𐛉": "A529", "𐛔": "A541"},
              "Wc/e 3020": {"𐜝": "A629", "𐜙": "A624"},
              "We 1019": {"𐘤𐘹": "SI-TU"}}
    allrows = {}
    for carrier_id, terms in probes.items():
        for term, label in terms.items():
            if label.startswith("A"):
                assert " ".join(ud.name(x).split()[-1] for x in term) == label
        matches = defaultdict(list)
        for k, row in D.items():
            for i, x in enumerate(row["words"]):
                if x.replace(GAP, "") in terms:
                    matches[carrier(k)].append([k, i, terms[x.replace(GAP, "")], GAP in x])
        label_set = target if carrier_id != "We 1019" else {
            D["HT94b"]["words"][i]: (D["HT94b"]["transliteratedWords"][i], False)
            for i in BLOCKS["HT94b"] if i != 6}
        overlaps = defaultdict(list)
        for k, row in D.items():
            if carrier(k) not in matches:
                continue
            for i, x in enumerate(row["words"]):
                if x.replace(GAP, "") in label_set:
                    alias, damaged = label_set[x.replace(GAP, "")]
                    overlaps[carrier(k)].append([k, i, alias, GAP in x or damaged])
        allrows[carrier_id] = dict(matches=dict(matches), overlap=dict(overlaps))
    # A630, A631 and A625 are GORILA groupings. Unicode has no
    # one-codepoint counterpart for these sequences in this corpus.
    paired = {}
    for k, row in D.items():
        words = row["words"]
        for i, (x, y) in enumerate(zip(words, words[1:])):
            if x + y in ("𐜝𐜙", "𐜙𐜝"):
                paired.setdefault(k, []).append([i, i + 1, x == "𐜝"])
    allrows["adjacent"] = paired
    return allrows


def save(output):
    data = find()
    assert data["We 1021"]["overlap"] == {"HT116": [["HT116a", 27, "OLIV", False]]}
    assert data["Wc/e 3020"]["overlap"] == {
        "HTWb229": [["HTWb229", 0, "*188", False]],
        "KH6": [["KH6", 38, "PI-SA", True]],
        "KH8": [["KH8", 27, "*312?", False]]}
    assert set(data["adjacent"]) == {"HTWa1021bis", "HTWc3016", "HTWc3017", "HTWeWc3020"}
    assert set(data["We 1019"]["matches"]) == {"HTWa1019", "ZA20"}
    assert data["We 1019"]["overlap"] == {}
    assert D["HT99b"]["words"][0] == "𐛉𐘝"  # segmented as two signs in the edition
    assert D["HTWa1021"]["words"][5] == "𐛉𐛔"
    assert D["HTWeWc3020"]["words"][1:3] == ["𐜝", "𐜙"]
    assert D["HTWc3016"]["words"][1:3] == ["𐜝", "𐜙"]
    assert D["HTWc3017"]["words"][4:6] == ["𐜙", "𐜝"]
    (output / "seals.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
