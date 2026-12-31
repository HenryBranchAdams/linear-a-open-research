"""Conditional exact order shuffles. One shuffle per face, never per edge."""
import csv
import itertools
import json
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from math import factorial, prod

from order_inventory import HERE, orders


def read_tsv(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def direct():
    labels = defaultdict(dict)
    edges = defaultdict(set)
    for row in read_tsv("a_rows.tsv"):
        x, y = row["left"], row["right"]
        word = row["label"]
        edges[x, y].add(word)
        for key, offset in [(x, int(row["pos_A"])), (y, int(row["pos_B"]))]:
            if word in labels[key]:
                assert labels[key][word] == offset
            labels[key][word] = offset
    faces = {k: tuple(sorted(v, key=v.get)) for k, v in labels.items()}
    assert len(faces) == 11 and len(edges) == 10
    assert all(shared == set(faces[a]) & set(faces[b]) for (a, b), shared in edges.items())
    return faces, {k: frozenset(v) for k, v in edges.items()}


def restrict(faces, edges, keys):
    keep = {k: v for k, v in edges.items() if set(k) <= set(keys)}
    used = set().union(*keep.values())
    return {k: tuple(t for t in face if t in used) for k, face in faces.items() if k in keys}, keep


def rotations(seq):
    return tuple(seq[i:] + seq[:i] for i in range(len(seq)))


def projection(seq, scope):
    return tuple(w for w in seq if w in scope)


@cache
def pair_score(a, b):
    _, _, inv, kind = orders(a, b)
    return (inv, int(kind != "same"), int(kind == "reverse"))


def plus(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def shuffles(faces, edges, mode):
    """Eliminate faces, caching the projections still touching unseen faces."""
    vertices = sorted(faces, key=lambda v: -sum(v in edge for edge in edges))
    links = {v: [e for e in edges if v in e] for v in vertices}
    states = {}
    n = 1
    for v in vertices:
        seq = faces[v]
        if mode == "all":
            options = itertools.permutations(seq)
            n *= factorial(len(seq))
        else:
            assert mode == "rotations"
            options = rotations(seq)
            n *= len(seq)
        states[v] = Counter(tuple(projection(option, edges[e]) for e in links[v]) for option in options)

    @cache
    def advance(i, frontier):
        if i == len(vertices):
            assert not frontier
            return Counter({(0, 0, 0): 1})
        total = Counter()
        v = vertices[i]
        for view, mult in states[v].items():
            pending, now = dict(frontier), (0, 0, 0)
            for edge, seq in zip(links[v], view, strict=True):
                if edge in pending:
                    now = plus(now, pair_score(seq, pending.pop(edge)))
                else:
                    pending[edge] = seq
            later = advance(i + 1, tuple(sorted(pending.items())))
            for score, count in later.items():
                total[plus(now, score)] += mult * count
        return total

    result = advance(0, ())
    assert sum(result.values()) == n
    if mode == "all":
        possible = sum(len(v) * (len(v) - 1) // 2 for v in edges.values())
        assert 2 * sum(k[0] * v for k, v in result.items()) == n * possible
        reciprocal = sum(Fraction(1, factorial(len(v))) for v in edges.values())
        assert sum(k[2] * v for k, v in result.items()) == n * reciprocal
        assert sum(k[1] * v for k, v in result.items()) == n * (len(edges) - reciprocal)
    return result


def direct_product(faces, edges, mode):
    """Brute-force small panels, without the cached elimination or pair scorer."""
    choices = [list(itertools.permutations(seq)) if mode == "all" else rotations(seq) for seq in faces.values()]
    assert prod(map(len, choices)) < 200_000
    result = Counter()
    for assignment in itertools.product(*choices):
        data = dict(zip(faces, assignment, strict=True))
        inv = changed = reversed_order = 0
        for (a, b), scope in edges.items():
            flags = [(data[a].index(x) < data[a].index(y)) != (data[b].index(x) < data[b].index(y))
                     for x, y in itertools.combinations(scope, 2)]
            inv += sum(flags)
            changed += any(flags)
            reversed_order += all(flags)
        result[inv, changed, reversed_order] += 1
    return result


def audit(faces, edges):
    observed = (0, 0, 0)
    for (a, b), groups in edges.items():
        t = pair_score(projection(faces[a], groups), projection(faces[b], groups))
        observed = plus(observed, t)
    limits = (sum(len(v) * (len(v) - 1) // 2 for v in edges.values()), len(edges), len(edges))
    data = {"observed": list(observed), "limits": list(limits)}
    for mode in ("all", "rotations"):
        dist = shuffles(faces, edges, mode)
        if sum(dist.values()) < 200_000:
            assert dist == direct_product(faces, edges, mode)
        data[mode] = {
            "total": sum(dist.values()),
            "at_least": [sum(v for k, v in dist.items() if k[j] >= t) for j, t in enumerate(observed)],
            "at_most": [sum(v for k, v in dist.items() if k[j] <= t) for j, t in enumerate(observed)],
            "joint": [[*k, v] for k, v in sorted(dist.items())],
        }
    return data


def contrast(ht, za, mode):
    denominator = ht[mode]["total"] * za[mode]["total"]
    values = []
    for idx in range(3):
        m, n = ht["limits"][idx], za["limits"][idx]
        delta = ht["observed"][idx] * n - za["observed"][idx] * m
        counts = Counter()
        for x, y in itertools.product(ht[mode]["joint"], za[mode]["joint"]):
            counts[x[idx] * n - y[idx] * m] += x[-1] * y[-1]
        assert sum(counts.values()) == denominator
        values.append({"observed_gap": str(Fraction(delta, m * n)),
                       "at_least": sum(v for k, v in counts.items() if k >= delta),
                       "absolute_at_least": sum(v for k, v in counts.items() if abs(k) >= abs(delta))})
    return {"denominator": denominator, "comparisons": values}


def run():
    faces, edges = direct()
    ht = [k for k in faces if k.startswith("HT")]
    za = [k for k in faces if k.startswith("ZA")]
    result = {}
    for name, keys in (("ZA", za), ("HT", ht), ("HT9a_only", set(ht) - {"HT9b"}),
                       ("HT9b_only", set(ht) - {"HT9a"}), ("HT_numbered_hands", {"HT13", "HT85a", "HT122a"}),
                       ("ZA_different_hands", za)):
        subset, links = restrict(faces, edges, keys)
        if name == "ZA_different_hands":
            del links["ZA4a", "ZA5b"]
        result[name] = audit(subset, links)
    for key in ("HT", "HT9a_only", "HT9b_only"):
        result[key]["contrast_ZA"] = {mode: contrast(result[key], result["ZA"], mode)
                                      for mode in ("all", "rotations")}
    assert result["HT9a_only"] == result["HT9b_only"]
    return result


def check():
    outcome = run()
    assert outcome == json.loads((HERE / "order_stats.json").read_bytes())
    print("Direct matched orders", outcome["HT"]["observed"], "versus", outcome["ZA"]["observed"])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check()
