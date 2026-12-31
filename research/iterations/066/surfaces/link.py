"""A-SE and TI-TI-KU. All searches retain the original 109 exclusions."""
from collections import defaultdict
from itertools import combinations
import json
import re
import unicodedata
import selection as q
import score

ASE, TITIKU, ITEM = "𐘇𐘈", "𐘠𐘠𐙂", "𐛚"


def compound(word):
    return len(word) == 1 and re.fullmatch(r"LINEAR A SIGN A[56][0-9][0-9].*",
                                             unicodedata.name(word, "")) is not None


def number(word):
    return bool(word) and all(0x10107 <= ord(x) <= 0x10133 or 0x10740 <= ord(x) <= 0x10755 for x in word)


def after(words, i):
    """Eligible indexed compounds after a label. Field is closed at explicit damage or rule.

    Offset zero is direct labelled adjacency. Offset 1, 2, ... numbers contiguous
    integer-fraction runs, and requires that a number follows the item. A second
    complete basic multi-sign label sets an ambiguity flag for nested headings.
    """
    rows = []
    other, amounts, was_number, direct = [], 0, False, True
    for j in range(i + 1, len(words)):
        w = words[j]
        if w == q.DIV or w == "\n":
            continue
        if number(w):
            amounts += not was_number
            was_number, direct = True, False
            continue
        if not q.exact(w):
            break
        if compound(w):
            found = next((v for v in words[j+1:] if v not in (q.DIV, "\n")), "")
            nth = amounts + 1 if number(found) else None
            rows.append((w, direct, nth, tuple(other), found or "-"))
        elif q.basic(w) and len(w) >= 2:
            other.append(w)
        was_number, direct = False, False
    return rows


def tablet_id(name):
    return re.sub(r"(?<=\d)[a-z]$", "", name)


def inventory(docs, minimum, suppress=()):
    labels, comps, other = defaultdict(set), defaultdict(set), {}
    supports = defaultdict(set)
    spans = []
    pairs = defaultdict(set)
    for k, r in sorted(docs.items()):
        if k in suppress:
            continue
        words = r["words"]
        valid = {w for w in words if len(w) >= minimum and q.basic(w)}
        if r["support"] != "Tablet":
            other[k] = valid
            continue
        for c in set(w for w in words if compound(w)):
            comps[c].add(k)
        for x, y in combinations(sorted(valid), 2):
            pairs[x, y].add(k)
        for j, w in enumerate(words):
            if w not in valid:
                continue
            labels[w].add(k)
            for c, direct, nth, intervening, following in after(words, j):
                if direct:
                    supports[(w, c, "direct")].add(k)
                if nth is not None:
                    for t in range(nth, 4):
                        supports[(w, c, str(t))].add(k)
                        if not intervening:
                            supports[(w, c, str(t) + "s")].add(k)
                if c == ITEM and w in (ASE, TITIKU):
                    spans.append([k, w, c, int(direct), nth, list(intervening), following])
    return labels, comps, other, supports, pairs, spans


def contrasts(docs, minimum=2, suppress=()):
    labels, comps, other, supports, pairs, spans = inventory(docs, minimum, suppress)
    overlaps = {k: sorted(set(labels) & ws) for k, ws in other.items() if len(set(labels) & ws) > 1}
    jar = [x for x in docs["ZAZb3"]["words"] if q.basic(x) and len(x) >= minimum]
    jar_hits = {x: sorted(labels.get(x, ())) for x in jar}
    threshold = len(comps.get(ITEM, ()))
    active = [c for c in sorted(comps) if len(comps[c]) >= threshold]
    candidates = sorted({p for v in overlaps.values() for p in combinations(v, 2)})
    controls = sorted(set().union(*other.values()) & labels.keys())
    matches = []
    total_pairs = 0
    tablets = {}
    for c in active:
        # Unordered full-face overlap. A common face cannot count as two objects.
        viable = {w: labels[w] & comps[c] for w in labels if labels[w] & comps[c]}
        tablets[c] = len(comps[c])
        for a, b in combinations(sorted(viable), 2):
            if len({tablet_id(k) for k in viable[a] | viable[b]}) < 2:
                continue
            total_pairs += 1
            if (a, b) not in candidates:
                continue
            relation = {}
            for mode in ("direct", "1", "2", "3", "1s", "2s", "3s"):
                x = supports.get((a, c, mode), set())
                y = supports.get((b, c, mode), set())
                relation[mode] = bool(x and y and len(set(map(tablet_id, x | y))) >= 2)
            matches.append({"labels": [a, b], "compound": c, "evidence": [sorted(viable[a]), sorted(viable[b])],
                            "modes": relation})
    result = {"minimum": minimum, "suppress": sorted(suppress), "tablet_labels": len(labels),
              "label_pairs": len(labels) * (len(labels)-1)//2, "same_face_pairs": len(pairs),
              "all_compounds": len(comps), "A550_records": sorted(comps[ITEM]),
              "A550_objects": sorted(set(map(tablet_id, comps[ITEM]))), "threshold": threshold,
              "compounds": tablets, "label_pair_compound_hits": total_pairs,
              "shared_types": len(controls), "non_tablet_pairs": len(candidates), "overlaps": overlaps,
              "jar": jar_hits, "matches": matches, "spans": spans}
    return result


def revise(docs):
    rows = []
    for k, r in sorted(docs.items()):
        if not q.physical(k, r["support"]):
            continue
        for i, w in enumerate(r["words"]):
            if q.TARGET not in w:
                continue
            suffix = r["words"][i+1:]
            nxt = next((j for j, x in enumerate(suffix) if q.total_signs(x)), None)
            next_word = "-" if nxt is None else suffix[nxt]
            gaps = suffix if nxt is None else suffix[:nxt]
            rows.append({"id": k, "group": w, "first_next": next_word, "length": q.total_signs(w),
                         "dot": int(q.DIV in gaps), "line": int("\n" in gaps),
                         "intact": int(q.exact(w)), "double_JA": int(w.endswith("𐘱") and next_word.startswith("𐘱"))})
    return rows


def links():
    docs, meta, _ = q.source()
    result = {"all": contrasts(docs), "length3": contrasts(docs, minimum=3),
              "withhold": contrasts(docs, suppress=("HT35", "HT81"))}
    return {"links.json": json.dumps(result, sort_keys=True, ensure_ascii=False, indent=2) + "\n",
            "revisions.tsv": score.tsv(revise(docs))}


if __name__ == "__main__":
    for file, text in links().items():
        (q.HERE / file).write_text(text, encoding="utf-8")
