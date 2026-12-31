"""Stage 1 of the A copy screen. No numerical conversion, aliases or numerical outcomes."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import csv
import hashlib
import io
import json
import re
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[3]
INPUT = BASE / "campaigns/iterations/047/analysis/overlays/working_discovery_snapshot.json"
META = BASE / "iterations/049/reader/metadata.json"
EXCLUDE = {"HT": {88, 95, 117, 27, 89, 94, 100}, "KH": {7, 11, 22}}
CUES = {"𐙂𐘁", "𐘸𐘁"}
SEP = {"𐄁", "\n"}


def shape(token):
    if token in SEP:
        return "sep"
    if token and all(0x10600 <= ord(c) <= 0x1073f for c in token):
        return "label" if len(token) >= 2 else "class"
    if token and all(0x10107 <= ord(c) <= 0x10133 for c in token):
        return "number"
    if token and all(0x10740 <= ord(c) <= 0x1075f for c in token):
        return "tail"
    return "break"


def components(key):
    return frozenset(int(n) for n in re.findall(r'\d+', key))


def masked(tokens):
    labels = set()
    locations = defaultdict(list)
    span = []
    first = True
    head = None
    for i, t in enumerate(tokens):
        k = shape(t)
        if k == "sep":
            continue
        if first and k == "label":
            head = t
        first = False
        if k in ("label", "class"):
            if k == "label":
                labels.add(t)
            span.append((i, t))
            continue
        if k in ("number", "tail") and span:
            end_class = span[-1][1] if len(span[-1][1]) == 1 else "-"
            body = span[:-1] if end_class != "-" else span
            for j, (pos, w) in enumerate(body):
                if len(w) > 1:
                    others = frozenset(v for _, v in body if len(v) > 1 and v != w)
                    locations[w].append((pos, i, end_class, j == len(body) - 1, others))
        span = []
    return {"labels": labels, "head": head, "slots": locations}


def data():
    docs = json.loads(INPUT.read_bytes())
    fields = json.loads(META.read_bytes())
    assert len(docs) == len(fields) == 1721
    records = {}
    exclusions = []
    for key, doc in docs.items():
        if doc["support"] != "Tablet":
            continue
        prefix = re.match("[A-Z]+", key)[0]
        site = fields[key][0]
        if components(key) & EXCLUDE.get(prefix, set()):
            exclusions.append(key)
            continue
        records[key] = dict(site=site, hand=fields[key][1], **masked(doc["words"]))
    return records, exclusions


def compare(left, right, cues):
    shared = left["labels"] & right["labels"] - cues
    h = left["head"] if left["head"] == right["head"] and left["head"] in shared else None
    matches = []
    for w in sorted(shared):
        a, b = left["slots"].get(w, []), right["slots"].get(w, [])
        for p, q, cl, direct, other in a:
            for p2, q2, cl2, direct2, other2 in b:
                if cl != cl2:
                    continue
                y1 = other - right["labels"] - cues
                y2 = other2 - left["labels"] - cues
                unique = len(a) == len(b) == 1
                immediate = direct and direct2
                selective = bool(h and h != w and (y1 or y2))
                matches.append((w, p, q, p2, q2, cl, unique, immediate,
                                sorted(y1), sorted(y2), selective))
    return sorted(shared), h, matches


def stage():
    docs, removed = data()
    counts = Counter()
    out = io.StringIO()
    table = csv.writer(out, delimiter="\t", lineterminator="\n")
    table.writerow(["left", "right", "common", "head", "slots", "operator_control"])
    for i, j in combinations(sorted(docs), 2):
        a, b = docs[i], docs[j]
        if a["site"] != b["site"]:
            continue
        if components(i) & components(j):
            counts["shared_component"] += 1
            continue
        counts["eligible_pairs"] += 1
        common, head, direct = compare(a, b, CUES)
        wider, _, all_matches = compare(a, b, set())
        if not wider:
            continue
        counts["any_with_operators"] += 1
        counts["two_with_operators"] += int(len(wider) >= 2)
        counts["one_without_operators"] += int(len(common) == 1)
        counts["two_without_operators"] += int(len(common) >= 2)
        counts["same_head"] += int(bool(head))
        counts["same_head_plus_direct"] += int(any(head and m[0] != head and m[7] for m in direct))
        counts["same_head_plus_any"] += int(any(head and m[0] != head for m in direct))
        counts["selective"] += int(any(m[-1] for m in direct))
        counts["two_selective"] += int(len({m[0] for m in direct if m[-1]}) >= 2)
        for name, panel in [("main", direct), ("control", all_matches)]:
            counts[f"two_distinct_{name}"] += int(len({m[0] for m in panel if m[7]}) >= 2)
            counts[f"two_unique_{name}"] += int(len({m[0] for m in panel if m[6] and m[7]}) >= 2)
            counts[f"two_tagged_{name}"] += int(len({m[0] for m in panel if m[6] and m[7] and m[5] != "-"}) >= 2)

        def encode(m):
            w, p, q, p2, q2, cl, unique, immediate, y1, y2, sel = m
            flags = ("U" if unique else "M") + ("D" if immediate else "S") + ("R" if sel else "")
            return f"{w}:{p}>{q},{p2}>{q2}:{cl}:{flags}:{','.join(y1) or '-'}:{','.join(y2) or '-'}"

        table.writerow([i, j, ",".join(common) or "-", head or "-",
                        " ".join(map(encode, direct)) or "-",
                        " ".join(encode(m) for m in all_matches if m[0] in CUES) or "-"])
    return out.getvalue().encode(), {
        "source": hashlib.sha256(INPUT.read_bytes()).hexdigest(),
        "metadata": hashlib.sha256(META.read_bytes()).hexdigest(),
        "removed": sorted(removed), "tablets": len(docs), "counts": dict(counts),
    }


if __name__ == "__main__":
    projected, audit = stage()
    assert projected == (HERE / "a_mask.tsv").read_bytes()
    assert audit == json.loads((HERE / "a_counts.json").read_bytes())
    print("A pair screen", audit["counts"])
