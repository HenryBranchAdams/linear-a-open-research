"""Join locked structural calls to a separate recipient key, with exact controls."""
from collections import Counter, defaultdict
import csv
from fractions import Fraction as F
from io import StringIO
from itertools import product, permutations
import json
from pathlib import Path
import sys

from forecast import HERE, RULES, RUNS, classify, forecast
from reader import code, docs, mask, strip

KEYS = ("core", "phrase", "petrakis", "weilhartner")


def table(name):
    with (HERE / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def write(header, rows):
    f = StringIO()
    tab = csv.writer(f, delimiter="\t", lineterminator="\n")
    tab.writerow(header)
    tab.writerows(rows)
    return f.getvalue()


def positions(field):
    return frozenset(map(int, field.split(","))) if field != "-" else frozenset()


def data():
    meta = json.loads((HERE / "opaque.json").read_text())
    assert forecast(meta) == (HERE / "forecast.tsv").read_text()
    # Match by *complete* ordered words rather than by a guessed document tag.
    eligible = {tag: classify(r)[0] for tag, r in meta.items()
                if classify(r)[1] in ((), ("ambiguous",))}
    by_words = {w: tag for tag, w in eligible.items()}
    assert len(by_words) == len(eligible) == 12
    found = {}
    for r in table("roles.tsv"):
        words = tuple(r["words"].split(","))
        ids = tuple(code(w, "w") for w in words)
        assert len(words) == len(set(ids))  # unique words in each eligible example
        tag = by_words[ids]
        assert tag not in found
        assert (r["fr"] == "1203") == bool(classify(meta[tag])[1])
        rows = {k: positions(r[k]) for k in (*KEYS, "negative", "uncertain")}
        assert rows["petrakis"] & rows["weilhartner"] == rows["core"]
        assert rows["core"] <= rows["phrase"]
        parts = [rows[x] for x in ("phrase", "negative", "uncertain")]
        assert sum(map(len, parts)) == len(words)
        assert set.union(set(), *parts) == set(range(1, len(words)+1))
        found[tag] = dict(fr=int(r["fr"]), ids=ids, words=words, **rows)
    assert set(found) == set(eligible)
    joined = []
    for line in table("forecast.tsv"):
        if not int(line["test"]):
            assert set(line[k] for k in RULES) == {"-"}
            continue
        r = found[line["id"]]
        picks = {k: r["ids"].index(line[k])+1 if line[k] != "-" else 0 for k in RULES}
        joined.append(dict(**r, **picks, run=line["run"], hand=line["hand"], mark=line["mark"]))
    assert Counter(r["run"] for r in joined) == dict(base=11, nohand=10, clean=6, broad=12, reverse=11)
    return sorted(joined, key=lambda r: (r["fr"], RUNS.index(r["run"])))


def check_source(path):
    assert mask(path) == (HERE / "opaque.json").read_text()
    ds = docs(path)
    for row in table("roles.tsv"):
        r, = [r for r in ds.values() if r["permalink"].endswith("/"+row["damos"])]
        assert r["heading_short"].split()[-1] == row["fr"]
        tokens = strip(r["content"]).split()
        syll = [x for x in tokens if x.islower() and "." not in x]
        assert syll == row["words"].split(",")


def category(r, rule, key):
    p = r[rule]
    if not p:
        return "abstain"
    if p in r[key]:
        return "hit"
    if p in r["negative"]:
        return "negative"
    if p in r["phrase"]:
        return "epithet"
    assert p in r["uncertain"]
    return "disputed"


def predictions(records):
    rows = []
    for r in records:
        for rule in RULES:
            word = r["words"][r[rule]-1] if r[rule] else "-"
            rows.append([r["fr"], r["run"], rule, r[rule], word, *(category(r, rule, k) for k in KEYS)])
    return write(["fr", "run", "rule", "position", "call", *KEYS], rows)


def summary(records):
    rows = []
    for run, key, rule in product(RUNS, KEYS, RULES):
        all_rows = [r for r in records if r["run"] == run and r["fr"] != 1203]
        keyed = [r for r in all_rows if r[key]]
        sub = Counter(category(r, rule, key) for r in keyed)
        un = Counter(category(r, rule, key) for r in all_rows if not r[key])
        assert not (set(un)-{"disputed", "negative", "abstain"})
        exp = sum((F(len(r[key]), len(r["words"])) for r in keyed if r[rule]), F(0))
        rows.append([run, key, rule, len(all_rows), len(keyed), *(sub[x] for x in
                     ("hit", "negative", "disputed", "epithet", "abstain")), str(exp),
                     *(un[x] for x in ("negative", "disputed", "abstain"))])
    return write(["run", "key", "rule", "all", "keyed", "hit", "wrong", "disputed", "epithet",
                  "abstain", "expected_if_call", "unkeyed_wrong", "unkeyed_disputed", "unkeyed_skip"], rows)


def nulls(records):
    # One vote per word-sequence family. data() checks the grouping is trivial.
    cases = [r for r in records if r["run"] == "base" and r["core"]]
    assert len(cases) == len({r["words"] for r in cases}) == 8
    by_length = defaultdict(list)
    for r in cases:
        by_length[len(r["words"])].append(r)
    frames = [r for n in sorted(by_length) for r in by_length[n]]
    slots = [[next(iter(r["core"])) for r in by_length[n]] for n in sorted(by_length)]
    actual = sum(slots, [])
    shuffles = product(*(permutations(group) for group in slots))
    uniform = product(*(range(1, len(r["words"])+1) for r in frames))
    def hits(xs):
        return tuple(sum(x == r[k] for x, r in zip(xs, frames, strict=True)) for k in RULES)
    real = hits(actual)
    rows = []
    for kind, trials in (("uniform", uniform), ("same_length", (sum(q, ()) for q in shuffles))):
        hist = [Counter() for k in RULES]
        for pos in trials:
            for j, h in enumerate(hits(pos)):
                hist[j][h] += 1
        for j, k in enumerate(RULES):
            d = hist[j]
            high = sum(v for score, v in d.items() if score >= real[j])
            rows.append([kind, k, real[j], d.total(), high, str(F(high, d.total())),
                         ",".join(str(d[i]) for i in range(1+len(frames)))])
    return write(["null", "rule", "observed", "trials", "at_least", "upper_tail", "freq_0_to_8"], rows)


def products():
    records = data()
    return {"calls.tsv": predictions(records), "results.tsv": summary(records), "nulls.tsv": nulls(records)}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    if len(sys.argv) > 1:
        check_source(Path(sys.argv[1]))
    for name, content in products().items():
        (HERE / name).write_text(content, encoding="utf-8")
