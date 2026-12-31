"""Two masked contour readings. Offline audit with optional DĀMOS reconstruction.

Run from the repository root with python3 -B research/iterations/063/physical/control/review.py.
License for DĀMOS derivatives and input link are in ../MASK.md.
"""
import csv
import hashlib
import json
import re
import sys
from collections import Counter
from io import StringIO
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import contrast  # noqa: E402

LOCKS = {
    "../q_calls.tsv": "0767def6ef65130767009f4533e141de0871c735d7ca34cbb99fe4d9dbf41e19",
    "challenge_calls.tsv": "b7e1d48ea742d1f87a7d00bbb0202eb0c45ea494474afb7a0dddc0f752dea038",
}
KEY = "fee4d360ffa19e13299b6e9835da0ade4a71507bbcd178cf42160182b1d7d495"
MASK = "4cf0075466513f45d3616d340271049e1b8f269ccb3b7c335ac0133ffd57d181"
SITES = {"Pylos": "PY", "Mycenae": "MY", "Knossos": "KN"}
TARGETS = ("su", "a", "ze", "ri", "ra", "wa")
CORE = re.compile(r'(?<![a-z-])(?:se-to-i-ja|da-i-pi-ta|i-ta-ja|pa-i-to|su-ki-ri-ta|a-ki-wa-ta|ki-da-ro|ki-da-pa)(?![a-z-])')
RULES = (("R", "su"), ("RP", "su"), ("Z", "ze"), ("E", "ze"),
         ("J", "ra"), ("H", "ra"), ("L", "ri"), ("K", "ri"))


def read_tsv(path):
    with (HERE / path).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def decode(row):
    """Keep E and Z visible as refinements of the primary other class."""
    codes = list(row["codes"])
    for field in ("third", "secondary", "foot"):
        seq = row.get(field, "-")
        for item in ([] if seq == "-" else seq.split(",")):
            assert re.fullmatch(r'[1-9]\d*[EHJKL]', item)
            pos, mark = int(item[:-1]) - 1, item[-1]
            assert codes[pos] == "O"
            codes[pos] = mark if mark == "E" else "O" + mark
    assert all(s in ("O", "U", "R", "P", "E", "Z", "OH", "OJ", "OL", "OK") for s in codes)
    return codes


def calls():
    for path, commitment in LOCKS.items():
        assert hashlib.sha256((HERE / path).read_bytes()).hexdigest() == commitment
    a, b = (read_tsv(p) for p in LOCKS)
    result = {}
    for i, (first, second) in enumerate(zip(a, b, strict=True), 1):
        q = first["id"]
        assert q == second["id"] == f"Q{i:02d}"
        result[q] = list(zip(decode(first), decode(second), strict=True))
    return result


def reference(path, pairs):
    """Publish only tested labels and opaque within-sample spelling classes."""
    key, mask = contrast.build(path)
    assert hashlib.sha256(key).hexdigest() == KEY
    assert hashlib.sha256(mask).hexdigest() == MASK
    docs = {d["id"]: d for d in json.loads(path.read_bytes())["documents"]}
    types = {}
    lines = ["id\tdamos\tsite\tline\thand\tcore_context\tpositions"]
    for r in csv.DictReader(StringIO(key.decode()), delimiter="\t"):
        q = r["id"]
        d = docs[r["damos"]]
        raw = d["content"].splitlines()[int(r["index"])].strip()
        matched = contrast.PATTERN.match(raw)
        assert (matched[1] or ".") == r["line"]
        words = re.findall(r'[a-z]+(?:-[a-z]+)+', matched[2])
        positioned = [(s, w) for w in words for s in w.split("-")]
        assert [s for s, _ in positioned] == r["prefix"].split("-")
        labels = []
        for j, ((s, word), (a, b)) in enumerate(zip(positioned, pairs[q], strict=True), 1):
            if s in TARGETS or {a, b} - {"O", "U"}:
                spelling = types.setdefault(word, f"W{len(types) + 1:02d}")
                labels.append(f"{j}={s}.{spelling}")
        overlap = str(int(bool(CORE.search(contrast.clean(d["content"])))))
        lines.append("\t".join([q, r["damos"], SITES[r["site"]], r["line"], r["hand"],
                                overlap, ",".join(labels) or "-"]))
    return ("\n".join(lines) + "\n").encode()


