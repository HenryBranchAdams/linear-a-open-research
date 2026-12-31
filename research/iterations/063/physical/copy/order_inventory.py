"""Corpus-wide order inventory. No lexicon, quantity, phonetic ranking or gap repair."""
import csv
import hashlib
import io
import json
import re
from collections import Counter, defaultdict
from itertools import combinations, product

from a_select import HERE, INPUT, META, EXCLUDE, CUES, shape, components


def excluded(key):
    stem = re.split(r"\d", key)[0]
    return (key in {"APZa2", "PHWa32"} or key.startswith("KHWc")
            or bool(components(key) & EXCLUDE.get(stem, set())))


def distinct(a, b):
    if a["site"] != b["site"]:
        return "cross-site"
    if not a["components"] or not b["components"]:
        return "unresolved"
    if a["components"] & b["components"]:
        if (a["stem"], a["support"]) == (b["stem"], b["support"]):
            return "overlap"
        return "same-number"
    if a["support"] == b["support"]:
        return "same-support"
    return "different-support"


def hand(a, b):
    x, y = a["hand"], b["hand"]
    if not (x and y):
        return "unknown"
    return "same" if a["site"] == b["site"] and x == y else "different"


def materials(a, b):
    left, right = a["support"], b["support"]
    if left == right == "tablet":
        return "tablets"
    if "vessel" in left and "vessel" in right:
        return "vessels"
    if "vessel" in left or "vessel" in right:
        return "mixed-vessel"
    if left == right:
        return "other-same"
    return "other-mixed"


def cyclic(tup, ref):
    return any(tup == ref[i:] + ref[:i] for i in range(len(tup)))


def orders(order_a, order_b):
    """Each label must occur once in the projected sequences."""
    assert sorted(order_a) == sorted(order_b) and len(set(order_a)) == len(order_a)
    if len(order_a) < 2:
        return "-", 0, 0, "-"
    vec = tuple(order_b.index(label) + 1 for label in order_a)
    forward = tuple(range(1, len(vec) + 1))
    reverse = forward[::-1]
    inv = sum(x > y for x, y in combinations(vec, 2))
    same = len(vec) * (len(vec) - 1) // 2 - inv
    if vec == forward:
        kind = "same"
    elif vec == reverse:
        kind = "reverse"
    elif cyclic(vec, forward):
        kind = "rotation"
    elif cyclic(vec, reverse):
        kind = "reflected-rotation"
    else:
        kind = "other"
    return ",".join(map(str, vec)), same, inv, kind


def get_docs():
    keys = json.loads(INPUT.read_bytes())
    meta = json.loads(META.read_bytes())
    docs, alias, excluded_keys, aliases, missing = {}, {}, [], defaultdict(set), []
    for key in sorted(keys):
        if excluded(key):
            excluded_keys.append(key)
            continue
        doc = keys[key]
        bucket = defaultdict(list)
        aligned = len(doc["words"]) == len(doc["transliteratedWords"])
        if not aligned:
            missing.append(key)
        for j, w in enumerate(doc["words"]):
            if shape(w) not in {"class", "label"}:
                continue
            bucket[w].append(j)
            if aligned:
                aliases[w].add(doc["transliteratedWords"][j])
        docs[key] = {
            "stem": re.split(r"\d", key)[0].replace("<", ""),
            "components": components(key), "site": meta[key][0], "hand": meta[key][1],
            "support": doc["support"].lower(), "labels": dict(bucket),
        }
    for w, a in aliases.items():
        alias[w] = "|".join(sorted(x for x in a if x))
    assert set(json.loads((HERE / "a_counts.json").read_bytes())["removed"]) <= set(excluded_keys)
    return docs, alias, excluded_keys, missing


def relative(loc, x, y):
    return {i < j for i, j in product(loc[x], loc[y])}


def profile(a, b, shared):
    """Return unique-only and every-possible-occurrence contrasts."""
    shared = sorted(shared, key=lambda w: a[w][0])
    unambiguous = [w for w in shared if len(a[w]) == len(b[w]) == 1]
    right = sorted(unambiguous, key=lambda w: b[w][0])
    vector, same, inv, kind = orders(unambiguous, right)
    repeat = []
    for x, y in combinations(shared, 2):
        if x in unambiguous and y in unambiguous:
            continue
        polarities = {u == v for u, v in product(relative(a, x, y), relative(b, x, y))}
        mark = "?" if len(polarities) > 1 else ("+" if True in polarities else "-")
        repeat.append(x + "/" + y + mark)
    return unambiguous, vector, same, inv, kind, repeat


