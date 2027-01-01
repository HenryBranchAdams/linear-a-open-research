"""Rebuild the C049 projection for HT Wc 3014 and alternatives. Read-only."""
from collections import Counter, defaultdict
from pathlib import Path
import re
import runpy

BASE = Path(__file__).resolve().parent
ENGINE = runpy.run_path(str(BASE.parent.parent / "edges.py"))
GAP = ENGINE["GAP"]
DIV = "𐄁"
SIGNS = re.compile(r"[\U00010600-\U0001073F]+")
KUMINA = "𐙂𐘻𐘅"
QE = "𐘿"
FULL = KUMINA + QE
ADMIN = {"Tablet", "Nodule", "Roundel", "Label", "Sealing", "Lames (short thin tablet)",
         "3-sided bar", "4-sided bar"}


def documents():
    docs = {k: v for k, v in ENGINE["projection"]().items()
            if not k.startswith(("HT27b", "KH79", "KH105"))}
    assert len(docs) == 1717
    return docs


def collapse(key):
    return re.sub(r"(\d)[ab]$", r"\1", key)


def windows(docs):
    """Four nested searches. Joining across damage does not supply signs."""
    hits = defaultdict(set)
    nearby = set()
    for k, doc in docs.items():
        tokens = [u for _, u, *_ in doc["tokens"]]
        stream = "".join(tokens)
        modes = [
            "|".join(tokens),
            stream.replace("\n", ""),
            stream.translate({ord(c): None for c in (GAP, DIV, "\n")}),
            "".join(SIGNS.findall(stream)),
        ]
        for mode, s in enumerate(modes):
            for f in (KUMINA, FULL):
                for orientation in (1, -1):
                    if f[::orientation] in s:
                        hits[len(f), orientation, mode].add(k)
            if mode <= 1:
                for seq in SIGNS.findall(s):
                    for i in range(len(seq)-3):
                        token = seq[i:i+4]
                        if token[-1] == QE and sum(a != b for a, b in zip(token, FULL)) == 1:
                            nearby.add((mode, k, token))
    return dict(hits), nearby


def collect(docs):
    forms = defaultdict(list)
    for k, doc in docs.items():
        if doc["genre"] not in ADMIN or k == "SAMWa1":
            continue
        for i, u, *_ in doc["tokens"]:
            if SIGNS.fullmatch(u):
                forms[u].append((k, i))
    return forms


def matching(forms, orientation):
    # Pair across objects, count an ending once for a given full type.
    oriented = {f[::orientation]: at for f, at in forms.items()}
    forward = defaultdict(set)
    for f in oriented:
        if len(f) > 2:
            forward[f[:-1]].add(f[-1])
    by_end = defaultdict(Counter)
    all_keys = {}
    for stem, endings in forward.items():
        for end in endings:
            f = stem + end
            candidates = set(k for k, i in oriented[f])
            bare = {(key, i) for key, i in oriented.get(stem, ())
                    if any(collapse(c) != collapse(key) for c in candidates)}
            other = {(key, i) for last in endings - {end}
                     for key, i in oriented[stem + last]
                     if any(collapse(c) != collapse(key) for c in candidates)}
            row = by_end[len(f), end]
            row["types"] += 1
            row["tokens"] += len(oriented[f])
            row["base"] += bool(bare)
            row["alternate"] += bool(other)
            if end == QE:
                all_keys[f[::orientation]] = oriented[f], bare, other
    return dict(by_end), all_keys


def report():
    docs = documents()
    hits, near = windows(docs)
    print("Chains", hits, "nearby", near)
    forms = collect(docs)
    print("Administrative forms", len(forms), "standalone", forms.get(QE, []))
    for direction in [1, -1]:
        counts, subjects = matching(forms, direction)
        print("Orientation", direction)
        for f in subjects:
            print(f, subjects[f])
        for size in sorted({4} | {len(f) for f in subjects}):
            other = sum((v for (n, end), v in counts.items() if n == size and end != QE),
                        Counter())
            print(size, "QE", counts.get((size, QE)), "others", other)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep assertions enabled.")
    report()
