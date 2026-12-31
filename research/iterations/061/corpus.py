"""C061. Regenerate a source-linked cue inventory, without numeric interpretation.

The reader is rebuilt in memory from the published projection. SigLA sequence
indices are a second editorial view, with a different unit of segmentation.
Only the register of short matches and selected structural features is saved.
"""
from collections import Counter
from hashlib import sha256
import csv
import io
import json
from pathlib import Path
import re
import runpy
import sys
import unicodedata as ud

HERE = Path(__file__).resolve().parent
ITER = HERE.parent
SIGLA = ITER.parent / "base/corpus/sigla_sequences_2026-09-07.json"
KI, KU, RO, GAP, DOT = "𐘸𐙂𐘁𐝫𐄁"
KIR, KUR = KI + RO, KU + RO
NAMES = {KI: "KI", KU: "KU", RO: "RO", KIR: "KI-RO", KUR: "KU-RO"}
TARG = "HT123+124a"
assert [ud.name(k).split()[-1] for k in (KI, KU, RO)] == ["AB067", "AB081", "AB002"]


def reader():
    src = runpy.run_path(str(ITER / "049/reader/read.py"))
    data = {k: src["annotate"](k) for k in src["d"]}
    digest = sha256("".join(json.dumps(v, ensure_ascii=False) + "\n"
                            for v in data.values()).encode()).hexdigest()
    assert len(data) == 1721 and digest == runpy.run_path(str(ITER / "build_reader.py"))["DIGEST"]
    return data


def face(name):
    f = name.replace(" ", "")
    # Only aliases used for the following comparisons. Do not collapse HT 154A into HT 154.
    return {"HT123a": TARG, "HT123b": "HT123+124b", "HT154": "HT154.",
            "PH31a": "PH(?)31a", "PH31b": "PH(?)31b"}.get(f, f)


def carrier(f):
    if f.startswith("HT154"):
        return f
    return re.sub(r"(?<=\d)[ab]$", "", f)


def amount(x):
    return any(0x10107 <= ord(k) <= 0x10133 or 0x10740 <= ord(k) <= 0x1075f for k in x)


def shape(token):
    """No Arabic aliases of numbers or inferred values, even at damaged cells."""
    _, x, a, _, _ = token
    if x == "\n":
        return "/"
    if x == DOT:
        return "·"
    if x == GAP:
        return "[]"
    y = ("#" if amount(x) else (a or x))
    if a and "[[" in a and amount(x):
        y = "[[#]]"
    return ("]" if x.startswith(GAP) else "") + y + ("[" if x.endswith(GAP) else "")


def window(tokens, n, m):
    return " ".join(shape(t) for t in tokens[max(n - 4, 0):m + 5])


def c049_hits(tokens):
    """Document every class separately, retaining embedded forms as controls."""
    for n, x, a, _, _ in tokens:
        u = x.strip(GAP)
        for pair in (KIR, KUR):
            if pair in u:
                if pair == u:
                    kind = "exact" if x == pair else "edge"
                else:
                    kind = "embedded"
                yield n, n, NAMES[pair], kind
            elif NAMES[pair] in (a or ""):
                yield n, n, NAMES[pair], "alias_only"
            elif pair in x.replace(GAP, ""):
                yield n, n, NAMES[pair], "internal_gap"
        if u == KI:
            yield n, n, "KI", ("bare" if x == KI else "KI_edge")
        if u == KU and x != KU:
            yield n, n, "KU", "KU_edge"
        if u == RO and x != RO:
            yield n, n, "RO", "RO_edge"
        # Also longer groups with an opening for another sign at a damaged edge.
        if len(u) > 1 and x.endswith((KI + GAP, KU + GAP)):
            yield n, n, NAMES[u[-1]], "long_left"
        if len(u) > 1 and x.startswith(GAP + RO):
            yield n, n, "RO", "long_right"
        if u and u[-1] in (KI, KU):
            for m, y, _, _, _ in tokens[n + 1:]:
                if y in {DOT, "\n", GAP}:
                    continue
                if y.lstrip(GAP).startswith(RO):
                    branch = "split" if (u in (KI, KU) and y.strip(GAP) == RO) else "split_long"
                    yield n, m, NAMES[u[-1] + RO], branch
                break


def sigla_hits(doc):
    """Sign adjacency over a sequence index is NOT a diplomatic text."""
    seq = doc["sequences"]
    for i, entry in enumerate(seq):
        s, f = entry["signs"], entry["form"]
        for first in ("KI", "KU"):
            pair = first + "-RO"
            if pair in f or any(a == first and b == "RO" for a, b in zip(s, s[1:])):
                typ = "pair" if s == [first, "RO"] else "embedded"
                if pair not in f:
                    typ = "internal_qualification"
                yield i, i, pair, typ
        if s in (["KI"], ["KU"], ["RO"]):
            yield i, i, s[0], "single"
        if len(s) > 1 and f.endswith(("KI[", "KU[")):
            yield i, i, s[-1], "long_left"
        if len(s) > 1 and f.startswith("]RO"):
            yield i, i, "RO", "long_right"
        if s and s[-1] in ("KI", "KU") and i + 1 < len(seq):
            t = seq[i + 1]["signs"]
            if t and t[0] == "RO":
                yield i, i + 1, s[-1] + "-RO", "split_index"


