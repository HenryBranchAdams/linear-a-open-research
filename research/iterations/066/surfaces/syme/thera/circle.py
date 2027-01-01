"""Stress-test the duplicated numeral on THE Zb 13 against the reported ink-free strokes."""
from collections import Counter
from fractions import Fraction

import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "063/physical/copy"))
from formal import Archive, both, engine, finite  # noqa: E402

# q1 and q2 are numerical registers, no claim about their order, unit or ownership.
# c = KA, QE, numerical enclosure counted in q1, numerical enclosure counted
# in q2, or a feature of unknown function with no additive value assigned.
ROLE = {1: "KA", 2: "QE", 3: "hundred1", 4: "hundred2", 5: "other"}
VARS = ("b1", "b2", "c", "q1", "q2")


def direct(supply):
    """Allocate each horizontal mark to at most one register, or leave it unused."""
    for b1 in range(supply+1):
        for b2 in range(supply-b1+1):
            for c in ROLE:
                yield b1, b2, c, 10*b1+100*(c == 3), 10*b2+100*(c == 4)


def background(supply):
    return {
        "bar_domain": both(finite(v, range(supply+1)) for v in VARS[:2]),
        "use_once": f"(<= (+ b1 b2) {supply})",
        "one_enclosure": finite("c", ROLE),
        "value_first": "(= q1 (+ (* 10 b1) (ite (= c 3) 100 0)))",
        "value_second": "(= q2 (+ (* 10 b2) (ite (= c 4) 100 0)))",
    }


def audit(a, supply):
    roots = list(direct(supply))
    tag = f"n{supply}"
    bg = background(supply)
    a.check(tag+"_base", VARS, bg, roots)
    claims = {
        "duplicate": ("(and (= q1 120) (= q2 120))", lambda x: x[3:] == (120, 120)),
    }
    if supply == 12:
        claims.update({
            "one120": ("(and (= q1 120) (= q2 0))", lambda x: x[3:] == (120, 0)),
            "one100": ("(and (= q1 100) (= q2 0))", lambda x: x[3:] == (100, 0)),
            "two_positive": ("(and (> q1 0) (> q2 0))", lambda x: min(x[3:]) > 0),
            "sum220": ("(= (+ q1 q2) 220)", lambda x: sum(x[3:]) == 220),
            "sum_over220": ("(> (+ q1 q2) 220)", lambda x: sum(x[3:]) > 220),
            "replacing100": ("(and (= c 3) (= q1 100) (= q2 0))",
                             lambda x: x[2:] == (3, 100, 0)),
        })
    for k, (condition, test) in claims.items():
        positive = [x for x in roots if test(x)]
        theory = bg | {"query": condition}
        a.check(tag+"_"+k, VARS, theory, positive)
        a.check(tag+"_without_"+k, VARS, bg | {"query": "(not "+condition+")"},
                [x for x in roots if not test(x)])
        if 0 < len(positive) <= 6:
            # An explicit finite set of complete assignments. One block tests coverage.
            terms = {"block"+str(i): "(not "+both(f"(= {v} {value})" for v, value
                     in zip(VARS, x, strict=True))+")" for i, x in enumerate(positive)}
            a.check(tag+"_block_"+k, VARS, theory | terms, [])
    if supply == 12:
        return
    # Duplicate 120 on a record with a nonnumerical enclosure requires more bars.
    compact = [x for x in roots if x[2] in (1, 2, 5)]
    nc = dict(bg, independent=finite("c", (1, 2, 5)))
    a.check(tag+"_no_hundred", VARS, nc, compact)
    k = "duplicate"
    term, test = claims[k]
    a.check(tag+"_no_hundred_"+k, VARS, nc | {"query": term}, [x for x in compact if test(x)])
    a.check(tag+"_no_hundred_free", VARS, nc | {"query": "(not "+term+")"},
            [x for x in compact if not test(x)])


def summary():
    # The single-entry histories collapse silent q2 to 0. The enclosure cannot
    # be a second number in this restricted projection.
    compact = [(c, b1, v) for b1, b2, c, v, z in direct(12) if not z and v > 0]
    assert len(compact) == 49
    assert {v for c, n, v in compact} == set(range(10, 221, 10))
    assert {(c, n) for c, n, v in compact if v == 120} == {(1, 12), (2, 12), (3, 2), (5, 12)}
    assert not any(first == last == 120 for _, _, _, first, last in direct(12))
    results = ["enclosure\tassigned_bars\tunused_bars\tunits\tL_at_B_28.8"]
    for c, n, v in sorted(compact):
        results.append(f"{ROLE[c]}\t{n}\t{12-n}\t{v}\t{Fraction(144*v, 5)}")
    # Observations are ideal distinctions, conditional on a valid physical test.
    partitions = {
        "all_twelve_valid": lambda c,n: "yes" if n == 12 else "no",
        "count_retained_bars": lambda c,n: str(n),
        "enclosure_numerical": lambda c,n: "yes" if c == 3 else "no",
        "four_way_enclosure": lambda c,n: ROLE[c],
        "two_valid_bars": lambda c,n: "yes" if n == 2 else "no",
    }
    rank = ["observation\tcounts\tmin_eliminated\tworst_amounts"]
    for label, fn in partitions.items():
        groups = Counter(fn(c,n) for c, n, v in compact)
        losses = len(compact)-max(groups.values())
        remaining = max(len({v for c,n,v in compact if fn(c,n)==flag}) for flag in groups)
        rank.append("\t".join([label, json.dumps(groups, sort_keys=True), str(losses), str(remaining)]))
    return {"amounts.tsv": "\n".join(results)+"\n", "tests.tsv": "\n".join(rank)+"\n"}


def run():
    a = Archive()
    for n in (12, 13, 14, 23, 24):
        audit(a, n)
    proof, script = a.audit()
    return summary() | {"cases.smt2": script, "cases.json": json.dumps(proof, indent=2, sort_keys=True)+"\n"}


def verify():
    data = run()
    for name in data.keys()-{"cases.json"}:
        assert data[name] == (HERE / name).read_text(), name
    checked = json.loads(data["cases.json"])["queries"]
    stored = json.loads((HERE / "cases.json").read_text())["queries"]
    assert set(stored) == set(checked)
    count, witness = 0, 0
    script = data["cases.smt2"].split("(reset)")
    assert len(script) == len(stored)+1
    for section in script[:-1]:
        lines = section.strip().splitlines()
        key = lines[0].removeprefix("; ")
        old, new = stored[key], checked[key]
        assert set(old) == set(new)
        assert all(old[f] == new[f] for f in old.keys()-{"deletion_witnesses"})
        if new["status"] == "sat":
            continue
        count += 1
        assertions = {lines[i-1].removeprefix("; "): engine.read(line)[1]
                      for i,line in enumerate(lines) if line.startswith("(assert ")}
        assert set(old["deletion_witnesses"]) == set(old["core"])
        for omitted, env in old["deletion_witnesses"].items():
            witness += 1
            for item in old["core"]:
                assert engine.ev(assertions[item], {k: Fraction(v) for k,v in env.items()}) == (item != omitted)
    print("THE Zb 13:", len(checked), "queries,", count, "conflicts,", witness, "deletion witnesses")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for name, body in run().items():
        (HERE / name).write_text(body)
