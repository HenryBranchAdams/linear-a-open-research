"""Read-only replay of C066 surfaces. Uses the C055 Z3 library."""
import json
import sys
import selection as q
import score
import rank
import formal_tests
import link


def compare(items):
    for name, expected in items.items():
        source = (q.HERE / name).read_text(encoding="utf-8")
        if name != "formal.json":
            assert source == expected, name
            continue
        # A different linked Z3 can choose another valid deletion witness.
        actual, rerun = json.loads(source), json.loads(expected)
        for d in (actual, rerun):
            d.pop("solver")
            for x in d["queries"].values():
                x.pop("deletion_witnesses", None)
        assert actual == rerun


def check():
    q.check()
    compare(score.compare())
    compare(rank.rankings())
    compare(rank.revised())
    compare(link.links())
    formal = formal_tests.run()
    compare(formal)
    stored = json.loads((q.HERE / "formal.json").read_bytes())
    queries = stored["queries"]
    # Check stored witnesses against regenerated assertions, independently
    # of the models found by the installed solver and any comments in the file.
    from formal import engine
    for block in formal["surface.smt2"].split("(reset)"):
        if not block.strip():
            continue
        lines = block.strip().splitlines()
        key = lines[0].removeprefix("; ")
        statements = {lines[i - 1].removeprefix("; "): expr[len("(assert "):-1]
                      for i, expr in enumerate(lines) if expr.startswith("(assert ")}
        entry = queries[key]
        for drop, values in entry.get("deletion_witnesses", {}).items():
            env = {name: engine.Q(value) for name, value in values.items()}
            for premise in entry["core"]:
                truth = engine.ev(engine.read(statements[premise]), env)
                assert truth == (premise != drop), (key, drop, premise)
    panel = json.loads((q.HERE / "scores.json").read_bytes())["primary"]
    anchors = score.rows((q.HERE / "anchors.tsv").read_text(encoding="utf-8"))
    assert panel["surface"]["cross"] == {"LL": 5, "LT": 3, "TL": 3, "TT": 5}
    assert panel["table"]["cross"] == {"LL": 9, "LT": 2, "TL": 11, "TT": 2}
    assert len(anchors) == 13 and len({a["group"] for a in anchors}) == 6
    assert sum(int(a["first"]) for a in anchors) == 11
    assert all(a["head"] == "1" and a["left"] == "2" for a in anchors)
    handoffs = json.loads((q.HERE / "links.json").read_bytes())
    assert len(handoffs["all"]["matches"]) == 1
    assert not any(handoffs["all"]["matches"][0]["modes"].values())
    assert not handoffs["withhold"]["matches"] and not handoffs["length3"]["matches"]
    cores = [x["core"] for x in queries.values() if "core" in x]
    print("C066 surfaces", len(anchors), "groups, 10/16 surfaces, 11/24 forms,",
          len(queries), "cases,", len(cores), "conflicts,", sum(map(len, cores)), "deletion witnesses")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 1:
        raise SystemExit("Use python3 -B check.py")
    check()
