"""Score the locked vessel panel. Protect unresolved and missing outcomes."""
from collections import Counter, defaultdict
import csv
from fractions import Fraction
from io import StringIO
import json
from math import comb

import selection as q


MATERIAL = q.BASE / "iterations/049/material/outcomes.csv"
TABLE = {"1": "L", "0": "T", "": "-"}
SURFACE = {"lateral": "L", "top": "T", "": "-"}


def rows(text):
    return list(csv.DictReader(StringIO(text), delimiter="\t"))


def tsv(data):
    f = StringIO()
    w = csv.DictWriter(f, fieldnames=list(data[0]), delimiter="\t", lineterminator="\n")
    w.writeheader()
    w.writerows(data)
    # Quote a final empty field while preserving the TSV schema.
    return f.getvalue().replace('\t\n', '\t""\n')


def read():
    data, meta, _ = q.source()
    panel = {r["id"]: r for r in rows(q.mask()[0])}
    material = {}
    with MATERIAL.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            k = "IOZa<1>" if r["key"] == "IOZa1" else r["key"]
            assert k in panel and k not in material
            material[k] = r
    assert len(material) == 55
    records = []
    for k, r in panel.items():
        src = material.get(k, {})
        words = data[k]["words"]
        first = words[int(r["location"])] if r["location"] else "-"
        family = first if r["surface"] != "-" else "-"
        all_words = [x for x in words if q.exact(x)]
        records.append({
            "id": k, "site": r["site"], "support": r["support"], "exposure": r["exposure"],
            "pattern": r["mask"], "length": int(r["length"]), "breaks": int(r["breaks"]),
            "family": family, "frame": src.get("frame", "outside"),
            "choice": r["surface"], "surface": SURFACE[src.get("surface", "")],
            "table": TABLE[src.get("table", "")], "form": src.get("form", ""),
            "plan": src.get("plan", ""), "material": src.get("material", ""),
            "context": src.get("context", ""), "references": src.get("references", ""),
            "hand": meta[k][1] or "", "features": q.flags(all_words),
            "words": all_words, "all": words,
        })
    return records


def majority(train, target):
    n = Counter(r[target] for r in train)
    assert set(n) <= {"L", "T"}
    if n["L"] == n["T"]:
        return "-"
    return "L" if n["L"] > n["T"] else "T"


def heldout(x, panel, omit, method, target):
    pool = [r for r in panel if r[omit] != x[omit]]
    if method == "nearest":
        if not pool:
            return "-"
        dist = min(abs(x["length"] - r["length"]) for r in pool)
        pool = [r for r in pool if abs(x["length"] - r["length"]) == dist]
    elif method == "breaks":
        pool = [r for r in pool if (x["breaks"] > 0) == (r["breaks"] > 0)]
    elif method != "any":
        pool = [r for r in pool if x[method] and x[method] == r[method]]
    return majority(pool, target)


def fixed(r):
    calls = {"pair": r["choice"], "reverse": {"L": "T", "T": "L", "-": "-"}[r["choice"]],
             "constant_T": "T", "constant_L": "L",
             "length18": "L" if r["length"] >= 18 else "T",
             "break": "L" if r["breaks"] else "T"}
    calls.update({k: "L" if v else "T" for k, v in r["features"].items()})
    return calls


def evaluate(panel, guesses, target):
    counts = Counter(x["family"] for x in panel)
    right = called = 0
    weighted_right = weighted_called = Fraction(0)
    miss, skip = [], []
    for x, y in zip(panel, guesses, strict=True):
        w = Fraction(1, counts[x["family"]])
        if y == "-":
            skip.append(x["id"])
            continue
        called += 1
        weighted_called += w
        if x[target] == y:
            right += 1
            weighted_right += w
        else:
            miss.append(x["id"])
    return {"hit": right, "called": called, "eligible": len(panel),
            "family_hit": str(weighted_right), "family_called": str(weighted_called),
            "families": len(counts), "miss": miss, "skip": skip}


