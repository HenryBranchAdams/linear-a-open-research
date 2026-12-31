"""Audit physical dependence, hand and label sensitivities of the reported order pattern."""
from collections import Counter, defaultdict
import json

from master import solve, POLICIES, panels, chain_rows
from order_inventory import HERE, INPUT, META, get_docs, inventory
from order_stats import direct, projection, read_tsv, pair_score, audit


def status(codes):
    return all(x["status"] == "core" for x in codes)


def signs_only(codes):
    """Line-end damage to counts need not withdraw the labels.
    Accept the final reading of a correction. Retain the count-marked
    doubt in ZA 5b SI-PI-KI and HT 13 KU-ZU-NI only at the count.
    """
    for x in codes:
        if x["status"] in {"core", "revision", "break"}:
            continue
        if x["status"] == "dot" and (x["record"], x["label"]) in {
            ("HT13", "KU-ZU-NI"), ("ZA5b", "SI-PI-KI")}:
            continue
        return False
    return True


def pairs_filtered(test):
    faces, _ = direct()
    notes = {(r["record"], r["label"]): r for r in read_tsv("a_apparatus.tsv")}
    edges = defaultdict(set)
    for row in read_tsv("a_rows.tsv"):
        a, b, word = row["left"], row["right"], row["label"]
        if test([notes[a, word], notes[b, word]]):
            edges[a, b].add(word)
    edges = {k: v for k, v in edges.items() if len(v) >= 2}
    selected = defaultdict(set)
    for (a, b), words in edges.items():
        selected[a].update(words)
        selected[b].update(words)
    restricted = {k: projection(faces[k], v) for k, v in selected.items()}
    return restricted, edges


def filtered(test):
    faces, edges = pairs_filtered(test)
    out = {}
    for site in ("HT", "ZA"):
        subset = {k: v for k, v in faces.items() if k.startswith(site)}
        links = {k: v for k, v in edges.items() if k[0].startswith(site)}
        if not links:
            out[site] = None
            continue
        data = audit(subset, links)
        out[site] = {"faces": {k: list(v) for k, v in subset.items()},
                     "limits": data["limits"], "observed": data["observed"],
                     "totals": data["all"]["total"],
                     "at_least": data["all"]["at_least"], "at_most": data["all"]["at_most"],
                     "orders": {p: solve(subset, p)[0] for p in POLICIES}}
    return out


def locus_check(docs, alias):
    """Preserve whole-family offsets and surface identifiers for both vessel groups."""
    data = json.loads(INPUT.read_bytes())
    fields = json.loads(META.read_bytes())
    shared = set(docs["IOZa2"]["labels"]) & set(docs["KOZa1"]["labels"])
    result = {}
    for group in sorted(shared):
        code = alias[group]
        complete, interrupted = {}, {}
        for k in docs:
            item = data[k]
            words = item["words"]
            if len(words) != len(item["transliteratedWords"]):
                continue
            for j, (token, label) in enumerate(zip(words, item["transliteratedWords"], strict=True)):
                if label != code:
                    continue
                record = [k, j, fields[k][0], docs[k]["support"]]
                table = complete if token == group else interrupted
                table[k + "." + str(j)] = record
        keys = {k for k, entry in docs.items() if group in entry["labels"]}
        assert keys == {v[0] for v in complete.values()}
        result[code] = {"intact_index": list(complete.values()), "other_same_alias": list(interrupted.values())}
    return result


def run():
    faces, edges = direct()
    records, alias, _, _ = get_docs()
    results = {"restricted": filtered(status), "signs": filtered(signs_only),
               "vessels": locus_check(records, alias)}
    assert results["signs"]["ZA"]["faces"] == {k: list(v) for k, v in chain_rows().items()}
    by_hand, summary = defaultdict(Counter), defaultdict(Counter)
    for (a, b), labels in edges.items():
        h, k = records[a]["hand"], records[b]["hand"]
        level = "unknown" if not h or not k else ("same" if h == k else "different")
        inv, changed, reverse = pair_score(projection(faces[a], labels), projection(faces[b], labels))
        by_hand[a[:2] + "_" + level].update(pairs=1, inversions=inv,
           relations=len(labels) * (len(labels) - 1) // 2, changed=changed, reverse=reverse)
    _, _, pairs = inventory()
    for (scope, a, b), (kind, material, hand_code, u, vec, same, inv, shape) in pairs.items():
        if scope == "multi":
            level = a[:2] if kind == "same-support" else kind
        elif scope == "cues":
            level = "added" if ("multi", a, b) not in pairs else "expanded"
        else:
            level = kind
        summary[scope + "_" + level].update(pairs=1, multi_unique=int(len(u) >= 2),
                                          concordances=same, inversions=inv)
    results["hand"] = dict(by_hand)
    results["panels"] = dict(summary)
    selected = panels()["HT"]
    diagnostics = {}
    for word in ("DA-SI-*118", "U-*325-ZA", "*306-TU", "DA-RE"):
        changed = {k: tuple(t for t in v if t != word) for k, v in selected.items()}
        diagnostics[word] = {p: solve(changed, p)[0] for p in POLICIES}
    results["withdraw"] = diagnostics
    result = {}
    # Test the segmentation rival. Dropping the final component consistently
    # leaves the order constraints intact as long as the remainder is distinct.
    for key in ("HT13", "HT85a", "HT122a"):
        (w,) = [w for w in records[key]["labels"] if alias[w] == "DA-SI-*118"]
        assert w[:-1] not in records[key]["labels"]
        result[key] = [w[:-1], w[-1], records[key]["labels"][w]]
    assert len({tuple(v[:2]) for v in result.values()}) == 1
    results["segmentation"] = result
    return results


def check():
    outcome = run()
    assert outcome == json.loads((HERE / "order_review.json").read_bytes())
    print("Order sensitivity verified", len(outcome["vessels"]), "vessel label families")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check()