def table(fields):
    buf = io.StringIO()
    write = csv.writer(buf, delimiter="\t", lineterminator="\n").writerow
    write(fields.split())
    return buf, write


def inventory():
    docs, alias, removed, missing = get_docs()
    groups = defaultdict(dict)
    for doc, props in docs.items():
        for w, positions in props["labels"].items():
            groups[w][doc] = positions
    repeated, write = table("label alias count faces positions")
    internal, write_i = table("face label offsets before_between_after")
    pairs, write_p = table("scope left right relation materials hands shared unique ranks concordant discordant order additional")
    panels = defaultdict(Counter)
    pairs_of_faces = defaultdict(list)
    for w, occ in sorted(groups.items()):
        places = []
        for face, positions in occ.items():
            places.append(face + ":" + ",".join(map(str, positions)))
            if len(positions) < 2:
                continue
            # For each companion, bins 0..n give its possible positions
            # before the first, between successive, or after the last instance.
            bins = []
            for token, positions2 in docs[face]["labels"].items():
                if token == w:
                    continue
                slots = sorted({sum(i < j for i in positions) for j in positions2})
                bins.append(token + ":" + ",".join(map(str, slots)))
            write_i((face, w, ",".join(map(str, positions)), " ".join(bins) or "-"))
        n = sum(map(len, occ.values()))
        if n > 1:
            write((w, alias.get(w, "-") or "-", n, len(occ), " ".join(places)))
        for pair in combinations(occ, 2):
            pairs_of_faces[pair].append(w)
    record = {}
    for (i, j), shared in sorted(pairs_of_faces.items()):
        a, b = docs[i], docs[j]
        category, materials_id, h = distinct(a, b), materials(a, b), hand(a, b)
        main = [w for w in shared if len(w) > 1 and w not in CUES]
        wide = [w for w in shared if len(w) > 1]
        one = [w for w in shared if len(w) == 1]
        for label, matches in [("multi", main), ("cues", wide), ("single", one)]:
            stats = panels[label]
            if matches:
                stats["one_or_more"] += 1
            if len(matches) < 2:
                continue
            stats["two_or_more"] += 1
            u, vector, same, inv, kind, rep = profile(a["labels"], b["labels"], matches)
            stats["repeated_labels"] += len(matches) - len(u)
            stats["repeated_comparisons"] += len(rep)
            stats["order_ambiguous"] += sum(x.endswith("?") for x in rep)
            stats["has_strict"] += int(len(u) >= 2)
            stats["kind_" + kind] += 1
            stats["concordant"] += same
            stats["discordant"] += inv
            if label == "cues" and matches == main:
                continue
            write_p((label, i, j, category, materials_id, h, " ".join(matches),
                     " ".join(u) or "-", vector, same, inv, kind, " ".join(rep) or "-"))
            record[label, i, j] = (category, materials_id, h, u, vector, same, inv, kind)
    outcome = {
        "source": hashlib.sha256(INPUT.read_bytes()).hexdigest(),
        "metadata": hashlib.sha256(META.read_bytes()).hexdigest(),
        "documents": len(docs), "excluded": removed, "unaligned_aliases": missing,
        "no_components": [k for k, v in docs.items() if not v["components"]],
        "support": dict(Counter(o["support"] for o in docs.values())),
        "panels": {k: dict(v) for k, v in panels.items()},
        "pairs": len(docs) * (len(docs) - 1) // 2,
    }
    assert outcome["documents"] + len(outcome["excluded"]) == 1721
    return {"order_groups.tsv": repeated.getvalue(), "order_repeats.tsv": internal.getvalue(),
            "order_pairs.tsv": pairs.getvalue()}, outcome, record


def check():
    files, outcome, _ = inventory()
    for path, raw in files.items():
        assert raw == (HERE / path).read_text(encoding="utf-8")
    assert outcome == json.loads((HERE / "order_inventory.json").read_bytes())
    print("Order inventory", outcome["documents"], "records", outcome["panels"]["multi"])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check()
