"""Stage one. C047 sign groups and C049 inventory only, no material answer table."""
import csv
import hashlib
import io
import json
from collections import Counter
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
INDEX = BASE / "campaigns/iterations/047/analysis/overlays/working_discovery_snapshot.json"
META = BASE / "iterations/049/reader/metadata.json"
GAP, DIV = "𐝫", "𐄁"
I, S, LIG = "𐘚", "𐙕", "𐛁"
TARGET = I + S
OPEN = "𐘇𐘳𐘚𐙕𐘮𐘱"
TIS, RATE = "𐘠𐙕", "𐘴𐘃"
UNAKA, UNARUKA = "𐘉𐘅𐘾", "𐘉𐘅𐘘𐘾"
DEVELOP = {"IOZa2", "IOZa6", "PKZa12", "KOZa1", "TLZa1", "SYZa3", "VRYZa1"}
ASSOCIATED = {"IOZa3", "IOZa7", "IOZa14", "IOZa15", "SYZa1", "SYZa2", "SYZa4", "SYZa8"}
PRIOR = {"APZa1", "PKZa11", "PSZa2", "ZAZb3", "HTWa1022", "KN2", "IOZa8"}


def reserved(k):
    return (k.startswith("KHWc") or k == "PHWa32" or
            bool(re.fullmatch(r"HT(?:95|120)[a-z]*", k)) or
            bool(re.fullmatch(r"KH(?:7|11|22)[a-z]*", k)))


def basic(word):
    return bool(word) and all(0x10600 <= ord(x) < 0x106aa for x in word)


def total_signs(word):
    return sum(0x10600 <= ord(x) <= 0x1073f for x in word)


def exact(word):
    return bool(word) and total_signs(word) == len(word)


def source():
    docs = json.loads(INDEX.read_bytes())
    meta = json.loads(META.read_bytes())
    assert set(docs) == set(meta) and len(docs) == 1721
    return {k: v for k, v in docs.items() if not reserved(k)}, meta, sorted(k for k in docs if reserved(k))


def exposure(k):
    if k in DEVELOP:
        return "development"
    if k in ASSOCIATED:
        return "index"
    if k in PRIOR:
        return "prior"
    return "screen"


def masked_hits(words):
    """Catalogue every within-token split, including damaged or crossed boundaries."""
    records = []
    prior, gap = None, []
    for n, word in enumerate(words):
        for j, ch in enumerate(word):
            if not total_signs(ch):
                gap.append(ch)
                continue
            if ch == S and prior and prior[0] == I:
                _, i, p = prior
                if i == n and not gap:
                    kind = "in_token" if exact(word) else "marked"
                elif i == n:
                    kind = "internal_gap"
                elif GAP in gap:
                    kind = "across_gap"
                elif DIV in gap:
                    kind = "divider"
                elif "\n" in gap:
                    kind = "line"
                elif gap:
                    kind = "other"
                else:
                    kind = "token"
                delimiters = []
                if GAP in gap:
                    delimiters.append("gap")
                if DIV in gap:
                    delimiters.append("dot")
                if "\n" in gap:
                    delimiters.append("row")
                records.append((i, p, n, j, kind, ",".join(delimiters) or "-"))
            prior = (ch, n, j)
            gap = []
    return records


def physical(k, support):
    return ("vessel" in support.lower() or support.lower() == "stone object" or
            bool(re.fullmatch("[A-Z]+Za<?[0-9]+>?", k)))


def flags(tokens):
    return {
        "I": any(I in w for w in tokens), "S": any(S in w for w in tokens),
        "IS": any(TARGET in w for w in tokens), "SI": any(TARGET[::-1] in w for w in tokens),
        "TI_S": any(TIS in w for w in tokens), "RA_TE": any(RATE in w for w in tokens),
        "U_NA_KA": any(UNAKA in w for w in tokens), "U_NA_RU_KA": any(UNARUKA in w for w in tokens),
        "opening": OPEN in tokens, "A520": any(LIG in w for w in tokens),
        "first_IS": bool(tokens and TARGET in tokens[0]),
    }


def mask():
    docs, meta, omitted = source()
    records = {}
    extras = {}
    for k in sorted(docs):
        item = docs[k]
        seq = item["words"]
        full = [x for x in seq if exact(x)]
        first = next((n for n, x in enumerate(seq) if total_signs(x) or GAP in x), None)
        long = [n for n, x in enumerate(seq) if exact(x) and len(x) >= 2]
        target = [n for n, x in enumerate(seq) if exact(x) and TARGET in x]
        other_visible = [n for n, x in enumerate(seq) if not exact(x) and TARGET in x]
        admitted = physical(k, item["support"])
        f = flags(full)
        pattern = "-"
        if target:
            pattern = "pair"
        elif other_visible:
            pattern = "marked"
        elif long:
            pattern = "control"
        location = target[0] if target else (long[0] if long else None)
        surface = {"pair": "L", "control": "T"}.get(pattern, "-") if admitted else "-"
        form = {"pair": "table", "control": "other"}.get(pattern, "-") if admitted else "-"
        summary = {
            "id": k, "site": meta[k][0], "support": item["support"], "exposure": exposure(k),
            "mask": pattern, "first": first, "location": location,
            "target": ",".join(map(str, target)) or "-", "marked": ",".join(map(str, other_visible)) or "-",
            "length": sum(map(total_signs, seq)), "breaks": seq.count("\n"),
            "groups": len(long), "intact": len(full), "gaps": sum(w.count(GAP) for w in seq),
            "features": ",".join(x for x, y in f.items() if y) or "-",
            "surface": surface, "form": form,
        }
        if admitted:
            records[k] = summary
        occurrences = masked_hits(seq)
        if occurrences or meta[k][3] or meta[k][4] or any(LIG in w for w in seq) or target:
            extras[k] = {
                "summary": summary,
                "hits": [list(x) for x in occurrences],
                "contexts": [[j, w, "whole" if exact(w) else "marked"]
                             for j, w in enumerate(seq) if TARGET in w or LIG in w],
                "alternate_pair": meta[k][3], "alternate_compound": meta[k][4],
            }
        assert f["IS"] == bool(target)
    out = io.StringIO()
    table = csv.DictWriter(out, fieldnames=list(next(iter(records.values()))), delimiter="\t", lineterminator="\n")
    table.writeheader()
    table.writerows(records.values())
    data = {"index": hashlib.sha256(INDEX.read_bytes()).hexdigest(),
            "metadata": hashlib.sha256(META.read_bytes()).hexdigest(),
            "reserved": omitted, "screen": len(docs), "physical": len(records), "hits": extras,
            "calls": dict(Counter(x["mask"] for x in records.values()))}
    return out.getvalue(), data


def check():
    table, data = mask()
    assert table == (HERE / "forecast.tsv").read_text(encoding="utf-8")
    assert data == json.loads((HERE / "mask.json").read_bytes())
    print("I–*301 selection", data["screen"], "records", data["physical"], "physical candidates", data["calls"])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check()