def positions(pairs):
    table = read_tsv("audit.tsv")
    assert list(pairs) == [r["id"] for r in table]
    assert len({r["damos"] for r in table}) == len(table) == 45
    assert [(r["id"], r["damos"]) for r in table if r["damos"] == "5570"] == [("Q11", "5570")]
    mask = "id\tline\tlength\n" + "".join(
        f"{r['id']}\t{r['line']}\t{len(pairs[r['id']])}\n" for r in table)
    assert hashlib.sha256(mask.encode()).hexdigest() == MASK
    out = []
    for r in table:
        q = r["id"]
        items = [] if r["positions"] == "-" else r["positions"].split(",")
        label = {int(s.split("=")[0]): s.split("=")[1].split(".") for s in items}
        assert len(label) == len(items)
        assert set(label) <= set(range(1, len(pairs[q]) + 1))
        for i, (a, b) in enumerate(pairs[q], 1):
            v, w = label.get(i, ("-", "-"))
            assert (i in label) == bool(v in TARGETS or {a, b} - {"O", "U"})
            hand = r["site"] + r["hand"] if r["hand"].isdigit() else None
            out.append((q, i, a, b, v, w, hand, r["site"], r["core_context"]))
    return out


def summary(rows, mark, truth):
    accepted = []
    for q, j, a, b, v, w, hand, site, _ in rows:
        aa = any(s in a for s in mark)
        bb = any(s in b for s in mark)
        accepted.append((aa, bb, v, w, q, hand))
    score = {}
    for name, pred in [("lead", lambda x, y: x), ("parallel", lambda x, y: y),
                       ("both", lambda x, y: x and y), ("either", lambda x, y: x or y)]:
        matches = [r for r in accepted if pred(r[0], r[1])]
        hits = [r for r in matches if r[2] == truth]
        score[name] = [len(hits), len(matches), len({r[3] for r in hits}),
                       len({r[4] for r in hits}), len({r[5] for r in hits if r[5]})]
    return score


def agreement(rows, mark):
    """Binary positive versus negative on jointly readable positions only."""
    table = Counter()
    for q, i, x, y, *_ in rows:
        if "U" in (x, y):
            continue
        table[any(s in x for s in mark), any(s in y for s in mark)] += 1
    return [table[key] for key in [(True, True), (True, False), (False, True), (False, False)]]


def results(rows):
    kinds = "RPZEOU"
    cells = Counter((r[2][0], r[3][0]) for r in rows)
    matrix = [[cells[x, y] for y in kinds] for x in kinds]
    slices = {
        "all": rows,
        "readable_both": [r for r in rows if "U" not in r[2:4]],
        "remove_context": [r for r in rows if r[0] != "Q11" and r[8] == "0"],
        "exclude_disputed": [r for r in rows if r[0] not in
                             ("Q08", "Q11", "Q18", "Q31", "Q32", "Q33", "Q39", "Q40")],
    }
    slices.update({site: [r for r in rows if r[7] == site] for site in SITES.values()})
    breakdown = {}
    for key, selected in slices.items():
        breakdown[key] = {
            "n": len(selected),
            "targets": {v: sum(r[4] == v for r in selected) for v in TARGETS},
            "rules": {mark: summary(selected, mark, v) for mark, v in RULES},
        }
    return {
        "axes": {"rows": "lead", "columns": "parallel", "labels": kinds},
        "matrix": matrix,
        "binary_both_readable_pp_pn_np_nn": {k: agreement(rows, k) for k in ("R", "RP")},
        "context": sorted({r[0] for r in rows if r[8] == "1"}),
        "by_filter": breakdown,
    }


def check(path=None):
    assert __debug__, "Run with assertions enabled"
    pairs = calls()
    if path:
        assert (HERE / "audit.tsv").read_bytes() == reference(path, pairs)
    rows = positions(pairs)
    assert len(rows) == 319
    assert [(q, i, u, v, t) for q, i, u, v, t, *_ in rows if "R" in (u, v)] == [
        ("Q30", 2, "R", "R", "su"), ("Q34", 3, "R", "R", "su")]
    assert not any(t == "a" and ("R" in (u, v) or "P" in (u, v)) for _, _, u, v, t, *_ in rows)
    assert set(v for _, _, a, b, v, *_ in rows if "OJ" in (a, b)) == {"we"}
    observed = results(rows)
    assert observed == json.loads((HERE / "results.json").read_bytes())
    print("Q comparison: both strict 2/2 SU, 45 objects, 319 positions. R+P joint",
          observed["by_filter"]["all"]["rules"]["RP"]["both"][:2])


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