def comparisons(panel, target):
    trials = defaultdict(list)
    for x in panel:
        for rule, guess in fixed(x).items():
            trials[rule].append(guess)
        methods = ["any", "support", "breaks", "nearest", "plan", "context"]
        if target == "surface":
            methods.append("form")
        for omit in ("site", "family"):
            for name in methods:
                trials[omit + "_" + name].append(heldout(x, panel, omit, name, target))
    return {rule: evaluate(panel, calls, target) for rule, calls in trials.items()}


def tails(panel, target, columns=()):
    """Stratified binary shuffle, preserving target counts and choice counts."""
    block = defaultdict(list)
    for x in panel:
        block[tuple(x[c] if c != "length18" else x["length"] >= 18 for c in columns)].append(x)
    dist = Counter({0: 1})
    observed = possible = variable = 0
    for field in block.values():
        n = len(field)
        yes = sum(r[target] == "L" for r in field)
        calls = sum(r["choice"] == "L" for r in field)
        observed += sum(r["choice"] == "L" and r[target] == "L" for r in field)
        coeff = Counter({k: comb(calls, k) * comb(n - calls, yes - k)
                         for k in range(max(0, yes + calls - n), min(calls, yes) + 1)})
        assert sum(coeff.values()) == comb(n, yes)
        if len(coeff) > 1:
            variable += 1
            possible += n
        out = Counter()
        for i, a in dist.items():
            for j, b in coeff.items():
                out[i + j] += a * b
        dist = out
    return {"strata": len(block), "variable": variable, "informative_records": possible,
            "observed": observed, "total": sum(dist.values()),
            "at_least": sum(m for j, m in dist.items() if j >= observed),
            "at_most": sum(m for j, m in dist.items() if j <= observed),
            "distribution": {str(i): n for i, n in sorted(dist.items())}}


def score(panel, target):
    eligible = [x for x in panel if x[target] != "-" and x["choice"] != "-"]
    controls = [(), ("site",), ("length18",), ("site", "length18"), ("plan",),
                ("site", "plan"), ("family",), ("context",), ("material",)]
    if target == "surface":
        controls.extend([("form",), ("site", "form"), ("site", "form", "length18")])
    tests = {"+".join(cols) or "all": tails(eligible, target, cols) for cols in controls}
    return {"total": len(panel), "keyed": sum(x[target] != "-" for x in panel),
            "called": sum(x["choice"] != "-" for x in panel), "both": len(eligible),
            "unkeyed_call": [x["id"] for x in panel if x["choice"] != "-" and x[target] == "-"],
            "keyed_abstention": [x["id"] for x in panel if x["choice"] == "-" and x[target] != "-"],
            "cross": dict(Counter(r["choice"] + r[target] for r in eligible)),
            "sites": dict(Counter(r["site"] for r in eligible)), "shuffles": tests,
            "comparisons": comparisons(eligible, target)}


def primary(panel):
    return [r for r in panel if r["frame"] in ("catalogue", "supplement")]


def compare():
    panel = read()
    sample = primary(panel)
    assert len(sample) == 50
    full = [x for x in panel if x["frame"] != "outside"]
    subset = [x for x in sample if x["family"] != q.OPEN]
    marked = [dict(x, choice="L", family=q.OPEN) if x["pattern"] == "marked" else x for x in sample]
    screened = [r for r in sample if r["exposure"] == "screen"]
    output = {}
    for size, trial in [("primary", sample), ("full_key", full), ("no_open", subset),
                        ("marked", marked), ("screen", screened)]:
        output[size] = {target: score(trial, target) for target in ("surface", "table")}
    evidence = [{k: v for k, v in x.items() if k not in ("features", "words", "all")} for x in panel]
    return {"material.tsv": tsv(evidence), "scores.json": json.dumps(output, indent=2,
            ensure_ascii=False, sort_keys=True) + "\n"}


if __name__ == "__main__":
    out = compare()
    for file, text in out.items():
        (q.HERE / file).write_text(text, encoding="utf-8")
    for row, trials in json.loads(out["scores.json"]).items():
        for target, points in trials.items():
            tests = points["comparisons"]
            print(row, target, points["both"], points["cross"], points["shuffles"]["all"])
            if row == "primary":
                print({k: (c["hit"], c["called"]) for k,c in tests.items()})
                print(tests["pair"])