def tsv(rows):
    buf = io.StringIO()
    wr = csv.writer(buf, delimiter="\t", lineterminator="\n")
    wr.writerows(rows)
    return buf.getvalue()


def scan(data):
    rows = [["face", "object_key", "support", "site", "indexed_hand", "from", "to",
             "pattern", "class", "local_masked_index", "reader_locator"]]
    singles = Counter()
    hits = Counter()
    for f, row in data.items():
        tok = row["tokens"]
        assert all(t[0] == i for i, t in enumerate(tok))
        for n, m, label, branch in c049_hits(tok):
            rows.append([f, carrier(f), row["genre"], row["site"], row["hand_index"] or "?",
                         n, m, label, branch, window(tok, n, m), row["source"]])
            if branch in ("exact", "edge"):
                hits[f, label] += 1
        singles.update((row["genre"], NAMES[x]) for _, x, *_ in tok if x in (KU, RO))
    seqrows = [["face", "aligned_face", "from", "to", "pattern", "class",
                "forms", "qualifications", "index_locator"]]
    alt = Counter()
    docs = json.loads(SIGLA.read_bytes())["documents"]
    sfaces = {face(d["document_face"]) for d in docs}
    for doc in docs:
        f = face(doc["document_face"])
        for i, j, label, branch in sigla_hits(doc):
            seq = doc["sequences"][i:j + 1]
            seqrows.append([doc["document_face"], f, i, j, label, branch,
                            " | ".join(t["form"] for t in seq),
                            " | ".join(",".join(t["reading_classes"]) for t in seq), doc["url"]])
            if branch == "pair":
                alt[f, label] += 1
    diff = [[f, c, hits[f, c], alt[f, c], f in sfaces] for f, c in sorted(hits.keys() | alt.keys())
            if hits[f, c] != alt[f, c]]
    summary = {"reader_records": len(data), "sigla_records": len(docs),
               "sigla_sha256": sha256(SIGLA.read_bytes()).hexdigest(),
               "raw_pairs_by_group": {},
               "reader_only_or_different": diff,
               "difference_columns": ["face", "group", "reader", "sigla", "sigla_face_present"],
               "reader_strata": dict(sorted(Counter(r[8] for r in rows[1:]).items())),
               "sigla_strata": dict(sorted(Counter(r[5] for r in seqrows[1:]).items())),
               "other_single_controls_no_gap": [[*key, v] for key, v in sorted(singles.items())]}
    for group in ("KI-RO", "KU-RO"):
        subset = [(f, n) for (f, k), n in hits.items() if k == group]
        summary["raw_pairs_by_group"][group] = {
            "tokens": sum(n for f, n in subset), "faces": len(subset),
            "object_keys": len({carrier(f) for f, _ in subset}),
            "sites": dict(Counter(data[f]["site"] for f, _ in subset)),
            "hand_index_faces": dict(sorted(Counter(data[f]["hand_index"] or "?"
                                                    for f, _ in subset).items()))}
    with (HERE / "evidence/editions.tsv").open(encoding="utf-8") as book:
        edition = list(csv.DictReader(book, delimiter="\t"))
    assert len({r["face"] for r in edition}) == len(edition)
    indexed = {}
    for f, fields in data.items():
        selected = [fields["tokens"][n][2] for n, _, _, kind in c049_hits(fields["tokens"])
                    if kind in ("exact", "edge", "embedded")
                    or (kind == "bare" and fields["genre"] == "Tablet")]
        if selected:
            indexed[f] = selected
    assert {r["face"]: r["fields_in_order"].split() for r in edition} == indexed
    for r in edition:
        assert len(indexed[r["face"]]) == len(r["lines"].split(","))
        assert r["volume"] in {"I", "III"} and r["page"].isdigit()
        assert r["limits"] and r["copy_and_apparatus"]
    summary["edition_faces"] = len(indexed)
    summary["edition_object_keys"] = len({carrier(f) for f in indexed})
    return {"reader.tsv": tsv(rows), "sigla.tsv": tsv(seqrows),
            "coverage.json": json.dumps(summary, ensure_ascii=False, indent=2) + "\n"}


def save_or_check(files, target=None):
    out = Path(target) if target else HERE / "evidence"
    if target:
        out.mkdir(parents=True, exist_ok=True)
    for name, body in files.items():
        if target:
            (out / name).write_text(body, encoding="utf-8")
        else:
            assert (out / name).read_text(encoding="utf-8") == body, name


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    outputs = scan(reader())
    save_or_check(outputs, *sys.argv[1:])
    print(outputs["coverage.json"])
