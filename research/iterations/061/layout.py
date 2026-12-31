"""Retrospective controls for C061. Segment before decoding the numerals."""
import argparse
from collections import Counter
import csv
import io
from itertools import product
import json
import unicodedata as ud

from corpus import DOT, KIR, KUR, GAP, HERE, amount, carrier, reader, shape

OUT = HERE / "evidence"


def fields(doc):
    """Index boundaries are not physical rulings. Collapse adjacent numeral components."""
    chunks = []
    for token in doc["tokens"]:
        n, g, alias = token[:3]
        if g == "\n":
            continue
        kind = ("#" if amount(g) else "." if g == DOT else
                "break" if g == GAP or "—" in (alias or "") else "sign")
        if kind == "#" and chunks and chunks[-1][0] == "#":
            chunks[-1][2].append(token)
        else:
            chunks.append((kind, n, [token]))
    return chunks


def raw(chunk):
    return chunk[2][0][1].strip(GAP)


def group(chunk):
    return shape(chunk[2][0])


def units(tokens):
    s = "".join(t[1].strip(GAP) for t in tokens)
    if any("[[" in (t[2] or "") for t in tokens):
        return None
    if s and all(0x10107 <= ord(c) <= 0x10133 for c in s):
        return sum(int(ud.numeric(c)) for c in s)
    return None


def heads(doc):
    """Dot chains. Every start is kept, then identical physical runs are combined."""
    seq = fields(doc)
    N = len(seq)
    kinds = [s[0] for s in seq]
    runs = {}
    for i in range(N - 1):
        if kinds[i:i+2] != ["sign", "."] or raw(seq[i]) == KUR:
            continue
        j = i + 2
        while kinds[j:j+2] == ["sign", "."] and raw(seq[j]) != KUR:
            j += 2
        prefix = list(range(i, j, 2))
        k = j
        while kinds[k:k+2] == ["sign", "#"] and raw(seq[k]) not in (KIR, KUR):
            k += 2
        if k - j < 4:
            continue
        if (j, k) in runs:
            runs[j, k]["starts"].append(seq[i][1])
            continue
        last = (k < N and kinds[k] == "sign" and raw(seq[k]) == KUR)
        span = seq[i:k]
        runs[j, k] = dict(
            face=doc["id"], starts=[seq[i][1]], headings=[group(seq[p]) for p in prefix],
            has_KIRO=any(raw(seq[p]) == KIR for p in prefix),
            entry_labels=[seq[p][1] for p in range(j, k, 2)],
            amount_indices=[[t[0] for t in seq[p][2]] for p in range(j+1, k, 2)],
            end="KU-RO" if last else "face" if k == N else "interruption",
            after=seq[k][1] if k < N else None,
            damaged=any(GAP in t[1] for c in span for t in c[2]),
        )
    return list(runs.values())


def classify(d, row):
    t = d[row["face"]]["tokens"]
    n = [units([t[i] for i in ids]) for ids in row["amount_indices"]]
    row["unit_pattern"] = ("counterexample" if any(x is not None and x > 1 for x in n)
                           else "unresolved" if None in n or row["damaged"] else "all_one")
    row["simple_label_run"] = all(
        len(t[i][1].strip(GAP)) >= 2
        and all("SIGN AB" in ud.name(c, "") for c in t[i][1].strip(GAP))
        for i in row["entry_labels"]
    )


def screen(d):
    rows = [r for q in d.values() if q["genre"] == "Tablet" for r in heads(q)]
    for row in rows:
        classify(d, row)
    return rows


# These indices are readings of the calls in SCOPE.md. Compare the terminal amounts
# only after fixing the contributors. Two explicitly named masks have no KU-RO.
# Face, cited field, source indices, closing face/position, critical qualification.
REGISTRY = [
    ("HT88", "roster", [16,19,22,25,28,31], "HT88", 34, "integer"),
    ("HT117a", "roster", list(range(8,36,3)), "HT117a", 38, "integer"),
    ("HT94b", "roster", [4,7,10,13,16], "HT94b", 19, "broken"),
    ("HT1", "forward hypothesis", [7,10,13,16], "HT1", 4, "integer"),
    ("HT118", "primary", [6,12,18,24], "HT118", 27, "integer"),
    ("HT118", "KI", [9,15,21], "HT118", 30, "broken"),
    ("HT116a", "GRA", [7,12,19,32,45,52], "HT116b", 2, "broken"),
    ("HT116a", "*304", [48,55], "HT116b", 5, "qualified"),
    ("HT116a", "*302 family", [15,22,25,35,38], "HT116b", 8, "variant"),
    ("HT89", "upper", [5,8,11,14,17], "HT89", 20, "qualified"),
    ("HT94a", "upper", [2,5,8,11,14], "HT94a", 17, "integer"),
    ("HT119", "all", list(range(1,26,3)), "HT119", 28, "integer"),
]


def compare(d):
    out = []
    for f, test, ids, g, p, quality in REGISTRY:
        original = [units([d[f]["tokens"][i]]) for i in ids]
        obs = units([d[g]["tokens"][p]])
        assert None not in original and obs is not None
        cases = [("index", original)]
        if f == "HT116a" and 25 in ids:
            cases.append(("a.3=5", [5 if i == 25 else n for i, n in zip(ids, original)]))
        if f == "HT118" and 18 in ids:
            cases.append(("primary=5", [5 if i == 18 else n for i, n in zip(ids, original)]))
        if f == "HT119":
            cases.append(("earlier=69", [69 if i == 4 else n for i, n in zip(ids, original)]))
        for label, inputs in cases:
            candidates = ("".join(map(str, b)) for b in product((0,1), repeat=len(ids))
                          if sum(q for take, q in zip(b, inputs) if take) == obs)
            out.append(dict(face=f, field=test, indices=" ".join(map(str, ids)),
                            reading=label, inputs=" ".join(map(str, inputs)), predicted=sum(inputs),
                            count=len(inputs), maximum=max(inputs), closing=g, target=p,
                            observed_or_prefix=obs, quality=quality, gap=obs-sum(inputs),
                            masks_if_exact=" ".join(candidates) or "-"))
    return out


def main(write):
    d = reader()
    records, tests = screen(d), compare(d)
    r = {row["face"]: row for row in records if row["has_KIRO"]}
    assert {"HT88", "HT117a", "HT94b", "HT30", "HT37", "HT55a"} <= r.keys()
    for f in ("HT88", "HT117a", "HT94b"):
        row = next(t for t in tests if t["face"] == f)
        assert r[f]["end"] == "KU-RO" and row["gap"] == 0
        assert [int(i) for i in row["indices"].split()] == [i for ids in r[f]["amount_indices"] for i in ids]
    assert all(r[f]["unit_pattern"] == "counterexample" for f in ("HT30", "HT37"))
    files = {"headers.json": json.dumps(records, ensure_ascii=False, indent=1) + "\n"}
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(tests[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(tests)
    files["calls.tsv"] = buf.getvalue()
    for name, body in files.items():
        if write:
            (OUT / name).write_text(body)
        else:
            assert (OUT / name).read_text() == body, name
    print(len(records), "runs on", len({carrier(x["face"]) for x in records}), "indexed objects,",
          len(tests), "registered arithmetic comparisons including alternatives")
    print(Counter((x["has_KIRO"], x["unit_pattern"]) for x in records))


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--write", action="store_true")
    main(args.parse_args().write)
