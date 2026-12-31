"""Test a global label order with face reversals, offsets or both.

Z3 uses distinct real ranks. Every total rank order is representable and all
observations are order comparisons, so increasing rank relabelings are immaterial.
The independent projection counts strict orders, never numerical rank choices.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations
from math import factorial
from pathlib import Path
import json
import tempfile

from formal import both, either, engine
from order_inventory import HERE, get_docs
from order_stats import direct, read_tsv, rotations

POLICIES = ("fixed", "mirror", "circle", "both")


def options(row, mode):
    assert mode in POLICIES and row
    faces = (row, row[::-1]) if mode in {"mirror", "both"} else (row,)
    if mode in {"circle", "both"}:
        return tuple(sorted({s for v in faces for s in rotations(v)}))
    return tuple(sorted(set(faces)))


def solve(rows, mode, hold=None):
    """Read a global order from left to right. Each local constraint is a
    finite set of possible subsequences. The next symbol must be initial in
    every surviving subsequence containing it. Return an exact projected count.
    """
    words = tuple(sorted(set().union(*map(set, rows.values()))))
    local = [options(row, mode) for face, row in rows.items() if face != hold and len(row) >= 2]
    local = tuple(opts for opts in local if len(opts) < factorial(len(opts[0])))
    keep = set(rows.get(hold, ()))

    @cache
    def go(unused, constraints):
        if not unused:
            return 1, (), Counter({(): 1})
        if not constraints:
            count = factorial(len(unused))
            held = tuple(x for x in unused if x in keep)
            return count, unused, Counter({p: count // factorial(len(held)) for p in permutations(held)})
        total, first, tally = 0, None, Counter()
        for w in unused:
            after = []
            for alts in constraints:
                if w not in alts[0]:
                    after.append(alts)
                    continue
                sub = tuple(row[1:] for row in alts if row[0] == w)
                if not sub:
                    break
                if len(sub[0]) > 1:
                    after.append(sub)
            else:
                n, path, hits = go(tuple(v for v in unused if v != w), tuple(after))
                if not n:
                    continue
                total += n
                if first is None:
                    first = (w,) + path
                for seq, val in hits.items():
                    key = (w,) + seq if w in keep else seq
                    tally[key] += val
        return total, first, tally

    count, witness, distribution = go(words, local)
    assert count == sum(distribution.values())
    if witness is not None:
        assert len(witness) == len(words) and set(witness) == set(words)
        for f, row in rows.items():
            if f != hold and len(row) >= 2:
                view = tuple(x for x in witness if x in row)
                assert view in options(row, mode)
    if len(words) <= 6:
        independent = Counter()
        for seq in permutations(words):
            if all(tuple(s for s in seq if s in row) in options(row, mode)
                   for f, row in rows.items() if f != hold and len(row) >= 2):
                independent[tuple(s for s in seq if s in keep)] += 1
        assert independent == distribution
    return count, witness, distribution


def leave_one_out(rows, mode):
    out = {}
    for key, row in rows.items():
        n, _, hits = solve(rows, mode, key)
        choices = set()
        for view in hits:
            choices.update(options(view, mode))
        out[key] = {"training_orders": n, "admissible": len(choices), "possible": factorial(len(row)),
                    "actual_included": row in choices if choices else None}
    return out


def repairs(rows, mode):
    def trial(key, removed):
        subset = set(removed)
        if key == "faces":
            return {f: x for f, x in rows.items() if f not in subset}
        return {f: tuple(t for t in x if (t if key == "groups" else (f, t)) not in subset)
                for f, x in rows.items()}

    result = {}
    groups = sorted(set().union(*map(set, rows.values())))
    positions = sorted((f, t) for f, row in rows.items() for t in row)
    for label, items in (("faces", sorted(rows)), ("groups", groups), ("positions", positions)):
        for cardinality in range(1, len(items) + 1):
            if label == "positions" and cardinality > 1:
                result[label] = {"one_suffices": False}
                break
            success = []
            for removed in combinations(items, cardinality):
                subset = trial(label, removed)
                if solve(subset, mode)[0]:
                    success.append([list(t) if isinstance(t, tuple) else t for t in removed])
            if success:
                result[label] = {"minimum": cardinality, "omissions": success}
                break
    return result


def witnesses(exprs, key, values):
    env = {name: Fraction(v) for name, v in values.items()}
    return all(engine.ev(engine.read(v), env) for name, v in exprs.items() if name != key)


def theory(rows, mode, names):
    conditions = {}
    for key, row in sorted(rows.items()):
        choices = []
        for seq in options(row, mode):
            choices.append(both(f"(< {names[a]} {names[b]})" for a, b in zip(seq, seq[1:])))
        conditions["P_" + key] = either(choices)
    return conditions


class Trials:
    def __init__(self, saved=None):
        self.replay = saved
        self.results = {}
        self.queries = []

    def check(self, label, variables, conditions, expected):
        """Store reduced contradictions and check all saved models on replay."""
        variables = " ".join(variables)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "order.smt2"
            result = engine.query(variables, conditions, path)
            self.queries.append("; " + label + "\n" + path.read_text() + "(reset)\n")
        status = result["status"]
        assert status == ("sat" if expected else "unsat")
        record = {"status": status, "orders": expected}
        ref = self.replay[label] if self.replay is not None else None
        if status == "sat":
            model = ref["values"] if ref is not None else result["values"]
            assert set(model) == set(variables.split()) and witnesses(conditions, None, model)
            record["values"] = model
        else:
            core = dict(conditions)
            for key in list(conditions):
                rest = {k: v for k, v in core.items() if k != key}
                if engine.query(variables, rest)["status"] == "unsat":
                    core = rest
            tests = {}
            for key in core:
                rest = {k: v for k, v in core.items() if k != key}
                fresh = engine.query(variables, rest)
                assert fresh["status"] == "sat"
                model = ref["deletions"][key] if ref is not None else fresh["values"]
                assert set(model) == set(variables.split()) and witnesses(core, key, model)
                assert not witnesses(core, None, model)
                tests[key] = model
            record.update({"core": list(core), "deletions": tests})
        assert label not in self.results
        self.results[label] = record

    def panel(self, name, rows):
        words = sorted(set().union(*map(set, rows.values())))
        symbols = {t: "r" + str(i + 1) for i, t in enumerate(words)}
        variables = list(symbols.values())
        base = {"D": both(f"(not (= {a} {b}))" for a, b in combinations(variables, 2))}
        n = factorial(len(words))
        self.check(name + "_base", variables, base, n)
        out = {"faces": {k: list(v) for k, v in rows.items()}, "names": symbols}
        for mode in POLICIES:
            count, concrete, _ = solve(rows, mode)
            conditions = theory(rows, mode, symbols)
            self.check(name + "_" + mode, variables, base | conditions, count)
            opposite = {"N": "(not " + both(conditions.values()) + ")"}
            self.check(name + "_not_" + mode, variables, base | opposite, n - count)
            report = {"total_orders": count, "one": list(concrete) if count else None,
                      "hold": leave_one_out(rows, mode)}
            if not count:
                report["repair"] = repairs(rows, mode)
            out[mode] = report
        return out


def wide_rows(a, b):
    docs, alias, _, _ = get_docs()
    loc = [docs[k]["labels"] for k in (a, b)]
    shared = {x for x in set(loc[0]) & set(loc[1]) if len(x) >= 2 and x not in {"𐙂𐘁", "𐘸𐘁"}
              and all(len(d[x]) == 1 for d in loc)}
    assert len({alias[x] for x in shared}) == len(shared)
    return {key: tuple(alias[t] for t in sorted(shared, key=lambda w: x[w][0]))
            for key, x in zip((a, b), loc, strict=True)}


def chain_rows():
    """Drop ZA 15a's dotted SI-PI-KI, retain final readings of edits.
    Validate these groups against the independent apparatus filtering pass.
    """
    faces, _ = direct()
    return {key: tuple(w for w in seq if key != "ZA15a" or w != "SI-PI-KI")
            for key, seq in faces.items() if key.startswith("ZA")}


def panels():
    faces, _ = direct()
    rowdata = read_tsv("a_rows.tsv")
    assert len({(r["label"], r["signs"]) for r in rowdata}) == len({r["label"] for r in rowdata})
    ht = {k: v for k, v in faces.items() if k.startswith("HT")}
    za = {k: v for k, v in faces.items() if k.startswith("ZA")}
    triangle = {k: tuple(t for t in v if t in ("TE-KI", "DA-SI-*118", "KU-ZU-NI", "DA-RI-DA"))
                for k, v in ht.items() if k in {"HT13", "HT85a", "HT122a"}}
    return {"HT": ht, "ZA": za, "ZA_chain": chain_rows(), "triangle": triangle, "HT9": wide_rows("HT9a", "HT9b"),
            "HT28": wide_rows("HT28a", "HT28b"), "HT86": wide_rows("HT86a", "HT86b"),
            "vessel": wide_rows("IOZa2", "KOZa1")}


def run(saved=None):
    trials = Trials(saved)
    data = {k: trials.panel(k, v) for k, v in panels().items()}
    return {"panels": data, "queries": trials.results}, "".join(trials.queries)


def check():
    gold = json.loads((HERE / "order_master.json").read_bytes())
    data, stream = run(gold["queries"])
    assert data == gold
    assert stream == (HERE / "order_master.smt2").read_text(encoding="utf-8")
    print("Order model", len(data["queries"]), "cases",
          sum("core" in v for v in data["queries"].values()), "reduced conflicts",
          sum(len(v.get("core", ())) for v in data["queries"].values()), "deletion witnesses")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check()
